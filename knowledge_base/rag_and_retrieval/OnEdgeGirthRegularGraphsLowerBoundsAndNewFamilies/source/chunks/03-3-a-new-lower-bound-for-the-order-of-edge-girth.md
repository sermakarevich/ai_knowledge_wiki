# **3 A new lower bound for the order of edge-girth regular graphs** **of even girth**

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
