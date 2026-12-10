> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Query, Sources, and Budgets: Task-Aware Skill Selection and Skill Self-Evolution

**In one sentence:** Raven retrieves skills from local, memory, and SkillHub sources, fuses them by name with reciprocal-rank scoring, filters and gates them into a small injected set (Algorithm 5), and evolves new skills from execution cases via quality-gated clustering and validated add/update operations (Algorithm 6), while stressing that selection, execution, confidence, and real improvement are separate quantities; the chunk ends by opening the Evaluation section with the MAOB planning benchmark.

## Key points
- Retrieval queries three sources, J_src = {local, memory, hub}, concurrently for up to 2·k_pool hits each; a failed source contributes an empty list and the others stay usable. Budgets limit the number of entries, not the token count of skill bodies.
- An optional rewriter returns (need, q); need = 0 gives no skill segment, and a rewriter failure keeps retrieval on with x_in as the query. The gate sees the rewritten query q, so rewriting affects both retrieval and selection.
- Fusion groups hits by exact name with weighted reciprocal rank, RRF(n) = Σ_j Σ_r I[name(h_jr)=n] · w_j / (c_RRF + r) (Eq. 71). It never compares native score scales, but the representative (the version injected) is the hit with the highest native score (Eq. 72), so rescaling a source's scores can change the injected version without changing the name's rank.
- Filtering (blocked entries, failed detail fetches, policy refusals) happens after the top-k_pool cut with no refilling, so |Pool| ≤ k_pool. The LLM gate then selects: S_sel = Take_ksel on a parsed response, Take_kfb(Pool) on gate failure, and the whole Pool if the gate is disabled (Eq. 73). A successful empty list stays empty.
- Selection, resource availability, and execution are different events: recording an injected identifier establishes only selection, and the gate's compatibility judgment does not guarantee the skill's requirements are met.
- Skill self-evolution turns an execution case c = (id, t, intent, approach, insight, qual) into skills. Cases below θ_skip, or deployments without embeddings, produce no update. Otherwise the intent is embedded and clustered incrementally by cosine similarity (Eq. 75) with a running-mean centroid update (Eq. 76).
- An LLM proposes ordered operations {add, update, none}; validation requires add bodies of at least 5 nonempty lines and 50 characters, one update per target per batch, and confidence clipped to [0, 1] (default 0.5 on add). Lineage is Λ(s⁺) = Unique(Λ(s) ++ [id_c]) (Eq. 81).
- Confidence below 0.1 does not retire a skill (retire_confidence is not invoked), and maturity scoring is skipped by default (new skills get 1.0). Case quality, catalog quality, source rank, skill confidence, and measured task outcome are all different, and an accepted update does not establish improvement.

---

## Query, Sources, and Budgets
- Notation: x_in is the current request, U_tool the receiving agent's available tools, A_spec ⊆ A its available specialist roster (it need not contain every executor in the theoretical pool, including the host's nondelegating policy).
- Rewriter returns (need, q) with need ∈ {0, 1}. A valid skip decision means the router supplies no skill segment. Otherwise q "retains the task class, domain, and required capabilities while removing irrelevant identifiers".
- k_pool is a positive integer capping the fused candidate pool.
- Source behavior:

| Source | Behavior |
|---|---|
| local | indexed local catalog |
| memory | adapter recalls skills within its configured agent scope |
| hub (SkillHub) | initially returns metadata only |

- The router can pass session history, but an adapter may ignore it. Budgets for gated and ungated retrieval, fusion weights, and extraction settings are in Appendix B.3.

## Name-Group Fusion and Representative Selection
- A hit holds a qualified identifier qid(h) = source/native_id, display name (the `names` field of the skill record), body, metadata, and native score. Ranks are one-based.
- Weights w_j ≥ 0 are source preferences; c_RRF > 0 controls rank damping. The formula sums hit occurrences, including repeated names within one source, and groups exact name matches without testing semantic equivalence.
- Representative: rep(n) ∈ argmax of native score over Hits_n; Pool₀ = Take_kpool of [rep(n)] ordered by RRF(n) descending (Eq. 72).
- Tie rules: representative ties keep the first encountered hit; fused-score ties follow first appearance, by registered-source order and within-source rank.
- The representative's qualified identifier and contributing-source metadata preserve the distinction between name rank and injected version.

