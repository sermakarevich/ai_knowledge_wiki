> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Evaluation costs and systems

**In one sentence:** Whether giving extra passes to the questions the model looks least sure about actually helps depends on whether the first scoring pass can be reused, and mean depth alone understates the real cost because attention reads, cache construction, and readout requirements add work and memory that a simple pass count misses.

## Key points
- On the 646 additional 2WikiMultiHopQA questions, three passes correct 110 first-pass errors and introduce 7 new ones; the 323 questions with the smallest top-two score gaps contain 90 of those corrections and 5 of the new errors, giving 502 + 90 − 5 = 587 correct answers (90.87%).
- Those 323 questions account for 50.31% of positions, so the gap rule costs 2.01× a single pass if the first pass is reused but 2.51× if it must be repeated; with reuse it gains 5.14 percentage points over random allocation and 2.17 over shortest-first, but with recomputation its lead over random allocation shrinks to 1.13 points.
- Across the five Figure 10 comparisons, prioritizing uncertain answers over short inputs gains 2.17 to 3.87 points when the first pass can be reused, but the differences range from −1.55 to +0.47 points when it must be repeated, and all five pointwise 95% bootstrap intervals for gap minus shortest-first include zero under recomputation.
- A selector with the answer key could solve 612 of the 646 additional questions by picking a correct prediction whenever either exit has one; the gap rule falls 25 answers short, and reaching that ceiling by continuing only the 110 correctable items (16.13% of positions) would cost 1.323× a single pass with reuse or 1.484× with recomputation.
- Counting attention pairs instead of positions changes the winner: when the gap rule again selects half the questions, it trails the cheapest-first rule by 0.77 points on the additional sample even with reuse.
- A uniform two-pass schedule costs the same expected position updates as an equal mixture of one and three passes but gives different answers, scoring 88.98% vs 88.28% on reformulated 2WikiMultiHopQA and 96.75% vs 94.58% on MuSiQue for Ouro-2.6B.
- Mean execution depth does not determine the number of keys a query reads: in the six-token example, a full second pass has 21 visible query–key pairs per head, restricting queries and keys to active positions 2, 4, and 6 leaves 6 pairs, and keeping all first-pass keys gives 12 pairs.
- Cache sharing during prompt processing can be far more damaging than sharing only during decoding: overwriting one slot drops Ouro-1.4B GSM8K accuracy from 78.09% to 0.23%, reserving a separate first-pass slot restores it to 72.40%, while a decoding-only reuse study reports only a −0.07 point change.

---
## The comparison above excludes the overhead of a separate probe

The comparison above excludes the overhead of a separate probe. Even a policy that uses a signal already available in the model may have to do extra work. In multiple-choice scoring, the lengths of the prompt and candidate answers are known in advance, but to judge its confidence the model must first score the candidates (Lu et al., 2026c, Sec. 4.6). As the chunk puts it:

> "How much is this information worth if the model can reuse the first pass? How does that value change if it must start again?"

The authors return to the question-level records released by Mu & Wang (2026, Sec. 7). Where Section 5.2 compared two versions of a question, here the wording is held fixed and policies for choosing a depth are compared, using the unmodified predictions for all scored questions before the authors select errors for intervention.

### Paired predictions and allocation rule

The initial sample pairs predictions from Ouro-1.4B and Ouro-2.6B on the same questions: 644 development questions from 2WikiMultiHopQA (Ho et al., 2020) and 461 from the answerable training split of MuSiQue (Trivedi et al., 2022). The larger model also answered 646 additional 2WikiMultiHopQA questions. For each original two-hop prompt, the records give the mean log probability per token for each of four candidate answers at one and three passes.

Confidence is measured by the gap between the two highest first-pass scores, adapting the margin in CALM (Schuster et al., 2022, Sec. 3.5) to complete answers. Within each sample and checkpoint, three passes go to the half of the questions with the smallest gaps; the rest keep their first-pass answer. Questions tied at the cutoff share the remaining allocation equally, and for an odd sample size with a unique median, the median question continues with probability one-half. The rule requires the first-pass scores of the whole batch, but no answer labels.

Figure 10(a) reports accuracy at one pass, at three passes, and under the gap rule:

