# Prior-art review and contribution boundary

Research note: *Exact persistence rates for purely singular Gaussian spectra: fixed and macroscopic moving barriers*, v0.1 (6 December 2026).

## 1. Primary open-problem source

Feldheim, Feldheim and Mukherjee (2025), *Persistence and Ball Exponents for Gaussian Stationary Processes*, Communications on Pure and Applied Mathematics 78 (10), 1949–2000, DOI [10.1002/cpa.22255](https://doi.org/10.1002/cpa.22255), arXiv [2112.04820](https://arxiv.org/abs/2112.04820).

Relevant source statements:

- Theorem 2 establishes a zero ball exponent for purely singular spectral measures in the source's logarithmic-moment class.
- Remark 5 gives a discontinuity example at level zero and conjectures continuity away from zero for purely singular measures.
- Remark 8 identifies the asymmetric fixed two-sided barrier problem and conjectures existence under the paper's broader assumptions.
- Theorem 1 already gives one-sided persistence-exponent existence when the symmetric derivative at the origin is positive (including the infinite case). This note does not claim that existence result as new.

The present manuscript proves a finite-window capacity sandwich and a liminf/limsup quadratic relation for positive levels. Its main exact-rate statement concerns continuous two-sided moving barriers of the macroscopic form a(t/T), b(t/T), in the purely singular one-dimensional setting with finite positive symmetric derivative at zero.

## 2. Capacity and Gaussian translation precedents

Adler, Moldavskaya and Samorodnitsky (2014), *On the Existence of Paths between Points in High Level Excursion Sets of Gaussian Random Fields*, Annals of Probability 42 (3), 1020–1053, DOI [10.1214/12-AOP794](https://doi.org/10.1214/12-AOP794), develop minimum-energy/capacity formulations for Gaussian excursion questions. Capacity duality and Cameron–Martin translation are established tools, not claimed as new here.

Hashorva, Mishura and Shevchenko (2021), *Boundary Non-crossing Probabilities of Gaussian Processes: Sharp Bounds and Asymptotics*, Journal of Theoretical Probability 34, 728–754, DOI [10.1007/s10959-020-01002-3](https://doi.org/10.1007/s10959-020-01002-3), obtain sharp large-drift non-crossing asymptotics in terms of constrained RKHS minimization. This is adjacent methodology; it is not the same long-window, two-sided moving-tube limit under a purely singular stationary spectrum.

## 3. Varying-boundary precedents

- Miroshin (1969), *An Asymptotic Estimate for the Probability That a Gaussian Stochastic Process Remains Below the Line kt+a*, Theory of Probability and Its Applications 14 (2), 349–354, DOI [10.1137/1114046](https://doi.org/10.1137/1114046), studies a one-sided linear boundary for specified stationary Gaussian covariance regimes.
- Di Nardo, Nobile, Pirozzi and Ricciardi (2003), *On the Asymptotic Behavior of First Passage Time Densities for Stationary Gaussian Processes and Varying Boundaries*, Methodology and Computing in Applied Probability 5 (2), 211–233, DOI [10.1023/A:1024561819675](https://doi.org/10.1023/A:1024561819675), study first-passage-time densities through selected time-varying boundaries, including periodic and asymptotically periodic cases.
- Shinozuka (1965), *On the Two Sided Barrier Problem*, Journal of Applied Probability 2 (1), 79–87, DOI [10.2307/3211875](https://doi.org/10.2307/3211875), is an early two-sided-barrier precedent.

These works establish important neighbouring problems and methods. Their stated settings and outputs do not, on the evidence inspected for this note, give the exact formula proved here for arbitrary continuous macroscopic two-sided tubes under a purely singular spectral measure with finite positive symmetric derivative at the origin.

## 4. 2026 spectral-singularity literature

Feldheim, Feldheim and Muirhead (2026), *Persistence and Entropic Repulsion of Stationary Gaussian Fields with Spectral Singularity at the Origin*, arXiv [2605.20587](https://arxiv.org/abs/2605.20587), derive persistence log-asymptotics in the spectral-singularity regime of order alpha smaller than the spatial dimension. Their main theorem imposes a non-singularity condition requiring a nonzero absolutely continuous component and no singular-continuous component, together with regular capacity growth. Those assumptions exclude the purely singular measures treated here. In one dimension, a finite positive symmetric derivative corresponds to the neutral order alpha=1, which is also outside their alpha<dimension regime.

## 5. Contribution boundary and limitations

The possible contribution of this note is the combination of:

1. a finite-window capacity sandwich giving an exact liminf/limsup threshold-square relation;
2. an exact macroscopic moving two-sided tube rate with integrand equal to the squared distance from zero to the instantaneous admissible interval;
3. treatment of interlaced lower- and upper-wall contact sets through one signed Gaussian test function and an RKHS recovery shift;
4. explicit scope boundaries at zero and infinite symmetric derivative, including a counterexample to an unrestricted infinite-derivative moving-tube extension.

The capacity principle, Gaussian RKHS methods, Cameron–Martin translation, one-sided persistence existence for positive symmetric derivative, and earlier varying-boundary results are not claimed as new. The literature search is targeted rather than exhaustive. No claim of historical priority is made. This document is not an external referee report.
