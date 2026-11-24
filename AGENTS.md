# AGENTS.md

This file describes the **anomaly-vad-thesis** project so that any AI coding
assistant (or human) can understand the context, conventions and workflow without
reading the whole conversation history. **Read this file first.**

**Last updated:** 23 November 2026. Keep this file current after relevant project changes
(see §6). Chapter sources and LaTeX labels take precedence over historical figure numbers.

---

## 1. Project overview

- **What it is**: the LaTeX source of a Master's thesis, written in English.
- **Title**: *Anomalous Image Generation: Frontier Model Distillation and Alignment
  Through Reinforcement Learning*.
- **Author**: Piai Luca (student id 2157195), Master's in Computer Engineering,
  University of Padova.
- **Supervisor**: Prof. Susto Gian Antonio.
- **Co-advisors**: Dr. Dalle Pezze Davide, Dr. Borsatti Francesco, Dr. Barusco Manuel.
- **Academic year**: 2025/2026.
- **Topic**: diffusion models for **visual anomaly detection (VAD)**, in particular
  **generating synthetic defect images** to improve traditional detection methods.
  The thesis also covers **preference alignment** (DPO adapted to diffusion models),
  which is why there are chapters about LLM fine-tuning and alignment.
- **Code repository**: the project code is at
  <https://github.com/luca037/anomaly-instruct-pix2pix>. Two helper notes live in
  `resources/`: `INFO.md` (technical notes for coding agents) and
  `Test 7 - Summary.md` (Italian summary of the pipeline).
- **Language / style**: written in English at a **B2 level**. The author is Italian.
  Keep the text simple, clear and concise. Do **not** use fancy or complicated words.

---

## 2. Repository layout

```
main.tex                  Root LaTeX file (documentclass, title, \input order)
refs.bib                  All BibTeX references
custom-symbols.tex        Custom LaTeX macros/symbols
unipd-thesis-modern.cls   Thesis class (do not edit unless necessary)
chapters/
  introduction.tex        Thesis introduction (drafted)
  chap1.tex               Chapter 1: "Diffusion Models"
  chap3.tex               Chapter 2 in the PDF: "Fine-Tuning and Alignment"
  chap2.tex               Chapter 3 in the PDF: "Visual Anomaly Detection"
  chap4.tex               Chapter 4: "Methodology: Anomaly InstructPix2Pix"
  chap5.tex               Chapter 5: "Experimental Results"
  conclusions.tex         Conclusions (not written yet)
  demo-*.tex              Template demo files (not included in the build)
docs/
  abstract.tex            English abstract (drafted)
  acknowledgments.tex     Unused placeholder (page excluded from build)
  cover.tex               Frontispiece: redefines \maketitle (see §3, "Frontispiece")
  secondcover.tex         Text on the second page
  glossary.tex            Glossary definitions
template/                 Class assets (logos, seals, language strings)
  unipdbg_seal.pdf        Black university seal used on the new frontispiece
  unipdbg.old.pdf         Pale watermark seal (class asset, not usable as cover logo)
  universis.pdf           Red "Università di Padova" wordmark (old cover logo)
img/
  chap1/ ... chap5/       Figures, **all in PDF format**
  drawings/               TikZ drawings from the template
resources/                Source papers (PDF), project notes and the MIRAGE CSV
scripts/                  Python helper scripts
presentation/             Beamer defense deck, assets, diagrams and speaker notes
src/anomaly_vad_thesis/   Empty Python package created by `uv init`
```

### ⚠️ Confusing file names (important)

`main.tex` includes the chapters in this order:

```latex
\input{chapters/chap1}   % Chapter 1: Diffusion Models
\input{chapters/chap3}   % Chapter 2: Fine-Tuning and Alignment
\input{chapters/chap2}   % Chapter 3: Visual Anomaly Detection
\input{chapters/chap4}   % Chapter 4: Methodology: Anomaly InstructPix2Pix
\input{chapters/chap5}   % Chapter 5: Experimental Results
```

So **`chap2.tex` is NOT chapter 2** in the PDF. Always rely on the chapter title
inside the file, not on the file number. The author plans to rename/renumber the
files eventually; do not reorganise them unless explicitly asked.

---

## 3. Thesis structure (current content)

### Introduction (`introduction.tex`)
Drafted on 30 October after approval of the outline. The unnumbered chapter has
four unnumbered sections: `Background and motivation`, `Objectives and proposed
approach`, `Contributions and scope`, and `Thesis organization`. It introduces
industrial data scarcity, frontier-generated training examples, the motivation
for a compact local Instruct-Pix2Pix editor, and targeted preference alignment.
Three contributions cover the implemented pipeline, evaluation, and the pill DPO
case study. Scope is seven training/four held-out categories and pill-only alignment.
The chapter roadmap uses existing LaTeX labels in PDF chapter order. Citations reuse
the existing VAD survey, MIRAGE, MVTec AD, Instruct-Pix2Pix, and Diffusion-DPO entries.
No numerical results or new theoretical methods are claimed in the introduction.
The roadmap is a compact paragraph; the three contributions are an enumerated list.
The introduction fits on printed pages 1--2 (about 720 words). Both pages were
visually checked after the final build; a `samepage` environment keeps the opening
method paragraph from leaving a single line at the foot of page 1. The build after
drafting had 67 pages; removing acknowledgments later reduced it to 65. The Chapter 5
figure-page layout is unchanged.

### Chapter 1 — Diffusion Models (`chap1.tex`)
- `1.1 Denoising Diffusion Probabilistic Models`
  - General DDPM introduction (forward/reverse process, model $\epsilon_\theta$).
  - `Training procedure` (spiral-manifold intuition, training algorithm).
  - `Inference: generating an image` (sampling algorithm, DDPM vs DDIM).
  - `Conditioning with CLIP` (CLIP text encoder, cross-attention idea).
  - `Classifier-free guidance`.
- `1.2 Latent Diffusion Models`
  - `The Latent Diffusion Model` (two-stage training, latent loss).
  - `Stable Diffusion 1.5` (VAE, UNet, text encoder, scheduler, cross-attention).
  - `Instruct-Pix2Pix` (training data generation, conditioning, loss, guidance).

### Chapter 2 — Fine-Tuning and Alignment (`chap3.tex`)
- `2.1 Introduction to fine-tuning`
  - `Fine-tuning large language models`
  - `Parameter-efficient fine-tuning` (adapters vs. LoRA).
  - `From fine-tuning to alignment`.
- `2.2 Preference-based Alignment`
  - `Proximal Policy Optimization (PPO)`.
  - `Direct Preference Optimization (DPO)` — includes the RLHF objective and the
    DPO loss with the implicit reward.
- `2.3 Preference Alignment for Diffusion Models`
  - `From DPO to Diffusion-DPO`.
  - `The Diffusion-DPO loss` — plus Figure `img/chap3/diffusion_dpo_loss.pdf`.

### Chapter 3 — Visual Anomaly Detection (`chap2.tex`)
- `3.1 Introduction to visual anomaly detection`
  - `Problem definition` (training objective, anomaly score).
  - `Why unsupervised`
  - `Challenges` (portability, complex conditions, subtle defects, data scarcity).
- `3.2 Diffusion Models for Visual Anomaly Detection`
  - `Reconstruction-based detection` (brief; not the thesis approach).
  - `Anomaly generation` (the thesis approach: synthetic defects).
- `3.3 Datasets`
  - `MVTec AD` (category grid + per-category statistics figures).
  - `MIRAGE` (pipeline, generated-defect grid, per-object statistics).

### Chapter 4 — Methodology: Anomaly InstructPix2Pix (`chap4.tex`)
- `4.1 Overview` (motivation: why Instruct-Pix2Pix; four-stage pipeline diagram
  `img/chap4/pipeline_overview.pdf`).
- `4.2 Dataset construction and prompt augmentation` ($7$ seen vs. $4$ unseen
  leave-one-out categories, DeepSeek $49\times$ prompt paraphrasing, synchronized
  pair preprocessing, $200$ DPO preference quadruples on `pill`, and the deliberate
  selection of defect types with both dot-preserving and dot-removing outputs).
- `4.3 Stage 1: Knowledge distillation` (full UNet fine-tuning, $8$-channel input,
  CFG conditioning dropout $p=0.05$, hyperparameters).
- `4.4 Stage 2: Preference alignment with Diffusion-DPO` (shared $(t, \epsilon)$
  sampling, $\beta_{\mathrm{DPO}}=5000$, implicit accuracy).
- `4.5 Stage 3: Defect generation, mask extraction, and filtering` (short prompts,
  difference heatmap + Otsu thresholding, OpenCLIP `ViT-bigG-14` filter).
- `4.6 Stage 4: Evaluation protocol` (KID, multi-class ResNet-34 defect
  classification, DRAEM U-Net anomaly localization & image-level detection), explicitly
  based on O2MAG (`rao2026onetomore`).

### Chapter 5 — Experimental Results (`chap5.tex`)
- `5.1 Experimental setup and computational cost`.
- `5.2 Qualitative evaluation of the distilled model` (comparison with vanilla IP2P
  and MIRAGE, difference heatmaps, cross-defect and leave-one-out generalization).
  All discussion text comes first, followed by Figures 5.1--5.4 on consecutive figure
  pages before §5.3. The four `[p]` environments are grouped at the end of §5.2, with
  `\clearpage` before/after the group. Images retain aspect ratio and are capped at
  `0.84\textheight` to leave room for captions. This layout was requested on 29 October;
  do not return these figures to interleaved positions without asking the author.
  The §5.2 opening was subsequently shortened to one sentence at the author's request
  to reduce the short text spill before the figure pages. The chapter introduction
  and §5.2.c opening were left unchanged. This single edit was sufficient: all §5.2
  discussion now fits on printed page 40, Figures 5.1--5.4 occupy pages 41--44, and
  §5.3 starts on page 45. No short continuation page remains (verified 29 October).
- `5.3 Quantitative evaluation of the distilled model` (all $11$ categories: $7$ seen
  + $4$ unseen; OpenCLIP filter stats, KID, ResNet-34 accuracy, DRAEM pixel &
  image-level metrics).
- `5.4 Preference alignment results on Pill` (training curves, qualitative comparison,
  red-dot preservation rates on seen & unseen defects).
