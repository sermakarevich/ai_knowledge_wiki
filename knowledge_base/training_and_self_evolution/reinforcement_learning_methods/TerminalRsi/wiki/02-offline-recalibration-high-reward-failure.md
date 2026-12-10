> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Offline recalibration doubles divisors for high-reward-failure
**In one sentence:** Offline recalibration doubles SPR divisors for high-reward-failure families and quarters them for long, low-reward families with a frozen phase-local lookup, while TB-GAE assigns credit at turn boundaries and RPR-1/RPR-2 implement phase-adaptive training that improves retained benchmark scores.
## Key points
- Offline recalibration doubles divisors for high-reward-failure families and quarters them for long, low-reward families, with failure suppression taking precedence (Appendix B).
- The resulting lookup is frozen within phase and introduces neither per-batch normalization nor a current-trajectory length bonus.
- SPR progress term has positive first derivative and negative second derivative, every failure scores below one and every success at least one, matched counts/family/report validity give success exactly one extra unit, with bound 0 ≤ R_SPR < 2 implying reward variance at most one.
- TB-GAE links generated positions `u_j` with pre-token values `v_j = V(h_uj)`, turn IDs `t(j)`, and causally assigned rewards, using clock `(1,1)` within a turn and `(γ_turn, λ_turn)` across turns with `0 ≤ γ_turn, λ_turn ≤ 1`, so crossing `B` turn boundaries attenuates by `(γ_turn λ_turn)^B`.
- Exact cross-chunk continuation requires both `v_b+1` and `A_b+1` or an unsplit reverse scan; keeping value bootstrap but resetting the trace loses `A[full]_j − A[cut]_j = W_{j,b+1} A[full]_{b+1}`.
- RPR uses clipped surrogate `L_π = −E_j min{ρ_j A_j, clip(ρ_j, 1−ϵ_l, 1+ϵ_h) A_j}` and clipped value loss with `ϵ_V = 4.00`, policy clipping `ϵ_l = 0.30` and `ϵ_h = 5.00` (thresholds 0.70 and 6.00), no KL or entropy term (both 0.00), with samples weighted equally.
- RPR-1 uses actor rate `5 × 10^−7` and critic rate `1.5 × 10^−5`; RPR-2 reduces actor rate fivefold to `1 × 10^−7` while retaining critic rate, with 4 critic-only calibration updates, retained local steps 20 and 18, global batches 256 oversampled to 288, and Terminal-RSI-27B reaching 19.84% / 86.52% / 16.95% / 79.00% / 0.37 / 6.00 in Table 2.
---
## Offline recalibration and SPR ordering and stability
**Covers:** Opening recalibration paragraph through SPR ordering/stability (Appendix B)

> "Offline recalibration doubles divisors for high-reward-failure families and quarters them for long, low-reward families, with failure suppression taking precedence (Appendix B). The resulting lookup is frozen within phase; it introduces neither per-batch normalization nor a current-trajectory length bonus."