## Body Retrieval, Policy Checks, and Model Selection
- After fusion the runtime removes blocked representatives from Pool₀, fetches missing SkillHub bodies, and applies the detail policy. A failed fetch or refusal removes the candidate, with no refill from lower-ranked names.
- Catalog release admission (Eq. 67) and runtime admission are separate checks with different default safety thresholds (Appendix B.3).
- The LLM gate receives q, qualified identifiers, and descriptions and normalized body excerpts under separate character limits, plus tool and specialist rosters when obtainable. It is asked to plan the task, reject procedures needing unavailable capabilities, and avoid procedures already covered by a specialist. Procedures that shape the current agent's planning or verification can still be useful.
- Caps: k_sel ≥ 1 (normal) and k_fb ≥ 1 (failure fallback), both integers. Lookup(IDs, Pool) replaces known identifiers by pool entries, ignores unknown ones, and keeps order.
- Eq. 73: S_sel = Take_ksel(Lookup(IDs, Pool)) if the gate response parses; Take_kfb(Pool) if the call or parsing fails; Pool if the gate is disabled.
- With default caps, fallback can select more entries than a normal response. The parser preserves repeated known identifiers, so the cap bounds list entries, not necessarily distinct procedures. The accompanying plan is explanatory text, not an executable task graph.

## Resource Resolution and Context Injection
- Local references resolve against the skill's directory. SkillHub resources download only when installation policy permits; a skipped or failed installation keeps the body with unresolved references. Memory-derived skills have no bundled files in this path.
- The runtime renders bodies, qualified identifiers, and resolved resource locations into the agent's context.
- Verbatim: "Selection, resource availability, and actual execution are therefore different events."

## 6.3 Experience-Driven Skill Self-Evolution
### Algorithm 5: Task-Aware Skill Selection (11 steps)
1. No router configured: empty segment.
2. Initialize (need, q) ← (1, x_in); if enabled and the request is nonblank, run the rewriter (keep the initialization on failure).
3. need = 0: empty segment; empty rewritten query: use x_in.
4. Query sources concurrently for 2·k_pool hits each; failed sources give [ ].
5. Compute name scores and representatives (Eqs. 71, 72) to get Pool₀.
6. Remove blocked entries, fetch missing SkillHub bodies, apply detail policy, drop failures, giving Pool.
7. Pool empty: empty segment.
8. If enabled, run the gate on (q, Pool, U_tool, A_spec), distinguishing a parsed list from call/parse failure.
9. Compute S_sel by Eq. 73; no further truncation to k_sel on the failure fallback.
10. Attempt resource resolution under policy, preserving bodies if installation is skipped or fails.
11. Render selected entries and paths; return context with qualified identifiers and provenance.

### Execution cases and ownership
- Case: c = (id_c, t_c, intent_c, approach_c, insight_c, qual_c) (Eq. 74), extracted as zero or one substantive case from an agent-mode memory cell; qual_c ∈ [0, 1] is distinct from catalog quality and skill confidence.
- The case is persisted separately for each participating assistant owner, own(a), within its application and project scope. This makes a shared execution available to participants but "does not constitute independent successes or causal credit for each participant."

### Incremental task-intent clustering
- Embed the intent as z_c ∈ R^d_emb. Similarity is cosine with ε_num = 10⁻⁹ (Eq. 75); empty centroids are skipped.
- No eligible cluster: create a singleton. Highest similarity meets the direct-merge threshold: join that cluster. Otherwise the LLM sees the recalled previews and returns a cluster index or new-cluster decision; a valid index is accepted, out-of-range creates a singleton, and a parse error propagates for retry. No temporal window is applied.
- Merge: μ⁺_C = (n_C·μ_C + z_c)/(n_C + 1), n⁺_C = n_C + 1 (Eq. 76). The member is appended, the latest timestamp kept, previews limited to five.
- Clustering serializes read-assign-write within own(a); the update event carries cluster id, case content, and embedding so the skill extractor need not wait for the search-index row. Skill writes use a separate lock for the same owner partition.

### Selecting and formatting the update context
- SkillsC = (s₀ … s_{m−1}), m ≤ k_skill. If |Catalog_C| ≤ k_skill, use the Markdown listing directly; otherwise the index ranks skills by the case vector, accepting only hits with matching Markdown records and backfilling in Markdown order. Files decide existence and content; the index supplies ordering.
- Support IDs: SupIDs_C = ∪ Λ(s) \ {id_c} (Eq. 77). Cases: Cases_C = Take_kcase(Sort_(qual, t)↓ Fetch_own(a)(SupIDs_C)) (Eq. 78), prioritizing quality then recency and excluding the target. Records absent from the index are excluded.
- Per-skill formatting takes the last matching identifiers in Λ(s) within Cases_C, up to a per-skill cap, in lineage order. Description, body, and supporting-approach prefixes have separate token budgets with omission markers; these differ from the online gate's character limits.

### Generating update operations
| Condition | mode(c) (Eq. 79) |
|---|---|
| qual_c < θ_skip | skip |
| θ_skip ≤ qual_c < 0.5 | failure |
| 0.5 ≤ qual_c ≤ 1 | success |

