> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Datasets and Benchmarks: Retrieval Q/A, Corpus Compression, and Trajectory Compaction
**In one sentence:** On HotpotQA retrieval Q/A, LongHealth latent corpus compression, and Long Code Arena trajectory compaction, Activation Contexts (ACs) match or exceed text or full-context accuracy with roughly an order of magnitude fewer tokens and lower latency, and in corpus compression need far less training than Cartridges.

## Key points
- HotpotQA evaluation uses 1,000 randomly sampled validation questions (799 bridge, 201 comparison), a disjoint 1,000-question dev set, training questions from the train split, and a retrieval corpus of 509,315 passages, with greedy accuracy reported.
- With BM25 retrieval, ACs at k=100 reach 58.0% accuracy using 1.3k tokens versus 54.4% and 12.1k tokens for text (+3.6 points), and at k=200 reach 60.5% using 2.6k tokens versus 57.6% and 24.6k tokens for text (+2.9 points).
- Selecting a tenth of the results with an untuned 2B model and reading them as text performs much worse (44.3% at k=100 and 46.6% at k=200, about 14 points below ACs), while ACs are 1.9× faster to first token than text at k=200.
- Under ideal recall, ACs match text at every k (68.9% vs 67.9% at k=20, 67.1% vs 66.4% at k=100, and 66.5% vs 66.2% at k=200) while using 7.2–9.5× fewer tokens.
- On LongHealth corpus compression at 10× compression (6k AC tokens per 60k-token document), non-uniform KV ACs reach the long-context reference of 79.5% with just 0.5M training tokens and 81.5% with 1M, versus Cartridges at 69% after 100M training tokens.
- Other AC variants underperform non-uniform KVs: uniform KVs start at 55.8% and need 2.3M training tokens to reach the non-uniform starting point, while input-only and input-with-residuals variants start at 36.3% and reach only 46.8% and 58.0% respectively at 2.3M tokens.
- For Long Code Arena trajectory compaction at 10× compression, resuming from ACs solves 69.5% of tasks with 17.6k continuation tokens versus 69.0% with 18.1k from the full prefix and 70.5% with 21.1k from a text summary, and computing AC vectors is 5.6× faster than text compaction (1.09s vs 6.16s).

---
## Datasets and Benchmarks — Retrieval Q/A on HotpotQA

We evaluate on HotpotQA (Yang et al., 2018). The test set is 1,000 questions sampled at random from its validation split (799 bridge, 201 comparison). The disjoint dev set is 1,000 questions, and training questions are drawn from the train split. Every paragraph is collected into one retrieval corpus of 509,315 passages. All experimental arms use single-hop retrieval from the question, allowing uniform visible context (multi-hop retrieval would introduce more confounding variations across arms); Section 3.3 is referred to for ACs operating with multi-step agents. Greedy accuracy is reported.

### Comparisons

- The baseline is a Qwen3.5-9B given the top-k (with varying k) BM25 (Robertson & Zaragoza, 2009) retrieval results, with thinking disabled for all arms.
- The proposed method passes the top-k results through a tuned Qwen3.5-2B encoder, which turns them into ACs with 10× fewer tokens. The 9B reader stays frozen (same as baselines). Training follows Section 2: general reconstruction first, followed by question-answering tuning. The ACs here are input vectors and intermediate residuals.
- A no-context baseline establishes the performance floor, and a gold reference, given only the right documents, establishes a ceiling.
- Settings with ideal recall insert gold documents missing from the top-k at random positions, to show that ACs are complementary to more sophisticated retrievers and rerankers that reach higher recall than BM25.
- Instead of encoding, the untuned 2B model selects a tenth of the results for the 9B to read as text.

### Retrieval Q/A Results (Figure 3)

![Figure 3: Retrieval Q/A results](images/source-p6-1.png)

![Figure 3: Retrieval Q/A results](images/source-p6-2.png)

_Figure 3._ Retrieval Q/A results. (a) Accuracy against the reader's mean input tokens; labels give k. (b) Time to first token at k = 200 for one request, by stage.

The no-context floor is 24.0% and the gold-context ceiling is 71.7%.

| Condition | k=20 | k=100 | k=200 |
|---|---|---|---|
| Text (9B reader) | 48.7% | 54.4% (12.1k tokens) | 57.6% (24.6k tokens) |
| AC vectors (ours) | — | 58.0% (1.3k tokens) | 60.5% (2.6k tokens) |
| Select a tenth → text (untuned 2B) | — | 44.3% | 46.6% |
| Ideal recall: text | 67.9% | 66.4% | 66.2% |
| Ideal recall: ACs | 68.9% | 67.1% | 66.5% |

