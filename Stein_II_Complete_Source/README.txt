Stein–Shakarchi, Complex Analysis
全书习题解答 · 完整版（2026 年 11 月 12 日）

Stein_II_Solutions.tex     自包含的英文 LaTeX 主文件。
Stein_II_Inventory.csv     215 道题逐项索引，含原书页码、解答 PDF 页序、分问与星号。
Coverage_Audit.txt         全书覆盖核验，含各章统计及跨页、嵌套分问的复核说明。

编译
可在 TeXworks 中打开 Stein_II_Solutions.tex，选择 pdfLaTeX，连续运行两遍。
命令行同样在解压目录中运行以下命令两遍即可：
pdflatex -interaction=nonstopmode -halt-on-error Stein_II_Solutions.tex

使用含 Latin Modern、AMS、geometry、booktabs、microtype、needspace、fancyhdr、
xcolor 和 hyperref 的 TeX Live 或 MiKTeX。主文件不需要原书 PDF 或外部图片。

阅读与核验
全册 114 页。PDF 封面的章名和侧栏中的题号书签均可点击。第十章从 PDF 第 101 页
开始，Problems 从第 106 页开始；附录 A 从第 110 页开始，Rademacher 公式的证明
从第 112 页的 Problem A.5 开始。

全书包含 165 道 Exercises 和 50 道 Problems，合计 215 题。28 道整题带星号，
P2.1(b) 另有分问星号。全书逐项核对了 227 个 (a)、(b) 等字母分问。
附录 A 的 5 道 Problems 已计入总数，附录 B 没有习题栏。

索引中 E 表示 Exercise，P 表示 Problem，PA.1 表示附录 A 的 Problem 1。
source_printed_page 是所用英文原书的印刷页码，source_pdf_page 是该书扫描件的
PDF 页序，solution_pdf_page 是本解答的 PDF 页序，均记录每道题的起始页。
两个 PDF 页序都从 1 起计数。part_labels 是原书的字母分问，starred_parts 是
单独标星的分问，roman_clauses 对应题内的罗马数字条款，part_coverage 概述解答
覆盖的要求。清单中 Complete 也包括原命题有误、在正文中给出反例与修正证明的题目。
