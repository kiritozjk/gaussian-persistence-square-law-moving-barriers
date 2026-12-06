#!/usr/bin/env python3
"""Finite deterministic checks for the R25 moving-tube example.
This does not simulate or verify the asymptotic probability exponent.
"""
import numpy as np

def lower(s):
    return 0.35 * np.sin(2.0 * np.pi * s) - 0.08

def upper(s):
    return lower(s) + 0.28

s = np.linspace(0.0, 1.0, 1_000_001)
a = lower(s)
b = upper(s)
width = b - a
m = np.maximum(a, np.minimum(0.0, b))
formula_m2 = np.maximum(a, 0.0)**2 + np.maximum(-b, 0.0)**2

assert np.min(width) > 0.0
assert np.max(np.abs(m*m - formula_m2)) < 1e-14

delta = 0.2
mid = 0.5 * (a + b)
m_delta = (1.0 - delta) * m + delta * mid
lower_margin = m_delta - a
upper_margin = b - m_delta
min_margin = min(float(lower_margin.min()), float(upper_margin.min()))
assert min_margin >= delta * float(width.min()) / 2.0 - 1e-12

d = 0.5
integral = float(np.trapezoid(m*m, s))
rate = integral / (4.0 * np.pi * d)

print("uniform tube width:", float(width.min()))
print("positive-lower-bound fraction:", float(np.mean(a > 0.0)))
print("negative-upper-bound fraction:", float(np.mean(b < 0.0)))
print("straddling-zero fraction:", float(np.mean((a <= 0.0) & (b >= 0.0))))
print("projection identity max error:", float(np.max(np.abs(m*m-formula_m2))))
print("convex-interior margin:", min_margin)
print("integral of nearest-zero profile squared:", integral)
print("d for the explicit pure-point measure:", d)
print("predicted exponent:", rate)
print("PASS: deterministic tube geometry and rate integral checks.")
print("LIMIT: this does not verify the large-T probability asymptotic.")

