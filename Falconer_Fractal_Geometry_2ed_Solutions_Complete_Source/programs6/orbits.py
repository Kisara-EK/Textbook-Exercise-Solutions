"""Orbit experiments for Falconer (second edition), Exercises 13.4, 13.7, 13.12–13.

Python 3.9+, standard library. Run 'python orbits.py demo --out orbits_examples'.
"""
import argparse
import csv
import html
import math
from pathlib import Path

POPULATION = {
    "logistic": [0.5, 2, 2.8, 3.2, 3.5, 3.83, 3.95],
    "sine": [.65, .81, .86],
    "ricker": [1.1, 2.25, 2.55],
    "quadratic": [1.8, 2.2, 2.5],
    "rational": [7, 16, 26],
}
PLANAR = {
    "baker": ((1, .267, 1000003), (.30,), 300, 4000),
    "henon": ((0., 0.), (1.4, .3), 300, 4000),
    "cat": ((1, 713801, 1000003), (), 300, 4000),
    "spiral": ((1., 0.), (.98, .35), 0, 160),
}
FLOW = {
    "lorenz": [(10, .5, 8/3), (10, 14, 8/3), (10, 28, 8/3),
               (6, 28, 8/3), (10, 28, 4)],
    "rossler": [(.08, .4, 8.5), (.10, .4, 8.5), (.125, .4, 8.5), (.173, .4, 8.5),
                (.173, .2, 8.5), (.173, .4, 6)],
}


def population_step(model, x, lam):
    if model == "logistic":
        return lam * x * (1-x)
    if model == "sine":
        return lam * math.sin(math.pi*x)
    if model == "ricker":
        return x * math.exp(lam*(1-x))
    if model == "quadratic":
        return x * (1+lam*(1-x))
    if model == "rational":
        return lam*x / (1+x)**5  # a=1
    raise ValueError("Unknown population model")


def orbit(step, initial, burn, count):
    """Return states at integer times burn+1,...,burn+count."""
    if burn < 0 or count <= 0:
        raise ValueError("Require burn >= 0 and count > 0")
    state = initial
    for _ in range(burn):
        state = step(state)
    out = []
    for _ in range(count):
        state = step(state)
        out.append(state)
    return out