- `5.5 Discussion and limitations`: source-object material/structure carried across
  defect transfers; MVTec/MIRAGE class mismatch and its effect on KID/classification;
  limited OpenCLIP verification; estimated Otsu masks; deliberately selected DPO
  defects; qualitative prompt sensitivity; modern transformer backbones and their
  resource trade-offs. See §11 for the accepted interpretation.
  It remains in Chapter 5, with three connected introductory paragraphs and five
  subsections (5.5.a--e): `Generalization across object categories`; `Mismatch between
  training and evaluation defects`; `Limitations of filtering and mask extraction`;
  `Preference alignment: scope and prompt sensitivity`; `Backbone capacity and modern
  alternatives`. OpenCLIP/Otsu are grouped together, as are DPO scope/prompt sensitivity.
  The introductory list was replaced with a synthesis of distillation, mixed
  generalization, and targeted preference alignment. Do not repeat measurements there
  or restore claims of guaranteed mask accuracy or untested causes of generalization.

### Abstract and remaining front matter

#### Frontispiece (cover page), 20 November 2026
- The author replaced the class cover (red `template/universis.pdf` wordmark, large
  watermark, left-aligned block) with the centred frontispiece used by the thesis of
  Capuzzo Daniele, `resources/Capuzzo_Daniele.pdf`. It is implemented in a new file,
  `docs/cover.tex`, which redefines `\maketitle`; `unipd-thesis-modern.cls` is
  **not** modified. `main.tex` inputs it in the preamble (before the title data) and
  now sets the two separate strings `\thesisHeader{Department of Information
  Engineering}` and `\degreeProgramme{Master's Degree in Computer Engineering}`.
- Layout: black university seal 4.2 cm, `UNIVERSITY OF PADUA`, uppercase department,
  degree programme, title, then `Supervisor:`/`Co-supervisor:` in the left column and
  `Candidate:`/`Student ID:` in the right column, and `ACADEMIC YEAR 2025/2026` at the
  bottom. All baselines match the reference PDF to about 0.3 pt; the page has no
  watermark and the supervisor/co-supervisor universities are not printed.
- The seal is `template/unipdbg_seal.pdf`: a 4.2 cm, essentially 1200 dpi PDF wrapping
  of the seal bitmap extracted from the reference PDF (black ink cropped to its
  bounding box). The class asset `template/unipdbg.old.pdf` is the same seal but in a
  very pale watermark version, so it cannot be used on the cover.
- Implementation notes: the cover geometry needs `headsep=0pt` and `footskip=0pt`
  (`includefoot` otherwise ends the text area above the academic-year line), and
  `\raggedbottom` plus `\parskip=0pt` inside a local `\begingroup`; without them the
  page is vertically justified and the `\vspace` values drift. Do not move these
  settings outside the group, because they would change pagination of the whole thesis.
- Consequence: the old cover overflowed the academic-year line onto a second page. The
  clean build is now **63 pages** (previously 65); front matter is cover, second
  cover, ToC (2 pages), abstract, so printed page 1 of the Introduction is PDF page 6.
- Table of contents: the first entry sat close to the "Contents" title because the
  class set the chapter afterskip to `0cm` immediately before `\tableofcontents`.
  On 20 November the author first reported the ToC gap; the value is now `0.9cm`.
  It must be changed **inside** the `{...}` group around `\tableofcontents`, because
  that makes it local to the ToC. Do **not** add a `\titlespacing` call outside the
  group to "restore" it: an earlier attempt did that and set `0cm` for every chapter
  opening, which the author rejected. Verified afterwards by pixel-comparing the
  chapter-opening pages (9, 21, 27, 33, 45) with the previous build: identical.

- Conclusions remain pending; the introduction and English abstract are drafted.
- The acknowledgments page was removed from the build on 30 October at the author's
  request. The acknowledgments block (page break, contents entry, and command call)
  was removed from `\backmatter` in `unipd-thesis-modern.cls`. The unused placeholder
  `docs/acknowledgments.tex` and its helper command remain; do not re-enable the page.
- English abstract drafted on 30 October after approval of a four-paragraph outline:
  data scarcity and frontier-model access limits; MIRAGE-based distillation into
  Instruct-Pix2Pix with prompt augmentation, estimated masks and filtering;
  evaluation on seven seen/four held-out MVTec categories with mixed generalization;
  focused pill Diffusion-DPO case study (red-dot preservation 38.5% to 96%). It is
  self-contained, without citations or figure references, and does not claim
  universal defect transfer or alignment success.
  The draft is 281 words and fits on one page (front-matter page vii); its compiled
  layout was visually checked on 30 October.
  The author removed `docs/sommario.tex` on 30 October because only the English
  abstract is wanted. The `\abstractpage` command in `unipd-thesis-modern.cls`
  now loads only `docs/abstract`; the Italian inclusion and its page break were
  removed. Do not restore the Italian abstract.
- Chapters 4 and 5 contain the methodology, populated quantitative tables, and the
  qualitative figures listed in §10. The qualitative localization placeholder was
  deliberately removed; do not recreate it or plan a prediction script for it.
- The worked OpenCLIP example was computed earlier, but is **not currently included**
  in Chapter 4 and its generated PDF is absent. Its scripts and input/score files remain.

---

## 4. Build toolchain and workflow

### LaTeX (LuaLaTeX + biber)

The document uses **LuaLaTeX** and **biber** (biblatex, backend=biber, default
numeric style). Build with `latexmk`. **Always clear `latex_out/` before compiling**:

```bash
cd /Users/lucapiai/Documents/git/anomaly-vad-thesis
rm -rf latex_out && mkdir -p latex_out
latexmk -lualatex -interaction=nonstopmode -outdir=latex_out main.tex
```

Notes:
- The `boondox` font package must be installed for `\mathbb{E}` / `\mathbb{R}` to
  work (the class uses `mathalfa` with `bb=boondox`). It is currently installed.
- If `latexmk` fails with **stale-state errors** (`\BKM@entry`, "invalid character",
  undefined citations, `main.bcf-SAVE-ERROR`), it is almost always leftover files in
  `latex_out/`. Solution: delete `latex_out/` and rebuild. A reliable fallback is the
  manual sequence:
  ```bash
  lualatex -interaction=nonstopmode -output-directory=latex_out main.tex
  biber latex_out/main
  lualatex -interaction=nonstopmode -output-directory=latex_out main.tex
  lualatex -interaction=nonstopmode -output-directory=latex_out main.tex
  ```
- Having an editor with automatic compilation (e.g. **vimtex**) open while building can
  cause spurious errors or files being touched during the build. Prefer to close it
  while an agent is building.
- A successful build ends with `exit: 0` and no `undefined` citations/references.
- `latex_out/` is git-ignored.
- If LuaLaTeX fails with `no writeable cache path`, it needs access to its font
  cache. Use the normal tool approval mechanism when sandbox restrictions cause this.
- Latest verified build (20 November 2026, after the new frontispiece):
  exit `0`, **63 pages**, no undefined citations/references. Remaining warnings are
  unchanged font/character ones plus `Underfull \vbox` messages that predate the
  cover work. Page count is a dated baseline, not a fixed requirement.
- Earlier verified build (30 October 2026, after removing acknowledgments):
  exit `0`, **65 pages**, no undefined
  citations/references and no oversized-float warnings. Other font/layout warnings
  remain; this is not a warning-free
  build. The two-page difference comes from the frontispiece change (§3), which no
  longer spills the academic-year line onto a second page.
- A vimtex-triggered concurrent build corrupted an auxiliary file during the
  acknowledgments change. After the author closed vimtex, a clean rebuild succeeded;
  the PDF ends with the bibliography and has no acknowledgments contents entry.

### Python (uv)

Python tooling is managed with **uv** (installed via Homebrew). The environment lives
in `.venv/` (git-ignored). Dependencies: `numpy`, `matplotlib`, `pymupdf`, and
`open-clip-torch` (with PyTorch/torchvision) for the optional OpenCLIP computation.

```bash
uv add <package>          # add a dependency
uv run python script.py   # run a script in the project environment
uv run python -c "..."    # quick inline scripts
```

The `.gitignore` currently ignores `src`, `uv.lock`, `pyproject.toml`,
`.python-version` and `AGENTS.md`, so those exist locally but are not committed.

### Extracting figures / data from papers

`resources/` contains the source PDFs. Use **PyMuPDF** (`import pymupdf`) to extract
figures as **vector PDFs** (crop the page region with `show_pdf_page` and save as
`.pdf` into `img/chapN/`). Never insert raster images if a vector extraction is
possible, and remember that **all thesis figures must be PDF**.

Available source papers:
- `latentDiffusionModel.pdf` — Rombach et al., *High-Resolution Image Synthesis with
  Latent Diffusion Models* (LDM / Stable Diffusion).
- `instructPix2Pix.pdf` — Brooks et al., *InstructPix2Pix*.
- `DiffusionDPO.pdf` — Wallace et al., *Diffusion Model Alignment Using DPO*.
- `A survey on RGB, 3D, and multimodal approaches for unsupervised industrial image
  anomaly detection.pdf` — Lin et al., *Information Fusion* 2025 (used for VAD).
- `MIRAGE.pdf` — Hu et al., *MIRAGE* (synthetic anomaly generation).
- `mvtec_ad.pdf` — Bergmann et al., *MVTec AD* (dataset paper).
- `o2mag.pdf` — Rao et al., *One-to-More: High-Fidelity Training-Free Anomaly
  Generation with Attention Control*, arXiv:2603.18093 (2026); evaluation reference.
- `sd-3.pdf` — Esser et al., *Scaling Rectified Flow Transformers for
  High-Resolution Image Synthesis*, arXiv:2403.03206 (2024); Stable Diffusion 3
  text-to-image architecture/scaling paper, not an instruction-editing model paper.
- `FLUX.1.pdf` — *FLUX.1 Kontext: Flow Matching for In-Context Image Generation
  and Editing in Latent Space*, arXiv:2506.15742 (2025). This is specifically the
  Kontext paper, not a technical report for FLUX.2 Klein.
- `Qwen_Image.pdf` — *Qwen-Image Technical Report*, arXiv:2508.02324 (2025);
  general architecture/editing reference. Use the official model card for claims
  specific to `Qwen/Qwen-Image-Edit-2511`.

### Helper scripts

- `scripts/plot_diffusion_dpo_loss.py` — recreates the Diffusion-DPO loss surface
  figure with the thesis notation ($\Delta_\theta^w$, $\Delta_\theta^l$). Run with
  `uv run python scripts/plot_diffusion_dpo_loss.py`; output is
  `img/chap3/diffusion_dpo_loss.pdf`.
- `scripts/plot_mvtec_stats.py` — per-category statistics of MVTec AD (grouped bars
  with a log scale + defect groups). Run with
  `uv run python scripts/plot_mvtec_stats.py`; output is
  `img/chap2/mvtec_statistics.pdf`.
- `scripts/split_mvtec_figure.py` — extracts Figure 2 of the MVTec paper, splits it into
  three downsampled strips (textures, objects 1, objects 2) and saves them under
  `img/chap2/`. Run with `uv run python scripts/split_mvtec_figure.py`.
