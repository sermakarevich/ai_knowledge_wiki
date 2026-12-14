> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: On edge-girth-regular graphs: lower bounds and new families

This paper refines the cage problem by imposing uniform girth-cycle load
on every edge, then attacks minimal order from two sides: finite-geometry
constructions and adjacency-spectrum inequalities.
Its strongest results are exact bipartite extremality certificates;
its weakest is an odd-girth bound the author concedes loses to prior art.

## Claims vs. evidence

- **Type-2 biaffine graphs are extremal bipartite.**
  Parameters egr(2q^2-2,q,6,(q-1)(q^2-3q+3)) match the bipartite
  Drglin–Filipovski–Jajcay–Raiman bound 2(q^2-q+1)+2(q-2) exactly.
  This is a clean equality case, hence strong evidence rather than asymptotics.
- **Quadric-pencil graphs are extremal bipartite.**
  Parameters egr(2(q^3+q^2+q+1),q^2+q+1,4,q^3+q^2) far exceed the old
  combinatorial bound 4q^2+2q+2, so extremality was invisible before.
  The new spectral girth-4 bipartite bound evaluates exactly to the
  construction order, so construction and bound mutually validate.
- **Spectral method gains roughly a factor k for even girth.**
  The order moves from Theta(k^{g/2-1}) to O(k^{g/2}), and to
  Theta(k^{g/2}) when lambda = o(k^{g/2-1}).
  The Catalan sandwich C_s k(k-1)^{s-1} <= c(2s,k) <= C_s k^s
  makes the exponent calculation transparent and credible.
- **K_{k,k} and Petersen are extremal in narrow parameter sets.**
  K_{k,k} attains the girth-4 bipartite bound at lambda=(k-1)^2.
  Petersen gives n(3,5,4) >= 9.78, forcing order 10.
  Both verify the machinery but do not show breadth.
- **General odd-girth spectral bound is an advance.**
  Here evidence is weak by author admission: Proposition 4.3 is weaker
  than Theorem 1.3 in general.
  Its contribution is methodological — Lemma 4.1 plus Cauchy–Schwarz —
  not a directly superior numerical inequality.
- **Two girth-8 families have nearby excess.**
  Point-pencil deletion C_q has excess 2(6q-10) and works for every
  generalized quadrangle of order (q,q), hence all prime-power q.
  Ovoid-plus-spread has slightly better excess 2(6q-8) but needs both an
  ovoid and a spread, known only for W(q) with q even.

## Genuinely new vs. repackaged

- **New: eigenvalue closed-walk machinery for this problem.**
  Prior bounds added a lambda-defect term to the Moore bound.
  Using sum lambda_i^{2s} for closed walks, splitting nc(2s,k)
  cycle-free walks from nk·lambda girth-cycle walks, then applying
  arithmetic–quadratic mean to residual eigenvalues, genuinely imports
  spectral extremal methods into edge-girth-regularity.
- **New: quadric-pencil girth-4 family.**
  Covering PG(3,q) by q+1 disjoint elliptic quadrics in a pencil and
  joining doubled point copies by tangent-plane incidence is not another
  quadrangle deletion.
  The high-degree regime k=q^2+q+1 with lambda=q^3+q^2 fills a sparse
  region of the parameter catalog.
- **New: equality-case spectral certificate.**
  Equality forces lambda_2^2=...=lambda_{n-1}^2 and spectrum
  k,-k,±sqrt((nk-2k^2)/(n-2)).
  The converse — four distinct eigenvalues implies bipartite girth-4
  extremality — turns an inequality into a structural test.
- **Incremental: type-2 biaffine extremality.**
  The graph is the known Kiss–Miklavič–Szőnyi construction;
  novelty lies in checking it against Theorem 1.3.
  Likewise the ovoid-plus-spread girth-8 graph is cited prior work,
  re-analyzed here for excess comparison.