- One structured LLM call yields Ops = SkillExtract_mode(c)(Format(c, SkillsC, CasesC)) (Eq. 80). Each op has action ∈ {add, update, none}, an optional target index i_l, and proposed field values. Update indices are zero-based positions in SkillsC, not database ids. Malformed items or unknown actions are skipped; an empty list means no change; malformed top-level responses are errors handled by retry.

### Validation, field changes, lineage
- Add: body of at least five nonempty lines and fifty characters after trimming, and at least one of name or description.
- Update: 0 ≤ i_l < m and not already addressed in the batch (index reserved before validating content). A supplied nonempty body must pass the same length checks; omitted or empty text fields keep prior values. Accepted only if a text field changes or a parseable confidence is supplied, so re-supplying the same confidence can still append evidence.
- Confidence χ(s) ∈ [0, 1]: valid values clipped; malformed keeps prior on update and defaults to 0.5 on add.
- Lineage: Λ(s⁺) = Unique(Λ(s) ++ [id_c]) (Eq. 81); an addition starts with [id_c]. Only emitted records are written.
- Confidence below 0.1 does not remove a skill; it is written as an ordinary skill and can be retrieved later. Maturity scoring is skipped by default (default 1.0), and retained maturity metadata is "not an independent assessment of task utility."

### Persistence and reuse
- Emitted records are written as owner-scoped Markdown skills in the EverOS store with cluster membership and case lineage, separate from the workspace catalog. Renames: write the new sanitized name, then remove the obsolete directory unless another emitted record claimed that name.
- The owner lock serializes competing strategy executions but does not make multiple file writes an atomic transaction. Cascade indexing later exposes revisions to the memory source in Algorithm 5.

### Algorithm 6: Incremental Case-to-Skill Evolution (14 steps)
1. No embedding or qual_c < θ_skip: no update.
2. Under the clustering lock, embed the intent, recall centroids, assign or create a cluster.
3. Persist the cluster, emit its id with c and z_c, release the lock.
4. Under the skill-update lock, verify the cluster exists (missing is a retryable error).
5. Enumerate cluster skills and select SkillsC with the k_skill budget and rank/backfill rule.
6. Collect Cases_C (Eq. 78) and format bounded support and text.
7. Request Ops (Eqs. 79, 80); malformed top-level output errors before any write.
8. Initialize UsedTargets ← ∅, Emitted ← [ ].
9–12. For each op in order: validate update index (skip if invalid or used), validate body and fields, build the record with Eq. 81, append to Emitted (confidence < 0.1 still emitted).
13. Write emitted records under sanitized owner-scoped names, keeping the name map.
14. Reconcile obsolete names, release the lock; index asynchronously.

- Closing caution: "case quality, catalog quality, source rank, skill confidence, and measured task outcome are different quantities. Neither a structurally accepted update nor a high-confidence skill establishes an improvement." Section 7.7 reports the effect of the fixed catalog with model and harness held fixed.

## 7 Evaluation (opening)
- Raven is evaluated on organizing specialist work, improving execution with a fixed model, and reusing procedural knowledge: planning experiments (specialist selection, dependency prediction), domain evaluations (task outcomes, resource use), then harness-evolution and skill-reuse experiments.
- Comparison protocol: planning comparison fixes the backbone across systems; harness-evolution keeps the task model frozen and separates adaptation tasks from held-out testing; skill experiments hold backbone and harness fixed, isolating retrieved procedures. Specialist results report quality with runtime, tokens, and cost where available. Adaptation data and development compute are distinguished from final evaluation.
- Structure: orchestration and harness self-evolution first, then the four specialists (research, software engineering, visual design, sustained operation), then skill retrieval from a fixed catalog. Appendix C has scoring conventions.

### 7.1 Multi-Agent Orchestration
- End-to-end accuracy mixes planning and execution quality, so the host's proposed graph is evaluated before dispatching workers, measuring specialist selection and dependency prediction independently of execution.

### 7.1.1 The Multi-Agent Orchestration Benchmark (MAOB)
- 140 requests modeled on occupational tasks, each paired with a reference DAG over a fixed roster of four specialists; it measures agreement between the proposed and a reviewed reference graph.
- Roster: research (web search and source-supported analysis), coding (write, execute, debug code on the host), content (turn source material into a presentation, report, or briefing), oncall (execute and monitor a long-running or remote job to completion).
- Four domains give exactly 11 subsets of at least two domains, and MAOB includes all 11 (Table 3). Coverage is exhaustive for the declared roster but not for all occupational scenarios or tool configurations.

**Covers:** Section 6.2 end (Query, Sources, and Budgets through Resource Resolution and Context Injection, Eqs. 71–73, Algorithm 5), Section 6.3 (Eqs. 74–81, Algorithm 6), and the start of Section 7 (Evaluation, 7.1, 7.1.1 MAOB specialist roster); paper pages 36–41.
