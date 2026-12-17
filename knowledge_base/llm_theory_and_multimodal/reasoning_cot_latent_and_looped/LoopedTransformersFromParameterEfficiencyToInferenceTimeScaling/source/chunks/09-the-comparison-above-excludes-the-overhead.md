# The comparison above excludes the overhead

The comparison above excludes the overhead of a separate
probe. Even a policy that uses a signal already available in
the model may have to do extra work. In multiple-choice
scoring, the lengths of the prompt and candidate answers
are known in advance. To judge its confidence, however,
the model must first score the candidates (Lu et al., 2026c,
Sec. 4.6). How much is this information worth if the model
can reuse the first pass? How does that value change if it
must start again?

We return to the [question-level](https://github.com/Muuzzziiy/cql-handoff/tree/75b52dbfdb160eb5da59b7e7897bbeb0bb16ec91) records released by Mu &
Wang (2026, Sec. 7). In Section 5.2 we compared two versions of a question. Here we hold the wording fixed and
compare policies for choosing a depth. We use the unmodified predictions for all scored questions before the authors
select errors for intervention.

39

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**

**(a) Accuracy (%)** **(b) Gap rule minus each baseline (percentage points)**

|Ouro Sample n R=1 R=3 Gap rule|Col2|Unif|form r|rando|om|Col7|Col8|Col9|Sh|hortes|st firs|st|Col14|Col15|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|1.4B<br>2Wiki<br>644<br>75.9<br>91.5<br>**89.1**|||||||||||||||
|1.4B<br>2Wiki<br>644<br>75.9<br>91.5<br>**89.1**|||||||||||||||
|1.4B<br>2Wiki<br>644<br>75.9<br>91.5<br>**89.1**|||||||||||||||
|1.4B<br>MuSiQue<br>461<br>81.6<br>95.9<br>**94.4**|||||||||||||||
|1.4B<br>MuSiQue<br>461<br>81.6<br>95.9<br>**94.4**|||||||||||||||
|1.4B<br>MuSiQue<br>461<br>81.6<br>95.9<br>**94.4**|||||||||||||||
|2.6B<br>2Wiki<br>644<br>79.8<br>92.5<br>**91.3**|||||||||||||||
|2.6B<br>2Wiki<br>644<br>79.8<br>92.5<br>**91.3**|||||||||||||||
|2.6B<br>MuSiQue<br>461<br>87.2<br>97.0<br>**96.3**|||||||||||||||
|2.6B<br>MuSiQue<br>461<br>87.2<br>97.0<br>**96.3**|||||||||||||||
|2.6B<br>2Wiki_∗_<br>646<br>77.7<br>93.7<br>**90.9**|||||||||||||||
|2.6B<br>2Wiki_∗_<br>646<br>77.7<br>93.7<br>**90.9**|||||||||||||||
|2.6B<br>2Wiki_∗_<br>646<br>77.7<br>93.7<br>**90.9**|||||||||||||||

Reuse first pass Repeat first pass

_−_ 4 0 4 8 _−_ 4 0 4 8

_Figure 10._ **Depth allocation by first-pass confidence on two-hop questions.** We reanalyze predictions released by Mu & Wang (2026,

Sec. 7). (a) The gap rule assigns three passes to the half of the questions with the smallest gaps between the top two first-pass scores
and one pass to the rest. Both models use the same initial samples of 2WikiMultiHopQA (2Wiki) and MuSiQue. The asterisk marks
an additional sample. (b) For each comparison we match the baseline to the gap rule’s expected number of block evaluations across
positions. Circles assume that computation resumes from the first pass. Squares include the cost of running all three passes again, as in
the released implementation. Bars give pointwise 95% paired bootstrap intervals over questions.

**Paired predictions and allocation rule.** The initial sample pairs predictions from Ouro-1.4B and Ouro-2.6B on
the same questions. It includes 644 development questions
from 2WikiMultiHopQA (Ho et al., 2020) and 461 from the
answerable training split of MuSiQue (Trivedi et al., 2022).
The larger model also answered 646 additional 2WikiMultiHopQA questions. For each original two-hop prompt, the
records give the mean log probability per token for each of
four candidate answers at one and three passes.

We measure confidence by the gap between the two highest
first-pass scores, adapting the margin in CALM (Schuster
et al., 2022, Sec. 3.5) to complete answers. Within each
sample and checkpoint, we give three passes to the half of
the questions with the smallest gaps. The rest keep their
first-pass answer. Questions tied at the cutoff share the remaining allocation equally. For an odd sample size and a
unique median, the median question continues with probability one-half. The rule requires the first-pass scores of the
whole batch but no answer labels.

**Matching** **computational** **budgets.** Half the questions
need not account for half the work. Let _wi_ count the positions needed to score all four candidates for question _i_ in
one pass. The model processes the prompt separately for
each of the four candidates. A candidate of length _L_ adds
_L −_ 1 input positions because the last prompt position predicts its first token. All _L_ tokens contribute to the score.

If _si_ is the probability of continuing on question _i_, the expected fraction of positions selected is

We count one application of the recurrent block at one position as a unit of work. This measure omits the cost of the
readout, scheduling overhead, and the effect of sequence
length on attention.

The cost of the gap rule now depends on whether computation can resume from the first pass. With reuse, the model
pays for one pass on every question and two more on the
selected questions. If resuming reproduces the recorded
three-pass predictions, the rule costs 1 + 2 _ρ_ times as much
as scoring every question once. The released implementation runs each depth separately. A selected question then
requires four passes, one to make the decision and three to
obtain the answer. The same selection costs 1 + 3 _ρ_ times
as much as one pass.

We compare the gap rule with two alternatives that can send
a question directly to a three-pass run. A randomized rule
chooses three passes with the same probability _p_ for every question and one pass otherwise, at an expected cost
of 1 + 2 _p_ . A shortest-first rule assigns three passes in order of increasing _wi_, with equal probabilities for ties at the
boundary.

In Figure 10 we first measure the gap rule’s expected work

∑

_._ (21)

_ρ_ =

~~∑~~ _i_ _[s][i][w][i]_

_i_ _[w][i]_

40

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**

on each sample and then give both alternatives that same
budget. For the randomized rule, matching costs requires
_p_ = _ρ_ with reuse and _p_ = 3 _ρ/_ 2 with recomputation. Both
values are feasible in all five comparisons. We also consider
a budget fixed before observing the gaps.

**How much does first-pass confidence help?** The 646 additional questions illustrate why the cost of deciding matters. Three passes correct 110 first-pass errors and introduce seven new ones. The 323 questions with the smallest
gaps contain 90 of the corrections and five of the new errors. Starting with 502 correct answers, the gap rule gives
502 + 90 _−_ 5 = 587, or 90.87%. Those 323 questions account for 50.31% of positions, so the rule costs 2.01 times
as much as a single pass with reuse and 2.51 times as much
with recomputation.

When the first pass can be reused, prioritizing small gaps
gains 5.14 percentage points over random allocation and
2.17 over shortest-first allocation. When the first pass must
be repeated, the gap rule still gives the same answers, but its
competitors can afford to process more questions at depth
three. Its lead over random allocation shrinks to 1.13 points.
The shortest-first rule now gives three passes to about 86%
of questions in expectation and scores 92.41%, ahead of the
gap rule by 1.55 points before rounding.

Across the five comparisons in Figure 10, prioritizing uncertain answers over short inputs gains 2.17 to 3.87 points
when the first pass can be reused. When it must be repeated,
the differences range from _−_ 1 _._ 55 to +0 _._ 47 points. The
shortest-first rule has the higher point estimate for Ouro1.4B on MuSiQue and for Ouro-2.6B on the additional sample.

To estimate the uncertainty in these differences, we drew
10,000 bootstrap samples of questions for each comparison. We kept both depths together and recomputed the
rankings and budgets in each draw. With recomputation,
all five pointwise 95% percentile intervals for the difference
in accuracy (gap minus shortest-first) include zero. On the
additional sample, the interval is [ _−_ 3 _._ 25 _,_ 0 _._ 15] points, compared with [0 _._ 00 _,_ 4 _._ 18] with reuse. The intervals describe
variation across questions conditional on the checkpoints
and candidates. Questions can share evidence, and some
comparisons reuse the same items.

**How** **much** **room** **is** **there** **to** **improve?** A selector with
access to the answer key could solve 612 of the 646 additional questions by choosing a correct prediction whenever
either exit supplies one. The gap rule falls 25 answers short.
It misses 20 of the 110 possible corrections and introduces
five of the seven possible new errors.

Among policies that first score every question once, the
least work needed to reach the ceiling is to continue on just

the 110 correctable items. They account for 16.13% of positions. By the same accounting as above, this requires 1.323
times the work of one pass with reuse or 1.484 times with
recomputation. Reaching either limit requires knowing in
advance which answers would improve.

**Sensitivity to the budget.** Matching costs after selecting
half the questions allows the budget to vary across samples.
A scheduler with a preset budget of twice the cost of one
pass could instead continue on half the _positions_ with reuse
or one-third with recomputation. Selecting whole questions in order of increasing gap and randomizing at the
boundary gives 90.87% accuracy with reuse and 88.39%
with recomputation on the additional sample. The shortestfirst rule achieves 88.70%.

Counting attention work gives long questions more weight.
A sequence of length _m_ has _m_ ( _m_ + 1) _/_ 2 visible query–
key pairs per head under causal attention. We sum this
count across the four candidates and use the result both to
rank questions by cost and to set the budget. When the gap
rule again selects half the questions, it trails the cheapestfirst rule by 0.77 points on the additional sample even with
reuse.

**A** **fixed** **two-pass** **baseline.** A uniform two-pass schedule costs as much in expected position updates as choosing
one or three passes with equal probability. It can give different answers because every question receives the second
update and none receives the third. Only the reformulated
questions in Table 7 have recorded two-pass predictions for
Ouro-2.6B. The original questions have scores at one and
three passes.

We recompute gaps and lengths for the reformulated questions. Two fixed passes score 88.98% on 2WikiMultiHopQA and 96.75% on MuSiQue, compared with 88.28%
and 94.58% for the equal mixtures. At twice the one-pass
budget, the gap rule with reuse gains 4.50 points over two
fixed passes on 2WikiMultiHopQA (95% paired interval

[2 _._ 80 _,_ 6 _._ 52]) and 0.65 points on MuSiQue ([ _−_ 0 _._ 65 _,_ 1 _._ 71]).
With recomputation the differences fall to +2 _._ 77 and _−_ 0 _._ 22
points, respectively.

The choice of baseline matters on MuSiQue. With recomputation, the gap rule yields 445 correct answers in expectation, compared with 436 for the equal mixture and 446
for two fixed passes. The difference of one answer is small
relative to its uncertainty. The released records lack the
two-pass predictions needed to make this comparison on
the original questions.

41

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**

**(a) All positions active**

Key position

**(b) Keys at active positions**

Key position

**(c) First-pass keys**

Key position

6

6

6

4

1

4

1

4

1

2

3

5

2

3

5

2

3

5

1

2

3

4

5

6

1

2

3

4

5

6

1

2

3

4

5

6

![](../images/source-p42-1.png)

**21 query–key pairs**

![](../images/source-p42-2.png)

**6 query–key pairs**

![](../images/source-p42-3.png)

**12 query–key pairs**

Key from pass two Key from pass one

_Figure 11._ **Which keys can each query read on pass two?** Rows represent queries and columns represent keys in a causal model. Each

mark counts one visible query–key pair per head. (a) All six positions update. (b) Only positions 2, 4, and 6 update and supply keys.
(c) The same three queries can read first-pass keys at all positions up to their own. Panels (b) and (c) illustrate the policies of Bae et al.
(2025b).

**8.3. Accounting for work and memory**

Counting attention pairs puts more weight on long questions (Section 8.2). Even for one prompt of length _n_, updating equally many positions can incur different costs. Mean
execution depth determines the number _W_ of position–
layer evaluations in Equation (3). It leaves open how many
keys each query reads, how many experts a token activates,
and how many positions run in parallel.

For cached attention, it helps to distinguish how many key–
value pairs the model stores from how many each query can
read. Suppose each layer has _h_ key–value heads of width
_d_, each scalar occupies _s_ bytes, and each recurrent layer
retains _m_ slots per position. With one slot per position in
each unshared layer, the cache payload for _n_ positions is

_P_ + _Q_ + _Bm_

_._ (22)

_M_ KV = 2 _nhds_

(

)

A second policy keeps all first-pass keys available. The
count is now [∑] _[k]_ _j_ =1 _[i][j]_ [,] [where] _[i][j]_ [is] [the] [original] [one-based]

index of the _j_ th active query. The two counts agree if the
first _k_ positions remain active. If only the last _k_ remain
active, the second policy adds _k_ ( _n −_ _k_ ) pairs.

In Figure 11, positions 2, 4, and 6 of a six-token prompt
remain active. A full second pass would have 21 visible
pairs per head. Restricting both queries and keys to active
positions leaves 1 + 2 + 3 = 6 pairs. Keeping all first-pass
keys gives 2 + 4 + 6 = 12, since queries can still read
positions that have exited. A kernel that processes partially
masked tiles may do more work than either count suggests.
The policies can also change which pass supplies the key at
a position that remains visible under both.

**8.4. Which cached states can be shared?**

**Readout** **depth** **and** **cache** **construction.** The need to
supply keys for later tokens can determine how much work
the decoder performs at an earlier position. Suppose a decoder predicts one token after a single pass and the next after four. The two readout depths sum to five. If later tokens
require a four-pass cache at both positions, however, the
decoder executes the recurrent block eight times. Mishra
et al. (2026, Sec. 3) document this behavior in the Ouro implementation they examined. Using the mean exit depths in
Zhu et al. (2025, Fig. 5) to infer a speedup would overlook
these extra evaluations.

Ragged KV stops updating position _j_ at its exit, so _Rj_ =
_Ej_ . A query at pass _r_ reads the key and value stored for
that position at pass min( _r, Ej_ ) (Mishra et al., 2026, Eq. 7).

The factor of two accounts for keys and values. Following Schwethelm et al. (2026b, App. E.1), the count excludes model weights, allocator padding, workspaces, and
metadata. At fixed depth, storing one slot per recurrent
layer in place of _R_ reduces the payload by a factor of
( _P_ + _Q_ + _BR_ ) _/_ ( _P_ + _Q_ + _B_ ). For _R_ _>_ 1, the reduction

reaches a factor of _R_ only in a fully recurrent stack, since
the unshared layers occupy the same space under both policies.

The number of entries a query reads depends on which positions remain visible. Suppose a causal model updates _k_
of the _n_ prompt positions on a given pass. Under one policy in Mixture-of-Recursions, only active positions supply
keys (Bae et al., 2025b, Sec. 2.2.2). Including each query’s
own key gives _k_ ( _k_ +1) _/_ 2 visible query–key pairs per head.

42

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**

_Table_ _12._ GSM8K accuracy with a full cache or a shared cache at the same depth _R_ . Each slot holds a key and a value for one layer

at one position. Changes are in percentage points (alternative minus full). Prompts, checkpoints, and prompt caching can differ across
studies.

**Model** _R_ **Alternative cache policy** **Full (%)** **Alternative (%)** **Change (pp)**

_Reuse during decoding_ (Zhu et al., 2025, Table 14)
Ouro 4 Reuse keys and values from the last pass. 78.92 78.85 _−_ 0 _._ 07

_Shared slots, greedy decoding, and flexible answer matching_ (Schwethelm et al., 2026b, Table 4)
Ouro-1.4B 4 All passes write to one slot. 78.09 0.23 _−_ 77 _._ 86
Ouro-1.4B 4 Reserve one slot for pass one and another for all later passes. 78.09 72.40 _−_ 5 _._ 69
Huginn-3.5B 16 All passes write to one slot. 30.93 32.52 +1 _._ 59

The two positions in our example now require five block
evaluations in total. On its fourth pass, the second position
still reads the first position’s one-pass state. The freezing
experiment in Section 4.6 illustrates why this substitution
can change a later prediction.

**Reusing a cache slot.** Ragged KV retains the states a position actually computed. Another way to save memory is
to overwrite the same cache entry as the position evolves.
On its first pass, a new token may then read the _last_ key of
an earlier token even if the model was trained to read its
first. Attention weights can change despite identical input
tokens and model parameters.

Whether cache sharing begins during prompt processing
or only during decoding may help explain two apparently
conflicting results for Ouro (Table 12), also discussed by
Lu et al. (2026c, p. 33). In the original study, sharing entries during decoding lowers GSM8K accuracy by just 0.07
points. Extending reuse to prompt processing costs more
than ten points (Zhu et al., 2025, Sec. 5.4.2). In the continuous depth batching study, overwriting a single slot drops
accuracy from 78.09% to 0.23%. Reserving a separate slot
for the first pass restores much of the loss, bringing accuracy to 72.40% (Schwethelm et al., 2026b, App. E.1).

Preserving the prompt entries can still leave a model sensitive to changes during decoding. On Ouro-1.4B-Thinking,
sharing the last pass’s cache without further training reduces AIME 2024 pass@1 from 50.2% to zero even with
the original prompt entries intact (Conchello Vendrell et al.,
2026, App. B, Table 6). To resolve the GSM8K discrepancy, an experiment could vary sharing during prompt processing and decoding independently while fixing the checkpoint, prompts, answer format, and scoring procedure. Inspecting the entries read at the first divergent token could
identify the substitution that changed the prediction.

**Reuse across modalities.** In multimodal decoding, a system can also choose which modality to compress. FoldCache retains selected visual entries while keeping separate text entries for each invocation. On LoopVL, sharing

visual entries during prompt processing reduces ChartQA
accuracy by 65.5 points relative to a full cache. If prompt
processing stays intact and the decoder reads the last visual entries of each cycle, accuracy changes by only +0 _._ 04
points (Zhou et al., 2026a, Fig. 2 and Table 3).

**Compression** **and** **precision.** A model can preserve differences between passes by compressing their states jointly.
Looped Latent Attention reconstructs a separate set of keys
and values for each pass from a lower-dimensional representation (O’Neill & Reid, 2026, Secs. 5 and 7, Tables 1 and 5). Most generation experiments store the reconstructed entries. A separate implementation stores only
the compressed states. With a synthetic 4,096-token cache
for Ouro-1.4B on one H200, a fourfold reduction in stored
scalars raises the largest batch from 32 to 128. Reconstructing entries on demand limits throughput.

ResidualQuant stores one pass as an anchor and quantizes
the differences from that anchor at other passes. An early
or late anchor can change both reconstruction error and
accuracy (Kim et al., 2026a, Tables 1–3). A late anchor
also requires the system to hold earlier values until it becomes available. Those temporary values, the quantization
scales, and the reconstruction workspace all contribute to
peak memory.

Even at a fixed average bit width, redistributing precision
across passes can change the quality of the predictions.
With six-bit activations on all six passes, Huginn-0125 has
a WikiText-2 perplexity of 14.02 in the QuaRot setting of
LoopQuant. Using four bits for each of the first three passes
and eight for each of the last three gives 13.59 with the
other components held fixed (Zhao et al., 2026, App. A.3.7,
Table 8). Both schedules average six bits, but the kernels
available at each precision may differ in speed.

In sparse execution, moving data can offset the savings
from computing fewer attention scores, particularly on
short inputs. FlashLoop gathers selected tokens and keys

43

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**

into compact buffers and fuses cache updates with quantization in the attention kernel (Yang & Liu, 2026). Comparing it with an optimized dense kernel at the same precision
and with the same cache policy helps isolate the return from
sparse execution.

**8.5. From average depth to service time**

A smaller cache makes room for more requests, but a larger
batch need not keep the hardware busy. Suppose _N_ requests each advance one token synchronously. If all rows
remain in the batch until the last request exits, the fraction
of recurrent row slots used for active updates is

_u_ =

∑ _N_

_i_ =1 _[R][i]_
_N_ max1 _≤i≤N Ri_

_._ (23)

original time and remains unchanged. If the stages run serially and no new overhead arises, accelerating the rest by
a factor _a_ gives an overall speedup of 1 _/_ [ _f_ + (1 _−_ _f_ ) _/a_ ].
Replaying a fixed output length measures execution speed
under controlled conditions. Letting the model finish its
own answer also captures any change in the number of tokens it generates.

**8.6. Parallel execution and speculative decoding**

Independent requests can advance in parallel within a batch.
Within one request, however, each prediction can change
the input to the next. To process several positions in parallel, one can change which earlier states the decoder needs
or draft future tokens and verify them against a reference
decoder. A change to the architecture can alter predictions,
whereas exact speculative decoding must preserve the reference distribution.

**Changing** **the** **architecture.** The Parallel Loop Transformer (PLT) shifts the positions processed on successive
passes so that different positions can share a forward call.
A first-pass cache supplies global context and a gated sliding window restores access to more local information (Wu
et al., 2025). For a two-pass mixture-of-experts model at
batch size four, the position shift reduces decoding time per
token from 9.4 to 5.9 ms. Sharing the cache brings the time
to 4.8 ms but lowers the mean benchmark score. Restoring local attention recovers the original two-pass score at
4.9 ms per token (Wu et al., 2025, Tables 2–3). The timings use one GPU, quantized attention and linear layers, a
prompt of 5,000 tokens, and 256 decoded tokens per run.

**Preserving** **the** **reference** **decoder.** A speculative decoder drafts tokens from early predictions and verifies them
with later passes. PackLoop groups proposals from the
same request so that several positions can share a cache
read during verification (Li & Lu, 2026). One execution
round can advance several positions at different depths.
The number of sequential rounds per committed token can
then fall below one, even when the reference decoder uses
four passes at every position.
