# Falconer worked solutions, Part 4: programs for Exercises 9.15–9.16

These programs accompany Chapters 9–10 of *Fractal Geometry: Mathematical
Foundations and Applications*, second edition (2003). They use **Python 3.10
or later and only the standard library**. No installation of plotting packages
is needed. Open the generated SVG files in an ordinary web browser.

Run these commands in the `programs4` directory. On Windows, replace `python`
with `py -3` if that is the available launcher.

```text
python ifs_draw.py self-test
python ifs_draw.py generator --depth 5 --out examples/koch_stage5.svg
python ifs_draw.py generator --json examples/generator_custom.json --depth 6 --out examples/branching_stage6.svg
python ifs_draw.py attractor --example gasket --points 40000 --out examples/gasket.svg
python ifs_draw.py attractor --example affine --points 40000 --counts --scales 2 8 --out examples/affine.svg
python ifs_draw.py attractor --example nonlinear --method tree --depth 7 --counts --scales 2 8 --out examples/nonlinear.svg
python ifs_draw.py attractor --json examples/affine_custom.json --points 20000 --out examples/affine_custom.svg
```

Use `python ifs_draw.py --help` or append `--help` to a subcommand to see all
options. The included `examples` directory contains the resulting pictures and
box-count tables, so the illustrations can also be viewed without running code.

## Exercise 9.15: a specified geometric generator

A generator is a list of **oriented** line segments with endpoints in the
coordinates of the initial segment from `(0,0)` to `(1,0)`. A segment from
`a` to `b`, regarded as complex numbers, specifies the direct similarity

```text
S(z) = a + (b-a) z.
```

Its length must lie strictly between zero and one. Every current oriented
segment is replaced by the image of the complete generator under the
similarity taking the initial segment to that current segment. Thus a generator
with `m` segments has `m**k` segments at stage `k`. The default generator is
the Koch curve. A custom JSON file has the schema

```json
{
  "segments": [
    [[0.0, 0.0], [0.5, 0.0]],
    [[0.5, 0.0], [1.0, 0.0]],
    [[0.5, 0.0], [0.5, -0.25]]
  ]
}
```

This example is the downward T generator used in Exercise 9.6: two half-length
top segments and a quarter-length stem. Reversing an individual segment
changes the defining similarity and may change the limit set, so orientation
is part of the input.

For a generator with contraction ratios at most `c < 1`, the compact stage
sets converge in Hausdorff distance to the IFS attractor, by Theorem 9.1.
If `E_k` is stage `k`, then `d_H(E_k,F) <= c**k d_H(E_0,F)`. This is a
statement about the exact mathematical line segments; it does not include
SVG display resolution or floating-point roundoff.

## Exercise 9.16: similarities, affinities and nonlinear contractions

The available built-in systems are:

| Name | Maps or construction | Euclidean contraction bound |
| --- | --- | --- |
| `koch` | Four direct similarities for the Koch curve | `1/3` |
| `gasket` | Three half-size corner copies of an equilateral triangle | `1/2` |
| `carpet` | Eight retained squares in the `3 x 3` grid | `1/3` |
| `affine` | Six `1/3 x 1/4` rectangles in the unit square | `1/3` |
| `nonlinear` | Four coordinate-product maps from Exercise 9.10 | `1/2` |

For `affine`, the retained grid digits are
`(0,0), (0,3), (1,1), (2,0), (2,1), (2,2)`.
The map for `(i,j)` is `(x/3+i/3,y/4+j/4)`.
For `nonlinear`, put `f1(t)=t/(2+t)` and `f2(t)=2/(2+t)`. The four maps
are `(x,y) -> (fi(x),fj(y))`, with `i,j` independently in `{1,2}`.
They preserve the unit square, and each coordinate derivative has absolute
value at most `1/2` there.

### Random iteration

The default `--method chaos` selects each map independently with equal
positive probability, discards `--burn-in` initial iterates (default 100),
and records `--points` further iterates. The default seed is 1729; equal
inputs and equal seeds give exactly reproducible output within the same
Python implementation. Changing `--seed` tests sensitivity to sampling.

