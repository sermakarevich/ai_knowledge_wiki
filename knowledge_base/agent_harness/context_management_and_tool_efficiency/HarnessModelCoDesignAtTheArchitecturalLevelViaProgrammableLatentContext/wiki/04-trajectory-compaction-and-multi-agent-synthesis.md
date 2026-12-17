> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Multi-Agent Synthesis: Letting a Frozen Synthesizer See Full Trajectories via ACs
**In one sentence:** Showing a frozen Qwen3.5-9B synthesizer each subagent's full trajectory as 10×-compressed Activation Context vectors (plus its final answer) lets it pick the correct run 86.6% of the time on Mixed DeepMath problems — about 10 points above any textual synthesis and 30–60× faster than textual synthesis — without training the reader.
## Key points
- The problem is synthesizer blindness: with limited context, a synthesizer usually sees only each agent's final answer text and "cannot fully judge the quality of each answer through each agent's internal reasoning and context."
- AC synthesis feeds a frozen Qwen3.5-9B synthesizer AC vectors of each of three runs followed by its final answer, produced by an adapted Qwen3.5-2B encoder at a 10× compression target, and asks which agent is correct.
- The task phase has two steps: a reading step where the reader answers fixed questions about a single run (e.g., "What did the run conclude from the result in turn *j*?"), then a picking step trained on the correct agent's label; the reading step accounts for 6.9 points of the Mixed result (79.7% without it).
- On Mixed problems (1,124 of 1,709 test problems, where one or two of three runs are right), AC synthesis reaches 86.6%, versus 76.5% for textual synthesis from full runs, 76.6% from results and summaries, 77.2% from results only, and 69.5% for majority vote.
- The gain is largest when only one run is right (*k* = 1): AC synthesis reaches 71.5% versus 52.6–57.3% for textual synthesis and 12.2% for majority vote; even when the two wrong runs agree, AC synthesis finds the right run 73.7% of the time versus 49.5–54.9% for textual synthesis and 0% for majority vote, showing ACs communicate internal reasoning the reader can judge.
- AC synthesis is much cheaper: 1.45 s per synthesis on one RTX PRO 6000 versus 43.6 s for textual synthesis from full runs and 89.5 s from results and summaries (30–60× faster, since AC synthesis generates no reasoning), while a no-reasoning textual pick takes only 2.4 s but reaches just 65.3% on Mixed.
- A LoRA-tuned reader picking from full runs as text reaches 88.3% on Mixed, only 1.7 points above AC synthesis (mostly on *k* = 1), so AC synthesis gets most of the way there while leaving the reader untouched.
- In the opening Training and Ablations results (§3.5, HotpotQA), reconstruction-first training brings all three AC write modes to 68.5% (15.5 points above the untuned text reader at 53.0%, 2 points below the text+LoRA reader at 70.5%, reading 10× fewer tokens), and with ~90k questions a fully frozen reader suffices for All-Layer KVs (75.2%) and Hidden Residuals (73.8%) versus 75.7% for text with reader LoRA.
---
## Overview

> "A common form of test-time compute is to solve a task independently with many subagents, then synthesize their outputs in some form. As the synthesizer has limited context, it often only sees the final answer text and cannot fully judge the quality of each answer through each agent's internal reasoning and context. This section experiments with letting the synthesizer see each subagent's full trajectory through ACs, while the synthesizer's model stays frozen."

## Datasets and Benchmarks

- Data: DeepMath-103K (He et al., 2025), mathematical problems ranked by difficulty 1–10. Problems of difficulty 7 and above are kept and split at random within each difficulty band into train, dev, and test.
- Agents: Qwen3.5-9B agents with shell and Python tools solve each problem 3 times with different sampling seeds.
- Focus: synthesis primarily matters when agents disagree, so evaluation focuses on *Mixed* problems — where one or two of the three runs are right (*k* = 1 or *k* = 2) — and also reports accuracy over all test problems.
- Sizes: 1,709 test problems evaluated, 1,124 of them Mixed; the disjoint dev set is 567 problems.

## Comparisons

- Synthesizer: Qwen3.5-9B in all cases (baselines and ours), kept frozen.
- Baselines: majority vote, and textual synthesis — asking the 9B model to think and then synthesize the answer from the three runs, shown as full runs, as results with trajectory summaries, or as results only. Each textual synthesis is sampled 5 times and the average is reported.
- AC synthesis: the 9B model is shown AC vectors of each run followed by its final answer and asked which agent is correct. The AC vectors are produced by an adapted Qwen3.5-2B encoder with a 10× compression target.
- Training follows Section 2, with a task phase in two steps: a reading step, where the reader answers fixed questions about a single run (e.g., "What did the run conclude from the result in turn *j*?"), then a picking step trained on the correct agent's label.
- Reporting: the average over the 6 orderings of the three runs, to avoid order-dependent responses. The frozen 9B is also given the full runs as text with the same instruction (textual pick).
- Reference: a LoRA adapter is trained so the 9B model picks from the full runs as text.

![Figure 6 — multi-agent synthesis results by number of correct runs, difficulty, and synthesis time](images/source-p9-1.png)

## Results

Results are shown in Figure 6. On Mixed problems, AC synthesis picks a correct run 86.6% of the time, versus 76.5% for textual synthesis from full runs, 76.6% from results and summaries, 77.2% from results only, and 69.5% for majority vote.

| Method (Mixed, n=1,124) | Accuracy |
|---|---|
| AC synthesis (ours) | **86.6%** |
| Textual: results only | 77.2% |
| Textual: results + summary | 76.6% |
| Textual: full runs | 76.5% |
| Majority vote | 69.5% |
| Textual pick (full runs, no reasoning) | 65.3% |
| Reference: full runs + reader LoRA | 88.3% |

