# Real Analysis — complete exercise and problem solutions

An English study companion to Elias M. Stein and Rami Shakarchi, *Real Analysis: Measure Theory, Integration, and Hilbert Spaces* (Princeton Lectures in Analysis III). The seven chapters contain 207 Exercises and 58 Problems.

| Chapter | Exercises | Problems |
| --- | ---: | ---: |
| 1. Measure Theory | 39 | 8 |
| 2. Integration Theory | 25 | 5 |
| 3. Differentiation and Integration | 32 | 8 |
| 4. Hilbert Spaces: An Introduction | 35 | 11 |
| 5. Hilbert Spaces: Several Examples | 20 | 6 |
| 6. Abstract Measure and Integration Theory | 28 | 10 |
| 7. Hausdorff Measure and Fractals | 28 | 10 |
| Total | 207 | 58 |

## Finding a solution

Open `Stein_III_Solutions.pdf`. Bookmarks are organized by chapter, section, and textbook item number. Each solution gives the original printed page next to its heading. Selected corrections are indexed on the contents page. Corrections to other statements and hints appear within their corresponding solutions.

The UTF-8 spreadsheet `coverage.csv` has one row per numbered item. It records the original page, the starting page in the solutions PDF, the solution title, and any textbook star. There are 23 wholly starred Problems. Chapter 3, Problem 7 has a separately starred part (b).

## Compiling

Use a TeX installation with pdfLaTeX, Latin Modern fonts, and the packages listed in the preamble. Extract the archive, then run both commands in its top-level directory.

```sh
pdflatex -interaction=nonstopmode -halt-on-error Stein_III_Solutions.tex
pdflatex -interaction=nonstopmode -halt-on-error Stein_III_Solutions.tex
```

The first pass creates the references and the second pass resolves the contents and bookmarks. The main file contains the preamble and contents page. Each file in `chapters/` contains one chapter's solutions. All figures are typeset directly in LaTeX.
