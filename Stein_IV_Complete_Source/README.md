# Functional Analysis — solutions to the Exercises and Problems

An independent English study companion to Elias M. Stein and Rami Shakarchi, *Functional Analysis: Introduction to Further Topics in Analysis* (Princeton Lectures in Analysis IV, Princeton University Press, 2011).

The PDF includes 267 numbered solutions. Bookmarks follow the original chapter and exercise/problem numbering. The heading of each solution identifies its printed textbook page. The index at the end links to selected corrections. Some advanced problems invoke classical theorems, with the relevant statement and its application given in the solution.

| Chapter | Exercises | Problems |
| --- | ---: | ---: |
| 1. Lp Spaces and Banach Spaces | 36 | 9 |
| 2. Lp Spaces in Harmonic Analysis | 24 | 10 |
| 3. Distributions: Generalized Functions | 34 | 8 |
| 4. Applications of the Baire Category Theorem | 15 | 7 |
| 5. Rudiments of Probability Theory | 35 | 5 |
| 6. An Introduction to Brownian Motion | 21 | 7 |
| 7. A Glimpse into Several Complex Variables | 19 | 6 |
| 8. Oscillatory Integrals in Fourier Analysis | 23 | 8 |
| Total | 207 | 60 |

The UTF-8 file `coverage.csv` has one row per numbered item. It gives the textbook page, the first PDF page of the solution and the original star. The 36 starred Problems are included in the totals above. The two Chinese review reports cover all 267 items. `Stein_IV_Audit_Chapters_1-4.md` records the first review of 143 items and refers to the 88-page edition issued at that stage. `Stein_IV_Audit_Chapters_5-8.md` records the review of the remaining 124 items and uses the pagination of the enclosed PDF.

## Compiling

Extract the archive, then run these commands from its top-level directory with a standard TeX Live or MiKTeX installation.

    pdflatex -interaction=nonstopmode -halt-on-error Stein_IV_Solutions.tex
    pdflatex -interaction=nonstopmode -halt-on-error Stein_IV_Solutions.tex

The first run writes cross-references; the second resolves page numbers and links. The main file includes the preamble, contents page, and index of selected corrections. The eight files in `chapters/` hold the solutions. No external graphics, scripts, or bibliography databases are needed.
