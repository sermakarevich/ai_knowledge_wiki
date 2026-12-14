> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# On edge-girth-regular graphs: lower bounds and new families — Intermediate

## The problem

An edge-girth-regular graph, written egr(n,k,g,lambda), is a k-regular graph with n vertices
and girth g in which every edge belongs to exactly lambda distinct cycles of length g, the shortest
possible cycles. Regularity here is therefore stronger than uniform degree: it demands that the
short-cycle load be perfectly balanced across all links. The extremal question asks for the smallest
achievable order, denoted n(k,g,lambda) over all such graphs and n_2(k,g,lambda) over bipartite such
graphs, for each fixed degree-versus-girth-versus-load triple.

The motivation comes from the cage problem, the classical search for the smallest k-regular graph of
girth g. Graphs attaining the Moore bound n_0(k,g) are called Moore cages, and every known Moore cage
is edge-girth-regular, so edge-girth-regularity is a natural refinement of cage uniformity. The paper
assumes simple finite undirected graphs with degree k larger than two, because the degree-two cages are
just bare cycles and carry no design choice. Before this work, the best general tool was the
Drglin-Filipovski-Jajcay-Raiman bound, which adds a lambda-defect correction to the Moore bound and
scales like Theta of k to the power g-over-two-minus-one, compared against which the new paper measures
all of its improvements.

The gap the paper attacks has two sides. On the constructive side, very few infinite families were known
in which lambda is exactly constant and provably correct, especially for girth values larger than six. On
the lower-bound side, all prior order bounds were combinatorial, counting tree-like neighbourhoods, and no
eigenvalue method had been made to work for this parameter set. The working engineer can read the paper as
answering how small a uniformly short-cycle-loaded network can be, how to build concrete networks that
approach or attain that minimum, and when a candidate network can be certified optimal.

## Main ideas

1. **Type-2 biaffine extremal girth-six graphs.** Delete a non-incident point-line pair, with all lines
through the deleted point and all points on the deleted line, from a projective plane of order q, and take
the incidence graph of what remains. The result is q-regular, bipartite, has girth six, and every edge lies
in exactly (q-minus-one) times (q-squared-minus-3q-plus-three) six-cycles, and its order exactly meets the
prior bipartite bound, hence is extremal bipartite.

2. **Generalized-quadrangle deletion girth-eight family.** Delete a point P, all points on the q-plus-one
lines through P, and all lines meeting a distinguished line e_0 from a generalized quadrangle of order
(q,q). Every surviving vertex loses exactly one incidence, so the incidence graph drops from valency
q-plus-one to valency q while inheriting girth at least eight. Careful eight-cycle counting gives a
closed-form lambda for every prime-power q, producing an infinite girth-eight family with explicitly bounded
excess over the prior bound.

3. **Quadric-pencil extremal girth-four family.** Cover the points of three-dimensional projective space
PG(3,q) by q-plus-one pairwise disjoint elliptic quadrics forming a pencil, duplicate the point set into two
copies P and P-prime, and join p to r-prime exactly when r lies in the tangent plane of the quadric
containing p. The resulting bipartite graph has large degree q-squared-plus-q-plus-one and girth four, with
lambda equal to q-cubed-plus-q-squared, and it is later proved extremal by the new spectral bound even
though the old combinatorial bound is far below its order.

4. **Spectral even-girth bounds from closed-walk polynomials.** Count closed walks by sums of powers of
adjacency eigenvalues, separate cycle-containing walks from cycle-free walks encoded by
Catalan-leading-coefficient polynomials c(ell,k), and apply the arithmetic-quadratic-mean inequality to the
residual eigenvalues after removing the trivial eigenvalue k. This yields a girth-four rational bound and a
general even-girth bound of order k to the power g-over-two, compared against the prior Theta of k to the
power g-over-two-minus-one bound, roughly a factor-k improvement when lambda is small.

5. **Odd-girth distance-layer lemma and spectral bound.** Fix a vertex v, stratify the graph into distance
layers D_i(v), biject edges inside the middle layer D_h(v) with girth cycles through v to obtain
k-lambda-over-two cycles and edges, classify (g-plus-one)-cycles through v into two geometric types, bound
each by choose-two counts maximized by pushing residual degrees to k-minus-one, and combine that vertex upper
bound with eigenvalue walk counts at powers g-minus-one, g, and g-plus-one through Cauchy-Schwarz. The
resulting odd-girth order bound certifies the Petersen graph as extremal while remaining weaker than the
combinatorial bound in general.