- By number of right runs: the gain is largest when only one run is right (*k* = 1, n=376): AC synthesis reaches 71.5% versus 52.6–57.3% for textual synthesis, and 12.2% for majority vote. Even when the two wrong runs agree on the same answer, AC synthesis finds the right run 73.7% of the time versus 49.5–54.9% for textual synthesis and naturally 0% for majority vote. With two right runs (*k* = 2, n=748), AC synthesis reaches 94.2% versus 86.3–88.5% for textual synthesis.
- By problem difficulty, ACs are consistently better: 88.4%, 83.1% and 88.4% for the 7–8, 8.5 and ≥9 ranges, respectively, versus at most 78.9%, 76.7% and 78.1% for textual synthesis.
- Reading step ablation: the reading step accounts for 6.9 points of the Mixed result (79.7% without it).
- Overall (all 1,709 evaluated problems): AC synthesis reaches 74.4% versus 68.2–68.6% for textual synthesis.
- Reference picker: with a LoRA-tuned reader, 88.3% on Mixed problems, 1.7 points above AC synthesis, mostly on *k* = 1. AC synthesis therefore gets most of the way there while leaving the reader untouched.
- Cost (Figure 6c): one AC synthesis takes 1.45 s on an RTX PRO 6000, against 43.6 s for textual synthesis from full runs and 89.5 s from results and summaries — 30–60× faster, since AC synthesis generates no reasoning. A textual pick also generates no reasoning (2.4 s per pick), but reaches only 65.3% on Mixed.

| Method | Seconds per synthesis decision (one RTX PRO 6000) |
|---|---|
| AC synthesis (ours) | **1.45 s** |
| Textual pick (no reasoning) | 2.4 s |
| Textual synthesis, full runs | 43.6 s |
| Textual synthesis, results + summaries | 89.5 s |

Interpretation offered by the authors: "This indicates that our ACs communicate internal reasoning and that the reader can select answers based on their correctness."

## Takeaway

> "Synthesis from ACs beats every form of textual synthesis by about 10 points, which is significant, at a fraction of the cost, without training the reader model. We, however, still see a minor gap to reader adaptation with full text context. One interesting observation is that a reader can be turned into a decision model (Almeida, 2026; verifier or judge: Cobbe et al., 2021; Lightman et al., 2023; Zhang et al., 2025c; Zheng et al., 2023)."

## Training and Ablations (start of Section 3.5)

**Overview.** This section studies how to train ACs and which design choices matter most. It uses a controlled HotpotQA setting where the gold documents are randomly placed among the top-20 BM25 results, removing retrieval errors as a confounding variable. Design choices studied: whether general reconstruction precedes task-specific tuning, whether the reader is adapted or fully frozen, and how much encoder size matters.

**Setup.**

- Reader: Qwen3-4B-Instruct-2507, a pure attention model supporting All-Layer KVs, allowing all write modes to be studied. Accuracy is reported on 200 dev questions.
- Reader-adaptation ablation (Figure 7b): trained on about 90k questions (11,200 steps, one pass), accuracy on 1,000 dev questions; the text + LoRA reference is trained on the same questions.
- Full recipe (Section 2): 2,000 reconstruction steps on FineWeb-Edu (Penedo et al., 2024), then 4,000 task steps on HotpotQA training questions, each step on a batch of 8 examples. TTFT timings are for one request on one RTX PRO 6000.
- Comparison: reader given the same 20 documents as text, both untuned and tuned with a LoRA trained on the same questions. Unlike §3.1, ACs and text always use the same documents, so this setting does not exercise the advantage of passing additional information with fewer tokens.
- Default encoder: an adapted copy of the reader; AC compression target fixed at 10×. For the encoder-size ablation, Qwen3-0.6B and Qwen3-1.7B encoders write Input Embeddings.

**Results.**

- *Reconstruction first* (Figure 7a): with the full recipe, all three write modes reach 68.5%. This is 15.5 points above the untuned reader on text (53.0%) and 2 points below the reader with its own adapter on text (70.5%), while reading 10× fewer tokens. Reconstruction is necessary for Input Embeddings and Hidden Residuals: trained on the task from scratch, they stall near 21%, close to the no-context floor. All-Layer KVs learn the task without it (67.0%).
- *Reader adaptation* (Figure 7b): freezing the reader's adapter, so only the encoder learns, isolates the value of adapting the model. With enough data, the encoder alone suffices: trained on about 90k questions with the reader fully frozen, All-Layer KVs (trained from scratch, as they do not need reconstruction) reach 75.2% and Hidden Residuals 73.8%, against 75.7% for text with a reader LoRA trained on the same questions. Input Embeddings are the exception: with a frozen reader, their reconstruction already stalls (held-out NLL of 2.3, versus 0.05 with the reader trained), and task accuracy stays near 20%, the no-context floor; that run was stopped after about 52k questions. With the reader trained, Input Embeddings reach 73.5%.
- *Encoder size* (Figure 7c): smaller encoders trade accuracy for speed — the 0.6B and 1.7B encoders reach 60.0% and 66.0%, against 68.5% for the 4B, all above the untuned reader on text. Their accuracy was still slowly rising when training ended.
- *Time to first token* (Figure 7d): the chunk ends mid-sentence here ("ACs shorten the reader's …"), so no TTFT numbers are present in this chunk.

**Covers:** Multi-Agent Synthesis section ("Overview. A common form of test-time compute…") through its Takeaway, plus the start of §3.5 Training and Ablations (Overview, Setup, and Results through the encoder-size ablation; the chunk truncates at the start of the time-to-first-token paragraph).
