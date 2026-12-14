# On edge-girth-regular graphs: lower bounds and new families
Source: https://arxiv.org/abs/2305.17014
Kind: pdf
Fetched: 2026-12-14T11:58:27.167034+00:00
Tool: pdfparse
Topic: rag_and_retrieval

## On edge-girth-regular graphs: lower bounds and new families

István Porupsánszki [∗†]

### **Abstract**


An edge-girth-regular graph _egr_ ( _n, k, g, λ_ ) is a _k−_ regular graph of order _n_, girth _g_ and with
the property that each of its edges is contained in exactly _λ_ distinct _g−_ cycles. We present new
families of edge-girth regular graphs arising from generalized quadrangles and pencils of elliptic
quadrics.
An _egr_ ( _n, k, g, λ_ ) is called extremal for the triple ( _k, g, λ_ ) if _n_ is the smallest order of any
_egr_ ( _n, k, g, λ_ ). We give new lower bounds for the order of extremal edge-girth-regular graphs
using properties of the eigenvalues of the adjacency matrix of a graph.

### **1 Introduction**


This paper deals with simple, finite graphs, i.e., undirected graphs with no loops and no multiple
edges.A graph is _k−_ regular if every vertex has exactly _k_ distinct neighbours. It is of girth _g_ if its
smallest cycle consists of _g_ edges. A _g−_ cycle or girth cycle is a cycle of length _g_ . The number of
vertices is called the order of the graph.
In extremal graph theory, one often considers a problem with the following type: we fix some
graph parameters or some graph properties and want to deduce the extremal number of another
parameter (in many cases, the number of vertices or edges). The problem considered in our
paper is motivated by the cage problem. Jajcay, Kiss, and Miklavič [6] defined a new type of
regularity.


**Definition** **1.1.** _An_ _edge-girth-regular_ _graph_ _is_ _a_ _k-regular_ _graph_ _of_ _order_ _n,_ _girth_ _g,_ _and_ _with_
_the_ _property_ _that_ _each_ _of_ _its_ _edges_ _is_ _contained_ _in_ _exactly_ _λ_ _distinct_ _g−cycles._ _They_ _are_ _denoted_
_by_ _egr_ ( _n, k, g, λ_ ) _._
_An_ _egr_ ( _n, k, g, λ_ ) _is_ _called_ _extremal_ _for_ _the_ _triple_ ( _k, g, λ_ ) _if_ _n_ _is_ _the_ _smallest_ _order_ _of_ _any_
_egr_ ( _n, k, g, λ_ ) _._ _We_ _denote_ _the_ _order_ _of_ _this_ _extremal_ _graph_ _with_ _n_ ( _k, g, λ_ ) _._ _If_ _G_ _is_ _an_ _extremal_
_bipartite_ _egr_ ( _n, k, g, λ_ ) _,_ _then_ _we_ _denote_ _its_ _order_ _with_ _n_ 2( _k, g, λ_ ) _._


The widely studied cage problem consists of finding _k−_ regular graph of girth _g_ and minimal
order, which we call a ( _k, g_ ) _−_ cage. For _k_ = 2 the ( _k, g_ ) _−_ cages are the _g−_ cycles so without loss
of generality, we assume that _k_ _>_ 2 throughout this paper.


**Theorem** **1.2** (Moore bound [2]) **.** _Let_ _G_ _be_ _a_ _k−regular_ _graph_ _of_ _girth_ _g_ _with_ _k_ _>_ 2 _._ _Then_ _the_
_order_ _of_ _G_ _is_ _at_ _least_ _n_ 0( _k, g_ ) _,_ _where_



_g_
2( _k−_ 1) 2 _−_ 2
_,_ _if_ _g_ _is_ _even._
_k−_ 2



_k_ ( _k−_ 1)



_g−_ 1



_n_ 0( _k, g_ ) =











1) 2 _−_ 2

_,_ _if_ _g_ _is_ _odd;_
_k−_ 2



∗This research was supported in part by the Hungarian National Research, Development and Innovation Office
OTKA grant no. SNN 132625

†Department of Geometry and MTA-ELTE Geometric and Algebraic Combinatorics Research Group, Eötvös
Loránd University, 1117 Budapest, Pázmány s. 1/c, Hungary


1

If a _G_ graph is a ( _k, g_ ) _−_ cage of order _n_ 0( _k, g_ ), then it is called a Moore cage. The motivation
behind the definition of edge-girth-regularity is the fact that all of the Moore cages are also
edge-girth-regular graphs.
Recently, Drglin, Filipovski, Jajcay, and Raiman in [5] improved the lower bounds of the order
of edge-girth-regular graphs.


**Theorem 1.3** (Drglin, Filipovski, Jajcay, Raiman) **.** _Let k_ _and g_ _be a fixed pair of integers greater_

_g−_ 1 _g_

_than_ _or_ _equal_ _to_ 3 _,_ _and_ _let_ _λ ≤_ ( _k −_ 1) 2 _,_ _if_ _g_ _is_ _odd_ _and_ _λ ≤_ ( _k −_ 1) 2 _if_ _g_ _is_ _even._ _Then_



_g−_ 1



1 _g_

2 _,_ _if_ _g_ _is_ _odd_ _and_ _λ ≤_ ( _k −_ 1) 2 _if_ _g_ _is_ _even._ _Then_



_g−_ 1



( _k −_ 1)



_n_ ( _k, g, λ_ ) _≥_ _n_ 0( _k, g_ ) +








( _k −_ 1) 2 _−_ _λ,_ _if_ _g_ _is_ _odd;_

- _g_ 2 _−λ_
2 [(] _[k][−]_ [1)] _,_ _if_ _g_ _is_
_k_








_,_ _if_ _g_ _is_ _even._



_Moreover,_







_n_ 2( _k, g, λ_ ) _≥_ _n_ 0( _k, g_ ) + 2




- _g_
( _k −_ 1) 2 _−_ _λ_


_k_



_._



**Remark 1.4.** _This theorem gives us a_ Θ - _k_ [[] _[g]_ 2 []] _[−]_ [1][�] _lower bound for the order of extremal egr_ ( _n, k, g, λ_ )


_graphs._



**Remark 1.4.** _This theorem gives us a_ Θ




- _k_ [[] _[g]_ 2



The paper is organized as follows. In Section 2, we introduce new families of edge-girthregular graphs arising from generalized quadrangles and pencils of elliptic quadrics. In Section 3,
we prove that the second family of edge-girth-regular graphs constructed in Section 2 is extremal.
Here we use the properties of the eigenvalues of the adjacency matrix of a graph to give new
lower bounds for the order of extremal edge-girth regular graphs of even girth. In Section 4, with
a useful lemma, we extend the lower bounds to edge-girth-regular graphs of odd girth.

### **2 New families of edge-girth regular graphs**


This section introduces two infinite families of bipartite edge-girth-regular graphs arising from
generalized quadrangles and pencils of elliptic quadrics. For a detailed introduction to generalized
polygons, ovoids, spreads and quadrics, we refer the reader to the books [8] and [9].


**Definition** **2.1.** _Let_ Π _be_ _a_ _finite_ _projective_ _plane_ _of_ _order_ _q._ _A_ _biaffine_ _plane_ _is_ _obtained_ _from_
Π _by_ _choosing_ _a_ _point-line_ _pair_ ( _P, l_ ) _and_ _deleting_ _P_ _,_ _ℓ,_ _all_ _the_ _lines_ _incident_ _with_ _P_ _and_ _all_ _the_
_points_ _belonging_ _to_ _ℓ._ _If_ _the_ _point-line_ _pair_ _is_ _incident_ _in_ Π _,_ _then_ _we_ _call_ _the_ _biaffine_ _plane_ _type_
_1,_ _otherwise,_ _type_ _2._


It was proved by Araujo-Pardo and Leemans [1] that the incidence graph of a biaffine plane
of type 1 is an extremal bipartite edge-girth-regular graph.


**Theorem** **2.2** (Araujo-Pardo, Leemans) **.** _The_ _incidence_ _graph_ _Bq_ _of_ _the_ _biaffine_ _plane_ _of_ _order_
_q_ _of_ _type_ _1_ _is_ _an_ _extremal_ _egr_ (2 _q_ [2] _, q,_ 6 _,_ ( _q −_ 1) [2] ( _q −_ 2)) _graph._


It was proved by Kiss, Miklavič, and Szőnyi [7] that the other type of biaffine plane also gives
us a new family of edge-girth-regular. We show that this graph is also extremal.


**Theorem** **2.3.** _The_ _incidence_ _graph_ _Bq_ _of_ _a_ _biaffine_ _plane_ _of_ _order_ _q_ _of_ _type_ _2_ _is_ _an_ _extremal_
_egr_ (2 _q_ [2] _−_ 2 _, q,_ 6 _,_ ( _q −_ 1)( _q_ [2] _−_ 3 _q_ + 3)) _graph._


_Proof._ The lower bound in Theorem 1.3 gives that



_n_ 2( _q,_ 6 _,_ ( _q −_ 1)( _q_ [2] _−_ 3 _q_ + 3)) _≥_ 2( _q_ [2] _−_ _q_ + 1) + 2




- ( _q −_ 1)3 _−_ ( _q −_ 1)( _q_ 2 _−_ 3 _q_ + 3))

