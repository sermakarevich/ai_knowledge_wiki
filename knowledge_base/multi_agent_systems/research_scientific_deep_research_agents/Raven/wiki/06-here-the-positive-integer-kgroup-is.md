> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Shared Group Memory (Prefetch, Outcomes, Verdicts) and Start of Harness Self-Evolution

**In one sentence:** Raven's group memory prefetches relevant shared experience plus the most recent host verdicts into each dispatched agent's input, labels each agent's round outcome deterministically, lets the host write and later revise verdicts with full provenance, and then the paper begins Section 4, where a frozen model's harness is improved through four modular strategy interfaces and diagnosis-driven, evaluation-gated edits.

## Key points
- Prefetch at dispatch builds `g_v = Fence_Bworker(Merge(Top_kgroup(L_host, x_v^base), Recent_kverdict(σ(v))))` and sets `x_v = x_v^base ++ g_v` (Eq. 34). Shared experience is chosen by query relevance, verdicts by recency, so recent feedback reaches the worker regardless of similarity to the new task.
- Output use is labeled per node (Eq. 35) as `terminal` (no in-round successor), `consumed` (a successor completed or failed), or `unused`. These labels describe execution structure only, not output quality or user acceptance. Stopped runs are excluded from recording.
- Per-agent initial outcome (Eq. 36) is the first matching case: cancelled, failed, cancelled (skipped nodes), adopted (all nodes used), partially_adopted, or rejected (unused outputs). Adoption labels apply only when all of the agent's nodes completed.
- Verdicts `Verd_{r,a}^{(p)} = (id_H, a, r, p, o_{r,a}^{(p)}, body)` come in two phases, `close` and `feedback`. Close verdicts come from the host's own reply to the run report with no extra model call; the next user turn allows one reassessment, and only then may model-generated text revise the deterministic outcome (Eq. 38).
- Provenance: EverOS records identify an owner but have no author field and extraction can rewrite text, so verdict headers carry attribution and a host-side append-only ledger keeps the authoritative deposit text. The layer neither expires records nor reviews workers' native writes.
- Group memory is disabled by default and is not evaluated in the report; its effect on orchestration and task performance "remains to be established".
- Section 4 (Agent Harness Self-Evolution) models a harness as `h = (id_h, Mem_h, Plan_h, Cap_h, Act_h; θ_h)` around a frozen model M. Edits are restricted to a set `X_edit`, disjoint from an immutable kernel `K_fixed` (Eq. 42).
- Evolution is scored by `Util(h; D)`, the equal-weight mean of per-task averages over `K_att` attempts (reference experiments use `K_att = 3`). Utility carries no cost penalty, and only full-training records enter archive ranking.

---

## Retrieval and fencing (end of group-memory section)
- `k_group` is a positive integer retrieval cap; `Top_kgroup(L, q)` returns up to `k_group` records ranked for query q within library L (Section 5.3).
- `Merge` groups results by source library and removes duplicate lines. `Fence_Bchar` renders them as untrusted context within a character budget, instantiated as `B_orch` (host) and `B_worker` (worker). Without a subscript, Fence applies no budget.
- Retrieval covers every mapped agent, including those not yet dispatched, so prior experience is available when selecting an executor. Agent libraries contribute both native worker records and host verdicts.
- The block is appended to the incoming message and excluded from the session log to prevent automatic replay on later turns.

## Prefetch at Dispatch (Eq. 34)
- For node v assigned to mapped agent σ(v), the host augments the base input `x_v^base` (including the path block from Section 3.3).
- `Recent_kverdict(a)` selects the most recent verdicts about agent a, up to cap `k_verdict`, from the host's provenance ledger.
- The block follows the task so the worker's memory records the assignment as its task context. Single delegations use the same rule. If the layer is disabled or the agent unmapped, `g_v` is empty and `x_v = x_v^base`.
- The final `x_v` is the object corresponding to Eq. (5).

## Link to the theory
- Applying the theory to memory-enabled execution needs an annotated expansion `G_ann = (V_ann, E_ann)` of `G_rt`. Semantic retrieval and other context-producing computation become explicit operations with contracts, costs, and recorded outputs.
- The theory is instantiated with `G = G_ann`, so `K_op = |V_ann| + |E_ann|`, resource allocations, and local error sums refer to the expanded plan. Authorized fixed context is bound in d; later retrieval results enter through declared messages; the final `Φ_v` only projects or serializes inputs.
- Quote: "Supplying a memory block alone does not establish these semantic guarantees."

## Deterministic Round Outcomes (Eqs. 35–36)
Let z(v) be a node's final status and Succ(v) its in-round successors.

| use(v) | Condition |
|---|---|
| terminal | Succ(v) = ∅ |
| consumed | some w ∈ Succ(v) has z(w) ∈ {completed, failed} |
| unused | otherwise |

Agent outcome o(a), over `A_r` participating agents and their nodes `V_a`, first matching case:

