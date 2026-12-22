#!/usr/bin/env python3
"""Falconer, Fractal Geometry (2nd ed.), Exercises 9.15 and 9.16.

Python 3.10+; standard library only. SVG pictures open in a web browser.
See README.md for mathematics, examples, JSON schemas and limitations.
"""
from __future__ import annotations

import argparse
import csv
import html
import json
import math
import random
import sys
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Callable, List, Sequence, Tuple

Point = Tuple[float, float]
Segment = Tuple[Point, Point]
Map = Callable[[Point], Point]
Box = Tuple[float, float, float, float]


@dataclass(frozen=True)
class Affine:
    a: float
    b: float
    c: float
    d: float
    tx: float = 0.0
    ty: float = 0.0

    def __call__(self, p: Point) -> Point:
        x, y = p
        return self.a*x + self.b*y + self.tx, self.c*x + self.d*y + self.ty

    def lipschitz(self) -> float:
        """Numerical largest singular value, scaled to avoid overflow of squares."""
        scale = max(abs(v) for v in (self.a, self.b, self.c, self.d))
        if scale == 0:
            return 0.0
        a, b, c, d = (v / scale for v in (self.a, self.b, self.c, self.d))
        return scale * ((math.hypot(a + d, b - c) + math.hypot(a - d, b + c)) / 2)

    def contraction_bound(self) -> float:
        """Check I - A^T A exactly for the stored coefficients; round the bound up."""
        entries = (self.a, self.b, self.c, self.d)
        if any(abs(v) >= 1 for v in entries):
            raise ValueError('Every affine matrix must have Euclidean operator norm below 1.')
        a, b, c, d = map(Fraction, entries)
        x, y, z = a*a + c*c, b*b + d*d, a*b + c*d
        if x >= 1 or y >= 1 or (1-x)*(1-y) <= z*z:
            raise ValueError('Every affine matrix must have Euclidean operator norm below 1.')
        bound = min(1.0, self.lipschitz())
        while True:
            t = Fraction(bound)**2
            if t >= x and t >= y and (t-x)*(t-y) >= z*z:
                return bound
            bound = math.nextafter(bound, 1.0)

    def preserves(self, domain: Box) -> bool:
        """For an affine map, the rectangle test reduces to its four vertices."""
        x0, x1, y0, y1 = map(Fraction, domain)
        a, b, c, d, tx, ty = map(Fraction, (self.a, self.b, self.c, self.d, self.tx, self.ty))
        return all(x0 <= a*x + b*y + tx <= x1 and y0 <= c*x + d*y + ty <= y1
                   for x in (x0, x1) for y in (y0, y1))


@dataclass
class IFS:
    name: str
    maps: Sequence[Map]
    contraction: float
    start: Point = (0.0, 0.0)
    domain: Box | None = None


def similarity_from_segment(p: Point, q: Point) -> Affine:
    """The direct similarity sending (0,0) to p and (1,0) to q."""
    x, y = q[0]-p[0], q[1]-p[1]
    return Affine(x, -y, y, x, p[0], p[1])


def koch_generator() -> List[Segment]:
    pts = [(0.0,0.0), (1/3,0.0), (0.5,math.sqrt(3)/6), (2/3,0.0), (1.0,0.0)]
    return list(zip(pts, pts[1:]))


def examples(name: str) -> IFS:
    if name == 'koch':
        maps = [similarity_from_segment(p,q) for p,q in koch_generator()]
        return IFS(name, maps, 1/3)
    if name == 'gasket':
        maps = [Affine(.5,0,0,.5,x,y) for x,y in [(0,0),(.5,0),(.25,math.sqrt(3)/4)]]
        return IFS(name, maps, .5, domain=(0,1,0,1))
    if name == 'carpet':
        maps = [Affine(1/3,0,0,1/3,i/3,j/3) for i in range(3) for j in range(3) if (i,j)!=(1,1)]
        return IFS(name, maps, 1/3, domain=(0,1,0,1))
    if name == 'affine':
        digits = [(0,0),(0,3),(1,1),(2,0),(2,1),(2,2)]
        maps = [Affine(1/3,0,0,1/4,i/3,j/4) for i,j in digits]
        return IFS(name, maps, 1/3, domain=(0,1,0,1))
    if name == 'nonlinear':
        # Product of the one-dimensional IFS in Exercise 9.10.
        fs = [lambda x:x/(2+x), lambda x:2/(2+x)]
        maps = [(lambda p,f=f,g=g:(f(p[0]),g(p[1]))) for f in fs for g in fs]
        return IFS(name, maps, .5, domain=(0,1,0,1))
    raise ValueError('Unknown example: '+name)


