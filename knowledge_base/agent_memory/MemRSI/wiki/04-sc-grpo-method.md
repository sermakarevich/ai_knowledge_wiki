[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# SC-GRPO Method: State-Conditioned Rollouts and Recursive Policy–Harness Evolution
**In one sentence:** SC-GRPO trains the memory manager with session-level, state-conditioned candidate rollouts scored by frozen retriever/answer agents, and Recursive Policy–Harness Evolution then improves the policy and its training harness together through diagnose-propose-train-keep rounds.
## Key points
- Candidates share the same observed past and differ only in current memory decisions: `a_t^(j) ~ πθ(· | s_t, M_{t−1})` and `M_t^(j) = Execute(M_{t−1}, a_t^(j))` for `j = 1, ..., G` (Eq. 4).
- Each candidate bank `M_t^(j)` is scored on the session's questions `Q_t`, where a question is assigned to the session in which its last supporting clue appears and is never shown to the manager.
- Reward is `R_j = R_QA,j − R_fmt,j + λ_img R_img,j` (Eq. 5): answer quality minus malformed-transaction penalty plus an optional visual-evidence term weighted by `λ_img`.
- Advantages are group-standardized, `A_j = (R_j − R̄) / (std(R_{1:G}) + ε)`, applied to all tokens of transaction j via clipped GRPO with KL regularization (Eq. 6).
- Under fixed harness H0, the feedback rule cannot follow the policy's changing mistakes, so once the policy saturates, further gains require revising the rule based on the trained policy's failures.
- The harness is `H = (H_mem, H_sig, H_opt)`: bank construction/retrieval, what feedback is measured, and how feedback enters the update; learning under H for B updates is `θ′ = U_H^(B)(θ)` (Eq. 7) with fixed budget B and fixed evaluation read path.
- Each evolution round is: read failure report `D_k`, propose revision `r_k ~ π_{θk}(· | D_k, H_k)`, implement `H_k′ = H_k ⊕ r_k` with verification check, train `θ_k′ = U_{H_k′}^(B)(θ_k)`, and promote only if validation gain `ΔV_k(r_k) = V(U_{H_k⊕r_k}^(B)(θ_k)) − V(θ_k) > 0` (Eqs. 8–10, Algorithm 1).
- Experiments test three questions (RQ1 memory quality, RQ2 generalization, RQ3 recursive evolution) on Mem-Gallery, MemEye, and LoCoMo plus seven unseen transfer settings, using Qwen3.5-9B default manager/answer agent, frozen Llama-3.3 judge, GME retrieval of ten evidence units, and eleven controlled baselines.
---
## State-conditioned candidate rollouts
**Covers:** Eq. 4 and session-level scoring on Q_t

| Item | Detail from chunk |
|---|---|
| Action sampling | `a_t^(j) at ∼ πθ(· \| s_t, M_{t−1})` |
| Bank update | `M_t^(j) = Execute(M_{t−1}, a_t^(j)), j = 1, ..., G` (Eq. 4) |
| Design point | "Thus candidates face the same observed past and differ in their current memory decisions." |
| Scoring | "Each candidate bank is then scored by how well the frozen retriever and answer agent answer the questions assigned to this session, Q_t." |
| Question assignment | "A question is assigned to the session in which its last supporting clue appears, and it is never shown to the manager." |
| Surrogate objective | "Scoring M_t^(j) on Q_t is thus a session-level surrogate for the objective on the final bank M_T in Eq. 3." |

## Reward and GRPO advantage
**Covers:** Eqs. 5–6, H0 saturation

- Reward (Eq. 5): `R_j = R_QA,j − R_fmt,j + λ_img R_img,j`
- `R_QA` "measures answer quality" and `R_fmt` "penalizes transactions that are not well formed."
- `R_img` is "an optional term designed for tasks that depend heavily on visual evidence, weighted by λ_img" that "checks visual records against their source images and rewards descriptions that identify the right image among similar ones."
- Advantage (Eq. 6): `A_j = (R_j − R̄) / (std(R_{1:G}) + ε)`, `R̄ = (1/G) Σ_j R_j`; "the advantage A_j is applied to all tokens of transaction j through the clipped GRPO objective with KL regularization."
- Fixed-harness limit: "Under H0, what feedback is measured and how it is assigned are fixed before training begins. As the policy improves, however, the mistakes it still makes change, and a feedback rule chosen in advance cannot follow them. Once the policy saturates under H0, further gains require revising that rule, and which revision helps can only be seen from the failures of the trained policy."

## Recursive Policy–Harness Evolution
**Covers:** §3.3, Eqs. 7–10, Algorithm 1

- Round structure: "Each round of Recursive Policy–Harness Evolution has four steps (Fig. 3): the manager reads a report on its own failures, proposes a harness revision, trains under the revised harness for a fixed budget, and keeps the revision only if memory quality improves."
- "Because the proposer is the current manager, each revision targets the failures of the current policy."
- Harness components: "we instead evolve the pair (θ, H), where the harness has three components, H = (H_mem, H_sig, H_opt), each a possible revision target (Fig. 3)."
  - "`H_mem` governs how the bank is constructed and how records are retrieved (§3.1)."
  - "`H_sig` determines what feedback is measured, such as which outcomes are scored and how they become rewards."
  - "`H_opt` determines how that feedback enters the policy update, such as how rewards become advantages and how the update is regularized."
- "Which components are worth revising is left to the recursive process rather than fixed in advance (§4.4)."
- Budget notation (Eq. 7): `θ′ = U_H^(B)(θ)`; "Across revisions, the update budget B and the evaluation read path stay fixed."
- Diagnosis: "The report D_k combines training statistics with traces linking exposed entries to their writing operations, versions, and original observations. These traces expose stale states, missing updates, or unsupported descriptions and point to the harness component worth revising."
- Algorithm 1 steps: `D_k ← diagnostic report from the training rollouts of π_{θk}`, `r_k ∼ π_{θk}(· | D_k, H_k)`, `H_k′ ← H_k ⊕ r_k`, reject without training "if H_k′ fails verification", train `θ_k′ ← U_{H_k′}^(B)(θ_k)`, promote `(θ_k′, H_k′)` if `V(θ_k′) > V(θ_k)`, else keep `(θ_k, H_k)`.
- Revision form (Eq. 8): `r_k ∼ π_{θk}(· | D_k, H_k), H_k′ = H_k ⊕ r_k`; "A proposal identifies its target weakness, changed component, and expected learning effect."
- Example given: "a diagnosis that the bank confuses similar images could lead to a revision of how records are constructed (H_mem), of which outcomes are scored (H_sig), or of how the resulting rewards update the policy (H_opt); a proposal may change several components at once."
- Verification: "Before policy learning, each revision is checked to run on the intended decisions and produce finite learning signals; a revision that fails is rejected without training."
- Selection gain (Eq. 9): `ΔV_k(r_k) = V(U_{H_k⊕r_k}^(B)(θ_k)) − V(θ_k)`; "A revision's value shows only after the policy has learned under it, so selection compares memory utility after adaptation" with "the evaluation protocol held fixed."
- Promotion rule (Eq. 10): keep `(θ_k′, H_k′)` if `ΔV_k(r_k) > 0`, else `(θ_k, H_k)`; "V is a validation score on conversations held out from policy training and defined before evolution starts."
- "Reusing these conversations makes the gate a development signal; matched-continuation controls separately assess the effect of revision beyond the extra updates."
- "A rejected revision leaves the pair unchanged, and the next proposal starts from the same pair. We index retained pairs as E_0, E_1, ..., so E_i is the pair after the i-th accepted revision."
- Recursive coupling: "Each improvement changes which failures remain, so the next proposal must come from the updated agent. The retained manager stays the proposer in Eq. 8: its new memory outcomes refresh the diagnostic evidence, while H_{k+1} carries the useful mechanisms forward. Each revision therefore builds on both the current behavior and the revisions before it (§4.4)."

## Experiments setup in this chunk
**Covers:** §4 intro, §4.1 setup

- Research questions:
  - "RQ1: Memory quality. Does MemRSI outperform memory baselines, and how much does each of its components contribute?"
  - "RQ2: Generalization. Does learned memory transfer across benchmarks, answer agents, manager sizes, and model families?"
  - "RQ3: Recursive evolution. How much does Recursive Policy–Harness Evolution improve an SC-GRPO policy, and what changes drive those gains?"
- Benchmarks: "Mem-Gallery (Bei et al., 2026) for long-term multimodal conversational memory, MemEye (Guo et al., 2026) for fine-grained visual evidence and temporal change, and LoCoMo (Maharana et al., 2024) for reasoning over extended multi-session dialogue."
- Transfer settings: "MemLens (Ren et al., 2026), LongMemEval (Wu et al., 2025), LongMemEval-v2 Web and Enterprise (Wu et al., 2026), and PersonaMem (Jiang et al., 2025)" — "Together with MemEye and LoCoMo, these give seven settings unseen by the Mem-Gallery policy."
- Protocol: "The default answer agent is Qwen3.5-9B, with the same prompt and decoding for the controlled memory baselines; every answer is graded by a frozen Llama-3.3 judge. MemRSI retrieves ten evidence units with GME (Zhang et al., 2025b) and resolves their original source rounds."
- Baselines: eleven total — training-free (Full Memory Text, FIFO, RAG, Generative Agents, MemGPT, Full Memory Multimodal, NGM, AUGUSTUS, UniversalRAG) plus trained managers (Memory-R2, MemAgent); "all eleven baselines use the same frozen answer agent"; "GPT-5.6 Luna and Claude Sonnet 5 as frontier model references ... reported separately."
- Metric: "the judge score, defined as the mean grade assigned by a frozen Llama-3.3 judge under a five-level rubric"; "PersonaMem uses normalized multiple-choice exact match."
- Implementation: "The default manager is Qwen3.5-9B, and Gemma4-4B and Qwen3.8-27B test other sizes and model families." Stages: "MemRSI-Env (Memory Environment...), MemRSI-Warmup (+SFT), SC-GRPO (E_0), and MemRSI (+Recursive Policy–Harness Evolution)."
