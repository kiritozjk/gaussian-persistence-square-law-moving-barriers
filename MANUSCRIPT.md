# Exact persistence rates for purely singular Gaussian spectra: fixed and macroscopic moving barriers

**Research note v0.1 — 6 December 2026**

**Jingkun Zhang**  
Independent Researcher · ORCID: [0009-0002-5055-2527](https://orcid.org/0009-0002-5055-2527)

Research provenance: R22 (Astra handoff 16 and subsequent proof refinement), with the R24 and R25 extensions. Jingkun Zhang is the accountable human author. Astra supplied the initial problem framing and proof construction; ChatGPT independently reviewed, refined and prepared the mathematical exposition and reproducibility checks. AI systems are acknowledged as tools and are not scholarly authors.

**Review status:** This is a non-peer-reviewed research note. No claim of historical priority or exhaustive novelty is made.

## Abstract

For a real centered stationary Gaussian process with a purely singular spectral measure satisfying the logarithmic moment condition, we derive a finite-window capacity sandwich for persistence at positive levels. The vanishing small-ball exponent then implies a quadratic relation between the lower and upper persistence rates at different positive levels, even without assuming existence of the rate. If the symmetric derivative of spectral mass at the origin exists and is finite and positive, we identify the exact exponential rate of staying within arbitrary continuous macroscopic moving barriers of positive width. The rate is the integrated squared distance of zero from the instantaneous allowed interval, divided by four pi times the symmetric derivative of spectral mass at the origin. Fixed asymmetric barriers and interlaced contacts are special cases. We also establish a zero rate for fixed intervals when that derivative is infinite and a limitation of extending that result to moving barriers. The results use known Gaussian capacity, Cameron–Martin and singular small-ball tools; priority remains unverified.

## 1. Setting and relation to the literature

Let X be a centered real stationary Gaussian process with continuous paths and covariance
\[
R(t)=\int_{\mathbb R}e^{it\lambda}\rho(d\lambda),
\]
where rho is a finite symmetric nonnegative purely singular spectral measure. Assume that, for some beta>0,
\[
\int \log^{1+\beta}(2+|\lambda|)\rho(d\lambda)<\infty .
\]
We use natural logarithms and the convention -log 0=infinity. Define
\[
d=\lim_{r\downarrow0}\rho([-r,r])/(2r)
\]
whenever the extended limit exists. This is a symmetric derivative at zero, not an assertion that rho has a Lebesgue density.

Feldheim, Feldheim and Mukherjee (FFM) [1], Theorem 2 and the definition preceding it, give, for every eta>0,
\[
b_T(\eta):=-T^{-1}\log\mathbb P(\sup_{0\le t\le T}|X(t)|<\eta)\longrightarrow0.
\tag{1}
\]
The strict inequality is already used in the source. An earlier project note described the source as a closed-ball theorem; that description was incorrect. If one instead works with closed balls, the inclusion of a closed half-radius ball in the open ball gives the same zero-rate conclusion. FFM Remark 5 gives a counterexample to continuity at level zero and conjectures continuity away from zero for purely singular measures; Remark 8 asks for existence of an asymmetric fixed two-sided barrier rate under their broader spectral assumptions. Our fixed-barrier result addresses only the purely singular subclass. Theorem 1 of FFM already supplies one-sided existence for positive d, so we do not claim that existence itself as new.

Minimum-energy probability measures and capacity duality for Gaussian excursion problems appear in Adler, Moldavskaya and Samorodnitsky [2]. Earlier one-sided moving-boundary work includes Miroshin [3], who obtains asymptotic estimates for a differentiable stationary Gaussian process below a linear boundary in specified small-slope regimes, and Di Nardo, Nobile, Pirozzi and Ricciardi [4], who study first-passage-time densities through selected time-varying boundaries, including periodic and asymptotically periodic cases. Shinozuka [5] gives finite-time two-sided barrier bounds for general separable processes [6]. Hashorva, Mishura and Shevchenko [6] study one-sided non-crossing for a fixed Gaussian process in a large-drift regime using RKHS methods. Feldheim, Feldheim and Muirhead [7] study the spectral-singularity regime of order alpha less than the spatial dimension, under a non-singularity condition requiring a nonzero absolutely continuous component and no singular-continuous component, together with regular capacity growth. Those assumptions exclude the purely singular spectral measures treated here and the one-dimensional neutral regime with finite positive symmetric derivative. These are substantive precedents. The present theorem concerns the long-window scaling a(t/T), b(t/T), a two-sided tube, and a purely singular spectral measure with a finite positive symmetric derivative at zero. No claim of historical priority or exhaustive novelty is made.

## 2. Positive-level capacity sandwich and square law

Let I_T=[0,T] and
\[
V_T=\min_{\nu\in\mathcal P(I_T)}
\iint R(t-s)\nu(dt)\nu(ds),\qquad
C_T(h)=-T^{-1}\log\mathbb P(\inf_{I_T} X>h).
\]
The minimum is attained by weak compactness and continuity of R. For h>0, eta>0,
\[
\frac{h^2}{2TV_T}\le C_T(h)\le
\frac{(h+\eta)^2}{2TV_T}+b_T(\eta).
\tag{2}
\]
If V_T=0 the event is impossible because the minimizing Gaussian average is zero almost surely. Both bounds then use the extended-real convention.

For V_T>0, let Z be the average with respect to a minimizing measure. It has variance V_T. The persistence event implies Z>h; the Gaussian exponential tail bound proves the first inequality. Perturbation of the minimizing measure toward a point mass at t gives Cov(X(t),Z)>=V_T. Thus the restricted RKHS element f(t)=Cov(X(t),Z)/V_T has f>=1 and squared norm 1/V_T (via the Gaussian Hilbert-space representation). Translating the open eta-ball by (h+eta)f gives a subset of the event. For any symmetric measurable ball B and RKHS element g the Cameron–Martin formula gives
\[
\mathbb P(X\in g+B)\ge e^{-\|g\|_H^2/2}\mathbb P(X\in B),
\tag{3}
\]
by averaging the two opposite linear exponential tilts; their mean is a hyperbolic cosine at least one. This proves (2).

Using (1), taking liminf and limsup separately, then eta down to zero, gives
\[
\liminf C_T(h)=h^2\liminf (2TV_T)^{-1},\quad
\limsup C_T(h)=h^2\limsup (2TV_T)^{-1}.
\tag{4}
\]
These identities include zero and infinity. In particular existence at one positive h implies existence at every positive h and a common quadratic coefficient. At h<0, a sufficiently small centered ball lies inside the persistence event, so the rate is zero. Whenever the positive-level exponent exists, this establishes continuity at positive levels in the extended-real sense, as well as continuity at negative levels. We do not assert existence without additional assumptions, nor continuity at zero.

## 3. Spectral scaling lemmas

Suppose first 0<=d<infinity. Put nu_T(A)=T rho(A/T). Then nu_T converges vaguely to d times Lebesgue measure. Indeed centered interval masses converge to 2dx for every x>0; symmetry and differences of centered intervals give the result on bounded intervals (endpoint atoms vanish in the limit by bounding them in shrinking neighborhoods). There is a constant C independent of T and u>0 with nu_T([-u,u])<=Cu: for u/T small use the local derivative bound, and otherwise use total mass finiteness.

For real psi in C_c^\infty((0,1)), extended by zero, let
\[
Y_T(\psi)=\int_0^1\psi(s)X(Ts)ds.
\]
With the Fourier convention \(\widehat\psi(u)=\int e^{-ius}\psi(s)ds\),
\[
T\operatorname{Var}Y_T(\psi)
=\int|\widehat\psi(u)|^2\nu_T(du)
\longrightarrow2\pi d\int_0^1\psi(s)^2ds.
\tag{5}
\]
For compact frequencies this is vague convergence; the rapid Fourier decay and the mass bound give uniformly vanishing dyadic-shell tails. Plancherel supplies the normalization. Polarization gives the corresponding covariance limit. The same proof applies to the constant weight on [0,1] because its squared Fourier transform is O(u^{-2}).

Now assume 0<d<infinity. For real phi in C_c^\infty(R), take a real even smooth cutoff chi_K with values in [0,1], equal to one on [-K,K] and supported in [-2K,2K]. Define
\[
q_K(u)=\chi_K(u)\widehat\phi(u)/(2\pi d),\quad
f_{T,K}(t)=\int e^{it\lambda}Tq_K(T\lambda)\rho(d\lambda).
\]
The Hermitian symmetry makes f real; the spectral feature representation places its restriction in H_T and
\[
\|f_{T,K}\|_{H_T}^2\le T\int |q_K(u)|^2\nu_T(du).
\]
For fixed K the integrals f_{T,K}(Ts) converge uniformly for s in [0,1] to the truncated Fourier inversion of phi. Uniformity follows by a finite net in s and a uniform Lipschitz bound on the compact frequency range, using the uniform mass bound. Taking K sufficiently large first makes this limit uniformly as close to phi as desired. Also
\[
\limsup_{T\to\infty}T^{-1}\|f_{T,K}\|_{H_T}^2
\le (2\pi d)^{-1}\int_{\mathbb R}\phi(s)^2ds.
\tag{6}
\]
This follows by vague convergence and Plancherel, for each fixed K. No simultaneous K,T limit is needed.

For later use, every g continuous on [0,1] admits a smooth compactly supported real extension approximation phi with arbitrary uniform tolerance on [0,1] and squared full-line L2 norm at most \(\int_0^1g^2+\epsilon\). Extend g by linear tapers of length ell on the left and right, and by zero elsewhere. The additional squared integral is exactly ell(g(0)^2+g(1)^2)/3. Choose ell small and mollify, using uniform and L2 convergence. The full-line energy, not just its restriction, is essential in (6).

## 4. Exact moving-tube theorem

Let a,b be continuous real functions on [0,1] with a(s)<b(s) everywhere. Compactness gives w=min(b-a)>0. Define
\[
E_T=\{a(t/T)<X(t)<b(t/T)\ \text{for all }t\in[0,T]\},
\quad m(s)=\operatorname{proj}_{[a(s),b(s)]}(0).
\]
**Theorem.** If 0<d<infinity, then
\[
\lim_{T\to\infty}-T^{-1}\log\mathbb P(E_T)
=\frac1{4\pi d}\int_0^1m(s)^2ds
=\frac1{4\pi d}\int_0^1[(a(s)_+)^2+((-b(s))_+)^2]ds.
\tag{7}
\]
The same rate holds for non-strict inequalities.

### Lower bound on the rate: one signed test function

Let U_+={s in (0,1):a(s)>0} and U_-={s in (0,1):b(s)<0}; they are disjoint open sets. Choose nonnegative p in C_c^\infty(U_+) and q in C_c^\infty(U_-), allowing zero in an empty set. Put psi=p-q. On E_T, and also on the closed tube,
\[
Y_T(\psi)\ge A:=\int_0^1[p(s)a(s)-q(s)b(s)]ds
=\int_0^1\psi(s)m(s)ds.
\]
For any such nonzero psi, A>0. Gaussian Chernoff and (5) yield
\[
\liminf_{T\to\infty}-T^{-1}\log\mathbb P(E_T)
\ge \frac{A^2}{4\pi d\|\psi\|_2^2}.
\]
If a finite-window variance is zero and A>0, the event has probability zero and the bound is interpreted accordingly. Approximate the nonnegative functions a_+ and (-b)_+ in L2 by nonnegative smooth functions compactly supported in their respective open sets. This is possible by exhaustion and nonnegative mollification. Consequently psi approaches m in L2. For m nonzero the ratio approaches \(\|m\|_2^2\). For m=0 the trivial nonnegative rate bound suffices. This avoids a multivariate inversion or an assumption of finite-T independence and allows any number of alternating positive and negative regions.

### Upper bound on the rate

Let c=(a+b)/2 and g_delta=(1-delta)m+delta c for 0<delta<1. This profile has distance at least delta w/2 from both barriers. Choose phi by the controlled extension lemma with uniform error less than delta w/8 and full-line energy at most \(\int_0^1g_\delta^2+\epsilon\). Choose K, then T large enough, to make f_{T,K}(Ts) uniformly within delta w/8 of phi(s). The shift remains at distance at least delta w/4 from either barrier. With eta=delta w/8, the translate of the open eta-ball by f_{T,K} lies in E_T. Equations (1), (3) and (6) imply
\[
\limsup -T^{-1}\log\mathbb P(E_T)
\le(4\pi d)^{-1}\big(\int_0^1g_\delta^2+\epsilon\big).
\]
First let epsilon decrease to zero, then delta decrease to zero. Uniform convergence g_delta to m gives the matching bound. Since the shift was strictly interior, the bound holds also for the closed tube. Together with the lower bound this proves (7).

## 5. Corollaries and scope boundaries

**Fixed intervals.** For constant finite a<b and 0<d<infinity, (7) gives dist(0,[a,b])^2/(4 pi d). This verifies the pure-singular finite-positive-d subclass of FFM Remark 8. Open and closed fixed intervals have the same exponent.

**Interlaced zero contacts.** If a<=0<=b and the zero sets {a=0} and {b=0} are disjoint, the width is strictly positive and (7) gives zero, independently of contact order. This includes R24. For strict constraints, simultaneous contacts at a point make the event logically empty, regardless of nondegeneracy. For closed constraints, a collapsed interval forces equality at a specified time; for a nondegenerate Gaussian marginal that event has probability zero. Closed collapsed intervals for a degenerate process require separate treatment.

**Fixed intervals at infinite d.** By stationarity work on [-T/2,T/2]. For fixed kappa>0 set M_T=rho([-kappa/T,kappa/T]) and f_T(t)=M_T^{-1}\int_{|\lambda|\le\kappa/T}e^{it\lambda}\rho(d\lambda). Its squared RKHS norm is at most 1/M_T=o(T) since T M_T tends to infinity. Uniformly on the interval, |1-f_T|<=kappa^2/8. Choose a constant interior value and kappa small enough that its multiple of f_T remains strictly interior; translate a fixed small ball. Equations (1) and (3) give zero exponent. This also covers fixed one-sided intervals. The same proof covers a moving tube with a common strictly interior constant.

**Infinite d is not enough for arbitrary moving tubes.** Let X(t)=Z with Z standard normal, so rho=delta_0 and d=infinity. Take a(s)=2s, b(s)=2s+1. Their width is one, but no constant can lie in every interval: at s=0 the process must be less than 1, and at s=1 greater than 2. The probability is identically zero. Thus replacing 1/d by zero in (7) is not a general theorem for d=infinity.

**Zero d and nonzero m.** If d=0 and m is not identically zero, take one of the signed tests from Section 4 with A>0. By (5), T Var Y_T tends to zero. The same Chernoff inequality gives an infinite rate. If a<0<b everywhere, compactness yields a centered ball contained in the tube, so the rate is zero, without assuming existence of d. At d=0 with m=0 and a or b touching zero, this argument does not classify all cases.

## 6. Reproducible example

For rho=sum over j>=1 of (delta_{1/j}+delta_{-1/j})/[2j(j+1)], the total mass is one and the symmetric derivative at zero is d=1/2 by telescoping the tail. Take a(s)=0.35 sin(2 pi s)-0.08 and b(s)=a(s)+0.28. Both signed terms in (7) are active. Existing scripts copied from R25 give integral m^2 approximately 0.01943768477 and the theoretical rate 0.00309360361. These are deterministic quadrature and finite covariance-scaling checks, not simulation of the asymptotic event probability.

## 7. Publication limitations

The results concern the purely singular class. They do not settle the full FFM Remark 8 conjecture for arbitrary mixed or absolutely continuous spectral measures. The macroscopic moving-tube theorem assumes continuous boundaries and positive width. Discrete time, other rescaling regimes and vector processes are not asserted here. This v0.1 archive is a public research note, not a journal publication. It has not undergone external peer review, and the literature search is not exhaustive. The capacity principle and Gaussian translation machinery have substantial prior art. No historical-priority claim is made.

## References

[1] N. D. Feldheim, O. N. Feldheim and S. Mukherjee, “Persistence and Ball Exponents for Gaussian Stationary Processes,” Communications on Pure and Applied Mathematics 78 (2025), no. 10, 1949–2000, DOI 10.1002/cpa.22255; arXiv:2112.04820v3. See the definition of the ball exponent, Theorems 1–2, Remarks 5 and 8.
[2] R. J. Adler, E. Moldavskaya and G. Samorodnitsky, “On the Existence of Paths between Points in High Level Excursion Sets of Gaussian Random Fields,” Annals of Probability 42 (2014), no. 3, 1020–1053, DOI 10.1214/12-AOP794; arXiv:1204.0206. See Theorem 3.2 and the capacity formulation in Section 3.
[3] R. N. Miroshin, “An Asymptotic Estimate for the Probability That a Gaussian Stochastic Process Remains Below the Line kt+a,” Theory of Probability and Its Applications 14 (1969), no. 2, 349–354, DOI 10.1137/1114046.
[4] E. Di Nardo, A. G. Nobile, E. Pirozzi and L. M. Ricciardi, “On the Asymptotic Behavior of First Passage Time Densities for Stationary Gaussian Processes and Varying Boundaries,” Methodology and Computing in Applied Probability 5 (2003), no. 2, 211–233, DOI 10.1023/A:1024561819675; arXiv:math/0305240.
[5] M. Shinozuka, “On the Two Sided Barrier Problem,” Journal of Applied Probability 2 (1965), no. 1, 79–87, DOI 10.2307/3211875.
[6] E. Hashorva, Y. Mishura and G. Shevchenko, “Boundary Non-crossing Probabilities of Gaussian Processes: Sharp Bounds and Asymptotics,” Journal of Theoretical Probability 34 (2021), 728–754, DOI 10.1007/s10959-020-01002-3; arXiv:1903.06091.
[7] N. Feldheim, O. Feldheim and S. Muirhead, “Persistence and Entropic Repulsion of Stationary Gaussian Fields with Spectral Singularity at the Origin,” arXiv:2605.20587 (2026).
