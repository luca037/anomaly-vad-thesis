#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"

../.venv/bin/python prepare_assets.py
../.venv/bin/python estimate_model_memory.py
# Only presentation-generated auxiliary files are cleared.
rm -rf -- build
mkdir -p build
latexmk -lualatex -interaction=nonstopmode -halt-on-error -outdir=build slides.tex
cp build/slides.pdf slides.pdf