- `scripts/plot_mirage_stats.py` — per-object statistics of the MVTec split of MIRAGE
  (images, defect groups and unique prompts), parsed from
  `resources/mvtec_generation_tracking.csv`. Run with
  `uv run python scripts/plot_mirage_stats.py`; output is
  `img/chap2/mirage_statistics.pdf`.
- `scripts/plot_mirage_grid.py` — grids with one generated defect per MVTec category
  from the MIRAGE HuggingFace dataset (images downloaded on first run). Produces the
  landscape 5x3 `img/chap2/mirage_examples.pdf` and the portrait 3x5
  `img/chap2/mirage_examples_vertical.pdf`. Run with
  `uv run python scripts/plot_mirage_grid.py`.
- `scripts/plot_pipeline_overview.py` — generates the four-stage pipeline diagram
  `img/chap4/pipeline_overview.pdf`. Run with
  `uv run python scripts/plot_pipeline_overview.py`.
- `scripts/plot_dpo_preference_pairs.py` — generates the 3x5 DPO preference quadruple
  grid across the 5 `pill` defect types (`img/chap4/dpo_preference_pairs.pdf`). Run with
  `uv run python scripts/plot_dpo_preference_pairs.py`.
- `scripts/plot_otsu_mask_extraction.py` — generates the 3x4 Otsu mask extraction figure
  (`img/chap4/otsu_mask_extraction.pdf`) from `resources/results/mask_extraction/`.
  `IMAGE_SIZE` controls quality vs. PDF size. Run with
  `uv run python scripts/plot_otsu_mask_extraction.py`.
- `scripts/plot_dpo_pill_comparison.py` — generates the 3x4 SFT-vs-DPO comparison grid
  on `pill` (`img/chap5/dpo_pill_comparison.pdf`) from `resources/results/ip2p_eval_set/`,
  `resources/results/ip2p_dpo_pill_eval_set/`, and `resources/results/mvtec/pill/train/good/`.
  `IMAGE_SIZE` at the top controls quality vs. PDF size. Run with
  `uv run python scripts/plot_dpo_pill_comparison.py`.
- `scripts/plot_dpo_defect_full_grid.py` — generates two separate 5x5 PDFs for one `pill`
  defect (`DEFECT`, default `contamination`): `img/chap5/dpo_<defect>_sft_full.pdf` and
  `img/chap5/dpo_<defect>_dpo_full.pdf`, placed side-by-side via minipages in LaTeX.
  `HIGHLIGHT_IDXS` selects bordered thumbnails (SFT red, DPO green); `IMAGE_SIZE`
  controls quality vs. PDF size. Run with `uv run python scripts/plot_dpo_defect_full_grid.py`.
- `scripts/plot_dpo_training_curve.py` — generates the two-panel Diffusion-DPO training
  loss and implicit accuracy figure (`img/chap5/dpo_training_curve.pdf`) from
  `resources/results/wandb/dpo_history.csv`. Run with
  `uv run python scripts/plot_dpo_training_curve.py`.
- `scripts/plot_comparison_seen.py` — generates the 7x4 qualitative comparison grid
  across the 7 seen categories (`img/chap5/comparison_seen.pdf`) from
  `resources/results/distillation/`. `SELECTED` and `IMAGE_SIZE` at the top control
  defect choice and resolution. Run with `uv run python scripts/plot_comparison_seen.py`.
- `scripts/plot_difference_heatmaps.py` — generates the 4-block stochastic generation +
  difference heatmap figure (`img/chap5/difference_heatmaps.pdf`) from
  `resources/results/output_heatmap/`. `IMAGE_SIZE` controls quality vs. PDF size. Run
  with `uv run python scripts/plot_difference_heatmaps.py`.
- `scripts/plot_cross_defect.py` — generates the 4-block cross-defect generalization
  figure (`img/chap5/cross_defect_generalization.pdf`) from
  `resources/results/output_heatmap/cross-defect-gen/`. Run with
  `uv run python scripts/plot_cross_defect.py`.
- `scripts/plot_leave_one_out.py` — generates the 4-block leave-one-out unseen category
  figure (`img/chap5/leave_one_out_unseen.pdf`) for `wood`, `carpet`, `capsule`, and
  `metal_nut` from `resources/results/output_heatmap/`. Run with
  `uv run python scripts/plot_leave_one_out.py`.
- `scripts/plot_clip_filter_stats.py` — generates the two-panel OpenCLIP rejection rate
  bar chart (`img/chap5/clip_filter_stats.pdf`) from
  `resources/results/clip_filter_out.txt` (percentages only). Run with
  `uv run python scripts/plot_clip_filter_stats.py`.
- `scripts/plot_generalization_problem.py` — generates
  `img/chap5/generalization_problem.pdf` using the same four-block layout as
  `plot_cross_defect.py` (whose image-loading/heatmap helpers it imports). Inputs:
  `resources/results/general_problem/input.png` shared by the four sibling folders
  `capsule_{cable,pill,hazelnut,transistor}/`, each containing `prompt.txt` and
  `capsule_{0,1,2}.png`. These folders are not nested under `capsule_cable/`.
  `IMAGE_SIZE=320` controls resolution. Run from the repository root with
  `.venv/bin/python scripts/plot_generalization_problem.py`.
- `scripts/compute_clip_filter_example.py` — optional CPU inference for the example in
  `resources/results/filtering_example/`, using `ViT-bigG-14` /
  `laion2b_s39b_b160k`. Saves full-precision results and provenance to `scores.json`.
  Uses the remote script's **training transform** (`RandomResizedCrop`) with seed
  `12345` reset before the pair. This does not replay a full remote run's RNG state.
  Weights require roughly 10 GB and are downloaded into ignored `.cache/open_clip/`;
  that cache is currently empty, so do not assume weights are still installed.
- `scripts/plot_clip_filter_example.py` — redraws the optional worked example from
  `scores.json` without loading weights; output would be
  `img/chap4/clip_filter_example.pdf` (currently absent and not included in the thesis).
  The example's three comparisons are `0.268 < 0.732`, `0.200 < 0.800`, and
  `0.495 < 0.505`, giving rejection for that seeded preprocessing. See the input
  directory's `README.md` for reproducibility limitations.

---

## 5. Writing style and conventions

### Prose
- English, **B2 level**: short sentences, simple vocabulary, no fancy wording.
- **Concise paragraphs.** Avoid long walls of text.
- It is fine to reuse wording from the source papers.
- Explain symbols when first introduced.
- Use British/American spelling consistently (mostly British: "behaviour",
  "localise/localisation" appear alongside "localization" — be consistent within a
  section).
- Chapter 4 was standardized to American spelling (`behavior`, `labeled`, `distill`,
  `localization`, `center`). Do not undo it; preserve the style within other sections.

### Structure
- Use `\section` / `\subsection` for larger parts.
- Mixed use of `\paragraph{...}` for short run-in headings, by file:
  - `chap1.tex` (Diffusion): both `\subsection` and many `\paragraph`.
  - `chap2.tex` (VAD chapter): only `\subsection`.
  - `chap3.tex` (Fine-Tuning chapter): mostly `\subsection`, a couple of `\paragraph`.
- When editing a section, follow the heading style already used in that section.
- **Table of contents depth**: `\setcounter{tocdepth}{3}` in `main.tex` hides
  `\paragraph` entries. Do not raise it to 4 unless asked.

### Math and notation
- Vectors/matrices: `\mathbf{x}`. Noise: `\pmb{\epsilon}`.
- Probabilities/normal: `\mathcal{N}(\mathbf{0}, \mathbf{I})`.
- `\argmax` is defined in `custom-symbols.tex`; use `\arg\min` for the minimum
  (there is no `\argmin` macro).
- `\Lloss` is `\mathcal{L}`.
- Notation by topic:
  - Diffusion: $x_0$ (clean sample), $x_t$ (noisy sample), $\epsilon_\theta$ (denoiser),
    $z_t$ (latent), $T$ / $t$ (timesteps).
  - Alignment (LLMs): $\pi_\theta$ (policy), $\pi_{\mathrm{ref}}$ (reference),
    $x$ (prompt), $y_w$ / $y_l$ (winning/losing response), $\beta$ (KL weight),
    $\sigma$ (logistic function).
  - Diffusion-DPO: $c$ (prompt/condition), $x_0^w$ / $x_0^l$ (preferred/dispreferred
    image), $\epsilon_\theta$ / $\epsilon_{\mathrm{ref}}$, $\Delta_\theta^w$ /
    $\Delta_\theta^l$ (error changes).
  - VAD: $x$ (image), $f$ (model), $\theta$ (parameters), $s$ (anomaly score).

### Figures
- **Always PDF.** Put them in `img/chapN/`.
- Use `\includegraphics` with a sensible width (`0.65\textwidth` is common for
  standalone panels, `\textwidth` for wide diagrams).
- Reference figures with `Figure~\ref{...}` and give a `\label{fig:...}`.
- Raster pre-views (PNG) are only for the agent to inspect; never insert them.

### Citations
- Biblatex with `\cite{key}` only (numeric style, sorted alphabetically).
- Add every new reference to `refs.bib`.
- For very standard claims, cite surveys/overview papers rather than a long list.
  The author is fine with citing only one survey for general background.

### Files
- Do **not** reorganise chapters, rename files, or move content between files unless
  explicitly asked. The author manages the file structure manually.
- Write edits in place with targeted edits, not full-file rewrites, unless asked.

---

## 6. Working protocol (how the author wants to collaborate)

1. **Proposal first.** For any non-trivial writing task, present a **proposal/outline
   first** (structure, content, equations, references, open questions) and wait for
   approval before writing. Do not silently produce large amounts of prose.
2. **Ask targeted questions** when the scope is ambiguous (placement, length, level of
   detail, citations).
3. When writing a section: read the relevant source paper(s), extract the key facts,
   write concisely, add BibTeX entries, then build.
4. **Always build after editing** and confirm: `exit: 0`, no undefined
   citations/references, expected page count. Clear `latex_out/` first.
5. Keep the chat responses **concise**. Summarise what changed and any caveats; do not
   paste large LaTeX blocks back unless asked.
6. If a figure is requested, try to extract it as a PDF; if that is not possible, say
   so and let the author do it.
7. The author reviews the text afterwards and makes his own edits (structure, wording,
   figures). Respect those edits on later turns.
8. **Keep `AGENTS.md` up to date as part of relevant work.** Record accepted decisions,
   useful experimental observations, new scripts/data/figures/references, removals,
   build information, and outstanding issues. Update existing entries instead of
   leaving contradictory statuses. Distinguish verified facts from hypotheses and
   unresolved review concerns. Do not wait for the author to request maintenance.

