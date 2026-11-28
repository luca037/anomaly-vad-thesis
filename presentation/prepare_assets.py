"""Embed selected, unmodified experimental images in PDF assets for Beamer.

Run with ../.venv/bin/python prepare_assets.py from this directory, or from
any working directory. Source images remain unchanged; a separate difference
heatmap is computed from one recorded input/output pair.
"""
from pathlib import Path
import hashlib
import json
import shutil
from io import BytesIO

import pymupdf
import numpy as np
from PIL import Image
from matplotlib import colormaps

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ASSETS = HERE / "assets"
# Photos and heatmaps are stored as high-quality JPEG (full resolution, no chroma
# subsampling) to keep slides.pdf below the 20 MB limit. Set to None for lossless.
JPEG_QUALITY = 95

SELECTION = {
    "hazelnut_clean": "resources/results/distillation/hazelnut__insect_bore_hole/input.png",
    "hazelnut_vanilla": "resources/results/distillation/hazelnut__insect_bore_hole/vanilla.png",
    "hazelnut_ours": "resources/results/distillation/hazelnut__insect_bore_hole/generated.png",
    "hazelnut_teacher": "resources/results/distillation/hazelnut__insect_bore_hole/mirage.png",
    "tile_clean": "resources/results/distillation/tile__chipped_edge/input.png",
    "tile_vanilla": "resources/results/distillation/tile__chipped_edge/vanilla.png",
    "tile_ours": "resources/results/distillation/tile__chipped_edge/generated.png",
    "tile_teacher": "resources/results/distillation/tile__chipped_edge/mirage.png",
    "pill_clean": "resources/results/mvtec/pill/train/good/001.png",
    "pill_before": "resources/results/ip2p_eval_set/pill/test/contamination/002.png",
    "pill_after": "resources/results/ip2p_dpo_pill_eval_set/pill/test/contamination/002.png",
    "preservation_hole_before": "resources/results/ip2p_eval_set/pill/test/hole/003.png",
    "preservation_hole_after": "resources/results/ip2p_dpo_pill_eval_set/pill/test/hole/003.png",
    "preservation_imprint_before": "resources/results/ip2p_eval_set/pill/test/faulty_imprint/000.png",
    "preservation_imprint_after": "resources/results/ip2p_dpo_pill_eval_set/pill/test/faulty_imprint/000.png",
    "transfer_clean": "resources/results/output_heatmap/cross-defect-gen/hazelnut/input.png",
    "transfer_ours": "resources/results/output_heatmap/cross-defect-gen/hazelnut/hazelnut_0.png",
    "capsule_clean": "resources/results/general_problem/input.png",
    "capsule_ours": "resources/results/general_problem/capsule_transistor/capsule_2.png",
    "capsule_hazelnut": "resources/results/general_problem/capsule_hazelnut/capsule_0.png",
    "capsule_pill": "resources/results/general_problem/capsule_pill/capsule_1.png",
    "scratch_normal": "resources/results/mvtec/pill/train/good/000.png",
    "scratch_dpo_a": "resources/results/ip2p_dpo_pill_eval_set/pill/test/scratch/000.png",
    "scratch_dpo_b": "resources/results/ip2p_dpo_pill_eval_set/pill/test/scratch/002.png",
    "scratch_dpo_c": "resources/results/ip2p_dpo_pill_eval_set/pill/test/scratch/006.png",
    "transistor_clean_a": "resources/results/distillation/transistor__thermal_damage_burn_mark/input.png",
    "transistor_clean_b": "resources/results/distillation/transistor__snapped_terminal/input.png",
    "transistor_clean_c": "resources/results/output_heatmap/transistor/input.png",
    "transistor_defective": "resources/results/distillation/transistor__thermal_damage_burn_mark/generated.png",
    "distill_transistor_teacher": "resources/results/distillation/transistor__thermal_damage_burn_mark/mirage.png",
    "distill_pill_clean": "resources/results/distillation/pill__fractured_surface/input.png",
    "distill_pill_teacher": "resources/results/distillation/pill__fractured_surface/mirage.png",
    "distill_pill_ours": "resources/results/distillation/pill__fractured_surface/generated.png",
    "compare_pill_vanilla": "resources/results/distillation/pill__fractured_surface/vanilla.png",
    "distill_screw_clean": "resources/results/distillation/screw__peeling_plating/input.png",
    "distill_screw_teacher": "resources/results/distillation/screw__peeling_plating/mirage.png",
    "distill_screw_ours": "resources/results/distillation/screw__peeling_plating/generated.png",
    "compare_screw_vanilla": "resources/results/distillation/screw__peeling_plating/vanilla.png",
    "preference_clean": "resources/results/mvtec/pill/train/good/000.png",
    "preference_winner": "resources/results/dpo_train_images/pill/crack/winner/000.png",
    "preference_loser": "resources/results/dpo_train_images/pill/crack/loser/000.png",
    "general_source_transistor": "presentation/data/generalization_sources/transistor_general_0008.png",
    "general_source_tile": "presentation/data/generalization_sources/tile_general_0002.png",
    "general_source_hazelnut": "resources/results/distillation/hazelnut__surface_abrasions/mirage.png",
    "general_target_transistor": "resources/results/output_heatmap/cross-defect-gen/transistor/transistor_0.png",
    "general_target_wood": "resources/results/output_heatmap/wood/wood_0.png",
    "general_source_cable": "resources/results/distillation/cable__melted_insulation/mirage.png",
    "general_target_capsule_melted": "resources/results/general_problem/capsule_cable/capsule_2.png",
    "general_target_leather": "resources/results/output_heatmap/cross-defect-gen/leather/leather_0.png",
    "general_clean_leather": "resources/results/output_heatmap/cross-defect-gen/leather/input.png",
    "general_clean_wood": "resources/results/output_heatmap/wood/input.png",
    "general_clean_transistor": "resources/results/output_heatmap/cross-defect-gen/transistor/input.png",
}


