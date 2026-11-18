"""Score the worked example using the remote eval/clip_filter.py procedure.

Run with .venv/bin/python scripts/compute_clip_filter_example.py.
Weights are cached in .cache/open_clip/ (several GB). The remote script uses
the TRAIN transform returned by create_model_and_transforms; we preserve that
choice, rather than silently substituting deterministic evaluation transforms.
The seed is reset immediately before preprocessing so this standalone example
is reproducible. It does not reproduce RNG consumption by an earlier dataset run.
"""

import hashlib
import importlib.metadata
import json
from pathlib import Path
import random

import numpy as np
import open_clip
from PIL import Image
import torch

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "resources/results/filtering_example"
MODEL = "ViT-bigG-14"
PRETRAINED = "laion2b_s39b_b160k"
SEED = 12345


def main():
    random.seed(SEED)
    np.random.seed(SEED)
    torch.manual_seed(SEED)
    torch.set_num_threads(4)
    print(f"Loading {MODEL}/{PRETRAINED} on CPU", flush=True)
    model, preprocess, _ = open_clip.create_model_and_transforms(
        MODEL, pretrained=PRETRAINED, cache_dir=str(ROOT / ".cache/open_clip")
    )
    model.eval()
    tokenizer = open_clip.get_tokenizer(MODEL)
    instruction = (DATA / "prompt.txt").read_text().strip()
    prompts = [
        f'This is a damaged pill image with {instruction.replace("add ", "")}.',
        "This is an intact pill image without any damage.",
    ]
    random.seed(SEED)
    np.random.seed(SEED)
    torch.manual_seed(SEED)
    names = ["generated.png", "input.png"]
    images = torch.stack([preprocess(Image.open(DATA / n).convert("RGB")) for n in names])
    print(f"Scoring images against {prompts}", flush=True)
    with torch.inference_mode():
        v = model.encode_image(images)
        t = model.encode_text(tokenizer(prompts))
        v = v / v.norm(dim=-1, keepdim=True)
        t = t / t.norm(dim=-1, keepdim=True)
        cosine = v @ t.T
        scale = model.logit_scale.exp()
        logits = cosine * scale
        p_img, p_txt = logits.softmax(dim=0), logits.softmax(dim=1)
    conditions = [bool(p_img[0, 0] < p_img[1, 0]),
                  bool(p_img[1, 1] < p_img[0, 1]),
                  bool(p_txt[0, 0] < p_txt[0, 1])]
    result = dict(
        model=MODEL, pretrained=PRETRAINED, device="cpu", seed=SEED,
        source_script="https://github.com/luca037/anomaly-instruct-pix2pix/blob/main/eval/clip_filter.py",
        preprocessing=str(preprocess),
        preprocessing_note="Remote training transform, with seed reset immediately before this pair; not a replay of the remote dataset RNG state.",
        versions={n: importlib.metadata.version(n) for n in ["torch", "torchvision", "open-clip-torch"]},
        image_order=names, prompt_order=prompts,
        sha256={n: hashlib.sha256((DATA / n).read_bytes()).hexdigest() for n in names + ["prompt.txt"]},
        cosine_similarity=cosine.tolist(), logit_scale=float(scale),
        logits=logits.tolist(), p_img=p_img.tolist(), p_txt=p_txt.tolist(),
        conditions=conditions, rejected=all(conditions),
    )
    (DATA / "scores.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2), flush=True)


if __name__ == "__main__":
    main()
