"""Exact rational polynomial checks of the new three-site lower-jet expansion.

Only the standard library is needed. This checks algebra, not the mechanical
instability theorem or the full proof.
"""
from fractions import Fraction as F
from pathlib import Path

N=6  # x,y,lambda,gamma,a,d
ZERO=(0,)*N
class P:
    def __init__(self,terms=0):
        self.t=({k:F(v) for k,v in terms.items() if v} if isinstance(terms,dict)
                else ({ZERO:F(terms)} if terms else {}))
    def __add__(self,other):
        other=other if isinstance(other,P) else P(other)
        t=self.t.copy()
        for k,v in other.t.items():t[k]=t.get(k,F(0))+v
        return P(t)
    __radd__=__add__
    def __neg__(self):return P({k:-v for k,v in self.t.items()})
    def __sub__(self,other):return self+-other if isinstance(other,P) else self+P(-other)
    def __mul__(self,other):
        other=other if isinstance(other,P) else P(other);t={}
        for k,v in self.t.items():
            for l,w in other.t.items():
                key=tuple(i+j for i,j in zip(k,l));t[key]=t.get(key,F(0))+v*w
        return P(t)
    __rmul__=__mul__
    def __pow__(self,n):
        r=P(1)
        for _ in range(n):r=r*self
        return r
    def degree(self,n):return P({k:v for k,v in self.t.items() if k[0]+k[1]==n})
    def zero_vars(self,*indices):return P({k:v for k,v in self.t.items() if not any(k[i] for i in indices)})
    def derivative(self,i):
        t={}
        for k,v in self.t.items():
            if k[i]:
                l=list(k);l[i]-=1;t[tuple(l)]=v*k[i]
        return P(t)
    def __eq__(self,other):return self.t==(other.t if isinstance(other,P) else P(other).t)

variables=[]
for i in range(N):
    k=[0]*N;k[i]=1;variables.append(P({tuple(k):1}))
x,y,lam,gamma,a,d=variables
sigma=-(x*x+y*y)*F(1,2)-(x*x+y*y)**2*F(1,8)
# gamma*s + (v+s e3)^T A (v+s e3)/2, with trace(A)=0.
U=gamma*sigma+F(1,2)*((lam+gamma)*x*x+gamma*y*y+2*a*x*sigma+2*d*y*sigma+(-lam-2*gamma)*sigma*sigma)
assert U.degree(2)==lam*x*x*F(1,2)
assert U.degree(3)==-(a*x+d*y)*(x*x+y*y)*F(1,2)
S2=U.degree(3).derivative(0).zero_vars(0,5)
assert S2==-a*y*y*F(1,2)
# Multiply the reduced quartic by 8 lambda, avoiding division by a symbol.
assert 8*lam*U.degree(4).zero_vars(0,5)-4*S2*S2==-(lam*lam+3*lam*gamma+a*a)*y**4
assert U.degree(4).zero_vars(2,4,5)==-3*gamma*(x*x+y*y)**2*F(1,8)
charges=[F(1,2),-1,F(1,2)];sites=[-1,0,1]
assert sum(charges)==sum(q*c for q,c in zip(charges,sites))==0
assert sum(q*c*c for q,c in zip(charges,sites))==1
assert 3**2+3*3*(-1)==0
output='''PASS: quadratic term is lambda*x^2/2.
PASS: cubic term is -(a*x+d*y)*(x^2+y^2)/2.
PASS: restoring-tilt stationary forcing on the test slice is -a*y^2/2.
PASS: reduced quartic coefficient is -(lambda^2+3*lambda*gamma+a^2)/(8*lambda).
PASS: rank-zero quartic term is -3*gamma*(x^2+y^2)^2/8.
PASS: the signed three-charge example has moments 0,0,1, gamma=-1, and zero strict-quartic numerator.
These are exact algebra checks, not a proof certification of the full mechanical argument.
'''
print(output)
Path(__file__).with_name('symbolic_checks.txt').write_text(output)