- Both gains over text are significant (+3.6 points at k=100 and +2.9 points at k=200). ACs with k=100 already match text with k=200, with about 19× fewer tokens.
- A larger k helps because BM25 recall rises with k: both gold documents are retrieved for only 57% of questions when k=20.
- Using the 2B model to first select a tenth of the results (the same budget as ACs) and then feeding them to the 9B as text performs much worse: 44.3% at k=100 and 46.6% at k=200, no better than text with only k=20 (48.7%) and about 14 points below ACs. The 2B selects both gold documents for only 38% of questions at k=200.
- ACs reach the first token 1.9× faster than text at k=200 and 1.2× faster than selection (Figure 3b), and generate tokens slightly faster thanks to the shorter context.
- With ideal recall, ACs match text at every k while using 7.2–9.5× fewer tokens, so they remain useful on top of better retrieval and reranking: they cut the token cost of whatever the retrieval stack returns at matching accuracies.

**Takeaway:** "match (within noise) or exceed text accuracy with an order of magnitude fewer tokens, and at lower latency" — ACs are described as a Pareto-efficient way of passing retrieval information compared to text.

## 3.2 Latent Corpus Compression

### Overview

Latent corpus compression aims to efficiently represent an entire corpus through latent vectors that consume fewer tokens than text. By assuming that the corpus changes infrequently, one can tune the latent vectors offline to improve accuracy and efficiently load them on-demand without an online encoding step. This setting is less realistic than the retrieval Q/A one in Section 3.1, which freely supports dynamic corpora, but it shows that ACs generalize previous work such as Cartridges (Eyuboglu et al., 2025) and Attention Matching (AM) (Zweiger et al., 2026).

### Datasets and Benchmarks

We evaluate on LongHealth (Adams et al., 2025), a question-answering benchmark on long health documents. Following AM's methodology, the corpus is aggregated into four long 60k-token documents, where each group contains five of the original documents (each 12k tokens). The test set comprises all the original 400 questions of the benchmark. For training, self-study questions are synthesized using the Qwen3-4B-Instruct-2507 model. Training tokens are reported as the sum of self-study questions and answers (excluding the documents) to match how previous work is reported.

### Comparisons

- Compared against Cartridges and AM on the same Qwen3-4B-Instruct-2507 model (Yang et al., 2025a), rerunning AM's released code and reusing the Cartridges results reported by AM (Zweiger et al., 2026), at 10× compression.
- Baselines also include the model given the full 60k-token context or the golden 12k-token context as text.
- The methods use ACs with 10× compression per aggregated document, so 6k tokens per input in total. To ablate, the full range of possible ACs is showcased: standard uniform KVs, non-uniform KVs (some layers have more tokens than others but still average out to 10× compression), input-only vectors, and inputs with intermediate residuals.
- For AM, the AM-HighestAttnKeys closed-form fit policy is used. ACs start from this fit, but are free to further apply gradient descent to refine the latent values.
- Following Cartridges, instead of training a general encoder, the compressed corpora are directly treated as trainable parameters. As in Cartridges and AM, the model itself is not adapted: ACs are read without any LoRA adapter.

### Corpus Compression Results (Figure 4)

![Figure 4: Latent Corpus Compression Results](images/source-p7-1.png)

_Figure 4._ Latent Corpus Compression Results. Cartridges is placed at 100M training tokens, the low end of the 100–150M reported by AM.

| Method | Accuracy | Training tokens |
|---|---|---|
| Gold 12k context (text reference) | 83.8% | — |
| Long 60k context (text reference) | 79.5% | — |
| AC KV Non-Uniform (before training, from AM fit) | 75.8% | 0 |
| AM Non-Uniform (before training) | 75.3% | 0 |
| AC KV Non-Uniform (trained) | 79.5% | 0.5M |
| AC KV Non-Uniform (trained) | 81.5% | 1M |
| Cartridges | 69% | 100M |
| AC KV Uniform (before training) | 55.8% | 0 |
| AC KV Uniform (trained) | 75.8% | 2.3M |
| Input-only / inputs with residuals (before training) | 36.3% starting point | 0 |
| Input-only (trained) | 46.8% | 2.3M |
| Inputs with residuals (trained) | 58.0% | 2.3M |

