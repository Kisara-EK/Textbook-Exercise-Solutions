"""Targeted arithmetic and symbolic checks; these do not certify whole proofs."""
from fractions import Fraction as Q
from math import factorial
import sympy as s
import mpmath as mp
mp.mp.dps=65
# Exact minimal degree for exp(x) on [-3,5].
lo=sum((Q(5**k,factorial(k)) for k in range(16,19)),Q(0))
hi=Q(5**17,factorial(17))/(1-Q(5,18))
assert lo>Q(1,100) and hi<Q(1,100)
print('M1.9: N=15 fails, N=16 succeeds:',float(lo),float(hi))
x=s.symbols('x');q=x**3/((1-x)*(1+x)**2)
assert s.simplify(s.diff(q,x)-x*x*(3-x)/((1-x)**2*(1+x)**3))==0
for alpha in [-1,s.Rational(-1,2),0,s.Rational(1,2),1,s.Rational(3,2)]:
 print('M1.6:',alpha,s.series((1+x)**alpha,x,0,5))
print('M1.10:',s.series(s.tan(x),x,0,11))
R=mp.mpf(6400000);theta=mp.findroot(lambda t:2*R*(mp.tan(t)-t)-1,.006)
print('M1.11 exact height:',mp.nstr(R*(1/mp.cos(theta)-1),20))
c=mp.findroot(lambda t:4*t**3+3*t-2,.55)
assert abs(c-mp.mpf('.5'))<mp.mpf('1e-60')
print('M2.11 detachment cosine:',mp.nstr(c,20))
for val in [Q(3,2),Q(17,12),Q(577,408)]: print('M3.11 error:',mp.nstr(mp.mpf(val.numerator)/val.denominator-mp.sqrt(2),20))
# Signed Bernoulli remainders, including m=0, tested at several scales.
for n in [1,2,5,30]:
 for m in range(5):
  b=lambda k:mp.mpf(str(s.bernoulli(k)))
  H=mp.fsum(1/mp.mpf(k) for k in range(1,n+1))
  base=mp.log(n)+mp.euler+1/(2*mp.mpf(n))-mp.fsum(b(2*k)/(2*k*mp.mpf(n)**(2*k)) for k in range(1,m+1))
  ratio=(H-base)/(-b(2*m+2)/((2*m+2)*mp.mpf(n)**(2*m+2)))
  assert 0<ratio<1,(n,m,ratio)
  base=(n+mp.mpf('.5'))*mp.log(n)-n+mp.log(2*mp.pi)/2+mp.fsum(b(2*k)/(2*k*(2*k-1)*mp.mpf(n)**(2*k-1)) for k in range(1,m+1))
  ratio=(mp.loggamma(n+1)-base)/(b(2*m+2)/((2*m+1)*(2*m+2)*mp.mpf(n)**(2*m+1)))
  assert 0<ratio<1,(n,m,ratio)
  z=mp.mpf(n)
  base=1/z+1/(2*z*z)+mp.fsum(b(2*k)/z**(2*k+1) for k in range(1,m+1))
  ratio=(mp.polygamma(1,z)-base)/(b(2*m+2)/z**(2*m+3))
  assert 0<ratio<1,(n,m,ratio)
print('D.6: all 60 signed remainder checks passed.')
# Euler--MacLaurin identity for polynomial inputs and several truncation orders.
u=s.symbols('u')
for degree in range(7):
 f=u**degree
 for m in range(1,7):
  rhs=s.integrate(f,(u,0,1))
  for k in range(1,m+1):
   bk=-s.Rational(1,2) if k==1 else s.bernoulli(k)
   df=s.diff(f,u,k-1);rhs+=bk/s.factorial(k)*(df.subs(u,1)-df.subs(u,0))
  rhs+=(-1)**(m+1)*s.integrate(s.bernoulli(m,u)*s.diff(f,u,m)/s.factorial(m),(u,0,1))
  assert s.simplify(rhs-f.subs(u,0))==0
print('D.4: all 42 exact polynomial identities passed.')
# Bernoulli finite-difference definition.
for n in range(8):
 poly=sum(s.Rational(1,m+1)*sum((-1)**k*s.binomial(m,k)*(u+k)**n for k in range(m+1)) for m in range(n+1))
 assert s.expand(poly-s.bernoulli(n,u))==0
print('D.2: first eight finite-difference polynomial identities passed.')
