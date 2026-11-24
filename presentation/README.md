# Thesis presentation

## Approved style

The full fifteen-slide `slides.pdf` now uses Libron Regular headings, Avenir Next
labels, a warm background, muted teal, thinner connectors and rounded corners.
The cover contains the university logo and title information, with no experiment
image. Content refinement will follow this approved style update.

`style-preview.pdf` is the historical two-slide trial that established the style;
its old cover still includes an image. Use `slides.pdf` for the current deck.

```bash
bash presentation/build_style.sh
```

Editable trial sources are `style-preview.tex` and `style-theme.tex`; the latter
now loads the shared `theme.tex`. Libron v0.32
is bundled with its OFL licence in `fonts/Libron/`. Avenir Next comes from macOS and
is not bundled. See the font directory's README for provenance and portability.

## Full draft

Fifteen slides, 16:9, approximately 10 minutes (rehearsal pending). The first draft is in English;
language, formal cover details, and university branding can be refined later.

Open **[slides.pdf](slides.pdf)** for the projected deck. Editable source is
**[slides.tex](slides.tex)**. Rehearsal suggestions and sources are in
**[speaker_notes.md](speaker_notes.md)**. The notes inside `slides.tex` are hidden
in the projected PDF.

## Build

From the repository root:

```bash
bash presentation/build.sh
```

This prepares the selected assets, clears only `presentation/build/`, compiles with
LuaLaTeX, and copies the result to `presentation/slides.pdf`. It does not build or
modify the thesis. The existing `.venv` supplies PyMuPDF, NumPy, Pillow and
Matplotlib (all already installed). Close any editor
auto-build targeting the presentation before running another build.

To render private slide previews:

```bash
.venv/bin/python presentation/render_preview.py
```

## Editing

- `slides.tex`: order, short phrases, selected pictures, and hidden notes.
- `theme.tex`: colors, type, dimensions, and image/label helpers.
- `diagrams/`: editable TikZ inspection, scarcity, editing, and distillation diagrams.
- `prepare_assets.py`: image selection. Original photos retain their pixels inside
  PDF containers. It also derives the explicitly labelled transistor difference
  heatmap from its matching clean/generated pair (clean resized to 512x512,
  mean RGB absolute difference, normalized by its own maximum, jet colors).
- `assets/manifest.json`: exact source paths and SHA-256 hashes.
- `assets/unipd_logo.pdf`: unchanged copy of the repository's university logo.

Slide 2 uses six transistors on two schematic conveyor belts around a central
inspection model: five green checks and one red cross. Three distinct clean photos
are reused for the healthy items. The damaged transistor has a bright red border
and cross, with an equally sized image labelled "Heatmap" immediately to its right.
All seven images are 1.55 cm square. The lower middle transistor is shifted left,
leaving space for a 2 cm square inspection block between it and the lower right
transistor. Blue belts and the yellow block have black borders for visibility.
Six bright blue outward arrows link the model to the six transistors; none points from the
model to the heatmap. A separate red arrow links the defective image to its heatmap.
The square model block includes an editable magnifying-glass symbol. The diagram
is raised and compact, with a larger gap below it;
"The goal of VAD" introduces a two-line sentence about training the inspection
model to identify defective products and locate defects. Slide 3 continues this
training narrative: a short explanation of scarce defect supervision is on the
left, and a compact bar chart with overlapping stacks of normal/defective
transistor images is on the right. The chart is illustrative and has no numerical
counts; the on-slide "Schematic illustration" label is omitted.
Slide 4 (`diagrams/normal_only.tex`) repeats slide 3's layout to explain that
traditional VAD trains only on normal images: the defective bar and its photo stack
are faded by a background-coloured wash and covered by a large red cross.
Slide 5 places a top-to-bottom transistor editing pipeline on the left and the
same data chart on the right, with an amber generated-defect segment filling the
gap to the normal bar's height. The visuals are compact and raised, with a smaller
editor and longer straight input-arrow ends. The prompt is upper left and the clean
image upper right. A heatmap beside the generated defect receives arrows from both
images, illustrating the input/output difference calculation. A bold "A possible solution" heading
and two explanatory lines occupy the lower area. The heights are conceptual,
not measured counts.
The distillation and comparison slides share pill and screw examples; the
distillation diagram additionally includes transistor and hazelnut. Slide 13
summarizes the remaining quantitative evaluations as an open before/after table
(red before training, green after, matching slide 11); slide 14 covers
limitations and future work; slide 15 is a minimal thanks slide.
Slides use large real outputs rather than complete thesis grids. There are no
overlays or live demos, so PDF navigation is one page per slide.

## Evidence and interpretation

- Slide 2's checks and cross illustrate desired inspection decisions. They are not
  outputs of a trained detector. The defective transistor is synthetic; its
  associated map is an input/output **difference heatmap**, not a prediction or
  verified mask. The belts are an editable TikZ explanation of industrial inspection.
- Slide 3's imbalance chart is schematic, with no fabricated counts.
- Slide 4's thermal-damage prompt illustrates the selected defect concept, not
  the original prompt verbatim. The amber segment represents generated examples;
  equal bar heights do not establish an optimal class balance or dataset counts.
- Slide 7 depicts data distillation with four matched categories (transistor,
  pill, screw, hazelnut), Google/Nano Banana, saved MIRAGE examples, student outputs
  and a student-update loop. “Learn from teacher examples” is conceptual: actual
  training predicts noise from noised target latents, rather than directly matching
  final RGB images. The teacher is not queried during each student update.
  Backing cards repeat images schematically. The former phone-memory chart is removed.
