# Lemma 4.1. Let 1 ≤ p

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
