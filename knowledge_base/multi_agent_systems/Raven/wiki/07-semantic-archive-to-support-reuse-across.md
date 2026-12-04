> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Semantic Archive, Gated Harness Screening, and the Start of the Memory System

**In one sentence:** Raven's Harness Gene Bank keeps one elite harness per (edit category, failure diagnosis) cell, picks the best stored harness as parent, admits new candidates only after validity, activation and paired-gain screening on a sampled training subset followed by full-training confirmation, and then (Section 5) begins describing the EverOS memory system that turns interaction history into episodes, facts, foresight and scenes.

## Key points
- The bank is a map `B_r : W_edit × Y_fail → H(X_edit) ∪ {⊥}` with `W_edit = {prompt, knowledge, runtime, config}`; it starts empty (`B_0(cell) = ⊥`), the vocabulary of failure labels `y` can grow, and it keeps only one elite per cell (quality-diversity search over semantic niches), including candidates below the current best utility.
- Each candidate carries a fixed descriptor `desc(h) = (w, y)`; labels are never changed in response to scores, and pathology labels "remain hypotheses, not established causes". Edit categories are distinct from the four strategy roles in Eq. (39) (e.g. modifying a Memory strategy can be a runtime edit).
- The parent is `p_r = Best({h0} ∪ Im+(B_r))`, the highest training utility among the base harness and all stored harnesses; ties go to a fixed creation order with `h0` first, so the empty bank selects `h0`.
- Proposals are an ordered list (at most J) of `(patch, cell, activation predicate β)`; they either synthesize an intervention from the diagnosis or recombine changes from archived donor lineages. Combined harnesses need their own evaluation because "gains need not be additive".
- Archive update: screening keeps the first `N_keep` passing proposals, each survivor is evaluated on all training tasks, and a cell is replaced only if empty or the incumbent is strictly weaker (ties keep the incumbent, then the earliest proposal). Occupied-cell and best utility cannot decrease, but this guarantees nothing on unseen tasks.
- Screening gates: protocol-valid log, activation (the instrumented intervention ran at least once) and a paired improvement test with fixed cutoff `λ_screen = 1.96`, requiring `n ≥ 2` sampled tasks; the task, not the attempt, is the unit (sample size n, not n·K_att).
- Total budget is at most `K_att [(1 + R_round·N_keep)|D_tr| + R_round·J·n]` scored task attempts; test tasks never enter the search, and repeated adaptive screening gives no family-wise significance guarantee.
- Section 5 starts the Memory System: Raven uses EverOS, which separates episodic trace formation, semantic consolidation and query-dependent recollection; a MemCell is `(episode, atomic facts, foresight, metadata)` and consolidation groups episodes into MemScenes by online clustering of embeddings.

---

## Semantic Archive (end of Section 4.3)

**Definition.** To support reuse across evolution rounds, the Harness Gene Bank "retains evaluated candidates associated with different failure modes, including candidates below the current best utility."

- Edit categories: `W_edit = {prompt, knowledge, runtime, config}`; `Y_fail` holds admissible pathology labels.
- Bank (Eq. 45): `B_r : W_edit × Y_fail → H(X_edit) ∪ {⊥}`, `B_0(cell) = ⊥`.
- A cell `(w, y)` records the edit category and the diagnosed failure motivating the modification. New cells start empty (⊥).
- Descriptor: `desc(h) = (w, y)`. The edit category is checked against the patch; the pathology is inferred from the diagnosis. For composite interventions, the primary cell and donor lineages are recorded before evaluation.
- `desc` "records the intervention's assigned category and diagnosis. It is not uniquely determined by the executable content." The bank stores the complete harness and its evaluated log.

## Parent Selection and Candidate Construction

| Item | Rule |
|---|---|
| Stored set | `Im+(B_r) = {B_r(cell) : B_r(cell) ≠ ⊥}` |
| Parent (Eq. 46) | `p_r = Best({h0} ∪ Im+(B_r))`, `Best(S) ∈ argmax Util(h; D_tr)` |
| Tie-break | fixed creation order, `h0` first |
| Precondition | all candidates have valid cached training logs |
| Proposals (Eq. 47) | `Evolve(p_r, Log(p_r; D_tr), B_r; J) = (prop_1..prop_Jr)`, `0 ≤ J_r ≤ J` |
| Proposal content | `prop_j = (Δpatch_j, cell_j, β_j)` |
| Candidate | `h'_j = Apply(p_r, Δpatch_j)`, `desc(h'_j) = cell_j` |

- Invalid patches are rejected before task rollouts.
- Donor provenance is retained and overlapping edits must be resolved before materialization. Example: "A recovery rule and a final-verification rule, for example, can act at different stages."
- Both proposal types follow the same screening procedure.

## Competitive Archive Update