- **Incremental: odd-girth counting mechanics.**
  Distance layers D_i(v), bijection between edges in D_h(v) and g-cycles
  through v yielding k·lambda/2 cycles, and degree-majorization via
  x^2+y^2 <= (x+1)^2+(y-1)^2 are standard Moore-tree adaptations.
  Sharpness for Petersen and Hoffman–Singleton is expected, not surprising.
- **Synthesis.**
  Roughly half the paper is new tools plus one new family;
  the other half completes the extremality ledger for known deletions.

## Weaknesses and blind spots

- **Odd girth does not beat the baseline.**
  Without a tighter (g+1)-cycle ceiling, the Cauchy–Schwarz step inherits
  too much slack outside hand-picked cases such as (3,5,4).
- **Formula auditability is limited in secondary notes.**
  Wiki extraction flags garbling in Theorem 1.3, Lemma 4.1, and the
  Proposition 4.3 rational function.
  The s-even versus s-odd split with (-k)^s also demands care not
  fully checkable without the source.
- **Existence is conditional on finite geometry.**
  Girth-8 infinitude assumes quadrangles of order (q,q) or the rarer
  ovoid-plus-spread case.
  No classification beyond prime powers and W(q) even is supplied.
- **No general sharpness theory beyond girth 4 bipartite.**
  The girth-8 families retain linear excess around 12q and are provably
  non-extremal under old bounds, with no resolution under new bounds.
- **No computation, uniqueness, or disconnected-case analysis.**
  There are no small-parameter feasibility tables, no search bounds,
  and connectedness via lambda_1=k multiplicity 1 is assumed without
  discussing disconnected extremal candidates.
- **The improved asymptotic regime is narrow.**
  Theta(k^{g/2}) needs lambda small against k^{g/2-1}; near the cap
  lambda <= (k-1)^{g/2} the denominator c(g,k)+k·lambda erases the gain.
  The crossover is not mapped.

## Applicability

- **Direct systems applicability is low.**
  This is pure extremal combinatorics: no algorithm, dataset, benchmark,
  or implementation to deploy.
- **Indirect value is design intuition.**
  Uniform short-cycle load, Moore-tree counting, and the
  spectral-versus-combinatorial trade-off transfer to topology reasoning.
- **Relevance to my work**
  - **AI/ML engineering:** Closed-walk polynomials separating Catalan-counted
    tree walks from cycle-closing walks model GNN over-smoothing,
    over-squashing, and short-cycle bias; the four-eigenvalue K_{k,k} case
    compactly shows spectrum constraining local uniformity.
  - **Agentic systems:** Biaffine and quadrangle deletions are recipes for
    regular synthetic communication topologies with fixed degree,
    controlled shortest loops, and uniform edge load — useful as stress-test
    generators, not runtime components.
  - **The Elisity data platform:** No direct use for identity, policy, or
    retrieval graphs; at most, D_i(v) layers and choose-2 bottleneck bounds
    formalize redundant short paths and hub-driven cycle inflation.

## What this changes

- **For the subfield.**
  Spectral walk-counting becomes a first-class lower-bound method with a
  demonstrated k-factor gain for small-lambda even girth, plus a reusable
  Lemma 4.1 ceiling for future odd-girth attempts.
- **For the catalog.**
  One new extremal bipartite girth-4 infinite family is added, type-2
  biaffine girth-6 extremality is certified, and the girth-8 generality
  versus excess trade-off is clarified.
- **For outsiders.**
  Little changes: no expanders, codes, network artifacts, software, or
  testable ML conjectures follow.
  Read it as a solid speciality advance and a good spectral-methods example.

## Verdict

- Careful cycle counting and honest admission of the odd-girth shortfall
  make this trustworthy within its scope.
  Its limits are conditional existence, unsharp girth-8 graphs, narrow
  asymptotics, and no empirical or algorithmic extension.
- Track the eigenvalue technique rather than deploying any graph family,
  unless working directly on cages or Moore geometries.
- **watch**