def detected_period(values):
    for p in range(1, min(32, len(values)//2)+1):
        if max(abs(a-b) for a,b in zip(values, values[p:])) < 1e-9:
            return p
    return None


def planar(model, init, params, burn, count):
    """Integer numerators prevent finite binary precision from erasing the baker orbit."""
    sizes = {"baker": (3,1), "cat": (3,0), "henon": (2,2), "spiral": (2,2)}
    if (len(init), len(params)) != sizes[model]:
        raise ValueError("Initial data/parameter counts do not fit the model; see the guide")
    if model in ("baker", "cat"):
        u = int(init[0])
        q = int(init[2])
        if u != init[0] or q != init[2] or q < 1 or not 0 <= u <= q:
            raise ValueError("Expected a valid integer numerator and positive denominator")
    if model == "baker":
        lam, = params
        y = init[1]
        if not (0 < lam < .5 and 0 <= y <= 1):
            raise ValueError("Baker requires 0 < lambda < 1/2 and 0 <= y <= 1")
        def step(p):
            n, v = p
            return (2*n, lam*v) if 2*n <= q else (2*n-q, lam*v+.5)
        points = orbit(step, (u,y), burn, count)
        return [(n/q,v) for n,v in points]
    if model == "cat":
        v = int(init[1])
        if v != init[1] or v < 0 or v > q:
            raise ValueError("Expected two integer cat-map numerators in [0,q]")
        points = orbit(lambda p: ((p[0]+p[1])%q, (p[0]+2*p[1])%q), (u,v), burn, count)
        return [(n/q,m/q) for n,m in points]
    if model == "henon":
        a,b = params
        step = lambda p: (1 + p[1] - a*p[0]**2, b*p[0])
    else:
        rho,theta = params
        co,si = rho*math.cos(theta),rho*math.sin(theta)
        step = lambda p: (co*p[0]-si*p[1],si*p[0]+co*p[1])
    return orbit(step, init, burn, count)


def vector_field(model, params):
    if len(params) != 3:
        raise ValueError("Supply exactly three flow parameters")
    if model == "lorenz":
        sigma,r,b = params
        return lambda x,y,z: (sigma*(y-x),r*x-y-x*z,x*y-b*z)
    a,b,c = params
    return lambda x,y,z: (-y-z,x+a*y,b+z*(x-c))


def rk4(field, point, h):
    x,y,z = point
    a,b,c = field(x,y,z)
    d,e,f = field(x+h*a/2,y+h*b/2,z+h*c/2)
    g,i,j = field(x+h*d/2,y+h*e/2,z+h*f/2)
    k,m,n = field(x+h*g,y+h*i,z+h*j)
    return (x+h*(a+2*d+2*g+k)/6, y+h*(b+2*e+2*i+m)/6,
            z+h*(c+2*f+2*j+n)/6)


def flow(model, params, init, h, transient, duration, stride):
    if len(init) != 3 or h <= 0 or transient < 0 or duration <= 0 or stride < 1:
        raise ValueError("Need 3 initial coordinates, h>0, transient>=0, duration>0, stride>=1")
    first, length = round(transient/h),round(duration/h)
    if not (length and math.isclose(first*h,transient,abs_tol=1e-10)
            and math.isclose(length*h,duration,abs_tol=1e-10) and length >= stride):
        raise ValueError("Times must be integral numbers of steps with at least one saved sample")
    f = vector_field(model, params)
    point = tuple(init)
    out = []
    for n in range(1, first+length+1):
        point = rk4(f,point,h)
        if not all(math.isfinite(v) for v in point):
            raise ValueError("Nonfinite ODE state; reduce step size or change the requested interval")
        if n > first and (n-first)%stride == 0:
            out.append(point)
    return out


def write_csv(path, header, rows):
    with path.open("w",encoding="utf-8",newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


def plot(path, panels):
    """Each panel gives label, axes, points, and whether to join successive samples."""
    pw,ph = 470,245
    rows = (len(panels)+1)//2
    width = pw*min(2,len(panels))
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{ph*rows}" '
             f'viewBox="0 0 {width} {ph*rows}"><rect width="100%" height="100%" fill="white"/>',
             '<g font-family="sans-serif" fill="#213547">']
    for i,(title,axes,points,lines) in enumerate(panels):
        ox,oy = (i%2)*pw,(i//2)*ph
        xs,ys=zip(*points)
        def limits(v):
            lo,hi=min(v),max(v)
            padding=max(.04*(hi-lo), .01*max(1,abs(lo),abs(hi)))
            return lo-padding,hi+padding
        x0,x1=limits(xs)
        y0,y1=limits(ys)
        left,top,w,h=ox+62,oy+35,pw-82,ph-90
        def project(x,y):
            return (left+w*(x-x0)/(x1-x0), top+h*(y1-y)/(y1-y0))
        coords=[project(x,y) for x,y in points]
        parts.extend([f'<text x="{left}" y="{oy+20}" font-size="15">{html.escape(title)}</text>',
                      f'<rect x="{left}" y="{top}" width="{w}" height="{h}" fill="none" stroke="#a3b5bf"/>'])
        for xp,yp,anchor,label in [(left,top+h+16,"start",f"{x0:.3g}"),(left+w,top+h+16,"end",f"{x1:.3g}"),
                                    (left-6,top+9,"end",f"{y1:.3g}"),(left-6,top+h,"end",f"{y0:.3g}"),
                                    (left+w/2,top+h+26,"middle",axes[0]),(left-20,top+h/2,"end",axes[1])]:
            parts.append(f'<text x="{xp}" y="{yp}" text-anchor="{anchor}" font-size="12">{label}</text>')
        if lines:
            data=' '.join(f'{x:.2f},{y:.2f}' for x,y in coords)
            x0p,y0p=coords[0]
            parts.append(f'<circle cx="{x0p:.2f}" cy="{y0p:.2f}" r="1.1" fill="#00777d"/>')
            parts.append(f'<polyline fill="none" stroke="#00777d" stroke-width="0.72" points="{data}"/>')
        else:
            parts.extend(f'<circle fill="#00777d" cx="{x:.2f}" cy="{y:.2f}" r=".7"/>' for x,y in coords)
    parts.append("</g></svg>")
    path.write_text("\n".join(parts),encoding="utf-8")


def tex_figure(path, panels):
    # Standalone pgf coordinates on a common physical panel size, with original axis bounds.
    content=[r"\begin{center}", r"\begin{tikzpicture}[x=1cm,y=1cm,font=\scriptsize]"]
    for i,(title,axes,points,bounds,lines) in enumerate(panels):
        x0,x1,y0,y1=bounds
        title={"Henon":r"H\'enon","Rossler":r"R\"ossler"}.get(title,title)
        w,h=5.1,2.45
        coords=[(w*(x-x0)/(x1-x0), h*(y-y0)/(y1-y0)) for x,y in points]
        if not all(-.001 <= x <= w+.001 and -.001 <= y <= h+.001 for x,y in coords):
            raise ValueError("Preview axis bounds must contain every plotted sample")
        content += [rf"\begin{{scope}}[xshift={i*6.8}cm]",
                    rf"\draw[black!30,line width=.25pt] (0,0) rectangle ({w},{h});",
                    rf"\node[above] at ({w/2},{h}) {{{title}}};",
                    rf"\node[below] at (0,0) {{${x0:g}$}};",
                    rf"\node[below] at ({w},0) {{${x1:g}$}};",
                    rf"\node[below] at ({w/2},0) {{${axes[0]}$}};",
                    rf"\node[left] at (0,0) {{${y0:g}$}};",
                    rf"\node[left] at (0,{h}) {{${y1:g}$}};",
                    rf"\node[left] at (0,{h/2}) {{${axes[1]}$}};"]
        if lines:
            for index in range(0,len(coords)-1,45):
                part=coords[index:index+46]
                curve="--".join(f"({x:.3f},{y:.3f})" for x,y in part)
                content.append(r"\draw[teal,line width=.28pt] "+curve+";")
        else:
            for index in range(0,len(coords),32):
                part=coords[index:index+32]
                markers=" ".join(f"({x:.3f},{y:.3f}) circle[radius=.4pt]" for x,y in part)
                content.append(r"\path[fill=teal] "+markers+";")
        content.append(r"\end{scope}")
    content.extend([r"\end{tikzpicture}",r"\end{center}"])
    path.write_text("\n".join(content)+"\n",encoding="utf-8")


def demo(out):
    out.mkdir(parents=True,exist_ok=True)
    populations=[]
    for name,values in POPULATION.items():
        for lam in values:
            xs=orbit(lambda x: population_step(name,x,lam),.27,700,128)
            p=detected_period(xs)
            populations.append((name,lam,.27,700,128,min(xs),max(xs),p or ""))
    write_csv(out/"population.csv",["model","lambda","initial","burn","samples","min","max","lag"],populations)
    panels=[]
    snapshots=[]
    summaries=[]
    for name,(init,params,burn,n) in PLANAR.items():
        points=planar(name,init,params,burn,n)
        if name in ("baker","henon"):
            bounds=(0,1,0,.72) if name=="baker" else (-1.3,1.3,-.4,.4)
            snapshots.append((name.capitalize(),("x","y"),points[:650],bounds,False))
        xs,ys=zip(*points)
        summaries.append((name,burn,n,min(xs),max(xs),min(ys),max(ys)))
        panels.append((f"{name} / {n} iterates",("x","y"),points,name=="spiral"))
    plot(out/"planar.svg",panels)
    tex_figure(out/"planar_preview.tex",snapshots)
    snapshots=[]
    write_csv(out/"planar.csv",["model","burn","samples","xmin","xmax","ymin","ymax"],summaries)
    stats=[]
    for model,all_params in FLOW.items():
        panels=[]
        for params in all_params:
            pts=flow(model,params,(1,1,1),.01,240,120,1)
            xs,ys,zs=zip(*pts)
            sign_changes=sum((a<0)!=(b<0) for a,b in zip(xs,xs[1:]))
            peaks=[v for u,v,w in zip(xs,xs[1:],xs[2:]) if u<v and v>=w]
            stats.append([model,*params,min(xs),max(xs),min(zs),max(zs),sign_changes,len(peaks),
                          min(peaks) if peaks else "",max(peaks) if peaks else ""])
            j=2 if model=="lorenz" else 1
            points=[(p[0],p[j]) for p in pts[::4]]
            label=", ".join(f"{v:.4g}" for v in params)
            if params == ((10,28,8/3) if model=="lorenz" else (.173,.4,8.5)):
                n=1600 if model=="lorenz" else 4200
                step=3 if model=="lorenz" else 6
                bounds=(-20,20,0,50) if model=="lorenz" else (-13,16,-16,14)
                preview=[(q[0],q[j]) for q in pts[:n:step]]
                snapshots.append((model.capitalize(),("x","z" if j==2 else "y"),preview,bounds,True))
            panels.append((f"{model} / {label}",("x","z" if j==2 else "y"),points,True))
        plot(out/(model+".svg"),panels)
    tex_figure(out/"flows_preview.tex",snapshots)
    write_csv(out/"flows.csv",["model","param1","param2","param3","xmin","xmax","zmin","zmax",
                               "x_sign_changes","x_local_maxima","peak_x_min","peak_x_max"],stats)


def self_test():
    assert math.isclose(population_step("logistic",.5,3.2),.8)
    assert detected_period([.3,.7]*64)==2
    assert planar("baker",(1,.2,2),(.3,),0,2)==[(1.,.06),(1.,.518)]
    assert planar("cat",(1,2,7),(),0,1)==[(3/7,5/7)]
    assert planar("henon",(0.,0.),(1.4,.3),0,2)==[(1.,0.),(1-1.4,.3)]
    assert math.isclose(math.hypot(*planar("spiral",(1.,0.),(.98,.35),0,3)[-1]),.98**3)
    # Fourth-order convergence on a known solution.
    def linear(x,y,z):
        return (x,-y,0.)
    errors=[]
    for n in (8,16):
        p=(1.,1.,0.)
        for _ in range(n):
            p=rk4(linear,p,1/n)
        errors.append(abs(p[0]-math.e))
    assert 14 < errors[0]/errors[1] < 17
    for model,params in [("lorenz",(10,28,8/3)),("rossler",(.173,.4,8.5))]:
        ends=[flow(model,params,(1,1,1),h,0,1,1)[-1] for h in (.01,.005,.0025)]
        assert math.dist(ends[1],ends[2]) < math.dist(ends[0],ends[1])/8
    print("Passed recurrence, rational-coordinate, RK4 accuracy and short-time refinement checks.")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="action",required=True)
    sub.add_parser("self-test")
    d=sub.add_parser("demo")
    d.add_argument("--out",type=Path,default=Path("orbits_examples"))
    p=sub.add_parser("population")
    p.add_argument("model",choices=POPULATION)
    p.add_argument("lam",type=float)
    p.add_argument("--initial",type=float,default=.27)
    p.add_argument("--burn",type=int,default=700)
    p.add_argument("--count",type=int,default=128)
    p.add_argument("--out",type=Path,default=Path("population_orbit.csv"))
    g=sub.add_parser("plane")
    g.add_argument("model",choices=PLANAR)
    g.add_argument("--params",nargs="*",type=float)
    g.add_argument("--initial",nargs="+",type=float)
    g.add_argument("--burn",type=int)
    g.add_argument("--count",type=int)
    g.add_argument("--out",type=Path,default=Path("orbit.svg"))
    o=sub.add_parser("flow")
    o.add_argument("model",choices=FLOW)
    o.add_argument("--params",nargs=3,type=float)
    o.add_argument("--initial",nargs=3,type=float,default=(1,1,1))
    o.add_argument("--h",type=float,default=.01)
    o.add_argument("--transient",type=float,default=240)
    o.add_argument("--duration",type=float,default=120)
    o.add_argument("--stride",type=int,default=4)
    o.add_argument("--out",type=Path,default=Path("flow.svg"))
    args=parser.parse_args()
    try:
        if args.action=="self-test":
            self_test()
        elif args.action=="demo":
            demo(args.out)
        else:
            args.out.parent.mkdir(parents=True,exist_ok=True)
            if args.action=="population":
                xs=orbit(lambda x: population_step(args.model,x,args.lam),args.initial,args.burn,args.count)
                write_csv(args.out,["iterate","x"],enumerate(xs,args.burn+1))
            elif args.action=="plane":
                init,params,burn,count=PLANAR[args.model]
                points=planar(args.model,args.initial if args.initial is not None else init,
                              args.params if args.params is not None else params,
                              burn if args.burn is None else args.burn,count if args.count is None else args.count)
                plot(args.out,[(args.model,("x","y"),points,args.model=="spiral")])
            else:
                params=args.params if args.params is not None else ((10.,28.,8/3) if args.model=="lorenz" else (.173,.4,8.5))
                pts=flow(args.model,params,args.initial,args.h,args.transient,args.duration,args.stride)
                j=2 if args.model=="lorenz" else 1
                plot(args.out,[(args.model,("x","z" if j==2 else "y"),[(p[0],p[j]) for p in pts],True)])
    except (ValueError, ZeroDivisionError, OverflowError, OSError) as exc:
        parser.exit(2,f"Error: {exc}\n")


if __name__ == "__main__":
    main()
