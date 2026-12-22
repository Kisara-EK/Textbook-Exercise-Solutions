"""Reproduce the numerical examples in Zorich I, Section 5.6 solutions.
Uses only Python's standard library.  Values are textbook ideal-model
calculations, not medical, engineering, or environmental recommendations.
Run: python section56_numerics.py
"""
import json
import math
from pathlib import Path

KCAL_J = 4184.0
alpha_solid = 2000.0**2 / (2 * 1000 * KCAL_J)
alpha_liquid = 3000.0**2 / (2 * 2500 * KCAL_J)
def efficiency(x):
    return alpha_liquid * x*x / math.expm1(x)
lo, hi = 1., 2.
for _ in range(80):
    mid = (lo + hi)/2
    if 2*(1-math.exp(-mid))-mid > 0:
        lo = mid
    else:
        hi = mid
xstar=(lo+hi)/2

def barometric(h, theta):
    u=h/7800.
    delta=theta/273.
    return math.exp(-u/(1+delta)), math.exp(-u)*(1+u*delta)
B = 78000/273
beta = .0065
gamma = 10/(B*beta)
def lapse(h):
    return (1-beta*h/288)**gamma

def euler_kepler(N, periods=1, retain=100):
    """N steps per 2*pi; simultaneous forward-Euler updates."""
    h=2*math.pi/N
    x,y,vx,vy=1.,0.,0.,1.
    coords=[(x,y)]
    angle=0.
    prev_angle=0.
    stride=max(1,N*periods//retain)
    for j in range(1,N*periods+1):
        r=math.hypot(x,y)
        ax,ay=-x/r**3,-y/r**3
        x,y,vx,vy=x+h*vx,y+h*vy,vx+h*ax,vy+h*ay
        ang=math.atan2(y,x)
        angle+=(ang-prev_angle+math.pi)%(2*math.pi)-math.pi
        prev_angle=ang
        if j%stride==0:
            coords.append((x,y))
    r=math.hypot(x,y)
    return dict(N=N, periods=periods, h=h, x=x,y=y,r=r,
                error=math.hypot(x-1,y),energy=(vx*vx+vy*vy)/2-1/r,
                angular_momentum=x*vy-y*vx,angle=angle,coords=coords)

out={
 'rocket':dict(alpha_solid=alpha_solid,alpha_liquid=alpha_liquid,
     city_eta=efficiency((60/3.6)/3000),orbit_eta=efficiency(8000/3000),
     xstar=xstar,vstar_kms=3*xstar,massratio=math.expm1(xstar),
     max_multiplier=xstar*xstar/math.expm1(xstar),etamax=efficiency(xstar)),
 'pressure':{str(h):{str(th):barometric(h,th) for th in (-40,0,40)} for h in (0,1000,5000,10000)},
 'gamma':gamma,
 'mine':{str(d):dict(iso273=math.exp(d/7800),iso288=math.exp(d/(7800*288/273)),lapse=lapse(-d)) for d in (1000,3000,9000)},
 'titicaca':dict(lapse=lapse(3810),oxygen=lapse(3810)/5,iso273=math.exp(-3810/7800)),
 'radium':{str(t):dict(log10_ratio=-12+t/1600*math.log10(2)) for t in (100000,1000000,5000000000)},
 'radium_age_ceiling':1600*math.log2(10**12),
 'iron':dict(dose=21*67,restored7=201*(1-math.exp(-1)),fraction7=(1-math.exp(-1))/7,limiting_fraction=1/7,t95=-7*math.log(.05),t99=-7*math.log(.01)),
 'phosphorus':dict(decay_lifetime=14.3/math.log(2),biological_lifetime=1/(1/9.4-math.log(2)/14.3)),
 'absorption':{name:math.exp(-k*1000) for name,k in [('ultraviolet',.014),('blue',.00046),('green',.00044),('red',.0029)]},
 'exponential':{str(x):dict(exact=math.exp(x),h01=(1.1)**round(x/.1),h001=(1.01)**round(x/.01),h0001=(1.001)**round(x/.001)) for x in (.5,1,2)},
 'kepler_table':[euler_kepler(N) for N in (100,400,1600,6400)],
 'kepler_plots':[euler_kepler(N,4,160) for N in (100,400)]
}
for t,r in out['radium'].items():
    L=r['log10_ratio']
    power=math.floor(L)
    r['mantissa']=10**(L-power)
    r['power']=power
print(json.dumps(out,indent=2))