_q_




=



= 2( _q_ [2] _−_ _q_ + 1) + 2( _q −_ 2) = 2 _q_ [2] _−_ 2 _._


The order of _Bq_ is exactly 2 _q_ [2] _−_ 2. Hence it is an extremal bipartite edge-girth-regular graph.


2

The previous results can be extended to generalized quadrangles in the natural way. However,
only the case of type 1 gives us a new family of edge-girth-regular graphs.


**Lemma 2.4.** _Let Qq_ _be a generalized quadrangle of order_ ( _q, q_ ) _, P_ _a point and {e_ 0 _, e_ 1 _, . . ., eq} the_
_set of lines incident with P_ _._ _Consider the incidence graph Cq_ _that is obtained from the generalized_
_quadrangle_ _by_ _deleting_ _P_ _,_ _all_ _the_ _points_ _belonging_ _to_ _the_ _set_ _of_ _lines_ _{e_ 0 _, e_ 1 _, . . ., eq},_ _and_ _all_ _the_
_lines_ _that_ _are_ _incident_ _with_ _a_ _point_ _belonging_ _to_ _e_ 0 _._ _Then_ _Qq_ _is_ _a_ _q−regular_ _graph_ _of_ _order_ 2 _q_ [3]

_and_ _girth_ 8 _._


_Proof._ By definition, _Cq_ is obtained by deleting 1 + ( _q_ + 1) _q_ points and _q_ + 1 + _q_ [2] lines, hence _Cq_
has 2( _q_ [3] + _q_ [2] + _q_ + 1) _−_ 2( _q_ [2] + _q_ + 1) = 2 _q_ [3] vertices. We show now that _Cq_ is _q−_ regular. Note
that for every non-incident point-line pair ( _P, l_ ) _∈Qq_ there exists a unique point-line pair ( _P_ _[′]_ _, l_ _[′]_ )
such that _P_ I _l_ _[′]_ I _P_ _[′]_ I _l_, where I denotes the incidence relation. We can use this fact for regularity.
Every deleted line has a point incident with _e_ 0, hence every point has exactly one deleted line
because of the previous fact. On the other hand, every deleted point has a line incident with _P_,
hence every point has exactly one deleted line. These induce that _Cq_ is _q−_ regular because the
incidence graph of _Qq_ is ( _q_ + 1) _−_ regular. The _Cq_ graph is contained in the incidence graph of
_Qq_, hence the length of the minimal cycle of _Cq_ is at least 8.


**Theorem** **2.5.** _Suppose_ _a_ _generalized_ _quadrangle_ _of_ _order_ ( _q, q_ ) _exists._ _Then_ _there_ _exists_ _an_
_egr_ (2 _q_ [3] _, q,_ 8 _,_ ( _q −_ 1) [2] (( _q −_ 2) [2] + 1) _graph._


_Proof._ We show that every edge of the graph _Cq_ constructed in the previous lemma is contained
in exactly ( _q −_ 1) [2] (( _q −_ 2) [2] + 1) 8 _−_ cycles. Let _C_ = ( _u_ 1 _, u_ 2 _, u_ 3 _, u_ 4 _, u_ 5 _, u_ 6 _, u_ 7 _, u_ 8) be a 8 _−_ cycle.
We count how many unchanged 8 _−_ cycles contain the edge ( _u_ 1 _, u_ 2). Without loss of generality,
we may assume that _u_ 1 is a line and _u_ 2 is a point. Then we have ( _q −_ 1) possible choices for the
neighbours _u_ 3 = _u_ 1 and _u_ 4 = _u_ 2.



![](../images/source-p3-1.png)

There are two types of _u_ 5: one intersects the same line _ei_ that is connected with _u_ 1 and the other
_q −_ 1 possible choices. Let us denote that unique line by _u_ _[′]_ 5 [and] [any] [other] [neighbour] [of] _[u]_ [4] [by]

_u_ 5. The intersection of _ei_ and _u_ 0 can be connected uniquely with _u_ 5, hence we have _q −_ 2 choices
for _u_ 6, but _u_ 6 and _u_ 1 uniquely define _u_ 7 and _u_ 8. Similarly, we have _q −_ 1 possible choices for the
neighbour of _u_ _[′]_ 5 [and] _[ u]_ 6 _[′]_ [and] _[ u]_ [1] [uniquely define] _[ u]_ [7] [and] _[ u]_ [8][.] [So far, we have][ (] _[q]_ _[−]_ [1)][2][((] _[q]_ _[−]_ [2)][2] [+] _[q]_ _[−]_ [1)]

different 8 _−_ cycles that contain the edge ( _u_ 1 _, u_ 2). Unfortunately, the line _u_ 7 is sometimes deleted.
We have to count these cases and subtract the result to get the exact value.


3

![](../images/source-p4-1.png)

We have ( _q_ _−_ 1) possible choices for a neighbour _u_ 3 = _u_ 1 and a neighbour _u_ 8 = _u_ 2. There
is a unique deleted line through _u_ 8, we denote it by _u_ 7. The intersection of _ej_ and _u_ 3 can be
connected uniquely with _u_ 7, hence we have _q −_ 2 choices for _u_ 6. Now, _u_ 4 and _u_ 5 are uniquely
defined by _u_ 3 and _u_ 6. So we have ( _q −_ 1) [2] ( _q −_ 2) distinct 8 _−_ cycles that contain the edge ( _u_ 1 _, u_ 2)
when _u_ 7 is deleted. Therefore the number of 8 _−_ cycles that contain a certain edge in _Cq_ is


( _q −_ 1) [2] (( _q −_ 2) [2] + _q −_ 1) _−_ ( _q −_ 1) [2] ( _q −_ 2) = ( _q −_ 1) [2] (( _q −_ 2) [2] + 1) _._


**Corollary** **2.6.** _If_ _q_ _is_ _a_ _prime_ _power,_ _then_ _there_ _exists_ _a_ _generalized_ _quadrangle_ _of_ _order_ ( _q, q_ )
_therefore_ _there_ _exists_ _an_ _egr_ (2 _q_ [3] _, q,_ 8 _,_ ( _q −_ 1) [2] (( _q −_ 2) [2] + 1) _graph._


**Remark** **2.7.** _Theorem_ _1.3_ _gives_ _the_ _lower_ _bound_



_n_ 2




- _q,_ 8 _,_ ( _q −_ 1) [2] (( _q −_ 2) [2] + 1))� _≥_ 2( _q_ [3] _−_ 6 _q_ + 10) _._



_The_ _excess_ _is_ 2(6 _q −_ 10) _._ _We_ _can_ _get_ _a_ _slightly_ _better_ _result_ _in_ _a_ _very_ _special_ _case._


**Theorem** **2.8** (Kiss, Miklavič, Szőnyi [7]) **.** _Let_ _G_ = ( _P, L,_ I) _be_ _a_ _generalized_ _quadrangle_ _of_ _order_
_q_ _which_ _admits_ _both_ _an_ _ovoid_ _O_ _(a_ _set_ _of_ _q_ [2] + 1 _points,_ _no_ _two_ _of_ _which_ _are_ _collinear)_ _and_ _a_
_spread_ _S_ _(a_ _set_ _of_ _q_ [2] + 1 _line,_ _no_ _two_ _of_ _which_ _intersect)._ _Delete_ _the_ _points_ _of_ _O_ _and_ _the_ _lines_ _of_
_S._ _Then_ _the_ _Levi_ _graph_ _of_ ( _P_ _\ O, L \ S,_ I) _is_ _an_ _egr_ (2 _q_ ( _q_ [2] + 1) _, q,_ 8 _,_ ( _q −_ 1) [2] ( _q −_ 2) [2] ) _._


**Remark** **2.9.** _Theorem_ _1.3_ _gives_ _the_ _lower_ _bound_



_n_ 2




- _q,_ 8 _,_ ( _q −_ 1) [2] ( _q −_ 2) [2] )� _≥_ 2( _q_ [3] _−_ 5 _q_ + 8) _._



