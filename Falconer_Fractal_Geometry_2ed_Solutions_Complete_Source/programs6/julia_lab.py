"""Experiments for Falconer, Exercises 14.19 and 14.20. Python 3.9+, standard library."""
import argparse
import cmath
import csv
import math
from pathlib import Path
import struct
import zlib

# Index 0 is the background of a backward-orbit plot.
WHITE, INK = (255, 255, 255), (0, 109, 117)
JULIA_PALETTE = [WHITE, INK]
# The last two entries indicate an unresolved orbit and a pole.
BASIN_PALETTE = [(13, 122, 126), (231, 171, 59), (123, 90, 163), (92, 157, 209),
                 (217, 220, 221), (32, 44, 54)]
ROOTS = {"quartic": (1, 1j, -1, -1j), "cubic": (1, 0, -1)}
DEFAULTS = {"circle": (12, 1.4), "basilica": (13, 1.8), "cubic_i": (9, 1.5),
            "dust": (9, 2.25),
            "rational": (13, 2.0), "exp": (7, 7.0)}


def seed(model):
    if model == "circle":
        return 1
    if model == "basilica":
        return (1 + math.sqrt(5)) / 2
    if model == "cubic_i":
        low, high = 2/3, 1.0
        for _ in range(60):
            mid = (low+high)/2
            if mid**3 + mid < 1:
                low = mid
            else:
                high = mid
        return 1j*((low+high)/2)
    if model == "dust":
        return -2
    if model == "rational":
        return 1j / math.sqrt(3)
    # Principal log contracts the closed radius-.05 disk about .32+1.34i.
    z = .32 + 1.34j
    for _ in range(140):
        z = cmath.log(z)
    return z


def preimages(model, w, branches):
    if model in ("circle", "basilica"):
        root = cmath.sqrt(w + (1 if model == "basilica" else 0))
        return (root, -root)
    if model in ("dust", "cubic_i"):
        root = (w - (6 if model == "dust" else 1j)) ** (1/3)
        omega = complex(-0.5, math.sqrt(3)/2)
        return (root, root * omega, root * omega.conjugate())
    if model == "rational":
        radical = cmath.sqrt(w*w - 1)
        a, b = w + radical, w - radical
        large = a if abs(a) >= abs(b) else b
        # The two preimages have product one. Avoid cancellation in the smaller one.
        return (large, 1 / large)
    if w == 0:
        return ()
    base = cmath.log(w)
    return tuple(base + 2j*math.pi*k for k in range(-branches, branches+1))


def raster_backward(model, size, extent, depth, branches):
    degree = 2 * branches + 1 if model == "exp" else 3 if model in ("dust", "cubic_i") else 2
    if depth > 24 or sum(degree**k for k in range(depth+1)) > 1500000:
        raise ValueError("Reduce depth or logarithm branches to at most 1,500,000 nodes")
    rows = [bytearray(size) for _ in range(size)]
    current = [seed(model)]
    plotted = visited = 0
    scale = size / (2 * extent)
    for level in range(depth+1):
        for z in current:
            visited += 1
            col = math.floor((z.real+extent) * scale)
            row = math.floor((extent-z.imag) * scale)
            if 0 <= row < size and 0 <= col < size:
                plotted += 1
                rows[row][col] = 1
        if level < depth:
            current = [v for w in current for v in preimages(model, w, branches)]
    return rows, visited, plotted


def newton_step(model, z):
    if model == "quartic":
        if z == 0:
            return None
        return (.75*z + .25*(1/z)**3)
    if abs(z) > 1:
        return 2*z / (3 - (1/z)**2)
    denominator = 3*z*z - 1
    if denominator == 0:
        return None
    return 2*z**3 / denominator


def basin(model, z, limit, tolerance):
    roots = ROOTS[model]
    for level in range(limit+1):
        for index, root in enumerate(roots):
            if abs(z-root) <= tolerance:
                return index
        if level == limit:
            break
        try:
            z = newton_step(model, z)
        except (OverflowError, ZeroDivisionError):
            return 4
        if z is None:
            return 5
        if not (math.isfinite(z.real) and math.isfinite(z.imag)):
            return 4
    return 4


def raster_basins(model, size, extent, limit, tolerance):
    step = 2 * extent / size
    # A centered grid puts the origin exactly at the middle pixel when size is odd.
    xs = [(i - (size-1)/2) * step for i in range(size)]
    return [bytearray(basin(model, complex(x, y), limit, tolerance) for x in xs)
            for y in reversed(xs)]