| Model | Sample | n | R=1 (%) | R=3 (%) | Gap rule (%) |
|---|---|---:|---:|---:|---:|
| Ouro-1.4B | 2Wiki | 644 | 75.9 | 91.5 | 89.1 |
| Ouro-1.4B | MuSiQue | 461 | 81.6 | 95.9 | 94.4 |
| Ouro-2.6B | 2Wiki | 644 | 79.8 | 92.5 | 91.3 |
| Ouro-2.6B | MuSiQue | 461 | 87.2 | 97.0 | 96.3 |
| Ouro-2.6B | 2Wiki* | 646 | 77.7 | 93.7 | 90.9 |

The asterisk marks the additional sample. In Figure 10(b), each baseline is matched to the gap rule's expected number of block evaluations across positions; circles assume computation resumes from the first pass, squares include the cost of running all three passes again as in the released implementation, and bars give pointwise 95% paired bootstrap intervals over questions.

### Matching computational budgets

Half the questions need not account for half the work. Let $w_i$ count the positions needed to score all four candidates for question $i$ in one pass. The model processes the prompt separately for each of the four candidates; a candidate of length $L$ adds $L-1$ input positions because the last prompt position predicts its first token, and all $L$ tokens contribute to the score. If $s_i$ is the probability of continuing on question $i$, the expected fraction of positions selected is

$$\rho = \frac{\sum_i s_i w_i}{\sum_i w_i} \qquad (21)$$

"We count one application of the recurrent block at one position as a unit of work." This measure omits the cost of the readout, scheduling overhead, and the effect of sequence length on attention.

With reuse, the model pays for one pass on every question and two more on the selected questions, so if resuming reproduces the recorded three-pass predictions the rule costs $1+2\rho$ times scoring every question once. The released implementation runs each depth separately, so a selected question requires four passes — one to make the decision and three to obtain the answer — and the same selection costs $1+3\rho$ times one pass.

Two alternatives can send a question directly to a three-pass run. A randomized rule chooses three passes with the same probability $p$ for every question and one pass otherwise, at expected cost $1+2p$. A shortest-first rule assigns three passes in order of increasing $w_i$, with equal probabilities for ties at the boundary. Matching costs therefore requires $p=\rho$ with reuse and $p=3\rho/2$ with recomputation; both values are feasible in all five comparisons. The chunk also considers a budget fixed before observing the gaps.

### How much does first-pass confidence help?

On the 646 additional questions, three passes correct 110 first-pass errors and introduce seven new ones. The 323 questions with the smallest gaps contain 90 of the corrections and five of the new errors. Starting with 502 correct answers, the gap rule gives $502+90-5=587$, or 90.87%. Those 323 questions account for 50.31% of positions, so the rule costs 2.01× a single pass with reuse and 2.51× with recomputation.

When the first pass can be reused, prioritizing small gaps gains 5.14 percentage points over random allocation and 2.17 over shortest-first allocation. When the first pass must be repeated, the gap rule still gives the same answers, but its competitors can afford to process more questions at depth three: its lead over random allocation shrinks to 1.13 points, and the shortest-first rule now gives three passes to about 86% of questions in expectation and scores 92.41%, ahead of the gap rule by 1.55 points before rounding.

Across the five comparisons in Figure 10, prioritizing uncertain answers over short inputs gains 2.17 to 3.87 points when the first pass can be reused. When it must be repeated, the differences range from −1.55 to +0.47 points. The shortest-first rule has the higher point estimate for Ouro-1.4B on MuSiQue and for Ouro-2.6B on the additional sample.

To estimate uncertainty, the authors drew 10,000 bootstrap samples of questions for each comparison, keeping both depths together and recomputing rankings and budgets in each draw. With recomputation, all five pointwise 95% percentile intervals for the difference in accuracy (gap minus shortest-first) include zero. On the additional sample the interval is [−3.25, 0.15] points, compared with [0.00, 4.18] with reuse. The intervals describe variation across questions conditional on the checkpoints and candidates; questions can share evidence, and some comparisons reuse the same items.

### How much room is there to improve?

A selector with access to the answer key could solve 612 of the 646 additional questions by choosing a correct prediction whenever either exit supplies one. The gap rule falls 25 answers short: it misses 20 of the 110 possible corrections and introduces five of the seven possible new errors.

