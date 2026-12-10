# _Choose_ _measurable,_ _deterministically_ _tie-broken_ _maximizers_ _wX_

_Choose_ _measurable,_ _deterministically_ _tie-broken_ _maximizers_ _wX_ _[⋆]_ [(] _[x]_ [)] _[∈]_ [arg max] _[w][ µ][w]_ [(] _[x]_ [)] _[and]_

_w_ _[⋆]_ [(] _[z]_ [)] _[ ∈]_ [arg max] _[w]_ [ E][[] _[µ][w]_ [(] _[X]_ [)] _[ |][ Z]_ [=] _[ z]_ []] _[.]_ _[Then]_

_Z_ _[⋆]_ [(] _[z]_ [)] _[ ∈]_ [arg max] _[w]_ [ E][[] _[µ][w]_ [(] _[X]_ [)] _[ |][ Z]_ [=] _[ z]_ []] _[.]_ _[Then]_

_X_ _[⋆]_ _[−]_ _[V]_ _Z_ _[⋆]_

_X_ _[⋆]_ [(] _[X]_ [)][(] _[X]_ [)] _[ −]_ _[µ][w]_ _Z_ _[⋆]_

_V_ _[⋆]_

_Z_ [=][ E][[] _[µ]_ _w_ _[⋆]_

_Z_ _[⋆]_ [(] _[Z]_ [)][(] _[X]_ [)]] _[.]_ (24)

_The pointwise workflow margin_

