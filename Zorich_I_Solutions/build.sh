#!/bin/sh
set -eu
cd "$(dirname "$0")"
pdflatex -interaction=nonstopmode -halt-on-error Zorich_I_Solutions.tex
pdflatex -interaction=nonstopmode -halt-on-error Zorich_I_Solutions.tex
pdflatex -interaction=nonstopmode -halt-on-error Zorich_I_Solutions.tex
