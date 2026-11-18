# Chapter 9 figure re-creations (thesis)

Vector re-creations of the illustrations in **Chapter 9 (Diffusion)** of
*The Welch Labs Illustrated Guide to AI*, made to be dropped into a thesis.

**What this project is.** The figures are rebuilt from scratch in
Python/matplotlib — *not* screenshotted. The user points at a figure number in
Chapter 9 (or a page), and the assistant reproduces it as code. Everything that
can be vector (spirals, dots, axes, random walks, trajectories, plots) is
exported as **vector PDF**, so it stays sharp at any print size. Only
photographs are raster (embedded at 300 dpi).

The user's end goal is to have a clean, high-quality PDF for every Chapter 9
illustration they need in the thesis. Only Chapter 9 is in scope.

---

## Source material (kept in the repo root)

* `full_book_rev_15_feb_4_1.pdf` — the book. **[read-only reference]**
  Figures are located by page number (the printed page number equals the PDF
  page number in this file). The assistant renders pages with `pdftoppm` and
  reverse-engineers geometry/colours from them.
* `diff.png` — the user's original screenshot of Figure 9.15 (the first test).
* `ai_book/` — a clone of <https://github.com/stephencwelch/ai_book>, the book's
  supporting notebooks. Useful for exact dataset/schedule definitions
  (e.g. `smalldiffusion.Swissroll`); **it does not contain the illustration
  code**, which the author kept private.
* `scratch/` — analysis artifacts, per-figure comparisons against the book,
  prototype renders, colour samples. Disposable, but handy for reference.
  `scratch/book.txt` is the extracted book text (via `pdftotext`).

> The book's captions are **not** copied verbatim anywhere in the output; the
> recreated figures contain only the graphical content. The user writes their
> own captions in LaTeX.

---

## Directory layout

```
.
├── README.md                       # this file
├── make_all.py                     # build every figure (auto-discovers make_*.py)
├── pyproject.toml / uv.lock        # uv project + pinned deps
├── .python-version                 # 3.14
├── src/thesis_figures/             # shared, importable library
│   ├── toy_data.py                 #   spiral, schedules, walks, fields, samplers
│   └── style.py                    #   palette + axis drawing
├── figures/
│   ├── fig_9_9/
│   │   ├── make_fig_9_9.py         # CLIP inference block diagram
│   │   ├── assets/                 # cat photo (reused from fig_9_15)
│   │   └── output/
│   ├── fig_9_15/
│   │   ├── make_fig_9_15.py        # the script that builds the figure
│   │   ├── assets/                 # per-figure image assets (cat frames)
│   │   └── output/                 # generated PDF + PNG (git-ignored-ish)
│   ├── fig_9_16/  make_fig_9_16.py + output/
│   ├── fig_9_18/  make_fig_9_18.py + output/
│   ├── fig_9_21/  make_fig_9_21.py + output/
│   ├── fig_9_22/  make_fig_9_22.py + output/
│   ├── fig_9_28/  make_fig_9_28.py + output/
│   ├── fig_9_32/  make_fig_9_32.py + output/
│   ├── fig_9_35/  make_fig_9_35.py + output/
│   ├── fig_9_37/  make_fig_9_37.py + output/
│   ├── fig_9_38/  make_fig_9_38.py + export_cfg_data.py + assets/ + output/
│   └── fig_9_39/  make_fig_9_39.py + output/
├── scratch/                        # analysis / comparisons (disposable)
├── full_book_rev_15_feb_4_1.pdf    # source book (reference only)
├── diff.png                        # original Figure 9.15 screenshot
└── ai_book/                        # cloned supporting notebook repo
```

**Convention:** every figure lives in `figures/fig_<chapter>_<number>/` and is
built by `make_fig_<chapter>_<number>.py`, writing to that folder's `output/`.
`make_all.py` finds them with `glob("figures/*/make_*.py")`.

---

## Building

```bash
uv sync                              # once, to create the environment
uv run python make_all.py            # build every figure

# or a single figure
uv run python figures/fig_9_28/make_fig_9_28.py
```

Every script writes a `.pdf` (the deliverable) and a `.png` (quick preview) into
its `output/` folder. Verify vector-ness with:

```bash
pdfimages -list figures/fig_9_28/output/fig9_28.pdf   # want: no image rows
```

---

## Figures

