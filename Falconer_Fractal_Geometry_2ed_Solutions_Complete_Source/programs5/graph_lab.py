"""Draw Falconer (second edition) Exercises 11.13 and 11.14 using Python 3.9+.

Run "python graph_lab.py demo" for the two parameter sweeps, or add --help.
All curves use time in [0, 1]. Only standard-library modules are needed.
"""
import argparse
import csv
import html
import math
from pathlib import Path

TEAL = "#00777d"
INK = "#213547"


def wave(x, name):
    """One-periodic profiles with supremum norm one."""
    if name == "sine":
        return math.sin(math.tau * x)
    if name == "cosine":
        return math.cos(math.tau * x)
    if name == "triangle":
        return 1.0 - 4.0 * abs((x + 0.25) % 1.0 - 0.5)
    raise ValueError("Unknown periodic function")


def weierstrass(s, lam, terms, intervals, name):
    if not (1 < s < 2 and math.isfinite(lam) and lam > 1):
        raise ValueError("Require 1 < s < 2 and a finite lambda > 1")
    if terms < 1 or intervals < 2:
        raise ValueError("Require a positive truncation and at least two intervals")
    frequencies = [lam ** k for k in range(1, terms + 1)]
    if not all(math.isfinite(f) for f in frequencies):
        raise ValueError("The highest retained frequency exceeds floating-point range")
    if intervals < 8 * frequencies[-1]:
        raise ValueError("Use at least eight grid intervals per finest base period, "
                         "or reduce --terms. A triangle wave has additional harmonics.")
    weights = [f ** (s - 2) for f in frequencies]
    values = [sum(a * wave(f * i / intervals, name) for f, a in zip(frequencies, weights))
              for i in range(intervals + 1)]
    log_ratio = (s - 2) * math.log(lam)
    tail = math.exp((terms + 1) * log_ratio) / -math.expm1(log_ratio)
    return values, tail


def affine_parameters(heights, vertical):
    m = len(vertical)
    if m < 2 or len(heights) != m + 1:
        raise ValueError("For m branches, supply m+1 heights and m vertical factors")
    if not all(math.isfinite(x) for x in list(heights) + list(vertical)):
        raise ValueError("Only finite real data are allowed")
    if any(abs(c) >= 1 for c in vertical):
        raise ValueError("Each vertical factor must have absolute value below one")
    left, right = heights[0], heights[-1]
    return [(heights[i + 1] - heights[i] - c * (right - left), c, heights[i] - c * left)
            for i, c in enumerate(vertical)]


def affine_curve(heights, vertical, depth):
    maps = affine_parameters(heights, vertical)
    if depth < 0 or len(maps) ** depth > 1000000:
        raise ValueError("Choose a nonnegative depth producing at most one million segments")
    values = [heights[0], heights[-1]]
    for _ in range(depth):
        intervals = len(values) - 1
        next_values = []
        for a, c, b in maps:
            # Use half-open branches, then append the common right endpoint.
            next_values.extend(a * j / intervals + c * values[j] + b for j in range(intervals))
        values = next_values + [heights[-1]]
    return values


def rms_increment(values, step):
    if step < 1 or step >= len(values):
        raise ValueError("Invalid lag")
    return math.sqrt(sum((v - values[i]) ** 2 for i, v in enumerate(values[step:]))
                     / (len(values) - step))


def gallery(panels, out):
    """Panels have a common vertical scale, with time shown left-to-right."""
    cols = min(2, len(panels))
    rows = (len(panels) + cols - 1) // cols
    width, height = 565, 226
    low = min(min(values) for _, values in panels)
    high = max(max(values) for _, values in panels)
    margin = 0.06 * (high - low) if high > low else 1.0
    low, high = low - margin, high + margin
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{cols*width}" '
             f'height="{rows*height}" viewBox="0 0 {cols*width} {rows*height}">',
             '<title>Fractal graph comparisons on a common vertical scale</title>',
             '<rect width="100%" height="100%" fill="white"/>',
             f'<g font-family="sans-serif" fill="{INK}">']
    for j, (label, values) in enumerate(panels):
        ox, oy = width * (j % cols), height * (j // cols)
        left, top, w, h = ox + 46, oy + 37, width - 68, height - 68
        def y_pixel(v):
            return top + h * (high - v) / (high - low)
        parts.extend([f'<text x="{left}" y="{oy+22}" font-size="16">{html.escape(label)}</text>',
                      f'<rect x="{left}" y="{top}" width="{w}" height="{h}" '
                      'fill="none" stroke="#bcc7c9"/>',
                      f'<text x="{left-4}" y="{top+5}" text-anchor="end" font-size="11">{high:.2f}</text>',
                      f'<text x="{left-4}" y="{top+h}" text-anchor="end" font-size="11">{low:.2f}</text>',
                      f'<text x="{left}" y="{top+h+16}" font-size="11">0</text>',
                      f'<text x="{left+w}" y="{top+h+16}" text-anchor="end" font-size="11">1</text>',
                      f'<text x="{left+w/2}" y="{top+h+17}" font-size="11">t</text>'])
        if low < 0 < high:
            parts.append(f'<path d="M{left} {y_pixel(0):.2f}h{w}" stroke="#c5cbd0" stroke-dasharray="3 3"/>')
        points = ' '.join(f'{left+w*i/(len(values)-1):.2f},{y_pixel(v):.2f}' for i,v in enumerate(values))
        parts.append(f'<polyline points="{points}" fill="none" stroke="{TEAL}" stroke-width="1.0"/>')
    parts.append("</g></svg>")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(parts) + "\n", encoding="utf-8")