- Screening goes through proposals in recorded order and keeps the first `N_keep` that pass. Each survivor is evaluated on all training tasks; `Confirmed_r` contains survivors with protocol-valid full-training logs.
- Competitors (Eq. 48): `Comp_r(cell) = ({B_r(cell)} \ {⊥}) ∪ {h ∈ Confirmed_r : desc(h) = cell}`.
- Update (Eq. 49): `B_{r+1}(cell) = Best_cell(Comp_r(cell))` if non-empty, else `⊥`. `Best_cell` maximizes full-training utility, keeps the incumbent on a tie, otherwise keeps the earliest in proposal order. Equivalent: process confirmed candidates sequentially and replace only an empty cell or a strictly weaker incumbent.
- Admission and parent selection use different comparisons: a candidate can beat its parent on the screening subset but fall below it on the full training set. It may still fill a new cell or replace a weaker incumbent, but becomes a parent only if Eq. (46) selects it.
- With fixed cached utilities, occupied-cell utility and best available utility cannot decrease, but "neither property guarantees improvement on unseen tasks." HarnessDev [70] reports that evolved harness gains "can be unstable, transfer only partially to held-out tasks, and depend strongly on the model that executes the harness."

## 4.4 Gated Harness Screening and Selection

### Validity and Activation
- At round r, sample `D_r ⊆ D_tr` uniformly without replacement with `|D_r| = n`, used for every candidate-parent comparison in that round; record the sample and proposal order. The parent's measurements come from its full-training log. Each candidate gets `K_att` attempts per sampled task under `Π_eval`.
- Validity gate (Eq. 50): `g_valid(h'; D_r) = ValidLog(Log_sc(h'; D_r))`.
- Activation gate (Eq. 51): `g_act(h'; D_r) = I[Σ_{i∈D_r} Σ_{k=1..K_att} active_{i,k}(h') > 0]`, with `active_{i,k}(h') = β(τ_{i,k}(h'), meta_{i,k})`.
- β is the declared activation predicate of the proposal; it detects an instrumented intervention in the candidate's increment over `h0` (e.g. execution of a recovery branch, actual injection of a new instruction) and must exclude unrelated log events. Recombined mechanisms keep provenance and separate event records.
- The existential gate shows an intervention ran at least once. It "neither requires every donor mechanism to execute nor establishes the causal contribution of the newest edit." The utility comparison still includes all sampled tasks, including those without activation.

### Paired Improvement Screening
- Per-task difference (Eq. 52): `γ_i = s̄_i^sc(h') − s̄_i(p_r)`, mean `γ̄_r`.
- Variance and standard error (Eq. 53): `σ̂²_γ = (1/(n−1)) Σ (γ_i − γ̄_r)²`, `se_r = σ̂_γ / √n`.
- `γ̄_r = Util_sc(h'; D_r) − Util(p_r; D_r)`. Averaging the `K_att` attempts first keeps the task as the unit, so sample size is n, not `nK_att`. Pairing matches task identity, not attempt indices.

| Case (Eq. 54) | `t_pair` |
|---|---|
| `se_r > 0` | `γ̄_r / se_r` |
| `se_r = 0, γ̄_r > 0` | `+∞` |
| `se_r = 0, γ̄_r < 0` | `−∞` |
| `se_r = 0, γ̄_r = 0` | `0` |

- The statistic has the form of a paired Student t, but the rule uses the fixed standard-normal cutoff `λ_screen = 1.96` "without interpreting it as an exact finite-sample two-sided 5% test". Zero-variance cases follow the convention above and are flagged in the log; no calibrated p-value is assigned to an infinite statistic.
- Paired-gain screen (Eq. 55): `g_sig = I[γ̄_r > 0] · I[t_pair ≥ λ_screen]`.
- Composite decision (Eq. 56): `g_screen = g_sig` if `g_valid = g_act = 1` and `n ≥ 2`, else 0. The parent log must also be valid; an invalid log never reaches Eqs. (52)–(53). Details of the experiment source are in Appendix B.4.

### Complete Search and Final Selection
- If no proposal passes, the bank is unchanged and the stagnation counter advances. Only complete full-training evaluations can update the bank; an unfinished evaluation is never used for selection. A token or time ceiling can stop development early.
- Budget bound: at most `K_att [(1 + R_round·N_keep)|D_tr| + R_round·J·n]` scored task attempts (excluding infrastructure retries and proposer computation).

**Algorithm 3: Candidate Screening** (rejection order)
1. `|D| < 2` → reject (insufficient tasks).
2. Materialize `h' = Apply(p, Δpatch)`, attach `desc = cell`, β, lineage.
3. Application fails, `h' ∉ H(X_edit)`, or invalid descriptor/activation contract → reject (inadmissible).
4. Evaluate on D under `Π_eval`, including bounded infrastructure retries.
5. Invalid log → reject without computing a gain.
6. No activation across all tasks/attempts → reject (inactive).
7–8. Compute `γ_i, γ̄, σ̂²`, then `t_pair`, recording whether variance is zero.
9. `γ̄ ≤ 0` or `t_pair < λ_screen` → reject (insufficient paired gain).
10. Return `(h', Log_sc)`.

