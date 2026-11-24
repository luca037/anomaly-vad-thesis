# Speaker notes: working rehearsal draft

The timing below totals **10:00**. Use it as an initial pacing guide, then revise
after speaking aloud. These are talking points, not words to put on the slides.

| Slide | Time | Cumulative |
|---|---:|---:|
| 1. Title | 0:20 | 0:20 |
| 2. Visual anomaly detection | 0:45 | 1:05 |
| 3. The challenge: scarce defect images | 0:35 | 1:40 |
| 4. The usual approach: normal images only | 0:25 | 2:05 |
| 5. Generating synthetic defects | 1:00 | 3:05 |
| 6. Which model can we use? | 0:35 | 3:40 |
| 7. Open weights, but demanding hardware | 0:35 | 4:15 |
| 8. Distillation into a local model | 1:15 | 5:30 |
| 9. Defects learned from examples | 1:05 | 6:35 |
| 10. Learning from human preferences | 0:45 | 7:20 |
| 11. Preserving the object's details | 0:45 | 8:05 |
| 12. Generalizing to new combinations | 1:00 | 9:05 |
| 13. What else we measured | 0:20 | 9:25 |
| 14. Limitations and future work | 0:30 | 9:55 |
| 15. Thank you for your attention | 0:05 | 10:00 |

## 1. Title

“My thesis studies how to generate synthetic images of industrial defects. The
idea is to learn from examples produced by a powerful image model, so that a
smaller model can generate defects locally. I also investigate how to improve
its behavior using human preferences.”

The cover is deliberately image-free, apart from the university logo, and follows
the official university frontispiece layout: university, department, degree
programme, title, then supervisor/co-supervisors on the left and candidate/student
ID on the right, with the academic year at the bottom. The template's "Final
Report" line is omitted.
Introduce the topic briefly; the concrete defect example appears on the next slide.

Source: thesis Chapters 4 and 5.

## 2. Visual anomaly detection

“Our goal is to train an inspection model. Imagine a camera inspecting products
on a production line. The system needs to
answer two questions. Does this product contain a defect? And where is that
defect? Here, six transistors move along two conveyor belts. Five are healthy;
one has a damaged package. The green checks and red cross illustrate the decisions
we want an inspection model to make. The heatmap helps show where the image changed.

This is visual anomaly detection. The same idea applies to scratches, cracks,
contamination, or broken parts. The difficult part is building a system that also
works when the defect has a different appearance from the examples available
during training.”

Point to the two belts, central model, and the damaged transistor at the top right.
The magnifying glass represents inspection. Follow the six outward arrows to the
products, then the separate red arrow from the damaged transistor to its heatmap.
Three distinct clean photographs are reused to represent five healthy items.
The classification marks illustrate the desired output; no detector was run.
The displayed heatmap is a normalized mean RGB absolute input/output difference
from the matching pair, not a detector prediction or a ground-truth defect mask.

Source: Lin et al., *Information Fusion* 121 (2025), 103139,
`refs.bib: lin2025survey`; thesis Chapter 3. Photos: MVTec clean transistors and
the distilled model's synthetic Thermal Damage Burn Mark example; exact source
paths and difference-map processing are in `assets/manifest.json`.

## 3. The challenge: scarce defect images

“Training this model requires examples of defects. Normally we have many images
of products without defects. Defective products are
less common, and different defects can look very different. Collecting enough
examples and annotating the defect regions takes time.

One way to help is to generate additional examples. If we can create useful
defective images starting from normal ones, we can use them as training data for
inspection models.”

Point to the bar heights. Do not assign a real percentage to this schematic.
It describes the motivation, not a sampled industrial defect rate or MVTec split.
Both example pictures are transistors, continuing the industrial example on slide 2.
The point is the difficulty of obtaining suitable supervision, not that ordinary
classification training is always easy.

Sources: Lin et al., 2025; Hu et al., *MIRAGE*, arXiv:2603.13507, introduction.

## 4. The usual approach: normal images only

“Because defects are rare, most visual anomaly detection methods train only on
normal images. The model learns what a normal product looks like, and anything
different is flagged as a defect. This works well in many cases, but subtle or
unusual defects can still be missed.”

Same schematic chart as slide 3, without counts. The faded, crossed-out bar means
that these methods do not use defective images for training, not that defects do
not exist. The last sentence leads into generating synthetic defects on slide 5.
Do not claim that every VAD method ignores anomalies: some (for example DRAEM,
used in the evaluation) train with synthetic anomalies, which motivates this thesis.

Source: Lin et al., *Information Fusion* 121 (2025), 103139,
`refs.bib: lin2025survey`; thesis Chapter 3, “Why unsupervised”.

