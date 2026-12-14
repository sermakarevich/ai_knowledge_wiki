> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# OPTIMAL RANDOMIZED QUADRATURE FOR WEIGHTED — Intermediate

## The problem

The task is to estimate a weighted average over the solid unit ball, where the average is defined by integrating the target function against
a normalized Jacobi weight that vanishes or blows up near the boundary in a way controlled by a shape parameter, as opposed to an unweighted
uniform average over the same ball. The functions of interest are not arbitrary continuous functions but members
of weighted Sobolev and Besov balls whose smoothness is measured through a ball-adapted differential operator and through best polynomial approximation,
as opposed to ordinary unweighted Sobolev smoothness on a cube. The smoothness index is assumed large enough that each class embeds compactly
into continuous functions, as opposed to the rougher regime where point evaluation would not even be well defined.

A deterministic method chooses sample nodes adaptively and then applies an arbitrary mapping from observed values to a real estimate, as opposed to
a randomized method that is allowed to toss coins when choosing nodes. Deterministic accuracy is worst-case absolute integration error over the class,
as opposed to randomized accuracy which averages absolute error over the coin tosses and constrains expected sample count rather than exact sample count.
For the convex balanced classes studied here, the best deterministic method can be taken to be a linear quadrature formula, as opposed to a general nonlinear
adaptive rule, which simplifies both design and analysis.

The difficulty is that deterministic integration suffers the curse of dimension when dimension is large relative to smoothness, meaning the error decays slowly
as a function of sample count compared against the much faster decay available for smooth one-dimensional problems.
Earlier work on cubes, anisotropic classes, mixed-smoothness classes, spheres, and weighted spheres had shown that randomization often accelerates the rate,
as opposed to leaving it unchanged, yet the ball with Jacobi weight had almost no randomized theory.
The paper therefore asks for the exact best-possible deterministic rate and the exact best-possible randomized rate for both the Sobolev and Besov balls on the
weighted ball, as opposed to settling for one-sided upper bounds alone.

## Main ideas

1. **Deterministic optimal order for Sobolev balls** — the paper proves that the
best deterministic error for the weighted Sobolev ball decays at a rate of order n to the power minus smoothness over dimension, compared against the previously
known same-order rate for the weighted Besov ball, so both classes share one deterministic complexity in terms of sample count versus error.

2. **Sharp randomized order for both classes** — the paper proves that the best
randomized error decays at a rate of order n to the power minus smoothness over dimension minus one half plus a positive-part correction depending on the
integrability exponent, compared against the deterministic rate of order n to the power minus smoothness over dimension, so randomness helps whenever the
exponent exceeds its smallest endpoint value versus no help at that endpoint.

3. **Filtered hyperinterpolation error theory** — the paper builds a smoothed
spectral projection and then its practically computable discretized version based on a positive exact quadrature, and proves a general approximation bound whose
rate loses an explicit dimensional penalty only when the target norm is stronger than the smoothness norm, compared against the cleaner rate obtained when the
measurement norm is weaker than or equal to the smoothness norm.

4. **Asymptotically optimal recovery** — the paper shows that the same polynomial
construction attains the best-possible function-recovery rate among all linear and nonlinear sampling methods when the measurement norm is no stronger than the
smoothness norm, compared against arbitrary competing recovery schemes using the same number of samples versus error, so no other sampler can beat its order.

5. **Control-variate randomized upper bound** — the paper achieves the randomized
rate with a linear randomized rule that integrates a deterministic polynomial surrogate exactly and applies plain Monte Carlo only to the residual, as opposed
to applying Monte Carlo directly to the original function, so variance is reduced from the size of the function versus the much smaller size of the residual.

6. **Bump-function randomized lower bound** — the paper constructs many disjointly
supported smooth bumps whose class norms and integrals are carefully balanced and then applies a Bakhvalov-Novak sign-averaging argument, as opposed to a simple
single-fooling-function argument, with one construction for weakly integrable functions versus a different construction for strongly integrable functions, so the
two resulting lower rates together match the upper rate.

## How it works

The starting object is a filtered polynomial projection defined through a smooth cutoff applied to orthogonal expansion coefficients, as opposed to a sharp
truncation that would ring and have large operator norm. The cutoff equals one on low degrees and tapers smoothly to zero at about twice
that degree, versus staying at one everywhere, so low-degree polynomials are reproduced exactly while high-degree content is suppressed gently.
Because the associated kernel is strongly localized, the projection is uniformly bounded across integrability exponents, as opposed to growing with degree, and its
approximation error is controlled by best polynomial approximation.

