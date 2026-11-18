# Weight-memory estimates, updated 17 November 2026

`model_0.json` through `model_7.json` are public Hugging Face metadata snapshots
from `https://huggingface.co/api/models/<repo>?blobs=true`, retaining repository
revision, primary-network parameter metadata and checkpoint file sizes. No model
weights were installed. Repositories, revisions, selected files, component totals
and normalized estimates are retained in `estimates.json`.

From the repository root:

```bash
.venv/bin/python presentation/estimate_model_memory.py
```

The script generates `estimates.json` and `diagrams/model_memory_bars.tex`.
The normal deck build runs it automatically, using these pinned local snapshots.

## Method

One standard, unquantized Safetensors checkpoint per pipeline component is selected.
The original six snapshots were retrieved on 16 November; BAGEL and OmniGen2
were added on 17 November.
Do not sum root-level consolidated files alongside equivalent Diffusers component files,
PyTorch duplicates, FP16 variants or the alternative non-EMA SD UNet checkpoint.
Components include the denoiser, all text/vision encoders stored in the pipeline,
and the VAE. Optional safety checkers are excluded consistently; there are no
optimizer weights in these inference checkpoints.

Estimate the weight bytes if all these components were resident in 16-bit form:
`sum(stored component bytes * 2 / stored bytes per element) / 1e9`.
File-header overhead is included and negligible at the displayed 0.1 GB precision.
This is approximate tensor storage, not a measured or minimum inference VRAM
requirement. Activations, buffers, allocator reservations and runtime overhead are
excluded. CPU offloading and quantization can reduce GPU-resident weight memory.
No matched inference performance or image-quality comparison is implied.

Storage-precision mapping is explicit in the script. Standard diffusion/encoder
checkpoints for the modern models are treated as BF16; SD 1.5's standard UNet,
CLIP encoder and VAE files are FP32 and their byte counts are halved. FLUX.2 dev's
336 MB VAE is normalized from FP32 (the equivalent Klein autoencoder is about
168 MB in BF16). These source encodings are distinct from our uniform 16-bit
target representation. Public HF parameter metadata confirms the primary network
precision. Qwen and Klein 4B VAE headers and SD UNet header were additionally
read via small HTTP ranges: Qwen VAE BF16 126,892,531 elements; Klein VAE BF16
84,046,371 elements plus one int64 buffer; SD UNet FP32 859,520,964 elements.
Header summaries are saved in `verified_headers.json`. The full payload headers
of gated checkpoints were not downloaded; their storage-precision mapping is an
estimate based on the published checkpoint layout and component sizes. It is not
an independently verified count of every tensor in those repositories.

## Interpretation

- Stable Diffusion 1.5 is a text-to-image backbone, not an instruction editor. The
  thesis uses its Instruct-Pix2Pix adaptation. Its modified input convolution has
  a negligible effect on a comparison rounded to 0.1 GB, but this bar is explicitly
  the stock SD 1.5 pipeline, not a measured size of the thesis checkpoint.
- Parameter-count suffixes such as 4B/9B describe the image-generation network,
  not every encoder in the complete pipeline. This explains the ranking here.
- FLUX open weights have different licences; the chart does not imply that all
  models are Apache-licensed or unrestricted for commercial use.
- Nano Banana / Gemini 2.5 Flash Image is excluded: the cited Google model card
  does not disclose a usable parameter count or weight footprint for this estimate.
  Do not assign it a numerical bar based on guesses about its size.

Sources: the eight model repository IDs in the snapshots, their official model
cards, https://huggingface.co/docs/diffusers/optimization/memory and
https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Flash-Model-Card.pdf.

## Added models, 17 November

- `ByteDance-Seed/BAGEL-7B-MoT`: its canonical `ema.safetensors` includes the
  multimodal backbone and vision encoder (BF16); `ae.safetensors` is the FP32
  autoencoder. HF metadata reports 14,607,260,128 BF16 and 83,819,683 FP32 elements.
  These are counted once, yielding about 29.4 GB at 16-bit. The “7B” name refers
  to active parameters; storage includes both experts, not only active weights.
- `OmniGen2/OmniGen2`: the `transformer`, `mllm` (including vision encoder) and
  `vae` checkpoints are FP32, so their stored bytes are halved. HF metadata
  identifies the generation network as FP32; small-range checks additionally
  confirm the first MLLM shard and the VAE are FP32. The full pipeline is about
  15.6 GB in 16-bit form. The MLLM header check is for the first shard, not a
  claim to have inspected all shards. Summaries are in `verified_headers.json`.

The chart now retains all six original models and adds these two, sorted by the
same estimated total. Its smaller height leaves room for a short explanation;
the SD 1.5 “Our choice” arrow is retained. No model checkpoints were installed.