## 5. Generating synthetic defects

“Modern image and video generation models can produce highly realistic content.
For this task, we can use an image editor to create additional defective examples.

On the left, the editor receives a normal transistor image and an instruction to
add thermal damage. It produces a new image containing a synthetic defect.
Ideally, the rest of the product stays unchanged.

The chart on the right shows the idea: generated defects fill the gap left by the
scarcity of real defective examples. These additional images can provide training
data for the inspection model. We still need to check whether the requested defect
is correct and the images are useful for training.

The next question is which image-editing model we can use.”

Follow the left pipeline from inputs to model to output. The prompt is upper
left and the clean image upper right. The
heatmap beside the generated image receives links from both images because it
shows their pixel differences, not an independently predicted anomaly location.
The instruction illustrates the recorded Thermal Damage Burn Mark concept, not a verbatim
reproduction of the original prompt. Then point to the amber portion of the bar.
The chart is conceptual, with no measured counts. Equal heights illustrate the
idea of adding samples, not a required class balance or verified improvement.

Sources: Brooks et al., *InstructPix2Pix*, CVPR 2023; thesis Chapter 4.
MIRAGE, arXiv:2603.13507, supports the anomaly-generation application.
Video-generation context, checked 16 November 2026:
https://deepmind.google/models/veo/.
Model-landscape context, checked 15 November 2026:
https://arena.ai/leaderboard/image/image-edit/single-image.
This ranking measures general editing preferences, not industrial-defect quality.

## 6. Which model can we use?

“Many powerful image editors are available, but access differs. Models such as
GPT Image and Nano Banana are proprietary: we can use the service, but we cannot
download their weights and fine-tune them ourselves. Open-weight alternatives,
such as FLUX.2 Klein and Qwen Image Edit, allow local adaptation.

The distinction applies to a particular model. For example, Black Forest Labs
offers both proprietary and open-weight variants.”

The table is a selection, not a ranking or a count of the whole market. The two
open-weight examples use Apache 2.0. Independent fine-tuning requires weight access;
this does not exclude customization services offered by proprietary providers.
Arena measures general editing preferences, not industrial-defect quality. Company
labels follow Arena; the xAI mark represents its SpaceXAI-labelled Grok provider.
The next slide compares estimated weight footprints, separately from measured VRAM.

Sources checked 16 November 2026:
https://arena.ai/leaderboard/image/image-edit/single-image;
https://huggingface.co/black-forest-labs/FLUX.2-klein-4B;
https://huggingface.co/Qwen/Qwen-Image-Edit-2511.
Logo provenance and collection licence: `assets/brands/README.md` and `LICENSE`.

## 7. Open weights, but demanding hardware

“Access to the weights is only the first issue. Model size also matters. These eight
bars estimate the memory occupied by each complete pipeline's weights in
16-bit precision, including its encoders and image-generation network.

BAGEL and OmniGen2 add examples from other model families. The modern pipelines range from about 16 to 113 gigabytes. Stable
Diffusion 1.5, the backbone of our editor, is about 2.1 gigabytes. This is weight
memory only: inference also needs memory for intermediate computations.”

The estimate assumes all components are resident in 16-bit form. It is not a GPU
benchmark or a claim that offloaded/quantized models cannot run on smaller GPUs.
Do not confuse the 2.1 GB SD bar with the measured allocation reported later for
the adapted editor. SD 1.5 is a text-to-image backbone; the thesis uses its
Instruct-Pix2Pix adaptation. This is a memory comparison, not equivalent editing
capabilities or a quality comparison. Different licences apply to the models.

All eight values are estimated from pinned HF checkpoint metadata, counting standard
component files once and normalizing source precision. Some gated-checkpoint
storage encodings are inferred rather than independently read from every header;
see `data/model_memory/README.md`. This is sufficient for a rounded illustrative
weight-footprint comparison, not a precise deployment budget.

Nano Banana / Gemini 2.5 Flash Image is excluded: no usable public parameter count
or weight-size disclosure was found in Google's model card. Its training hardware
does not reveal its inference memory or parameter count.

Sources: `data/model_memory/estimates.json` contains repository IDs, revisions,
component files and calculations. Google model card:
https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Flash-Model-Card.pdf.
Memory optimizations: https://huggingface.co/docs/diffusers/optimization/memory.

## 8. Distillation into a local model

“The teacher is Nano Banana, Google's image model. Starting from normal images
and instructions, it produces synthetic defects. MIRAGE provides these examples
as a saved dataset.