**Algorithm 4: Semantic Gene-Bank Search** (inputs: valid `h0`, `H(X_edit)`, `D_tr`, `Π_eval`, settings `(n, J, N_keep, R_round, P, λ_screen)`; test tasks are not inputs)
1. Evaluate `h0` on `D_tr`; invalid log → evaluation error.
2. Cache log and utility; initialize `B_0 = ⊥`, `r = 0`, `stale = 0`.
3. While `r < R_round` and `stale < P`: pick parent; generate ordered proposals and sample `D_r`; screen proposals in order until `N_keep` survivors; evaluate survivors on `D_tr`, cache valid ones as `Confirmed_r`; update `B_{r+1}` by Eqs. (48)–(49); `stale ← 0` if any cell changed, else `stale + 1`; `r ← r + 1`.
4. Return `ĥ = Best({h0} ∪ Im+(B_r))` and its cached record.

**Held-out evaluation.** After selection, freeze `ĥ` and evaluate it and `h0` under the same held-out protocol; the reported difference is `Util(ĥ; D_te) − Util(h0; D_te)`. Test outcomes do not revise proposals, thresholds, archive cells or the selected harness. "Repeated adaptive screening on training tasks guides the search but does not provide a family-wise significance guarantee." Activation evidence, archive competition and the held-out comparison answer separate questions: did the intervention execute, how did the candidate rank on training tasks, how did the selected harness do on unseen tasks.

## 5 Memory System (opening)

- Interaction history holds information useful beyond the active context: user constraints, evidence for earlier decisions, procedures learned during execution. Raven preserves it with EverOS [23, 15]. Its lifecycle separates episodic trace formation, semantic consolidation and query-dependent recollection, with distinct user and agent memory tracks and asynchronous persistence.
- Raven connects user memory to context assembly and agent experience to Skill Forge. Figure 9 covers formation and consolidation, Figure 10 the retrieval path for user memory; defaults are in Appendix B.3.

### 5.1 Episodic Trace Formation
- Stream `Hist = (msg_1..msg_Tmsg)`; each message records content, sender, role, timestamp and any tool interaction. An LLM examines a sliding context window and closes a segment `seg_i` at a semantic boundary such as a topic change. Messages after the last accepted boundary stay buffered until a later boundary or an explicit flush.
- MemCell (Eq. 57): `Cell_i = (ep_i, F_i, P_i, meta_i)` = episode narrative, atomic facts, forward-looking statements, grounding metadata.
- The narrative is third-person, resolves coreferences and removes conversational repetition. Atomic facts are individually matchable to later queries. Example: a project-setup discussion yields a narrative explaining the environment decision and a fact stating the selected Python version ("The narrative explains the decision, while the fact provides a precise retrieval target").
- Foresight: elements `(p, t_{p,0}, t_{p,1})` with an estimated validity interval; time-valid subset (Eq. 58) `P_i(t_now) = {(p, t0, t1) ∈ P_i : t0 ≤ t_now ≤ t1}`. A deadline differs in temporal status from a durable preference; expired predictions are filtered out. Foresight can derive from the episode or the shared source segment.
- Metadata links representations to origin: time and source identifiers, session and ownership. EverOS separates application and project scope, then partitions by owner type and owner id (user records belong to a user; cases and skills to an agent). A session says where an experience occurred; ownership decides the collection it can be recalled from. Raven's ordinary recall names exactly one user or agent id and uses the default application/project scope.
- Eq. (57) is a logical association among separately stored representations. A shared boundary stage creates the source segment and id; the user pipeline writes the episode, then background strategies extract facts and update higher-level representations (facts keep a parent link to the episode). In the default agent mode the same segment also enters the agent pipeline, preserving tool calls and results for case extraction. Raven submits completed turns and flushes the remaining buffer, so its turn boundaries influence memory granularity.

### 5.2 Semantic Consolidation (start)
- Consolidation groups related events into a MemScene to find recurring topics and persistent attributes. The user side uses online clustering of episode embeddings `z_i = Enc(ep_i) ∈ R^{d_emb}`.
- A scene `scene_j` stores member episode ids, centroid `μ_j`, member count `n_j` and latest member timestamp `t_{j,last}`.
- Figure 9 caption: (a) semantic boundaries group dialogue and tool interactions into a source segment, whose episode anchors atomic facts, with an optional foresight branch; (b) episodes form MemScenes around centroids (similarity + time) that select evidence for profile updates, while the agent track consolidates execution cases c1, c2, c3 into reusable skills. The diagram shows representation and data dependencies; persistence and indexing proceed separately.

**Covers:** Section 4.3 (Semantic Archive, Parent Selection, Competitive Archive Update), Section 4.4 (Gated Harness Screening and Selection, Algorithms 3–4), and the start of Section 5 (Memory System, 5.1 Episodic Trace Formation, start of 5.2 Semantic Consolidation); Eqs. (45)–(58), pp. 26–31.