| Order | Outcome | Condition |
|---|---|---|
| 1 | cancelled | some node cancelled |
| 2 | failed | some node failed |
| 3 | cancelled | some node not completed (maps skipped nodes to cancelled) |
| 4 | adopted | all nodes have use ≠ unused |
| 5 | partially_adopted | some node has use ≠ unused |
| 6 | rejected | otherwise (unused outputs) |

- Terminal outputs count as adopted.
- The host immediately deposits a round summary (node assignments, statuses, dependencies, task excerpts, agent outcomes) in `L_host`. Task excerpts give semantic context for later retrieval.

## Two-Phase Agent Assessment (Eqs. 37–38)
- For a ∈ A_r ∩ A_map, a verdict is `(id_H, a, r, p, o, body)` with p ∈ {close, feedback} and `o^(close) = o(a)`. It is deposited in `L_a` with author, subject, round, and outcome in a leading header.
- At round closure the run report requests one attribution block per distinct participating agent, appended to the host's existing reply with no additional model call. Each block addresses the agent directly: responsibility, delivered work, strengths, failures and causes, and instructions for future tasks. Assessments must be grounded in observations; node statuses come from the run record.
- The layer keeps usable block text in the close verdict and strips the attribution section before display or logging. Missing or unparseable blocks yield deterministic summaries of node status and output use, with distinct headers naming the fallback reason.
- Each closed round is retained for one reassessment on the next user turn. The host supplies updated blocks and proposed labels `ob_{r,a}`, with missing or invalid labels shown as ⊥. Eq. 38: the feedback outcome is `ob` if it is in the five-label set, otherwise the close outcome.
- Only this phase lets model-generated text revise the deterministic outcome. The feedback verdict is appended next to the close verdict under the same round id; an outcome entry in `L_host` records reassessed labels and initial values when changed; the round is released. Without a later user turn, only the close verdict stays.
- Running example: Raven-Research gets one close verdict covering both research nodes. If the user flags an outdated benchmark version, the host can revise the outcome to rejected and add a corrective instruction; later prefetch can show it to another Raven-Research instance even for a different task, within recency and character budgets, and the host can retrieve it when planning a related task.

## Algorithm 2: Shared Group Memory Across Host Turns
1. Before host planning, append `g_orch` (Eq. 33) to the incoming message without logging it.
2. At dispatch to a mapped agent, send `x_v` (Eq. 34).
3. At completion of a non-stopped round, compute use labels and outcomes (Eqs. 35–36), deposit the round summary in `L_host`, retain the round for reassessment.
4. Request attribution in the host's reply; extract and deposit close verdicts with labeled fallbacks; strip attribution before display or logging.
5. On the next user turn, request reassessment, apply Eq. 38, append feedback verdicts and a shared outcome entry, release the round.
6. Enforce Table 2 on every read and write; record each deposit in the provenance ledger.

## Provenance and Limitations
- EverOS records identify an owner but have no separate author field, and extraction can shorten or rewrite text, so verdict headers carry attribution in the content.
- A host-side append-only ledger holds the authoritative deposit text, target owner, record kind, round, and covered nodes. Each deposited record ends with a ledger reference, and the ledger supplies verdicts for recency-based prefetch.
- The layer neither expires records nor reviews workers' native writes. Verdicts are observational host judgments and may be incorrect.
- Group memory is disabled by default and not evaluated in this report.

## 4 Agent Harness Self-Evolution
- Goal: improve the execution policy around a frozen language model. Building on HarnessBank [39], the method exposes the policy through four strategy interfaces, diagnoses failures, builds new or recombined harnesses, screens them, and keeps evaluated candidates in a semantic gene bank. Sections 4.1–4.4 give the method; Section 7.2 summarizes experiments.
- Roles: a Task Agent executes tasks, an Evolver Agent proposes modifications, a fixed Evaluator measures outcomes. The resulting agent becomes available to the Host Agent.

**Figure 8** (described): (a) four strategy interfaces (Memory, Planning, Capability, Action) around a frozen model, inside a shared execution shell that handles dispatch and accounting. (b) The best training-evaluated harness supplies failure traces for diagnosis and candidate generation. The bank stores one complete harness per edit-category/pathology cell; P/K/R/C denote prompt, knowledge, runtime, and configuration edits. The first `N_keep` candidates passing validity (V), activation (A), and paired-gain (S) screening get full-training evaluation before cell competition (`N_keep` is the per-round survivor cap). The final training-selected harness is frozen before held-out testing.

### 4.1 Modular Harness Design
- Harness: `h = (id_h, Mem_h, Plan_h, Cap_h, Act_h; θ_h)` (Eq. 39). `id_h` distinguishes candidates even if executables coincide and keys the descriptor, activation specification, creation order, and evaluation records. `θ_h` holds prompts, domain instructions, and configuration, not the weights of M.