The computable version replaces the continuous weighted inner product by a positive quadrature that is exact on polynomials up to a multiple of the filter bandwidth,
as opposed to an arbitrary non-exact rule, with a number of nodes growing like a power of bandwidth with exponent equal to dimension, compared against linear growth
in bandwidth that would hold in one dimension versus exponential growth that naive grids would need.
Positivity and exactness imply a regularity property for the node weights and a Marcinkiewicz-type equivalence between discrete and continuous norms, as opposed
to weights that oscillate in sign and could cancel unstably. A key operator bound then says that applying the discretized projector to a higher
degree polynomial amplifies its norm only by a ratio of degrees raised to a power proportional to a weighted dimension divided by the integrability exponent,
compared against no amplification when the polynomial degree does not exceed the filter bandwidth.

To bound approximation error, an arbitrary smooth or Besov function is decomposed into dyadic polynomial increments between successive best approximants, as opposed
to keeping the function whole, and the tail beyond the filter bandwidth is estimated term by term.
Each increment is controlled by a Nikolskii inequality that trades integrability for a degree factor, versus estimating directly in the original norm, combined with
Jackson-type decay of best-approximation error with rate equal to smoothness, compared against slower decay that rougher functions would exhibit.
Summing the tail gives an error whose exponent is smoothness minus a weighted-dimension penalty whenever the error norm is stronger than the smoothness norm, as opposed to
pure smoothness decay when it is weaker, and the same estimate governs both the projector and its discretized version.

Recovery optimality follows by using the discretized projector as a concrete sampling algorithm with a sample count proportional to bandwidth raised to dimension,
compared against an arbitrary competing sampler allowed the same sample budget versus error, and by proving that no sampler can do better through a polynomial subspace
that vanishes at any prescribed sample locations. The vanishing subspace has large dimension relative to the full polynomial space,
as opposed to being trivial, and contains a normalized squared polynomial whose smoothness norm stays bounded while its measurement norm stays large, versus a
function that would be small in both norms and hence useless as a lower bound. The same vanishing construction, specialized to integration rather than full
recovery and combined with known Besov embeddings, yields the deterministic integration lower rate matching the projector-based upper rate.

Randomization enters as variance reduction rather than as a new approximation space. Roughly half the sample budget is spent on deterministic surrogate nodes and roughly
half on independent random draws from the Jacobi-weighted distribution, as opposed to spending the whole budget on either part alone, so total expected evaluations stay
within budget versus exceeding it. The surrogate integral is computed exactly from its nodal values, as opposed to being
estimated noisily, while the residual between function and surrogate is averaged by plain Monte Carlo.
Standard Monte Carlo mean-absolute error for the residual scales like inverse square root of the number of random draws times a norm-dependent factor that weakens as the
integrability exponent decreases, compared against the same Monte Carlo rule applied to the unreduced function whose norm would be of constant order versus the residual
norm which decays with smoothness, and multiplying the two effects gives the claimed randomized upper rate.

The matching randomized lower bound places many disjoint bumps on a fine grid whose spacing scales inversely with grid refinement, as opposed to overlapping bumps that
would interfere, with bump height and width tuned so that linear combinations have class norms growing like grid refinement to the power smoothness minus dimension over
integrability times the coefficient sequence norm, compared against the much smaller norm that a single isolated bump would carry.
For strongly integrable classes the argument uses random signs over all bumps and gains an extra square-root factor from averaging independent contributions, compared against
deterministic fooling which sees only one worst sign pattern versus randomized fooling which must survive averaging over sign patterns.
For weakly integrable classes the argument instead uses isolated signed single bumps and gains a different exponent reflecting the geometry of the coefficient space,
compared against the sign-combination gain that would be weaker in that regime versus stronger in the other regime.
Together the two regimes produce exactly the positive-part correction seen in the upper bound, as opposed to a single uniform gain independent of integrability.

## Evidence

The deterministic theory says that the best worst-case error for both the Sobolev ball and the Besov ball decays at a rate of order n to the power minus smoothness
over dimension, compared against any competing deterministic rule using the same number of adaptively chosen point values versus error, and no deterministic choice
of nodes and weights can improve that exponent. The construction attaining it is filtered hyperinterpolation with bandwidth chosen
so that its node count is proportional to sample budget, as opposed to an under-resolved bandwidth that would leave large bias versus an over-resolved
bandwidth that would exceed the budget, and its approximation error in the natural class norm decays at the same order versus the lower bound just described.

The randomized theory says that the best expected error for either ball decays at a rate of order n to the power minus smoothness over dimension minus one half plus
the positive part of one over integrability minus one half, compared against the deterministic rate of order n to the power minus smoothness over dimension using
the same number of function values versus expected error, so the comparison isolates the value of coin tosses rather than conflating it with smoothness or dimension.
At the endpoint where the integrability exponent equals one, as opposed to larger exponents, the positive-part correction cancels the extra one-half gain and the
randomized order coincides with the deterministic order, versus improving on it, so randomness provably does not help in that borderline case.

