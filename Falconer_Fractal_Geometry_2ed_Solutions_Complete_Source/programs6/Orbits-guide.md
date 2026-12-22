# Iterated maps and differential equations

The Python 3.9+ standard-library script `orbits.py` supplies the computational experiments for Exercises 13.4, 13.7, 13.12 and 13.13. Run these commands in the folder containing the script.

```text
python orbits.py self-test
python orbits.py demo --out orbits_examples
python orbits.py population sine .86 --initial .27 --out sine.csv
python orbits.py plane baker --params .30 --initial 1 .267 1000003 --out baker.svg
python orbits.py plane henon --params 1.4 .3 --initial 0 0 --burn 300 --count 4000 --out henon.svg
python orbits.py flow lorenz --params 10 28 2.6666666666666665 --initial 1 1 1 --out lorenz.svg
python orbits.py flow rossler --params .173 .4 8.5 --h .005 --transient 240 --duration 120 --out rossler.svg
```

* `population` accepts logistic, sine, ricker, quadratic and rational with the textbook formulas. The rational family uses a=1. Its output is an orbit CSV. The demo uses starting point .27, discards 700 iterates and checks the next 128. A lag p is reported when every available pair p steps apart differs by less than 1e−9. The minimum such p in 1,…,32 is kept; an empty field means none was detected.
* `plane` accepts baker, henon, cat or spiral. The baker initial data (m,y,q) specify (m/q,y); the cat data (m,n,q) specify (m/q,n/q). Use modest integer CLI numerators and denominators (up to 2^53−1). The models keep numerators in integer arithmetic along the expansive directions, avoiding a dyadic orbit collapse after a few dozen binary floating-point iterations. The original seam convention is retained at x=1/2,1. For the spiral, supply initial (x,y) and parameters (radius multiplier, angle in radians). Individual plots can use a different burn and number of iterates. To test another map, pass its update function and an initial state to the generic `orbit` function.
* `flow` uses fixed-step classical RK4. The Lorenz parameters are (sigma,r,b), the Rössler parameters (a,b,c). Transient and duration are measured in time units. Stride is the number of integration steps between saved samples. The demo discards through time 240, samples every .01 on (240,360] for its statistics, and plots every fourth member of that array (first time 240.01). The single-flow command samples after every stride from the end of the transient (first saved time transient + stride·h).
* In `flows.csv`, the sign-change statistic counts consecutive sampled x values of opposite sign, treating zero as nonnegative. Peak statistics use sample triples u<v and v≥w. Roundoff-level oscillations near equilibria can generate local peaks with negligible amplitude. Compare peak ranges with the scale of the orbit.
* `demo` recreates three SVG galleries, three CSVs and the two TikZ figure fragments printed in the solutions. Each full-gallery panel displays its physical axis limits and has its own scale. Flow panels show x,z for Lorenz and x,y for Rössler, connected in chronological order. The coordinate boxes in the print previews are fixed. Finite observations and short-time step refinement do not establish long-time pointwise accuracy or chaos.
