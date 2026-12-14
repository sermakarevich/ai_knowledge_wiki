# On edge-girth-regular graphs: lower bounds and new families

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