_The_ _excess_ _is_ 2(6 _q −_ 8) _,_ _and_ _it_ _is_ _slightly_ _better_ _than_ _the_ _previous_ _construction._ _However,_ _the_ _only_
_known_ _generalized_ _quadrangles_ _admitting_ _both_ _an_ _ovoid_ _and_ _a_ _spread_ _are_ _the_ _generalized_ _quadran-_
_gles_ _W_ ( _q_ ) _for_ _q_ _even._ _The_ _construction_ _in_ _Lemma_ _2.4_ _works_ _for_ _any_ _generalized_ _quadrangle_ _of_
_order_ ( _q, q_ ) _._


Our next construction is based on the following theorem whose proof can be found for example
in [4] or [10]. This is an extremal bipartite edge-girth-regular graph and is special in that its
parameter _λ_ is relatively small compared to the previously seen graphs.


**Theorem** **2.10.** _The_ _points_ _of_ _PG_ (3 _, q_ ) _can_ _be_ _covered_ _by_ _the_ _union_ _of_ _q_ + 1 _pairwise_ _disjoint_
_elliptic_ _quadrics._ _The_ _elements_ _of_ _the_ _covering_ _form_ _a_ _pencil_ _of_ _quadrics._


An important property of elliptic quadrics is that they are also ovoids, so they do not have
three collinear points.


4

**Theorem** **2.11.** _Let_ _q_ _be_ _a_ _prime_ _power._ _Then_ _there_ _exists_ _a_ _bipartite_ _egr_ (2( _q_ [3] + _q_ [2] + _q_ +1) _, q_ [2] +
_q_ + 1 _,_ 4 _, q_ [3] + _q_ [2] ) _graph._


_Proof._ Let make two copies of the points of _PG_ (3 _, q_ ) and denote the sets with _P_ and _P_ ’, respectively. Similarly, _p ∈P_ and _p_ _[′]_ _∈P_ _[′]_ represent the same point.
By the previous theorem, we construct the edges of the graph in the following way. Every point
_P_ is contained in exactly one ovoid. In this ovoid, there is a unique tangent plane _Sp_ through _p_ .
Let ( _p, r_ _[′]_ ) _∈_ _E_ if and only if _r_ _∈_ _Sp_ . Now we show that this graph is a bipartite edge-girth-regular
graph.
First, we prove that every plane is a tangent plane for exactly one point, therefore it is a bijection.
Let _p_ be a point and _Sp_ its tangent plane. The other _q_ ovoids intersect _Sp_ in at most ( _q_ + 1)
points since an oval of a plane contains ( _q_ + 1) points But if we use this upper bound, we get


1 + _q_ ( _q_ + 1) = _q_ [2] + _q_ + 1 _._



It is the number of points of _Sp_, therefore it is indeed a bijection between the points and planes.
Now we focus on determining the parameters of the graph. It is bipartite and has a valency of
( _q_ [2] + _q_ + 1) _._ (For every point _p_ ( _p, p_ _[′]_ ) _∈_ _E_ .)
Since it is a bipartite graph, its girth must be even so now it is enough to show that every
edge is contained in exactly _q_ [3] + _q_ [2] distinct 4 _−_ cycles. Suppose that _p_ 1 _p_ _[′]_ 2 _[∈]_ _[E]_ [,] [so] [equivalently]



edge is contained in exactly _q_ [3] + _q_ [2] distinct 4 _−_ cycles. Suppose that _p_ 1 _p_ 2 _[∈]_ _[E]_ [,] [so] [equivalently]

_p_ 2 _∈_ _Sp_ 1. We finish the 4 _−_ cycle ( _p_ 1 _, p_ _[′]_ 2 _[, p]_ [3] _[, p]_ 4 _[′]_ [)] [and] [count] [the] [number] [of] [possible] [ways] [it] [can] [be]



_p_ 2 _∈_ _Sp_ 1. We finish the 4 _−_ cycle ( _p_ 1 _, p_ _[′]_ 2 _[, p]_ [3] _[, p]_ 4 _[′]_ [)] [and] [count] [the] [number] [of] [possible] [ways] [it] [can] [be]

done. For _p_ _[′]_ _[∈]_ _[S][p]_ [we] _[|][S][p][| −]_ [1] [=] _[q]_ [2][ +] _[ q]_ [possible] [choices] [since] _[p][′]_ [is] [already] [taken.] _[p]_ [2] [and] _[p]_ [4] [is]



done. For _p_ _[′]_ 4 _[∈]_ _[S][p]_ 1 [we] _[|][S][p][| −]_ [1] [=] _[q]_ [2][ +] _[ q]_ [possible] [choices] [since] _[p][′]_ 2 [is] [already] [taken.] _[p]_ [2] [and] _[p]_ [4] [is]

contained in exactly _q_ + 1 planes. Each plane is a tangent plane for a unique point, therefore for
_p_ 3 we have _q_ + 1 _−_ 1 = _q_ possible choices. Now we have that each edge is contained in exactly
( _q_ [2] + _q_ ) _q_ = _q_ [3] + _q_ [2] distinct 4 _−_ cycles.



**Remark** **2.12.** _Theorem_ _1.3_ _gives_ _the_ _lower_ _bound_


_n_ 2( _q_ [2] + _q_ + 1 _,_ 4 _, q_ [3] + _q_ [2] ) _≥_ 4 _q_ [2] + 2 _q_ + 2 _._


_This_ _is_ _much_ _lower_ _than_ _the_ _orders_ _of_ _the_ _previously_ _constructed_ _graphs._ _In_ _the_ _next_ _section,_ _we_
_prove_ _that_ _this_ _graph_ _is_ _an_ _extremal_ _bipartite_ _edge-girth_ _regular_ _graph._

### **3 A new lower bound for the order of edge-girth regular graphs** **of even girth**


We recall the most important properties of eigenvalues of adjacency matrices. The proofs of the
following theorems can be found in [3].


**Definition** **3.1.** _The_ _adjacency_ _matrix_ _A_ ( _G_ ) _of_ _a_ _simple_ _graph_ _G_ = ( _V, E_ ) _is_ _defined_ _as_ _follows:_
_it_ _is_ _a_ _symmetric_ _matrix_ _of_ _size_ _|V | × |V |_ _labeled_ _by_ _the_ _vertices_ _of_ _G,_ _and_



_A_ ( _G_ ) _u,v_ =




1 _,_ _if_ ( _u, v_ ) _∈_ _E_ ( _G_ )

0 _,_ _if_ ( _u, v_ ) _̸ ∈_ _E_ ( _G_ )



**Proposition** **3.2.** _If_ _G_ _is_ _a_ _simple_ _graph,_ _then_ _the_ _eigenvalues_ _of_ _its_ _adjacency_ _matrix_ _A_ _satisfies_

- _λi_ = 0 _and_ - _λ_ 2 _i_ [= 2] _[e]_ [(] _[G]_ [)] _[,]_ _[where]_ _[e]_ [(] _[G]_ [)] _[denotes]_ _[the]_ _[number]_ _[of]_ _[edges]_ _[of]_ _[G.]_
_In_ _general,_ _λiℓ_ _counts_ _the_ _number_ _of_ _closed_ _walks_ _of_ _length_ _ℓ._

[�]


Let us now focus on the largest and the smallest eigenvalues denoted by _λ_ 1 and _λn_, respectively.