Among policies that first score every question once, the least work needed to reach the ceiling is to continue on just the 110 correctable items. They account for 16.13% of positions, requiring 1.323× the work of one pass with reuse or 1.484× with recomputation. Reaching either limit requires knowing in advance which answers would improve.

### Sensitivity to the budget

Matching costs after selecting half the questions allows the budget to vary across samples. A scheduler with a preset budget of twice the cost of one pass could instead continue on half the positions with reuse or one-third with recomputation. Selecting whole questions in order of increasing gap and randomizing at the boundary gives 90.87% accuracy with reuse and 88.39% with recomputation on the additional sample; the shortest-first rule is reported at 88.70%.

Counting attention work gives long questions more weight. A sequence of length $m$ has $m(m+1)/2$ visible query–key pairs per head under causal attention. Summing this count across the four candidates and using it both to rank questions by cost and to set the budget, the gap rule again selecting half the questions trails the cheapest-first rule by 0.77 points on the additional sample even with reuse.

### A fixed two-pass baseline

A uniform two-pass schedule costs as much in expected position updates as choosing one or three passes with equal probability. It can give different answers because every question receives the second update and none receives the third. Only the reformulated questions in Table 7 have recorded two-pass predictions for Ouro-2.6B; the original questions have scores at one and three passes.

Recomputing gaps and lengths for the reformulated questions, two fixed passes score 88.98% on 2WikiMultiHopQA and 96.75% on MuSiQue, compared with 88.28% and 94.58% for the equal mixtures. At twice the one-pass budget, the gap rule with reuse gains 4.50 points over two fixed passes on 2WikiMultiHopQA (95% paired interval [2.80, 6.52]) and 0.65 points on MuSiQue ([−0.65, 1.71]). With recomputation the differences fall to +2.77 and −0.22 points, respectively.

The choice of baseline matters on MuSiQue. With recomputation, the gap rule yields 445 correct answers in expectation, compared with 436 for the equal mixture and 446 for two fixed passes. The difference of one answer is small relative to its uncertainty. The released records lack the two-pass predictions needed to make this comparison on the original questions.

## 8.3 Accounting for work and memory

Counting attention pairs puts more weight on long questions (Section 8.2). Even for one prompt of length $n$, updating equally many positions can incur different costs. Mean execution depth determines the number $W$ of position–layer evaluations in Equation (3), but it leaves open how many keys each query reads, how many experts a token activates, and how many positions run in parallel.

For cached attention, it helps to distinguish how many key–value pairs the model stores from how many each query can read. Suppose each layer has $h$ key–value heads of width $d$, each scalar occupies $s$ bytes, and each recurrent layer retains $m$ slots per position (Equation 22). The factor of two accounts for keys and values. Following Schwethelm et al. (2026b, App. E.1), the count excludes model weights, allocator padding, workspaces, and metadata. At fixed depth, storing one slot per recurrent layer in place of $R$ reduces the payload by a factor of $(P+Q+BR)/(P+Q+B)$. For $R>1$, the reduction reaches a factor of $R$ only in a fully recurrent stack, since the unshared layers occupy the same space under both policies.

The number of entries a query reads depends on which positions remain visible. Suppose a causal model updates $k$ of the $n$ prompt positions on a given pass. Under one policy in Mixture-of-Recursions, only active positions supply keys (Bae et al., 2025b, Sec. 2.2.2); including each query's own key gives $k(k+1)/2$ visible query–key pairs per head. A second policy keeps all first-pass keys available: the count is now $\sum_{j=1}^{k} i_j$, where $i_j$ is the original one-based index of the $j$th active query. The two counts agree if the first $k$ positions remain active; if only the last $k$ remain active, the second policy adds $k(n-k)$ pairs.

![Figure 11(a): all six positions update, 21 visible query-key pairs per head](images/source-p42-1.png)

![Figure 11(b): only positions 2, 4, and 6 update and supply keys, 6 visible query-key pairs per head](images/source-p42-2.png)

![Figure 11(c): the same three queries read first-pass keys at all positions up to their own, 12 visible query-key pairs per head](images/source-p42-3.png)