When the integrability exponent lies strictly between one and two, as opposed to lying at either endpoint, the net randomized gain over deterministic sampling is a
factor of order n to the power one minus one over integrability, compared against the deterministic error at the same sample count versus randomized error, which
interpolates smoothly from no gain at the lower endpoint versus full square-root gain at the middle point.
When the integrability exponent is at least two up to infinity, as opposed to below two, the gain saturates at a factor of order n to the power one half, compared
against deterministic error with equal samples versus randomized error, so smoother measurement in the strong-norm sense no longer increases the advantage beyond the
usual Monte Carlo square-root effect.

The mechanism behind the upper rate factorizes into a deterministic approximation factor decaying like bandwidth to the power minus smoothness, compared against the
constant-order size of the original function versus the shrunken residual, multiplied by a Monte Carlo averaging factor decaying like number of random draws to the power
minus one half minus the same positive-part correction with opposite sign, compared against naive Monte Carlo without variance reduction whose error would lack the first
factor versus the control-variate error which enjoys both factors. With bandwidth chosen so that deterministic nodes and random draws each consume about
one half of the total sample budget, as opposed to an unbalanced split that would make one error component dominate the other, the product of the two factors becomes the
claimed randomized order versus a larger order that either factor alone would give.

The lower-rate evidence mirrors this factorization through bump integrals. In the strongly integrable regime the individual bump integral scales like grid
refinement to the power minus smoothness minus dimension, compared against the bump class norm scaled to constant order versus unscaled size, and sign averaging over a
number of bumps proportional to sample count contributes the extra square-root factor seen in Monte Carlo, versus a deterministic lower bound that would lack that factor.
In the weakly integrable regime the rescaled single-bump integral scales like grid refinement to the power minus smoothness plus dimension over integrability minus
dimension, compared against its unit class norm versus a larger or smaller norm that would place it outside the class, and the singleton fooling argument converts that
integral directly into the claimed slower randomized rate versus the faster rate that sign averaging would incorrectly predict there.

Finally, the same pattern had previously been observed for classical Sobolev balls on cubes, anisotropic classes, mixed-smoothness classes, spheres, and weighted Besov
classes on spheres, balls, and simplices, as opposed to being an isolated quirk of the Jacobi ball, and the new ball result completes that picture by showing the same
phase transition at integrability equal to two, as opposed to a different threshold, with the weighted dimension entering smoothness requirements versus the unweighted
dimension that governs cubes and spheres.

## How to apply it

Use randomization when the problem is a weighted average over a ball-like domain and the integrand model has integrability strictly above the endpoint, as opposed to the
endpoint case where theory says coins buy no rate, and when dimension is large relative to smoothness so that the deterministic rate is impractically slow versus the modestly
faster randomized rate. If pointwise smoothness is barely above the embedding threshold, expect constants to
be sensitive to the weight shape near the boundary, as opposed to the high-smoothness regime where rates dominate, so validate on a pilot ensemble before committing budget.

Implement the estimator as a control variate rather than as raw Monte Carlo. First build a deterministic polynomial surrogate from a positive exact quadrature and
its localized kernel, using a bandwidth whose node count consumes roughly one half of the total evaluation budget, as opposed to consuming the whole budget on the surrogate
versus leaving too few draws for residual averaging. Then compute the surrogate weighted integral exactly from the same nodal values and
weights, as opposed to re-estimating it by sampling, and spend roughly the remaining half of the budget on independent draws from the Jacobi-weighted distribution to average
the residual, versus averaging the original integrand. The expected error then behaves like the product of surrogate bias and Monte Carlo
standard error, as opposed to the sum of two independent errors, which is why the split is balanced rather than skewed.

Choose the surrogate family to match the weight: orthogonal polynomials for the Jacobi weight with a smooth taper rather than a sharp cutoff, as opposed to a generic kernel
that ignores boundary behavior, because sharp truncation inflates uniform operator norms versus smooth tapering which keeps them bounded.
Monitor the empirical residual norm as bandwidth grows: it should shrink at roughly the theoretical smoothness rate versus stagnating, and if it stagnates the smoothness
assumption is likely overstated compared against the actual integrand regularity. For recovery tasks beyond integration, the same surrogate is rate-optimal whenever the
error norm is no stronger than the smoothness norm, as opposed to stronger-norm recovery where an explicit dimensional penalty appears versus no penalty, so do not
expect the same sample count to deliver the same accuracy if the output metric is strengthened without additional smoothness.