---

## 7. References — key entries by topic

| Topic | BibTeX keys |
|---|---|
| Diffusion (DDPM / DDIM) | `ho2020denoising`, `song2020denoising` |
| Latent diffusion / Stable Diffusion | `rombach2022high` |
| CLIP / DALL-E / VQGAN / LSGM | `radford2021learning`, `ramesh2021zero`, `esser2021taming`, `vahdat2021score` |
| Cross-attention | `vaswani2017attention` |
| Classifier-free guidance | `ho2022classifier` |
| Instruct-Pix2Pix / Prompt-to-Prompt / GPT-3 | `brooks2023instructpix2pix`, `hertz2022prompt`, `brown2020language` |
| Transfer learning / BERT / instruction tuning | `zhuang2021comprehensive`, `devlin2019bert`, `wei2022finetuned`, `ouyang2022training` |
| PEFT (adapters, LoRA) | `houlsby2019parameter`, `hu2022lora` |
| RLHF / DPO / PPO | `christiano2017deep`, `stiennon2020learning`, `rafailov2023direct`, `schulman2017proximal`, `bradley1952rank` |
| Diffusion-DPO | `wallace2023diffusion` |
| VAD survey / MVTec / MIRAGE | `lin2025survey`, `bergmann2019mvtec`, `hu2026mirage` |
| Metrics / downstream models | `binkowski2018demystifying`, `he2016deep`, `ronneberger2015unet`, `zavrtanik2021drem`, `otsu1979threshold`, `lin2017focal`, `wang2004image`, `cherti2023reproducible`, `deepseek2024v3` |
| Evaluation protocol (O2MAG) | `rao2026onetomore` |
| Modern generation/editing backbones | `esser2024scaling`, `blackforest2025kontext`, `bfl2026flux2klein`, `qwen2025image`, `qwen2025imageedit2511` |
| General diffusion intuition | `welch2026illustrated` |

(There are also a few leftover quantum-computing references at the top of `refs.bib`
from the original template: `doi:10.1126/sciadv.1500838`, `parisi2002physical`,
`Ender2023parityquantum`, `10.1088/1367-2630/ad313e`. They are unused.)

---

## 8. Known issues / gotchas

- **File naming mismatch** (see §2): `chap2.tex` = chapter 3, `chap3.tex` = chapter 2.
- **`\mathbb` needs boondox.** If it is missing, either install `boondox` or use
  `\mathbf{R}` / `\mathcal{E}` temporarily. Prefer installing the font.
- **Stale `latex_out/`** causes weird `latexmk` errors; always clear it.
- **vimtex / auto-compile** can interfere with agent builds.
- `\paragraph` entries are intentionally hidden from the ToC (`tocdepth=3`).
- `main.tex` currently orders the chapters as `chap1`, `chap3`, `chap2`, `chap4`, `chap5`.

---

## 9. Pending / future work

- Temporary agent-switch checkpoint: `TMP_AGENT_HANDOFF.md` (18 November 2026)
  summarizes the current presentation, workflow and evidence caveats. Current
  sources and this file take precedence over that dated handoff.
- Refine the first defense presentation draft in `presentation/` through image
  selection and timed rehearsals. The author approved starting the visual draft on
  15 November; it now contains fifteen slides and a 10:00 run-of-show. See §13
  for source files, build instructions, evidence limits, and pending design choices.
- Review and refine **Chapter 4** (`chapters/chap4.tex`, *Methodology: Anomaly
  InstructPix2Pix*) and **Chapter 5** (`chapters/chap5.tex`, *Experimental Results*).
- Resolve the specific review questions recorded in §§11--12; do not treat them as fixed
  or silently change experimental protocols/results.
- Work through the **Figure & Table Creation Roadmap** in §10 one item at a time:
  decide which figures to keep, drop, or add, and generate each vector PDF under
  `img/chap4/` and `img/chap5/`.
- Review the drafted **English abstract** and **thesis introduction**, and write the
  **conclusions**. The motivation for Instruct-Pix2Pix is included in the introduction.
  The author no longer plans to add a discussion of the preliminary FLUX.2 Klein
  LoRA experiment.
- `chap2.tex` (VAD chapter) has MVTec AD + MIRAGE dataset subsections, both with
  figures ( decide whether to keep the 5x3 `mirage_examples.pdf` or switch to the 3x5
  `mirage_examples_vertical.pdf`).
- The `src/anomaly_vad_thesis/` package is currently empty (created by `uv init`); it
  may be used for experiment code later.

---

## 10. Figure & Table Creation Roadmap (Chapters 4 & 5)

We will go through these figures and tables **one by one**, decide whether to keep,
modify, merge, or drop each item, and build reproducible Python scripts in `scripts/`
that output vector PDFs into `img/chap4/` and `img/chap5/`.

### Chapter 4 — Methodology (`chapters/chap4.tex`)

| Status | ID & LaTeX label | Description | Data needed from remote server / repo |
|---|---|---|---|
| `[x]` Drafted | **Fig 4.1** `fig:pipeline` (`img/chap4/pipeline_overview.pdf`) | High-level 4-stage pipeline diagram (Distillation, Alignment, Generation & Filtering, Evaluation). | Generated by `scripts/plot_pipeline_overview.py` (review with author; tweak or redraw if needed). |
| `[x]` Done | **Fig 4.2** `fig:dpo-pair` (`img/chap4/dpo_preference_pairs.pdf`) | 3x5 grid of DPO preference quadruples across all 5 `pill` defect types: Clean input $c_I$ (top) $\mid$ Winner $x_0^w$ (middle, green border) $\mid$ Loser $x_0^l$ (bottom, red border). | Generated by `scripts/plot_dpo_preference_pairs.py` from `resources/results/dpo_train_images/` and `resources/results/mvtec/pill/train/good/`. |
| `[x]` Done | **Fig 4.3** `fig:generation-masks` (`img/chap4/otsu_mask_extraction.pdf`) | 3x4 illustration of automatic mask extraction across `hazelnut/cut`, `tile/crack`, and `transistor/chipped_edge`: Clean input $I_{\mathrm{in}}$ $\mid$ Generated defect $I_{\mathrm{gen}}$ $\mid$ Jet difference heatmap $D(u,v)$ $\mid$ Binary Otsu mask $M(u,v)$. | Generated by `scripts/plot_otsu_mask_extraction.py` from `resources/results/mask_extraction/`. |

### Chapter 5 — Experimental Results (`chapters/chap5.tex`)

#### Tables to populate

| Status | ID & LaTeX label | Description | Data needed from remote server |
|---|---|---|---|
| `[x]` Done | **Tab 5.1** `tab:compute-cost` | GPUs, steps/epochs, wall-clock time, and peak VRAM for Stages 1–4. | Extracted from W&B runs into `resources/results/wandb/` (RTX A6000 48 GB, SFT 6h07m, DPO 43.6m). |
| `[x]` Done | **Tab 5.2** `tab:kid` | Per-category $\mathrm{KID} \times 1000$ across all 11 categories (7 Seen + 4 Unseen + Means) for Vanilla IP2P vs. Distilled (Ours). | Populated from `resources/results/eval_scores/{vanilla,distilled}/kid.txt`. |
| `[x]` Done | **Tab 5.3** `tab:classification` | Per-category multi-class ResNet-34 top-1 accuracy (%) on real MVTec test defects across all 11 categories (Vanilla IP2P vs. Distilled). | Populated from `resources/results/eval_scores/{vanilla,distilled}/anomaly-classification.txt`. |
| `[x]` Done | **Tab 5.4** `tab:localization-pixel` | Per-category pixel-level DRAEM localization metrics (`P-AUROC / P-AP / P-F1 / P-AUPRO`) across all 11 categories (Vanilla IP2P vs. Distilled). | Populated from `resources/results/eval_scores/{vanilla,distilled}/anomaly-localization.txt`. |
| `[x]` Done | **Tab 5.5** `tab:localization-image` | Per-category binary image-level detection metrics (`I-AUROC / I-AP / I-F1`) across all 11 categories (Vanilla IP2P vs. Distilled). | Populated from `resources/results/eval_scores/{vanilla,distilled}/anomaly-localization.txt`. |
| `[x]` Populated | **Tab 5.6** `tab:alignment` | Red-dot preservation on `pill`: seen 46.4% (58/125) to 100% (125/125); unseen 25.3% (19/75) to 89.3% (67/75); overall 38.5% to 96%. | Author-provided values are in LaTeX. The author has updated the unseen header to 3 defect types; §5.4.a lists faulty imprint, pill type, and wrong color. |
| `[x]` Done | **Tab 5.7** `tab:defect-prompt-mapping` | Seven selected MVTec defect labels, exact evaluation prompts, and related same-category MIRAGE concepts. Three close matches, one approximate match, three missing close/single counterparts. | Full 56-entry, 11-category configuration saved at `resources/results/mvtec_eval_prompts.json`, copied from `eval/json/mvtec_eval_prompts.json` in the code repo. MIRAGE names checked against `resources/mvtec_generation_tracking.csv`; these annotations are semantic comparisons, not recorded original mapping provenance. |

#### Figures to create (and evaluate whether to keep/drop/add)