**Theorem** **3.3.** _(a)_ _We_ _have_ _|λn| ≤_ _λ_ 1 _._
_(b)_ _Let_ _G_ _be_ _a_ _connected_ _graph_ _and_ _assume_ _that_ _−λn_ _=_ _λ_ 1 _._ _Then_ _G_ _is_ _bipartite._
_(c)_ _G_ _is_ _a_ _bipartite_ _graph_ _if_ _and_ _only_ _if_ _its_ _spectrum_ _is_ _symmetric_ _to_ 0 _._


5

**Theorem** **3.4.** _Let_ _G_ _be_ _a_ _k-regular_ _graph._ _Then_ _λ_ 1 = _k_ _and_ _its_ _multiplicity_ _is_ _the_ _number_ _of_
_components._ _Every_ _eigenvector_ _belonging_ _to_ _k_ _is_ _constant_ _on_ _each_ _component._ _In_ _particular,_ _the_
_multiplicity_ _of_ _λ_ 1 _is_ 1 _for_ _connected_ _graphs._


First, we consider the case _g_ = 4. Later on, we generalize it for even girth.


**Theorem** **3.5.** _Let_ _G_ _be_ _an_ _extremal_ _egr_ ( _n, k,_ 4 _, λ_ ) _graph._ _Then_

_n_ = _n_ ( _k,_ 4 _, λ_ ) _≥_ _[k]_ [3] _[ −]_ [2] _[k]_ [2][ + 2] _[k][ −]_ [1 +] _[ λ]_ _._

_λ_ + _k −_ 1


_If_ _G_ _is_ _an_ _extremal_ _bipartite_ _egr_ ( _n, k,_ 4 _, λ_ ) _graph,_ _then_

_n_ = _n_ 2( _k,_ 4 _, λ_ ) _≥_ [2(] _[k]_ [3] _[ −]_ [2] _[k]_ [2][ + 2] _[k][ −]_ [1 +] _[ λ]_ [)] _._

_λ_ + _k −_ 1



_Proof._ By Theorem 3.4, _λ_ 1 = _k_ because _G_ is _k−_ regular. The number of closed walks of length _ℓ_
equals [�] _λ_ _[ℓ]_ _i_ [.] [The] [number] [of] [closed] [walks] [of] [length] [two] [equals] [to] [twice] [the] [number] [of] [edges.] [If]



equals [�] _λi_ [.] [The] [number] [of] [closed] [walks] [of] [length] [two] [equals] [to] [twice] [the] [number] [of] [edges.] [If]

we count the number of incident (point, edge) pairs in two ways, we get 2 _|e_ ( _G_ ) _|_ = _nk._ Now we
have
_n_

      - [2]



_λ_ [2]



_i_ [= 2] _[|][e]_ [(] _[G]_ [)] _[|]_ [ =] _[ nk.]_



_i_ =1



Similarly, we calculate the number of closed walks of length four. We have two cases depending
on whether the closed walk is a circle or not. The number of 4-cycles is _nkλ_, because we can
start at any vertex, every vertex is incident with _k_ edges and every edge is contained in exactly
_λ_ distinct 4 _−_ cycles. If a closed walk of length four does not contain cycles, then its undirected
edges form a tree with two edges. Choose any vertex for the first point of the closed walk. We
have _k_ possible choices for the second vertex. If the third vertex is the first one, then we again
have _k_ possible choices for the fourth vertex. If the first and third vertices are different, then
the fourth vertex must be the same as the second one, thus the number of closed walks of length
four
_n_

    - [4] [2]




[4] _i_ [=] _[ nkλ]_ [ +] _[ nk]_ [2][ +] _[ nk]_ [(] _[k][ −]_ [1) =] _[ nk]_ [(] _[λ]_ [ + 2] _[k][ −]_ [1)] _[.]_



_λ_ [4]



_i_ =1


_G_ is _k−_ regular therefore _λ_ 1 = _k_ . Now we have the following equalities:



_n_



_i_ =2



_λ_ [2] _i_ [=] _[ nk][ −]_ _[k]_ [2] _[,]_



_n_



_i_ =2



_λ_ [4] _i_ [=] _[ nk]_ [(] _[λ]_ [ + 2] _[k][ −]_ [1)] _[ −]_ _[k]_ [4] _[.]_



Using the inequality between the arithmetic and quadratic means for the set _{λ_ [2] 2 _[. . . λ]_ _n_ [2] _[}]_ [and]

some equivalent operations, we get the first inequality:




- _n_
_i_ =2 _[λ]_ _i_ [4]

_n −_ 1 _[,]_




- - _n_
_i_ =2 _[λ]_ _i_ [2]

_n −_ 1



2

_≤_




- _nk −_ _k_ 2

_n −_ 1



�2
_≤_ _[nk]_ [(] _[λ]_ [ + 2] _[k][ −]_ [1)] _[ −]_ _[k]_ [4] _,_

_n −_ 1



( _nk −_ _k_ [2] ) [2] _≤_ ( _n −_ 1)( _nk_ ( _λ_ + 2 _k −_ 1) _−_ _k_ [4] ) _,_


_n_ [2] _k −_ 2 _k_ [2] _n_ + _k_ [3] _≤_ _n_ [2] ( _λ_ + 2 _k −_ 1) _−_ _n_ ( _λ_ + 2 _k −_ 1) _−_ _nk_ [3] + _k_ [3] _,_


_n_ ( _k_ [3] _−_ 2 _k_ [2] + 2 _k −_ 1 + _λ_ ) _≤_ _n_ [2] ( _λ_ + _k −_ 1) _,_


6

_k_ [3] _−_ 2 _k_ [2] + 2 _k −_ 1 + _λ_

_≤_ _n._
_λ_ + _k −_ 1

If _G_ is _k−_ regular and bipartite, then _λ_ 1 = _k_ = _−λn_, hence we have the following equalities:



_n−_ 1



_i_ =2



_λ_ [2] _i_ [=] _[ nk][ −]_ [2] _[k]_ [2] _[,]_




[2] _i_ [=] _[ nk][ −]_ [2] _[k]_ [2] _[,]_



_n−_ 1



_i_ =2



_λ_ [4] _i_ [=] _[ nk]_ [(] _[λ]_ [ + 2] _[k][ −]_ [1)] _[ −]_ [2] _[k]_ [4] _[.]_



In the same way, using the inequality between the arithmetic and quadratic means for the set
_{λ_ [2] 2 _[. . . λ]_ _n_ [2] _−_ 1 _[}]_ [and] [some] [equivalent] [operations,] [we] [get] [the] [second] [inequality:]



In the same way, using the inequality between the arithmetic and quadratic means for the set
_{λ_ [2] 2 _[. . . λ]_ _n_ [2] _−_ 1 _[}]_ [and] [some] [equivalent] [operations,] [we] [get] [the] [second] [inequality:]


2( _k_ [3] _−_ 2 _k_ [2] + 2 _k −_ 1 + _λ_ )
_≤_ _n._
_λ_ + _k −_ 1


**Corollary** **3.6.** _The_ _complete_ _bipartite_ _graph_ _Kk,k_ _is_ _an_ _extremal_ _bipartite_ _egr_ (2 _k, k,_ 4 _,_ ( _k −_ 1) [2] )
_graph._


_Proof._ The only property we have to check is that _Kk,k_ extremal. Theorem 3.5 gives the lower
bound



_n_ 2( _k,_ 4 _,_ ( _k −_ 1) [2] ) _≥_ 2 _[k]_ [3] _[ −]_ [2] _[k]_ [2][ + 2] _[k][ −]_ [1 + (] _[k][ −]_ [1)][2]




_[k]_ [2][ + 2] _[k][ −]_ [1 + (] _[k][ −]_ [1)][2]

= 2 _[k]_ [3] _[ −]_ _[k]_ [2]
( _k −_ 1) [2] + _k −_ 1 _k_ [2] _−_ _k_



_k_ [2] _−_ _k_ [= 2] _[k.]_



**Theorem** **3.7.** _The_ _graph_ _constructed_ _in_ _Theorem_ _2.11_ _is_ _an_ _extremal_ _bipartite_
_egr_ (2( _q_ [3] + _q_ [2] + _q_ + 1) _, q_ [2] + _q_ + 1 _,_ 4 _, q_ [3] + _q_ [2] ) _graph._


_Proof._ The previous inequality gives a lower bound for _n_ 2( _q_ [2] + _q_ + 1 _,_ 4 _, q_ [3] + _q_ [2] ) and it is exactly
2( _q_ [3] + _q_ [2] + _q_ + 1) _._


