# **2 New families of edge-girth regular graphs**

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