def png_write(path, rows, palette):
    def chunk(tag, payload):
        return (struct.pack(">I", len(payload)) + tag + payload +
                struct.pack(">I", zlib.crc32(tag + payload)))
    n = len(rows)
    header = struct.pack(">IIBBBBB", n, n, 8, 3, 0, 0, 0)
    raw = b"".join(b"\0"+row for row in rows)
    data = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) +
            chunk(b"PLTE", bytes(c for color in palette for c in color)) +
            chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def demo(out, size):
    out.mkdir(parents=True, exist_ok=True)
    with (out/"julia_counts.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(("map","grid","half_width","depth","nodes_with_multiplicity",
                         "nodes_in_window","occupied_pixels"))
        for model, (depth, extent) in DEFAULTS.items():
            rows, visited, plotted = raster_backward(model, size, extent, depth, 2)
            png_write(out/(model+".png"), rows, JULIA_PALETTE)
            writer.writerow((model,size,extent,depth,visited,plotted,sum(map(sum, rows))))
    with (out/"basin_counts.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(("map","grid","half_width","max_steps","tolerance","root_order",
                         "root_1","root_2","root_3","root_4","unresolved","pole"))
        for model in ROOTS:
            rows = raster_basins(model, size, 2, 80, 1e-8)
            png_write(out/("newton_"+model+".png"), rows, BASIN_PALETTE)
            counts = [sum(row.count(i) for row in rows) for i in range(6)]
            writer.writerow((model,size,2,80,1e-8,"1;i;-1;-i" if model=="quartic" else "1;0;-1",
                             *counts[:3],counts[3] if model=="quartic" else "",*counts[4:]))


def self_test():
    def forward(model,z):
        if model == "circle":
            return z*z
        if model == "basilica":
            return z*z-1
        if model in ("dust", "cubic_i"):
            return z**3+(6 if model == "dust" else 1j)
        if model == "rational":
            return (z+1/z)/2
        return cmath.exp(z)
    for model in DEFAULTS:
        w = seed(model)
        for v in preimages(model,w,2):
            assert abs(forward(model,v)-w) < 1e-12
        close = forward(model,forward(model,w)) if model=="rational" else forward(model,w)
        assert abs(close-w) < 1e-12
    for z in preimages("circle",.6+.8j,2):
        assert abs(abs(z)-1) < 1e-15
    for z in preimages("rational",2j,2):
        assert abs(z.real) < 1e-15
    assert basin("quartic",0,80,1e-8) == 5
    for model, roots in ROOTS.items():
        for j, root in enumerate(roots):
            assert basin(model,root+1e-3j,80,1e-8) == j
        z = .8+.37j
        assert abs(newton_step(model,z.conjugate())-newton_step(model,z).conjugate()) < 1e-14
    z = .8+.37j
    assert abs(newton_step("quartic",1j*z)-1j*newton_step("quartic",z)) < 1e-14
    assert abs(newton_step("cubic",-z)+newton_step("cubic",z)) < 1e-14
    print("Passed seed, inverse-branch, rational-circle, Newton, pole and symmetry checks.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="task", required=True)
    sub.add_parser("self-test")
    examples = sub.add_parser("demo")
    examples.add_argument("--out", type=Path, default=Path("julia_examples"))
    examples.add_argument("--size", type=int, default=241)
    backward = sub.add_parser("backward")
    backward.add_argument("map", choices=DEFAULTS)
    backward.add_argument("--depth", type=int)
    backward.add_argument("--branches", type=int, default=2, help="Use logarithm branches -B to B")
    newton = sub.add_parser("newton")
    newton.add_argument("map", choices=ROOTS)
    newton.add_argument("--steps", type=int, default=80)
    newton.add_argument("--tolerance", type=float, default=1e-8)
    for p in (backward, newton):
        p.add_argument("--size", type=int, default=241)
        p.add_argument("--extent", type=float, help="Half-width of square about zero")
        p.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.task == "self-test":
        self_test()
        return
    if not 2 <= args.size <= 2000:
        parser.error("Choose a grid size from 2 through 2000")
    if args.task == "demo":
        demo(args.out,args.size)
        return
    extent = args.extent if args.extent is not None else (2 if args.task=="newton" else DEFAULTS[args.map][1])
    if not (1e-12 <= extent <= 1e12):
        parser.error("Choose a finite half-width between 1e-12 and 1e12")
    if args.task == "newton":
        if not (0 < args.tolerance <= .001 and 0 <= args.steps <= 100000):
            parser.error("Choose 0 < tolerance <= .001 and 0 <= steps <= 100000")
        rows = raster_basins(args.map,args.size,extent,args.steps,args.tolerance)
        palette = BASIN_PALETTE
    else:
        depth = DEFAULTS[args.map][0] if args.depth is None else args.depth
        if not (0 <= depth <= 24 and 0 <= args.branches <= 100):
            parser.error("Choose 0 <= depth <= 24 and 0 <= branches <= 100")
        try:
            rows, visited, plotted = raster_backward(args.map,args.size,extent,depth,args.branches)
        except ValueError as error:
            parser.error(str(error))
        print(f"{plotted} of {visited} nodes fall in the window (counting multiplicity)")
        palette = JULIA_PALETTE
    png_write(args.out,rows,palette)


if __name__ == "__main__":
    main()