**Theorem** **3.8.** _áIf_ _a_ _bipartite_ _egr_ ( _n, k,_ 4 _, λ_ ) _graph_ _satisfies_ _the_ _inequality_ _of_ _Theorem_ _3.5_ _with_
_equality,_ _then_ _its_ _spectrum_ _is_




~~�~~ _nk −_ 2 _k_ [2]

_n −_ 2






 _[.]_









~~�~~ _nk −_ 2 _k_ [2]



~~(~~ _[n][−]_ 2 [2] [)]

;



~~(~~ _[n][−]_ 2 [2] [)]

; _k_ [(1)]



 _[−][k]_ [(1)][;] _[ −]_



_n −_ 2



_Proof._ The proof of Theorem 3.5 is based on the inequality between the arithmetic and quadratic
means. Thus equality holds if and only if _λ_ [2] 2 [=] _[ . . .]_ [ =] _[ λ]_ _n_ [2] _−_ 1 [.] [We] [know] [the] [sum] [of] [these] [numbers:]



_n−_ 1



_i_ =2



_λ_ [2] _i_ [=] _[ nk][ −]_ [2] _[k]_ [2] _[.]_



_λ_ [2]



Hence



( _n −_ 2) _λ_ [2] 2 [=] _[ nk][ −]_ [2] _[k]_ [2] _[,]_




[2] 2 [=] _[nk][ −]_ [2] _[k]_ [2]



_λ_ [2]



_._
_n −_ 2



The spectrum of a bipartite graph is symmetric to 0, therefore if _G_ is an extremal bipartite
_egr_ ( _n, k,_ 4 _, λ_ ) graph and its order satisfies the inequality in Theorem 3.5, then the spectrum of
_G_ is
 ~~�~~ ~~(~~ _[n][−]_ 2 [2] [)] ~~�~~ ~~(~~ _[n][−]_ 2 [2] [)] 
 _nk −_ 2 _k_ [2] _nk −_ 2 _k_ [2] 




~~�~~ _nk −_ 2 _k_ [2]



_n −_ 2








 _[.]_




~~�~~ _nk −_ 2 _k_ [2]



~~(~~ _[n][−]_ [2]




[2]

2 [)]
;



~~(~~ _[n][−]_ [2]




[2]

2 [)]
; _k_ [(1)]



 _[−][k]_ [(1)][;] _[ −]_



_n −_ 2



7

**Corollary** **3.9.** _The_ _spectrum_ _of_ _the_ _graph_ _constructed_ _in_ _Theorem_ _2.11_ _is_


      
_−_ ( _q_ [2] + _q_ + 1) [(1)] ; _−q_ [(] _[q]_ [3][+] _[q]_ [2][+] _[q]_ [)] ; _q_ [(] _[q]_ [3][+] _[q]_ [2][+] _[q]_ [)] ; ( _q_ [2] + _q_ + 1) [(1)][�]



_._



**Remark** **3.10.** _This_ _corollary_ _also_ _shows_ _the_ _strength_ _of_ _the_ _inequality:_ _if_ _the_ _spectrum_ _of_ _a_
_bipartite_ _edge-girth-regular_ _graph_ _of_ _girth_ 4 _consists_ _of_ _four_ _distinct_ _eigenvalues,_ _then_ _the_ _graph_
_is_ _an_ _extremal_ _bipartite_ _edge-girth-regular_ _graph._


Theorem 3.5 can be generalized for higher even girths, however, the results and the formulas
are less elegant.


**Definition** **3.11.** _Let_ _G_ _be_ _an_ _egr_ ( _n, k, g, λ_ ) _graph._ _Let_ _c_ ( _ℓ, k_ ) _denote_ _the_ _number_ _of_ _closed_ _walks_
_of_ _length_ _ℓ_ _starting_ _of_ _a_ _vertex_ _v_ _that_ _do_ _not_ _contain_ _circles._


**Proposition** **3.12.** _Let_ _ℓ_ = 2 _s_ _be_ _an_ _even_ _number._ _If_ _ℓ_ _≤_ _g_ + 1 _,_ _then_ _c_ ( _ℓ, k_ ) _is_ _a_ _polynomial_ _of_
_k_ _of_ _degree_ _[ℓ]_ _[its]_ _[value]_ _[does]_ _[not]_ _[depend]_ _[on]_ _[the]_ _[choice]_ _[of]_ _[the]_ _[vertex]_ _[v][.]_ _[In]_ _[this]_ _[case]_ _[the]_ _[main]_

2 _[and]_
_coefficient_ _of_ _c_ (2 _s, k_ ) _is_ _the_ _s-th_ _Catalan_ _number_




- 2 _s_

_s_ + 1




_._



_Cs_ =



�2 _s_ 
_−_

_s_



_Moreover,_



_Csk_ ( _k −_ 1) _[s][−]_ [1] _≤_ _c_ (2 _s, k_ ) _≤_ _Csk_ _[s]_ _._



_Proof._ If we consider the fact that at each step, we either increase the distance from _v_ by one or
decrease it by one, then we get that in such a closed walk, we increased this distance _s−_ times.
If we decrease the distance, then the walk goes through the previous edge. If we increase the
distance, we have _k_ possible choices when we are at the starting vertex, and _k_ _−_ 1 possible choices
otherwise. If the main coefficient is _C_, then we proved that _c_ (2 _s, k_ ) is indeed a polynomial of _k_
of degree _s_ and

_Ck_ ( _k −_ 1) _[s][−]_ [1] _≤_ _c_ (2 _s, k_ ) _≤_ _Ck_ _[s]_ _._


Now, we only need to show that the main coefficient is the _s−_ th Catalan number. We prove it
with a combinatorial interpretation of the Catalan numbers. It is a well-known folklore result
that _Cs_ is the number of monotonic lattice paths along the edges of a grid with _s × s_ square
cells, which do not pass above the diagonal. A monotonic path starts in the lower left corner,
finishes in the upper right corner, and consists entirely of edges pointing rightwards or upwards.
Counting such paths is equivalent to counting the type of closed walks of length 2 _s_ : increasing
the distance stands for "move right" and decreasing the distance stands for "move up".


**Remark** **3.13.** _We_ _present_ _the_ _list_ _of_ _the_ _first_ _few_ _c_ _polynomials:_


_c_ (2 _, k_ ) = _k,_

_c_ (4 _, k_ ) =2 _k_ [2] _−_ _k,_

_c_ (6 _, k_ ) =5 _k_ [3] _−_ 6 _k_ [2] + 2 _k,_

_c_ (8 _, k_ ) =14 _k_ [4] _−_ 28 _k_ [3] + 20 _k_ [2] _−_ 5 _k._


Now, we ready to prove the main result of our paper.


**Theorem** **3.14.** _Let_ _G_ _be_ _an_ _egr_ ( _n, k, g, λ_ ) _graph,_ _where_ _g_ _is_ _even._
_If_ _g_ _≡_ 0 _(mod_ 4 _),_ _then_




_[−]_ [2] _[c]_ [(] _[g]_
_n_ ( _k, g, λ_ ) _≥_ _[c]_ [(] _[g, k]_ [) +] _[ kλ]_ [ +] _[ k][g]_ 2



_,_

_[g]_

2 _[, k]_ [) +] _[ kλ]_



_c_ ( _g, k_ ) _−_ _c_ [2] ( _[g]_



_g_

_[g]_ 2

2 _[, k]_ [)] _[k]_



8

_[−]_ [2] _[c]_ [(] _[g]_
_n_ 2( _k, g, λ_ ) _≥_ 2 _[c]_ [(] _[g, k]_ [) +] _[ kλ]_ [ +] _[ k][g][g]_ 2



_._

_[g]_

2 _[, k]_ [) +] _[ kλ]_



_c_ ( _g, k_ ) _−_ _c_ [2] ( _[g]_



_g_

_[g]_ 2

2 _[, k]_ [)] _[k]_



_If_ _g_ _≡_ 2 _(mod_ 4 _),_ _then_



_n_ ( _k, g, λ_ ) _≥_ _[c]_ [(] _[g, k]_ [) +] _[ kλ]_ [ +] _[ k][g]_ _,_

_c_ ( _g, k_ ) + _kλ_