def write_csv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        out = csv.writer(f)
        out.writerows(rows)


def demo(directory):
    directory.mkdir(parents=True, exist_ok=True)
    params = [(1.25,2,9,"sine"), (1.75,2,9,"sine"), (1.50,2,9,"sine"),
              (1.50,8,3,"sine"), (1.50,2,9,"cosine"), (1.50,2,9,"triangle")]
    panels = []
    rows = [["s","lambda","K","profile","intervals","lag","sample_min","sample_max","increment_rms","tail_bound"]]
    for s,lam,terms,name in params:
        values, tail = weierstrass(s, lam, terms, 8192, name)
        panels.append((f"{name} / s = {s:.2f} / lambda = {lam} / K = {terms}",values))
        rows.append([s,lam,terms,name,8192,37/8192,min(values),max(values),rms_increment(values,37),tail])
    gallery(panels,directory/"weierstrass.svg")
    write_csv(directory/"weierstrass.csv", rows)
    heights = [0.,1.,0.]
    factors = [(.55,.55),(.85,.85),(.70,.70),(.55,.85),(.85,.55),(.70,-.70)]
    panels = []
    rows = [["c_left","c_right","depth","segments","y_quarter","y_three_quarters","sample_min","sample_max","example_11_4_box_dimension"]]
    for vertical in factors:
        values = affine_curve(heights,vertical,10)
        n = len(values)-1
        panels.append((f"c = ({vertical[0]:.2f}, {vertical[1]:.2f}) / depth = 10",values))
        dim = 1+math.log2(sum(vertical)) if min(vertical) > .5 else ""
        rows.append([*vertical,10,n,values[n//4],values[3*n//4],min(values),max(values),dim])
    gallery(panels,directory/"self_affine.svg")
    write_csv(directory/"self_affine.csv",rows)


def self_test():
    sine = [wave(i/4,"sine") for i in range(5)]
    triangle = [wave(i/4,"triangle") for i in range(5)]
    assert all(math.isclose(a,b,abs_tol=1e-14) for a,b in zip(sine,triangle))
    a,tail = weierstrass(1.5,2,2,128,"cosine")
    b,_ = weierstrass(1.5,2,4,128,"cosine")
    assert max(abs(x-y) for x,y in zip(a,b)) <= tail
    assert math.isclose(a[0],2**(-0.5)+0.5)
    _, near_one_tail = weierstrass(1.75, math.nextafter(1.0, 2.0), 1, 16, "sine")
    assert math.isfinite(near_one_tail) and near_one_tail > 1
    nodes = [-2.,1.,-.5,3.]
    cs = [.4,-.3,.8]
    maps = affine_parameters(nodes,cs)
    for i,(a,c,b) in enumerate(maps):
        assert math.isclose(c*nodes[0]+b,nodes[i],abs_tol=1e-12)
        assert math.isclose(a+c*nodes[-1]+b,nodes[i+1],abs_tol=1e-12)
    old = affine_curve(nodes,cs,2)
    new = affine_curve(nodes,cs,3)
    assert all(math.isclose(x,y,abs_tol=1e-12) for x,y in zip(old,new[::3]))
    assert len(new)==28 and new[-1]==nodes[-1]
    asymmetric = affine_curve([0.,1.,0.],[.55,.85],4)
    assert math.isclose(asymmetric[4],1.05) and math.isclose(asymmetric[12],1.35)
    mirror = affine_curve([0.,1.,0.],[.85,.55],4)[::-1]
    assert all(math.isclose(x,y,abs_tol=1e-12) for x,y in zip(asymmetric,mirror))
    print("Passed waveform, tail, endpoint, nesting, quarter-point and reflection checks.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command",required=True)
    examples = commands.add_parser("demo",help="Reproduce all sample figures and CSV tables")
    examples.add_argument("--out",type=Path,default=Path("examples"))
    commands.add_parser("self-test",help="Run deterministic correctness checks")
    w = commands.add_parser("weierstrass",help="Draw one sampled finite series")
    w.add_argument("--s",type=float,default=1.5)
    w.add_argument("--lam",type=float,default=2)
    w.add_argument("--terms",type=int,default=8)
    w.add_argument("--intervals",type=int,default=8192)
    w.add_argument("--wave",choices=("sine","cosine","triangle"),default="sine")
    w.add_argument("--out",type=Path,default=Path("weierstrass.svg"))
    a = commands.add_parser("affine",help="Draw one joined self-affine interpolation graph")
    a.add_argument("--heights",nargs="+",type=float,default=[0.,1.,0.])
    a.add_argument("--vertical",nargs="+",type=float,default=[.7,.7])
    a.add_argument("--depth",type=int,default=9)
    a.add_argument("--out",type=Path,default=Path("self_affine.svg"))
    args = parser.parse_args()
    try:
        if args.command=="demo":
            demo(args.out)
        elif args.command=="self-test":
            self_test()
        elif args.command=="weierstrass":
            values, tail = weierstrass(args.s,args.lam,args.terms,args.intervals,args.wave)
            gallery([(f"{args.wave} / s = {args.s} / lambda = {args.lam} / K = {args.terms}",values)],args.out)
            print(f"Uniform truncation bound: {tail:.8g}")
        else:
            values = affine_curve(args.heights,args.vertical,args.depth)
            gallery([(f"Self-affine interpolant / depth = {args.depth}",values)],args.out)
    except (ValueError,OverflowError,OSError) as exc:
        parser.exit(2,f"Error: {exc}\n")


if __name__ == "__main__":
    main()
