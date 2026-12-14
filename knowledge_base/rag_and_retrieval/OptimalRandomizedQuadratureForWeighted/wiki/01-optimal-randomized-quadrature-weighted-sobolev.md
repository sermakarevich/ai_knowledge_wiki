[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Optimal Randomized Quadrature for Weighted Sobolev and Besov Classes with Jacobi Weight on the Ball
**In one sentence:** For weighted Sobolev and Besov classes on the unit ball with Jacobi weight, the optimal randomized quadrature error is of order $n^{-r/d-1/2+(1/p-1/2)_+}$, improving over the deterministic order $n^{-r/d}$ when $p>1$.
## Key points
- The paper studies numerical integration $\mathrm{INT}_d(f)=\int_{B^d} f(x) w_\mu(x)\,dx$ for weighted Sobolev classes $BW^r_{p,\mu}$ and weighted Besov classes $BB^r_\tau(L_{p,\mu})$, where $w_\mu$ is the classical Jacobi weight on the ball $B^d$ with $\mu \ge 0$.
- The parameter regime is $1 \le p \le \infty$, $r > (d+2\mu)/p$, and $0 < \tau \le \infty$, under which the spaces are compactly embedded into $C(B^d)$.
- The main randomized result (Theorem 1.2) states the optimal randomized error satisfies $e^{ran}_n \asymp n^{-r/d-1/2+(1/p-1/2)_+}$ for both classes, where $a_+=\max(a,0)$.
- The corresponding deterministic orders are $e^{det}_n \asymp n^{-r/d}$ for both the weighted Besov class (from [6]) and the weighted Sobolev class (Theorem 1.1).
- Compared to the deterministic order $n^{-r/d}$, randomness effectively improves the convergence order when $p>1$.
- Deterministic algorithms use adaptive nodes $x_j$ and arbitrary mappings $\phi_n$, while randomized (Monte-Carlo) algorithms $(A^\omega)$ are measured by expected cardinality $\mathrm{Card}=\sup_f E_\omega n(f,\omega)$ and expected absolute error $\sup_f E_\omega|\mathrm{INT}_d(f)-A^\omega(f)|$.
- For convex and balanced classes, the optimal deterministic error can be achieved by linear algorithms (quadrature formulas); a quadrature formula is positive if all weights $\lambda_j \ge 0$.
- The authors survey six prior settings showing the same randomized speedup pattern, including classical Sobolev/Hölder on $[0,1]^d$, anisotropic Sobolev, mixed-smoothness Sobolev, Sobolev on the sphere $S^{d-1}$, and weighted Besov classes on the sphere, ball, and simplex.

---
## Abstract and problem statement
**Covers:** Title, authors, abstract; equations (1.1)–(1.5), Section 1 up to Theorem 1.2

The paper is "OPTIMAL RANDOMIZED QUADRATURE FOR WEIGHTED SOBOLEV AND BESOV CLASSES WITH THE JACOBI WEIGHT ON THE BALL" by Jiansong Li and Heping Wang (2010 Mathematics Subject Classification 41A55, 65D30, 65D32).

The abstract states:

> "We consider the numerical integration ... for the weighted Sobolev classes $BW^r_{p,\mu}$ and the weighted Besov classes $BB^r_\tau(L_{p,\mu})$ in the randomized case setting, where $w_\mu$, $\mu \ge 0$, is the classical Jacobi weight on the ball $B^d$, $1 \le p \le \infty$, $r > (d+2\mu)/p$, and $0 < \tau \le \infty$."

The claimed orders are:

> "For the above two classes, we obtain the orders of the optimal quadrature errors in the randomized case setting are $n^{-r/d-1/2+(1/p-1/2)_+}$. Compared to the orders $n^{-r/d}$ of the optimal quadrature errors in the deterministic case setting, randomness can effectively improve the order of convergence when $p > 1$."

## Deterministic vs. randomized settings
**Covers:** Section 1, definitions of $A^{det}_n$, $A^{ran}_n$, $e^{det}_n$, $e^{ran}_n$

For a class $F_d$ of continuous functions on a compact $D_d$ with probability measure $\rho$, the integral is:

$$ (1.1)\quad \mathrm{INT}_d(f) = \int_{D_d} f(x)\,d\rho(x). $$

A deterministic algorithm has the form:

$$ A_n(f) := \phi_n(f(x_1), f(x_2), \dots, f(x_n)), $$

where $x_j \in D_d$ may be chosen adaptively and $\phi_n:\mathbb{R}^n \to \mathbb{R}$ is arbitrary. The class of all such algorithms is denoted $A^{det}_n$. If nodes are fixed and $\phi_n$ is linear, $A_n(f)=\sum_{j=1}^n \lambda_j f(x_j)$, it is a linear algorithm (quadrature formula); it is positive if $\lambda_j \ge 0$.

Errors:

| Setting | Worst-case error | Optimal error |
|---|---|---|
| Deterministic | $e^{det}(F_d,A_n):=\sup_{f\in F_d}\lvert \mathrm{INT}_d(f)-A_n(f)\rvert$ | $e^{det}_n(F_d):=\inf_{A_n\in A^{det}_n} e^{det}(F_d,A_n)$ |
| Randomized | $e^{ran}(F_d,(A^\omega)):=\sup_{f\in F_d} E_\omega\lvert \mathrm{INT}_d(f)-A^\omega(f)\rvert$ | $e^{ran}_n(F_d):=\inf_{(A^\omega)\in A^{ran}_n} e^{ran}(F_d,(A^\omega))$ |

Randomized (Monte-Carlo) algorithms are $\Sigma\otimes\mathcal{B}(F_d)$-measurable maps $(A^\omega)_\omega:\Omega\times F_d\to\mathbb{R}$ on a probability space $(\Omega,\Sigma,P)$, with cardinality $\mathrm{Card}((A^\omega)):=\sup_{f\in F_d} E_\omega n(f,\omega)$, and $A^{ran}_n$ is the class with cardinality at most $n$.

The text notes:

> "It was well known (see [3]) that if $F_d$ is convex and balanced, then $e^{det}_n(F_d)$ can be achieved by linear algorithms."

Notation: $a_n \asymp b_n$ means $a_n \lesssim b_n$ and $a_n \gtrsim b_n$, i.e. each bounded by a constant multiple of the other with constant independent of $n$.

## Survey of known results (1)–(6)
**Covers:** Section 1 literature review items (1)–(6)

| # | Class and domain | Deterministic order | Randomized order |
|---|---|---|---|
| (1) | Classical Sobolev $BW^r_p([0,1]^d)$; Hölder $C^{k,\gamma}_d$ | $e^{det}_n(BW^r_\infty) \asymp n^{-r/d}$; $e^{det}_n(C^{k,\gamma}_d)\asymp n^{-(k+\gamma)/d}$ (Bakhvalov); $e^{det}_n(BW^r_p)\asymp n^{-r/d}$ for $1\le p<\infty$, $r>d/p$ (Novak) | $e^{ran}_n(C^{k,\alpha}_d)\asymp n^{-(k+\alpha)/d-1/2}$; $e^{ran}_n(BW^r_p)\asymp n^{-r/d-1/2+(1/p-1/2)_+}$ for $1\le p\le\infty$, $r>d/p$ (Novak) |
| (2) | Anisotropic Sobolev $BW^r_p([0,1]^d)$, $r=(r_1,\dots,r_d)$ (Fang and Ye) | $e^{det}_n \asymp n^{-g(r)}$ for $g(r)>d/p$ | $e^{ran}_n \asymp n^{-g(r)-1/2+(1/p-1/2)_+}$ for $g(r)>1/p$, where $g(r)=(\sum_{j=1}^d r_j^{-1})^{-1}$ |
| (3) | Mixed-derivative Sobolev $BW^{r,mix}_p([0,1]^d)$ | $e^{det}_n \asymp n^{-r}(\log n)^{(d-1)/2}$ for $r>1/p$, $1<p<\infty$ | $e^{ran}_n \asymp n^{-r-1/2+(1/p-1/2)_+}$ for $r>\max\{1/p,1/2\}$, $1<p<\infty$ |
| (4) | Sobolev $BW^r_p(S^{d-1})$ on the sphere | $e^{det}_n \asymp n^{-r/(d-1)}$ for $r>(d-1)/p$ | $e^{ran}_n \asymp n^{-r/(d-1)-1/2+(1/p-1/2)_+}$ for $r>(d-1)/p$ (Wang and Zhang) |
| (5) | Generalized Besov $BB^\Omega_{p,\theta}(S^{d-1})$ (Duan and Ye) | $e^{det}_n \asymp \Omega(n^{-1/(d-1)})$ | $e^{ran}_n \asymp \Omega(n^{-1/(d-1)})n^{-1/2+(1/p-1/2)_+}$; with $\Omega(t)=t^r$ this reduces to the usual Besov class $BB^r_\theta(L_p(S^{d-1}))$ |
| (6) | Weighted Besov $BB^r_\tau(L_{p,w}(S^{d-1}))$ with $A_\infty$ weight $w$ (Dai and Wang) | $e^{det}_n \asymp n^{-r/(d-1)}$ for $r>s_w/p$, where $s_w$ is a critical index | Corresponding weighted results also obtained on the unit ball and standard simplex |

The chunk states the takeaway:

> "The above results indicate that randomized algorithms effectively improve the optimal rate of convergence in many cases."

It adds that few results exist for integration on the unit ball $B^d$ in the randomized setting.

## Unit ball, Jacobi weight, and main theorems
**Covers:** Definitions of $B^d$, $L_{p,\mu}$, $BW^r_{p,\mu}$, $BB^r_\tau(L_{p,\mu})$; equations (1.2)–(1.5), Theorems 1.1–1.2

Let $B^d=\{x\in\mathbb{R}^d : |x|\le 1\}$ with $|x|=(x\cdot x)^{1/2}$. For $0<p<\infty$, $L_{p,\mu}\equiv L_{p,\mu}(B^d)$ is the space with quasi-norm:

$$ \|f\|_{p,\mu} := \left(\int_{B^d} |f(x)|^p w_\mu(x)\,dx\right)^{1/p}, $$

where:

$$ w_\mu(x) = b_\mu^d (1-|x|^2)^{\mu-1/2},\quad \mu \ge 0, $$

is the classical Jacobi weight on $B^d$, normalized by $\int_{B^d} w_\mu(x)\,dx=1$. For $p=\infty$ the space $C(B^d)$ with uniform norm is used. The weighted Sobolev class $BW^r_{p,\mu}$ and weighted Besov class $BB^r_\tau(L_{p,\mu})$, $1\le p\le\infty$, $r>0$, $0<\tau\le\infty$, are defined in Section 2; if $r>(d+2\mu)/p$ they are compactly embedded into $C(B^d)$.

The target integral is:

$$ (1.2)\quad \mathrm{INT}_d(f) = \int_{B^d} f(x) w_\mu(x)\,dx. $$

For the weighted Besov class with $1\le p\le\infty$, $0<\tau\le\infty$, $r>(d+2\mu)/p$, it follows from [6] that:

$$ (1.3)\quad e^{det}_n(BB^r_\tau(L_{p,\mu})) \asymp n^{-r/d}. $$

Theorem 1.1 gives the Sobolev analogue. For $1\le p\le\infty$ and $r>(d+2\mu)/p$:

$$ (1.4)\quad e^{det}_n(BW^r_{p,\mu}) \asymp n^{-r/d}. $$

The text notes these deterministic problems are "intractable" if $d$ is much larger than $r$, motivating randomization. Theorem 1.2 states that for $1\le p\le\infty$, $0<\tau\le\infty$, and $r>(d+2\mu)/p$:

$$ (1.5)\quad e^{ran}_n(BX) \asymp n^{-r/d-1/2+(1/p-1/2)_+}, $$

where $BX$ denotes $BW^r_{p,\mu}$ or $BB^r_\tau(L_{p,\mu})$. The authors describe these as sharp asymptotic orders, with randomized algorithms faster than deterministic ones for $p>1$.