| Figure | Script | Output | Notes |
|--------|--------|--------|-------|
| 9.9 — *Image classification out of the box* | `figures/fig_9_9/make_fig_9_9.py` | `fig9_9.pdf` | CLIP inference: image/text encoders → vectors → cosine similarity (upper part only) |
| 9.15 — *A Random Walk* | `figures/fig_9_15/make_fig_9_15.py` | `fig9_15.pdf`, `fig9_15_spiral_walk.pdf`, `fig9_15_cats.pdf` | spiral + one random walk + cat noising strip |
| 9.16 — *But How?* | `figures/fig_9_16/make_fig_9_16.py` | `fig9_16.pdf` | 8-panel forward diffusion (steps 0,1,5,10,25,50,75,100) |
| 9.18 — *Reverse the whole walk* | `figures/fig_9_18/make_fig_9_18.py` | `fig9_18.pdf` | particle trajectory + colour-coded equation (PGF/LaTeX) |
| 9.21 — *Time evolution of a diffusion model* | `figures/fig_9_21/make_fig_9_21.py` | `fig9_21.pdf` | 3-stage vector field (coarse → refined) over the spiral |
| 9.22 — *One DDPM Step* | `figures/fig_9_22/make_fig_9_22.py` | `fig9_22.pdf` | single point: blue model step + gray random step over the field |
| 9.28 — *DDPM vs DDIM* | `figures/fig_9_28/make_fig_9_28.py` | `fig9_28.pdf` | stochastic vs deterministic sampling + final-position insets |
| 9.32 — *One more spiral, three parts* | `figures/fig_9_32/make_fig_9_32.py` | `fig9_32.pdf` | the toy spiral split into 3 coloured classes + class names (photos omitted) |
| 9.35 — *Getting stuck* | `figures/fig_9_35/make_fig_9_35.py` | `fig9_35.pdf` | conditioning-only twin of 9.38: blue field + blue trapped trajectory, 3x2 |
| 9.37 — *Amplifying the differences* | `figures/fig_9_37/make_fig_9_37.py` | `fig9_37.pdf` | the brown / blue / green fields split into three side-by-side panels |
| 9.38 — *Classifier-free guidance* | `figures/fig_9_38/make_fig_9_38.py` (+ `export_cfg_data.py`) | `fig9_38.pdf` | trained model: guided trajectory over the overlaid fields, 3x2 grid |
| 9.39 — *Guidance vs. conditioning only* | `figures/fig_9_39/make_fig_9_39.py` | `fig9_39.pdf` | same start, blue (conditioning) vs green (guided) paths |

### Per-figure parameters (in each script's *Configuration* block)

| Figure | Key settings |
|--------|--------------|
| 9.9 | `IMG_ROW`/`TXT_ROW`, `ENC_H`/`ENC_INSET`, `VEC_X0/X1`, `BOX_X0/X1`; colours `GREEN`, `PURPLE`, `BROWN`; sizes `VEC_FS`, `COS_FS` |
| 9.15 | `WALK_SEED=3137`, `WALK_SIGMA=0.10`, `WALK_START=(0.54,0.70)`, `CAT_MODE="book"` |
| 9.16 | `PANEL_STEPS=[0,1,5,10,25,50,75,100]`, cosine schedule `SIGMA_MAX=0.55`, `SEED=7` |
| 9.18 | `WALK_SEED=49`, `WALK_SIGMA=0.075`, `X0_TARGET=(0.55,0.62)`, first-quadrant frame, equation colour-coded, PGF backend |
| 9.21 | `PANELS=[(1.00,3.0),(0.55,0.12),(0.09,0.035)]` as `(t, sigma)`, 28×28 grid |
| 9.22 | `FIELD_SIGMA=0.50`, window `x∈[-2,0], y∈[0,2.08]`, `START=(-1.6,1.8)`, `MODEL_STEP=0.29`, `NOISE_STEP=0.43`, `NOISE_ANGLE_DEG=-124` |
| 9.28 | `N_TRAJ=150`, `SIGMA_MAX=3.0`, `SIGMA_MIN=0.01`, `SEED=4`; `DDPM/DDIM_PATH_FRACTION`, `_LW`, `_ALPHA` |
| 9.32 | `CLASSES` = (name, first, last, dot colour, label colour, label x,y); `WINDOW_X/Y`, `AXIS_LIM`, `DOT_SIZE`, `LABEL_FS` |
| 9.35 | `XLIM`/`YLIM`, `ALPHA_FIELD`, `FIELD_COLOR`, `ARROW_SCALE`, `TRAJ_COLOR`, `DOT_SIZE`, `SHOW_CLOUD` |
| 9.37 | `SIGMA`, `ALPHA`, `BOUND`, `GRID_N`, `FINE_N`/`FINE_N_CAT`, `CLASSES`, colours; `SHOW_TITLES` |
| 9.38 | `XLIM`/`YLIM`, `ALPHA_UNCOND`/`ALPHA_COND`/`ALPHA_GUIDED`, `FIELD_LAYERS` (colour/width/scale), `DOT_SIZE`, `SHOW_CLOUD`, `TRAJ_*`; export side: `PANEL_STEPS`, `START`, `EPOCHS` |
| 9.39 | `XLIM`/`YLIM`, `COND_COLOR`, `GUIDED_COLOR`, `PATH_LW`, `END_DOT`, `DOT_SIZE` |