In Figure 11, positions 2, 4, and 6 of a six-token prompt remain active. A full second pass would have 21 visible pairs per head. Restricting both queries and keys to active positions leaves $1+2+3=6$ pairs. Keeping all first-pass keys gives $2+4+6=12$, since queries can still read positions that have exited. A kernel that processes partially masked tiles may do more work than either count suggests, and the policies can also change which pass supplies the key at a position that remains visible under both.

## 8.4 Which cached states can be shared?

### Readout depth and cache construction

The need to supply keys for later tokens can determine how much work the decoder performs at an earlier position. Suppose a decoder predicts one token after a single pass and the next after four. The two readout depths sum to five. If later tokens require a four-pass cache at both positions, however, the decoder executes the recurrent block eight times. Mishra et al. (2026, Sec. 3) document this behavior in the Ouro implementation they examined, and using the mean exit depths in Zhu et al. (2025, Fig. 5) to infer a speedup would overlook these extra evaluations.

Ragged KV stops updating position $j$ at its exit, so $R_j=E_j$; a query at pass $r$ reads the key and value stored for that position at pass $\min(r,E_j)$ (Mishra et al., 2026, Eq. 7). The two positions in the example now require five block evaluations in total: on its fourth pass, the second position still reads the first position's one-pass state. The freezing experiment in Section 4.6 illustrates why this substitution can change a later prediction.

### Reusing a cache slot

Ragged KV retains the states a position actually computed. Another way to save memory is to overwrite the same cache entry as the position evolves. On its first pass, a new token may then read the last key of an earlier token even if the model was trained to read its first, and attention weights can change despite identical input tokens and model parameters.

Whether cache sharing begins during prompt processing or only during decoding may help explain two apparently conflicting results for Ouro (Table 12; also Lu et al., 2026c, p. 33). In the original study, sharing entries during decoding lowers GSM8K accuracy by just 0.07 points, while extending reuse to prompt processing costs more than ten points (Zhu et al., 2025, Sec. 5.4.2). In the continuous depth batching study, overwriting a single slot drops accuracy from 78.09% to 0.23%; reserving a separate slot for the first pass restores much of the loss, bringing accuracy to 72.40% (Schwethelm et al., 2026b, App. E.1).

*Table 12. GSM8K accuracy with a full cache or a shared cache at the same depth $R$. Each slot holds a key and a value for one layer at one position. Changes are in percentage points (alternative minus full). Prompts, checkpoints, and prompt caching can differ across studies.*

| Study | Model | $R$ | Alternative cache policy | Full (%) | Alternative (%) | Change (pp) |
|---|---|---:|---|---:|---:|---:|
| Reuse during decoding (Zhu et al., 2025, Table 14) | Ouro | 4 | Reuse keys and values from the last pass. | 78.92 | 78.85 | −0.07 |
| Shared slots, greedy decoding, and flexible answer matching (Schwethelm et al., 2026b, Table 4) | Ouro-1.4B | 4 | All passes write to one slot. | 78.09 | 0.23 | −77.86 |
|  | Ouro-1.4B | 4 | Reserve one slot for pass one and another for all later passes. | 78.09 | 72.40 | −5.69 |
|  | Huginn-3.5B | 16 | All passes write to one slot. | 30.93 | 32.52 | +1.59 |

Preserving the prompt entries can still leave a model sensitive to changes during decoding. On Ouro-1.4B-Thinking, sharing the last pass's cache without further training reduces AIME 2024 pass@1 from 50.2% to zero even with the original prompt entries intact (Conchello Vendrell et al., 2026, App. B, Table 6). To resolve the GSM8K discrepancy, the chunk suggests an experiment that varies sharing during prompt processing and decoding independently while fixing the checkpoint, prompts, answer format, and scoring procedure, and inspects the entries read at the first divergent token to identify the substitution that changed the prediction.

### Reuse across modalities

In multimodal decoding, a system can also choose which modality to compress. FoldCache retains selected visual entries while keeping separate text entries for each invocation. On LoopVL, sharing visual entries during prompt processing reduces ChartQA accuracy by 65.5 points relative to a full cache. If prompt processing stays intact and the decoder reads the last visual entries of each cycle, accuracy changes by only +0.04 points (Zhou et al., 2026a, Fig. 2 and Table 3).

