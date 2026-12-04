[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Memory Quality (RQ1)
**In one sentence:** The structured Memory Environment alone already matches the best training-free methods, and full MemRSI training makes it the best on all three benchmarks with a smaller but more useful memory bank.
## Key points
- MemRSI-Env with no post-training matches or exceeds the strongest training-free method on all three benchmarks and beats both trained baselines on two of them.
- MemRSI is best on all three benchmarks, averaging 77.5, which is 8.6 points above the strongest baseline UniversalRAG, and it also beats GPT and Claude setups.
- The source of the gain differs by benchmark: on LoCoMo most of the margin comes from the layered Env bank with its dated History layer, while on Mem-Gallery most comes from training, led by reasoning questions rising from 78.5 to 85.5.
- Sparse memories win refusal-style questions: FIFO scores only 3.4 on LoCoMo direct but 84.5 on open-robustness, and 3.7 on Mem-Gallery reasoning but 70.9 on management, because keeping little forces the answer agent to decline, which is correct there.
- Training slightly hurts refusal when the bank is rich: MemRSI drops vs MemRSI-Env on Mem-Gallery answer refusal from 90.5 to 86.9, while refusals on supported questions stay rare.
- Each component helps on Mem-Gallery: free-form notes 78.2 rises to 83.8 with the structured bank, SC-GRPO reaches 85.6 while standard GRPO stops at 81.7, and Recursive Policy-Harness Evolution adds 2.4 points to 88.03.
- The learned bank is smaller and better: in 12 of 14 histories it uses fewer tokens, typically about half (median reduction 48.4%), yet answers better on every benchmark, and on MemEye with about equal size it still scores about 10% higher.
---
## The Memory Environment is already strong
**Covers:** Section 4.2, paragraphs 1-2, Table 1

> "The Memory Environment already gives a strong memory before any training. With no post-training, MemRSI-Env matches or exceeds the strongest training-free method on all three benchmarks and outperforms both trained baselines on two of them (Table 1)."

> "Its lead is largest on LoCoMo, where questions connect events scattered across many sessions and the dated History layer keeps them in order, and smallest on Mem-Gallery, where human-written captions already make visual evidence easy to find."

> "MemRSI achieves the best score on all three benchmarks. MemRSI averages 77.5, 8.6 points above the strongest baseline, UniversalRAG, and also outperforms GPT and Claude, which write and answer with their own frontier models."

> "Where the gain comes from differs by benchmark. On LoCoMo, the layered bank of MemRSI-Env already supplies most of the margin; on Mem-Gallery, most of it comes from training, led by reasoning questions that combine several pieces of evidence (78.5 to 85.5)."

Table 1 Answer quality on the three main benchmarks (Llama-3.3 judge, %). Ext./Reas./Mgmt.: extraction/reasoning/management; Y1–Y3: MemEye levels; Dir./Comp.-T./Open-R.: direct/compositional–temporal/open–robustness. Controlled methods share the Qwen3.5-9B answer agent; GPT and Claude write and answer with their own models. MemRSI-Env uses the Memory Environment without post-training, and MemRSI-Warmup adds SFT.

| Method / Model | Mem-Gallery Ext. | Reas. | Mgmt. | Avg. | MemEye Y1 | Y2 | Y3 | Avg. | LoCoMo Dir. | Comp.-T. | Open-R. | Avg. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GPT-5.6 Luna | 89.4 | 74.1 | 86.9 | 85.2 | 64.8 | 62.6 | 74.8 | 64.6 | 76.5 | 70.4 | 59.6 | 70.0 |
| Claude Sonnet 5 | 86.2 | 84.8 | 81.7 | 85.2 | 62.4 | 52.8 | 64.5 | 57.2 | 76.5 | 71.7 | 70.0 | 73.2 |
| Full Memory (Text) | 39.0 | 23.4 | 74.6 | 38.7 | 19.1 | 24.5 | 38.9 | 23.7 | 24.5 | 21.1 | 80.4 | 38.9 |
| FIFO | 20.5 | 3.7 | 70.9 | 24.7 | 28.4 | 23.2 | 33.9 | 26.1 | 3.4 | 5.1 | 84.5 | 25.6 |
| RAG | 50.7 | 57.0 | 82.1 | 56.3 | 32.5 | 29.4 | 52.7 | 32.9 | 58.1 | 44.4 | 79.5 | 60.2 |
| Generative Agents | 29.8 | 21.5 | 78.7 | 33.7 | 27.5 | 22.0 | 46.4 | 27.2 | 14.2 | 15.1 | 84.5 | 33.2 |
| MemGPT | 48.3 | 51.6 | 78.0 | 53.0 | 33.9 | 28.0 | 47.3 | 27.2 | 58.7 | 43.1 | 78.6 | 59.8 |
| Full Memory (Multimodal) | 34.6 | 11.2 | 67.2 | 33.5 | 33.9 | 29.8 | 45.5 | 32.4 | 13.8 | 11.4 | 80.6 | 32.3 |
| NGM | 88.1 | 70.1 | 87.3 | 83.3 | 74.8 | 52.4 | 79.8 | 62.6 | 48.7 | 35.6 | 79.8 | 53.3 |
| AUGUSTUS | 66.1 | 61.4 | 79.5 | 67.4 | 67.5 | 46.6 | 72.7 | 55.9 | 44.7 | 33.3 | 81.1 | 51.0 |
| UniversalRAG | 90.1 | 70.6 | 73.5 | 83.3 | 75.8 | 52.8 | 76.4 | 63.4 | 58.2 | 44.6 | 78.6 | 60.0 |
| Memory-R2 | 75.8 | 49.1 | 83.6 | 74.0 | 80.0 | 62.1 | 81.4 | 67.0 | 53.3 | 39.8 | 77.4 | 55.8 |
| MemAgent | 36.3 | 18.2 | 79.9 | 40.3 | 35.1 | 28.2 | 35.7 | 33.6 | 27.3 | 22.2 | 82.8 | 38.6 |
| MemRSI-Env | 84.4 | 78.5 | 89.9 | 83.8 | 73.1 | 57.7 | 75.4 | 64.6 | 71.1 | 56.4 | 78.8 | 68.8 |
| MemRSI-Warmup | 85.8 | 77.8 | 82.1 | 83.2 | 73.4 | 63.8 | 75.0 | 68.1 | 72.9 | 60.9 | 80.2 | 71.3 |
| MemRSI | 89.3 | 85.5 | 87.3 | 88.0 | 80.4 | 64.0 | 75.5 | 70.6 | 76.3 | 64.5 | 80.7 | 74.0 |

## Sparse memories score well when declining is correct
**Covers:** Section 4.2, refusal analysis paragraph

> "Sparse memories score well on questions that call for declining. Two question families reverse the usual ranking: Mem-Gallery management, which includes answer-refusal questions, and LoCoMo open–robustness, which includes questions the history cannot answer."

Key numbers:
- FIFO answers almost no direct LoCoMo question (3.4) yet has the best open-robustness score (84.5).
- On Mem-Gallery it scores 3.7 on reasoning but 70.9 on management.
- Mechanism given in chunk: "A memory that keeps little gives the answer agent little to work with, so it often declines, and on these questions declining is correct."
- Opposite effect: "A richer memory pulls the other way: when the bank holds many related observations, the answer agent more often finds something that looks relevant and answers instead of declining."
- "Accordingly, answer refusal is the category where MemRSI drops most relative to MemRSI-Env on Mem-Gallery (90.5 to 86.9; Table 4), while refusals on questions that the evidence does support remain rare (Fig. 15)."
- "The lower scores on these families therefore reflect how much the bank exposes, not missing knowledge."

## Each component contributes (ablation)
**Covers:** Section 4.2, ablation paragraph, Table 2

> "Each of the three components of MemRSI contributes, and each has a natural weaker alternative."

Table 2 Component ablation on Mem-Gallery. Judge scores (%) with the Qwen3.5-9B manager and answer agent.

| Memory Environment | Memory Policy Learning | Recursive Policy-Harness Evolution |
|---|---|---|
| Free-form memory (w/o Environment) 78.20 | + SFT 83.22 | Matched continuation 84.36 |
| Structured memory (MemRSI-Env) 83.80 | + Standard GRPO 81.65 | Fixed best-evolved harness 86.33 |
| | + SC-GRPO (E0) 85.62 | Recursive evolution (E4) 88.03 |

Details from chunk:
- "Letting the manager write free-form notes, without layers, validated operations, or source links, gives 78.2; the structured bank alone raises this to 83.8."
- "SFT then teaches the manager to write valid transactions, and SC-GRPO rewards banks that lead to correct answers (Ranzato et al., 2016), reaching 85.6."
- "Standard GRPO, which rolls out whole conversations instead of single sessions from a shared state, produces long and noisy rollouts and stops at 81.7."
- "On top of the saturated policy, Recursive Policy–Harness Evolution adds 2.4 points, more than either fixed-harness control (§4.4)."

## Smaller and more useful than a retrieval store
**Covers:** Section 4.2, bank-size paragraph, Fig. 9 reference

> "The learned bank is both smaller and more useful than a retrieval store. UniversalRAG stores retrieval units for the whole history, whereas the manager decides what to keep, merge, or replace."

- "In twelve of fourteen histories, the learned bank uses fewer tokens, typically about half as many (median reduction 48.4%), and it still answers better on every benchmark (Fig. 9)."
- "On MemEye, where the two banks are about the same size, the learned bank still scores about 10% higher, so the gain comes from what is stored rather than how much."

## Transfer and generalization figures in chunk
**Covers:** Section 4.2, Table 3 and Figures 4-5 (captions/values as present in chunk)

Table 3 Cross-dataset transfer under a fixed answer protocol. One Mem-Gallery-trained policy is reused without target adaptation. PersonaMem reports normalized MCQ exact match; all other datasets report the judge score.

Chunk values (in order as listed):
- Ours (MemRSI): 88.0, 69.7, 71.9, 63.1, 81.6, 53.9, 52.7, 72.7
- Ours (MemRSI-Env): 83.8, 64.6, 68.8, 52.7, 76.8, 52.4, 41.4, 61.6
- UniversalRAG: 83.3, 63.4, 60.0, 59.4, 72.4, 26.8, 27.8, 72.7
- NGM: 83.3, 62.6, 53.3, 57.4, 63.8, 22.0, 19.3, 72.5
- Header order in chunk: Mem-Gallery, MemEye, LoCoMo, MemLens, LongMemEval, LME-v2 Web, LME-v2 Enterprise, PersonaMem

Figure 4 Manager generalization: "Judge scores of Env and trained managers, each trained on the evaluated benchmark and read by the Qwen3.5-9B answer agent. Labels give gains over Env."
Figure 5 Answer-agent generalization: "Mem-Gallery judge scores when four answer agents read the same evolved 9B bank (filled markers) or the matching Env bank (hollow markers). Labels give gains."
**Covers:** Section 4.2 Memory Quality (RQ1), Tables 1-3 and Figures 4-5 as present in chunk 05-4-2-memory-quality-rq1-the-memory.md
