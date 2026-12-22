SOLUTIONS TO ZORICH: MATHEMATICAL ANALYSIS I
Coverage-corrected draft — 4 November 2026
Source: Second English edition, Springer, 2015.

COVERAGE
246 numbered chapter exercises + 46 midterm problems + 24 numbered appendix
problems = 316 numbered exercises, with all their subparts, plus the explicit
unnumbered Appendix B.3 verification. Examination Topics are revision lists,
not another exercise collection. Volume II is not included.

FILES
COVERAGE_AUDIT.txt        Current two-volume coverage findings and research status.
inventory_729.json        Source-to-manual identifier and page ledger for both volumes.
Zorich_I_Solutions.pdf     Complete cumulative manual.
Zorich_I_Solutions.tex     Authoritative, self-contained TeX text; figures are
                          external in figures/. No other TeX input is needed.
backmatter.tex            Editable source module for this installment, also
                          already embedded in the authoritative cumulative file.
PROGRESS.csv              One record per numbered exercise and B.3 verification.
EDITORIAL_NOTES.txt        Index of corrections and qualifications, old and new.
VALIDATION.txt             Scope and results of this run's checks.
NUMERICAL_CHECKS.txt       Captured output from targeted arithmetic checks.
figures/                  Vector figures used by the manual.
make_backmatter_figures.py Reproduce the six new figure PDFs.
verify_backmatter.py      Exact arithmetic, symbolic, and numerical spot checks.
reproduction/             Earlier figure and calculation reproduction scripts.
build.sh                  Compile the complete manual (three pdflatex passes).

BUILD
Run `sh build.sh` from the extracted package directory. A current TeX Live with
pdflatex, Latin Modern, AMS packages, pgfplots/TikZ, enumitem, booktabs, longtable,
geometry, microtype, needspace, fancyhdr, and hyperref is sufficient. The included
figure PDFs mean Python is not needed merely to compile the manual.

To reproduce the new figures, run `python3 make_backmatter_figures.py` with
numpy and matplotlib installed. To repeat the targeted checks, run
`python3 verify_backmatter.py` with sympy and mpmath installed. The earlier
reproduction scripts are retained separately; they do not assemble the current
manual. The source textbook is not included in this package.

REVIEW STATUS
This is an independently written solution manual, not a publisher's answer key.
The 4 November coverage audit recovered and supplied 5.3.15, 6.1.6, and 6.2.4; the old 313-item count was wrong. All 316 numbered source items are now addressed. Existing proofs were retained except for two explicit part-marker clarifications. This audit is not a full re-review of all proofs. The earlier backmatter was reviewed
in this drafting run, checked for numbering and subpart coverage against the
source, and supplemented with selected reproducible computations. This is not
an assertion of formal proof verification or a separate independent audit of
all earlier chapters. Corrections from the user's independent review can be
incorporated by exercise identifier.

EDITING
After editing backmatter.tex separately, copy its updated contents into the
corresponding two final chapters of Zorich_I_Solutions.tex, preserving the
addcontentsline entries used for bookmarks; alternatively edit the cumulative
file directly. The compiled PDF always uses the cumulative file.
