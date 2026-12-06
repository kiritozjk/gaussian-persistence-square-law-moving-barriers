# Internal proof audit — unified R22/R24/R25 manuscript v0.1

Date: 2026-12-04  
Scope: line-by-line internal audit of the current manuscript. This is not an external referee report or formal verification.

## A. R22 finite-window capacity sandwich

**Claim.** For h,eta>0,
\[
\frac{h^2}{2TV_T}\le C_T(h)\le\frac{(h+\eta)^2}{2TV_T}+b_T(\eta).
\]

Checks:
1. The probability measures on [0,T] are weakly compact. The energy kernel R(t-s) is continuous and bounded, so the energy functional is weakly continuous on the compact product. A minimizer exists.
2. For a minimizing measure nu, Z=integral X dnu is centered Gaussian with variance V_T. The event inf X>h implies Z>h. The Chernoff bound P(Z>h)<=exp(-h^2/(2V_T)) gives the lower rate bound.
3. For any t, perturb nu toward delta_t. The right derivative of the energy at the minimizer is nonnegative, giving Cov(X(t),Z)>=V_T. Thus f(t)=Cov(X(t),Z)/V_T>=1.
4. The Gaussian Hilbert-space representation gives f in the restricted RKHS with norm squared Var(Z)/V_T^2=1/V_T.
5. If ||X||∞<eta, then X+(h+eta)f>h pointwise. The Cameron–Martin inequality for a symmetric measurable set B follows by pairing the two opposite Radon–Nikodym tilts and using cosh(x)>=1. No convexity assumption on B is required.

No algebraic or sign error found. The manuscript should retain the proof explanation for the symmetric-set Cameron–Martin inequality.

## B. R22 liminf/limsup square law

For q_T=(2TV_T)^(-1), the two-sided sandwich gives
h^2 q_T <= C_T(h) <= (h+eta)^2 q_T+b_T(eta).
For fixed eta, b_T(eta)->0 by FFM Theorem 2 for a purely singular measure in L. Taking liminf and limsup separately and then eta down to zero yields both identities in (4), including extended values zero and infinity. If V_T=0, the minimizing average is zero almost surely and positive-level persistence is impossible; the extended-real convention is consistent.

For h<0, choose eta<-h. The centered eta-ball is contained in {inf X>h}; its exponent is zero, so the persistence rate is zero. The level h=0 is not covered.

## C. FFM interface

The checked FFM PDF states:
- Class L is the finite logarithmic-(1+beta)-moment class (lines 82–97).
- The ball exponent is defined with strict sup |f|<ell (lines 133–152).
- The ball exponent exists for all rho in L and is positive iff rho_ac is nonzero (lines 148–152).
- Theorem 1 gives one-sided persistence exponent existence for rho in L intersect M, where rho'(0) is in (0,infinity] (lines 100–115).
- Remark 8 explicitly identifies the asymmetric fixed two-sided barrier problem and conjectures existence under L intersect M (lines 273–280).
- Remark 5 provides a discontinuity example at zero and a conjecture concerning pure singular measures (lines 204–225).

The manuscript's correction of the earlier closed-ball description is necessary and now accurate. The logarithmic moment written in the manuscript is equivalent to the FFM class-L condition for a finite symmetric measure.

## D. R25 spectral scaling

For nu_T(A)=T rho(A/T), the symmetric derivative condition implies convergence of centered interval masses to 2dx. Symmetry, endpoint-atom control by a slightly larger annulus, and differences of centered intervals yield vague convergence nu_T=>d du. The local bound nu_T([-u,u])<=Cu follows by using the derivative bound when u/T is small and total finiteness of rho otherwise.

For compactly supported smooth psi, the Fourier transform is rapidly decreasing. The local mass bound gives a summable dyadic-shell bound for the tail. For the constant weight on [0,1], |hat psi(u)|=O(1/|u|), whose squared tail is also summable against the same mass bound. Thus
T Var Y_T(psi)->2 pi d ||psi||_2^2
has the stated normalization.

## E. R25 RKHS recovery sequence

The spectral feature h_T(lambda)=T q_K(T lambda) is square-integrable because q_K is bounded with compact support and rho is finite. Its image is an RKHS element and its norm is bounded by the stated spectral integral. Under nu_T=>d du, the fixed-K norm limit is bounded by (2 pi d)^(-1)||phi||_2^2 using Plancherel. Uniform convergence on s in [0,1] follows from compact frequency support, a uniform mass bound on that support, and a uniform Lipschitz bound; a finite-net argument is sufficient.

The order of limits is important and correctly stated: first fix K to control Fourier truncation, then let T grow. No diagonal K(T) limit is needed.

The smooth extension lemma is valid: linear endpoint tapers add exactly ell(g(0)^2+g(1)^2)/3 to the full-line squared L2 norm; compactly supported mollification converges uniformly and in L2. This repairs the earlier omission of exterior energy.

## F. R25 lower bound

The sets U_+={a>0} and U_-={b<0} are disjoint. For p>=0 supported in U_+ and q>=0 supported in U_-, psi=p-q satisfies Y_T(psi)>=A=integral(p a-q b)=integral psi m on either strict or closed tube. The Gaussian Chernoff bound and the covariance limit give A^2/(4 pi d ||psi||_2^2). Nonnegative smooth compactly supported functions are dense in L2 of each open set, so p and q can approximate a_+ and (-b)_+ respectively. Since supports are disjoint, psi approaches m in L2 and the quotient approaches ||m||_2^2. If m=0 the trivial lower bound zero is exact.

This single signed test function removes the earlier need for a two-dimensional covariance inverse and does not assume finite-T independence.

## G. R25 upper bound and strict/closed events

For c=(a+b)/2 and g_delta=(1-delta)m+delta c, the distance to each boundary is at least delta w/2, where w=min(b-a)>0. The smooth extension and RKHS recovery approximation each use an error below delta w/8; the open ball radius eta=delta w/8 leaves a positive margin. Thus the translated ball lies inside the strict tube. The Cameron–Martin cost gives the upper rate bound; epsilon then delta tend to zero. The same lower and upper bounds apply to the closed tube, so both have the same rate.

## H. Edge regimes

- For d=infinity, the low-frequency feature has norm squared 1/M_T=o(T) and uniformly approximates a constant on the centered interval. This proves zero exponent for fixed intervals, but not arbitrary moving tubes.
- The constant process X(t)=Z with rho=delta_0 is a valid exact counterexample to an unrestricted moving-tube zero-rate extension: for a(s)=2s, b(s)=2s+1, no constant sample path can satisfy both endpoint constraints.
- For d=0 and m not identically zero, a nonzero signed test has T Var->0 and forces an infinite rate. The m=0 touching-boundary case is explicitly left unresolved.

## I. Remaining pre-release checks

1. Obtain an external mathematician's independent line-by-line review; current audit is internal.
2. Complete a broader prior-art search, especially on Gaussian path large deviations with slowly varying two-sided constraints and pure-singular spectral measures.
3. Check final bibliography and all cited source versions.
4. Obtain the author's decision on authorship, AI disclosure and target venue.
5. Prepare typeset PDF and public archive only after these gates.

**Audit conclusion:** no new mathematical counterexample or algebraic defect was found in this bounded review. This is not proof certification. Manuscript remains internal and unpublished.