---

## Shared library (`src/thesis_figures/`)

`toy_data.py`

* `swissroll(tmin=π/2, tmax=5π, n=100, center, scale)` — the book's 2-pixel
  dataset: a 2.5-turn Archimedean spiral, radius 0.1…1.1. Same construction as
  `smalldiffusion.Swissroll` (`t = tmin + linspace(0,1,n)*tmax`, `r = t/tmax`).
* `nearest_index(points, target)` — index of the closest row.
* `sigma_cosine(n_steps, sigma_max)` / `sigma_loglinear(n_steps, min, max)` —
  increasing cumulative-noise schedules.
* `schedule_from_t(t, sigma_min, sigma_max)` — log-linear σ for normalised t∈[0,1].
* `random_walk(start, steps, sigma, seed)` — constant-step Gaussian walk (9.15).
* `forward_trajectories(x0, sigmas, seed)` — forward Markov chain for all points
  (9.16); returns `(T+1, N, 2)`.
* `denoising_field(grid, data, sigma)` — analytic `E[y|x] − x` for a Gaussian
  kernel density estimate (used by 9.21 and 9.28). This is proportional to the
  score, so it is the model's denoising direction *without any training*.
* `reverse_sample(data, sigmas, x_init, method, seed)` — DDPM (`method="ddpm"`,
  μ=0.5, stochastic) or DDIM (`method="ddim"`, μ=0, deterministic) reverse
  sampling. Returns every step of every trajectory `(T+1, N, 2)`.

`style.py`

* Colours: `AXIS_COLOR`, `WALK_COLOR`, `TRAJ_COLOR`, `DOT_COLOR`, `ARROW_COLOR`,
  `BLUE`, `SPIRAL_GRAY`, `WALK_OLIVE`, `DARK_DOT`, `BROWN_DOT` — sampled from
  the book.
* `draw_axes(ax, xlim, ylim, axis_x, axis_y, ...)` — the brown arrow axes.

---

## How the figures are built (the science)

The toy dataset is always the same 100-point spiral
(`t = π/2 + linspace(0,1,100)·5π`, `x = t·cos t/(5π)`, `y = t·sin t/(5π)`).

* **9.9** — the CLIP inference diagram only (the book's lower "top matches"
  table is omitted). An image and the caption "A photo of a cat" each pass
  through their own funnel/trapezoid encoder (green and purple), producing two
  bracketed vectors; smooth connectors join both vectors to a box containing the
  cosine similarity `0.2784`. Purely schematic — no model is run. The cat photo
  is the one raster element (`assets/cat.png`, reused from 9.15) and is embedded
  at 300 dpi.
* **9.15** — one constant-step Gaussian random walk (100 steps, σ=0.10) from a
  chosen spiral point, plus the four-panel cat noising strip.
* **9.16** — the forward diffusion chain for all 100 points. Cosine schedule to
  σ=0.55. Each panel draws the trajectories up to that step plus the current
  dots.
* **9.18** — one trajectory x0→x100 with the last step (x100→x99, brown) and the
  total noise (x100→x0, blue). Framed like the book: the origin sits near the
  lower-left so the first quadrant fills the picture and the walk lives in the
  upper right. Change `WALK_SEED` (and `WALK_SIGMA`) to reshape the path. The
  equation colour-codes `x99` brown and `x0` blue. **Requires LaTeX**
  (`amsmath`, `amssymb`, `xcolor`) and uses
  matplotlib's **PGF backend** so the coloured `\textcolor` and upright
  `\mathbb{E}` survive as vector Type 1 fonts. The PNG preview is made by
  rasterising the PDF with `pdftoppm`.
* **9.21** — the denoising field over the spiral at three noise levels
  (`t=1.00` coarse, `t=0.55` intermediate, `t=0.09` refined). Computed directly
  from the Gaussian KDE, so no trained model is needed.
