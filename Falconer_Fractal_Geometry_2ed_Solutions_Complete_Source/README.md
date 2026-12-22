# Falconer • Fractal Geometry • Complete worked solutions

This collection gives all 238 numbered exercises in Chapters 1–18 of Kenneth
Falconer's *Fractal Geometry: Mathematical Foundations and Applications*,
second edition (John Wiley & Sons, 2003). Chapter and exercise numbering
follows this edition. The PDF contains chapter links and individual bookmarks.

## Compile or edit the book

Extract the archive, open a shell in its top-level directory, and run

    pdflatex main.tex
    pdflatex main.tex

Use a standard TeX Live or MiKTeX installation with the packages loaded in
preamble.tex, including Latin Modern, microtype, mathtools, TikZ and
hyperref. The second pass resolves the links and page numbers. Edit a chapter
in chapters/chapter-NN.tex. The mathematical diagrams and simulation
illustrations printed in the solutions are embedded directly in these files.

## Programs and worked examples

- programs4/README.md explains the iterated-function-system drawings in
  Chapter 9. programs4/examples/ contains parameters and results.
- programs5/README.md explains the graph and oscillation experiments in
  Chapter 11. programs5/examples/ contains sample plots and data.
- programs6/Orbits-guide.md and programs6/JULIA_README.md document the
  numerical orbits, Julia sets and Newton basins for Chapters 13–14.
  The two example folders contain the published data and figures.

For the final review and individual exercise corrections, see Revision-notes-zh.md.
