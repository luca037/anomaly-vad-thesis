#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
../.venv/bin/python prepare_assets.py
rm -rf -- build-style
mkdir -p build-style
latexmk -lualatex -interaction=nonstopmode -halt-on-error -outdir=build-style style-preview.tex
cp build-style/style-preview.pdf style-preview.pdf