_X_ _[⋆]_ [(] _[X]_ [)][(] _[X]_ [)] _[ −]_ max
_w_ = _w_ _[⋆]_ [(]

Γ( _X_ ) = _µw_ _[⋆]_

(25)
_X_ _[⋆]_ [(] _[X]_ [)] _[ µ][w]_ [(] _[X]_ [)]

_is nonnegative and zero at a tie._ _Every randomized router satisfies_

_f_ ( _w_ _| Z_ )

- _µw_ _[⋆]_

(26)

_V_ _[⋆]_

��

_X_ _[−]_ _[V]_ [ (] _[f]_ [;] _[ Z]_ [) =][ E]

_X_ _[⋆]_ [(] _[X]_ [)][(] _[X]_ [)] _[ −]_ _[µ][w]_ [(] _[X]_ [)]

_w∈S_

_≥_ E[Γ( _X_ )(1 _−_ _f_ ( _wX_ _[⋆]_ [(] _[X]_ [)] _[ |][ Z]_ [))]] _[.]_ (27)

_In particular,_

_V_ _[⋆]_

_X_ _[⋆]_ _[−]_ _[V]_ _Z_ _[⋆]_

_Z_ _[⋆]_ _[≥]_ [E][[Γ(] _[X]_ [)] **[1]** _[{][w][⋆]_

_X_ _[⋆]_ [(] _[X]_ [)][ =] _[ w]_ _Z_ _[⋆]_

_VX_ _[−]_ _[V]_ _Z_ _[≥]_ [E][[Γ(] _[X]_ [)] **[1]** _[{][w]_ _X_ [(] _[X]_ [)][ =] _[ w]_ _Z_ [(] _[Z]_ [)] _[}]_ []] _[.]_ (28)

_Thus aliasing incurs positive loss when it changes the optimal action on a positive-probability set_

_with a positive margin._

_Proof._ Conditioning on _Z_ makes _V_ ( _f_ ; _Z_ ) a convex combination of the conditional utilities; its
maximum is attained by _wZ_ _[⋆]_ [.] [Conditional Jensen applied to the maximum gives Eq. 23.] [The tower]

property gives Eq. 24. Averaging action-specific losses gives Eq. 26; every nonoptimal action loses at
least Γ( _X_ ). Substituting _wZ_ _[⋆]_ [yields Eq. 28.]

52

Under review as a conference paper at ICLR 2027

These statements allow arbitrary effect heterogeneity within deficiency classes. To quantify overlap,
let _C_ _[⋆]_ = _wX_ _[⋆]_ [(] _[X]_ [)][ and define]

Λ _i_ ( _B_ ) = E[Γ( _X_ ) **1** _{C_ _[⋆]_ = _wi,_ _Z_ _∈_ _B}_ ] _,_ _B_ _⊆Z._ (29)

_i_ [Λ] _[i]_ [,] _[ℓ][i]_ [=] [dΛ] _[i][/]_ [d] _[ν]_ [,] [and] _[ω][i]_ [=] [Λ] _[i]_ [(] _[Z]_ [)] [=] [E][[Γ(] _[X]_ [)] **[1]** _[{][C][⋆]_ [=] _[w][i][}]_ []][.] [For] _[ω][i]_ _[>]_ [0][,] _[Q]_ [Γ] _i_

Write _ν_ = [�]

Write _ν_ = [�] _i_ [Λ] _[i]_ [,] _[ℓ][i]_ [=] [dΛ] _[i][/]_ [d] _[ν]_ [,] [and] _[ω][i]_ [=] [Λ] _[i]_ [(] _[Z]_ [)] [=] [E][[Γ(] _[X]_ [)] **[1]** _[{][C]_ [=] _[w][i][}]_ []][.] [For] _[ω][i]_ _[>]_ [0][,] _[Q]_ _i_ [=]

Λ _i/ωi_ is the normalized margin-weighted law of _Z_ in class _wi_ .

**Corollary 1** (Heterogeneity-robust overlap floor) **.** _Every randomized Z-measurable router satisfies_

_ℓi_ ( _z_ ) _−_ max _ℓi_ ( _z_ )

_i_

��

_i_

_VX_ _[⋆]_ _[−]_ _[V]_ [ (] _[f]_ [;] _[ Z]_ [)] _[ ≥]_

_Z_

d _ν_ ( _z_ ) (30)

_≥_ max

_i<j_

_Z_

min _{ℓi_ ( _z_ ) _, ℓj_ ( _z_ ) _}_ d _ν_ ( _z_ ) (31)

_≥_ max

_i<j_
_ωiωj_ _>_ 0

�1 _−_ TV( _Q_ [Γ] _i_ _[, Q]_ _j_ [Γ]

min _{ωi, ωj}_

_j_ [)]

- _._ (32)

_The last maximum is zero if no eligible pair exists._ _No constant-margin or independence assumption_

_between_ Γ( _X_ ) _and Z_ _is required._

_Proof._ Set _ηi_ ( _z_ ) = _f_ ( _wi_ _| z_ ). The margin-weighted regret is

- ( [�]

_i_ _[ℓ][i][ −]_ [�] _i_

_Proof._ Set _ηi_ ( _z_ ) = _f_ ( _wi_ _| z_ ). The margin-weighted regret is ( [�] _i_ _[ℓ][i][ −]_ [�] _i_ _[η][i][ℓ][i]_ [) d] _[ν]_ [.] [Since] _[ η]_ [ lies]

in the probability simplex, [�] _i_ _[η][i][ℓ][i]_ _[≤]_ [max] _[i][ ℓ][i]_ [,] [while] [�] _k_ _[ℓ][k]_ _[−]_ [max] _[k][ ℓ][k]_ _[≥]_ [min] _[{][ℓ][i][, ℓ][j][}]_ [for] [every]

_i_ _[η][i][ℓ][i]_ _[≤]_ [max] _[i][ ℓ][i]_ [,] [while] [�]

[Γ] _i_ _[,]_ [ d] _[Q]_ _j_ [Γ]

in the probability simplex, [�] _i_ _[η][i][ℓ][i]_ _[≤]_ [max] _[i][ ℓ][i]_ [,] [while] [�] _k_ _[ℓ][k]_ _[−]_ [max] _[k][ ℓ][k]_ _[≥]_ [min] _[{][ℓ][i][, ℓ][j][}]_ [for] [every]

pair. Finally, if _ωi_ _≤_ _ωj_, min _{ωi_ d _Q_ [Γ] _i_ _[, ω][j]_ [d] _[Q]_ _j_ [Γ] _[}]_ _[≥]_ _[ω][i]_ [ min] _[{]_ [d] _[Q]_ [Γ] _i_ _[,]_ [ d] _[Q]_ _j_ [Γ] _[}]_ [.] [Integration yields the l][ast]

[Γ] _i_ _[, ω][j]_ [d] _[Q]_ _j_ [Γ]

[Γ] _j_ _[}]_ _[≥]_ _[ω][i]_ [ min] _[{]_ [d] _[Q]_ [Γ] _i_

pair. Finally, if _ωi_ _≤_ _ωj_, min _{ωi_ d _Q_ [Γ] _i_ _[, ω][j]_ [d] _[Q]_ _j_ [Γ] _[}]_ _[≥]_ _[ω][i]_ [ min] _[{]_ [d] _[Q]_ [Γ] _i_ _[,]_ [ d] _[Q]_ _j_ [Γ] _[}]_ [.] [Integration yields the l][ast]

inequality; the other ordering is symmetric.

Define the Bayes error for predicting _C_ _[⋆]_ from _Z_ as _ε_ [Bayes] _Z_ = 1 _−_ E[max _w_ Pr( _C_ _[⋆]_ = _w_ _| Z_ )]. Then

[ _a_ ]+ = max _{a,_ 0 _}._ (33)
+ _[,]_

_X_ _[⋆]_ _[−]_ _[V]_ _Z_ _[⋆]_

_γ>_ 0

_V_ _[⋆]_

_Z_ _[≥]_ [sup]

_γ_

_ε_ [Bayes]

_Z_ _−_ Pr _{_ Γ( _X_ ) _< γ}_

Indeed, Eq. 28 is at least _γ_ times the routing-error probability minus _γ_ Pr _{_ Γ( _X_ ) _< γ}_ ; the error of
_wZ_ _[⋆]_ [is no smaller than the Bayes error.]

**Corollary 2** (Pairwise aliasing floor) **.** _For each optimal-workflow label with πi_ = Pr( _C_ _[⋆]_ = _wi_ ) _>_ 0 _,_
_let_ _Pi_ = _PZ|C⋆_ = _wi_ _and_ _assume_ Γ( _X_ ) _≥_ _γi_ _>_ 0 _almost_ _surely_ _conditional_ _on_ _C_ _[⋆]_ = _wi._ _Every_
_randomized Z-measurable router satisfies_

_V_ _[⋆]_

_i<j_

_X_ _[−]_ _[V]_ [ (] _[f]_ [;] _[ Z]_ [)] _[ ≥]_ [max]

�1 _−_ TV( _Pi, Pj_ )� min _{πiγi, πjγj}._ (34)

_For_ _two_ _equally_ _likely_ _labels_ _with_ _common_ _lower_ _margin_ _γ,_ _this_ _is_ _VX_ _[⋆]_ _[−]_ _[V]_ [ (] _[f]_ [;] _[ Z]_ [)] _[≥]_ _γ_ 2 [(1] _[−]_

TV( _P_ 1 _, P_ 2)) _._

_Proof._ Let _αi_ = Pr _f_ ( _f_ ( _Z_ ) = _wi_ _|_ _C_ _[⋆]_ = _wi_ ). The margin assumption gives _VX_ _[⋆]_

_Proof._ Let _αi_ = Pr _f_ ( _f_ ( _Z_ ) = _wi_ _|_ _C_ _[⋆]_ = _wi_ ). The margin assumption gives _VX_ _[⋆]_ _[−]_ _[V]_ [ (] _[f]_ [;] _[ Z]_ [)] _[≥]_

_i_ _[π][i][γ][i][α][i]_ [.] [For any pair,] _[ q][i]_ [(] _[z]_ [) =] _[ f]_ [(] _[w][i]_ _[|][ z]_ [)][ obeys] _[ f]_ [(] _[w][j]_ _[|][ z]_ [)] _[ ≤]_ [1] _[ −]_ _[q][i]_ [(] _[z]_ [)][, so]

(1 _−_ _αi_ ) + (1 _−_ _αj_ ) _≤_ E _Piqi_ + E _Pj_ (1 _−_ _qi_ ) _≤_ 1 + TV( _Pi, Pj_ ) _._

Thus _αi_ + _αj_ _≥_ 1 _−_ TV( _Pi, Pj_ ). Weighting by min _{πiγi, πjγj}_ and maximizing over pairs proves
the claim.

_Remark_ 1 (Why class-average margins are insufficient) _._ Let Sig _∈{_ 0 _,_ 1 _}_ be uniform within two
equally likely deficiency classes, giving identical signal laws and zero total variation. Set

_g_ 1(0) = 0 _._ 4 _,_ _g_ 1(1) = _−_ 0 _._ 1 _,_ _g_ 2(0) = _−_ 0 _._ 1 _,_ _g_ 2(1) = 0 _._ 4 _,_

where _g_ 1 = _µo_ 1 _−_ _µo_ 2 in _D_ 1 and _g_ 2 = _µo_ 2 _−_ _µo_ 1 in _D_ 2. Both class means are 0 _._ 15; substituting
them for lower margins would incorrectly give a floor of 0 _._ 075. Yet _f_ (0) = _o_ 1, _f_ (1) = _o_ 2 selects
the better repair in both classes, with zero oracle regret and loss _−_ 0 _._ 05 relative to the class-constant
prescription. A positive class mean therefore cannot replace the conditional lower margin.

53

Under review as a conference paper at ICLR 2027

**Proposition 3** (Diagnostic-class bound under limited reversals) **.** _Let D_ _∈{D_ 1 _, D_ 2 _} have masses_
_π_ 1 _, π_ 2 _and distinct prescriptions o_ 1 _, o_ 2 _._ _Define_

_g_ 1( _u_ ) = E[ _µo_ 1( _X_ ) _−_ _µo_ 2( _X_ ) _| D_ 1 _,_ Sig = _u_ ] _,_ (35)
_g_ 2( _u_ ) = E[ _µo_ 2( _X_ ) _−_ _µo_ 1( _X_ ) _| D_ 2 _,_ Sig = _u_ ] _._ (36)

_Suppose measurable sets Gi_ _satisfy_

Pr(Sig _∈/_ _Gi_ _| Di_ ) _≤_ _εi,_ _gi_ ( _u_ ) _≥_ _γi_ _>_ 0 _on Gi,_ _gi_ ( _u_ ) _≥−Mi_ _everywhere._ (37)

_For every randomized rule f_ : Sig _�→{o_ 1 _, o_ 2 _},_

2

_LD_ ( _f_ ) := 

_i_ =1

_πi_ E[ _µoi_ ( _X_ ) _−_ _µf_ (Sig)( _X_ ) _| Di_ ] (38)

_≥_ �1 _−_ TV( _P_ Sig _|D_ 1 _, P_ Sig _|D_ 2)� min _{π_ 1 _γ_ 1 _, π_ 2 _γ_ 2 _} −_

2

- _πi_ ( _γi_ + _Mi_ ) _εi._ (39)

_i_ =1

_Since U_ _∈_ [ _−λ,_ 1] _, one may take Mi_ = 1 + _λ._ _Unlike oracle regret, LD_ ( _f_ ) _compares with class-_
_constant prescriptions and can be negative._

_Proof._ With _αi_ = Pr _f_ ( _f_ (Sig) = _oi_ _| Di_ ), binary choice gives

_LD_ ( _f_ ) =

_i_

_πi_ E[ _gi_ (Sig) **1** _{f_ (Sig) = _oi} | Di_ ] _._

Splitting over _Gi_ and its complement bounds each expectation below by _γiαi −_ ( _γi_ + _Mi_ ) _εi_ . Apply
the binary testing inequality _α_ 1 + _α_ 2 _≥_ 1 _−_ TV( _P_ Sig _|D_ 1 _, P_ Sig _|D_ 2), as in Corollary 2, and weight by
min _{π_ 1 _γ_ 1 _, π_ 2 _γ_ 2 _}_ .

The class-average contrasts in Table 17 do not identify the conditional margins or reversal probabilities
required by these bounds. Appendix C.2.2 evaluates empirical best-workflow prediction; its finiterollout labels and readout accuracies are empirical diagnostics rather than estimates of oracle regret
bounds.

E EXACT-MATCH COUNTS

Table 40: **Primary-run general-domain EM counts.** Each benchmark has 1,000 questions; _k_ is the
number of exact matches. Macro EM is the unweighted mean over the fve benchmarks.

Method NQ _k_ HotpotQA _k_ 2Wiki _k_ TriviaQA _k_ MuSiQue _k_ Macro EM

Direct Inference 152 91 79 356 26 0.141
Standard RAG 272 150 166 481 67 0.227
Bare protocol 412 393 409 497 102 0.363
IRCoT 402 388 403 526 76 0.359
Adaptive-RAG 390 364 372 516 69 0.342
CRAG 420 398 412 537 90 0.371
SeaKR 416 389 400 523 83 0.362
Search-R1 436 415 425 606 169 0.410
DeepRAG-RLon 434 434 485 628 186 0.433
HiPRAG 464 454 479 623 218 0.448
CW-GRPO 460 459 482 622 222 0.449
REMEDY-RAG 482 487 490 607 250 0.463
REMEDY-RAG+RL 499 522 502 641 266 0.486

54

Under review as a conference paper at ICLR 2027

Table 41: **Additional seeded general-domain EM counts.** Each benchmark has 1,000 questions; _k_
is the number of exact matches. Macro EM is the unweighted mean over the fve benchmarks.

Method Run NQ _k_ HotpotQA _k_ 2Wiki _k_ TriviaQA _k_ MuSiQue _k_ Macro EM

SeaKR 2 415 395 408 525 90 0.3666
3 411 387 399 524 71 0.3584

HiPRAG 2 460 455 474 618 215 0.4444
3 472 462 485 620 214 0.4506

CW-GRPO 2 450 452 464 611 202 0.4358
3 466 459 487 622 223 0.4514

REMEDY-RAG 2 489 480 499 603 253 0.4648
3 488 488 491 605 243 0.4630

REMEDY-RAG+RL 2 495 509 488 631 255 0.4756
3 491 516 496 636 256 0.4790

Table 42: **Primary-run** **transfer** **EM** **counts.** Sample sizes are 500 for OTT-QA and 342 for
MedHop; _k_ is the number of correct answers. Scores are rounded to three decimals.

Method OTT-QA _k_ OTT-QA EM MedHop _k_ MedHop EM

Direct Inference 65 0.130 40 0.117
Standard RAG 111 0.222 67 0.196
Bare protocol 116 0.232 70 0.205
IRCoT 123 0.246 72 0.211
Adaptive-RAG 126 0.252 71 0.208
CRAG 131 0.262 77 0.225
SeaKR 137 0.274 81 0.237
Search-R1 153 0.306 90 0.263
DeepRAG-RLon 160 0.320 94 0.275
HiPRAG 167 0.334 97 0.284
CW-GRPO 169 0.338 98 0.287
REMEDY-RAG 188 0.376 107 0.313
REMEDY-RAG+RL 196 0.392 112 0.327

Table 43: **Complete bare-protocol per-benchmark score ledger.** F1 uses the benchmark’s tokenlevel scoring rule, while EM and its integer count are reproduced from the primary-run ledgers above.
This table supplies the per-benchmark F1 values for all five general-domain benchmarks and both
direct-transfer benchmarks under the shared bare action protocol.

Benchmark F1 EM count EM

NQ 0.450 412/1000 0.412
HotpotQA 0.439 393/1000 0.393
2WikiMultiHopQA 0.455 409/1000 0.409
TriviaQA 0.526 497/1000 0.497
MuSiQue 0.123 102/1000 0.102
OTT-QA 0.268 116/500 0.232
MedHop 0.233 70/342 0.205

F LIMITATIONS
