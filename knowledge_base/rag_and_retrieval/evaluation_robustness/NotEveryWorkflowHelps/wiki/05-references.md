> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References and Appendix A.1: Evidence-State Extraction
**In one sentence:** This chunk is the reference-list tail plus Appendix A.1, which defines the frozen four-coordinate evidence state `e0 = [SNR0, Cov0, Con0, Conf0]` computed from top-3 E5 retrieval with no reference answer, alias, or supporting-fact annotation.
## Key points
- The initial evidence state is `e0 = State(q, D0)` where `D0 = {p1, p2, p3}` is the top-3 E5 probe output with scores `zj`, and the four coordinates are SNR (retrieval relevance), Cov (coverage), Con (contradiction), and Conf (executor closed-book confidence).
- SNR0 is a relevance percentile: E5 embeddings are l2-normalized so `zj` is cosine similarity, `rj = clip((zj + 1)/2, 0, 1)`, `epsilon = 10^-6`, and `SNR0 = F_disc(SNR_raw)` where `F_disc` is the empirical CDF on the discovery pool frozen before verification, with pre-calibration 10th/50th/90th percentiles 0.868, 0.894, and 0.919.
- Coverage and contradiction come from a shared DeBERTa-v3-base encoder (184M parameters) with two sigmoid heads: `Cov0 = pi_cov(q, D0)` for whether passages support an answer without unsupported assumptions, and pairwise `duv = pi_con(q, pu, pv)` aggregated as `Con0 = max_{1<=u<v<=k0} min(ru, rv) duv`, with `Con0 = 0` for fewer than two passages.
- Both heads minimize binary cross-entropy against the frozen executor's normalized Yes probabilities; the distillation pool has 2,000 unique discovery states (one per question, disjoint from verification/certification/development/RL/test), 1,600 for fitting and 400 reserved for held-out evaluation, with student-teacher Spearman 0.87 for coverage and 0.83 for contradiction, and substituting teacher scores leaves all eight leaf actions unchanged (Table 6).
- Encoder optimization initializes from `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli`, contradiction-head weight/bias as contradiction row minus mean of entailment and neutral rows, coverage weights from `N(0, 0.02)` with zero bias, dropout 0.1, 512-token cap with at most 64 question tokens, 3 epochs with AdamW (lr `2 x 10^-5`, `(beta1, beta2) = (0.9, 0.999)`, `epsilon = 10^-8`, weight decay 0.01 excluding biases/norms, gradient clipping 1.0), batches of 16 states (microbatch 8, accumulation 2), 300 updates with 30 linear warm-up then linear decay, bfloat16 on one H100, final checkpoint retained without selection on the 400-state slice, then frozen.
- Executor confidence `Conf0 = exp(l_Yes) / (exp(l_Yes) + exp(l_No))` comes from a question-only prompt with `D0` withheld, using unprefixed case-sensitive `Yes`/`No` (Qwen vocab IDs 9454 and 2753; GPT-5.4 matched by UTF-8 bytes (89, 101, 115) and (78, 111)), GPT-5.4 via `/v1/chat/completions` with `gpt-5.4-2026-03-05`, `reasoning effort=none`, `max completion tokens=1`, `logprobs=true`, `top logprobs=20`, temperature and `top_p` both 1; both labels must have finite log probabilities at the first position or the run is invalid, computed once per question/executor per run and cached.
- The reference tail visible in this chunk cites HotpotQA (Yang et al. 2018), multi-hop reading comprehension across documents (Welbl et al. 2018), HiPRAG (Wu et al. 2026), SkillRL (Xia et al. 2026a), Search-P1 (Xia et al. 2026b), RAG-Gym (Xiong et al. 2025), Corrective RAG (Yan et al. 2024), Qwen3 technical report (Yang et al. 2025), SeaKR (Yao et al. 2025), conflict handling (Ye et al. 2026), process vs. outcome reward (Zhang et al. 2025), co-evolving skills (Zhang et al. 2026), ExpeL (Zhao et al. 2024), and offline multi-action policy learning (Zhou et al. 2023).
---
## Reference-list tail
**Covers:** bibliography tail before Appendix A (pp. 13–14 in chunk pagination)