2 _k_ _[g]_
_n_ 2( _k, g, λ_ ) _≥_

_c_ ( _g, k_ ) + _kλ_ _[.]_



_Proof._ _G_ is _k−_ regular therefore _λ_ 1 = _k_ . If _G_ is bipartite, then _λn_ = _−k_ . Let _g_ = 2 _s_ . Similarly
to the case of girth four, we use the inequality between the arithmetic and quadratic means for
the set _{λ_ _[s]_ _[. . . λ][s]_ _[}]_ [:]




_[s]_ 2 _[. . . λ]_ _n_ _[s]_ _[}]_ [:]

 - _nc_ ( _s, k_ ) _−_ _ks_



�2
=



_n_
_i_ =2 _[λ]_ _i_ [2] _[s]_

= _[nc]_ [(2] _[s, k]_ [) +] _[ nkλ][ −]_ _[k]_ [2] _[s]_
_n −_ 1 _n −_ 1




- - _n_
_i_ =2 _[λ]_ _i_ _[s]_

_n −_ 1



�2
_≤_




- _n_
_i_ =2 _[λ]_ _i_ [2] _[s]_



_._
_n −_ 1



_n −_ 1



First, if _s_ is even, then we have the following inequality


( _nc_ ( _s, k_ ) _−_ _k_ _[s]_ ) [2] _≤_ ( _n −_ 1)( _nc_ (2 _s, k_ ) + _nkλ −_ _k_ [2] _[s]_ ) _._


After some calculations, we can give a lower bound for the order of the graph:


_n_ [2] _c_ [2] ( _s, k_ ) _−_ 2 _nc_ ( _s, k_ ) _k_ _[s]_ + _k_ [2] _[s]_ _≤_ _n_ [2] ( _c_ (2 _s, k_ ) + _kλ_ ) _−_ _n_ ( _c_ (2 _s, k_ ) + _kλ_ + _k_ [2] _[s]_ ) + _k_ [2] _[s]_ _,_


_n_ ( _c_ (2 _s, k_ ) + _kλ_ + _k_ [2] _[s]_ _−_ 2 _c_ ( _s, k_ ) _k_ _[s]_ ) _≤_ _n_ [2] ( _c_ (2 _s, k_ ) + _kλ −_ _c_ [2] ( _s, k_ )) _,_

_c_ (2 _s, k_ ) + _kλ_ + _k_ [2] _[s]_ _−_ 2 _c_ ( _s, k_ ) _k_ _[s]_

_≤_ _n_ ( _k, g, λ_ ) _._
_c_ (2 _s, k_ ) + _kλ −_ _c_ [2] ( _s, k_ )



