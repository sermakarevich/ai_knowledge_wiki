# OPTIMAL RANDOMIZED QUADRATURE FOR WEIGHTED
Source: https://arxiv.org/abs/2201.06709
Kind: pdf
Fetched: 2026-12-14T11:57:31.953292+00:00
Tool: pdfparse
Topic: rag_and_retrieval

OPTIMAL RANDOMIZED QUADRATURE FOR WEIGHTED

SOBOLEV AND BESOV CLASSES WITH THE JACOBI WEIGHT


ON THE BALL


JIANSONG LI AND HEPING WANG


Abstract. We consider the numerical integration

                  


INTd(f ) =



B [d] [f] [(][x][)][w][µ][(][x][)][dx]



for the weighted Sobolev classes BW [r]



p,µ [r] [and the weighted Besov classes][ BB] τ [r]



for the weighted Sobolev classes BWp,µ [and the weighted Besov classes][ BB] τ [(][L][p,µ][)]

in the randomized case setting, where wµ, µ ≥ 0, is the classical Jacobi weight
on the ball B [d], 1 ≤ p ≤∞, r - (d + 2µ)/p, and 0 < τ ≤∞. For the above two
classes, we obtain the orders of the optimal quadrature errors in the randomized case setting are n [−][r/d][−][1][/][2+(1][/p][−][1][/][2)][+] . Compared to the orders n [−][r/d]



of the optimal quadrature errors in the deterministic case setting, randomness
can effectively improve the order of convergence when p > 1.


1. Introduction


Let Fd be a class of continuous functions on Dd, where Dd is a compact subset of
the Euclidean space R [d] with a probability measure ρ. The integral of a continuous
function f : Fd → R denotes by



(1.1) INTd(f ) =



Dd




f (x)dρ(x).



We want to approximate this integral INTd(f ) by (deterministic) algorithms of
the form

An(f ) := ϕn(f (x1), f (x2), . . ., f (xn)),

where xj ∈ Dd can be chosen adaptively and ϕn : R [n] → R is an arbitrary mapping.
Adaption means that the selection of xj may depend on the already computed
values f (x1), f (x2), . . ., f (xj−1). We denoted by A [det] n the class of all algorithms of

this form. If x1, . . ., xn are fixed and ϕn is linear, i.e.,



An(f ) =



n


j=1




λjf (xj ), λj ∈ R, j = 1, . . ., n,



then the algorithm An is called a linear algorithm. Such linear algorithm An is also
called a quadrature formula. We say that a quadrature formula An is positive if
λj - 0, j = 1, . . ., n.


2010 Mathematics Subject Classification. 41A55, 65D30, 65D32.
Key words and phrases. Optimal quadrature error; Weighted Sobolev classes; Weighted Besov
classes; Deterministic case setting; Randomized case setting; Filtered hyperinterpolation.


1

2



The deterministic case error of An on Fd is given by



e [det] (Fd, An) := sup

f ∈Fd



|INTd(f ) − An(f )|,



and the minimal (optimal) deterministic case error on Fd given by



e [det] n [(][F][d][) :=] inf

An∈A [det] n



e [det] (Fd, An).



It was well known (see [3]) that if Fd is convex and balanced, then e [det] n [(][F][d][) can be]

achieved by linear algorithms. Hence e [det] n [(][F][d][) is] [also called the] [optimal quadrature]

error.

Randomized algorithms, called also Monte-Carlo algorithms, are understood as
Σ ⊗B(Fd) measurable functions

(A [ω] ) = (A [ω] (·))ω∈Ω : Ω × Fd → R,


where B(Fd) denotes Borel σ-algebra of Fd, (Ω, Σ, P) is a suitable probability space,
and for any fixed ω ∈ Ω, A [ω] is a deterministic method with cardinality n(f, ω).
The number n(f, ω) may be randomized and adaptively depend on the input, and
the cardinality of (A [ω] ) is then defined by



Card(A [ω] ) := sup

f ∈Fd



Eω n(f, ω) := sup

f ∈Fd







Ω



n(f, ω)dP(ω).



We denote by A [ran]



We denote by An the class of all randomized algorithms with cardinality not

exceeding n.



The randomized case error of (A [ω] ) on Fd is defined by



e [ran] (Fd, (A [ω] )) := sup

f ∈Fd



Eω|INTd(f ) − A [ω] (f )|,



and the minimal (optimal) randomized case error on Fd is defined by



e [ran] n [(][F][d][) :=] inf

(A [ω] )∈A [ran] n



e [ran] (Fd, (A [ω] )).



There are many papers devoted to investigating the integration problem (1.1)
in the deterministic and randomized case settings. Compared to deterministic algorithms, randomized algorithms may speed up the order of convergence in many
cases, especially for integration problem. We recall some known results.

Throughout the paper, the notation an ≍ bn means an ≲ bn and an ≳ bn. Here,
an ≲ bn (an ≳ bn) means that there exists a constant c - 0 independent of n such
that an ≤ cbn (bn ≤ can).

(1) Consider the classical Sobolev class BWp [r][([0][,][ 1]][d][),] [1][ ≤] [p][ ≤∞][,] [r] [∈] [N][,] [defined]

by



BWp [r][([0][,][ 1]][d][) =]



f ∈ Lp([0, 1] [d] )




|α|1≤

�� 


∥D [α] f ∥p ≤ 1



|α|1≤r



and the H¨older class C [k,γ]



d, k ∈ N0, 0 < γ ≤ 1, defined by



�,



Cd [k,γ] :=



�f ∈ C([0, 1]d [d] )



|Dαf (x) − Dαf (y)| ≤ max [|][α][|][1] [=][ k],
�� 1≤i≤d [|][x][i][ −] [y][i][|][γ][,] 
[α]



d

[d] 0 [,] [|][α][|][1] [:=]

i=1

distribution.�



where α ∈ N [d]



αi, and D [α] f is the partial derivative of order α of f in



i=1



the sense of distribution. Bakhvalov in [1] and [2] proved that




[det] n [(][BW][ r]




[det] n [(][C] d [k,γ]



d

∞ [ r] [([0][,][ 1]][d][))][ ≍] [n][−] [r]



d
.



e [det]



d

d [k,γ] ) ≍ n [−] [k][+][γ]



d and e [det]

3


Novak extended the second equivalence result in [24] and [25], and proved that for
1 ≤ p < ∞ and r - d/p,



e [det]




[det] n [(][BW] p [ r]



d

p [ r][([0][,][ 1]][d][))][ ≍] [n][−] [r]



d
.



Meanwhile, Novak considered the randomized case errors of the above two classes
in [24] and [25], and proved that




[ran] n [(][C] d [k,α]



d [α] - [1] 2



e [ran]



d

d [k,α] ) ≍ n [−] [k][+][α]



2
,



and for 1 ≤ p ≤∞ and r - d/p,



2 [)][+],




[ran] n [(][BW] p [ r]



d [r] [−] 2 [1]



2 [1] [+(][ 1] p [−] [1] 2



e [ran]



d

p [ r][([0][,][ 1]][d][))][ ≍] [n][−] [r]



where a+ = max(a, 0).

(2) Consider the anisotropic Sobolev class BWp [r][([0][,][ 1]][d][)][,] [1] [≤] [p] [≤∞][,] [r] [=]

(r1, · · ·, rd) ∈ N [d], defined by



BWp [r][([0][,][ 1]][d][) =]




[r]

p [([0][,][ 1]][d][) =]



f ∈ Lp([0, 1] [d] )




∂ [r][j] f
∂x [r] j [j]
��



��p [≤] [1]



Fang and Ye in [13] obtained for g(r) > d/p,



d


j=1

�� 


�.



e [det]



p [ r][([0][,][ 1]][d][))][ ≍] [n][−][g][(][r][)][,]




[det] n [(][BW] p [ r]



and for g(r) > 1/p,



e [ran]



2

p [ r][([0][,][ 1]][d][))][ ≍] [n][−][g][(][r][)][−] [1]




[ran] n [(][BW] p [ r]



2 [1] [+(][ 1] p [−] 2 [1]



2 [)][+],



d −1

where g(r) = j=1 [r] j [−][1] . For the anisotropic H¨older-Nikolskii classes, Fang

and Ye obtained the similar results in [13].

��     


where g(r) =



d
j=1 [r] j [−][1]

the

��



j



(3) Consider the Sobolev class with bounded mixed derivative BWp [r,][mix] ([0, 1] [d] ), r ∈

N, 1 ≤ p ≤∞, defined by



(3) Consider the Sobolev class with bounded mixed derivative BW [r,][mix]



�,



BWp [r,][mix] ([0, 1] [d] ) =



f ∈ Lp([0, 1] [d] )




|α|∞

��  


∥D [α] f ∥p ≤ 1



|α|∞≤r



where |α|∞ := max



max [The] [authors] [in] [[5,] [14,] [31,] [32]] [obtained] [for] [r] [>] [1][/p] [and]

1≤i≤d [α][i][.]



1 < p < ∞,
e [det]



p [ r,][mix] ([0, 1] [d] )) ≍ n [−][r] (log n)