The chunk opens mid-entry: "In _Proceedings_ _of_ _the_ _42nd_ _International_ _Conference_ _on_ _Machine_ _Learning_, volume 267 of _Proceedings of Machine Learning Research_, pp. 63897–63911. PMLR, 2025b." followed by full entries for Welbl et al. 2018; Wu et al. 2026 (HiPRAG, ICLR 2026); Xia et al. 2026a (SkillRL, arXiv:2602.08234); Xia et al. 2026b (Search-P1, ACL 2026 Industry Track pp. 517–534); Xiong et al. 2025 (RAG-Gym, arXiv:2502.13957); Yan et al. 2024 (Corrective RAG, arXiv:2401.15884); Yang et al. 2025 (Qwen3 technical report, arXiv:2505.09388); Yang et al. 2018 (HotpotQA, EMNLP 2018 pp. 2369–2380); Yao et al. 2025 (SeaKR, ACL 2025 long papers pp. 27022–27043); Ye et al. 2026 (AAAI vol. 40 pp. 34423–34431); Zhang et al. 2025 (NeurIPS vol. 38 pp. 58701–58729); Zhang et al. 2026 (arXiv:2606.08755); Zhao et al. 2024 (ExpeL, AAAI vol. 38 pp. 19632–19642); Zhou et al. 2023 (_Operations Research_ 71(1):148–183).

No claims beyond citation metadata are present in this portion.

## A.1 Evidence-state extraction
**Covers:** Appendix A.1 (pp. 15–17 in chunk pagination)

Verbatim setup:

> "The top-3 E5 probe returns passages D0 = {p1, p2, p3} and scores zj."
> "e0 = State(q, D0) = [SNR0, Cov0, Con0, Conf0]"
> "SNR, Cov, and Con describe retrieval relevance, coverage, and contradiction; Conf is the executor's closed-book confidence."
> "Extraction uses no reference answer, answer alias, or supporting-fact annotation."

The frozen feature map is stated as equation (5) with coordinates in [0, 1].

## Retrieval relevance (SNR)
**Covers:** Appendix A.1, equation (6)

Verbatim mechanism: "E5 embeddings are l2-normalized, so zj is a cosine similarity. For k0 = 3 and rj = clip((zj + 1)/2, 0, 1)" then SNR_raw is the signal-to-noise ratio of `rj` versus `(1 - rj)` with `epsilon = 10^-6`, and `SNR0 = F_disc(SNR_raw)` where "F_disc is the empirical CDF on the discovery pool, frozen before verification."

Exact numbers from chunk:

- `epsilon = 10^-6`
- Pre-calibration percentiles: 10th 0.868, 50th 0.894, 90th 0.919
- "Thus SNR is a relevance percentile, approximately uniform on discovery up to ties; it is neither an absolute similarity threshold nor an answer-presence probability."
- "For fixed k0, this statistic is a positive affine transform" of the sum of `rj`; "Calibrating a separate empirical CDF on that sum gives identical percentiles" and "does not add information beyond aggregate relevance."
- "All matched diagnostic arms use the stated frozen transformation."

## Coverage and contradiction
**Covers:** Appendix A.1, equations (7)–(8)

> "A shared DeBERTa-v3-base encoder (184M parameters) has two sigmoid heads pi_cov and pi_con. The coverage head receives the question and numbered passages and estimates whether they support an answer without unsupported assumptions: Cov0 = pi_cov(q, D0), (7)"

> "The contradiction head scores each unordered pair for incompatible claims relevant to the question, duv = pi_con(q, pu, pv): Con0 = max_{1<=u<v<=k0} min(ru, rv) duv, (8)"

Additional rules stated: "We set Con0 = 0 for fewer than two passages. The relevance weight limits the influence of off-topic conflicts. With three passages, the coverage sequence and three passage pairs are padded and scored in one batch."

## Distillation and freezing
**Covers:** Appendix A.1, distillation paragraph

- "The contradiction head is initialized from an MNLI checkpoint."
- "Both heads minimize binary cross-entropy against the frozen executor's normalized Yes probabilities under the prompts in Appendix A.2."
- "The distillation pool contains 2,000 unique discovery states, one per question, disjoint from verification, certification, development, RL, and test questions."
- "We use 1,600 states for fitting and reserve 400 for held-out encoder evaluation."
- "The two bare-protocol traces per discovery question share the corresponding state and differ only in downstream execution."
- "Teacher targets use observed questions and passages, not benchmark answer labels."
- "Both heads are frozen before paired verification."
- "On the 400-state held-out slice, student–teacher Spearman correlations are 0.87 for coverage and 0.83 for contradiction."
- "Substituting teacher scores in Verify leaves all eight leaf actions unchanged (Table 6)."

