> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: Lost in the Middle: How Language Models Use Long Contexts

## Claims vs. evidence

- **Claim: accuracy is U-shaped over the position of the relevant passage.** Strong evidence. The setup changes one thing only (reorder the same documents), uses 2655 NaturalQuestions-Open queries, and repeats on 10, 20 and 30 documents and on six or more models. GPT-3.5-Turbo swings by more than 20 points.
- **Claim: in the worst case, a model does worse than with no documents.** True for GPT-3.5-Turbo at 20 and 30 documents (below the 56.1% closed-book score). It is a single model and a single dataset, so treat it as a vivid example, not a law.
- **Claim: longer windows do not mean better use.** Well supported. 16K and 100K versions track their standard versions to about 0.3 points where both fit. But this shows "same model, longer window". It does not show that no long-context model can fix it.
- **Claim: even simple key-value lookup shows the U-shape.** Mixed. Claude-1.3 is near perfect at all lengths, and the other models struggle. So the problem is not universal, and the paper's own best model refutes the strongest reading.
- **Claim: causes are architecture, query placement, instruction tuning.** Weak by design. The authors call these "preliminary investigations". The encoder-decoder explanation (bidirectional encoding) is a hypothesis, not a tested mechanism. Flan-UL2 was only tested within and slightly beyond a 2048-token training window.
- **Claim: reader accuracy saturates before retriever recall.** Supported by one retriever (Contriever) and two readers. Going from 20 to 50 documents gives about 1.5% (GPT-3.5-Turbo) and 1% (Claude-1.3).
- **Robustness checks** (unambiguous questions, random distractors, shuffled order, GPT-4, Llama-2) leave the pattern intact. This is the strongest part of the paper.

## Genuinely new vs. repackaged

**New**
- A clean, controlled protocol: move the answer, add distractors, keep the answer fixed. It became the standard way to probe long-context use.
- The name and framing "lost in the middle", and the finding that primacy and recency show up together in LLMs.
- The Llama-2 result that the primacy bias appears only at 13B and above. The authors suggest earlier work missed it because those models were under 1B parameters.
- The practical retrieval result: more than about 20 documents is cost without benefit.

**Repackaged**
- Position effects in long inputs were seen before (Ivgi et al. 2023 on encoder-decoder models, work on whether long-range context is really used). This paper is finer-grained and covers more models.
- The link to the human serial-position effect is an analogy. It adds no evidence.
- The suggestions (rerank, truncate) are standard retrieval practice, not new methods.

## Weaknesses and blind spots

- **Dated models.** GPT-3.5, Claude-1.3, MPT-30B, LongChat-13B, Llama-2. Modern long-context models were trained against this exact failure. The paper cannot say how big the effect is today.
- **One task family.** Mostly one-gold-document QA plus a synthetic lookup. Tasks that need several facts, summarisation or code are not covered. Real prompts rarely have exactly one relevant passage.
- **Mechanism is untested.** No attention analysis or training ablation. The causes are guesses and mostly negative ("not instruction tuning").
- **Query-aware placement.** It fixes key-value retrieval but barely helps QA. The paper does not explain why, so the practical advice is incomplete.
- **Dataset noise.** The 2018 Wikipedia dump mismatches the NQ annotations (a "free agent" annotated, "Baltimore Ravens" in the corpus). The unambiguous-subset check helps but does not remove it.
- **Small samples in places.** GPT-4 was run on only 500 examples, and the Claude and GPT results come from closed APIs that can change without notice.
- **Metric.** Accuracy by substring match can reward long answers. The paper does not discuss this.
- **Retriever coupling.** The saturation result depends on Contriever quality and on how the distractors were chosen.

## Applicability

The core lesson is robust even if the exact numbers are not: where you put something in a prompt changes how well it is used. The numbers (20-point swings, a 20-document ceiling) should be re-measured on current models before anyone relies on them.

**Relevance to my work**
- **AI/ML engineering**
  - Use the paper's protocol as a template for a cheap position-sweep test on any new model before trusting its stated context window.
  - Evaluate with the answer at start, middle and end, not only on average accuracy.
  - Report best-case versus worst-case position, as the authors suggest.
- **Agentic systems**
  - Long agent histories and large tool outputs bury early instructions in the middle. Keep the task and rules at the start, and repeat the current goal at the end.
  - Prefer compaction, fresh-context loops and short tool results over one huge window.
  - This ties to the "context rot" and compaction notes already in the knowledge base.
- **Elisity data platform**
  - When an assistant reads Athena or data-lake results, device lists or policy tables, cap the rows and put the most relevant ones first (rank by relevance or recency).
  - For RAG over Elisity docs or runbooks, retrieve about 5 to 10 chunks, rerank, and place the best chunk first or last. Do not fill the window.
  - Check that answers do not change when the same chunks are shuffled. This is a cheap regression test for any retrieval pipeline.

## What this changes

- Stop treating the context window size as the capacity to use. Treat it as a hard limit, with quality that falls well before it.
- Add reranking and truncation as default steps in any retrieval flow, with the best evidence at the edges.
- Put position-sensitivity tests into the evaluation set (same facts, different order).
- Repeat key instructions or the question at the end of long prompts. It costs little and helps in the lookup case.
- Re-measure on current models. I expect a smaller effect, but I do not expect it to be gone, and this is an open question.

## Verdict

A short, careful, well-controlled paper whose finding has aged better than its models. The evidence for the effect is strong and replicated within the paper. The explanations are thin, and the specific numbers are out of date. Its value to me is as a testing method and a design habit (important content at the edges, fewer but better chunks), not as a source of current benchmarks.

**trial**