| Status | ID & LaTeX label | Description | Data needed from remote server |
|---|---|---|---|
| `[x]` Done | **Fig 5.1** `fig:before-after` (`img/chap5/comparison_seen.pdf`) | 7x4 qualitative comparison grid across all 7 seen categories: Clean input $\mid$ Vanilla IP2P $\mid$ Distilled (Ours) $\mid$ MIRAGE. | Generated by `scripts/plot_comparison_seen.py` from `resources/results/distillation/`. |
| `[x]` Done | **Fig 5.2** `fig:heatmap-examples` (`img/chap5/difference_heatmaps.pdf`) | 4-block grid (`hazelnut`, `leather`, `screw`, `transistor`): Clean input + prompt card (left) and 3 independent generated defects (top) with their pixel difference heatmaps $D(u,v)$ (bottom). | Generated by `scripts/plot_difference_heatmaps.py` from `resources/results/output_heatmap/`. |
| `[x]` Done | **Fig 5.3** `fig:cross-defect` (`img/chap5/cross_defect_generalization.pdf`) | Cross-defect generalization + difference heatmaps across `hazelnut`, `leather`, `pill`, and `transistor` (3 variations each). | Generated by `scripts/plot_cross_defect.py` from `resources/results/output_heatmap/cross-defect-gen/`. |
| `[x]` Done | **Fig 5.4** `fig:leave-one-out` (`img/chap5/leave_one_out_unseen.pdf`) | Zero-shot defect generation + difference heatmaps on the 4 unseen categories (`wood`, `carpet`, `capsule`, `metal_nut`), 3 variations each. | Generated by `scripts/plot_leave_one_out.py` from `resources/results/output_heatmap/`. |
| `[x]` Done | **Fig 5.5** `fig:clip-filter-stats` (`img/chap5/clip_filter_stats.pdf`) | Two-panel bar chart of OpenCLIP rejection percentages across the 11 categories (a) and top rejected defect classes $\ge 2\%$ (b), showing percentages only. | Generated by `scripts/plot_clip_filter_stats.py` from `resources/results/clip_filter_out.txt`. |
| Dropped by author | Former localization placeholder `fig:localization-masks` | Placeholder, caption, label, and chapter reference removed on 27 October 2026. No generation script was implemented; the author does not plan to add this figure. | Do not restore. The old box hard-coded "Figure 5.8"; that number no longer identifies the removed figure. |
| `[x]` Done | **Fig 5.6** `fig:dpo-training-curve` (`img/chap5/dpo_training_curve.pdf`) | Diffusion-DPO training loss $\Lloss_{\mathrm{DPO}}$ and implicit accuracy $\mathrm{Acc}_{\mathrm{implicit}}$ over the 750 steps. | Generated by `scripts/plot_dpo_training_curve.py` from `resources/results/wandb/dpo_history.csv`. |
| `[x]` Merged | **Fig 5.7** `fig:dpo-full-comparison` | One figure environment with a shared detailed caption: contamination top, hole bottom; SFT left and DPO right; all 25 outputs per defect/model. Matching indices identify the same input within each comparison. | Reuses the four `img/chap5/dpo_{contamination,hole}_{sft,dpo}_full.pdf` assets generated with `scripts/plot_dpo_defect_full_grid.py`. No new composite PDF/script is needed. Replaces the two former figure labels `fig:dpo-contamination-full` and `fig:dpo-hole-full`; use the new label for references. |
| `[x]` Done | **Fig 5.8** `fig:generalization-problem` (`img/chap5/generalization_problem.pdf`) | Four 2x4 blocks: the same clean capsule, the prompt and source category, three generations, and three difference heatmaps. Source categories: cable, pill, hazelnut, transistor. Neutral borders; heatmaps normalized independently. | Generated by `scripts/plot_generalization_problem.py` from `resources/results/general_problem/`. Included in §5.5 with a reference from the cross-category limitation. |

---

## 11. Accepted observations and remaining review questions (updated 28 October 2026)

### Interpretation to preserve when editing

- **Qualitative distillation (§5.2.a):** vanilla IP2P fails to produce realistic
  defects in the seven-category examples shown in Figure `fig:before-after`.
  Fine-tuned outputs resemble MIRAGE across several object/texture categories,
  providing qualitative evidence of successful distillation. Avoid claiming the
  architecture can never generate defects or is inherently too small/powerless.
- **Generation diversity (§5.2.b):** the closing sentence now emphasizes that one
  clean image and instruction can yield different defect patterns for downstream
  training. Describe Figure 5.2 as qualitative evidence of diversity, not a measured
  claim of high variance or proof of which architectural/training choices cause alignment.
  The heatmap description was also softened: changes are often concentrated around
  visible defects, but may extend elsewhere on the object/background. Do not restore
  the former claims of strict correspondence or near-zero background changes.
- **Cross-category transfer (§5.5):** a transferred defect can carry material or
  structural information from its source object. The capsule/transistor example
  becomes metallic. Arbitrary object--defect combinations are not reliable; select
  instructions carefully. Successful examples do not establish universal transfer.
- **Evaluation class mismatch (§5.5):** MIRAGE and MVTec defects have no one-to-one
  correspondence, rather than no semantic overlap at all. The author selected the
  mapping manually by meaning/visual appearance; some classes require general or
  manually specified instructions. An unfamiliar instruction may yield a familiar
  training defect or an almost unchanged input (identity-like response). This affects
  both KID and the classifier's supervision. The thesis explicitly attributes the low
  Table 5.3 accuracies mainly to this mismatch, as the author's interpretation, not
  a quantitatively isolated causal effect. Section 5.3.c now links directly to §5.5.b
  (`sub:Discussion defect mismatch`) to explain the low absolute accuracies next to
  the results. Keep exact prompt strings in the mapping table.
- **OpenCLIP limitation (§5.5, cross-reference in §5.3.a):** visual inspection of both
  vanilla and distilled outputs found incorrect generations accepted by the filter.
  A scratch instead of the requested hole can pass; an acceptance rate of 98.8% is
  not a correctness/realism rate. The anomaly prompt includes the requested class,
  but rejection requires all three comparisons, so inconsistency is not reliably
  detected. Do not claim incorrect defects can never be rejected. The author found
  the filter more useful for nearly unchanged outputs. Exact identical embeddings
  would tie and pass the strict comparisons; random preprocessing matters.
- **Estimated masks (§4.5.b):** preserve the softened wording: conditioning helps
  retain input structure but does not guarantee unchanged background pixels.
  Difference/Otsu masks are estimated training labels and can include off-defect
  changes (such as altered pill speckles), not verified pixel-perfect ground truth.
- **Localization results (§5.3.d):** the closing discussion interprets the consistent
  localization/detection improvements instead of repeating table values. It describes
  generated images and estimated masks as useful supervision, including for categories
  excluded from generator training. Detector performance does not directly establish
  Otsu mask accuracy; that stronger claim was removed from this subsection.
- **KID results (§5.3.b):** the discussion summarizes trends instead of repeating
  table values. KID improves for all seen categories; unseen results improve for
  capsule/carpet but worsen for wood/metal_nut, so the unseen mean worsens despite
  the improved overall mean. Preserve this distinction when describing generalization.
- **Computational cost (§5.1):** the text after Table 5.1 explains the relative
  costs instead of repeating measurements: distillation dominates generator training
  time, DPO is shorter but uses more memory for policy/reference and winner/loser
  processing, and generation has a much smaller memory footprint. Keep the numerical
  values in the table and preserve the reference to the distillation hyperparameters.
- **Metrics (§4.6):** KID's unbiasedness does not imply low variance on small samples.
  AP is a recall-increment-weighted precision average; P-F1 and I-F1 are maxima
  over binarization thresholds. Table 4.1 uses wrapped `tabularx` columns for readability.
- **DPO dataset (§4.2.c):** both candidates come from the same distilled checkpoint
  subsequently used to initialize policy/reference. This is consistent with standard
  DPO (`rafailov2023direct`); human ranking supplies new supervision. The five defect
  types were chosen deliberately because both dot-preserving and dot-removing outputs
  could be collected. "add scratches to the surface" was excluded because suitable
  winners were extremely rare, not because improvement was impossible.
- **DPO scope and prompts (§5.5):** the experiment makes an existing desirable
  behavior more consistent; it does not establish correction for defects without
  suitable sampled winners. During exploratory sampling, "add a hole" retained
  red dots more often than "add a hole to the pill". This is a qualitative observation,
  not a measured effect from a controlled ablation. Its cause is unknown; an appeal
  to plain-pill priors would be a hypothesis, not a finding.

### Modern-backbone discussion added to §5.5

- The final generic §5.5 sentence was replaced by three paragraphs under
  subsection `Backbone capacity and modern alternatives`: compact SD1.5 U-Net versus SD3,
  FLUX.1 Kontext / FLUX.2 Klein 4B, and Qwen-Image-Edit-2511; and resource trade-offs.
  The preliminary-trial sentence was subsequently removed at the author's request.
  The five bibliography entries are
  listed in §7. Older family papers and current model cards are cited separately.
- Architecture alone does not establish better industrial defect generation; separate
  reported general image/prompt improvements from results measured in this thesis.
  Larger backbones increase weight memory/full-tuning costs, but inference latency
  also depends on steps, precision, resolution, and distillation.
- Official sources checked: `https://huggingface.co/black-forest-labs/FLUX.2-klein-4B`
  describes a 4B rectified-flow transformer supporting generation/editing; the
  step-distilled variant uses 4 inference steps. The BFL launch article is
  `https://bfl.ai/blog/flux2-klein-towards-interactive-visual-intelligence`.
  `https://huggingface.co/Qwen/Qwen-Image-Edit-2511` lists a 20B model and describes
  improvements in editing consistency/geometric reasoning. Cite official cards for
  version-specific claims rather than attributing them to older family papers.
- The author confirms an exploratory distillation trial with **FLUX.2 Klein 4B,
  LoRA, and only hazelnut/pill**, but on 28 October decided not to add its details or
  results to the thesis. The sentence promising further discussion was removed from
  §5.5.e; do not restore that promise or invent outcomes. The general discussion of
  modern backbones and LoRA remains. Historical implementation notes are in
  `resources/INFO.md`.

### Review questions still requiring confirmation

These were identified in the chapter review but were **not resolved** by the prose edits:

- **Localization train/test overlap:** the public `eval/unet_utils/data_loader.py`
  inspected during review collects real anomalies for the 10% training branch from
  MVTec `test/`, and evaluation also reads `test/`, without an exclusion in the loader.
  Verify the exact server code/data split used for the reported experiments before
  drawing conclusions about unseen-test performance. Do not silently change results.
- **DPO error normalization:** the implementation averages squared errors over latent
  channels/spatial dimensions, while Chapter 4 writes summed squared norms. The
  normalization matters with the stated beta of 5000. Also define batch size `B`.
- **Split terminology:** one seven-category training run with four categories held
  out together is not leave-one-out cross-validation. Existing terminology remains;
  changing it across chapters requires an agreed consistency pass.
- **Evaluation reproducibility:** clarify validation-set construction and separation,
  generation counts/guidance scales, and pixel-metric aggregation/AU-PRO FPR limit.
  Project notes specify per-defect pixel metrics averaged per object and FPR limit 0.3.
- **DPO defect naming:** Chapter 4 says `hole` while Chapter 5/figures say `insect bore
  hole`; confirm intended naming. The previous unseen-type header discrepancy was
  corrected by the author: Table 5.6 now says 3 unseen types for the 75 samples.
- Other overview/qualitative wording still makes strong claims about mask accuracy
  (the §5.5 introduction has been revised),
  and memory figures vary between about 5 GB and 3.5 GiB. Reconcile against measured
  settings in a future review; do not undo the author's independent edits.

---

## 12. Chapter 5 review (28 October 2026; correction status tracked below)

The chapter was reviewed against its saved evaluation logs, DPO training history,
plotting scripts, and a fresh PDF build. Thesis text was not changed during the review;
subsequent approved corrections are marked below.
Fresh build: exit 0, 69 pages, no undefined citations/references. The earlier PDF had
been older than the author's latest source edits, so always inspect a current build.