Our smaller editor receives the same kind of inputs. We fine-tune it using the
teacher-generated examples, so that it learns how the requested defects look.
The green arrow represents updating our model. Once trained, our model can
generate new defects locally, without querying the teacher.”

The plus sign combines clean images and prompts; follow their single shared
arrow into the fork, then the upper teacher branch and the
lower student branch. All groups use the same category order: transistor and pill
on top, screw and hazelnut below. The visible examples are thermal damage,
fractured surface, peeling plating and an insect hole. Backing cards repeat each image
as a schematic stack; they do not represent additional distinct recorded samples.
The Google icon identifies the teacher provider.

The diagram is conceptual. Training does not compare the two generated RGB images
with a pixel loss: it predicts noise using noised MIRAGE target latents, conditioned
on clean images and instructions. “Learn from teacher examples” avoids implying
that final-image comparison is the literal loss. The displayed student outputs
illustrate learned behavior and are not outputs calculated during a training step.
MIRAGE was generated beforehand; the teacher is not run for every student update.
Only the student is updated. This is data distillation, not a teacher-weight copy.

The former phone-memory comparison was removed to focus on this explanation.
Memory motivation now comes from the preceding model-weight slide. No demonstrated
phone execution or teacher-size estimate is claimed.

Sources: thesis Chapter 4 (distillation objective); Hu et al., *MIRAGE*,
arXiv:2603.13507; `resources/results/distillation/` and `assets/manifest.json`.

## 9. Defects learned from examples

“These examples show what changed after fine-tuning. The first column contains
the clean inputs. The original editor changes the images, but does not produce
the requested industrial defects in these examples.

Our adapted model produces a fractured pill surface and peeling plating on
the screw. The MIRAGE examples on the right show the kind of output used as supervision.
The result is a local editor that has learned useful defect-generation behavior.

The thesis also evaluates the generated images quantitatively and through
downstream tasks. Here, I am focusing on a few visual examples.”

Discuss one row in detail, then point briefly to the other. Avoid saying every
output is realistic or that teacher and student are interchangeable.

Source: thesis comparison data in `pill__fractured_surface` and
`screw__peeling_plating`; `distill_pill_*`, `distill_screw_*` and
`compare_*_vanilla` in the asset manifest.

The headers distinguish the pretrained starting point, before thesis-specific
training, from our distilled model after training. They do not imply random
initialization or the later DPO stage. The Google mark identifies the teacher
behind the MIRAGE examples.

The orange chips under the inputs show short wording of the defect requests
(Fractured Surface, Peeling Plating), not the exact generation prompts. The bottom
line is the takeaway; it describes these selected examples, not a measured score.

## 10. Learning from human preferences

“Adding the requested defect is not the only goal. We also want to preserve
important details of the original product, such as the pill's red-dot pattern.

Here, the model produced two candidates for the same input and instruction.
A human prefers the output that keeps the pattern. We collect such comparisons
and use Diffusion-DPO to make preferred behavior more likely.”

Show the input and model, then the side-by-side preferred/rejected stacks in
the preference training set. “Generate candidates” refers to collecting outputs;
humans supply their labels. Backing cards repeat the same example, not distinct
recorded pairs. Follow the model and dataset arrows into learning, then the green
feedback arrow back to the model.
This is the actual crack/000 training pair, not the separate evaluation example
on the next slide. Both candidates were generated by the distilled student.
The loser retains a few isolated dots but loses most of the original pattern;
“pattern lost” does not mean there are literally no red pixels. Defect shape
also differs between the candidates; it is not a controlled causal comparison.

Exact metadata entry in `resources/results/dpo_train_images/metadata.jsonl`:
- Original: `../mvtec/pill/train/good/000.png`
- Winner: `./pill/crack/winner/000.png`
- Loser: `./pill/crack/loser/000.png`
- Prompt: `<style1>add a crack to the pill`

The on-slide instruction shortens the prompt for readability. Preferences were
labelled before optimization. The update loop is a conceptual explanation of
learning from saved pairs, not live human selection during each update. DPO uses
a frozen reference model and diffusion noise errors; those details are omitted
here to keep the slide accessible. No general defect-correctness guarantee follows
from choosing the pattern-preserving output.

Sources: thesis Sections 4.2.c and 4.4; Wallace et al., Diffusion-DPO;
`preference_*` source paths and hashes in `assets/manifest.json`.

## 11. Preserving the object's details

“The images show selected examples before and after preference alignment. Before
alignment, the model sometimes preserves the dots, as in the hole example, but
it often removes them. After alignment, preservation is more consistent.

Across 200 evaluated images per model, red-dot preservation increased from
38.5 percent to 96 percent. These percentages summarize the full evaluation,
not just the three pictures shown here.”