### Compression and precision

A model can preserve differences between passes by compressing their states jointly. Looped Latent Attention reconstructs a separate set of keys and values for each pass from a lower-dimensional representation (O'Neill & Reid, 2026, Secs. 5 and 7, Tables 1 and 5). Most generation experiments store the reconstructed entries; a separate implementation stores only the compressed states. With a synthetic 4,096-token cache for Ouro-1.4B on one H200, a fourfold reduction in stored scalars raises the largest batch from 32 to 128, although reconstructing entries on demand limits throughput.

ResidualQuant stores one pass as an anchor and quantizes the differences from that anchor at other passes; an early or late anchor can change both reconstruction error and accuracy (Kim et al., 2026a, Tables 1–3). A late anchor also requires the system to hold earlier values until it becomes available, and those temporary values, the quantization scales, and the reconstruction workspace all contribute to peak memory.

Even at a fixed average bit width, redistributing precision across passes can change prediction quality. With six-bit activations on all six passes, Huginn-0125 has a WikiText-2 perplexity of 14.02 in the QuaRot setting of LoopQuant. Using four bits for each of the first three passes and eight for each of the last three gives 13.59 with the other components held fixed (Zhao et al., 2026, App. A.3.7, Table 8). Both schedules average six bits, but the kernels available at each precision may differ in speed.

In sparse execution, moving data can offset the savings from computing fewer attention scores, particularly on short inputs. FlashLoop gathers selected tokens and keys into compact buffers and fuses cache updates with quantization in the attention kernel (Yang & Liu, 2026). Comparing it with an optimized dense kernel at the same precision and with the same cache policy helps isolate the return from sparse execution.

## 8.5 From average depth to service time

A smaller cache makes room for more requests, but a larger batch need not keep the hardware busy. Suppose $N$ requests each advance one token synchronously. If all rows remain in the batch until the last request exits, the fraction of recurrent row slots used for active updates is

$$u = \frac{\sum_{i=1}^{N} R_i}{N \max_{1\le i\le N} R_i} \qquad (23)$$

The chunk's following fragment states that if stages run serially and no new overhead arises, accelerating the rest by a factor $a$ gives an overall speedup of $1/[f+(1-f)/a]$. Replaying a fixed output length measures execution speed under controlled conditions; letting the model finish its own answer also captures any change in the number of tokens it generates.

## 8.6 Parallel execution and speculative decoding

Independent requests can advance in parallel within a batch. Within one request, however, each prediction can change the input to the next. To process several positions in parallel, one can change which earlier states the decoder needs or draft future tokens and verify them against a reference decoder. A change to the architecture can alter predictions, whereas exact speculative decoding must preserve the reference distribution.

### Changing the architecture

The Parallel Loop Transformer (PLT) shifts the positions processed on successive passes so that different positions can share a forward call. A first-pass cache supplies global context and a gated sliding window restores access to more local information (Wu et al., 2025). For a two-pass mixture-of-experts model at batch size four, the position shift reduces decoding time per token from 9.4 to 5.9 ms; sharing the cache brings the time to 4.8 ms but lowers the mean benchmark score; restoring local attention recovers the original two-pass score at 4.9 ms per token (Wu et al., 2025, Tables 2–3). The timings use one GPU, quantized attention and linear layers, a prompt of 5,000 tokens, and 256 decoded tokens per run.

### Preserving the reference decoder

A speculative decoder drafts tokens from early predictions and verifies them with later passes. PackLoop groups proposals from the same request so that several positions can share a cache read during verification (Li & Lu, 2026). One execution round can advance several positions at different depths, so the number of sequential rounds per committed token can fall below one, even when the reference decoder uses four passes at every position.

**Covers:** Evaluation and systems — choosing comparisons and the halting/probe overhead excluded above (the Figure 10 gap-rule reanalysis, budget matching, sensitivity, and fixed two-pass baseline, pp. 39–41 of the chunk), §8.3 Accounting for work and memory (pp. 41–42), §8.4 Which cached states can be shared? (pp. 42–43), §8.5 From average depth to service time, and the start of §8.6 Parallel execution and speculative decoding (p. 43).
