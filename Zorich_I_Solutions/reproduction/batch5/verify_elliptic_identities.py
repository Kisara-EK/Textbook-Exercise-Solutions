"""Check the algebraic identities in Exercise 5.7.5.

Optional verification only; the TeX manuscript contains the proofs.
Requires sympy. Run: python verify_elliptic_identities.py
"""
import sympy as S

x = S.symbols('x', positive=True)
lam = S.symbols('lambda', positive=True)
rows = [
    (1, 1, 1, x/S.sqrt(1-x*x), 1, 1-lam),
    (-1, -1, 1, x, 1, lam),
    (-1, -1, 1, 1/(S.sqrt(lam)*x), -1, lam),
    (-1, -1, -1, 1/S.sqrt(1-(1-lam)*x*x), 1, 1-lam),
    (1, -1, 1, x/S.sqrt(1+lam-x*x), 1/S.sqrt(1+lam), 1/(1+lam)),
    (1, -1, -1, 1/(S.sqrt(lam)*S.sqrt(1-x*x)), 1/S.sqrt(1+lam), lam/(1+lam)),
    (-1, 1, 1, S.sqrt(1-x*x), -1/S.sqrt(1+lam), lam/(1+lam)),
    (-1, 1, -1, 1/S.sqrt(1-x*x), 1/S.sqrt(1+lam), 1/(1+lam)),
]
for i, (s1, s2, sign, u, c, k2) in enumerate(rows, 1):
    Du = sign*(1+s1*u*u)*(1+s2*lam*u*u)
    residual = S.factor(S.diff(u, x)**2*(1-x*x)*(1-k2*x*x)-c*c*Du)
    assert residual == 0, (i, residual)
    # On the stated connected domains, the derivative has constant sign.
    orientation = S.sign(S.diff(u, x).subs({lam:S.Rational(1,3), x:S.Rational(1,3)}))
    assert orientation == S.sign(S.sympify(c).subs(lam, S.Rational(1,3)))
    print(f'Real substitution row {i}: squared identity and orientation pass')

z, a, kappa, m = S.symbols('z a kappa m')
q = 1+kappa
D = 1-q*z+kappa*z*z
D0 = D.subs(z, a)
D1 = S.diff(D, z).subs(z, a)
c0 = -2*(m-1)*a*D0
c1 = (3-2*m)*(D0+a*D1)
c2 = (4-2*m)*(D1+a*kappa)
c3 = (5-2*m)*kappa
# Numerator after differentiating x*sqrt(D(x^2))/(x^2-a)^(m-1).
numerator = (D+z*S.diff(D,z))*(z-a)-2*(m-1)*z*D
assert S.factor(numerator-(c0+c1*(z-a)+c2*(z-a)**2+c3*(z-a)**3)) == 0
print('General repeated-pole recurrence: pass')
assert S.factor(c1.subs(m,m+1).subs(a,1)-(1-2*m)*(kappa-1)) == 0
assert S.factor(c1.subs(m,m+1).subs(a,1/kappa)-(1-2*m)*(1-kappa)/kappa) == 0
print('Both branch-point pole coefficients: pass')