| Component | Role |
|---|---|
| Memory | assembles working context; decides what to remove or summarize under context pressure |
| Planning | prepares turn guidance and incorporates domain advice |
| Capability | selects the tool definitions exposed to the model |
| Action | obtains a usable model response; judges actions or completion |
| Shared execution shell | tool dispatch, iteration accounting, persistence, events, bounded retry control |

- Initial messages: `x^(0) = Plan_h(x_in, Mem_h(Hist_local, x_in, B_ctx))` with `B_ctx > 0` (Eq. 40). At iteration j ≥ 0, `U_tool^(j) = Cap_h(x^(j), j)` and `u^(j) ~ Act_h(· | M, x^(j), U_tool^(j))` (Eq. 41); u is tool requests or a proposed final answer, and the distribution includes model sampling. The shell dispatches tools and appends observations; a final answer faces the Action role's completion judgment. Under context pressure Memory proposes a reduced window and the shell controls retry. Default Planning preserves input messages.
- Domain specialization: research can emphasize evidence sufficiency, coding execution feedback and final verification. The memory backend supplies context to `Mem_h`, while the strategy controls the working window, so memory use can change without redefining the storage system of Section 5.
- Mutable boundaries: evolution starts from baseline `h_0`. `X_edit` is allowed locations, `K_fixed` immutable ones, with `X_edit ∩ K_fixed = ∅`. The kernel protects evaluation, bookkeeping, and required execution interfaces. Admissible space (Eq. 42): `H(X_edit) = {h : ∃Δ_patch, Exec(h) = Exec(Apply(h_0, Δ_patch)), scope(Δ_patch) ⊆ X_edit, h|K_fixed = h_0|K_fixed, InterfaceValid(h) = 1}`. Patches on evolved parents must stay in the same space. "Admissibility establishes executability, while task-level improvement requires evaluation."

### 4.2 Diagnosis-Driven Harness Evolution
- Objective and measurement: `D_tr` is the training set, `D_te` a disjoint sealed test set. Protocol `Π_eval` fixes model and environment versions, scorer, initial state, sampling policy, resource ceilings, and infrastructure-retry rules. Each task gets `K_att ≥ 1` attempts with score `s_{i,k}(h) ∈ [0,1]`, trajectory, and metadata (validity, cost, activation events).
- Eq. 43: `s̄_i(h)` averages attempts within a task; `Util(h; D)` averages `s̄_i` over tasks, so tasks weigh equally. Eq. 44: Log is an indexed collection, so identical outcomes do not collapse. For binary scores, Util estimates mean per-attempt success, not the probability of succeeding at least once in `K_att` attempts.
- Search maximizes training utility over `H(X_edit)` under a finite development budget; the result maximizes recorded utility among the baseline and archived candidates, with no global-optimality guarantee.
- Screening: `D_r` is the screening subset of `D_tr` at round r ≥ 0; superscript sc marks fresh screening evaluations. Screening and confirmation scores for overlapping tasks need not coincide, and only the full-training record enters archive ranking.
- `Eval_Πeval(h, D)` yields the log. Agent failures stay scored outcomes and remain in the `|D|·K_att` denominator; infrastructure failures follow the repair-and-retry rule; an evaluation still invalid is excluded from selection; comparisons use only complete, valid logs. This needs a stable environment: if it changes, candidates and incumbents need a common reevaluation protocol, and utilities from different environments are not ranked together.
- From failure trace to intervention: the Evolver Agent turns the parent's log into a testable hypothesis. A diagnosis names the symptom, supporting trace events, edit location, and expected behavior change. Examples: an empty final response after reasoning-budget exhaustion motivates a recovery intervention; an untested code change motivates a finalization check. The failure must tie to a mechanism the Evolver can modify.
- Each proposal has an executable patch, a semantic descriptor, and a declared activation specification, fixed before evaluation, naming the recorded event that shows whether the targeted mechanism ran. The Evaluator records activation and scores independently of the Evolver's explanation. The proposer may use a different model from the Task Agent; neither proposal nor patch application updates the Task Agent's weights.
- Development vs deployment cost: development covers diagnosis, proposal, screening, and confirmation; deployment cost is execution of the selected harness only. Candidate and parent share the same fixed resource ceilings in `Π_eval`, though configuration edits may change how the allowance is used. Utility has no implicit cost penalty, so tokens and latency are measured separately.
- Run settings (positive integers): `K_att = 3` in reference experiments; screening size n with 2 ≤ n ≤ |D_tr|; proposal cap J; survivor cap `N_keep ≤ J`; round cap `R_round`; stagnation patience P.

### 4.3 Harness Gene Bank and Recombination
Heading only; the chunk ends here.

**Covers:** Section 3 end (shared group memory: prefetch at dispatch, deterministic round outcomes, two-phase agent assessment, provenance and limitations, Algorithm 2), then Sections 4, 4.1, 4.2, and the heading of 4.3; paper pages 21–26 (Eqs. 34–44, Figure 8).