- SPR's progress term `g_f(P) = P / (P + D_f')` has `g_f'(P) = D_f' / (P + D_f')^2 > 0` and `g_f''(P) = −2 D_f' / (P + D_f')^3 < 0`.
- Note: equations in the chunk body are OCR-garbled with bracket fragments (e.g. `_[D][′]_`, `_[P]_`), transcribed here in cleaned form without changing the claimed formula.
- "Every failure scores below one and every success at least one; matched counts, family, and report validity give success exactly one extra unit."
- "There is no uniform positive margin, nor equivalence to maximizing success probability or potential-based policy invariance [29]."
- "The bound 0 ≤ R_SPR < 2 implies reward variance at most one, not lower gradient variance or convergence."
- "Both rewards are computed at rollout completion: density means progress resolution, unlike step-level reasoning supervision [24]."
- "Credit assignment must preserve each reward's causal location and multiplicity."

## TB-GAE: turn-boundary credit assignment
**Covers:** Section 2.3, Equations (8)–(10)

- "Standard GAE uses δ_i = r_i + γ (1 − d_i) V_{i+1} − V_i and A_i = δ_i + γλ (1 − d_i) A_{i+1} [34]."
- "Observation nodes introduce decay without policy decisions, even when their losses are masked. SAO skips observation gaps; TB-GAE adds a turn-boundary clock and fixed-input cross-partition continuation [13]."
- "TB-GAE links generated positions u_j with pre-token values v_j = V(h_uj), turn IDs t(j), and causally assigned rewards r̃_j. Observations condition values but are not recursion nodes."
- Clock (8):

  `(Γ_j, Λ_j) = (1, 1), t(j+1) = t(j), (γ_turn, λ_turn), t(j+1) ≠ t(j).`
- "Here 0 ≤ γ_turn, λ_turn ≤ 1, d_j marks true termination, and w_j = Γ_j Λ_j (1 − d_j)."
- "At termination use zero successor value and trace, with Γ_j = Λ_j = 1 without querying a nonexistent turn."
- Recursion (9):

  `δ_j[TB] = r̃_j + Γ_j (1 − d_j) v_{j+1} − v_j, A[TB]_j = δ_j[TB] + w_j A[TB]_{j+1}.`
- Target/weights form (10): with target `G[TB]_j = A[TB]_j + v_j`, weights `W_{j,k}`, empty products one, and terminal `v_L = A_L = 0`, `A[TB]_j = sum_{k=j}^{L−1} W_{j,k} δ_k[TB].`
- "Crossing B turn boundaries gives attenuation (γ_turn λ_turn)^B for fixed retained inputs, independently of observation length or within-turn token count."
- "Changing clocks removes text-length-driven decay but also changes the discounted objective."

## Prefix sensitivity, cross-chunk continuation, and critic error
**Covers:** Section 2.3 continued, Equations (11)–(13), Appendix C

- "If turn t has reward r_t only at its final generated token, let n start the next turn and d_t mark current-turn termination. Telescoping within the turn yields":

  `U_t = r_t + γ_turn (1 − d_t)(v_n + λ_turn A_n), (11) A_j = U_t − v_j, G_j = U_t.`
- "Distinct v_j give prefix-specific advantages despite a shared return. Terminal successor terms vanish; each reward occurs once."
- "Unit clocks yield A_j = [complete-episode residual sum] − v_j on complete episodes, matching standard GAE only when inputs, values, reward placement, and endpoints agree."
- "Exact cross-chunk continuation. Keeping the value bootstrap but resetting the trace at b loses":

  `A[full]_j − A[cut]_j = W_{j,b+1} A[full]_{b+1}. (12)`
- "Exact continuation requires both v_{b+1} and A_{b+1}, or an unsplit reverse scan."
- "Task-defined terminal budgets set d = 1; sampling cuts and computational partitions do not automatically terminate the task. Unknown future traces require approximate cutoffs."
- "For a complete terminal episode, define e_j = v_j − v_j^π and B_{j,k} = W_{j,k−1} Γ_{k−1} (1 − d_{k−1}). Critic error contributes":

  `ΔA_j = −e_j + sum_{k=j+1}^{L−1} B_{j,k} (1 − Λ_{k−1}) e_k. (13)`
- "Observation bootstrap terms are absent and intermediate within-turn errors cancel, while −e_j remains."
- "With fixed retained-chain weights, Var(A_j) = W_j^⊤ Σ_δ W_j, where Σ_δ is residual covariance."
- "Appendix C gives derivations and boundary checks."

## RPR objectives and two-level critic warmup
**Covers:** Section 2.4, Equation (14)

- "RPR-1 recomputes π_old using the training-side old actor."
- "Our asynchronous one-step-ahead execution decouples sampling from gradient updates, maximizing compute utilization while maintaining robust off-policy stability under bounded implementation latency [47]."
- "Let y_j be the token at retained position u_j, with detached pre-update v_j, A_j, and G_j, and ρ_j = π_θ(y_j | h_uj) / π_old(y_j | h_uj)."
- "For batch B, define E_j[f_j] ... with each sample containing at least one valid token. Samples, not individual batch tokens, receive equal weight."
- Objectives (14):

  `L_π = −E_j min{ρ_j A_j, clip(ρ_j, 1 − ϵ_l, 1 + ϵ_h) A_j}, L_V = E_j max{(V_φ(h_uj) − G_j)^2, (V̄_j − G_j)^2}.`
- "Here V̄_j = v_j + clip(V_φ(h_uj) − v_j, −ϵ_V, ϵ_V) and both phases use ϵ_V = 4.00."
- "Policy clipping uses ϵ_l = 0.30 and ϵ_h = 5.00, giving surrogate thresholds 0.70 and 6.00, [13, 35, 48]; effectively accommodating high-value exploratory actions while suppressing destructive ratio divergence during off-policy updates."
- "No KL or entropy term is used; both coefficients are 0.00."
- "Scope. TB-GAE is utilized to handle long-horizon turn boundaries and prevent variance accumulation as interaction depth increases."
- "To evaluate the precise shaping of SPR without confounds from policy and optimizer shifts, fixed-trajectory rescoring directly verifies reward-assignment fidelity prior to online policy optimization."

## Implementation and empirical results
**Covers:** Section 3 through Section 3.1, Tables 1–2

- "We instantiate Terminal-RSI on Qwen3.8-27B with a 262,144-token model context capacity, adopting T1's slime coordination, Megatron optimization, SGLang sampling, and Harbor-based execution [12, 38, 46, 55, 56]."
- "Rollouts overlap optimization in a one-rollout-batch-ahead pipeline, corresponding to the step-wise off-policy setting of one."
- "Our 3,000-task pool combines 2,400 semantic-verifier tasks and 600 supplementary terminal tasks."
- "Scientific Workflow Reconstruction (SWR) supplies execution-grounded supervision through hidden semantic checks on reconstructed scientific programs [20]. SWR100 has no task overlap with this training pool."
- "Semantic grading resolves partial progress at verification, not necessarily after every action."
- "RPR-1 uses actor rate 5 × 10^−7 and critic rate 1.5 × 10^−5, updating values on a faster optimization scale."
- "After RSR-2, RPR-2 reduces the actor rate fivefold to 1 × 10^−7 while retaining the critic rate; both actor schedules are constant within phase."
- "The smaller actor rate is intended to limit disruptive changes while the inherited critic recalibrates."
- "This schedule accompanies FDR in RPR-1 and SPR in the retained Long-Reward RPR-2 branch; ordinary RPR-2 retains FDR."
- "Critic preparation and phase-local calibration follow Section 2.1, building on value-initialization precedents [46, 49, 50]."

**Table 1: Refinement adapts policy updates while preserving the critic learning scale.**

| Setting | RPR-1 | RPR-2 |
|---|---|---|
| Initial actor | RSR-1 | RSR-2 |
| Initial critic | Warm-up Critic Model | Retained RPR-1 critic |
| Reward | FDR | SPR |
| Actor learning rate | 5 × 10^−7 | 1 × 10^−7 |
| Critic learning rate | 1.5 × 10^−5 | 1.5 × 10^−5 |
| Critic-only calibration | 4 updates | 4 updates |
| Value / critic-gradient clip | 4.00 / 100.00 | 4.00 / 100.00 |
| Retained local step | 20 | 18 |

Shared-settings note from chunk: "the ordinary RPR-2 branch uses FDR rather than SPR."

- "Both optimization phases configure global batches of 256 with oversampling to 288 requests to minimize long-tail sample latency, generating one response per task."
- "We apply Megatron 3D parallelism coupled with context parallelism of degree 4, setting the per-GPU token budget to 8,192 and the log-probability chunk size to 1,024."
- "Across both stages, PPO retains conservative policy clipping with bounds [0.30, 5.00] of ϵ_low and ϵ_high, an actor gradient clipping threshold of 1.00, and zero KL penalties."
- "Additionally, RPR-2 incorporates dynamic sample balancing, a unit microbatch size, and sequence padding aligned to multiples of 2,048 tokens to address heterogeneous trajectory lengths."
- "Finally, the retained local optimization steps of 20 and 18 are distinguished from the nominal rollout horizon."

**Table 2: The retained sequence improves all benchmark scores over Base.**

| Checkpoint | Terminal-Bench 4.0 | Terminal-Bench 2.1 | Terminal-Bench 3.0 | Terminal-Bench Hard | LHTB | SWR100 |
|---|---|---|---|---|---|---|
| Base | 0.00 | 51.70 | 0.00 | 31.00 | 0.21 | 3.00 |
| PPO | 0.00 = 0.00 | 48.31 ↓ 3.39 | 1.43 ↑ 1.43 | 39.00 ↑ 8.00 | - | - |
| RSR-1 | 6.10 ↑ 6.10 | 70.10 ↑ 18.40 | 6.80 ↑ 6.80 | 54.00 ↑ 23.00 | 0.29 ↑ 0.08 | 5.00 ↑ 2.00 |
| RPR-1 | 16.67 ↑ 10.57 | 77.53 ↑ 7.43 | 14.29 ↑ 7.49 | 69.50 ↑ 15.50 | 0.30 ↑ 0.01 | 6.00 ↑ 1.00 |
| RSR-2 | 17.46 ↑ 0.79 | 86.52 ↑ 8.99 | 15.00 ↑ 0.71 | 76.00 ↑ 6.50 | 0.31 ↑ 0.01 | 6.00 = 0.00 |
| Terminal-RSI-27B | 19.84 ↑ 2.38 | 86.52 = 0.00 | 16.95 ↑ 1.95 | 79.00 ↑ 3.00 | 0.37 ↑ 0.06 | 6.00 = 0.00 |

Table notes from chunk: "Retained-stage rows report Mean@3 success (%); the separate PPO row is a historical aggregate under Appendix E's protocol. Best scores, including ties, are bold. Arrows give percentage-point changes from retained predecessors, or the primary Base entry for PPO. Terminal-Bench 4.0, Terminal-Bench 2.1, Terminal-Bench 3.0, Terminal-Bench Hard and SWR100 use percentage of accuracy as performance, LHTB use dense process reward as performance for evaluation."

- "Benchmarks. We evaluate Terminal-Bench 2.1, 3.0, 4.0, and Hard, together with LHTB and SWR100" — chunk ends mid-sentence here.