* **9.22** — one DDPM step for a single point, drawn over the coarse
  (`σ=0.50`) denoising field. The window is the upper-left quadrant
  (`x∈[-2,0]`, `y∈[0,2.08]`), so the spiral sits at the origin in the
  bottom-right corner. From the start point `(-1.6,1.8)` the blue arrow follows
  the field (length `MODEL_STEP`) and the gray arrow adds a random step
  (`NOISE_STEP` at `NOISE_ANGLE_DEG`); the label boxes use the same tan as the
  dots and axes.
* **9.28** — DDPM vs DDIM reverse sampling from the same starting noise. DDPM
  adds the stochastic term (wiggly paths); DDIM is deterministic (nearly
  straight paths). Both land on the spiral. Small insets replot the final
  positions only.
* **9.32** — the same spiral dataset, split into three contiguous classes by
  point index: PEOPLE (`0–29`, purple), DOGS (`30–59`, orange) and CATS
  (`60–99`, blue), each with its name next to the matching arc. The book's three
  class photos (and their leader lines) are omitted. Dots use the book's lighter
  tints; the label text uses the more saturated tints.
* **9.35** — the conditioning-only twin of 9.38 (same 3x2 layout and styling).
  Only the blue cat-conditioned field is drawn, only the blue conditioned
  trajectory (``traj_cond``) is followed, and the particle cloud is the
  conditioning-only one (``cloud_cond``).  The point heads for the centre and
  the field only turns toward the outer cat arc near the end, so it never gets
  there -- the "gets stuck" behaviour.  Reuses 9.38's trained-model asset.
* **9.37** — the book overlays the brown (unconditional) and blue
  (cat-conditioned) fields on one grid and only hints at the green guided field
  in an inset. Here the three fields are separated into clean side-by-side
  panels over the coloured spiral: `unconditional`, `cat-conditioned`, and
  `guided`; the guided field is `f(x,t) + ALPHA·(f(x,t,cat) − f(x,t))` with
  `ALPHA=2`. Each field is the analytic denoising direction of a Gaussian KDE
  (all points for the brown field, only the cat arc for the blue one), evaluated
  on a dense resampling of the same arcs so it stays smooth like a trained net.
  Arrow length is normalised. Far from the data the three fields coincide, but
  in the interior they differ sharply: the brown field points inward (toward the
  data mean) while the blue and green fields point outward toward the cat arc —
  which is exactly the difference the guidance amplifies.
* **9.38** — the guided reverse-diffusion process, built from the **real model**
  in the book's notebook (a small `ConditionalMLP` trained on the 3-class
  swissroll).  The book's 2x3 grid is rotated to **3x2** as requested.  Every
  panel shows the three fields layered (brown unconditional under the blue
  cat-conditioned under the green guided field) at that step's noise level, a
  green trajectory following the guided arrows onto the cat arc, a faint cloud
  of guided particles, and the faded spiral.  Training/evaluation lives in
  `export_cfg_data.py` (needs the torch+`smalldiffusion` environment, see
  below) and writes `assets/cfg_model.pt` + `assets/cfg_data.npz`; the plotting
  script only reads the `.npz`, so `make_all.py` stays lightweight.  Sampling
  is deterministic DDIM (`gam=1`, `mu=0`) with `cfg_scale=1` (i.e. alpha=2).
  The shared model is trained for **120k** epochs: the notebook's 30k is too
  under-trained and its conditioned field never "flips late", so the book's
  characteristic loop / stuck behaviour only appears with longer training.
* **9.39** — the small comparison plot: the *same* start point is reverse
  diffused twice, once with the cat-conditioned field (blue, conditioning only)
  and once with the guided field (green).  Both dip toward the spiral centre;
  the conditioned path then settles just short of the outer cat arc while the
  guided one reaches it.  It reuses the trajectories exported for 9.38
  (`fig_9_38/assets/cfg_data.npz`), so it builds with the plain project venv.

---

## How to add a new figure (the workflow we've been using)

1. **Locate it.** The user gives a figure number and/or page(s). Find the page
   in `scratch/book.txt` (or search) and note the printed page = PDF page.
2. **Look at it.** Render the page(s) at high DPI and crop:
   ```bash
   pdftoppm -png -r 300 -f 318 -l 319 full_book_rev_15_feb_4_1.pdf scratch/p918hi
   ```
   Then crop/inspect with PIL (see `scratch/` for examples).
3. **Reverse-engineer.** Detect dots/lines/axes and sample colours with
   `numpy` + `scipy.ndimage` (find peaks, fit the spiral, cluster colours).
   Reuse `toy_data.swissroll` for the dataset.