- ACs with non-uniform length across layers (AC KV Non-Uniform) match Attention Matching (AM Non-Uniform) before training since they start from the same closed-form fit (75.8% vs 75.3%). ACs, however, allow further training: 79.5% accuracy with just 0.5M training tokens, matching the long-context reference, and 81.5% with 1M training tokens. Cartridges only achieve 69% accuracy after 100M training tokens. Only ACs reach the long-context reference.
- The uniform KV setting starts at 55.8% before training, and only reaches the non-uniform starting point after 2.3M training tokens. It still exceeds Cartridges despite their 100M training tokens (75.8% vs 69% accuracy).
- The input-only and input-with-residuals variants have a much lower starting point of 36.3%. Training with 2.3M tokens only allows them to reach 46.8% and 58.0% respectively, though these have not converged yet and could potentially reach higher with more data.

**Takeaway:** "ACs can outperform all previous work and even reach the longcontext reference with the right variant and minimal training." Underperforming variants, however, require more training to become competitive.

## 3.3 Agent Trajectory Compaction

### Overview

This section experiments with resumption from compaction, a necessary operation in agentic harnesses that handle long tasks. Lossy compaction can have two consequences. First, it can force the agent to recompute useful context, making resolution costlier token-wise. Second, it can lead to terminal accuracy losses when context cannot be recomputed. The number of continuation tokens required for accuracy-preserving resumption is therefore used as a good proxy for compaction quality. To isolate the effect of ACs, the experiment limits itself to single-agent trajectories with one compaction.

### Datasets and Benchmarks

Tasks are taken from Long Code Arena (LCA) Bug Localization (Bogomolov et al., 2024), a bug-finding dataset on large codebases. For the test, the first 200 evaluation tasks that a single agent finishes within 20k to 50k tokens are taken. The trajectories are then cut at about 20k tokens, and the model is asked to resume from either a text summary of it (regular compaction) or an AC vector. The continuation task is interrupted if the model cannot complete within 50k additional tokens. As a full-context reference, the same agent resumes from the full, uncompacted prefix. The remaining tasks within the LCA dataset are used for training: general reconstruction first, followed by continuation tuning.

### Comparisons

- ACs are compared against the text summarization used in most harnesses. The agent's model in all cases (baselines and ours) is Qwen3.5-9B; it is also the model that generates the compaction summary.
- For fairness, all variants, tuned or untuned, use the same 20k prefix trajectory generated offline by an agent.
- Qwen3.5-2B augmented with adapter modules is used as the AC encoder to produce Hidden Residuals. A 10× compression ratio is showcased.

### Trajectory Compaction Results (Figure 5)

Resuming from ACs preserves the information of the full context: the agent solves 69.5% of the tasks with 17.6k continuation tokens, versus 69.0% with 18.1k tokens from the full prefix. A text summary reaches a similar solve rate (70.5%) but needs 3.5k more tokens to rederive context (21.1k). The gap widens on the hardest tasks: on P75, ACs need 27.7k continuation tokens, which is even lower than the full context's 28.9k, and well below the summary's 33.4k. Without any context, the agent solves only 63.0% with 32.3k tokens.

| Resume condition | Solve rate | Continuation tokens |
|---|---|---|
| AC vector (ours) | 69.5% | 17.6k |
| Full prefix (reference) | 69.0% | 18.1k |
| Text summary | 70.5% | 21.1k |
| No context | 63.0% | 32.3k |
| Hardest tasks (P75): ACs / full / summary | — | 27.7k / 28.9k / 33.4k |

Compaction time is compared on an RTX PRO 6000 (Figure 5): text compaction, being decode-dominant, takes 6.16 seconds on average versus 1.09s for encoding-based ACs. Computing AC vectors is thus 5.6× faster and effectively enables agent resumption without delay, with a matching solve rate and fewer tokens to rederive context.

**Takeaway:** "ACs can improve agentic harnesses through better trajectory representation at higher speeds."

The chunk ends at the heading "3.4 Multi-Agent Synthesis", with no content for that section included.

**Covers:** Evaluation setup and Retrieval Q/A on HotpotQA; Section 3.2 Latent Corpus Compression on LongHealth versus Cartridges and Attention Matching; Section 3.3 Agent Trajectory Compaction on Long Code Arena; heading of Section 3.4 Multi-Agent Synthesis.