## Encoder optimization
**Covers:** Appendix A.1, encoder-optimization paragraph

Exact settings quoted from chunk:

- "Initialize the shared backbone, tokenizer, and pooler from MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli."
- "For the sigmoid contradiction head, initialize its weight and bias as the contradiction row minus the mean of the entailment and neutral rows of the NLI classifier; initialize coverage weights from N(0, 0.02) with zero bias."
- "Apply dropout 0.1 before both linear heads."
- "Each complete encoder sequence has at most 512 tokens, including the question, passage labels, and all special tokens."
- "The first segment contains at most 64 question tokens; the second contains numbered evidence."
- Truncation/padding rule: "After subtracting the retained question length, label tokens, and the tokenizer's special-token count from 512, divide the remaining positions equally among passage texts, allocating remainder positions by retrieval rank. Right-truncate each passage without redistributing unused positions, then pad with a corresponding attention mask."
- "Coverage and each contradiction pair follow this same total-length cap. Use the same retained text for teacher targets and deployment."
- "Within each discovery dataset, apply the fixed answer-independent ordering described in Appendix B.1; assign the first 800 states to fitting and the remaining 200 to evaluation, keeping all pairs together."
- Loss: "Minimize half the coverage BCE plus half the mean BCE over available contradiction pairs; omit the pair term when no pair exists."
- Optimizer: "Update the entire backbone and both heads for three epochs using AdamW, learning rate 2 x 10^-5, (beta1, beta2) = (0.9, 0.999), epsilon = 10^-8, weight decay 0.01 excluding biases and normalization parameters, and gradient clipping 1.0."
- Schedule/batching: "Use batches of 16 states (microbatch 8, accumulation 2), 300 updates, 30 linear warm-up updates, then linear decay to zero; use a fixed initialization and shuffling stream. Use bfloat16 on one H100 and retain the final checkpoint without selecting on the 400-state evaluation slice. Freeze all extractor parameters thereafter."

## Executor-specific confidence
**Covers:** Appendix A.1, confidence paragraph plus equation (9)

- "A question-only prompt asks whether the executor can answer from internal knowledge, with D0 withheld."
- Token/label rule: "The Yes/No token strings and token IDs are the unprefixed, case-sensitive strings Yes and No. For both Qwen/Qwen3-8B and Qwen/Qwen3-32B, their vocabulary IDs are 9454 and 2753, respectively; whitespace-prefixed alternatives are not pooled."
- GPT-5.4 settings: "/v1/chat/completions with gpt-5.4-2026-03-05, reasoning effort=none, max completion tokens=1, logprobs=true, and top logprobs=20. Temperature and top-p are both 1 for this diagnostic."
- "Labels are matched by the returned UTF-8 bytes (89, 101, 115) and (78, 111). Both labels must have finite log probabilities at the first output position; a missing label invalidates the run. No substitute score or question exclusion is used."
- Equation (9): `Conf0 = exp(l_Yes) / (exp(l_Yes) + exp(l_No))` from "First-position logits for Qwen3, or log probabilities for GPT-5.4."
- "Qwen3 reads the next-token logits in a forward pass without generating a token; GPT-5.4 generates one diagnostic token."
- "Input counts use the full serialized prompt, including model-specific chat-template tokens."
- "Conf is computed once per question and executor within each run, then cached across paired continuations and repeated probes. The cache is reset when the executor, prompt, or extraction settings change."
- "Conf is not distilled because it measures the routed executor's knowledge."
- "Cross-executor transfer recomputes Conf while retaining the other coordinates (Appendix C.8). The fixed-routing post-training experiment retains its pre-training assignments (Appendix C.7)."

## Table 3 stub
**Covers:** end of chunk

The chunk ends with the Table 3 caption start: "Table 3: State coordinates and dependencies. Evidence dependence denotes a function of the retrieved passages." No table body is present in this chunk, so no rows are reported here.

Figures in chunk: `../images/source-p15-1.png` (uncaptioned page-break image before Appendix A) and `../images/source-p17-1.png` (equation-9 image adjacent to the Conf0 formula already transcribed in prose) are not embedded because neither carries information the prose cannot supply.