[det] n [(][BW] p [ r,][mix]



d−1



e [det] n [(][BW] p [ r,][mix] ([0, 1] [d] )) ≍ n [−][r] (log n) 2 .

It was shown in [19, 27, 35] that for r - max{1/p, 1/2} and 1 < p < ∞,



e [ran]




[ran] n [(][BW] p [ r,][mix]



2

p [ r,][mix] ([0, 1] [d] )) ≍ n [−][r][−] [1]



2 [1] [+(][ 1] p [−] 2 [1]



2 [)][+] .



(4) For the Sobolev class BWp [r][(][S][d][−][1][),] [1][ ≤] [p][ ≤∞][,] [r] [>][ 0,] [on] [the] [sphere] [S][d][−][1][,] [it]

was proved in [4, 17, 37] that for r - (d − 1)/p,



e [det]




[det] n [(][BW] p [ r]



r
d−1
p [ r][(][S][d][−][1][))][ ≍] [n][−] .



Wang and Zhang in [39] obtained for r - (d − 1)/p,



e [ran]




[ran] n [(][BW] p [ r]



r
p [ r][(][S][d][−][1][))][ ≍] [n][−] d−1 [−] [1] 2




[1] 2 [+(][ 1] p [−] 2 [1]



2 [)][+] .



(5) For the generalized Besov class BBp,θ [Ω] [(][S][d][−][1][), 1][ ≤] [p, θ] [≤∞][,][ with the smooth-]

ness index Ωsatisfying some conditions, Duan and Ye in [9] obtained



e [det]




[det] n [(][BB][Ω]



1
d−1
p,θ [Ω] [(][S][d][−][1][))][ ≍] [Ω(][n][−] ),

4


and




[ran] n [(][BB][Ω]




[1] 2 [+(][ 1] p [−] 2 [1]



2 [)][+] .



e [ran]



1
d−1 2
p,θ [Ω] [(][S][d][−][1][))][ ≍] [Ω(][n][−] )n [−] [1]



We remark that if Ω(t) = t [r], then BB [Ω]



We remark that if Ω(t) = t [r], then BBp,θ [Ω] [(][S][d][−][1][)] [recedes] [to] [the] [usual] [Besov] [class]

BBθ [r][(][L][p][(][S][d][−][1][)).]

(6) Dai and Wang in [6] investigated the weighted Besov class BBτ [r][(][L][p,w][(][S][d][−][1][)),]

r - 0, 0 < τ ≤∞, 1 ≤ p ≤∞, with an A∞ weight w on S [d][−][1] . They obtained for
r > sw/p,

r

e [det] n [(][BB] τ [r][(][L][p,w][(][S][d][−][1][)))][ ≍] [n][−] d−1,

where sw is a critical index for the A∞ weight w. This generalized the unweighted
result of [18]. Meanwhile, they also obtained the corresponding results for the
weighted Besov classes on the unit ball and on the standard simplex of the Euclidean
space R [d] .

The above results indicate that randomized algorithms effectively improve the
optimal rate of convergence in many cases. There is a vast literature of integration
problems in the deterministic and randomized case settings, see for example, [6, 10,
11, 12, 13, 15, 25, 26, 34, 36, 43]. However, as far as we know, there are few results
about integration problem on the unite ball B [d] in the randomized case setting.


Let B [d] = x ∈ R [d] | |x| ≤ 1 be the unit ball of R [d], where x · y is the usual

inner product and |x| = (x - x) [1][/][2] is the usual Euclidean norm. We denote by

     -      
Lp,µ ≡ Lp,µ(B [d] ), 0 < p < ∞, the space of all measurable functions with finite
quasi-norm



θ [r][(][L][p][(][S][d][−][1][)).]



(6) Dai and Wang in [6] investigated the weighted Besov class BB [r]



e [det]




[det] n [(][BB] τ [r]



Let B [d] =



x ∈ R [d] | |x| ≤ 1

and |x| = (x 



1/p
,




∥f ∥p,µ :=




- [2] [�]



B [d][ |][f] [(][x][)][|][p][w][µ][(][x][)][dx]



where wµ(x) = b [µ]



where wµ(x) = b [µ] d [(1] [−|][x][|][2][)][µ][−][1][/][2][,] [µ] [≥] [0] [is] [the] [classical] [Jacobi] [weight] [on] [B][d][,]

normalized by [d][ w][µ][(][x][)][dx][ = 1.] [When] [p][ =][ ∞] [we] [consider] [the] [space] [of] [continuous]



)




normalized by B [d][ w][µ][(][x][)][dx][ = 1.] [When] [p][ =][ ∞] [we] [consider] [the] [space] [of] [continuous]

functions C(B [d] ) with the uniform norm. Let BW [r] [and] [BB][r][(][L][p,µ][),] [1] [≤] [p] [≤∞][,]



p,µ [r] [and] [BB] τ [r]



functions C(B [d] ) with the uniform norm. Let BWp,µ [r] [and] [BB] τ [r][(][L][p,µ][),] [1] [≤] [p] [≤∞][,]

r > 0, 0 < τ ≤∞, denote the weighted Sobolev class and the weighted Besov class
on B [d], respectively (see the precise definitions in Section 2). We remark that if
r - (d + 2µ)/p, then the spaces Wp,µ [r] [and] [B] τ [r][(][L][p,µ][)] [are] [compactly] [embedded] [into]

the space of continuous functions C(B [d] ).



p,µ [r] [and] [B] τ [r]



This paper is concerned with numerical integration on B [d]



(1.2) INTd(f ) =



B [d][ f] [(][x][)][w][µ][(][x][)][dx.]



For the weighted Besov class BB [r]







For the weighted Besov class BBτ [r][(][L][p,µ][),] [1] [≤] [p] [≤∞][,] [0] [<] [τ] [≤∞][,] [and] [r] [>]

(d + 2µ)/p, it follows from [6] that



(1.3) e [det]



d

τ [r][(][L][p,µ][))][ ≍] [n][−] [r]



d
.




[det] n [(][BB] τ [r]



For the weighted Sobolev class BWp,µ [r] [,] [1] [≤] [p] [≤∞][,] [r] [>] [(][d][ + 2][µ][)][/p][,] [we] [obtain]

the similar result as follows.


Theorem 1.1. Let 1 ≤ p ≤∞ and r - (d + 2µ)/p. Then we have



(1.4) e [det]




[det] n [(][BW][ r]



d

p,µ [ r] [)][ ≍] [n][−] [r]



d
.



From (1.3) and (1.4), we know that the integration problems (1.2) for the
weighted Besov class BBτ [r][(][L][p,µ][)] [and] [the] [weighted] [Sobolev] [class] [BW] p,µ [ r] [is] [“in-]

tractable” in the deterministic setting if d is much larger than r. So it is natural
to ask whether randomness improves the order of convergence. In this paper we

5



investigate randomized quadrature for BW [r]



p,µ [r] [and] [BB] τ [r]



investigate randomized quadrature for BWp,µ [r] [and] [BB] τ [r][(][L][p,µ][).] We obtain their

sharp asymptotic orders of quadrature errors in the randomized case setting, and
find that randomized algorithms provide a faster rate than that of deterministic
ones for p > 1. Our main results can formulated as follows.



Theorem 1.2. Let 1 ≤ p ≤∞, 0 < τ ≤∞, and r - (d + 2µ)/p. Then we have



2 [)][+],



(1.5) e [ran]




[ran] n [(][BX] p [r]



d

p [r][)][ ≍] [n][−] [r]



d [r] [−] [1] 2




[1] 2 [+(][ 1] p [−] 2 [1]



where X [r]



p,µ [ r] [or] [B] τ [r]



τ [r][(][L][p,µ][)][.]



p [r] [denotes] [W][ r]



Remark 1.3. We compare the results in the deterministic and randomized case
settings. For p = 1, the order of convergence is the same, which means that
randomness does not help for p = 1. Randomness does help for 1 < p ≤∞. Indeed,
randomness improve the order of convergence by a factor n [1][−][1][/p] for 1 < p < 2 and
n [1][/][2] for 2 ≤ p ≤∞.


The organization of the paper is the following. Section 2 presents some facts
about harmonic analysis on the ball. In Section 3 we use the filtered hyperinterpolation operators to approximate functions in Wp,µ [r] [or] [B] τ [r][(][L][p,µ][),] [and] [show] [that] [the]

filtered hyperinterpolation operators are asymptotically optimal algorithms in the
sense of optimal recovery in some cases. We also give the proof of Theorem 1.1.
Section 4 and Section 5 are devoted to proving the upper and lower estimates of
the quantities e [ran][(][BX] [r][)] [as] [in] [Theorem] [1.2,] [respectively.]



p,µ [r] [or] [B] τ [r]




[ran] n [(][BX] p [r]



p [r][)] [as] [in] [Theorem] [1.2,] [respectively.]



2. Preliminaries


This section is devoted to give some basic knowledge about harmonic analysis
on the unit ball B [d] .

For the classical Jacobi weight



−1
,




wµ(x) = b [µ]




[µ] d [(1][ −|][x][|][2][)][µ][−][1][/][2][,] [µ][ ≥] [0][,] [b][µ] d



d [=]




- [�]



B [d] [(1][ −|][x][|][2][)][µ][−][1][/][2][dx]



on B [d], denote by Lp,µ ≡ Lp,µ(B [d] ) (0 < p < ∞) the space of all Lebesgue measurable
functions f on B [d] with the finite quasi-norm



1/p
.




∥f ∥p,µ :=




- [�]



B [d][ |][f] [(][x][)][|][p][w][µ][(][x][)][dx]



And when p = ∞ we consider the space of continuous functions C(B [d] ) with the
uniform norm. In particular, L2,µ is a Hilbert space with inner product



⟨f, g⟩µ :=








[for] [f, g] [∈] [L][2][,µ][.]
B [d][ f] [(][x][)][g][(][x][)][w][µ][(][x][)][dx,]



Let Π [d]



Let Π [d] n [be] [the] [space] [of] [all] [polynomials] [in] [d] [variables] [of] [total] [degree] [at] [most] [n][.]

We denote by Vn [d][(][w][µ][) the space of all polynomials of degree][ n][ which are orthogonal]

to lower degree polynomials in L2,µ. It is well known (see [7, p.38 or p.229]) that
the spaces V [d][(][w][µ][) are just the eigenspaces corresponding to the eigenvalues][ −][n][(][n][+]



the spaces Vn [d][(][w][µ][) are just the eigenspaces corresponding to the eigenvalues][ −][n][(][n][+]

2µ + d − 1) of the second-order differential operator

Dµ := △− (x · ∇) [2]        - (2µ + d − 1)x · ∇,


where △ and ∇ are the Laplace operator and gradient operator, respectively. More
precisely,



DµP = −n(n + 2µ + d − 1)P, for all P ∈Vn [d][(][w][µ][)][.]

6



It is easy to see that the spaces V [d]



It is easy to see that the spaces Vn [d][(][w][µ][)] [are] [mutually] [orthogonal] [in] [L][2][,µ][.] [Let]

{φnk ≡ φ [d] nk [:] [k] [=] [1][,][ 2][, . . ., a][d] n [}] [be] [a] [fixed] [orthonormal] [basis] [for] [V] n [d][(][w][µ][),] [where]




[d] nk [:] [k] [=] [1][,][ 2][, . . ., a][d] n



{φnk ≡ φ [d] nk [:] [k] [=] [1][,][ 2][, . . ., a][d] n [}] [be] [a] [fixed] [orthonormal] [basis] [for] [V] n [d][(][w][µ][),] [where]

a [d] [:= dim][ V] [d][(][w][µ][).] [Then]




[d] n [:= dim][ V] n [d]




[d] n [}] [be] [a] [fixed] [orthonormal] [basis] [for] [V] n [d]



n [d][(][w][µ][).] [Then]



{φnk : k = 1, 2, . . ., a [d] n [,] [n][ = 0][,][ 1][,][ 2][, . . .] [}]



is an orthonormal basis for L2,µ. The orthogonal projector Projn : L2,µ →Vn [d][(][w][µ][)]

can be written as



a [d]



(Projnf )(x) =



n


k=1




⟨f, φnk⟩φnk(x) = ⟨f, Pn(wµ; x, ·)⟩µ,



k=1



where Pn(wµ; x, y) =



a [d] n


k=1




k=1



φnk(x)φnk(y) is the reproducing kernel of Vn [d][(][w][µ][).] [See]




[41] for more details about Pn(wµ; x, y).



For r  - 0, we define the fractional power (−Dµ) [r/][2] of the operator −Dµ on f
by




[d] n [,]



(−Dµ) [r/][2] f :=



∞


k=0




(k(k + 2µ + d − 1)) [r/][2] Projkf,



k=0



in the sense of distribution. By [42], we have for any P ∈ Π [d]



(2.1) ∥(−Dµ) [r/][2] P ∥p,µ ≲ n [r] ∥P ∥p,µ.


Given r > 0 and 1 ≤ p ≤∞, we define the weighted Sobolev space by



W [r]



p,µ [r] [≡] [W][ r]



p,µ [ r] [(][B][d][) :=]



f ∈ Lp,µ




∥f ∥Wp,µ r [:=][ ∥][f] [∥][p,µ][ +][ ∥][(][−][D][µ][)][r/][2][f] [∥][p,µ] [<][ ∞]

p,µ [r] [is defined to be the unit ball of the weighted]

��



while the weighted Sobolev class BW [r]



while the weighted Sobolev class BWp,µ [is defined to be the unit ball of the weighted]

Sobolev space Wp,µ [r] [.] [We] [remark] [that] [if] [r] [>] [(][d][ + 2][µ][)][/p][,] [then] [W] p,µ [ r] [is] [compactly]

embedded into C(B [d] ).

Let η ∈ C [∞] [0, +∞) (a “C [∞] -filter”) satisfy


χ[0,1] ≤ η ≤ χ[0,2].

Here, χA denotes the characteristic function of A for A ⊂ R. For L ∈ N, we define
the filtered polynomial operator by



p,µ [r] [.] [We] [remark] [that] [if] [r] [>] [(][d][ + 2][µ][)][/p][,] [then] [W][ r]



�,



(2.2) VL(f )(x) ≡ VL,η(f )(x) :=


where f ∈ L1,µ, and



∞


k=0




η( [k]

L [)Proj][k][(][f] [)(][x][) =][ ⟨][f, K][L,η][(][x,][ ·][)][⟩][µ][,]



(2.3) KL,η(x, y) =



∞


k=0




k=0



η( [k] [x, y] [∈] [B][d][.]

L [)][P][k][(][w][µ][;][ x, y][)][,]



Then the following properties hold (see, for example, [28])):



(a) VL(f ) ∈ Π [d] 2



(a) VL(f ) ∈ Π [d] 2L−1 [for] [any] [f] [∈] [L][1][,µ][;]

(b) P = VL(P ) for any P ∈ Π [d] L [;]



(b) P = VL(P ) for any P ∈ Π [d] L [;]

(c) ∥VL∥ := ∥VL∥(∞,∞) = ∥VL∥(1,1) = sup



sup [≲] [1;]

x∈B [d][ ∥][K][L,η][(][x,][ ·][)][∥][1][,µ]



(d) ∥VL∥(p,p) ≤∥VL∥ ≲ 1 for 1 ≤ p ≤∞;
(e) ∥f  - VL(f )∥p,µ ≤ (1 + ∥VL∥(p,p))EL(f )p,µ ≲ EL(f )p,µ for 1 ≤ p ≤∞,
where



∥A∥(p,p) := sup
∥f ∥p,µ≤1



∥Af ∥p,µ

7


is the operator norm of a linear operator A on Lp,µ, and EL(f )p,µ is the best
approximation of f ∈ Lp,µ from Π [d] L [defined] [by]



EL(f )p,µ := inf
P ∈Π [d] L



∥f - P ∥p,µ.



We note that property (c) is essential.



Remark 2.1. Let η be a filter, i.e., η is a continuous function satisfying χ[0,1] ≤ η ≤
χ[0,2]. We may weaken the smoothness condition on η such that the operator norms
∥VL,η∥ are uniformly bounded. Wang and Sloan investigated the corresponding
problem on the sphere, and gave the compact condition on η for which the operator norms of the filtered polynomial operators VL,η [S] [on] [the] [sphere] [are] [uniformly]

bounded. Following the way in [38], Li obtained in [22] that the operator norms
∥VL,η∥ are uniformly bounded whenever η ∈ W [⌊] [d][+2] 2 [µ][+1] ⌋BV, where W rBV [a, b] de


∥VL,η∥ are uniformly bounded whenever η ∈ W [⌊] 2 ⌋BV, where W rBV [a, b] de
notes the set of all continuous functions η on [a, b] for which η [(][r][−][1)] is absolutely
continuous and η [(][r][)] and η [(][r][)] exist and are of bounded variation on [a, b] for r ∈ N.



+ [(][r][)] and η− [(][r][)]



continuous and η+ and η− exist and are of bounded variation on [a, b] for r ∈ N.

Hence, if η ∈ W [⌊] [d][+2] 2 [µ][+1] ⌋BV, then properties (a)-(e) hold. Note that



2 ⌋BV, then properties (a)-(e) hold. Note that



C [r][+1] [a, b] ⊂ W [r] BV [a, b] ⊂ C[a, b], for any r ∈ N.



2 [µ][+1] ⌋BV is compact, since there exists an η ∈ W ⌊ [d][+2] 2 [µ][−][1]



The condition η ∈ W [⌊] [d][+2] 2 [µ][+1]



The condition η ∈ W [⌊] 2 ⌋BV is compact, since there exists an η ∈ W ⌊ 2 ⌋BV

such that ∥VL,η∥ are not uniformly bounded.


Now we define weighted Besov spaces on the ball. Given 1 ≤ p ≤∞, r > 0, and
0 < τ ≤∞, we define the weighted Besov space Bτ [r][(][L][p,µ][) to be] [the] [space of all real]
functions f with quasi-norm



2 [jrτ] E2j (f ) [τ] p,µ



1/τ
, 0 < τ < ∞,




∥f ∥Brτ(Lp,µ) :=



∥f ∥p,µ +

j=0

    -     - [∞]




j=0



∥f ∥p,µ + sup



j≥0



2 [jr] E2j (f )p,µ, τ = ∞,



while the weighted Besov class BB [r]



while the weighted Besov class BBτ [r][(][L][p,µ][)] [is] [defined] [to] [be] [the] [unit] [ball] [of] [the]

weighted Besov space Bτ [r][(][L][p,µ][).]

There are other definitions of the weighted Besov spaces which are equivalent
(see [20, Proposition 5.7]). We remark that if 1 ≤ p, q ≤∞, r - (d + 2µ)/p,
then B [r][(][L][p,µ][)] [is] [compactly] [embedded] [into] [C][(][B][d][),] [and] [for] [1] [≤] [p] [≤∞][,] [r] [>] [0,]



then Bτ [r][(][L][p,µ][)] [is] [compactly] [embedded] [into] [C][(][B][d][),] [and] [for] [1] [≤] [p] [≤∞][,] [r] [>] [0,]

0 < τ1 ≤ τ2 ≤∞,
B [r] [(][L][p,µ][)][ ⊂] [B][r] [(][L][p,µ][)][ ⊂] [B][r] [(][L][p,µ][)][.]



τ [r] 1 [(][L][p,µ][)][ ⊂] [B] τ [r]



τ [r] 2 [(][L][p,µ][)][ ⊂] [B][r]



Bτ1 [(][L][p,µ][)][ ⊂] [B] τ2 [(][L][p,µ][)][ ⊂] [B] ∞ [(][L][p,µ][)][.]

It follows from the Jackson inequality (see [42]) that for f ∈ W [r]



It follows from the Jackson inequality (see [42]) that for f ∈ Wp,µ [r] [,] [1] [≤] [p] [≤∞][,]

r > 0,



(2.4) En(f )p,µ ≲ n [−][r] ∥f ∥Wp,µ r [.]


This means that



W [r]



∞ [(][L][p,µ][)][.]



p,µ [r] [⊂] [B][r]



It can be seen that for f ∈ Bτ [r][(][L][p,µ][),] [0][ < τ] [≤∞][,]

(2.5) En(f )p,µ ≤ 2 [r] n [−][r] ∥f ∥Brτ(Lp,µ).

We introduce a metric ρ on B [d] :



1 −|x| [2][�] 1 −|y| [2] .

- 


ρ(x, y) := arccos



(x, y) +

8


For r > 0, x ∈ B [d] and a positive integer n, we set

Bρ(x, r) := {y ∈ B [d] | ρ(x, y) ≤ r}.

For ε ∈ (0, 1), we say that a finite subset Λ ⊂ B [d] is maximal ε-separated if



B [d] ⊂



ω∈Λ




ω∈Λ



Bρ(ω, ε) and min

ω=ω [′][ ρ][(][ω, ω][′][)][ ≥] [ε.]



Note that such a maximal ε-separated set Λ exists and #Λ ≍ ε [−][d], where #A
denotes the number of elements of a set A (see [28, Lemma 5.2]).



Finally, we give the Nikolskii inequalities on B [d] .



Lemma 2.2. ([20, Proposition 2.4]) Let 1 ≤ p, q ≤∞ and µ ≥ 0. Then for any
P ∈ Π [d] n [we] [have,]

(2.6) ∥P ∥q,µ ≲ n [(][d][+2][µ][)(1][/p][−][1][/q][)][+] ∥P ∥p,µ.


3. Filtered hyperinterpolation on the ball


Let η be a filter such that properties (a)-(e) hold. We want to approximate the
inner product integral (2.2) of VL,η(f )(x) by a positive quadrature rule of polynomial degree 3L. Following [30], we shall call the resulting operator “filtered
hyperinterpolation”.

For this purpose, we need positive quadrature rules on B [d] . For L ∈ N, we assume
that QL(f ) := ω∈ΛL [λ][ω][f] [(][ω][) is a positive quadrature rule on][ B][d] [which is exact for]

f ∈ Π [d] 3L [,] [i.e.,] [Λ][L] [is] [a] [finite] [subset] [of] [B][d] [with] [#Λ][L] [≍] [L][d][,] [weights] [λ][ω] [>][ 0][,] [ω] [∈] [Λ][L][,]

satisfy, for all P [�] ∈ Π [d] 3L [,]



that QL(f ) := ω∈ΛL [λ][ω][f] [(][ω][) is a positive quadrature rule on][ B][d] [which is exact for]

f ∈ Π [d] [,] [i.e.,] [Λ][L] [is] [a] [finite] [subset] [of] [B][d] [with] [#Λ][L] [≍] [L][d][,] [weights] [λ][ω] [>][ 0][,] [ω] [∈] [Λ][L][,]



f ∈ Π [d] 3L [,] [i.e.,] [Λ][L] [is] [a] [finite] [subset] [of] [B][d] [with] [#Λ][L] [≍] [L][d][,] [weights] [λ][ω] [>][ 0][,] [ω] [∈] [Λ][L][,]

satisfy, for all P ∈ Π [d] [,]




[d] 3L [,]


B [d]




ω∈ΛL




B [d][ P] [(][x][)][w][µ][(][x][)][dx][ =][ Q][L][(][P] [) =]



∈ΛL




λωP (ω).



Such positive quadrature rules exist. Indeed, for L ∈ N, it follows from [7, Theorem
11.6.5] that for a given maximal δ/L-separated subset ΛL of B [d] with δ ∈ (0, δ0) for
some δ0 - 0, there exists a positive quadrature formula



B [d][ f] [(][x][)][w][µ][(][x][)][dx][ ≈] [Q][L][(][f] [) :=]




∈ΛL




λωf (ω), λω - 0,



ω∈ΛL



with λω ≍







Bρ(y,δ/L) [w][µ][(][x][)][dx] [and] [#Λ][L] [≍] [L][d][,] [which] [is] [exact] [for] [Π][d] 3



with λω ≍ Bρ(y,δ/L) [w][µ][(][x][)][dx] [and] [#Λ][L] [≍] [L][d][,] [which] [is] [exact] [for] [Π][d] 3L [.]

For the above positive quadrature formula QL, we can define the discreted inner

     
product ⟨·, ·⟩QL on C(B [d] ) by



⟨f, g⟩QL := QL(fg) =



∈ΛL




λωf (ω)g(ω).



ω∈ΛL



The filtered hyperinterpolation operator is defined by



(3.1) GL(f )(x) := ⟨f, KL,η(x, ·)⟩QL =


From [40] we know that



ω∈ΛL




λωf (ω)KL,η(x, ω).



(3.2) ∥GL∥ = sup

x∈B [d]



ω∈ΛL



∈ΛL




λω|KL,η(x, ω)| ≲ 1.



The following theorem plays an important role in the proof of upper estimates.

9


Theorem 3.1. Let 1 ≤ p, q ≤∞, r - (d + 2µ)/p, 0 < τ ≤∞, and GL be given as
in (3.1). Then for all f ∈ Xp [r][,] [we] [have]



(3.3) ∥f - GL(f )∥q,µ ≲ L [−][r][+(][d][+2][µ][)(][ 1] p



p [−] [1] q



q [)][+] ∥f ∥Xrp,



where X [r]



p [r] [denotes] [W][ r]



p,µ [ r] [or] [B] τ [r]



τ [r][(][L][p,µ][)][.]



Remark 3.2. When 1 ≤ p = q ≤∞ and X [r]



p [r] [=] [W][ r]



Remark 3.2. When 1 ≤ p = q ≤∞ and Xp [r] [=] [W] p,µ [ r] [,] [(3.3)] [was] [obtained] [by] [Li] [in]

[22].



In order to prove Theorem 3.1, we need the following two lemmas.


Lemma 3.3. ([40, Theorem 3.1] and [21, Lemma 2.2]) Suppose that n ∈ N, Ωn is
a finite subset of B [d], and {µω : ω ∈ Ωn} is a set of positive numbers. If there exists
a p0 ∈ (0, ∞) such that for any f ∈ Π [d] n [,]



B [d][ |][f] [(][x][)][|][p][0] [w][µ][(][x][)][dx,]




µω|f (ω)| [p][0] ≲



(3.4)



∈Ωn




ω∈Ωn



then the following regularity condition



(3.5)


holds.



∩B




µω ≲







Bρ(y, [1]



wµ(x)dx, for any y ∈ B [d],



ω∈Ωn∩Bρ(y, [1]



n [)]



n [)]



Conversely, if the regularity condition (3.5) holds, then for any 1 ≤ p < ∞,
m ∈ N, m ≥ n, f ∈ Π [d] m [,] [we] [have]



B [d][ |][f] [(][x][)][|][p][ w][µ][(][x][)][dx.]




µω |f (ω)| [p] ≲ ( [m]

n [)][d][+2][µ]



µω |f (ω)| [p] ≲ ( [m]



(3.6)



ω∈Ωn




∈Ωn




Lemma 3.4. Let 1 ≤ p ≤∞, and L ∈ N. Then for any N ≥ L and P ∈ Π [d] N [,] [we]

have



(3.7) ∥GL(P )∥p,µ ≲ ( [N]

L [)]



d+2µ

p ∥P ∥p,µ.



Proof. Our proof will be divided into three cases.
Case 1: p = ∞.

In this case, by (3.2) we have for N ≥ L and P ∈ Π [d] N [,]

∥GL(P )∥∞ ≤∥GL∥∥P ∥∞ ≲ ∥P ∥∞.


Case 2: p = 1.



In this case, since QL is a positive quadrature rule which is exact for Π [d] 3



In this case, since QL is a positive quadrature rule which is exact for Π3L [,] [then]

(3.4) is true for {λω}ω∈ΛL with p0 = 2. This leads that the regular condition (3.5)
holds. By property (c) and Lemma 3.3 we obtain for N ≥ L and P ∈ Π [d] [,]




[d] N [,]



∥GL(P )∥1,µ = ∥



∈ΛL




λωP (ω)KL,η(·, ω)∥1,µ



ω∈ΛL



≤


≲



ω∈ΛL


ω∈ΛL




∈ΛL



∈ΛL




λω|P (ω)|∥KL,η(·, ω)∥1,µ


λω|P (ω)| ≲ ( [N]

L [)][d][+2][µ][∥][P] [∥][1][,µ][.]



Case 3: 1 < p < ∞.

10



In this case, for N ≥ L and P ∈ Π [d] N [,] [by] [the] [H¨older] [inequality,] [(3.2),] [property]

(c), and Lemma 3.3, we obtain



p
wµ(x)dx




∥GL(P )∥ [p] p,µ [=]


≤


≤


≤


≲



B [d]




∈ΛL




λωP (ω)KL,η(x, ω)



wµ(x)dx



ω∈ΛL



���p



B [d]




λω|P (ω)||KL,η(x, ω)|



ω∈ΛL



B [d]




ω∈ΛL

��� 

ω∈ΛL

��


ω∈ΛL

��



λω|P (ω)| [p] |KL,η(x, ω)|



λω|KL,η(x, ω)|



p−1
wµ(x)dx




ω∈ΛL



ω∈ΛL

���



ω∈ΛL



ω∈ΛL

��



ω∈ΛL




λω|P (ω)| [p] ∥KL,η(·, ω)∥1,µ



λω|KL,η(x, ω)|



�p−1



ω∈ΛL



sup
x∈B [d]
��



p,µ [,]



λω|P (ω)| [p] ≲ ( [N]



ω∈ΛL



L [)][d][+2][µ][∥][P] [∥][p]



which proves (3.7).



Lemma 3.4 is proved.  

Now we turn to prove Theorem 3.1.


Proof of Theorem 3.1.

Since Xp [r] [is] [continuously] [embedded] [into] [B] ∞ [r] [(][L][p,µ][),] [it] [suffices] [to] [show] [Theorem]

3.1 for B∞ [r] [(][L][p,µ][).]
Suppose that m is an integer satisfying 2 [m] ≤ L < 2 [m][+1] . Let 1 ≤ p, q ≤∞, r  (d + 2µ)/p, and f ∈ B [r] [(][L][p,µ][).] [Define] [g] 2 [k] [∈] [Π][d][k] [by]



Since X [r]



p [r] [is] [continuously] [embedded] [into] [B][r]



∞ [r] [(][L][p,µ][).] [Define] [g] 2 [k] [∈] [Π][d] 2



2 [k] [by]



E2k (f )p,µ = ∥f - g2k ∥p,µ,



and let fk = g2k - g2k−1 for k ≥ 0, where we set g2−1 = 0. Note that since Π [d] 2



and let fk = g2k - g2k−1 for k ≥ 0, where we set g2−1 = 0. Note that since Π [d] 2 [k] [are]

the finite dimensional linear spaces, the best approximant polynomials g2k always
exist (see, for instance, [23, p. 17, Theorem 1]). It can be seen that fk ∈ Π [d] 2 [k] [,] [and]




[d] 2 [k] [,] [and]



the series


have



∞


j




fk converges to f - g2j in the uniform norm for each j ≥−1. We



k=j+1



∥f - GL(f )∥q,µ = ∥


≤



∞


m


∞


m




∞


=m




∥fk − GL(fk)∥q,µ



(fk − GL(fk))∥q,µ



k=m+1



k=m+1



(3.8) ≤ ∥fk∥q,µ + ∥GL(fk)∥q,µ.



≤



∥fk∥q,µ +



∞


m




k=m+1



k=m+1



It follows from the Nikolskii inequality (2.6) and (2.5) we have



∥fk∥q,µ ≲ 2 [k][(][d][+2][µ][)(][ 1] p



p [−] [1] q


p [−] [1] q


p [−] [1] q



q [)][+] ∥fk∥p,µ



≤ 2 [k][(][d][+2][µ][)(][ 1] p

≲ 2 [k][(][d][+2][µ][)(][ 1] p



q [)][+] E2k−1 (f )p,µ



q [)][+] (∥f - g2k ∥p,µ + ∥f - g2k−1 ∥p,µ)



p [−] q [1]



≲ 2 [−][k][(][r][−][(][d][+2][µ][)(][ 1] p



(3.9) ≲ 2 [−][k][(][r][−][(][d][+2][µ][)(][ 1] p [−] q [)][+][)] ∥f ∥B∞r (Lp,µ).

11



This means that

∞


k=m+1

  


≍ 2 [−][m][(][r][−][(][d][+2][µ][)(][ 1] p




[ 1] p [−] q [1]



∥fk∥q,µ ≲



∞


m




2 [−][k][(][r][−][(][d][+2][µ][)(][ 1] p [−] q [1] [)][+][)] ∥f ∥B∞r (Lp,µ)



k=m+1



q [)][+][)] ∥f ∥Br



r

∞ [(][L][p,µ][)]




[ 1] p [−] q [1]



≍ L [−][r][+(][d][+2][µ][)(][ 1] p



(3.10) ≍ L [−][r][+(][d][+2][µ][)(][ 1] p [−] q [)][+] ∥f ∥B∞r (Lp,µ).



Applying (3.9) and Lemma 3.4, we get for k ≥ m + 1,



∥GL(fk)∥q,µ ≲ L [(][d][+2][µ][)(][ 1] p



p [−] q [1]



q [)][+] ∥GL(fk)∥p,µ



d+2µ

p 2 [−][kr] ∥f ∥B∞r (Lp,µ).



≲ L [(][d][+2][µ][)(][ 1] p



p [−] q [1]



d+2µ

p ∥fk∥p,µ



d+2µ



p [−] q [1]



L [)]

[2][k]

L [)]



d+2µ



≲ L [(][d][+2][µ][)(][ 1] p



q [1] [)][+] ( [2][k]

L

q [1] [)][+] ( [2][k]



It follows that



∞


k=m+1




q [1] [)][+] ( [2][k]



∥GL(fk)∥q,µ ≲



∞


k=m+1

 


L [(][d][+2][µ][)(][ 1] p



p [−] q [1]



d+2µ

p 2 [−][kr] ∥f ∥B∞r (Lp,µ)


2 [−][k][(][r][−] [d][+2] p [µ] )∥f ∥B∞r (Lp,µ)



L [)]


∞


m




≲ L [(][d][+2][µ][)(][ 1] p



q [1] [)][+][−] [d][+2] p [µ]



p [−] q [1]



p



k=m+1



p [−] q [1]



≍ L [−][r][+(][d][+2][µ][)(][ 1] p



(3.11) ≍ L [−][r][+(][d][+2][µ][)(][ 1] p [−] q [)][+] ∥f ∥B∞r (Lp,µ).



Hence, for f ∈ B∞ [r] [(][L][p,µ][),] [by] [(3.8),] [(3.10),] [and] [(3.11)] [we] [have]



∥f - GL(f )∥q,µ ≲ L [−][r][+(][d][+2][µ][)(][ 1] p




[ 1] p [−] q [1]



r

∞ [(][L][p,µ][)][.]



q [)][+] ∥f ∥Br



This completes the proof of Theorem 3.1.  

Next we show that the filtered hyperinterpolation operators GL are order optimal
in sense of the optimal recovery in some cases. Let Fd be a class of continuous
functions on Dd, and (X, ∥· ∥X) be a normed linear space of functions on Dd,
where Dd is a subset of R [d] . For n ∈ N, the sampling numbers (or the optimal
recovery) of Fd in X are defined by



gn(Fd, X) := inf
ξ1,...,ξn∈Dd

ϕ: R [n] →X



gn(Fd, X) := inf
ξ1,...,ξn∈Dd



sup
f ∈Fd



∥f - ϕ(f (ξ1), . . ., f (ξn))∥X,



where the infimum is taken over all n points ξ1, . . ., ξn in Dd and all mappings ϕ
from R [n] to X. If in the above definition, the infimum is taken over all n points
ξ1, . . ., ξn in Dd and all linear mappings ϕ from R [n] to X, we obtain the definition
of the linear sampling numbers gn [lin][(][F][d][, X][).]

It is well known (see [33]) that for a balanced convex set Fd,



(3.12) gn [lin][(][F][d][, X][)][ ≥] [g][n][(][F][d][, X][)][ ≥] inf sup

ξ1,...,ξn∈Dd f ∈Fd
f (ξ1)=···=f (ξn)=0



∥f ∥X.



Theorem 3.5. Let 1 ≤ q ≤ p ≤∞, 0 < τ ≤∞, and r - (d + 2µ)/p. Then we
have



(3.13) g [lin]



n [lin][(][BX] p [r]



p [r][, L][q,µ][)][ ≍] [g][n][(][BX] p [r]



p [r][, L][q,µ][)][ ≍] [n][−][r/d][,]



where X [r]



p [r] [denotes] [W][ r]



p,µ [ r] [or] [B] τ [r]



τ [(][L][p,µ][)][.]

12



In order to prove Theorem 3.5 we need the following lemma.



Lemma 3.6. ([6, Proposition 4.8]) Let X be a linear subspace of Π [d]



Lemma 3.6. ([6, Proposition 4.8]) Let X be a linear subspace of Π [d] N [with][ dim][ X] [≥]

ε dim Π [d] [for some][ ε][ ∈] [(0][,][ 1)][.] [Then there exists a function][ f] [∈] [X] [such that][ ∥][f] [∥][p,µ] [≍]



ε dim Π [d] N [for some][ ε][ ∈] [(0][,][ 1)][.] [Then there exists a function][ f] [∈] [X] [such that][ ∥][f] [∥][p,µ] [≍]

1 for all 0 < p ≤∞.



Proof of Theorem 3.5.

Without loss of generality we assume that n is sufficiently large. We choose
L ∈ N such that

#ΛL ≤ n and #ΛL ≍ n.



It follows from the definition of GL and gn [lin]



n [lin][(][BX] p [r]



p [r][, L][q,µ][)] [that]



g [lin]



n [lin][(][BX] p [r]



p [, L][q,µ][)][ ≤] sup
f ∈BXp [r]



∥f - GL(f )∥q,µ.



By Theorem 3.1 and the above inequlity we have



(3.14) gn(BXp [r][, L][q,µ][)][ ≤] [g] n [lin][(][BX] p [r][, L][q,µ][)][ ≲] [L][−][r] [≍] [n][−][r/d][.]



gn(BXp [r]



p [r][, L][q,µ][)][ ≤] [g] n [lin]



n [lin][(][BX] p [r]



Now we show the lower bound. Let ξ1, . . ., ξn be any n distinct points on B [d] .
Take a positive integer N such that 2n ≤ dim Π [d] N [≤] [Cn][,] [and] [denote]



g ∈ Π [d] N

- of




[d] N [with]



X0 :=



N



g(ξj ) = 0 for all j = 1, . . ., n .
�� [d] N [with] 


Thus, X0 is a linear subspace of Π [d]




[d] N [−] [n][ ≥] [1]



dim X0 ≥ dim Π [d]



N [.]
2 [dim Π][d]



It follows from Lemma 3.6 that there exists a function g0 ∈ X0 such that


∥g0∥p0,µ ≍ 1, for all 0 < p0 ≤∞.


Let f0(x) = N [−][r] (g0(x)) [2] and m ∈ N such that 2 [m][−][1] ≤ N < 2 [m] . Then by the fact
that E2j (f0)p,µ ≤∥f0∥p,µ we have



�1/τ



∥f0∥Brτ (Lp,µ) = ∥f0∥p,µ +



j=0

- [m] - [+1]



2 [jrτ] E2j (f0) [τ] p,µ



≲



j=0

- [m] - [+1]



2 [jrτ] [�][1][/τ] ∥f0∥p,µ ≲ 2 [mr] N [−][r] ∥g0∥ [2] 2p,µ [≲] [1][.]



By the fact that f0 ∈ Π [d] 2N [and] [(2.1)] [we] [have]



p,µ [r] [=][ ∥][f][0][∥][p,µ][ +][ ∥][(][−][D][µ][)][r/][2][f][0][∥][p,µ] [≲] [N][ r][∥][f][0][∥][p,µ] [=][ ∥][g][0][∥][2] 2



∥f0∥W [r]




[f][0][∥][p,µ]

(3.15) ∥f0∥Wp,µ [r] [=][ ∥][f][0][∥][p,µ][ +][ ∥][(][−][D][µ][)] [≲] [N][ r][∥][f][0][∥][p,µ] [=][ ∥][g][0][∥] 2p,µ [≲] [1][.]



Hence, there exists a positive constant C such that f1 = Cf0 ∈ BXp [r][,] [and] [f][1][(][ξ][1][) =]

- · · = f1(ξn) = 0. It follows from (3.12) that



gn(BXp [r]




[2] 2q,µ [≍] [N][ −][r] [≍] [n][−][r/d][,]



p [r][, L][q,µ][)][ ≥] inf [≳] [N][ −][r] inf 2
ξ1,...,ξn∈Dd [∥][f][1][∥][q,µ] ξ1,...,ξn∈Dd [∥][g][0][∥][2]



which combining with (3.14), gives (3.13).

The proof of Theorem 3.5 is finished.

13


Remark 3.7. It follows from the proof of Theorem 3.5 that for 1 ≤ q ≤ p ≤∞,
0 < τ ≤∞, and r - (d + 2µ)/p,



p [r][, L][q,µ][)][ ≍] [n][−][r/d] [≍] sup
f ∈BX [r]



gn(BXp [r]



∥f - GL(f )∥q,µ,



p



where X [r]



p [r] [denotes] [W][ r]



p,µ [ r] [or] [B] τ [r]



where Xp [r] [denotes] [W] p,µ [ r] [or] [B] τ [r][(][L][p,µ][).] This implies that the filtered hyperinter
polation operators are asymptotically optimal algorithms in the sense of optimal
recovery for 1 ≤ q ≤ p ≤∞.



Finally we prove Theorem 1.1.


Proof of Theorem 1.1.

Since ∥f ∥B∞r (Lp,µ) ≲ ∥f ∥Wp,µ r [for] [f] [∈] [W] p,µ [ r] [,] [by] [(1.3)] [we] [obtain] [for] [1] [≤] [p] [≤∞]

and r - (d + 2µ)/p,



e [det]




[det] n [(][BW][ r]



p,µ [ r] [)][ ≲] [e][det] n




[det] n [(][BB][r]



∞ [r] [(][L][p,µ][))][ ≲] [n][−][r/d][.]



Now we prove the lower bound. Let ξ1, . . ., ξn be any n distinct points on B [d] .
Take a positive integer N such that 2n ≤ dim Π [d] N [≤] [Cn][.] [According] [to] [the] [proof] [of]

Theorem 3.5, there exists a function f1(x) such that



f1 ∈ BWp,µ [r] [,] f1(ξ1) = · · · = f1(ξn) = 0, f1(x) ≥ 0,



and



∥f1∥1,µ =







B [d][ f][1][(][x][)][w][µ][(][x][)][dx][ ≍] [N][ −][r][.]



It follows from [33] that for BW [r]



p,µ [r] [which] [is] [a] [balanced] [convex] [set,]



���



e [det]




[det] n [(][BW][ r]



p,µ [ r] [)][ ≥] inf sup
ξ1,...,ξn∈B [d] f ∈Fd
f (ξ1)=···=f (ξn)=0



B [d][ f] [(][x][)][w][µ][(][x][)][dx]



��� 


≳ N −r ≍ n−r/d.
���



≥ inf
ξ1,...,ξn∈B [d]



��� 


B [d][ f][1][(][x][)][w][µ][(][x][)][dx]



The proof of Theorem 1.1 is finished. 


4. The upper estimates



This section is devoted to proving the upper estimates of the quantities e [ran]




[ran] n [(][X] p [r]



This section is devoted to proving the upper estimates of the quantities en [(][X] p [)]

given as in (1.5). That is, for 1 ≤ p ≤∞, r - (d + 2µ)/p, and 0 < τ ≤∞,



2 [)][+],



(4.1) e [ran]




[ran] n [(][BX] p [r]



d

p [r][)][ ≲] [n][−] [r]



d [r] [−] [1] 2




[1] 2 [+(][ 1] p [−] 2 [1]



where X [r]



p [r] [denotes] [W][ r]



p,µ [ r] [or] [B] τ [r]



where Xp [r] [denotes] [W] p,µ [ r] [or] [B] τ [r][(][L][p,µ][).]

For this purpose, we will use the positive quadrature rule and the filtered hyperinterpolation operator to construct an randomized algorithm to attain the upper
bounds. Due to Henrich [15], we need a concrete Monte Carlo method by virtue
of the standard Monte Carlo algorithm. It is defined as follows: let {ξi} [N] i=1 [be]



of the standard Monte Carlo algorithm. It is defined as follows: let {ξi} [N] i=1 [be]

independent, B [d] -valued, distributed over B [d] with respect to the measure wµ(x)dx
random vectors on probability space (Ω, Σ, ν). For any h ∈ C(B [d] ), we put




[ω] N [(][h][) =] [1]



(4.2) Q [ω]



N



N


i=1




i=1



h(ξi(ω)), ω ∈ Ω.



The following lemma can be drawn in a same way as in [15, Proposition 5.4]. Here
we omit the proof.

14


Lemma 4.1. Let 1 ≤ p ≤∞ and µ ≥ 0, Then for any h ∈ C(B [d] ), we have



2

[ω] N [(][h][)][|][ ≲] [N][ −] [1]



(4.3) Eω|INTd(h) − Q [ω]



2 [1] [+(][ 1] p [−] [1] 2



2 [)][+] ∥h∥p,µ.



Now we prove (4.1).


Proof of (4.1).

Let n ∈ N. Without loss of generality we assume that n is sufficiently large.
Then there exists a positive quadrature rule



B [d][ f] [(][x][)][w][µ][(][x][)][dx][ ≈] [Q][L][(][f] [) :=]




ξ∈ΛL




λξf (ξ), λξ - 0,



which is exact for Π [d] 3L [,] [where] [#Λ][L] [≤] [n/][2] [and] [n][ ≍] [L][d][.]

As in Section 3.1, we can construct the filtered hyperinterpolation operator by



GL(f )(x) =



ξ∈ΛL




λξf (ξ)KL,η(x, ξ),



where KL,η is given as in (2.3). Hence, according to Theorem 3.1 we have for any
f ∈ Xp [r][,] [1][ ≤] [p][ ≤∞][,] [r >][ (][d][ + 2][µ][)][/p][,]


(4.4) ∥f - GL(f )∥p,µ ≲ L [−][r] ∥f ∥Xrp.



Let N = ⌊ [n]



Let N = ⌊ [n] 2 [⌋][,] [where] [⌊][x][⌋] [denotes] [the] [largest] [integer] [not] [exceeding] [x][.] [We] [define]

the randomized algorithm (A [ω][)] [by]




[ω] n [)] [by]



A [ω]




[ω] n [(][f] [) =][ Q][ω]



N [(][f] [−] [G][L][(][f] [)) + INT][d][(][G][L][(][f] [))][,]



where f ∈ C(B [d] ), and Q [ω] N [is] [the standard Monte Carlo algorithm given as in] [(4.2).]

We also note that



INTd(GL(f )) =



ξ∈Λξ




ξ∈Λ




λξf (ξ).



Clearly, the algorithm (A [ω]



Clearly, the algorithm (A [ω] n [)] [use] [only] [at] [most] [#Λ][L] [+][ N] [≤] [n] [function] [values] [of] [f] [.]

This means that (A [ω] n [)] [∈A][ran] n [.] [Also] [the] [algorithm] [(][A][ω] n [)] [is] [a] [randomized] [linear]

algorithm. It is easy to check that




[ω] n [)] [∈A][ran] n




[ran] n [.] [Also] [the] [algorithm] [(][A][ω] n



|INTd(f ) − A [ω] n




[ω] n [(][f] [)][|][ =][ |][INT][d][(][g][)][ −] [Q][ω] N



N [(][g][)][|][,]



where g = f - GL(f ). Combining with (4.3) and (4.4), we obtain for f ∈ BXp [r][,]

r > (d + 2µ)/p,



Eω|INTd(f ) − A [ω] n




[ω] n [(][f] [)][|][ =][ E][ω][|][INT][d][(][g][)][ −] [Q][ω]



N [(][g][)][|]



≲ N [−] [1] 2

≲ N [−] [1] 2




[1] 2 [+(][ 1] p [−] 2 [1]


[1] 2 [+(][ 1] p [−] 2 [1]



2 [1] [+(][ 1] p [−] [1] 2



2 [)][+] ∥f - GL(f )∥p,µ



2 [1] [)][+] L [−][r] ≍ n [−] d [r] [−] 2 [1]



2 [)][+],



which leads to



2 [)][+] .



e [ran]




[ran] n [(][BX] p [r]



p [r][)][ ≤] [e][ran][(][BX] p [r]



p [r][,][ (][A][ω] n



d

[ω] n [))][ ≲] [n][−] [r]



d [r] [−] 2 [1]



2 [1] [+(][ 1] p [−] [1] 2



This completes the proof of (4.1).

15



5. Lower estimates



This section is devoted to proving the lower estimates of the quantities e [ran]




[ran] n [(][X] p [r]



This section is devoted to proving the lower estimates of the quantities en [(][X] p [)]

given as in (1.5). That is, for 1 ≤ p ≤∞, r - (d + 2µ)/p, and 0 < τ ≤∞,



2 [)][+],




[ran] n [(][BX] p [r]



d [r] [−] [1] 2




[1] 2 [+(][ 1] p [−] 2 [1]



(5.1) e [ran]



d

p [r][)][ ≳] [n][−] [r]



where X [r]



p,µ [ r] [or] [B] τ [r]



p [r] [denotes] [W][ r]



where Xp [r] [denotes] [W] p,µ [ r] [or] [B] τ [r][(][L][p,µ][).] [Theorem] [1.2] [follows] [from] [(4.1)] [and] [(5.1)]

immediately.

The proof of (5.1) is based on the idea of Bakhvalov in [1] and Novak in [24, 25].


Lemma 5.1. (See [24, Lemma 3].)
(a) Let F ⊂ L1,µ and ψj, j = 1, . . ., 4n, with the following conditions:

(i) the ψj have disjoint supports and satisfy



INTd(ψj) =




[for] [j] [= 1][, . . .,][ 4][n.]
B [d][ ψ][j][(][x][)][w][µ][(][x][)][dx][ ≥] [δ,]





[ran] n [(][F] [)][ ≥] [1]



αj ∈{−1, 1} ⊂ F .
�� 


(ii) F1 :=


Then



j=1

- - [4][n]



αjψj



e [ran]



1
2
.
2 [δn]



(b) We assume that instead of (ii) in statement (a) the property



(ii’) F2 := ± ψj j = 1, . . ., 4n ⊂ F .

Then

     - ��      
[ran]



4 [δ.]



e [ran]




[ran] n [(][F] [)][ ≥] [1]



(ii’) F2 :=



± ψj




By this lemma, we proceed to construct a sequence of functions {ψj} [4] j [n]



By this lemma, we proceed to construct a sequence of functions {ψj}j=1 [satisfy-]

ing the conditions of Lemma 5.1 for F = BXp [r][, where][ X] p [r] [denotes][ W] p,µ [ r] [or][ B] τ [r][(][L][p,µ][),]

1 ≤ p ≤∞, r - (d + 2µ)/p, 0 < τ ≤∞.



p [r][, where][ X] p [r]



p [r] [denotes][ W][ r]



p,µ [ r] [or][ B] τ [r]



For a given n ∈ N, choose a positive integer m satisfying n ≍ m [d], m ≥ 6, and
{xj} [4] j=1 [n] [⊂] [B][(][0][,] [2] [)] [such] [that]




[4] j=1 [n] [⊂] [B][(][0][,] 3 [2]



3 [)] [such] [that]



B(xi, [2]

m [)]



B(xj, [2]




if i = j,
m [) =][ ∅][,]



where B(ξ, r) = x ∈ B [d][ ��] |x − ξ| ≤ r for ξ ∈ B [d] and r - 0.

Let ϕ be a nonnegative C [∞] -function on R [d] supported in B [d] and being equal to

      -       
1 on B(0, [1] 2 [).] [We] [define]



where B(ξ, r) =



x ∈ B [d][ ��] |x − ξ| ≤ r

nonnegative C [∞]


[define]



ϕj(x) = ϕ(m(x − xj)), j = 1, . . ., 4n.



Clearly,


and




[1]

m [)][ ⊂] [B][(][0][,][ 5] 6



supp ϕj ⊂ B(xj, [1]




[j] [= 1][, . . .,][ 4][n,]
6 [)][,]



(5.2) supp ϕi ∩ supp ϕj = ∅, for i = j.


It is easy to verify that




- [�]



(5.3) ∥ϕj∥p,µ ≍




- [�]



B(xj, [1]



m [)]



1/p

|ϕj(x)| [p] dx =

    


B(0, [1]



m [)]



1/p

|ϕ(mx)| [p] dx ≍ m [−][d/p] .

16



We set



α = (α1, · · ·, α4n) ∈ R4n .
�� 


F0 :=



�fα :=



4n


j=1




αj ϕj



j=1



Then we have the following lemma.



Lemma 5.2. If fα ∈ F0, then for r - 0, 1 ≤ p ≤∞, and 0 < τ ≤∞,

(5.4) ∥fα∥Xrp ≲ m [r][−][d/p] ∥α∥l4pn [,]



where X [r]



p,µ [ r] [or] [B] τ [r]



τ [r][(][L][p,µ][)][,] [and]



p [r] [denotes] [W][ r]



∥α∥ℓ4pn [:=]








,



j=1

- - [4][n]



j=1



|αj| [p][�][1][/p], 1 ≤ p < ∞,



max p = ∞.
1≤j≤4n [|][α][j][|][,]



Proof. Indeed, for any fα ∈ F0, it follows from (5.2) and (5.3) that



(5.5) ∥fα∥p,µ ≍ m [−][d/p] ∥α∥ℓ4pn [.]

For a positive integer v - r, by the definition of −Dµ and (5.2), it is easy to verify
that



supp (−Dµ) [v] ϕi



supp (−Dµ) [v] ϕj = ∅, for i = j,




and


which leads to



∥(−Dµ) [v] ϕj∥p,µ ≲ m [2][v][−][d/p],



(5.6) ∥(−Dµ) [v] fα∥p,µ ≲ m [2][v][−][d/p] ∥α∥ℓ4pn [.]

It follows from the Kolmogorov type inequality (see [8, Theorem 8.1]) that



(5.7) ∥(−Dµ) [r/][2] fα∥p,µ ≲ ∥(−Dµ) [v] fα∥



r 2v−r
p,µ2v [∥][f] α [∥] p,µ2v ≲ m [r][−][d/p] ∥α∥ℓ4pn [,]



which combining with (5.5), we obtain (5.4) for Wp,µ [r] [.]

By the fact that


∥fα∥B∞r (Lp,µ) ≲ ∥fα∥Brτ (Lp,µ), 0 < τ < ∞,

it suffices to show (5.4) for Bτ [r][(][L][p,µ][),] [0] [<] [τ] [<] [∞][.] [Since] [E] 2 [j] [(][f][α][)][p,µ] [≤∥][f][α][∥][p,µ] [for]

any j ≥ 0, by (5.4) we have




[τ] p,µ [≍] [m][(][r][−][d/p][)][τ] [∥][α][∥] ℓ [τ]




[j]




≍ m [rτ] ∥fα∥ [τ]



p,µ



2 [jrτ]

2 [j] <m




[j]




2 [j] <m



τ
2 [jr] E2j (fα)p,µ ≤∥fα∥ [τ]

- 



[∥][α][∥]

(5.8) ≍ m ∥fα∥p,µ [≍] [m] ℓ [4] p [n][.]



Choose a positive number υ - r, by (2.4) we obtain for any j ≥ 0,

E2j (fα)p,µ ≲ 2 [−][jυ] ∥fα∥Wp,µ υ [,]



which combining with (5.4) for W [r]



with (5.4) for Wp,µ [r] [,] [we] [get]

τ
2 [jr] E2j (fα)p,µ ≤∥fα∥ [τ] Wp,µ [υ]

[j] ≥m

- - 


p,µ [υ] [≲] [m][(][r][−][d/p][)][τ] [∥][α][∥] ℓ [τ]



Wp,µ [υ]



2 [j][(][r][−][υ][)][τ]

2 [j] ≥m




[j] ≥




2 [j] ≥m



τ
2 [jr] E2j (fα)p,µ ≤∥fα∥ [τ]

- 


≍ m [(][r][−][υ][)][τ] ∥fα∥ [τ]




[∥][α][∥]

(5.9) ≍ m ∥fα∥Wp,µ [υ] [≲] [m] ℓ [4] p [n][.]



W [υ]

17



It follows from (5.5), (5.8), and (5.9) that



j=0

- - [∞]



∥f ∥Brτ(Lp,µ) := ∥f ∥p,µ +



j=0



τ 1/τ
2 [jr] E2j (fα)p,µ ≲ m [r][−][d/p] ∥α∥ℓ4pn [.]

- - 


This completes the proof of Lemma 5.2. 


Finally we turn to prove (5.1).


Proof of (5.1).

First we consider the case 2 ≤ p ≤∞. By the fact that



X [r]



∞ [r] [⊂] [X] p [r]



p [,] 2 ≤ p ≤∞,



it suffices to consider the case p = ∞. It follows from (5.4) that when αj ∈
{−1, 1}, j = 1, . . ., 4n,

∥fα∥X∞r ≲ m [r] ∥α∥ℓ4∞n [≲] [m][r][.]

Hence, there exists a positive constant C1 such that C1m [−][r] fα ∈ BX∞ [r] [.] [Set]

ψj(x) := C1m [−][r] ϕj(x), j = 1, . . ., 4n.


We have



F1 :=



j=1

- - [4][n]



αjψj



αj ∈{−1, 1}, j = 1, . . ., 4n ⊂ BX∞ [r] [.]
�� 


j=1



It follows from (5.3) that



INTd(ψj ) =








[≍] [m][−][r][−][d][,]
B [d][ ψ][j][(][x][)][w][µ][(][x][)][dx][ =][ C][1][m][−][r][∥][ϕ][j][∥][1][,µ]



Applying Lemma 5.1 (a) we obtain for 2 ≤ p ≤∞,



(5.10) e [ran]




[ran] n [(][BX] p [r]



p [r][)][ ≥] [e][ran] n




[ran] n [(][BX] [r]



d

∞ [r] [)][ ≳] [m][−][r][−][d][n][1][/][2] [≍] [n][−] [r]



d [r] [−] [1] 2



2
.



Next we consider the case 1 ≤ p < 2. It follows from (5.4) that

∥± ϕj∥Xrp ≲ m [r][−][d/p] .

Hence, there exists a positive constant C2 such that

ψj(x) := C2m [−][r][+][d/p] ϕj(x) ∈ BXp [r][,] [j] [= 1][, . . .,][ 4][n.]

We have

F2 := {±ψj : j = 1, . . ., 4n} ⊂ BXp [r][.]

It follows from (5.3) that



INTd(ψj) =








[≍] [m][−][r][+][d/p][−][d][.]
B [d][ ψ][j][(][x][)][w][µ][(][x][)][dx][ =][ C][2][m][−][r][+][d/p][∥][ϕ][j][∥][1][,µ]



Applying Lemma 5.1 (b), we obtain for 1 ≤ p < 2,



e [ran]




[ran] n [(][BX] p [r]



d

p [r][)][ ≳] [m][−][r][+][d/p][−][d] [≍] [n][−] [r]



d [r] [+][ 1] p



p [−][1],



which combining with (5.10), gives the lower bounds of e [ran]




[ran] n [(][BX] p [r]



combining with (5.10), gives the lower bounds of e [ran] n [(][BX] p [r][)] [for] [1][ ≤] [p][ ≤∞][.]

This completes the proof of (5.1). 


Acknowledgment Jiansong Li and Heping Wang were supported by the National
Natural Science Foundation of China (Project no. 11671271).

18


References


[1] N. S. Bakhvalov, On approximate computation of integrals, Vestnik MGV, Ser. Math. Mech.

Aston. Phys. Chem. 4 (1959) 3-18.

[2] N. S. Bakhvalov, On a rate of convergence of indeterministic integration processes within the

functional classes Wp [l][,] [Theory] [Probab.] [Appl.] [7] [(1962)] [226-227.]

[3] N. S. Bakhvalov, On the optimality of linear methods for operator approximation in convex

classes of functions, USSR Computational Mathematics and Mathematical Physics, 11 (1971)
244-249.

[4] J. S. Brauchart, K. Hesse, Numerical integration over spheres of arbitrary dimension, Constr.

Approx. 25 (1) (2007) 41-71.

[5] V. A. Bykovskii, On the correct order of the error of optimal cubature formulas in spaces

with dominant derivative, and on quadratic deviations of grids. Akad. Sci. USSR, Vladivostok,
Computing Center Far-Eastern Scientific Center, 1985.

[6] F. Dai, H. Wang, Optimal cubature formulas in weighted Besov spaces with A∞ weights on

multivariate domains, Constr. Approx. 37 (2013) 167-194.

[7] F. Dai, Y. Xu, Approximation Theory and Harmonic Analysis on Spheres and Balls, Springer,

2013.

[8] Z. Ditzian, Fractional derivatives and best approximation, Acta Math. 81 (4) (1998) 323-348.

[9] L. Duan, P. Ye, Integration over the sphere S [d][−][1] on Besov classes in different settings,

Preprint.

[10] V. V. Dubinin, Cubature formulas for classes of functions with bounded mixed difference.

Math. Sb. 183 (7) (1992) 23-34.

[11] V. V. Dubinin, Cubature formulas for Besov classes, Izv. Ross. Akad. Nauk Ser. Math. 61

(2) (1997) 27-52.

[12] D. Dung, T. Ullrich, Lower bounds for the integration error for multivariate functions with

mixed smoothness and optimal Fibonacci cubature for functions on the square, Math. Nachr.
288 (7) (2015) 743-762.

[13] G. Fang, P. Ye, Complexity of deterministic and randomized methods for multivariate inte
gration problems for the class H [p] (Id), IMA J. Numer. Anal. 25 (3) (2005) 473-485.

[14] K. K. Frolov, Upper bounds on the error of quadrature formulas on classes of functions,

Doklady Akademy Nauk USSR, 231 (1976) 818-821.

[15] S. Heinrich, Random approximation in numerical analysis, Appl. Math. 150 (1994) 123-171.

[16] K. Hesse, I. H. Sloan, Hyperinterpolation on the sphere, in: “Frontiers in Interpolation and

Approximation (Dedicated to the memory of Ambikeshwar Sharma)” (editors: N.K. Govil,
H.N. Mhaskar, R.N. Mohapatra, Z. Nashed, J. Szabados), Chapman & Hall/CRC, 2006 pp.
213-248.

[17] K. Hesse, A lower bound for the worse-case cubature error on sphere of arbitrary dimension,

Numer. Math. 103 (2006) 413-433.

[18] K. Hesse, H. N. Mhaskar, I. H. Sloan, Quadrature in Besov spaces on the Euclidean sphere,

J. Complexity 23 (2007) 528-552.

[19] D. Krieg, E. Novak, A universal algorithm for multivariate integration, Found. Comput.

Math. 17 (4) (2017) 895-916.

[20] G. Kyriazis, P. Petrushev, Y. Xu, Decomposition of weighted Triebel-Lizorkin and Besov

spaces on the ball, Proc. London Math. Soc. 97 (2008) 477-513.

[21] Jiansong Li, Heping Wang, Weighted ℓq approximation problems on the ball and on the

sphere, preprint.

[22] Jingyu Li, On Filtered Polynomial Approximation on the Unit Ball, Master Thesis, Capital

Normal University, 2018.

[23] G.G. Lorentz, Approximation of Functions. Holt, Rinehart and Winston, New York, 1966.

[24] E. Novak, Stochastic properties of quadrature formulas, Numer. Math. 53 (1988) 609-620.

[25] E. Novak, Deterministic and Stochastic Error Bound in Numerical Analysis, Springer, Berlin,

1988.

[26] E. Novak, Some results on the complexity of numerical integration. Monte Carlo and quasi
Monte Carlo methods, Springer Proc. Math. Stat. 163 (2016) 161-183.

[27] V. K. Nguyen, M. Ullrich, T. Ullrich, Change of variable in spaces of mixed smoothness and

numerical integration of multivariate functions on the unit cube, Constr. Approx. 46 (2017)
69-108.

19


[28] P. Petrushev, Y. Xu, Localized polynomial frames on the ball, Constr. Approx. 27 (2008)

121-148.

[29] M. Reimer, Hyperinterpolation on the sphere at the minimal projection order, J. Approx.

Theory 104 (2) (2000) 272-286.

[30] I. H. Sloan, R. S. Womersley, Filtered hyperinterpolation: a constructive polynomial approx
imation on the sphere, GEM Int. J. Geomath. 3 (1) (2012) 95-117.

[31] M. M. Skriganov, Constructions of uniform distributions in terms of geometry of numbers,

St. Petersburg Math. J. 6 (1995) 635-664.

[32] V. N. Temlyakov, On a way of obtaining lower estimates for the error of quadrature formulas,

Math. USSR Sb. Russian, 181 (1990) 1403-1413. English translation: Math. USSR Sbornik,
71 (1992) 247-257.

[33] J. F. Traub, G. W. Wasilkowski, H. Wo´zniakowski, Information-Based Complexity, Academic

Press, New York, 1988.

[34] M. Ullrich, T. Ullrich, The role of Frolov’s cubature formula for functions with bounded

mixed derivative, SIAM J. Numer. Anal. 54 (2) (2016) 969-993.

[35] M. Ullrich, A Monte Carlo method for integration of multivariate smooth functions, SIAM

J. Numer. Anal. 55 (3) (2017) 1188-1200.

[36] H. Wang, Quadrature formulas for classes of functions with Bounded mixed derivative or

difference. Science in China (Series A) 40 (5) (1997) 429-495.

[37] H. Wang, Optimal lower estimates for the worst case quadrature error and the approximation

by hyperinterpolation operators in the Sobolev space setting on the sphere, Int. J. Wavelets
Multiresolut. Inf. Process. 7 (6) (2009) 813-823.

[38] H. Wang, I. H. Sloan, On filtered polynomial approximation on the sphere, J. Fourier Anal.

Appl. 23 (4) (2017) 863-876.

[39] H. Wang, Y. Zhang, Optimal randmized quadrature for Sobolev classes on the sphere,

preprint.

[40] H. Wang, Z. Huang, C. Li, L. Wei, On the norm of the hyperinterpolation operator on the

unit ball, J. Approx. Theory 192 (2015) 132-143.

[41] Y. Xu, Summability of Fourier orthogonal series for Jacobi weight on a ball in R [d], Trans.

Amer. Math. Soc. 351 (1999) 2439-2458.

[42] Y. Xu, Weighted approximation of functions on the unit sphere, Constr. Approx. 21 (2005)

1-28.

[43] P. Ye, Computational complexity of the integration problem for anisotropic classes, Adv.

Comput. Math. 23 (4) (2005) 375392.


School of Mathematical Sciences, Capital Normal University, Beijing 100048, China
Email address: 2210501007@cnu.edu.cn


School of Mathematical Sciences, Capital Normal University, Beijing 100048, China
Email address: wanghp@cnu.edu.cn

