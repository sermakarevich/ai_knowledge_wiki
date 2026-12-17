> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix hyperparameters
**In one sentence:** The appendix tables specify, for each workload, the frozen reader and LoRA encoder configuration, Activation Context write mode and compression, training stages and updates, and evaluation protocol.

## Key points
- The main HotpotQA setup pairs a frozen Qwen3.5-9B reader with a Qwen3.5-2B encoder using a LoRA adapter of rank 128, writing Input Embeddings plus Hidden Residuals at every fourth reader layer at compression 0.1.
- That HotpotQA setup is trained first by reconstructing FineWeb-Edu passages from their ACs for 2,000 updates, then by KL distillation toward the frozen 9B that reads only the two gold passages as text, in stages of 5,600 and 2,400 updates.
- LongHealth corpus compression (Table 3) instead uses a frozen Qwen3-4B-Instruct-2507 with no reader adapter and encoder-free All-Layer KVs at 0.1 of the context's KV entries, initialized with Attention Matching's non-uniform fit and then trained.
- Agent trajectory compaction (Table 4) cuts the prefix at the first step boundary at or after 20k tokens (mean 20.7k) and encodes it with a Qwen3.5-2B LoRA encoder (r = 128) using Hidden Residuals into 2,000 rows, a 10× reduction.
- Multi-agent synthesis on DeepMath-103K (Table 5) encodes each of 3 solver runs alone at 0.1 with the same Qwen3.5-2B LoRA encoder, while the 9B reader stays frozen, and trains a reading step and a picking step toward the frozen 9B reading runs as text.
- The controlled HotpotQA ablations (Table 6) use a Qwen3-4B-Instruct-2507 reader with a rank-128 LoRA and compare Input Embeddings, Hidden Residuals at every fourth reader layer, and All-Layer KVs at compression 0.1 in a single encoder call.
- Across the Qwen3.5 encoder setups, training uses 8 examples per update, encoder learning rate 5×10⁻⁵, 50 warm-up updates, and a cosine schedule per phase, unless a table states otherwise.

---
## Reader / encoder Qwen3.5-9B, frozen / Qwen3.5-2B with a LoRA adapter (r = 128)

| Item | Setting |
|---|---|
| Write mode | Input Embeddings plus Hidden Residuals at every fourth reader layer |
| Compression | 0.1; the top k results are encoded as k/20 calls of 20 passages, question first |
| Reconstruction | FineWeb-Edu passages reproduced from their ACs: 2,000 updates |
| Task training | KL distillation toward the frozen 9B reading only the two gold passages as text. Stage 1: 5,600 updates on the BM25 top 20 with the gold passages injected. Stage 2: 2,400 updates on the top 100 or 200 |
| Optimization | 8 examples per update; encoder learning rate 5×10⁻⁵; 50 warm-up updates, cosine, per phase |
| Evaluation | The 1,000 test questions; greedy, at most 1,024 new tokens; the answer is the reply's last “Final answer:” line, correct when it contains a gold answer after normalization |
| Retrieval | BM25 (bm25s) over the 509,315 paragraphs of HotpotQA, querying with the question alone |
| Ideal recall | A gold document that BM25 missed replaces a non-gold result at a random position |
| Select → text | The untuned Qwen3.5-2B picks at most 2 of every 20 passages (greedy); the 9B reads the picks as text |

## Table 3. Corpus compression on LongHealth (Section 3.2)

| Item | Setting |
|---|---|
| Model | Qwen3-4B-Instruct-2507, frozen (no reader adapter is trained) |
| Corpus | LongHealth patients 1–20, grouped into 4 contexts of 5 patients; 400 questions |
| AC | Encoder-free All-Layer KVs at 0.1 of the context's KV entries. Initialized with Attention Matching's non-uniform fit (highest-attention keys, NNLS biases, least-squares values; self-study queries, at most 50,000 query vectors per KV head; per-KV-head budgets of at most 0.75). Keys, biases and values are then trained |
| Loss | KL toward the same model reading only the record of the question's patient (top-32 log-probabilities plus the remaining mass) |
| Training data | 17,764 synthetic question–answer pairs (self-study and multiple-choice questions), written and answered by Qwen3-4B-Instruct-2507 reading one patient's record; about 519 tokens per pair |
| Optimization | Learning rate 10⁻³, 25 warm-up updates, cosine, no gradient clipping; 8 pairs per update; 2,221 updates (one epoch); seed 0. One update adds about 1,037 training tokens per context |
| Evaluation | The 400 questions with Attention Matching's prompt and answer parser; temperature 0.7, top-p 0.8, top-k 20, at most 2,048 new tokens; one pass per point |
| Baselines | Long-context and gold-context references and AM Non-Uniform from Attention Matching's code (one pass each). Cartridges: as reported by Attention Matching at the same size |

## Table 4. Agent trajectory compaction (Section 3.3)

