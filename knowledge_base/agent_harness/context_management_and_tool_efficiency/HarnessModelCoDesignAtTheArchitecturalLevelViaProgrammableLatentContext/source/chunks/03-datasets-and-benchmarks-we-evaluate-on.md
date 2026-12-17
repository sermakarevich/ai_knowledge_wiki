# **Datasets** **and** **Benchmarks.** We evaluate on

**Datasets** **and** **Benchmarks.** We evaluate on HotpotQA
(Yang et al., 2018). Our test set is 1,000 questions sampled
at random from its validation split (799 bridge, 201 comparison). Our disjoint dev set is 1,000 questions. Our training
questions are drawn from the train split. We collect every
paragraph into one retrieval corpus of 509,315 passages.
All experimental arms use a single-hop retrieval from the
question, allowing us to have uniform visible context (multihop retrieval would introduce more confounding variations
across arms). We refer to Section 3.3 for ACs operating
with multi-step agents. We report greedy accuracy.

**Comparisons.** The baseline is a Qwen3.5-9B given the
top-k (with varying k) BM25 (Robertson & Zaragoza, 2009)
retrieval results, with thinking disabled for all arms. Our
method passes the top-k results through a tuned Qwen3.52B encoder, which turns them into ACs with 10 _×_ fewer
tokens. The 9B reader stays frozen (same as baselines). The
training procedure follows the one described in Section 2:
general reconstruction first, followed by question-answering
tuning. The ACs here are input vectors and intermediate
residuals. We also compare against a no-context baseline to
establish the performance floor, and a gold reference, given
only the right documents, to establish a ceiling. We also
consider settings with ideal recall, where gold documents
missing from the top _k_ are inserted at random positions, to
show that ACs are complementary to more sophisticated
retrievers and rerankers that reach higher recall than BM25.
Finally, instead of encoding, the untuned 2B model selects
a tenth of the results for the 9B to read as text.

**Results.** We first consider the BM25 results in Figure 3.
The no context floor is at 24.0% and the gold context ceiling
at 71.7%. When given the top-k retrieval results as text, the
model achieves 48.7%, 54.4% and 57.6% for k equals 20,
100, and 200 respectively. When given retrieval results as
AC vectors however, the model achieves 58.0% (vs 54.4%

|Col1|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
||||||1,002 ms · 1<br>** ms** · 16.2 ms|
|||||||
||**808**|**808**|**808**|**808**|**808**|
|||||||

![](../images/source-p6-1.png)

![](../images/source-p6-2.png)

_Figure 3._ Retrieval Q/A results. (a) Accuracy against the reader’s

mean input tokens; labels give _k_ . (b) Time to first token at _k_ = 200
for one request, by stage.

for text) when _k_ = 100, and does so with 1.3k tokens (vs
12.1k tokens for text). When _k_ = 200, it achieves 60.5% (vs
57.6% for text) with 2.6k tokens (vs 24.6k tokens for text).
Both gains are significant (+3.6 and +2.9 points). In fact,
ACs with _k_ = 100 already match text with _k_ = 200, with
about 19 _×_ fewer tokens. A larger _k_ helps because BM25
recall rises with _k_ : both gold documents are retrieved for
only 57% of questions when _k_ = 20.

Using the 2B model to first select a tenth of the results (the
same budget as ACs) and then feeding them to the 9B as
text performs much worse: 44.3% at _k_ = 100 and 46.6%
at _k_ = 200, no better than text with only _k_ = 20 (48.7%)
and about 14 points below ACs. The 2B selects both gold
documents for only 38% of questions at _k_ = 200. ACs also
reach the first token 1 _._ 9 _×_ faster than text at _k_ = 200 and
1 _._ 2 _×_ faster than selection (Figure 3b), and generate tokens
slightly faster thanks to the shorter context.

With ideal recall, ACs match text at every _k_ : 68.9% vs
67.9% at _k_ = 20, 67.1% vs 66.4% at _k_ = 100, and 66.5%
vs 66.2% at _k_ = 200, while using 7.2–9.5 _×_ fewer tokens.
ACs therefore remain useful on top of better retrieval and
reranking: they cut the token cost of whatever the retrieval
stack returns at matching accuracies.

**Takeaway.** This experiment shows that ACs are a Paretoefficient way of passing retrieval information compared to
text: they match (within noise) or exceed text accuracy with
an order of magnitude fewer tokens, and at lower latency.

70

60

50

40

30

20

Text

Select → text

AC (ours)

0.3k 1k 3k 10k 30k
Mean Input Tokens (log); labels = top-k

Time to first token (ms), k = 200, one request

**(a) Accuracy vs. input**

**Harness/Model Co-Design at the Architectural Level via Programmable Latent Context**

**3.2** **Latent Corpus Compression**

**Overview.** Latent corpus compression is a type of workload
where the aim is to efficiently represent an entire corpus
through latent vectors that consume fewer tokens than text.
By assuming that the corpus changes infrequently, one can
tune the latent vectors offline to improve accuracy and efficiently load them on-demand without an online encoding
step. This setting is less realistic than the retrieval Q/A one
in Section 3.1 which freely supports dynamic corpora, but
we want to show that ACs generalize previous work such as
Cartridges (Eyuboglu et al., 2025) and Attention Matching
(AM) (Zweiger et al., 2026).

**Datasets and Benchmarks.** We evaluate on LongHealth
(Adams et al., 2025), a question-answering benchmark on
long health documents. We follow AM’s methodology of
aggregating the corpus into four long 60k-token documents,
where each group contains five of the original documents
(each 12k tokens). Our test set comprises all the original 400
questions of the benchmark. For our training set, we synthesize self-study questions using the Qwen3-4B-Instruct-2507
model. In the results below, we report training tokens as
the sum of self-study questions and answers (excluding the
documents) to match how previous work is reported.

