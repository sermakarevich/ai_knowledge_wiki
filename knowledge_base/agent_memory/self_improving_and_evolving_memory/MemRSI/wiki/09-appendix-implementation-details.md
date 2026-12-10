[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix A Implementation Details (Benchmarks, Inference, Policy Learning, Recursive Evolution)
**In one sentence:** Appendix A specifies the exact benchmark sizes, greedy inference/scoring protocol, SFT+RL policy training setup, and the 9B recursive-evolution selection protocol with credit-conservation checks used in MemRSI.
## Key points
- MemLens uses a pinned agent subset of 195 questions, 2,613 sessions, and 2,494 resolved images; LongMemEval-cleaned has 500 questions and LongMemEval-v2 keeps browser screenshots and question images.
- All training-free baselines share the dataset adapter and answer agent but keep their own storage/retrieval; Memory-R2 uses its public checkpoint/prompt with constrained JSON decoding and published no-op fallback, while MemBuilder and Memory-T1 are omitted for lack of complete public weights.
- Evaluation decodes manager transactions greedily with thinking disabled (temperature 0, top-p 1, seed 42) in a 262,144-token engine context with up to 229,376 input and 32,768 output tokens.
- The frozen read path ranks evidence by cosine similarity with gme-Qwen2-VL-2B-Instruct, selects ten units, and merges original source rounds in order without duplicates; write/update retrieval uses Qwen3-VL-Embedding-2B.
- Policy init uses Gemini 3.1 Pro demos plus Mem-Gallery SFT for 3 epochs on 69 audited transactions from 6 dialogues (7th held out, LoRA rank 16 / scale 32, prompt tokens excluded); RL uses 181 sessions and 1,091 grounded questions from 15 training dialogues with 8 rollouts per session at temperature 1.
- RL reward is answer F1 (0.85) plus category-balanced answer quality (0.15) with penalties for truncation, duplicates, missing EOS, excessive length, invalid image refs, and missing entities; updates use 8 groups of 8 rollouts, AdamW at 1e-5, grad clip 1, KL β=0.03, manager cap 8,192 tokens.
- The 9B search allows at most 10 rejected revisions (A1–A10), retains 4 (E1–E4), runs 10 updates / 640 trajectories per candidate with LRs 1e-5 and 2e-6 for the first two retained revisions then 1e-6, selected on 426 dev questions from 4 held-out conversations.
- Retained revisions redistribute session group advantage Ag into span advantages via Eq. 11 subject to conservation, with zero credit for spans lacking replay support and pre-training checks for activation, finite values, support mask, and conservation.
---
## A Implementation Details
**Covers:** Appendix A header and contents list (A.1–A.4, B–E outline, p. 18–19)

Contents as listed in chunk: A.1 Benchmarks and Baselines (p. 19), A.2 Inference and Scoring (p. 19), A.3 Policy Learning (p. 19), A.4 Recursive Evolution Protocol (p. 19), plus B Additional Results, C Case Studies, D Error Analysis, E Prompts.

## A.1 Benchmarks and Baselines
**Covers:** Section A.1 (p. 19)

Benchmark coverage: "MemLens uses the pinned agent subset of 195 questions, 2,613 sessions, and 2,494 resolved images. LongMemEval-cleaned contains 500 questions, and LongMemEval-v2 keeps its browser screenshots and question images."

Baseline adaptation: "All training-free baselines share the dataset adapter and answer agent while keeping their own storage and retrieval mechanisms. Memory-R2 uses its public checkpoint and prompt, constrained JSON decoding, and the published no-op fallback, and MemAgent is reported as a second trained manager. MemBuilder (Shen et al., 2026) and Memory-T1 (Du et al., 2026) are omitted because complete public weights are unavailable."

## A.2 Inference and Scoring
**Covers:** Section A.2 (p. 19)

- Manager decoding: greedy with thinking disabled (temperature 0, top-p 1, seed 42), up to 229,376 input tokens and 32,768 output tokens in a 262,144-token engine context.
- Retrieval: write/update retrieval uses Qwen3-VL-Embedding-2B; answering read path frozen — rank by cosine similarity with gme-Qwen2-VL-2B-Instruct, select ten units, merge original source rounds in order without duplicates.
- Answer agent (unless noted): BF16 Qwen3.5-9B with medium thinking effort, 32,768-token context, 4,096-token output cap, temperature 0; PersonaMem uses same context limit.
- Retries: empty/truncated answers retried once with thinking disabled and 256-token cap.
- Scoring: "The judge score averages Llama-3.3 grades, and rounded accuracy counts grades of at least 0.5. Benchmark-specific token F1 is preserved, and PersonaMem uses normalized MCQ exact match."

## A.3 Policy Learning
**Covers:** Section A.3 (p. 19)

Policy initialization: "Gemini 3.1 Pro generates demonstration transactions from each session, the current bank, and the available operations. Mem-Gallery SFT trains for three epochs on 69 audited transactions from six dialogues, with a seventh held out, using LoRA rank 16 and scale 32 and excluding prompt tokens from the loss. RL uses 181 sessions and 1,091 grounded questions from 15 training dialogues. A question is scored after its last supporting clue appears and stays hidden from the manager. Each session receives eight rollouts at temperature 1, all starting from the same historical state and each executed on its own bank copy. Prefix banks are generated greedily and refreshed between epochs."

Outcome learning: "The reward combines answer F1 (0.85) with category-balanced answer quality (0.15) and penalizes truncation, duplicate actions, missing EOS, excessive length, invalid image references, and missing answer entities. A validity gate blocks positive advantage for recovered invalid writes. Each update uses eight groups of eight rollouts, AdamW at 10−5, gradient clipping at 1, and KL weight β = 0.03 against the policy at the start of the round, with manager rollouts capped at 8,192 tokens. Training rewards use deterministic answers with thinking disabled and a 256-token cap, while formal evaluation uses the frozen protocol above."

## A.4 Recursive Evolution Protocol
**Covers:** Section A.4 (p. 19) including selection, credit revisions, and audit trail

Selection protocol: "Because of the computational budget, the 9B search allows at most ten rejected revisions (A1–A10) and stops early when this limit is reached; by then, four revisions have been retained (E1–E4; Table 7). Each 9B candidate starts from its recorded parent. A completed run uses ten updates and 640 sampled trajectories on the same episode schedule, with learning rates of 10−5 and 2 × 10−6 for the first two retained revisions and 10−6 for later searches. The BF16 Qwen3.5-9B proposer receives the current harness, training outcomes, diagnostic evidence, and protocol constraints, and returns one revision. Revisions are selected on 426 questions from four conversations held out from policy training; this development set is reused across candidates. GME Top-10 retrieval, merged original-round evidence, the thinking 9B answer agent, and the Llama-3.3 judge stay fixed. The continuation control matches the update count of the retained path, excluding evaluations of other proposals."

Credit revisions and implementation checks: "The retained revisions (§4.4) all redistribute credit within a transaction. Such a revision splits the actions a1:n of one transaction into spans with a segmentation rule SegH and estimates the contribution ∆i of each span by bounded executor replay. A credit router CH then redistributes the session-level group advantage Ag of Eq. 6 into span-level advantages Ae1:n, subject to conservation:"

```text
Ae1:n = CH(Ag, SegH(a1:n), ∆1:n),
Σi Aei = Ag.   (11)
```

"Both SegH and CH are part of the harness and can change across revisions. Spans without replay support receive zero credit. Before training, each revision is checked for activation, finite values, the support mask, and conservation of credit, and it is selected by memory utility after training."

Audit trail: "Proposals, diffs, training settings, checkpoints, and available evaluations are retained. Coding-assisted repairs to trace alignment and to numerical or conservation guards are recorded separately."

## Overflow content in chunk (Table 4, Figure 8, B.1 start)
**Covers:** p. 19–20 spillover (Table 4, Figure 8, §B.1 fragment also present in chunk)

Table 4 Mem-Gallery results by task category, judge scores (%) under fixed read path, Qwen3.5-9B backbone:

| Stage | FR | VS | TTL | TR | VR | MR | KR | CD | AR | Overall |
|---|---|---|---|---|---|---|---|---|---|---|
| Env | 81.5 | 78.4 | 90.8 | 83.3 | 80.3 | 73.6 | 84.7 | 100.0 | 90.5 | 83.8 |
| Warmup | 83.7 | 84.2 | 88.1 | 100.0 | 70.2 | 77.7 | 69.4 | 100.0 | 84.5 | 83.2 |
| MemRSI | 84.2 | 90.3 | 90.5 | 100.0 | 82.7 | 82.4 | 83.3 | 100.0 | 86.9 | 88.0 |

Categories: "memory extraction and adaptation (FR: factual retrieval, VS: visual-centric search, TTL: test-time learning), memory reasoning (TR: temporal reasoning, VR: visual-centric reasoning, MR: multi-entity reasoning), and knowledge management (KR: knowledge resolution, CD: conflict detection, AR: answer refusal) (Bei et al., 2026)."

Figure 8 (359 session transactions pooled over three benchmarks, policies trained on Mem-Gallery): (a) Complete 95.8 (Env) → 98.1 (MemRSI); Duplicate-free 92.8 → 94.4; (b) source rounds linked per record increase over MemRSI-Env: Mem-Gallery +60%, MemEye +24%, LoCoMo +136%.

B.1 fragment: largest gains over MemRSI-Env in temporal reasoning, visual-centric search, multi-entity reasoning; answer refusal drops 90.5 → 86.9 ("with a richer bank, the answer agent more often finds related evidence and answers questions it should decline"); trained manager writes more complete/duplicate-free transactions linking more source rounds.