If _s_ is odd we can get the same result but we also know that in this case _c_ ( _s, k_ ) = _c_ ( _[g]_



If _s_ is odd we can get the same result but we also know that in this case _c_ ( _s, k_ ) = _c_ (

2 [) = 0][.]
Let _G_ be a bipartite edge-girth regular graph of girth 2 _s_ . Then we apply the inequality between
the arithmetic and quadratic means for the set _{λ_ _[s]_ _[. . . λ][s]_ _[}]_ [:]



and quadratic means for the set _{λ_ _[s]_ 2 _[. . . λ]_ _n_ _[s]_ _−_ 1 _[}]_ [:]

- _nc_ ( _s, k_ ) _−_ _ks −_ ( _−k_ ) _s_ �2 - - _n−_ 1 _[λ][s]_ �2 - _n−_ 2 _[λ]_ [2]



_n_ 2
_i_ =2 _[λ]_ _i_ [2] _[s]_

= _[nc]_ [(2] _[s, k]_ [) +] _[ nkλ][ −]_ [2] _[k]_ [2] _[s]_
_n −_ 2 _n −_ 2



_._
_n −_ 2




- - _n−_ 1
_i_ =2 _[λ]_ _i_ _[s]_



_i_ =2 _i_

_n −_ 2



�2
_≤_




- _n−_ 2
_i_ =2 _[λ]_ _i_ [2] _[s]_



_n −_ 2



�2
=



Begin with the case when _s_ is even, then we have the following inequality


( _nc_ ( _s, k_ ) _−_ 2 _k_ _[s]_ ) [2] _≤_ ( _n −_ 2)( _nc_ (2 _s, k_ ) + _nkλ −_ 2 _k_ [2] _[s]_ )


With elementary calculations we get a lower bound for _n_ 2( _k,_ 2 _s, λ_ ):

_n_ [2] _c_ [2] ( _s, k_ ) _−_ 4 _nc_ ( _s, k_ ) _k_ _[s]_ + 4 _k_ [2] _[s]_ _≤_ _n_ [2] ( _c_ (2 _s, k_ ) + _kλ_ ) _−_ 2 _n_ ( _c_ (2 _s, k_ ) + _kλ_ + _k_ [2] _[s]_ ) + 4 _k_ [2] _[s]_ _,_


2 _n_ ( _c_ (2 _s, k_ ) + _kλ_ + _k_ [2] _[s]_ _−_ 2 _c_ ( _s, k_ ) _k_ _[s]_ ) _≤_ _n_ [2] ( _c_ (2 _s, k_ ) _−_ _c_ [2] ( _s, k_ ) + _kλ_ ) _,_

2 _[c]_ [(2] _[s, k]_ [) +] _[ kλ]_ [ +] _[ k]_ [2] _[s][ −]_ [2] _[c]_ [(] _[s, k]_ [)] _[k][s]_ _≤_ _n_ 2( _k, g, λ_ ) _._

_c_ (2 _s, k_ ) _−_ _c_ [2] ( _s, k_ ) + _kλ_

If _s_ is odd, then _c_ ( _s, k_ ) = 0 and ( _−k_ ) _[s]_ = _−k_ _[s]_, hence left-hand side of the inequality is 0. This
means that

0 _≤_ _n_ ( _c_ (2 _s, k_ ) + _kλ_ ) _−_ 2 _k_ [2] _[s]_ _,_

2 _k_ [2] _[s]_

_c_ (2 _s, k_ ) + _kλ_ _[≤]_ _[n]_ [2][(] _[k, g, λ]_ [)] _[.]_



**Remark** **3.15.** _Recall that Theorem 1.3 gives a_ Θ




- _k_ [[] _[g]_ 2 []] _[−]_ [1][�] _lower bound for the order of extremal_



_egr_ ( _n, k, g, λ_ ) _graphs._ _The_ _previous_ _inequalities_ _gives_ _O_ - _k_ [[] _[g]_ 2 []] _[−]_ [1][�] _lower_ _bounds_ _for_ _the_ _order_ _of_


_extremal_ _egr_ ( _n, k, g, λ_ ) _graphs_ _of_ _even_ _girth._
_On_ _the_ _other_ _hand,_ _if_ _λ_ = _o_ ( _k_ _g_ 2 _[−]_ [1] ) _,_ _then_ _the_ _inequalities_ _give_ Θ - _k_ [[] _[g]_ 2 []][�] _lower_ _bounds._ _It_ _means_




- _k_ [[] _[g]_ 2



_egr_ ( _n, k, g, λ_ ) _graphs._ _The_ _previous_ _inequalities_ _gives_ _O_



_On_ _the_ _other_ _hand,_ _if_ _λ_ = _o_ ( _k_ _g_ 2 _[−]_ [1] ) _,_ _then_ _the_ _inequalities_ _give_ Θ - _k_ [[] _[g]_ 2 []][�] _lower_ _bounds._ _It_ _means_


_that_ _if_ _λ_ _is_ _small,_ _then_ _we_ _have_ _a_ _lower_ _bound_ _for_ _the_ _order_ _of_ _extremal_ _edge-girth-regular_ _graphs_
_of_ _even_ _girth_ _that_ _is_ _around_ _k−times_ _larger_ _than_ _the_ _previously_ _known_ _lower_ _bound._



_g_ 2 _[−]_ [1] ) _,_ _then_ _the_ _inequalities_ _give_ Θ - _k_ [[] _[g]_ 2



9

### **4 A useful lemma and an inequality for edge-girth-regular graphs** **of odd girth**

We conclude our paper with an upper bound for the number of ( _g_ + 1) _−_ cycles through a certain
vertex of an _egr_ ( _n, k, g, λ_ ) graph of odd girth and a corollary of this result.
With another application of the Cauchy-Schwarcz inequality, we can give a new lower bound of
the order of edge-girth regular graphs of odd girth. First, we need to prove the following lemma.



**Lemma** **4.1.** _Let_ _G_ _be_ _an_ _egr_ ( _n, k, g, λ_ ) _graph,_ _where_ _g_ = 2 _h_ + 1 _is_ _an_ _odd_ _number._ _Then_ _every_

               - _k_               - [�] _λ_               
_vertex_ _is_ _contained_ _in_ _at_ _most_ ( _k −_ 1) _[h]_ _−_ _distinct_ ( _g_ + 1) _−cycles._




- _k_ - [�] _λ_
( _k −_ 1) _[h]_ _−_
2 _k−_ 1




_distinct_ ( _g_ + 1) _−cycles._



_Proof._ Choose an arbitrary vertex _v_ and define the sets _Di_ ( _v_ ) of vertices as follows: _u_ _∈_ _Di_ ( _v_ )
if the length of the shortest _uv−_ path is _i_ .
First, count the number of edges in _Dh_ ( _v_ ). Suppose that there is an edge _ab_ _∈_ _E_ in _Dh_ ( _v_ ).
Then _ab_, and the unique _h−_ paths _av_ and _bv_ form a _g−_ cycle. Since _G_ has girth _g_, this is a
bijection between the edges in _Dh_ ( _v_ ) and the _g−_ cycles through _v_ . So it is enough to count the
number of _g−_ cycles _v_ . The graph is _k−_ regular, hence _v_ lies on exactly _k_ edges and every edge
is contained in exactly _λ_ distinct _g−_ cycles, but in this way, every _g−_ cycle through _v_ is counted
twice. Therefore the number of _g−_ cycles through _v_ is _[kλ]_ [hence] [the] [number] [of] [edges] [in] _[D][h]_ [(] _[v]_ [)]

2 [,]
is _[kλ]_

2 _[.]_
Now count the number of edges between _Dh_ ( _v_ ) and _Dh_ +1( _v_ ). There are _k_ ( _k −_ 1) _[h][−]_ [1] vertices in
_Dh_ ( _v_ ). These vertices have _k_ [2] ( _k −_ 1) _[h][−]_ [1] edges but every edge in _Dh_ ( _v_ ) is counted twice. The
number of edges between _Dh−_ 1( _v_ ) and _Dh_ ( _v_ ) is _k_ ( _k −_ 1) _[h][−]_ [1], the number of edges in _Dh_ ( _v_ ) is



_kλ_ [hence] [the] [number] [of] [edges] [between] _[D][h]_ [(] _[v]_ [)] [and] _[D][h]_ [+1][(] _[v]_ [)] [is]

2 [,]




              
_k_ [2] ( _k −_ 1) _[h][−]_ [1] _−_ _k_ ( _k −_ 1) _[h][−]_ [1] _−_ 2 _[kλ]_ ( _k −_ 1) _[h]_ _−_ _λ_

2 [=] _[ k]_




_._



There are two types of ( _g_ + 1) _−_ cycles through _v_ : the ones that reach _Dh_ +1( _v_ ) with two
( _h_ + 1) _−_ paths at the same vertex, and the ones that join two _h−_ paths in _Dh_ ( _v_ ) with a 2 _−_ path.
We give upper bounds for the number of ( _g_ + 1) _−_ cycles through _v._

If a vertex _w_ _∈_ _Dh_ +1( _v_ ) has _m_ neighbours in _Dh_ ( _v_ ), then _v_ and _w_ can be with two distinct
( _h_ +1) _−_ paths - _m_ - different ways, therefore the number of ( _g_ +1) _−_ cycles through _v_ and _w_ is - _m_ �.



( _h_ +1) _−_ paths - _m_ - different ways, therefore the number of ( _g_ +1) _−_ cycles through _v_ and _w_ is - _m_ �.

2 2

Thus there is a quadratic increase in the number of ( _g_ + 1) _−_ cycles through _v_ but _m ≤_ _k_ because
the graph is _k−_ regular. If we would like to maximize the number of _g_ + 1 _−_ cycles through _v_ that
reaches _Dh_ +1( _v_ ), we have to choose some vertices in _Dh_ +1( _v_ ) that cover all the edges between
_Dh_ ( _v_ ) and _Dh_ +1( _v_ ) and have no other edges. Since the number of edges between _Dh_ ( _v_ ) and
_Dh_ +1( _v_ ) is _k_ �( _k −_ 1) _[h]_ _−_ _λ_ �, the number of ( _g_ + 1) _−_ cycles through _v_ that reach _Dh_ +1( _v_ ) is at




- _m_ - different ways, therefore the number of ( _g_ +1) _−_ cycles through _v_ and _w_ is
2



�( _k −_ 1) _[h]_ _−_ _λ_



_Dh_ +1( _v_ ) is _k_ �( _k −_ 1) _[h]_ _−_ _λ_ �, the number of ( _g_ + 1) _−_ cycles through _v_ that reach _Dh_ +1( _v_ ) is at

most




- _k_ 
=

2




_._




- _k_ ��

( _k −_ 1) _[h]_ _−_ _λ_

2



_k_



�( _k −_ 1) _[h]_ _−_ _λ_







_k_



Similarly, if a vertex _w_ _[′]_ _∈_ _Dh_ ( _v_ ) has _m_ neighbours in _Dh_ ( _v_ ), then _v_ and _w_ _[′]_ can be connected
with two ( _h_ + 1) _−_ paths in - _m_ - different ways. Therefore the number of ( _g_ + 1) _−_ cycles through



with two ( _h_ + 1) _−_ paths in - _m_ - different ways. Therefore the number of ( _g_ + 1) _−_ cycles through

2
_v_ and _w_ _[′]_ is - _m_ - _._ Take the graph induced by the vertices of _Dh_ ( _v_ ) _._ Every degree is at most _k −_ 1



_v_ and _w_ _[′]_ is - _m_ 2 - _._ Take the graph induced by the vertices of _Dh_ ( _v_ ) _._ Every degree is at most _k −_ 1

and the number of edges is _[kλ]_ [.] [Denote] [the] [set] [of] [degrees] [with] _[{][d]_ [1] _[, d]_ [2] _[, . . ., d]_ _[h][}][.]_ [Now] [we]



and the number of edges is [Denote] [the] [set] [of] [degrees] [with] _[{][d]_ [1] _[, d]_ [2] _[, . . ., d][k]_ [(] _[k][−]_ [1)] _[h][}][.]_ [Now] [we]

2 [.]
give an upper bound for



_k_ ( _k−_ 1) _[h]_



_i_ =1




_[−]_ _[d][i]_

= [1]
2 2




- _di_ 
=

2



_k_ ( _k−_ 1) _[h]_



_i_ =1



_d_ [2]



2




[2] _i_ _[−]_ _[d][i]_



2 _[.]_



_k_ ( _k−_ 1) _[h]_



_i_ =1



_d_ [2]




[2] _i_ _[−]_ _[λ]_



To do that we need to maximize the sum of squares such that the sum of degrees is constant,
and 0 _≤_ _di_ _≤_ _k −_ 1 for any 1 _≤_ _i ≤_ _k_ ( _k −_ 1) _[h]_ _._ Since _x_ [2] + _y_ [2] _≤_ ( _x_ + 1) [2] + ( _y −_ 1) [2] for any _x ≤_ _y_


10

real numbers, we obtain an upper bound if we set as many _di_ to _k −_ 1 as possible while the rest
is 0. Hence



_k_ ( _k−_ 1) _[h]_

 


_kλ_

_d_ [2] _i_ _[≤]_ [=] _[ λk]_ [(] _[k][ −]_ [1)] _[.]_

_k −_ 1 [(] _[k][ −]_ [1)][2]



_i_ =1



Therefore



_k_ ( _k−_ 1) _[h]_



_i_ =1




- 1
1 _−_
_k −_ 1




_._




- _di_
2




_≤_ _[λk]_ [(] _[k][ −]_ [1)]




  - _k_
2 [=] 2




_[k][ −]_ [1)]

_−_ _[λk]_
2 2




_λ_



We gave upper bounds for each type of ( _g_ + 1) _−_ cycles through a certain vertex and now we add
them to prove the lemma:




- _k_

2



��
( _k −_ 1) _[h]_ _−_ _λ_




- 1
1 _−_
_k −_ 1




=




- _k_ �� _λ_

( _k −_ 1) _[h]_ _−_

2 _k −_ 1




_._




+




- _k_ 
_λ_

2



**Remark** **4.2.** _The_ _upper_ _bound_ _of_ _the_ _previous_ _lemma_ _is_ _sharp_ _for_ _the_ _Petersen_ _and_ _Hoffmann-_
_Singleton_ _graphs._


And now we conclude our paper with an application of Lemma 4.1.


**Proposition** **4.3.** _Let_ _G_ _be_ _an_ _egr_ ( _n, k, g, λ_ ) _graph_ _of_ _odd_ _girth._ _Then_



_k_ _[g]_ [+1] _c_ ( _g −_ 1 _, k_ ) + _k_ _[g][−]_ [1][ �] _c_ ( _g_ + 1 _, k_ ) + _k_ ( _k −_ 1)



_g_ +1

2 _−_ _λk_



_g_ +1





_−_ 2 _k_ _[g]_ [+1] _λ_



_n_ ( _k, g, λ_ ) _≥_



_._


_−_ _k_ [2] _λ_ [2]



_c_ ( _g −_ 1 _, k_ )




_c_ ( _g_ + 1 _, k_ ) + _k_ ( _k −_ 1)



_g_ +1

2 _−_ _λk_



_g_ +1



_Proof._ Let _k_ = _λ_ 1 _≥_ _. . . ≥_ _λn_ be the eigenvalues of the adjacency matrix of _G_ . Then



_n_



_i_ =1



_λ_ _[g]_ _i_ _[−]_ [1] = _nc_ ( _g −_ 1 _, k_ ) _,_



_n_



_i_ =1



_λ_ _[g]_ _i_ [=] _[ nkλ,]_



_n_



_i_ =1



_λ_ _[g]_ _i_ [+1] = _nc_ ( _g_ + 1 _, k_ ) +



_λ_ _[g]_ [+1]






_v∈G_



(the number of directed (g+1)-cycles containing v) _._



Using the fact the the largest eigenvalue is _k_ and the upper bound for the number of ( _g_ +1) _−_ cycles,
we get



_n_




_λi_ _[g][−]_ [1] = _nc_ ( _g −_ 1 _, k_ ) _−_ _k_ _[g][−]_ [1] _,_



_i_ =2



_n_



_i_ =2



_λ_ _[g]_ _i_ [=] _[ nkλ][ −]_ _[k][g][,]_



_n_



_i_ =2



�� _λ_ ( _k −_ 1) _[h]_ _−_ _−_ _k_ _[g]_ [+1] _._
_k −_ 1



_λ_ _[g]_ _i_ [+1] = _nc_ ( _g_ + 1 _, k_ ) + 2 _n_



_λ_ _[g]_ [+1]




- _k_

2



Let _g_ = 2 _h_ + 1 _._ Then the Cauchy-Schwarz inequality gives




- _n_

 

_i_ =2



_λ_ _[h]_




_[h]_ _i_ _[λ]_ _i_ _[h]_ [+1]




- _n_

 

_i_ =2



_λ_ [2] _i_ _[h]_



_λ_ [2] _[h]_




- _n_

 

_i_ =2



�� _n_

 

_i_ =2


11



�� _n_

 

_i_ =2







_λ_ _[g]_ _i_ [+1]



_._



_λ_ _[g]_ _i_



�2
=



�2
_≤_



_i_




  
_λ_ [2] _i_ _[h]_ [+2]



=




- _n_

 

_i_ =2



_λ_ _[g]_ _i_ _[−]_ [1]



_λ_ _[g][−]_ [1]

Now we can give an upper bound for the right hand side and we get the following inequality:



_nc_ ( _g_ + 1 _, k_ ) + 2 _n_



�� _λ_
( _k −_ 1) _[h]_ _−_
_k −_ 1





_−_ _k_ _[g]_ [+1]




_._



( _nkλ −_ _k_ _[g]_ ) [2] _≤_




- _nc_ ( _g −_ 1 _, k_ ) _−_ _k_ _[g][−]_ [1][��]




- _k_

2



We have a quadratic inequality in _n_ . After simplifying the inequality we get the lower bound for
the order of _G_ :



_k_ _[g]_ [+1] _c_ ( _g −_ 1 _, k_ ) + _k_ _[g][−]_ [1][ �]





_−_ 2 _k_ _[g]_ [+1] _λ_



_c_ ( _g_ + 1 _, k_ ) + _k_ ( _k −_ 1)



_g_ +1

2 _−_ _λk_



_n_ ( _k, g, λ_ ) _≥_



_g_ +1

2 _−_ _λk_



_._


_−_ _k_ [2] _λ_ [2]



_c_ ( _g −_ 1 _, k_ )




_c_ ( _g_ + 1 _, k_ ) + _k_ ( _k −_ 1)



**Corollary** **4.4.** _The_ _Petersen_ _graph_ _is_ _an_ _extremal_ _egr_ (10 _,_ 3 _,_ 5 _,_ 4) _graph._


_Proof._ The theorem states that


3 _k_ [6] + _k_ [5] _−_ 3 _k_ [4] + _k_ [3] _−_ 2 _k_ [4] _λ −_ _k_ [3] _λ_
_n_ ( _k,_ 5 _, λ_ ) _≥_
2 _k_ [4] + 3 _k_ [3] _−_ 8 _k_ [2] + 5 _k −_ 1 _−_ _λ_ [2] _−_ 2 _kλ_ + _λ_ _[.]_


Hence _n_ (3 _,_ 5 _,_ 4) _≥_ 9 _._ 78 so the order of the Petersen graph is extremal.


**Remark** **4.5.** _Unfortunately,_ _the_ _lower_ _bound_ _presented_ _in_ _Proposition_ _4.3_ _is_ _weaker_ _than_ _the_
_lower_ _bound_ _in_ _Theorem_ _1.3._ _However,_ _the_ _inequality_ _in_ _Lemma_ _4.1_ _may_ _be_ _useful_ _for_ _further_
_improvements_ _for_ _the_ _lower_ _bound_ _of_ _the_ _order_ _of_ _edge-girth-regular_ _graphs_ _of_ _odd_ _girth._


12

### **References**


[1] G. Araujo-Pardo, D. Leemans, _Edge-girth-regular_ _graphs_ _arising_ _from_ _biaffine_ _planes_ _and_

_Suzuki_ _groups_, Discrete Mathematics, Volume 345, Issue 10, (2022).


[2] N. Biggs. _Algebraic_ _graph_ _theory_ . Cambridge University Press, Cambridge, second edition,

(1993). Discrete Math. **338** (2015), 2562-2571.


[3] A. E. Brouwer, W. H. Haemers, _Spectra_ _of_ _Graphs_ . (Universitext). Springer Verlag., (2012)


[4] A. A. Bruen, J. W. P. Hirschfeld: _Intersections_ _in_ _Projective_ _Space_ _II:_ _Pencils_ _of_ _Quadrics_,

Europ. J. Combiatorics (1988), 255-270.


[5] A. Z. Drglin, S. Filipovski, R. Jajcay, and T. Raiman, Extremal Edge-Girth-Regular Graphs,

Graphs and Combin. **37** (2021), 2139–2154.


[6] R. Jajcay, Gy. Kiss, Š. Miklavič, _Edge-girth-regular_ _graphs_, European Journal of Combina
torics **72** (2018), 70–82.


[7] Gy. Kiss, Š. Miklavič, T. Szőnyi, _A_ _stability_ _result_ _for_ _girth-regular-graphs_ _with_ _even_ _girth_,

J. Graph Theory. **100** (2022), 163-181.


[8] Gy. Kiss, T. Szőnyi, _Finite_ _geometries_ : Chapman and Hall/CRC (2019).


[9] S. E. Payne, J. A.Thas, _Finite_ _generalized_ _quadrangles_, 2nd ed., EMS Publishing House,

Zürich, (2009).


[10] I. Porupsánszki: _A_ _note_ _on_ _pencils_ _of_ _elliptic_ _quadrics_ _in_ _PG_ (3 _, q_ ), Annales Univ. Sci.

Budapest., Sec. Math. Vol. LXIV. (2021), 45–53.


13

