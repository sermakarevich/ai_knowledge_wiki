# OPTIMAL RANDOMIZED QUADRATURE FOR WEIGHTED

**Paper:** [OPTIMAL RANDOMIZED QUADRATURE FOR WEIGHTED SOBOLEV AND BESOV CLASSES WITH THE JACOBI WEIGHT ON THE BALL](https://arxiv.org/abs/2201.06709)

## Human Readable TL;DR

This paper studies how to estimate the weighted average of a function over a solid ball when only a limited number of function values can be used. It focuses on functions that are smooth in the sense that their variation is controlled, with extra attention paid to behavior near the boundary of the ball. It compares estimation rules that use fixed sample points with rules that are allowed to use random choices. It shows that allowing randomness leads to more accurate estimates in most cases, while in one borderline case randomness does not change the accuracy.

## TL;DR

The paper establishes sharp orders for numerical integration of the weighted Sobolev class $BW^r_{p,\mu}$ and the weighted Besov class $BB^r_\tau(L_{p,\mu})$ on the unit ball $B^d$ with Jacobi weight $w_\mu(x)=b^d_\mu(1-|x|^2)^{\mu-1/2}$, $\mu\ge 0$, for $1\le p\le\infty$, $r>(d+2\mu)/p$, and $0<\tau\le\infty$. The deterministic optimal error is $e^{det}_n\asymp n^{-r/d}$ for both classes, with the Besov case quoted from prior work and the Sobolev case proved as Theorem 1.1, while the randomized optimal error is $e^{ran}_n\asymp n^{-r/d-1/2+(1/p-1/2)_+}$ for both classes as Theorem 1.2. The analysis builds on filtered polynomial approximation $V_L$ and filtered hyperinterpolation $G_L$ built from a positive quadrature exact for $\Pi^d_{3L}$, with the general error bound $\|f-G_L(f)\|_{q,\mu}\lesssim L^{-r+(d+2\mu)(1/p-1/q)_+}$ of Theorem 3.1, and shows $G_L$ is asymptotically optimal for recovery when $1\le q\le p\le\infty$. The randomized upper bound uses a control-variate algorithm combining $G_L$ with standard Monte Carlo on the residual, and the lower bound uses disjoint bump functions together with a Bakhvalov–Novak fooling argument split into $2\le p\le\infty$ and $1\le p<2$.

---

## Problem & Motivation

The target is $\mathrm{INT}_d(f)=\int_{B^d}f(x)w_\mu(x)\,dx$ for continuous functions on the unit ball, where $w_\mu$ is the normalized classical Jacobi weight and the smoothness classes are compactly embedded into $C(B^d)$ under $r>(d+2\mu)/p$. A deterministic algorithm evaluates $f$ at adaptively chosen nodes and applies an arbitrary mapping, with worst-case error $e^{det}$ and optimal error $e^{den}_n$ over algorithms using at most $n$ values, while a randomized Monte Carlo algorithm is measured by expected cardinality and expected absolute error, giving $e^{ran}_n$; for convex balanced classes the deterministic optimum can be attained by linear quadrature formulas. The motivation is that deterministic integration suffers intractability when dimension $d$ is much larger than smoothness $r$, whereas a survey of six prior settings on cubes, anisotropic and mixed-smoothness classes, spheres, and weighted Besov classes shows that randomization often improves the rate, yet few randomized results existed for the ball. The paper therefore asks whether the same randomized speedup holds for weighted Sobolev and Besov classes with Jacobi weight on $B^d$ and what the exact orders are.

## Main Original Ideas

1. **Deterministic optimal order for weighted Sobolev classes.** Theorem 1.1 proves $e^{det}_n(BW^r_{p,\mu})\asymp n^{-r/d}$ for $1\le p\le\infty$ and $r>(d+2\mu)/p$, complementing the quoted Besov order $e^{det}_n(BB^r_\tau(L_{p,\mu}))\asymp n^{-r/d}$, so both classes share the same deterministic rate.

2. **Sharp randomized order for both classes.** Theorem 1.2 proves $e^{ran}_n\asymp n^{-r/d-1/2+(1/p-1/2)_+}$ for $BW^r_{p,\mu}$ and $BB^r_\tau(L_{p,\mu})$, which coincides with the deterministic order at $p=1$ but improves it by $n^{1-1/p}$ for $1<p<2$ and by $n^{1/2}$ for $2\le p\le\infty$.

3. **Filtered hyperinterpolation error theory on the ball.** The paper develops the filtered operator $V_L$ from a smooth cutoff $\eta$ and orthogonal projectors, with polynomial reproduction, uniformly bounded operator norms, and best-approximation domination, and its discretized version $G_L(f)=\sum_{\omega\in\Lambda_L}\lambda_\omega f(\omega)K_{L,\eta}(\cdot,\omega)$ based on a positive quadrature $Q_L$ with $\#\Lambda_L\asymp L^d$. Lemma 3.3 links discrete Marcinkiewicz-type bounds to a regularity condition and weighted norm comparisons, Lemma 3.4 gives $\|G_L(P)\|_{p,\mu}\lesssim (N/L)^{(d+2\mu)/p}\|P\|_{p,\mu}$ for $P\in\Pi^d_N$, and Theorem 3.1 combines these with Nikolskii and Jackson estimates to obtain $\|f-G_L(f)\|_{q,\mu}\lesssim L^{-r+(d+2\mu)(1/p-1/q)_+}$.

4. **Asymptotically optimal recovery via hyperinterpolation.** Theorem 3.5 shows linear and nonlinear sampling numbers coincide at $g^{lin}_n\asymp g_n\asymp n^{-r/d}$ in $L_{q,\mu}$ for $1\le q\le p\le\infty$, using $G_L$ for the upper bound and a subspace of polynomials vanishing at arbitrary sample points together with a norm-equivalence lemma for the lower bound, so $G_L$ is asymptotically optimal for recovery.

5. **Control-variate randomized upper bound.** The randomized rate is achieved by $A^\omega_n(f)=Q^\omega_N(f-G_L(f))+\mathrm{INT}_d(G_L(f))$ with $N=\lfloor n/2\rfloor$ and $\#\Lambda_L\le n/2$, where $\mathrm{INT}_d(G_L(f))$ is computed exactly from the deterministic nodes and only the residual is handled by standard Monte Carlo, reducing the problem to the Monte Carlo mean-error estimate of Lemma 4.1 combined with the $L^{-r}$ approximation error.

6. **Bump-function randomized lower bound.** The matching lower bound builds $4n$ disjointly supported bumps $\phi_j(x)=\phi(m(x-x_j))$ with $n\asymp m^d$, controls their Sobolev and Besov norms by $m^{r-d/p}\|\alpha\|_{\ell_p}$, and applies the Bakhvalov–Novak lemma to sign combinations for $p\ge 2$ after reduction to $p=\infty$ and to singletons $\pm\psi_j$ for $1\le p<2$, yielding $n^{-r/d-1/2}$ and $n^{-r/d+1/p-1}$ respectively.

## Key Findings

For the stated Jacobi-weight Sobolev and Besov balls the deterministic complexity is exactly $n^{-r/d}$ and the randomized complexity is exactly $n^{-r/d-1/2+(1/p-1/2)_+}$, so randomness helps precisely when $p>1 and does not help at $p=1$. The upper analysis shows that filtered hyperinterpolation attains the optimal deterministic and recovery rates and that adding Monte Carlo on the residual attains the optimal randomized rate with a randomized linear algorithm using at most $n$ values. The lower analysis shows that no deterministic choice of $n$ nodes and no randomized strategy with expected cardinality $n$ can do better, with the $p\ge 2$ regime governed by many-sign fooling sets giving an extra $n^{-1/2}$ and the $1\le p<2$ regime governed by single-bump fooling sets giving an extra $n^{-1+1/p}$. Together these place the ball with Jacobi weight into the same pattern previously observed for classical, anisotropic, mixed-smoothness, spherical, and weighted spherical integration problems.

## Suggestions & Future Directions

The paper presents its two main orders as sharp and complete for the stated ranges of $p$, $r$, $\tau$, and $\mu$, with the deterministic Sobolev order closing the remaining gap after the known Besov order and the randomized order extending the program to Monte Carlo methods on the ball. It emphasizes through Remark 1.3 and Remark 3.7 that the gain from randomness and the optimality of filtered hyperinterpolation are now explicit, suggesting that the same combination of positive exact quadratures, localized polynomial frames, and control-variate randomization can be carried to related weighted domains such as the simplex already mentioned in the survey. No additional conjectures or numerical experiments are recorded in the wiki material beyond the proof that Theorems 1.1 and 1.2 follow from the approximation, recovery, and Monte Carlo estimates.

## Authors & Institutions

Jiansong Li and Heping Wang, affiliated with the School of Mathematical Sciences, Capital Normal University, Beijing 100048, China.
