# Falconer • Part 5 graph experiments

The program covers Exercises 11.13 and 11.14 of *Fractal Geometry: Mathematical Foundations and Applications*, second edition. It uses Python 3.9 or later and the standard library. Open the SVG files in any browser and zoom to inspect fine detail. All panels in each comparison sheet share the same horizontal and vertical scales. The original coordinates are used for all measurements.

Run these commands in the directory containing `graph_lab.py`:

```text
python graph_lab.py self-test
python graph_lab.py demo --out examples
python graph_lab.py weierstrass --s 1.6 --lam 3 --terms 6 --intervals 8192 --wave triangle --out my_series.svg
python graph_lab.py affine --heights 0 1 0 --vertical 0.55 0.85 --depth 10 --out my_interpolant.svg
```

On Windows the `py -3` launcher may replace `python`. Each subcommand has a `--help` option. The deterministic `demo` command recreates all four files in `examples/`.

## Periodic profiles (11.13)

The finite approximation is the sum of `lam**((s-2)*k) * g(lam**k * t)` for k from 1 through K. The built-in functions have period one and supremum norm one. They are sine, cosine and the continuous piecewise-linear triangular wave taking the values 0, 1, 0, −1, 0 at 0, 1/4, 1/2, 3/4, 1. With r = λ^(s−2), the uniform truncation bound is r^(K+1)/(1−r). The bound concerns the finite sum before sampling. Large s slows convergence. An alternative profile can be added to `wave`; if its supremum norm exceeds one, multiply the tail estimate by that norm.

The comparison uses 8,192 equal time intervals and finest base frequency 512. The increment RMS is the square root of the mean of (W[(i+37)/8192] − W[i/8192])² over all 8,156 admissible starting locations, without periodic wraparound. The plotted sample minimum and maximum are taken over all 8,193 vertices. For λ=2 the retained frequencies are 2,4,…,512. For λ=8 only 8,64,512 remain. With λ=2 and a sine profile, raising s from 1.25 to 1.75 increases the observed RMS from about 0.099 to 0.712.

`demo` creates `weierstrass.svg` and `weierstrass.csv`. The user-facing CLI requires at least eight grid intervals per fastest retained base period. The examples use sixteen. This is a plotting resolution choice. A triangular profile has harmonics beyond its base frequency. The CSV records finite-sum, finite-grid statistics. Orders of approximation and dimensions of infinite graphs require analytic estimates.

## Self-affine interpolation (11.14)

Choose m+1 heights y_0,…,y_m at knots i/m and m vertical factors c_i with |c_i|<1. The i-th map in (11.8) has b_i=y_(i−1)−c_i y_0 and a_i=y_i−y_(i−1)−c_i(y_m−y_0). These formulas make consecutive pieces join at every knot. Conversely the knots and c_i recover any system of form (11.8) with the fixed endpoints and joining condition (11.10). Nonuniform and signed factors are accepted.

The program starts with the straight endpoint chord and applies the graph interpolation operator k times. It draws the exact stage-k polygon up to floating-point rounding. A level has m^k segments. The one-million-segment limit prevents unintended allocations. For comparison, the examples fix knots (0,0), (1/2,1), (1,0) and use level ten. Positive factors in (1/2,1) give dimension 1+log₂(c_1+c_2) by Example 11.4. In particular (.70,.70) and (.55,.85) have the same dimension, yet their graphs differ already at the quarter points. The signed example reverses vertical deviations on the right branch. The CSV leaves the textbook formula column empty in that case.

`demo` creates `self_affine.svg` and `self_affine.csv`. The two small figures in the solutions use lower orders for readability at print scale. The Weierstrass inset has λ=2, K=4 and uses a 256-interval grid. The self-affine inset uses stage 6.

The self-test checks profile values, the truncation bound against a longer finite sum, the interpolation endpoints for a nonsymmetric signed system, inclusion of earlier vertices, quarter-point values and reflection under exchange of vertical factors.
