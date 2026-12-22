#!/usr/bin/env python3
"""Certified quadrature for Exercise 6.3.9(h), using only Python's standard library.

Each quadrature sum is evaluated as an exact Fraction.  Decimal values are
for display only; the analytic error bounds are proved in section63_c.tex.
The final comparison with math.pi is diagnostic, not the certificate.
"""
from decimal import Decimal, localcontext
from fractions import Fraction
from math import pi


def g(x):
    return Fraction(4, 1) / (1 + x * x)


def quadrature(rule, n):
    if rule == "left":
        return sum((g(Fraction(k, n)) for k in range(n)), Fraction()) / n
    if rule == "midpoint":
        return sum((g(Fraction(2 * k + 1, 2 * n)) for k in range(n)), Fraction()) / n
    if rule == "trapezoidal":
        return (g(Fraction(0)) + g(Fraction(1))
                + 2 * sum((g(Fraction(k, n)) for k in range(1, n)), Fraction())) / (2 * n)
    if rule == "Simpson":
        if n % 2:
            raise ValueError("Simpson's rule requires an even number of subintervals")
        return (g(Fraction(0)) + g(Fraction(1))
                + 4 * sum((g(Fraction(k, n)) for k in range(1, n, 2)), Fraction())
                + 2 * sum((g(Fraction(k, n)) for k in range(2, n, 2)), Fraction())) / (3 * n)
    raise ValueError(rule)


def dec(value):
    return Decimal(value.numerator) / Decimal(value.denominator)


def main():
    choices = [("left", 1300), ("midpoint", 19), ("trapezoidal", 26), ("Simpson", 6)]
    with localcontext() as ctx:
        ctx.prec = 50
        for rule, n in choices:
            exact = quadrature(rule, n)
            value = dec(exact)
            if rule == "left":
                bound = 3 * Decimal(3).sqrt() / (4 * n)
                # Exact upper certificate: sqrt(3)<1732051/1000000.
                upper = Fraction(3 * 1732051, 4 * n * 1000000)
                assert Fraction(1732051, 1000000) ** 2 > 3
            elif rule == "midpoint":
                upper = Fraction(1, 3 * n * n)
                bound = dec(upper)
            elif rule == "trapezoidal":
                upper = Fraction(2, 3 * n * n)
                bound = dec(upper)
            else:
                upper = Fraction(8, 15 * n ** 4)
                bound = dec(upper)
            # The printed answer is rounded to ten digits after the decimal point.
            printed = value.quantize(Decimal("0.0000000001"))
            assert abs(exact - Fraction(printed)) <= Fraction(1, 20_000_000_000)
            assert abs(exact - Fraction(printed)) <= Fraction(1, 20_000_000_000)
            rounded_error_bound = upper + Fraction(1, 20_000_000_000)
            assert rounded_error_bound < Fraction(1, 1000)
            evaluations = n if rule in {"left", "midpoint"} else n + 1
            print(f"{rule:12s} n={n:4d} values={evaluations:4d} "
                  f"approx={printed} analytic_bound={bound:.12E} "
                  f"rounded_bound={dec(rounded_error_bound):.12E}")
            print(f"  diagnostic difference from math.pi: {float(exact) - pi:+.12e}")


if __name__ == "__main__":
    main()