- **Numerical audit:** KID/category classification/localization values largely match
  the saved logs; all reported macro means agree with the displayed category values
  to their stated precision. One small inconsistency: vanilla `metal_nut`
  classification shows 30.10% with 28/93 correct, but 28/93 rounds to 30.11%.
  The saved log itself says 0.3010, so distinguish the rounded log value from the
  exact accuracy implied by its counts before correcting.
- **Filter averaging:** 1.2% is the unweighted category-average rejection rate
  (about 1.17% from counts). The pooled rate is 759/43,520 = about 1.74% (1.7% in
  the log). Clarify the average in §5.3.a rather than presenting 1.2% as pooled.
- **Heatmap wording (§5.2.b), corrected:** the strong correspondence/background
  claims were replaced with the author's approved, qualified description. A remaining
  caption clarification is that heatmaps are independently normalized in the plotting
  scripts; colors cannot be compared as absolute difference magnitudes across panels.
- **DPO curve caption (Fig 5.6):** implicit accuracy compares winner/loser error
  changes relative to the reference, not their absolute denoising errors. Near-100%
  accuracy concerns preference training, not a held-out generation-success rate.
  The plotting script corrects trailing accumulation batches every 13th step before
  EMA smoothing; with that correction the EMA is about 98.5% at step 150, so the
  caption's early near-100% observation is consistent with the plotted curve.
- **Red-dot scoring (§5.4.b):** document how preservation was assessed, whether a
  correct defect was also required, and whether evaluation inputs/prompts/seeds
  overlap preference construction. The 5 seen / 3 unseen type counts and displayed
  preservation fractions are now internally consistent.
- **Unresolved protocol issues:** the real-anomaly train/test separation and misuse
  of "leave-one-out" described in §11 still require resolution. The qualitative
  attribution of transfer to particular source categories does not establish a
  causal explanation without an ablation.
- **Presentation:** Table 5.1's global resize makes its text small. The oversized
  Figures 5.1--5.4 were subsequently grouped after the §5.2 text and given a maximum
  image height on 29 October. Check the current build for float warnings after layout
  changes; the earlier review found oversize warnings of about 16.4, 1.6, 13.6, 13.6 pt.
  The PDF image assets themselves were not regenerated.
- **Minor prose/scope:** Chapter 5 mixes American `localization` with British
  `behaviour`/`labelled`; choose one style without changing literal prompt strings.
  "rather than because there was no room for improvement" is unnecessary in the
  DPO scope paragraph. The final FLUX promise has been removed at the author's request;
  no further discussion of the preliminary experiment is planned.
  Also verify whether the §5.1 bf16/TF32/compile claim applies to every stage.

---

## 13. Defense presentation (updated 18 November 2026)

- **Style refinement requested:** before refining individual slides, the author
  wants a smoother, calmer visual style, rounded corners, smaller text, and a
  softer modern font. Research references: SimplePlus/Metropolis Beamer themes
  and Google Fonts Nunito Sans/Manrope. Avenir Next is already installed locally.
  The author accepted a warm near-white background, charcoal text, muted teal
  accents, moderate rounding, and smaller/lighter headings (proposed reduction
  about 15--20%). After approving the two-slide trial, the author requested applying
  the style to all nine slides on 16 November. The full deck now uses this style.
  The author suggested Libron (`https://github.com/nicoverbruggen/libron`) as the
  font candidate. Its README provides desktop TTF builds and its SIL OFL 1.1 license
  permits embedding. It is a reading-oriented serif font derived from Readerly/
  Newsreader, so it would give a more literary character than the earlier sans-serif
  options. The author approved Libron Regular headings with Avenir Next
  labels. Desktop Libron v0.32 (four unmodified TTFs) is now bundled in
  `presentation/fonts/Libron/` with its original SIL OFL licence and a README recording
  the official release URL and archive SHA-256. Avenir Next is loaded from macOS,
  using its Medium face for label emphasis; it is not redistributed. The preview
  PDF embeds both fonts, but rebuilding on another computer requires Avenir Next.
- **Historical style trial:** `presentation/style-preview.pdf` contains the cover and editing
  diagram with a warm `F8F8F4` background, charcoal text, muted teal accents, thinner
  connectors, soft filled model boxes, and 0.18 cm image-corner rounding. Titles use
  Libron Regular (26 pt cover, 19 pt slide heading); labels use Avenir Next. Editable
  sources are `style-preview.tex` and `style-theme.tex`. Build from the repository
  root with `bash presentation/build_style.sh`; it clears only `build-style/` and
  leaves the main `slides.pdf` in place. Trial build verified:
  exit 0, two pages, no layout/undefined/missing-character/font warnings, both fonts
  embedded. Both rendered pages were inspected and contain no text beyond the page
  boundaries. This is a historical sample: its cover still includes a hazelnut
  image. The author subsequently requested an image-free cover for the actual deck.
  The shared approved style now lives in `theme.tex`; `style-theme.tex` is a small
  compatibility wrapper for the historical trial source.
- **Current cover (21 November, official-template layout):** the author supplied
  the university presentation template (`resources/Nuovo template presentazione
  ENG.pptx` plus a screenshot) and asked for slide 1 to follow it. The cover is now
  a text-only frontispiece: **red university wordmark** at the top (4.60 cm, the
  same `unipd_logo` asset as the footer; the black seal is left as a commented
  alternative in `slides.tex`), then `UNIVERSITY OF PADUA` (10.5 pt), department
  (10.5 pt, 0.45 cm below) and degree programme (12 pt, 0.55 cm below), the title
  in two lines (Libron 11 pt), then a two-column block with
  `Supervisor:`/`Co-supervisors:` (three names, tabular-aligned) on the left and
  `Candidate:`/`Student ID:` on the right (9.5 pt), and `ACADEMIC YEAR 2025/2026`
  centred at the bottom (9 pt). The template's `Final Report` line was removed at
  the author's request (21 November) to give the heading block more room, and the
  three heading lines were spaced out (0.45/0.55 cm) because they were too close.
  Positions were derived from the PPTX shape geometry (EMU/914400 x 1.2 = cm on the
  16 x 9 cm canvas) and then checked against the screenshot. The 5 cm UniRed cover
  line was removed here (it remains on the heading and thanks slides).
  `prepare_assets.py` still copies `template/unipdbg_seal.pdf` to
  `assets/unipd_seal.pdf` for the commented seal variant; that shared asset now
  stores black ink plus an alpha mask (white keyed out, mid-tones boosted with a
  gamma of 0.55) so it can sit on the warm deck background. The thesis frontispiece
  uses the same file on white and was rebuilt unchanged (63 pages). Do not add an
  experimental image to the first slide.
- **Slide 2 refinement (16 November):** six transistors on two conveyor belts, three
  above and three below a central inspection model. Five healthy items have green
  borders and upper-right check marks; one synthetic damaged-package image at top
  right has a red border and cross. Three existing clean photographs are reused for
  five healthy items. `diagrams/inspection.tex` contains editable belts and marks.
  The follow-up refinement removes all green arrows and the middle-left text,
  shifts the damaged transistor left, and places its labelled difference map beside
  it on the top belt. Its border and cross use saturated red `E02525`, with thicker
  strokes for visibility. A further refinement makes all seven images (six products
  and the heatmap) equally sized, with the map labelled simply "Heatmap".
  The latest refinement reduces all images to 1.55 cm square, raises the belts,
  and shifts the lower middle transistor left to x=6 cm. A 2 cm square model block
  at x=9.2 cm occupies the gap between it and the lower right transistor. This
  increases separation above the goal text. The diagram leaves space for "The goal of VAD" and
  the sentence "Train an inspection model to identify defective products and locate
  defective regions within each image." This wording emphasizes training, leading
  into the data-scarcity challenge on slide 3. Conveyor belts use blue `72C3E8`, and
  the model uses yellow `FFD36D`, both with black borders; the author explicitly
  preferred stronger contrast here over the softer original diagram colors.
  The heatmap uses the same defective/clean pair. No new libraries or data downloads
  were required. The latest request adds six bright blue outward arrows from the model to
  every transistor, plus a separate red arrow from the defective image to its
  heatmap. No arrow goes directly from the model to the heatmap. Curved links route
  around the images/check marks. A native TikZ magnifying-glass symbol sits inside
  the square model above its two-line label; it needs no external image/library.
- **Slide 3 refinement (16 November):** title `The challenge: scarce defect images`.
  A short left-side paragraph explains that training requires defect examples,
  while normal images are easier to collect and defective examples are rare and
  varied. A smaller schematic bar chart sits on the right, using the same clean/
  damaged transistor pair as slide 2 instead of hazelnuts. Each example is now a
  three-image overlapping stack. The on-slide "Schematic illustration" label was
  removed at the author's request. Bar heights and repeated stack images remain
  illustrative, with no numerical counts. This introduces why supervised inspection training is difficult and
  motivates synthetic data on the following slide; it does not assert that
  ordinary classification training is inherently easy.
- **New slide 4, "The usual approach: normal images only" (23 November):** inserted
  after the scarcity slide at the author's request. `diagrams/normal_only.tex`
  copies the slide-3 layout: bold "Learning only normality" heading and three short
  statements (most VAD methods train only on normal images; anything different from
  learned normality is flagged; subtle/unusual defects can still be missed, which
  leads into generation). Same schematic chart, but the defective bar, "Few" label
  and photo stack are faded by a `Background` wash (opacity 0.55) and covered by one
  large `E02525` cross (6 pt, round caps). A `transparency group` scope made the
  faded content disappear in the rendered PDF, so do not reintroduce it. The cross
  means "not used for training", not that defects do not exist. Timing: new slide
  25 s, slide 3 reduced from 45 to 35 s; total 10:00. All later slides shift by one
  (comments in `slides.tex` and notes headings renumbered).
- **Slide 5 (formerly 4) refinement (16 November):** vertical pipeline on the left: clean
  transistor plus illustrative "Add thermal damage" instruction, image editor,
  recorded generated defect. Right: slide 3's chart with an amber synthetic segment
  filling the defective bar to the normal bar's height. Real/generated portions
  are separately labelled. This is a conceptual data-augmentation illustration,
  without measured counts or claims that exact class balance is optimal. The footer
  introduces realistic image/video generation and additional training examples.
  The latest layout scales the two visuals to 78% and raises them to reserve a
  separate lower text area. It has a bold Libron "A possible solution" heading
  above the two-line explanation. The editor block is smaller and lower within
  the pipeline, leaving long straight input-arrow segments after the rounded turns.
  Inputs are now prompt on the upper left and clean image on the upper right.
  A heatmap of the same size sits to the right of the generated defect, with arrows
  from both clean and generated images into it. The clean-image link routes along
  the right edge of the pipeline, clear of the model and chart. It is the same
  recorded pairwise difference map as slide 2, not a detector prediction.
  The pipeline and histogram are shifted apart by 0.40 cm each within the scaled
  scope, increasing their horizontal gap without changing their sizes.
  Video is background context, not an experimental method here; realism does not
  guarantee correct industrial defects or downstream usefulness. Google's Veo
  overview was checked on 16 November; sources and caveats are in speaker notes.