def finite_number(x: object) -> float:
    if isinstance(x, bool) or not isinstance(x, (int,float,Fraction)) or not math.isfinite(x):
        raise ValueError('Coordinates and matrix entries must be finite numbers.')
    return float(x)


def read_point(p: object) -> Point:
    if not isinstance(p, list) or len(p)!=2:
        raise ValueError('A point must be an array of two numbers.')
    return finite_number(p[0]), finite_number(p[1])


def load_generator(path: Path) -> List[Segment]:
    data = json.loads(path.read_text(encoding='utf-8'))
    raw = data.get('segments', [])
    if not raw:
        raise ValueError('A generator needs a nonempty segments array.')
    result = []
    for entry in raw:
        if not isinstance(entry,list) or len(entry)!=2:
            raise ValueError('Each segment must be [[x0,y0],[x1,y1]].')
        p,q = read_point(entry[0]),read_point(entry[1])
        ratio = math.dist(p,q)
        if not 0 < ratio < 1:
            raise ValueError('Each generator segment must have length strictly between 0 and 1.')
        result.append((p,q))
    return result


def load_affine_ifs(path: Path) -> IFS:
    data = json.loads(path.read_text(encoding='utf-8'), parse_float=Fraction)
    maps = []
    exact_maps = []
    bounds = []
    for item in data.get('maps', []):
        rows = item.get('matrix', [])
        if not isinstance(rows,list) or len(rows)!=2:
            raise ValueError('Each matrix must have two rows.')
        r0,r1 = read_point(rows[0]),read_point(rows[1])
        t = read_point(item.get('translation',[0,0]))
        f = Affine(*r0,*r1,*t)
        exact = Affine(*rows[0], *rows[1], *item.get('translation', [0,0]))
        bounds.append(exact.contraction_bound())
        exact_maps.append(exact)
        maps.append(f)
    if not maps:
        raise ValueError('An IFS needs a nonempty maps array.')
    start = read_point(data.get('start',[0,0]))
    domain = data.get('domain')
    if domain is not None:
        if not isinstance(domain,list) or len(domain)!=4:
            raise ValueError('domain must be [xmin,xmax,ymin,ymax].')
        domain = tuple(finite_number(v) for v in domain)
        x0,x1,y0,y1 = domain
        if x0>=x1 or y0>=y1:
            raise ValueError('The domain rectangle must have positive width and height.')
        if not (x0<=start[0]<=x1 and y0<=start[1]<=y1):
            raise ValueError('The starting point must be in the domain.')
        exact_box = tuple(data['domain'])
        sx, sy = data.get('start', [0,0])
        if not (exact_box[0] <= sx <= exact_box[1] and exact_box[2] <= sy <= exact_box[3]):
            raise ValueError('The starting point must be in the domain.')
        if not all(f.preserves(exact_box) for f in exact_maps):
            raise ValueError('A map does not preserve the specified rectangle.')
    return IFS(str(data.get('name',path.stem)), maps, max(bounds), start, domain)


def substitute(generator: Sequence[Segment], depth: int, max_segments: int=1000000) -> List[Segment]:
    if depth<0 or len(generator)**depth>max_segments:
        raise ValueError('Invalid depth or segment count exceeds --max-items.')
    segments: List[Segment] = [((0.0,0.0),(1.0,0.0))]
    for _ in range(depth):
        new = []
        for p,q in segments:
            outer = similarity_from_segment(p,q)
            new.extend((outer(a),outer(b)) for a,b in generator)
        segments = new
    return segments


def chaos(ifs: IFS, count: int, burn_in: int, seed: int) -> List[Point]:
    if count<=0 or burn_in<0:
        raise ValueError('The sample size must be positive and burn-in nonnegative.')
    rng = random.Random(seed)
    p=ifs.start
    output=[]
    for i in range(count+burn_in):
        p=ifs.maps[rng.randrange(len(ifs.maps))](p)
        if not all(math.isfinite(x) for x in p):
            raise ValueError('A map produced a nonfinite coordinate.')
        if i>=burn_in:
            output.append(p)
    return output