4. **Prototype, then iterate visually.** Write a throwaway script in `scratch/`
   first if unsure; then write the real
   `figures/fig_X_YY/make_fig_X_YY.py`.
5. **Compare.** Build a side-by-side against the book crop
   (`scratch/compare_*.png`) and adjust the *Configuration* block.
6. **Verify vector output** (`pdfimages -list`) and run `make_all.py`.

### Gotchas learned

* matplotlib's `text.usetex=True` with the PDF backend **silently drops
  `\textcolor`** (everything renders black). For coloured LaTeX, use
  `matplotlib.use("pgf")` + `pgf.preamble` and save the PDF directly.
* Matplotlib's default `\mathbb{E}` (mathtext) is *slanted*; LaTeX/PGF gives the
  upright blackboard-bold the book uses.
* `imshow` photos are downsampled to the figure DPI; pass `dpi=300` to
  `savefig` to keep them sharp.
* Scatter markers and lines stay vector; only embedded photos are raster.

---

## Conventions & preferences

* Only **Chapter 9** figures are in scope.
* Prefer **vector PDF**; keep raster only for photographs.
* Put a clearly marked **Configuration** block at the top of each script
  (seeds, σ values, colours, limits, line widths, alphas).
* The user likes being able to tweak: expose fractions/alphas/line-widths as
  named constants (see 9.28).
* The user often says the parameter *values* don't matter much — what matters is
  the qualitative behaviour looking like the book.
* Build all scripts headless (`matplotlib.use("Agg")`) so they run in a terminal.

---

## Customising

Each script has a **Configuration** block. Notable ones:

* **9.15 – your own photo:** put a clean image at
  `figures/fig_9_15/assets/cat_step0.png` and set `CAT_MODE = "regenerate"`;
  the four noising panels are synthesised automatically. (The bundled cat frames
  were extracted from the book PDF — replace them if you want to avoid reusing
  that material.)
* **9.28 – density/transparency:**
  ```python
  DDPM_PATH_FRACTION, DDIM_PATH_FRACTION   # share of trajectories drawn as lines
  DDPM_LW, DDIM_LW                         # line widths
  DDPM_ALPHA, DDIM_ALPHA                   # trajectory transparency
  ```
  Every final dot is always drawn, so reducing the path fraction declutters
  while keeping the spiral readable (the book's trick).

---

## Requirements / environment

Managed with [`uv`](https://docs.astral.sh/uv/): `numpy`, `matplotlib`, `scipy`,
`pillow`; Python 3.14 (`requires-python = ">=3.14"`).

Extra system tools used by the workflow (not Python deps):

* **poppler** (`pdftoppm`, `pdfimages`, `pdfinfo`, `pdffonts`) — to render/check
  PDFs. Needed by `fig_9_18` for its PNG preview.
* **LaTeX** with `amsmath`, `amssymb`, `xcolor` — needed by `fig_9_18` (PGF
  backend) and recommended for checking the book's equations.
* **PyTorch + `smalldiffusion`** — needed only to regenerate Figure 9.38's
  model asset.  `export_cfg_data.py` is run with a torch environment (the user
  keeps one at `~/.python-venv`, which has CUDA and `smalldiffusion`); the
  committed `assets/cfg_model.pt` + `assets/cfg_data.npz` mean the figure itself
  still builds with the plain project venv.

---

## Project status & Chapter 9 catalogue

**Done:** 9.9, 9.15, 9.16, 9.18, 9.21, 9.22, 9.28, 9.32, 9.35, 9.37, 9.38, 9.39.

**Catalogue of Chapter 9 figures** (numbers found in the book; the user points
at whichever they want next):

* Toy data / diffusion process: 9.13, 9.14, 9.15 ✅, 9.16 ✅, 9.17, 9.18 ✅,
  9.20, 9.21 ✅
* DDPM mechanics: 9.10, 9.11, 9.22 ✅, 9.23, 9.24, 9.25, 9.26, 9.27, 9.28 ✅
* CLIP / conditioning / guidance: 9.5, 9.6, 9.7, 9.8, 9.9 ✅, 9.30, 9.31, 9.32 ✅,
  9.34, 9.35 ✅, 9.37 ✅, 9.38 ✅, 9.39 ✅, 9.40
* Photo-heavy (need image assets): 9.3, 9.12, 9.29, 9.43

Good next candidates that reuse the existing toy-data machinery: **9.17, 9.20,
9.24, 9.25, 9.26, 9.27, 9.32**.
