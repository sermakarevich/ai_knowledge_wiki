# OPTIMAL RANDOMIZED QUADRATURE FOR WEIGHTED SOBOLEV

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
