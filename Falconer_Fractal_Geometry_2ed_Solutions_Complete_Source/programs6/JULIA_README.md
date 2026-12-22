# Julia sets and Newton basins

The two investigations in Falconer, second edition, Exercises 14.19 and 14.20 use Python 3.9 or later with the standard library. Open the generated PNGs in an image viewer. From the directory containing the script, run

```sh
python julia_lab.py self-test
python julia_lab.py demo --out julia_examples
python julia_lab.py backward basilica --depth 15 --size 501 --out my_basilica.png
python julia_lab.py backward exp --branches 3 --depth 6 --extent 8 --out my_exp.png
python julia_lab.py newton quartic --steps 120 --size 401 --extent 1.5 --out my_basins.png
```

## Backward iteration

The six names and default settings are

| Name | Function | Initial repelling point | Inverse depth | Square half-width |
|---|---|---|---:|---:|
| circle | z² | 1 | 12 | 1.4 |
| basilica | z² − 1 | (1+√5)/2 | 13 | 1.8 |
| cubic_i | z³ + i | it, with t³+t=1 | 9 | 1.5 |
| dust | z³ + 6 | −2 | 9 | 2.25 |
| rational | (z+1/z)/2 | i/√3, of period two | 13 | 2 |
| exp | exp(z) | fixed point near 0.31813+1.33724i | 7 | 7 |

The program includes all levels through the specified depth, counting repeated nodes with multiplicity. The six PNGs have a dark teal pixel for each occupied bin. Real coordinates increase to the right and imaginary coordinates increase upwards. For exp, `--branches B` selects `log(w)+2πik` for integers −B through B. Points outside the window remain in the inverse tree so that their later preimages may return. A finite branch sample can leave large parts of the Julia set unplotted. In fact J(exp) is the entire plane (M. Misiurewicz, *On iterates of eᶻ*, ETDS 1, 1981, pp. 103–106, DOI 10.1017/S014338570000119X). The size/depth check caps tree allocation at 1.5 million generated nodes.

The CSV records visited nodes (with multiplicity), nodes falling in the window and occupied pixels. On the default 241 × 241 grid, the rational example fills the imaginary-axis column and the cubic dust produces 39 occupied bins. Occupancy depends on spatial resolution and depth.

## Newton iteration

Each pixel center in the square [−2,2]² represents a separate initial point. The default grid has 241 pixels on each side. The iteration stops upon reaching a root to distance 10⁻⁸, hitting a pole, or exceeding the budget of 80 steps. The colors have the following meanings.

| Color | z⁴ − 1 | z³ − z |
|---|---|---|
| Teal | 1 | 1 |
| Gold | i | 0 |
| Violet | −1 | −1 |
| Blue | −i | unused |
| Light grey | unresolved | unresolved |
| Charcoal | pole | pole |

For the two root configurations, the printed solution proves that every exact point in a radius-0.001 disk about a root converges to that root. The number of steps, numerical tolerance and pixel size remain finite. The basin CSV reports the sample counts. At the default resolution for the quartic, all 480 unresolved sample points are on the two diagonals, along which every finite iterate stays on the same extended line. The center is its pole. The cubic classifies every center at this resolution.

The in-document illustrations apply the same algorithms to smaller grids, 123 × 123 in Exercise 14.19 and 91 × 91 in Exercise 14.20.
