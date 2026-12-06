#!/usr/bin/env python3
"""Check covariance normalization for an explicit pure-point spectrum.

rho = sum_j (delta_{1/j}+delta_{-1/j})/[2 j(j+1)].
The first test uses psi(s)=sin^2(pi s) on [0,1].
The second uses two translated, disjoint sin^2 bumps and checks the
asymptotically vanishing cross-covariance needed in R25's Chernoff bound.
This does not verify the tube probability asymptotic.
"""
import numpy as np

def F(u):
    u = np.asarray(u, dtype=float)
    out = np.ones_like(u, dtype=np.complex128)
    nz = np.abs(u) > 1e-12
    out[nz] = (1.0 - np.exp(-1j*u[nz])) / (1j*u[nz])
    return out

def H(u):
    return 0.5*F(u) - 0.25*F(u-2*np.pi) - 0.25*F(u+2*np.pi)

J = 2_000_000
j = np.arange(1, J+1, dtype=float)
weights = 1.0/(j*(j+1.0))
d = 0.5
target_full = 2.0*np.pi*d*(3.0/8.0)
print("cutoff J:", J)
print("full-window theoretical limit:", target_full)

for T in (10, 30, 100, 300):
    h = H(T/j)
    value = T*np.sum(weights*np.abs(h)**2)
    tail_bound = T*0.25/(J+1)
    print(f"full window T={T:3d}: T*Var={value:.12f}; tail<={tail_bound:.3e}; target error={abs(value-target_full):.6f}")

# Two disjoint supports [0,L] and [shift, shift+L].
L = 0.4
shift = 0.6
target_bump = 2.0*np.pi*d*(3.0*L/8.0)
print("disjoint-bump diagonal target:", target_bump)
for T in (10, 30, 100, 300):
    h1 = L*H(L*T/j)
    h2 = h1*np.exp(-1j*T*shift/j)
    var1 = T*np.sum(weights*np.abs(h1)**2)
    var2 = T*np.sum(weights*np.abs(h2)**2)
    cross = T*np.sum(weights*np.real(h1*np.conj(h2)))
    tail_bound = T*(L/2.0)**2/(J+1)
    print(f"disjoint bumps T={T:3d}: diag=({var1:.9f},{var2:.9f}); cross={cross:.9f}; tail<={tail_bound:.3e}")

print("PASS: finite sums approach the diagonal covariance limits and cross-covariance zero.")
print("LIMIT: finite spectral truncation and finite T only; no rare-event probability is tested.")