## How it works

The deletion constructions all exploit the same regularity-preservation trick. Start from a highly symmetric
incidence structure whose bipartite incidence graph is (q-plus-one)-regular with large girth, then remove a
carefully aligned star of points and lines so that every surviving vertex loses exactly one neighbour. In the
biaffine case the removed star is all lines through a deleted point plus all points on a deleted line; in the
quadrangle case it is the point pencil through P on one side and the line pencil meeting e_0 on the other side.
Because the unique-short-path property of planes and quadrangles guarantees exactly one deleted incidence per
survivor, regularity drops uniformly rather than irregularly, and the survivor inherits girth at least as large
as designed. Lambda is then obtained by counting gross cycles through a representative edge in the host and
subtracting those that used a deleted vertex or line, which is why the girth-eight lambda appears as gross
cycles of (q-minus-one)-squared times ((q-minus-two)-squared-plus-q-minus-one) minus deleted-line cycles of
(q-minus-one)-squared times (q-minus-two).

The quadric-pencil construction works by a duality trick rather than deletion. Each point of PG(3,q) lies in
exactly one ovoid of the pencil and has a unique tangent plane there, so tangent planes and points are in
bijection and each plane has exactly q-squared-plus-q-plus-one points. Joining left-copy p to right-copy
r-prime whenever r belongs to the tangent plane at p therefore gives uniform degree
q-squared-plus-q-plus-one on both sides. Girth four follows because the graph is bipartite and two distinct
left vertices share common right neighbours; lambda follows by fixing an edge p_1-to-p_2-prime, choosing any
of the remaining q-squared-plus-q right neighbours of p_1 as the opposite corner, and then observing that of
the q-plus-one planes through the resulting point pair only the tangent-plane bijection is forbidden, leaving
q choices for the closing vertex.

The spectral bounds work by turning global walk counts into constraints on order. For a connected k-regular
graph the largest adjacency eigenvalue equals k, the sum of squared eigenvalues equals n-times-k closed
two-walks, and the sum of fourth powers equals n-times-k-times-(lambda-plus-2k-minus-one) closed four-walks,
split into n-times-k-times-lambda four-cycle walks plus cycle-free tree-like walks. After subtracting the known
contribution of eigenvalue k, the remaining eigenvalues must satisfy a mean-square consistency condition, and
the arithmetic-quadratic-mean inequality converts that consistency into a rational lower bound on n. For longer
even girth the same template applies with cycle-free walk polynomials c(2,k) equal to k, c(4,k) equal to
2k-squared-minus-k, c(6,k) equal to 5k-cubed-minus-6k-squared-plus-2k, and c(8,k) equal to
14k-to-the-fourth-minus-28k-cubed-plus-20k-squared-minus-5k, whose sandwich between
Catalan-times-k-times-(k-minus-one)-powers and Catalan-times-k-powers controls the asymptotics. For odd girth
the extra ingredient is the distance-layer upper bound on (g-plus-one)-cycles through a vertex, which caps the
otherwise unknown cycle term in the length-(g-plus-one) walk count before Cauchy-Schwarz closes the inequality.

## Evidence

The type-2 biaffine family provides the cleanest extremality signal: its constructed order of
2q-squared-minus-two vertices matches, rather than merely approaching, the prior bipartite lower bound of
2q-squared-minus-two vertices for the same degree-versus-girth-versus-lambda triple, compared against the
neighbouring type-1 biaffine order of 2q-squared vertices for its own larger lambda of
(q-minus-one)-squared-times-(q-minus-two). That exact meeting of bound and construction is what justifies
calling the type-2 graphs extremal bipartite, complementing the previously known type-1 extremality.

The girth-eight deletion families quantify near-optimality through explicit excess. The point-pencil deletion
graph has order 2q-cubed vertices compared against the prior bipartite bound of 2-times-(q-cubed-minus-6q-plus-ten)
vertices for its lambda of (q-minus-one)-squared-times-((q-minus-two)-squared-plus-one), leaving an excess of
2-times-(6q-minus-ten) vertices beyond the bound. The ovoid-plus-spread Levi graph has order
2q-times-(q-squared-plus-one) vertices compared against its own prior bound of
2-times-(q-cubed-minus-5q-plus-eight) vertices for its smaller lambda of
(q-minus-one)-squared-times-(q-minus-two)-squared, leaving an excess of 2-times-(6q-minus-eight) vertices.
Hence the ovoid construction has slightly smaller excess than the pencil-deletion excess, compared directly as
2-times-(6q-minus-eight) versus 2-times-(6q-minus-ten), but it is only known for quadrangles W(q) with q even,
compared against the pencil deletion which exists for every prime-power q.