For contractive maps on a compact invariant region, distances of successive
iterates to the attractor tend to zero, and the set of their accumulation
points is almost surely the entire attractor. A finite sample is an
approximation, not a coverage certificate. With a fixed burn-in and a starting
point outside the attractor, the earliest retained outlier persists when the
sample is enlarged: increase the burn-in as well to remove this error.
Uniform map probabilities need not give uniform mass across geometric
regions or grid boxes.

### Complete-word iteration

Use `--method tree --depth k` to compute all points
`S_i1 ... S_ik(start)`. This is deterministic and has `m**k` points before
coincidences. If an invariant rectangle of diameter `D` is supplied and the
start lies there, the exact point cloud has Hausdorff distance at most
`D*c**k` from the attractor. The program reports this theoretical bound;
floating-point roundoff and raster/SVG display resolution are excluded.
The default item limit is one million; raise `--max-items` deliberately
when needed. Random iteration avoids this exponential growth.

### Custom affine maps

The file `examples/affine_custom.json` is a complete example. Its schema is

```json
{
  "name": "Two anisotropic branches",
  "maps": [
    {"matrix": [[0.4, 0.0], [0.0, 0.2]], "translation": [0.0, 0.0]},
    {"matrix": [[0.4, 0.0], [0.0, 0.2]], "translation": [0.6, 0.8]}
  ],
  "start": [0.0, 0.0],
  "domain": [0.0, 1.0, 0.0, 1.0]
}
```

Every matrix is checked to have Euclidean operator norm below one. When
`domain = [xmin,xmax,ymin,ymax]` is included, all four rectangle corners
and the starting point are checked. For affine maps, the operator norm being strictly below one and the four
corner inclusions are checked by exact rational arithmetic on the original decimal
JSON input. The norm test uses positive definiteness of
the matrix I - A-transpose A. Its reported upper bound is rounded upward
internally and can be 1.0 for a contraction extremely close to one.
The four corner inclusions imply invariance of the entire rectangle.
Displayed error estimates are rounded, and orbit roundoff is excluded. The domain can be omitted: strict affine contractions on the whole
plane still have a unique compact attractor, but the program then omits the
rectangle-based error bound.

### Other nonlinear systems

The reusable Python interface accepts arbitrary callables; no expression
evaluation from JSON is used. For example:

```python
from pathlib import Path
from ifs_draw import IFS, chaos, tree, svg

f1 = lambda p: (p[0]/(2+p[0]), p[1]/(2+p[1]))
f2 = lambda p: (2/(2+p[0]), 2/(2+p[1]))
system = IFS("two nonlinear maps", [f1, f2], 0.5,
             start=(0.0, 0.0), domain=(0.0, 1.0, 0.0, 1.0))
cloud = chaos(system, count=40000, burn_in=100, seed=1729)
svg(Path("two_nonlinear.svg"), points=cloud)
```

For new callables, the user must prove that they map the region to itself
and satisfy the stated contraction bound. Those analytic facts cannot be
certified merely by sampling a numerical grid. The provided built-in examples
have the bounds stated above.

## Optional box-counting diagnostics

`--counts --scales a b` records the number of occupied half-open grid
squares of side `2**(-k)` for integers `a <= k <= b`. Counts are computed in
the original coordinates, before the SVG viewport is scaled. The companion
CSV contains these values and the successive slopes

```text
(log N_(2^(-k)) - log N_(2^(-(k-1)))) / log 2.
```

These are estimates from the **finite point cloud**, not dimension theorems.
Every finite cloud has box dimension zero. At scales smaller than the
sampling gap, counts saturate at the sample size and slopes fall toward zero;
the script marks counts reaching half the sample size. Even before saturation,
uneven sampling can miss sparsely visited parts. Compare larger point counts,
different seeds, and complete-word iterations, and use only intermediate
scales as exploratory evidence. Grid alignment can cause oscillation, so
single-scale slopes should not be treated as exact dimensions.

The accompanying mathematical solutions prove dimensions analytically where
the exercises ask for them; these numerical diagnostics do not replace those
proofs.

## Validation performed

`self-test` checks the Koch generator's total length and endpoints, an exact
binary-grid complete-word construction, reproducibility, invariant bounds for
the built-in examples, known grid counts, and parsing of the SVG output.
The supplied examples were generated successfully by the commands above.