- Slide 10's individual outputs are evaluation examples, not the human-ranked
  training pair. The percentages summarize red-dot preservation over 200 outputs
  per model, including five seen and three unseen alignment defect types. They are
  not defect-correctness scores.
- Slide 11 mixes four transfers visually; notes retain the evaluation distinctions.
  Source photos illustrate learned defect concepts, rather than conditioning images.
  Heatmaps compare each output with the clean target, not the source-defect photo.

The draft intentionally emphasizes qualitative evidence. The model landscape is
shown on slide 5 as a seven-row selection with company marks and full-row access highlighting,
without ranks or scores. `diagrams/model_access.tex` contains the editable table.
Brand SVGs, collection licence and provenance are in `assets/brands/`; the build
converts the marks to vector PDFs. Model access was checked on 16 November 2026.
The statement about fine-tuning concerns independent access to weights, rather
than provider-hosted customization services. Slide 6 adds an eight-model chart of estimated 16-bit weight memory, with SD 1.5
labelled as our editor's backbone. These are full generation-pipeline weight
estimates, not peak inference VRAM measurements. See `data/model_memory/README.md`
for assumptions and pinned HF metadata, and `estimate_model_memory.py` for the
calculation. The build regenerates the bars offline. Nano Banana is excluded
because its parameter count/weight footprint is undisclosed.
The university logo is available locally, but official defense-template requirements
still need the author's confirmation.


Slide 6 retains four FLUX variants and adds BAGEL and OmniGen2. Its compact plot
leaves room for two explanatory lines. The green SD 1.5 arrow remains.

Slide 7 now uses three matching 2x2 groups of image stacks: clean inputs, teacher
outputs and student outputs. The images were already available locally in the
thesis comparison data. Seven additional assets complete the sets; Google uses
the existing brand mark. Bright model boxes/arrows support projector visibility.

The distillation diagram is scaled to 84% to separate it from the larger two-line
explanation below. An orange prompts block and a plus sign group images with
instructions; one shared input arrow feeds the fork towards teacher and student.

Slide 8 compares pill/fractured surface and screw/peeling plating across clean
input, pretrained starting point, distilled model and MIRAGE teacher. Multiline
headers clarify before/after task-specific training, and Google identifies the teacher.

Comparison borders identify the three output columns: red starting point, green
trained student, and yellow teacher (matching the Nano Banana block). The Google
mark appears inline after “teacher” in the column header.

Slide 9 introduces Diffusion-DPO through an actual preference-training example,
`crack/000`, with matched clean input, preferred and rejected outputs. The diagram
shows the red-dot preservation criterion, human choice and a model-update loop.
It represents offline learning from saved preferences; exact diffusion-loss details
are in notes. Slide 10 retains the separate evaluation examples/results. Their
combined timing remains 90 seconds, so the full draft still totals 9:50.

Preference training set: preferred/rejected image stacks are side by side. The
model generates candidates; humans label them. Both the model and saved pairs
feed the learning block below, with a separate green return arrow updating the model.

Slide 10 combines six matched example thumbnails (hole/003, contamination/001,
faulty_imprint/000) with large aggregate before/after preservation percentages.
`diagrams/preservation_results.tex` is editable. Its shared label and footer make
clear that 38.5%/96% concern 200 outputs per model, not just the selected examples.
The selected before examples mix one preservation success and two failures.
The normal-input picture is removed. No matched random-seed claim is made.

Each preservation example now appears as a three-card stack, using repeated backing
images schematically to suggest the larger evaluation set. The actual sample count
remains the explicit 200-per-model note.

Slide 11 uses `diagrams/generalization.tex`: hazelnut hole → leather, tile
scratches → wood, cable melting → capsule, hazelnut abrasions → transistor,
with clean-target/output heatmaps. Downloaded MIRAGE sources have local provenance in
`data/generalization_sources/`; the build needs no network. The shared difference
helper in `prepare_assets.py` records all five map calculations in the manifest.

Latest slide 11 order: hazelnut hole → leather and tile scratches → wood above;
cable melting → capsule (third output, capsule_2) and hazelnut abrasions →
transistor below. The melted-cable example replaces the exploded-transistor row.
The four rows use 1.40 cm photos/maps, with defect names only at left; source/target category labels have been removed.
Top/bottom grouping illustrates clearer/problematic outputs without numerical claims.

Slide 12 is text-only: five Chapter 5 discussion themes with corresponding future directions.
The standalone bottom sentence is removed. It replaces the former image-based conclusion and
keeps the 30-second closing slot.

Closing labels now include MVTec/MIRAGE mismatch, OpenCLIP/Otsu limitations, DPO
scope and prompt sensitivity, and transformer/LoRA alternatives alongside transfer.
These are brief discussion points, not additional demonstrated results.

Slide 14 closes with “Thank you for your attention”, centred in Libron. Its five
seconds bring the draft run-of-show to 9:45. The deck now contains fourteen pages.
Slide 12 (“What else we measured”, 20 seconds) lists KID, ResNet-34 classification,
DRAEM pixel and image-level detection and the OpenCLIP filter; its numbers are the
macro means of Tables 5.2--5.5, vanilla versus distilled. Training cost is
deliberately not shown.

Cover, thank-you and header accent lines use the red extracted from the university
logo: `UniRed = B20E10`. Their rounded ends and 1.4 pt thickness are retained.