def tree(ifs: IFS, depth: int, max_points: int=1000000) -> List[Point]:
    if depth<0 or len(ifs.maps)**depth>max_points:
        raise ValueError('Invalid depth or tree size exceeds --max-items.')
    points=[ifs.start]
    for _ in range(depth):
        points=[f(p) for f in ifs.maps for p in points]
    return points


def svg(path: Path, points: Sequence[Point]=(), segments: Sequence[Segment]=(), title: str='IFS', size: int=800) -> None:
    cloud=list(points) if points else [p for pair in segments for p in pair]
    if not cloud:
        raise ValueError('No points or segments to draw.')
    xmin,xmax=min(x for x,y in cloud),max(x for x,y in cloud)
    ymin,ymax=min(y for x,y in cloud),max(y for x,y in cloud)
    span=max(xmax-xmin,ymax-ymin,1e-6)
    scale=(size-90)/span
    cx,cy=(xmin+xmax)/2,(ymin+ymax)/2
    def screen(p: Point) -> Point:
        return size/2+scale*(p[0]-cx),size/2-scale*(p[1]-cy)+15
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">',
         f'<title>{html.escape(title)}</title>', '<rect width="100%" height="100%" fill="white"/>',
         '<text x="28" y="30" font-family="sans-serif" font-size="18" fill="#213547">'+html.escape(title)+'</text>']
    if segments:
        commands=[]
        for p,q in segments:
            a,b=screen(p),screen(q)
            commands.append(f'M{a[0]:.4f},{a[1]:.4f}L{b[0]:.4f},{b[1]:.4f}')
        out.append('<path d="'+' '.join(commands)+'" fill="none" stroke="#00777d" stroke-width="0.8"/>')
    if points:
        commands=[]
        for p in points:
            a=screen(p)
            commands.append(f'M{a[0]:.4f},{a[1]:.4f}h0.01')
        out.append('<path d="'+' '.join(commands)+'" fill="none" stroke="#00777d" stroke-width="1.15" stroke-linecap="round"/>')
    out.append('</svg>')
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text('\n'.join(out)+'\n',encoding='utf-8')


def box_counts(points: Sequence[Point], first: int=2, last: int=9) -> List[Tuple[int,float,int,float|None]]:
    if first<0 or last<=first or last>40:
        raise ValueError('Require 0 <= first < last <= 40 for box counts.')
    rows=[]
    prev=None
    for k in range(first,last+1):
        scale=2**k
        n=len({(math.floor(x*scale),math.floor(y*scale)) for x,y in points})
        slope=None if prev is None else math.log(n/prev,2)
        rows.append((k,2.0**(-k),n,slope))
        prev=n
    return rows


def write_counts(path: Path, points: Sequence[Point], first: int, last: int) -> None:
    rows=box_counts(points,first,last)
    with path.open('w',newline='',encoding='utf-8') as handle:
        w=csv.writer(handle)
        w.writerow(['k','epsilon','occupied_grid_squares','successive_log2_slope'])
        w.writerows(rows)
    print('Box counts:',path)
    for k,eps,n,slope in rows:
        tag=' (sample saturation)' if n>=len(points)/2 else ''
        print(f'  2^-{k:2d}: {n:7d} cells; local slope '+('---' if slope is None else f'{slope:.5f}')+tag)
    print('Finite-cloud counts are diagnostics, not a proof of a fractal dimension.')