Each example is a schematic stack: backing cards repeat the front photo to suggest
the larger evaluation set, rather than displaying additional distinct samples.
The columns within each group are hole/003, contamination/001 and faulty_imprint/000,
in the same order. Before/after match the source image and defect request; identical
random seeds are not established. The displayed pre-alignment examples deliberately
mix a success with two failures, while the aligned examples preserve the pattern.
Selection is illustrative, not a representative estimate of either percentage.

The aggregate evaluation covers five seen and three unseen alignment defect types,
200 outputs per model. Hole and contamination are seen; faulty imprint is unseen
by DPO. The rates measure pattern preservation rather than correct generation of
every requested defect. These are evaluation examples, not the training pair on
slide 10. The large clean-input picture was removed to make the aggregate results
and multiple samples the focus.

Sources: thesis Section 5.4 and Table 5.6; `pill_{before,after}` and
`preservation_{hole,imprint}_{before,after}` in `assets/manifest.json`.

## 12. Generalizing to new combinations

“We also tested defect and object combinations that were not used during training.
The source pictures illustrate the defect concepts; the middle column shows the
new outputs, and the heatmaps show where the target images changed.

The upper examples show a hole transferred from hazelnut to leather, and scratches
from tile to wood. The lower examples are more problematic: melting from cable
produces an unnatural capsule, and abrasions transferred from hazelnut also change
the transistor's structure. This means combinations still need careful selection.”

Four rows, in order: hazelnut hole → leather_0; tile scratches → wood_0; cable
melting → capsule_cable/capsule_2; hazelnut abrasions → transistor_0. The capsule
uses the third generated sample, as requested. Top/bottom grouping is a qualitative
illustration, not a measured success ranking. The exploded transistor/capsule row
has been replaced, rather than added as a fifth example.

The source photos are MIRAGE illustrations, not defective images fed to the model.
The model received a clean target and text instruction. Heatmaps compare the clean
target and output (mean RGB difference, independently normalized, jet colours),
not the source and output. No detector was run to produce these maps.

Do not spend time naming separate evaluation settings in the talk. Leather and
transistor are seen categories with new defect pairings; wood/capsule were held
out from generator training. Do not claim universal transfer or a general
intelligence benchmark. MIRAGE Deep Scratches comes from tile, not hazelnut.
Source paths, hashes and map processing are in `assets/manifest.json`; downloaded
MIRAGE source provenance is in `data/generalization_sources/provenance.json`.

## 13. What else we measured

“We also evaluated the generated data in numbers, over all eleven categories.
Image realism, measured with KID, improves from 200 to 143. A defect classifier
trained on the generated images goes from 25 to 38 percent accuracy, pixel-level
localization from 0.82 to 0.99 AUROC, and image-level detection from 0.74 to 0.96.
Finally, the quality filter only rejects about one percent of the generated images.”

Do not read every label twice and do not explain KID or AUROC beyond the grey note
under each row name. Point out that a lower KID is better. The arrow pairs are vanilla Instruct-Pix2Pix versus the distilled
model, macro means over 11 MVTec AD categories (Tables 5.2--5.5). Two qualifiers
matter if a supervisor asks: KID improves for the seven seen categories but worsens
for the four held-out ones (mean 151.4 versus 181.4), so do not say it improves
everywhere; and the 25 to 38 percent classification accuracy is low in absolute
terms because MVTec and MIRAGE defect classes do not match one to one, which is the
first limitation on the next slide. The 1.2 percent is the unweighted average
rejection rate across categories, not a correctness rate for the filter. Training
cost is deliberately not shown on this slide. Switch to slide 14 afterwards.

## 14. Limitations and future work

“The thesis also discusses limitations in defect transfer, the mismatch between
training and evaluation defects, automatic filtering and masks, and the scope of
alignment. Future work includes broader data, stronger verification, automated
preference curation and newer backbones adapted with LoRA.

The result is a compact local defect generator whose behavior can be improved
through preferences. Thank you.”

The slide lists all five themes in Section 5.5, including prompt sensitivity and
backbone capacity. Mention them generally within the existing 30-second slot;
do not read or explain each label. Proposed future directions are not validated
improvements. Filtering/mask and coverage improvements follow from the stated
limitations; automated preference selection and newer editing backbones/LoRA
are explicitly discussed in the thesis. Architecture alone does not explain the
observed failures, and LoRA does not remove base-weight memory requirements.
The bottom centred sentence remains removed. Switch to slide 15 to thank the audience.

## 15. Thank you for your attention

“Thank you for your attention.” Leave this minimal closing slide visible.