- **New slide 5 (16 November):** `Which model can we use?`, after generation and
  before distillation. `diagrams/model_access.tex` contains seven selected rows:
  OpenAI/GPT Image, Google/Gemini (Nano Banana), Microsoft/MAI Image,
  SpaceXAI/Grok Imagine, BFL/FLUX.2 [pro] (proprietary); BFL/FLUX.2 [klein] 4B
  and Alibaba/Qwen-Image-Edit-2511 (open weights, Apache 2.0). This is a selected
  model-family/variant table, not a ranking, market-share count, or industrial
  quality benchmark. Company marks come from LobeHub's icon collection, with
  original SVGs, licence and provenance in `assets/brands/`; the build converts
  them to vector PDFs and records their hashes/URLs in the manifest. The xAI
  mark represents Arena's SpaceXAI-labelled Grok provider. Footer explains that
  independent fine-tuning requires weight access, without ruling out proprietary
  provider customization services. Access checked against Arena and official
  FLUX/Qwen cards on 16 November. The following slide compares estimated weight memory.
  Existing slides after generation shift forward by one; notes and timings updated.
  Preview contact-sheet height now adapts to slide count.
  The latest styling highlights each full table row with stronger coral `FF9F94`
  (proprietary) or green `82DCA5` (open weights), with dark access labels. These
  replace the pale backgrounds and separate access-word badges. The author expects
  a low-quality projector: prioritize visible, stronger colours and dark text in
  subsequent refinements rather than the original very soft colour treatment.
- **Slide 6, weight memory (updated 17 November):** author approved uniform 16-bit
  weight estimates, initially six models, with stock Stable Diffusion 1.5
  replacing Instruct-Pix2Pix in this comparison. `diagrams/model_memory.tex` shows
  bright amber bars and green SD bar, on a linear 0--120 GB scale.
  A bright green downward arrow and "Our choice" label highlight the SD 1.5 bar.
  Full generation pipeline estimates: FLUX.2 dev 112.6 GB; Qwen Image Edit 2511 57.7; FLUX.2 Klein
  9B 34.7; FLUX.1 Kontext dev 33.7; Klein 4B 16.0; SD 1.5 2.1. These include the
  denoiser, text/vision encoders and VAE, at two bytes per floating-point element.
  They are approximate weight footprints, not measured/minimum inference VRAM.
  Activations/runtime overhead are excluded; offloading/quantization are not
  modelled. SD 1.5 is explicitly the editor's text-to-image backbone, not itself
  an instruction editor or the measured thesis checkpoint. Do not mix these bars
  with the later measured 3.5 GiB allocation. Nano Banana is excluded: public
  parameter count/weight size is unavailable, so no teacher-size bar can be justified.
  `estimate_model_memory.py` uses pinned HF API file metadata in
  `data/model_memory/model_{0..7}.json`; it excludes duplicate/alternative formats
  (including SD non-EMA), normalizes FP32 files to 16-bit, and writes `estimates.json`
  and `diagrams/model_memory_bars.tex`. The build runs this script offline.
  On 17 November, the author requested keeping all six and adding BAGEL and
  OmniGen2, rather than replacing FLUX entries. They contribute about 29.4 GB and
  15.6 GB respectively; eight bars remain sorted by size. Added snapshots
  `model_6.json`/`model_7.json`, counting BAGEL's main EMA+AE files once and all
  OmniGen2 transformer/MLLM/VAE components (FP32 source normalized to 16-bit).
  Public metadata and small-range OmniGen2 MLLM/VAE header checks support this
  calculation; data README records the details. Plot height is now 3.5 cm rather
  than 4.3 cm, with narrower bars and compact labels. Two short explanatory lines
  below contrast open weights with footprint and identify SD 1.5 as our backbone.
  The bright green "Our choice" arrow remains above SD. No checkpoint installed. File
  headers are included but negligible at 0.1 GB rounding. Some gated checkpoint
  component encodings are inferred from layout/size, not independently verified
  tensor-by-tensor; this limitation is documented in the data README and notes.
  Five public small-range header checks are recorded in `verified_headers.json`.
  Parameter-count suffixes omit auxiliary encoders; hence Klein 9B's total exceeds
  Kontext's. Source metadata only was fetched; no model weights installed.
  The deck now has twelve slides; draft timing is 9:50 after shortening generation
  to 60 seconds and distillation to 75 seconds. Timing still needs rehearsal.
- **Audience and scope:** at most ten minutes, for supervisors plus many
  non-specialist family members/friends. Favor large real images, simple diagrams,
  and very short labels. Avoid dense tables, equations, complete thesis grids, or
  an extended model leaderboard. The first draft is English, following the thesis;
  the author has not confirmed the final spoken/slide language or official template
  requirements. The university logo was copied unchanged from `template/universis.pdf`.
- **Deliverable:** `presentation/slides.pdf`, fifteen 16:9 slides. Story: title; VAD;
  scarce defective data; traditional normal-only training; instruction-guided generation; model access; estimated weight memory; MIRAGE-based distillation
  through saved teacher examples; two visual comparisons; preference-learning illustration; pill alignment results;
  generalization examples and transfer problems; the remaining quantitative
  evaluations; limitations and future work; thanks. The run-of-show totals 10:00 (was 9:45
  after the slide-12 insertion; new slide 4 added 0:15 net). Timing is a rehearsal target, not
  a measured delivery duration.
- **Editable source:** `presentation/slides.tex`, `theme.tex`, and twelve TikZ files
  in `diagrams/` (`other_tests.tex` added 21 November). Beamer/TikZ follows the author's approved tool choice. The running
  hazelnut is deliberately repeated to connect the explanation. There are no
  overlays or live demos; each PDF page is one slide. Short source notes are hidden
  in the Beamer source; `speaker_notes.md` contains a draft script, pacing, sources,
  and interpretation notes. `README.md` explains editing and build commands.
- **Assets:** `prepare_assets.py` wraps forty-three unmodified experimental PNGs in PDF
  containers, computes five derived difference heatmaps, copies the university logo and converts six brand SVGs to vector PDFs. Original
  photographs are not retouched. The heatmap uses the thermal-damage transistor's
  clean image resized to 512x512 with Lanczos, mean RGB absolute input/output
  difference, normalization by its own maximum, and the thesis's jet colormap.
  `assets/manifest.json` records original paths and SHA-256 hashes. Selected data:
  `distillation/hazelnut__insect_bore_hole` and `tile__chipped_edge`; pill evaluation
  contamination index `001` for SFT/DPO and its matching clean input; cross-defect
  hazelnut output `0`; transistor-to-capsule output `2`. Some higher-index original
  preference inputs (for example pill `061.png`) are absent locally; do not silently
  substitute a different source input into a preference pair.
- **Build:** from the repository root run `bash presentation/build.sh`. It uses the
  existing `.venv` for PyMuPDF, NumPy, Pillow and Matplotlib, prepares assets,
  clears only `presentation/build/`,
  compiles with LuaLaTeX/latexmk, and copies the PDF to `presentation/slides.pdf`.
  Fonts: Libron Regular for titles and Avenir Next for labels, with Medium for
  emphasis. `build/`, `build-style/` and `preview/` are locally ignored. Run
  `.venv/bin/python presentation/render_preview.py` for PNG slide previews and a
  contact sheet. This workflow does not modify or rebuild the thesis.
- **Verified presentation build (23 November, new normal-only slide 4):** exit 0,
  fifteen pages, no overfull/undefined/missing-character warnings; slide 4 inspected.
  Rebuilt the same day after the slide-13 table restyle: same result, slide 13 inspected.
  Slide numbers in older entries below predate this insertion (add one from slide 4 on).
- **Earlier build (21 November, new "What else we measured" slide):**
  exit 0, fourteen pages, no layout/undefined/missing-character/font warnings; contact
  sheet and the new slide inspected. Earlier build (18 November, thanks slide): exit 0,
  thirteen pages, no layout/undefined/missing-character/font warnings, Libron and
  Avenir Next embedded, all pages visually inspected. This is the presentation
  baseline, separate from the 63-page thesis baseline in §4.
- **Evidence limits:** slide 2's checks/cross illustrate desired inspection
  decisions, not measured predictions. Its heatmap is input/output difference,
  not a detector prediction or ground-truth defect mask. Slide 3's imbalance bars
  are schematic, without counts.
  The short prompt on slide 4 illustrates the selected concept rather than quoting
  its original generation prompt. Distillation adapts pretrained Instruct-Pix2Pix;
  it does not train a new architecture or transfer the teacher's weights directly.
- **Slide 7 distillation redesign (17 November):** the author approved replacing
  the old teacher-to-student strip and phone-memory chart with a two-branch
  conceptual diagram. Left: four normal-image stacks in a 2x2 grid, prompts below.
  The latest refinement scales the diagram to 84%, leaving a larger separate
  two-line explanation below. Prompts use orange `FFAB58`, distinct from the
  yellow teacher. A plus sign groups normal images and prompts; one shared input
  arrow reaches the fork towards the two model branches, replacing separate links.
  Top: Google mark + Nano Banana to matching saved MIRAGE output stacks; bottom:
  Instruct-Pix2Pix to matching student-output stacks. Both connect to “Learn from
  teacher examples”, with a green feedback arrow updating only our model.
  Teacher generation is explicitly performed beforehand, not during every update.
  The learning block is deliberately not labelled pixel loss: actual fine-tuning
  predicts noise on noised MIRAGE target latents conditioned on source/prompt.
  Output thumbnails illustrate learned behavior, not literal training-step tensors.
  Fixed order in all grids: transistor/thermal damage, pill/fractured surface,
  screw/peeling plating, hazelnut/insect bore hole. All clean/MIRAGE/student
  files were already present in `resources/results/distillation/`; no data needed
  from the author. Seven extra PDF-wrapped images complete the existing assets.
  Visual QA found `screw__surface_corrosion/generated.png` contains a tile, not
  a screw. The diagram therefore uses the valid matched `screw__peeling_plating`
  input/MIRAGE/student set. Do not use the corrupted corrosion triplet without
  checking/replacing its generated image; the source files were left unchanged.
  Repeated backing cards are schematic, not distinct samples. Model boxes/arrows
  use bright yellow, green and blue with visible borders. Source notes and timing
  remain 75 seconds. The removed phone chart is no longer in the deck; preceding
  weight-memory slide provides the size motivation. Do not restore the phone
  comparison without a request or claim tested iPhone execution. Historical
  measurement remains 3.5 GiB GPU allocation, not complete phone-process RAM.