The girth-four story reverses the evidence direction: the construction looks far from optimal under the old
bound but is proved optimal under the new one. The quadric-pencil graph has order
2-times-(q-cubed-plus-q-squared-plus-q-plus-one) vertices compared against the old combinatorial bipartite bound
of only 4q-squared-plus-2q-plus-two vertices for the same degree q-squared-plus-q-plus-one and lambda
q-cubed-plus-q-squared, an enormous gap the old theory could not explain. Evaluated at that same
degree-versus-lambda pair, the new spectral bipartite bound rises to exactly
2-times-(q-cubed-plus-q-squared-plus-q-plus-one) vertices, matching the construction vertex for vertex and
certifying extremality. The same new bound at lambda equal to (k-minus-one)-squared gives a lower bound of 2k
vertices compared against the complete bipartite graph order of 2k vertices, recovering K_{k,k} as extremal
bipartite egr(2k,k,4,(k-minus-one)-squared). Attaining the bipartite girth-four bound forces all middle squared
eigenvalues to coincide, so any bipartite girth-four edge-girth-regular graph with only four distinct eigenvalues
is extremal bipartite, realized by the quadric-pencil spectrum of plus-or-minus-(q-squared-plus-q-plus-one) once
each plus plus-or-minus-q with multiplicity q-cubed-plus-q-squared-plus-q each.

Asymptotically, the new even-girth inequalities give order k to the power g-over-two compared against the prior
Theta of k to the power g-over-two-minus-one from Drglin and coauthors, tightening to Theta of k to the power
g-over-two when lambda grows more slowly than k to the power g-over-two-minus-one, which is about a factor-k
improvement for small lambda. For odd girth the specialized girth-five spectral bound gives n(3,5,4) at least
nine-point-seven-eight vertices compared against the Petersen order of ten vertices, closing the gap to under one
vertex and certifying the Petersen graph as extremal egr(10,3,5,4), compared against the acknowledged limitation
that the general odd-girth spectral bound stays weaker than the Drglin-coauthor bound. The underlying
(g-plus-one)-cycle lemma itself is sharp for the Petersen graph and the Hoffman-Singleton graph, compared
against non-sharp behaviour on generic triples, which is why the paper recommends the lemma as the more durable
odd-girth tool.

## How to apply it

Use the type-2 biaffine recipe whenever a bipartite girth-six network with uniform six-cycle load is needed and
the degree q can be chosen as a prime power: delete the prescribed non-incident point-line star from a projective
plane of that order and take the incidence graph, then verify extremality by comparing the resulting order of
2q-squared-minus-two vertices against the Theorem-1.3 bipartite bound for the measured lambda rather than against
the Moore bound alone. Use the quadrangle point-pencil deletion whenever girth eight with moderate uniform load is
needed for any prime-power degree, and reserve the ovoid-plus-spread variant for the special case where the host
is W(q) with q even and the slightly smaller excess justifies the narrower existence condition.

Use the quadric-pencil tangent-plane join whenever a dense bipartite girth-four topology with uniform four-cycle
load is acceptable: duplicate the point set of PG(3,q), connect by tangent-plane membership, and certify optimality
with the new spectral girth-four formula instead of the old combinatorial one, checking whether the spectrum
collapses to four distinct eigenvalues. For lower-bound work, apply the even-girth spectral template by looking up
the cycle-free polynomial c(ell,k) for the target length, forming the residual eigenvalue sums after removing
eigenvalue k (and minus-k in the bipartite case), and solving the arithmetic-quadratic-mean inequality for n;
expect the strongest gains over the old bound when lambda is small relative to k to the power g-over-two-minus-one.
For odd girth, first bound the (g-plus-one)-cycles through a vertex by the distance-layer choose-two maximization,
then insert that cap into the (g-minus-one, g, g-plus-one) eigenvalue moment system and apply Cauchy-Schwarz; treat
the result as a complement to the Drglin-coauthor bound, and validate an implementation on Petersen-scale parameters
before trusting wider extrapolations.
