# Exact persistence rates for purely singular Gaussian spectra: fixed and macroscopic moving barriers

Research note v0.1 · 6 December 2026

**Jingkun Zhang** · Independent Researcher · ORCID [0009-0002-5055-2527](https://orcid.org/0009-0002-5055-2527)

## Summary

For a centered stationary Gaussian process with a purely singular spectral measure, this note develops a finite-window capacity sandwich for one-sided persistence. It yields an exact quadratic relation between the lower and upper persistence rates at different positive levels, without assuming that the rate exists.

The main result gives the exact long-window exponential rate for a continuous two-sided moving tube. Let \(X\) have spectral measure \(\rho\), and suppose

\[
d=\lim_{r\downarrow0}\frac{\rho([-r,r])}{2r}\in(0,\infty).
\]

For continuous boundaries \(a,b:[0,1]\to\mathbb R\) with \(a(s)<b(s)\), define

\[
m(s)=\operatorname{proj}_{[a(s),b(s)]}(0).
\]

Then, under the logarithmic moment and pure-singularity assumptions stated in the manuscript,

\[
\lim_{T\to\infty}-\frac1T\log
\mathbb P\{a(t/T)<X(t)<b(t/T),\ 0\le t\le T\}
=
\frac{1}{4\pi d}\int_0^1m(s)^2\,ds.
\]

The same rate holds for closed tubes. Fixed asymmetric barriers and interlaced zero contacts are included as special cases.

## Main scope limits

- The theorem is for purely singular spectral measures. It does not settle the full mixed-spectrum conjecture in FFM (2025), Remark 8.
- The moving-tube result assumes continuous boundaries with uniformly positive width.
- Discrete-time sampling, vector-valued processes and other boundary scalings are not claimed.
- Infinite low-frequency derivative gives a zero rate for fixed intervals, but not for arbitrary moving tubes. The manuscript gives a constant-process counterexample.
- This is a non-peer-reviewed research note. No exhaustive novelty search or historical-priority claim is made.

## Reproducibility

Requires Python 3.10+ and NumPy 2.0 or later.

```bash
python -m pip install -r requirements.txt
python verify.py
```

The two scripts check the spectral covariance scaling and the deterministic moving-tube geometry/rate integral for the explicit pure-point example. They do **not** simulate or verify the rare-event probability asymptotic; the asymptotic theorem rests on the analytic proof in `MANUSCRIPT.md`.

## Files

- `MANUSCRIPT.md`: complete mathematical note and references
- `main.pdf`: typeset reading copy
- `PROOF_AUDIT.md`: bounded internal line-by-line proof audit; not an external referee report
- `PRIOR_ART.md`: scope-specific literature comparison and contribution boundary
- `verify.py`: runs both deterministic verification scripts
- `verify_covariance_scaling.py`, `verify_moving_tube.py`: reproducibility scripts
- `CHECKS.txt`: recorded environment, outputs and limitations
- `SHA256SUMS`: SHA-256 manifest for package files

## Attribution and licence

Jingkun Zhang is the accountable human author. Astra supplied the initial Problem 16 framing and proof construction; ChatGPT independently reviewed, refined and prepared the mathematical exposition and reproducibility checks. AI systems are acknowledged as tools and are not scholarly authors.

Original scholarly text and documentation are released under CC BY 4.0. Original code is released under the MIT License, only to the extent of rights held. Third-party material is excluded from these licences.