def image_pdf(image):
    """Return a one-page PDF holding a PIL image (JPEG unless it has transparency)."""
    if JPEG_QUALITY is None or image.mode not in ("RGB", "L"):
        buffer = BytesIO()
        image.save(buffer, format="PNG")
        with pymupdf.open(stream=buffer.getvalue(), filetype="png") as wrapped:
            return wrapped.convert_to_pdf(), "lossless PNG pixels"
    buffer = BytesIO()
    image.save(buffer, format="JPEG", quality=JPEG_QUALITY, subsampling=0)
    with pymupdf.open() as doc:
        page = doc.new_page(width=image.width, height=image.height)
        page.insert_image(page.rect, stream=buffer.getvalue())
        return doc.tobytes(garbage=3, deflate=True), f"JPEG q{JPEG_QUALITY}, 4:4:4, full resolution"


def prepare_difference(name, clean_relative, generated_relative):
    """Mean absolute RGB difference, normalized per map, using thesis jet colors."""
    paths = [ROOT / clean_relative, ROOT / generated_relative]
    with Image.open(paths[1]) as im:
        size = im.size
        generated = np.asarray(im.convert("RGB"), dtype=np.float32) / 255.0
    with Image.open(paths[0]) as im:
        clean = np.asarray(im.convert("RGB").resize(size, Image.Resampling.LANCZOS),
                           dtype=np.float32) / 255.0
    difference = np.abs(generated - clean).mean(axis=2)
    maximum = float(difference.max())
    scaled = difference / maximum if maximum else difference
    heatmap = (colormaps["jet"](scaled)[..., :3] * 255).astype(np.uint8)
    pdf_bytes, encoding = image_pdf(Image.fromarray(heatmap))
    (ASSETS / f"{name}.pdf").write_bytes(pdf_bytes)
    return {
        "sources": [str(p.relative_to(ROOT)) for p in paths],
        "source_sha256": [hashlib.sha256(p.read_bytes()).hexdigest() for p in paths],
        "processing": f"Resize clean to generated {size[0]}x{size[1]} with Lanczos; mean RGB absolute "
                      "difference in [0,1]; divide by map maximum; matplotlib jet colors; " + encoding,
        "normalization_max": maximum,
        "interpretation": "Input/output difference, not a detector prediction or defect mask",
    }


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)
    manifest = {}
    for name, relative in SELECTION.items():
        source = ROOT / relative
        with Image.open(source) as image:
            image.load()
            if image.mode not in ("RGB", "L", "RGBA", "LA"):
                image = image.convert("RGB")
            pdf_bytes, encoding = image_pdf(image)
        (ASSETS / f"{name}.pdf").write_bytes(pdf_bytes)
        manifest[name] = {
            "source": relative,
            "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
            "processing": f"PDF container; {encoding}; no resizing or retouching",
        }
    differences = {
        "transistor_difference": (SELECTION["transistor_clean_a"], SELECTION["transistor_defective"]),
        "general_capsule_difference": (SELECTION["capsule_clean"], SELECTION["general_target_capsule_melted"]),
        "general_leather_difference": (
            "resources/results/output_heatmap/cross-defect-gen/leather/input.png",
            SELECTION["general_target_leather"]),
        "general_transistor_difference": (
            "resources/results/output_heatmap/cross-defect-gen/transistor/input.png",
            SELECTION["general_target_transistor"]),
        "general_wood_difference": ("resources/results/output_heatmap/wood/input.png",
                                     SELECTION["general_target_wood"]),
    }
    for name, (clean, generated) in differences.items():
        manifest[name] = prepare_difference(name, clean, generated)
    logo = ROOT / "template/universis.pdf"
    shutil.copyfile(logo, ASSETS / "unipd_logo.pdf")
    manifest["unipd_logo"] = {
        "source": "template/universis.pdf",
        "source_sha256": hashlib.sha256(logo.read_bytes()).hexdigest(),
        "processing": "Unmodified PDF copy",
    }
    seal = ROOT / "template/unipdbg_seal.pdf"
    shutil.copyfile(seal, ASSETS / "unipd_seal.pdf")
    manifest["unipd_seal"] = {
        "source": "template/unipdbg_seal.pdf",
        "source_sha256": hashlib.sha256(seal.read_bytes()).hexdigest(),
        "processing": "Unmodified PDF copy (black university seal, same asset as the thesis frontispiece)",
    }
    for name in ["openai", "google-color", "microsoft-color", "xai", "bfl", "alibaba-color"]:
        source = ASSETS / "brands" / f"{name}.svg"
        with pymupdf.open(source) as image:
            source.with_suffix(".pdf").write_bytes(image.convert_to_pdf())
        manifest[f"brand_{name}"] = {
            "source": str(source.relative_to(ROOT)),
            "source_url": "https://raw.githubusercontent.com/lobehub/lobe-icons/master/"
                          f"packages/static-svg/icons/{name}.svg",
            "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
            "processing": "SVG converted to vector PDF; logo proportions retained",
        }
    (ASSETS / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"Prepared {len(manifest)} assets in {ASSETS}")


if __name__ == "__main__":
    main()