def self_test() -> None:
    import tempfile
    import xml.etree.ElementTree as ET
    g=koch_generator()
    first=substitute(g,1)
    assert len(first)==4 and math.isclose(sum(math.dist(a,b) for a,b in first),4/3)
    assert first[0][0]==(0,0) and first[-1][1]==(1,0)
    for affine in (Affine(1e200, 0, 0, 1e200), Affine(.75, .75, .25, .25)):
        try:
            affine.contraction_bound()
        except ValueError:
            pass
        else:
            raise AssertionError('Accepted a non-contraction')
    assert Affine(.5,0,0,.5).contraction_bound() == .5
    assert not Affine(.5,0,0,.5,.5+1e-13,0).preserves((0,1,0,1))
    interval=IFS('interval',[Affine(.5,0,0,.5),Affine(.5,0,0,.5,.5,0)],.5)
    assert sorted(x for x,y in tree(interval,5))==[i/32 for i in range(32)]
    for name in ['koch','gasket','carpet','affine','nonlinear']:
        system=examples(name)
        a=chaos(system,2000,40,1729)
        assert a==chaos(system,2000,40,1729)
        assert 0<=system.contraction<1
        if system.domain:
            x0,x1,y0,y1=system.domain
            assert all(x0-1e-12<=x<=x1+1e-12 and y0-1e-12<=y<=y1+1e-12 for x,y in a)
    nonlinear=examples('nonlinear')
    corners=[(0,0),(0,1),(1,0),(1,1)]
    assert all(0<=z<=1 for f in nonlinear.maps for p in corners for z in f(p))
    assert [r[2] for r in box_counts([(0.,0.),(.75,.75)],0,2)]==[1,2,2]
    with tempfile.TemporaryDirectory() as temp:
        p=Path(temp)/'test.svg'
        svg(p,segments=substitute(g,3),title='A & B')
        root=ET.parse(p).getroot()
        assert root.tag.endswith('svg') and root.find('{http://www.w3.org/2000/svg}title').text=='A & B'
    print('Self-test passed: geometry, exact binary grid, reproducibility, invariant domains, counts and SVG.')


def main(argv: Sequence[str] | None=None) -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest='command',required=True)
    sub.add_parser('self-test',help='Run deterministic checks.')
    gen=sub.add_parser('generator',help='Replace each oriented segment by a scaled generator.')
    gen.add_argument('--json',type=Path,help='Custom generator; the default is the Koch generator.')
    gen.add_argument('--depth',type=int,default=5)
    gen.add_argument('--max-items',type=int,default=1000000)
    gen.add_argument('--out',type=Path,default=Path('koch.svg'))
    att=sub.add_parser('attractor',help='Draw a contractive IFS by chaos game or complete-word iteration.')
    group=att.add_mutually_exclusive_group()
    group.add_argument('--example',choices=['koch','gasket','carpet','affine','nonlinear'],default='gasket')
    group.add_argument('--json',type=Path,help='Custom affine IFS JSON file.')
    att.add_argument('--method',choices=['chaos','tree'],default='chaos')
    att.add_argument('--points',type=int,default=50000)
    att.add_argument('--burn-in',type=int,default=100)
    att.add_argument('--seed',type=int,default=1729)
    att.add_argument('--depth',type=int,default=7)
    att.add_argument('--max-items',type=int,default=1000000)
    att.add_argument('--out',type=Path,default=Path('attractor.svg'))
    att.add_argument('--counts',action='store_true',help='Also write finite-point grid counts to a CSV file.')
    att.add_argument('--scales',type=int,nargs=2,default=[2,9],metavar=('FIRST','LAST'))
    args=parser.parse_args(argv)
    try:
        if args.command=='self-test':
            self_test()
        elif args.command=='generator':
            g=load_generator(args.json) if args.json else koch_generator()
            segments=substitute(g,args.depth,args.max_items)
            svg(args.out,segments=segments,title=f'Generator substitution: stage {args.depth}')
            print(f'Wrote {args.out}: {len(segments)} segments.')
        else:
            system=load_affine_ifs(args.json) if args.json else examples(args.example)
            points=(tree(system,args.depth,args.max_items) if args.method=='tree' else
                    chaos(system,args.points,args.burn_in,args.seed))
            svg(args.out,points=points,title=f'{system.name}: {args.method}, {len(points)} points')
            print(f'Wrote {args.out}: {len(points)} points; contraction bound {system.contraction:.8g}.')
            if system.domain:
                x0,x1,y0,y1=system.domain
                diameter=math.hypot(x1-x0,y1-y0)
                if args.method=='tree':
                    print(f'Theoretical Hausdorff error bound (rounded for display; orbit roundoff excluded): {diameter*system.contraction**args.depth:.8g}.')
                else:
                    print(f'Theoretical distance-to-attractor bound (rounded for display; orbit roundoff excluded): {diameter*system.contraction**args.burn_in:.8g}.')
                    print('This bounds individual point distances, not coverage of the whole attractor.')
            if args.counts:
                write_counts(args.out.with_suffix('.box.csv'),points,*args.scales)
    except (ValueError,KeyError,TypeError,OSError,OverflowError) as exc:
        parser.exit(2,'Error: '+str(exc)+'\n')


if __name__=='__main__':
    main()
