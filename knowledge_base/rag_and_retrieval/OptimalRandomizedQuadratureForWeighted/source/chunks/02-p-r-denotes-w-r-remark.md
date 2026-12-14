# p [r] [denotes] [W][ r] Remark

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