| Item | Setting |
|---|---|
| Tasks | LCA Bug Localization (Python, Java, Kotlin), split by repository. The 200 test tasks are the first evaluation tasks whose original run ended within 20k–50k tokens |
| Agent | Qwen3.5-9B, frozen, thinking on; temperature 1.0, top-p 0.95, top-k 20, presence penalty 1.5; at most 8,192 tokens per turn and 150 turns |
| Prefix | Cut at the first step boundary at or after 20k tokens (mean 20.7k) |
| AC | Qwen3.5-2B encoder with a LoRA adapter (r = 128); Hidden Residuals; the prefix becomes 2,000 rows (10×) |
| Reconstruction | FineWeb-Edu reconstruction (2,000 updates, shared with Section 3.1), then reconstruction of agent-run prefixes (241 updates) |
| Stage 1 | KL toward the frozen 9B reading the full prefix, on the original run's continuation, with prefixes cut at 16k, 20k and 24k tokens: 1,504 updates |
| Stage 2 | Cross-entropy on the shortest correct continuations of 20k prefixes: 545 updates |
| Optimization | 8 examples per update; encoder learning rate 5×10⁻⁵; 50 warm-up updates, cosine, per phase |
| Evaluation | Continuation budget of 50,000 tokens; a task is solved when the submitted file is among the files the fix changed; 3 runs per task. Difficulty: the original run's tokens after the cut |
| Text compaction | The same 9B writes the summary through the harness's compaction tool |
| Compaction time | One run at a time on one RTX PRO 6000: 30 summaries (6.16 s mean) and AC encodes after a warm-up (1.09 s mean) |

## Table 5. Multi-agent synthesis on DeepMath-103K (Section 3.4)

| Item | Setting |
|---|---|
| Data | DeepMath-103K problems of difficulty ≥ 7, split at random within each difficulty band: 50% test, 15% dev, 35% train. We evaluate every Mixed test problem plus 300 each with k = 0 and k = 3 (1,709 after removing inputs over 72k tokens; 286 / 376 / 748 / 299 at k = 0 / 1 / 2 / 3) |
| Solvers | 3 runs of Qwen3.5-9B with shell and Python tools, thinking on; temperature 1.0, top-p 0.95, top-k 20, presence penalty 1.5; at most 8,192 tokens per turn, 100 turns and 40k tokens per run |
| AC | Qwen3.5-2B encoder with a LoRA adapter (r = 128); the 9B reader stays frozen. Input Embeddings plus Hidden Residuals at every fourth reader layer; each run is encoded alone at 0.1 |
| Reconstruction | FineWeb-Edu reconstruction (2,000 updates), then reconstruction of solver runs (560 updates) |
| Reading step | Up to 2 fixed questions per training run, from 8 templates (e.g., what the run concluded in turn j, or how much to trust its final answer); KL toward the frozen 9B reading the run as text: 829 updates of 24 |
| Picking step | Training problems with k ∈ {1, 2}, in all 6 orderings; target “Correct agent: N”: 292 updates of 24 |
| Optimization | Encoder learning rate 5×10⁻⁵; 50 warm-up updates, cosine; checkpoints chosen on dev |
| Textual synthesis | The frozen 9B, thinking on, reads the 3 runs (full runs, results with summaries, or results only) and gives one answer; sampling as for the solvers, at most 64,000 new tokens; 5 samples, averaged |
| Textual pick | The frozen 9B reads the 3 full runs as text with the AC picker's instruction and outputs a label |
| Reference | The picking step on full runs as text, training a reader LoRA (r = 128, learning rate 2×10⁻⁵) |
| Evaluation | Answers checked with math-verify; picks averaged over the 6 orderings; majority-vote ties split evenly |
| Speed | 30 dev problems, one request at a time on one RTX PRO 6000; mean seconds per decision |

## Table 6. Training and ablations on controlled HotpotQA (Section 3.5)

| Item | Setting |
|---|---|
| Reader | Qwen3-4B-Instruct-2507 with a LoRA adapter (r = 128); learning rate 0 for the frozen-reader arms |
| Encoder | The reader's base with its own LoRA adapter (r = 128). Encoder-size arms: Qwen3-0.6B or Qwen3-1.7B with a linear skip into the reader's width (learning rate 10⁻⁴) |
| Write modes | Input Embeddings; Hidden Residuals at every fourth reader layer; All-Layer KVs |
| Compression | 0.1; the 20 passages are read in one encoder call, question first |
| Reconstruction | FineWeb-Edu reconstruction: 2,000 updates of 8 |
| Task training | Supervised fine-tuning on HotpotQA answers. Panels (a) and (c): 4,000 updates of 8. Panel (b): 11,200 updates of 8, one pass over about 90k questions; All-Layer KVs start from scratch |
| Optimization | Learning rates 2×10⁻⁵ unless stated above; 50 warm-up updates, cosine; no-context penalty λ = 1.0 when the reader trains |
| Text + reader LoRA | The same reader with a LoRA adapter (r = 128) trained on the same questions as text, with the same schedule |
| Evaluation | BM25 top 20 with both gold documents injected; one greedy sample. Panels (a) and (c): 200 HotpotQA validation questions. Panel (b): 1,000 other validation questions, every 800 updates |
| Time to first token | One request on one GPU |

**Covers:** Appendix hyperparameter/implementation tables, including the reader/encoder Qwen3.5-9B frozen configuration and Tables 3–6 (Sections 3.2–3.5), as given in the chunk for slug 08-reader-encoder-qwen3-5-9b-frozen.