**Comparisons.** We compare against Cartridges and AM
on the same Qwen3-4B-Instruct-2507 model (Yang et al.,
2025a), rerunning AM’s released code and reusing the Cartridges results reported by AM (Zweiger et al., 2026), at
10 _×_ compression. We also add baselines where the model
is given the full 60k-token context or the golden 12k-token
context as text. Our methods use ACs with 10 _×_ compression per aggregated document, so 6k tokens per input in
total. To ablate, we showcase the full range of possible ACs:
standard uniform KVs, non-uniform KVs (where some layers have more tokens than others but still average out to 10 _×_
compression), input-only vectors, and inputs with intermediate residuals. For AM, we use the AM-HighestAttnKeys
closed-form fit policy. ACs start from this fit, but are free
to further apply gradient descent to refine the latent values.
Following Cartridges, instead of training a general encoder,
we directly treat the compressed corpora as trainable parameters. As in Cartridges and AM, the model itself is not
adapted: our ACs are read without any LoRA adapter.

**Results.** The corpus compression results are shown in Figure 4. The long context and gold context reference achieve
accuracies of 79.5% and 83.8% respectively. ACs with
non-uniform length across layers (AC KV Non-Uniform)
match Attention Matching (AM Non-Uniform) before training since they start from the same closed-form fit (75.8% vs
75.3%). ACs, however, allow further training. We achieve
79.5% accuracy with just 0.5M training tokens, matching
the long context reference, and further achieve 81.5% with
1M training tokens. Cartridges, on the other hand, only

![](../images/source-p7-1.png)

_Figure 4._ Latent Corpus Compression Results. Cartridges is placed

at 100M training tokens, the low end of the 100–150M reported
by AM.

achieve 69% accuracy after 100M training tokens. Only
ACs reach the long-context reference.

The other variants tend to under-perform the non-uniform
KV setting. The uniform KV setting (AC KV Uniform)
starts at 55.8% before training, and only reaches the nonuniform starting point after 2.3M training tokens. It still exceeds Cartridges despite their 100M training tokens (75.8%
vs 69% accuracy). The input-only and input with residuals
have a much lower starting point of 36.3%. Training with
2.3M tokens only allows them to reach 46.8% and 58.0%
respectively, though we note that these have not converged
yet and could potentially reach higher with more data.

**Takeaway.** We conclude from this experiment that ACs
can outperform all previous work and even reach the longcontext reference with the right variant and minimal training.
Underperforming variants, however, require more training
to become competitive.

**3.3** **Agent Trajectory Compaction**

**Overview.** In this section, we experiment with resumption
from compaction, which is a necessary operation in agentic
harnesses that handle long tasks. Lossy compaction can
have two consequences. First, it can force the agent to
recompute useful context, making resolution costlier tokenwise. Second, it can lead to terminal accuracy losses when
context cannot be recomputed. We thus use the number
of continuation tokens required for accuracy-preserving resumption as a good proxy for compaction quality. To isolate
the effect of ACs, we limit ourselves to single-agent trajectories with one compaction.

**Datasets and Benchmarks.** We consider tasks from Long
Code Arena (LCA) Bug Localization (Bogomolov et al.,
2024), a bug finding dataset on large codebases. For the
test, we take the first 200 evaluation tasks that a single agent

80

70

60

50

40

30

20

100

0.0 0.5 1.0 1.5 2.0

Training Tokens per Context (Millions)

**Harness/Model Co-Design at the Architectural Level via Programmable Latent Context**

finishes within 20k to 50k tokens. We then cut the trajectories at about 20k tokens, and ask the model to resume from
either a text summary of it (regular compaction) or an AC
vector. The continuation task is interrupted if the model cannot complete within 50k additional tokens. For the reasons
explained above, the quality and additional length of the
continuation determines the degree of information loss. As
a full-context reference, the same agent resumes from the
full, uncompacted prefix. The remaining tasks within the
LCA dataset are used for training: general reconstruction
first, followed by continuation tuning.

**Comparisons.** We compare ACs against the text summarization used in most harnesses. The agent’s model in all cases
(baselines and ours) is Qwen3.5-9B; it is also the model that
generates the compaction summary. For fairness, all variants, tuned or untuned, use the same 20k prefix trajectory
generated offline by an agent. We use Qwen3.5-2B augmented with adapter modules as the AC encoder to produce
our Hidden Residuals. We showcase a 10 _×_ compression
ratio.

**Results.** The compaction results are shown in Figure 5.
Resuming from ACs preserves the information of the full
context: the agent solves 69.5% of the tasks with 17.6k
continuation tokens, versus 69.0% with 18.1k tokens from
the full prefix. A text summary reaches a similar solve
rate (70.5%) but needs 3.5k more tokens to rederive context
(21.1k). The gap widens on the hardest tasks: on P75, ACs
need 27.7k continuation tokens, which is even lower than the
full context’s 28.9k, and well below the summary’s 33.4k.
Without any context, the agent solves only 63.0% with 32.3k
tokens.

We also compare the amount of time taken to compute a text
compaction versus a vector compaction in Figure 5 on an
RTX PRO 6000. Text compaction, being decode-dominant,
takes 6.16 seconds on average versus 1.09 s for encodingbased ACs. Computing AC vectors is thus 5.6 _×_ faster and
effectively enables agent resumption without delay, with a
matching solve rate and fewer tokens to rederive context,
making it a strong general improvement.

**Takeaway.** We conclude from this section that ACs can
improve agentic harnesses through better trajectory representation at higher speeds.

**3.4** **Multi-Agent Synthesis**