- **Slide 8 comparison refinement (17 November):** pill/fractured surface and
  screw/peeling plating replace hazelnut/tile, continuing the exact matched sets
  from slide 7. Two added vanilla image assets complete the four columns. Headers:
  Input; Our starting point (before training); Our model (after training);
  MIRAGE (teacher), with the Google icon beside the teacher label. “Before training” means
  before thesis-specific fine-tuning of pretrained IP2P; “after training” means
  after distillation, not DPO. Photos reduced to 2.65 cm square to fit multiline
  headers; stronger green outlines retain emphasis on the trained student.
  Latest styling: Google mark is inline after "teacher" inside parentheses.
  Starting-point images have saturated red `E02525` borders, trained outputs green,
  and MIRAGE outputs yellow `FFD36D`, matching the Nano Banana block on slide 7.
  All three output columns use 1.5 pt borders for projector visibility.
  All eight images were visually inspected against local source triplets and
  vanilla outputs; no mismatched object/category assets are used.
- **Slide 9 (formerly 8) restyle (23 November):** the author approved a less cramped
  layout: images 2.20 cm (was 2.65) with border boxes at +/-1.16 cm; headers on a
  common baseline (11 pt Ink main line, 8.5 pt Muted subtitle; "Input" has an empty
  subtitle); orange `FFAB58` prompt chips straddling the lower edge of each input
  image, "Add a fractured surface" / "Add peeling plating" (short illustrative
  wording of the Fractured Surface / Peeling Plating requests, as on slide 10); and
  a 10.5 pt takeaway line, "After training, our model produces defects similar to
  the teacher's." Border colours and column order unchanged. A header-level green
  "Distillation" arrow ("Our starting point -> Our model") was tried on 23 November
  and removed at the author's request: the slide is cleaner without it. Do not re-add
  it, and never draw image-to-image arrows here (they would imply the vanilla output
  is transformed into ours).
- **New slide 9, preference optimization (17 November):** inserted before alignment
  results (now slide 10). `diagrams/preference.tex` shows a normal pill + crack
  instruction, our distilled model, two actual training candidates, human choice,
  “Learn from preferences” and a student-update arrow. The latest revision puts
  preferred/rejected stacks side by side under “Preference training set” and
  “Human choice”. Model-to-set arrow reads “Generate candidates”; both our model
  and the saved dataset feed the learning block below, with a separate green
  feedback arrow returning to the model. Backing cards are repeated copies of
  the actual example pair, not new samples. Inputs remain unchanged. The model
  block now reads “Our model” with “Instruct-Pix2Pix” below, matching slide 7's
  typography, colour and block dimensions.
  The latest layout reduces the preference diagram from 87% to 78% scale,
  recentres it and raises its lower edge to increase space above the explanation.
  The explanatory text keeps its existing font size.
  Actual metadata row:
  `dpo_train_images/pill/crack/{winner,loser}/000.png`, matched to
  `mvtec/pill/train/good/000.png`; full prompt `<style1>add a crack to the pill`,
  shortened on slide. Three added assets `preference_{clean,winner,loser}` preserve
  original pixels. Preferred candidate retains the dot pattern; rejected loses
  most of it, though a few dots remain. Defect appearance also differs, so do not
  describe the pair as a controlled pattern-only comparison. It is offline DPO
  from manually labelled pairs, not human choice during each update or a live RL
  rollout. Frozen reference/noise loss are omitted from the high-level diagram.
  Separate evaluation examples stay on slide 10. Split the former 90-second
  alignment slot into 45-second method and 45-second results slides; total 9:50
  remains a draft target. Deck now twelve slides, without additional timing margin.
- **Slide 10 preservation-results redesign (18 November):** author approved two
  side-by-side groups of three selected evaluation outputs, with 38.5% before
  and 96% after alignment prominently below. `diagrams/preservation_results.tex`
  now renders each example as a three-card stack to suggest the larger evaluation
  set. Backing cards repeat the same image schematically; they are not additional
  distinct samples. Front images are 1.95 cm to leave space for the stack offsets.
  The slide uses matched hole/003, contamination/001 and faulty_imprint/000 outputs. The
  pre-alignment selection includes one preservation success and two failures;
  the three aligned examples preserve the pattern. Small defect captions map
  corresponding positions. A green Diffusion-DPO arrow connects the aggregate
  percentages. Shared label: “Red-dot pattern preserved”; footer explicitly states
  200 generated images evaluated per model and selected examples shown. These
  selected thumbnails do not estimate the proportions; the percentages summarize
  the full evaluation across five seen/three unseen DPO defect concepts. Same
  source/defect, not confirmed identical noise seeds. The large normal-input image
  and “Dots removed/retained” labels were removed. Four additional asset files
  cover hole/imprint before/after; contamination reuses the existing pair.
  Notes were rewritten around aggregate results, maintaining the 45-second slot.
- **Slide 11 redesign (18 November):** “Generalizing to new combinations” has
  four rows: hazelnut Insect Bore Hole → leather_0; tile Deep Scratches → wood_0;
  cable Melted Insulation → capsule_cable/capsule_2; hazelnut Surface Abrasions →
  cross-defect transistor_0. The first two clearer examples are above the two
  problematic examples, separated by a light rule. Capsule_2 is the third generated
  image requested by the author; it replaces the former exploded-transistor row.
  No prompts or separate test-setting terminology appear on slide. Left labels
  now specify only the defect (Insect hole, Deep scratches, Melting, Surface
  abrasions); source-to-target category wording was removed at the author's
  request. All twelve photos/maps are 1.40 cm square.
  Source images illustrate learned concepts, not image-reference conditioning.
  The cable source is local MIRAGE melted_insulation; hazelnut hole reuses the
  existing insect-bore-hole teacher image. No new downloads were needed for these.
  Previously downloaded transistor general_0008 (now unused) and tile general_0002
  remain in `presentation/data/generalization_sources/` with provenance. Deep
  Scratches is a tile concept in the tracking CSV, not hazelnut.
  `prepare_assets.py` computes five maps including the earlier inspection map.
  Capsule map now uses the capsule_cable output; new leather map uses its matching
  clean input. Each is mean RGB absolute clean-target/output difference, clean
  resized to output dimensions, per-map max normalization and jet colours. Source
  hashes and processing are in the manifest. These are not detector predictions.
  Three new image assets and one new map added. Notes retain seen/held-out
  distinctions and identify top/bottom quality grouping as qualitative, not measured.
- **Alignment/generalization:** slide 10's pill images are evaluation examples,
  not the actual preference-training pair. The 38.5% to 96% figure is aggregate
  red-dot preservation, not overall defect correctness. Slide 11 mixes new defect
  pairings and held-out objects visually; notes retain the distinction without
  naming separate settings in the talk. Its source photos illustrate concepts,
  not conditioning images. Do not label the examples a general intelligence
  benchmark or evidence of universal physically valid transfer.
- **Slide 13 (formerly 12), "What else we measured" (21 November, restyled 23 November):**
  summarizes the evaluations not shown in the talk, to show that the thesis tests
  more than the qualitative examples. Values: image realism (KID x1000, 200 to 143),
  defect classification (ResNet-34 top-1, 25% to 38%), anomaly localization (DRAEM
  pixel AUROC, 0.82 to 0.99), defect detection (DRAEM image AUROC, 0.74 to 0.96),
  plus about 1.2% of generated images rejected by OpenCLIP. Pairs are vanilla
  Instruct-Pix2Pix versus the distilled model, macro means over the 11 MVTec AD
  categories (Tables 5.2--5.5). Training cost is deliberately excluded.
  On 23 November the author found the original five pale mint cards (3 + 2 grid)
  inconsistent with the deck and approved an open before/after table instead:
  no boxes, thin `Rule` lines between four rows, metric names (12 pt Avenir) with
  grey technical notes, column headers "Before training (Instruct-Pix2Pix)" and
  "After training (our model)" matching slide 9's wording, and bold 20 pt Libron
  values in slide 11's colours (`D82828` before, `008F64` after, green arrows).
  KID's note says "lower is better". The filter is a single centred sentence under
  the table, because it is not a comparison; a small footnote states the averaging.
  Row macro: `\resultrow{y}{metric}{note}{before}{after}`. Do not return to cards.
  Do not add a KID "improves everywhere" claim: the held-out mean worsens (151.4
  versus 181.4), and the low absolute classification accuracy is explained by the
  MVTec/MIRAGE mismatch on the next slide.
- **Final slide replacement (18 November):** slide 12 is text-only,
  “Limitations and future work”, replacing the hazelnut/pill closing images.
  After approval, both columns now cover all five Section 5.5 themes: unwanted
  material/structure transfer → broader object/defect coverage; MVTec/MIRAGE
  mismatch → better training/evaluation alignment; OpenCLIP errors/noisy Otsu
  masks → stronger filtering/masks; limited DPO scope/prompt sensitivity →
  automated preference curation/broader alignment; compact SD 1.5 backbone →
  transformer backbones with LoRA. Labels are concise, in five paired rows with
  11 pt body text and bullet points in both columns. Wrapped lines are indented
  under their text, and matching rows remain aligned. The author will mention them generally to show the thesis's
  wider scope, rather than explain every technical point. The centred bottom
  sentence remains removed. Notes distinguish possible future directions from
  implemented/validated results and avoid blaming architecture alone. The
  30-second summary slot is retained. The author subsequently requested a separate
  slide 13 saying “Thank you for your attention”: centred Libron text on the warm
  background, with the normal slide counter.
  A centred 5 cm underline uses UniRed, a 1.4 pt stroke and rounded caps,
  matching the cover and header accents. The author requested matching these
  lines to the logo: vector colour extracted from `unipd_logo.pdf` is RGB
  (178,14,16), hex `B20E10`. Only these lines use the updated university red;
  other diagram colours retain their existing meanings.
  Its five-second closing slot brings the rehearsal target to 9:55. The former no-thanks-slide decision is superseded.
- **External context:** Arena's single-image editing leaderboard and Google's model
  card were checked on 15 November. The leaderboard supplies the selected model-access examples on slide 5 and
  does not establish industrial-defect quality or local hardware requirements.
  Apple's Stable Diffusion/Core ML implementation is context for mobile deployment,
  not evidence that this particular editor runs on iPhone. URLs are in speaker notes.

