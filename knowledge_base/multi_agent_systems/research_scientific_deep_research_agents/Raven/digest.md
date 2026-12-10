> [[index|Wiki]] | [[summary|Summary]]

# Raven: The Harness of Harnesses for Composable Agentic Intelligence — Digest

## 1. [[wiki/01-raven-the-harness-of-harnesses-for|Raven: The Harness of Harnesses for Composable Agentic Intelligence]]

**In one sentence:** Raven (EverMind AI, open source) automatically builds and evolves modular model–harness pairs and orchestrates them through a Host Agent, with a theory of sufficient conditions for composition to widen reliable task coverage and results that beat the strongest baselines on orchestration, research, coding, design and on-call tasks.

**Key points:**

- Two challenges motivate the work: growing harness complexity makes manual design hard to scale, and tight coupling to a domain limits the generality of one harness.
- The central question shifts from "how to engineer a stronger harness for one domain" to "how to autonomously construct specialized harnesses, improve them through experience, and orchestrate them across domains".
- Raven treats each executable model–harness pair as a composable unit of intelligence, supporting an "All-Domain Collaboration Network".
- The Host Agent decomposes goals, matches subtasks to specialized agents, coordinates execution dependencies and integrates results; a host archive and EverOS preserve experience, and Skill Forge turns it into reusable procedures.
- The theory gives sufficient conditions for composition to expand reliable task coverage beyond the individual agents under a shared resource budget.
- Multi-agent orchestration (Qwen3.8-27B): Node F1 0.923 vs 0.776 (+0.147), Edge F1 0.812 vs 0.744 (+0.068), Partial Order Accuracy 0.950 vs 0.780 (+0.170), Exact Match Rate 0.711 vs 0.607 (+0.104).
- Raven-Code gains: SWE-Refactor 16.5 vs 7.0 (+9.5), SWE-bench Pro 54.4 vs 52.4 (+2.0 pp); Raven-Oncall reaches 82.35% success at $5.10 per case vs 64.71% at $13.60 (+17.6 pp success, 62.5% lower cost).
- The paper has 9 sections plus appendices A–D (theory details, method details, evaluation details, author list).

## 2. [[wiki/02-1-introduction-advances-in-large-language|1 Introduction and 2 Theory (opening)]]

**In one sentence:** Because an agent's real capability depends on its model *and* its harness, and hand-built specialized harnesses are hard to scale and combine, Raven treats each model–harness pair as a composable unit coordinated by a Host Agent through a DAG, adds harness evolution, memory and skill reuse, backs this with a theory of when composition helps, and shows gains on a new benchmark (MAOB).

**Key points:**

- An agent's practical capability depends on both its model and its harness, defined as "the tool interfaces, context management, skills, execution policies, and recovery mechanisms surrounding the model".
- Two challenges follow: (1) more tools and conditions mean more interacting design choices, so manual harness development does not scale across models and domains; (2) specialized harnesses encode assumptions about tools, context and outputs, so combining them needs matching subtasks to executors and compatible handoffs.
- Raven is an open-source multi-agent ecosystem with native specialists (Raven-Research, Raven-Code, Raven-Design, Raven-Oncall) and third-party agents (Claude Code, Codex, Hermes Agent, OpenClaw), joined through execution adapters and an agent registry.
- The Host Agent matches subtasks to registered capabilities and represents dependencies as a DAG (nodes = agent calls, edges = artifact dependencies); the runtime checks the plan before dispatch, schedules ready nodes, and records artifacts for handoff and reuse.
- Adaptation: an external evolver (building on HarnessBank) diagnoses failures, proposes candidate harnesses and evaluates them with a frozen task model; memory comes from a host archive plus the optional EverOS backend; Skill Forge retrieves procedures from local skills, memory-derived skills and SkillHub (built on SkillCorpus).
- Theory: for a given agent pool and task family, capability is formalized as reliable task coverage under a common resource budget, with sufficient conditions (complementary local capabilities, compatible handoffs, bounded planning and execution errors) under which the composition solves tasks no single agent reliably solves alone; planning and coordination cost is counted.
- Empirics: on the new Multi-Agent Orchestration Benchmark (MAOB), Raven ranks first on all four graph metrics under both tested backbones, with Exact Match gains of 10.4 and 10.5 percentage points over the strongest baseline; a curated SkillCorpus library improves Raven on three benchmarks, with larger gains than OpenClaw on two.

## 3. [[wiki/03-at-a-source-v-uses-only|Contracts, Soundness and Reliability of Composed Execution]]

**In one sentence:** By giving every node and handoff a typed correctness contract and an explicit cost, Raven proves that a compatible plan is correct when all steps succeed, that its success probability is at least 1 minus the summed per-step error bounds (with no independence assumption), and that this can deliver tasks no single agent solves.

**Key points:**

- Costs are charged once: edge transformation and transport go to the edge, receiver assembly goes to the node, and "other computation requires an explicit node". At a source, Φv uses only the input d.
- Correctness is specified by typed predicates: node precondition Pv(x,s), node output/state-transition Qv(x,s,y,s′), and transfer contract Je(y,s,m,s′). Predicates may inspect the analytical reference part of the state s, executors cannot, and "a judge's acceptance is not the definition of Qv".
- A plan is *compatible* (Definition 1) if invariants Ij satisfy: Ij−1 ⟹ Aj (enabling), Ij−1 ∧ Dj ⟹ Ij (preservation), and IKop ⟹ Vt(ref(s), recπ(ℓ,s)) = 1 (terminal correctness). This is Hoare-style induction; the result is proved for the serial order λ and extends to parallel runs only with a certified linearization. "A DAG or disjoint output filenames alone do not establish this property."
- Resource feasibility is bH + Σv bv + Σe be ≤ B (Eq. 11). The final cost is CSH = CH + ΣCj, and final delivery is charged to the last operation (delivery failure = failure of that operation).
- Lemma 1 (deterministic soundness): if every operation succeeds, planning costs at most bH and Eq. (11) holds, the protocol delivers a correct record within budget B and terminates.
- Theorem 1 (reliability): for a valid planning pair (ζ,π), the conditional success probability is qt(ζ,π) ≥ [1 − ϵ(ζ,π)]+, where ϵ = Σj ϵj = Σv ϵv + Σe ϵe. "No independence assumption is required"; correlated errors are allowed through conditional entry laws and kernels.
- Proposition 1 (host level): if P(Gt) ≥ 1 − ηH and the error envelope is ϵ̄, then pSH(t;B) ≥ (1 − ηH)(1 − ϵ̄). Additional nodes can reduce subtask difficulty but raise handoff cost and error.
- Corollary 1: if (1−ηH)(1−ϵ̄) ≥ 1−δ > max over agents of pa(t;B), the task lies in the new-capability set C^new. A parity construction with two bits shows this with pSH = 1 versus at most 1/2 for each individual agent.
- Corollary 2: if ηH ≤ η⋆, ϵ̄ ≤ ϵ⋆ and η⋆ + (1−η⋆)ϵ⋆ ≤ δ uniformly on a task family T⋆, then T⋆ ⊆ CSH(B,δ).

## 4. [[wiki/04-for-a-grammar-with-bounded-expanded|Theory Roles and Multi-Agent Collaboration: Graph Planning, Admission, and Execution]]

**In one sentence:** After closing the theory section by assigning each Raven component an analytical role, the chunk opens Section 3 and shows how Raven composes heterogeneous agents through a typed dependency graph that is checked by five groups of admission checks before any worker starts, then executed with dependency-ready scheduling and an independent completion judge.

**Key points:**

- For grammars with bounded expanded node and edge counts, the appendix derives uniform resource and error envelopes. These are sufficient conditions for the corollary and do not assume that arbitrary composition preserves a fixed budget or reliability level. A per-task finite budget Bt can give pSH(t; Bt) ≥ 1 − δ for every t ∈ T⋆ without one finite budget valid for the whole family.
- The theory makes no computability distinction between an orchestrated system and a single program that simulates it with the same interfaces and resources. Measured average success rates alone do not establish the conditional reliability premises.
- Raven composes heterogeneous harnesses (built-in specialists plus independent agents such as Claude Code and Codex via execution adapters), unlike AutoGen and MetaGPT, which organize collaborators inside one shared framework.
- Collaboration has five stages: guided graph composition, admission, dispatch with per-node judging, a run report for synthesis, and reuse of completed nodes by reference. Handoffs always pass through a recorded artifact.
- The registry binds each agent name to one of four backends (in-process Raven loop, command-line process, ACP connection, OpenAI-compatible API) and records three capabilities: stateful, file-capable, progress-reporting. The host model picks agents from the roster without a trained routing classifier.
- Orchestration guidance is disclosed in stages: every turn carries only a short guide description, and the full guide is loaded on demand and then pinned. Rejected graphs return the first error plus a pointer to the guide.
- Admission runs five groups of checks (format, graph structure, agent capability, agent status, environment) and stops at the first failure, so a rejected graph costs a host turn but never starts a partial execution.
- Each finished node is judged by an independent model call (accomplished / not accomplished); an unaccomplished node loses its output reference, but the verdict does not certify objective correctness, and if the judge fails or times out a normally returned call counts as accomplished.

## 5. [[wiki/05-b-host-side-interventions-rendered-prompt-contin|Host-Side Interventions, Memory Flow and Shared Group Memory]]

**In one sentence:** When a node fails the judge, the Host Agent resolves it (continue, abandon, replan) and answers worker questions from conversation and memory where safe, while file-backed node records, cross-graph reuse and a host-brokered shared group memory move artifacts and experience between agents without bloating prompts.

**Key points:**

- A failed judge verdict suspends the node and sends the host an exception report naming the node, agent, task, verdict category, missing condition, evidence, blocked dependents, remaining attempts, decision deadline, and ready-to-use resolution calls.
- The host has three resolutions: continue with a message, abandon (fails the node and skips dependents), or replan (validates a successor graph, starts it under a new run identifier linked to the old run). A report with no decision before its deadline fails the node.
- Continuation differs by agent type: a stateful instance receives the message alone; a stateless agent receives its original prompt, its previous result, and the message. Extra attempts are bounded.
- Worker clarification requests are first answered by an independent model call using the host conversation, earlier session answers, and EverOS memories. It answers only if the user stated the answer or a recalled preference determines it uniquely, and never answers approval requests (pushing, deleting, sending, paying).
- Algorithm 1 (host-mediated graph execution) runs admission checks, optional user confirmation, then loops: propagate failures, compute ready nodes, dispatch, judge, commit or suspend, release slot and schedule memory recording independently.
- Artifacts and memory travel on two paths: artifact completion releases dependencies, while memory recording is asynchronous. Prompts, outputs and transcripts are written to files; successors read them on demand, and a path block (Eq. 32) advertises ancestors' memory records.
- Node identifiers are unique per conversation and share one registry, so later graphs can reference completed nodes' outputs and continue instance handles without re-executing.
- Shared group memory uses three record types (round summary, per-agent verdicts, outcome entry) over owner-partitioned EverOS libraries; the host is the sole broker, personal user memory is excluded from workers, and verdict targets cannot be chosen by generated text.

## 6. [[wiki/06-here-the-positive-integer-kgroup-is|Shared Group Memory (Prefetch, Outcomes, Verdicts) and Start of Harness Self-Evolution]]

**In one sentence:** Raven's group memory prefetches relevant shared experience plus the most recent host verdicts into each dispatched agent's input, labels each agent's round outcome deterministically, lets the host write and later revise verdicts with full provenance, and then the paper begins Section 4, where a frozen model's harness is improved through four modular strategy interfaces and diagnosis-driven, evaluation-gated edits.

**Key points:**

- Prefetch at dispatch builds `g_v = Fence_Bworker(Merge(Top_kgroup(L_host, x_v^base), Recent_kverdict(σ(v))))` and sets `x_v = x_v^base ++ g_v` (Eq. 34). Shared experience is chosen by query relevance, verdicts by recency, so recent feedback reaches the worker regardless of similarity to the new task.
- Output use is labeled per node (Eq. 35) as `terminal` (no in-round successor), `consumed` (a successor completed or failed), or `unused`. These labels describe execution structure only, not output quality or user acceptance. Stopped runs are excluded from recording.
- Per-agent initial outcome (Eq. 36) is the first matching case: cancelled, failed, cancelled (skipped nodes), adopted (all nodes used), partially_adopted, or rejected (unused outputs). Adoption labels apply only when all of the agent's nodes completed.
- Verdicts `Verd_{r,a}^{(p)} = (id_H, a, r, p, o_{r,a}^{(p)}, body)` come in two phases, `close` and `feedback`. Close verdicts come from the host's own reply to the run report with no extra model call; the next user turn allows one reassessment, and only then may model-generated text revise the deterministic outcome (Eq. 38).
- Provenance: EverOS records identify an owner but have no author field and extraction can rewrite text, so verdict headers carry attribution and a host-side append-only ledger keeps the authoritative deposit text. The layer neither expires records nor reviews workers' native writes.
- Group memory is disabled by default and is not evaluated in the report; its effect on orchestration and task performance "remains to be established".
- Section 4 (Agent Harness Self-Evolution) models a harness as `h = (id_h, Mem_h, Plan_h, Cap_h, Act_h; θ_h)` around a frozen model M. Edits are restricted to a set `X_edit`, disjoint from an immutable kernel `K_fixed` (Eq. 42).
- Evolution is scored by `Util(h; D)`, the equal-weight mean of per-task averages over `K_att` attempts (reference experiments use `K_att = 3`). Utility carries no cost penalty, and only full-training records enter archive ranking.

## 7. [[wiki/07-semantic-archive-to-support-reuse-across|Semantic Archive, Gated Harness Screening, and the Start of the Memory System]]

**In one sentence:** Raven's Harness Gene Bank keeps one elite harness per (edit category, failure diagnosis) cell, picks the best stored harness as parent, admits new candidates only after validity, activation and paired-gain screening on a sampled training subset followed by full-training confirmation, and then (Section 5) begins describing the EverOS memory system that turns interaction history into episodes, facts, foresight and scenes.

**Key points:**

- The bank is a map `B_r : W_edit × Y_fail → H(X_edit) ∪ {⊥}` with `W_edit = {prompt, knowledge, runtime, config}`; it starts empty (`B_0(cell) = ⊥`), the vocabulary of failure labels `y` can grow, and it keeps only one elite per cell (quality-diversity search over semantic niches), including candidates below the current best utility.
- Each candidate carries a fixed descriptor `desc(h) = (w, y)`; labels are never changed in response to scores, and pathology labels "remain hypotheses, not established causes". Edit categories are distinct from the four strategy roles in Eq. (39) (e.g. modifying a Memory strategy can be a runtime edit).
- The parent is `p_r = Best({h0} ∪ Im+(B_r))`, the highest training utility among the base harness and all stored harnesses; ties go to a fixed creation order with `h0` first, so the empty bank selects `h0`.
- Proposals are an ordered list (at most J) of `(patch, cell, activation predicate β)`; they either synthesize an intervention from the diagnosis or recombine changes from archived donor lineages. Combined harnesses need their own evaluation because "gains need not be additive".
- Archive update: screening keeps the first `N_keep` passing proposals, each survivor is evaluated on all training tasks, and a cell is replaced only if empty or the incumbent is strictly weaker (ties keep the incumbent, then the earliest proposal). Occupied-cell and best utility cannot decrease, but this guarantees nothing on unseen tasks.
- Screening gates: protocol-valid log, activation (the instrumented intervention ran at least once) and a paired improvement test with fixed cutoff `λ_screen = 1.96`, requiring `n ≥ 2` sampled tasks; the task, not the attempt, is the unit (sample size n, not n·K_att).
- Total budget is at most `K_att [(1 + R_round·N_keep)|D_tr| + R_round·J·n]` scored task attempts; test tasks never enter the search, and repeated adaptive screening gives no family-wise significance guarantee.
- Section 5 starts the Memory System: Raven uses EverOS, which separates episodic trace formation, semantic consolidation and query-dependent recollection; a MemCell is `(episode, atomic facts, foresight, metadata)` and consolidation groups episodes into MemScenes by online clustering of embeddings.

## 8. [[wiki/08-assignment-combines-semantic-similarity-with-tem|Scene Assignment, Reconstructive Retrieval, User Context and Skill Forge Catalog]]

**In one sentence:** Raven's EverOS memory groups episodes into scenes by similarity plus time proximity, uses them to update user profiles, retrieves episodes and facts through a hybrid RRF-plus-calibrated-score pipeline, assembles host archive and fenced recall into one memory segment, stores everything as rebuildable Markdown, and then introduces Skill Forge's curated skill catalog (SkillCorpus/SkillHub).

**Key points:**

- Scene assignment picks, among scenes whose last timestamp is within ∆time of the episode, the one with the highest cosine similarity (Eq. 59, ϵnum = 10⁻⁹); the episode joins only if similarity ≥ θsim, otherwise a new singleton scene is created. Accepted joins update the centroid as a running mean (Eq. 60).
- The time window only limits scene assignment, not retention or search, so a recurring topic can occupy several scenes when its occurrences are separated in time.
- Profile updates take all scenes updated since the previous profile timestamp plus the current scene (Eq. 61) and run an LLM extraction (UpdateProfile) over their source segments; without embeddings, recent segments are chosen by timestamp. Optional episode reflection merges a cluster into one episode and marks superseded episodes and facts as deprecated.
- HYBRID retrieval orders episode expansion by RRF over BM25 and dense lists (Eq. 62), but final relevance uses a separate logistic-calibrated score (Eq. 63). "RRF determines expansion order, while calibrated scores determine final relevance."
- Facts are scored with their own dense similarity and the parent's BM25 score (Eq. 64); default αmix = 1, so a precise fact can outrank its parent. Candidates are capped at kmem; when a fact enters, its parent is removed from the competition, and the response regroups facts under the parent, so fewer than kmem distinct episodes may return.
- User context is MemContext(q) = Archive(q) ++ Fence(Recall(q)) (Eq. 65). The host picks the two profile sections with the greatest lexical overlap with the message plus all Notes sections; recalled content is fenced as untrusted data. The EverOS profile is placed in results with an adapter-assigned score of 1.0, "a placement convention, not a relevance estimate".
- Agent memory stores cases (intent, approach, insight, quality score) and skills, which go to Skill Forge and not into the user memory segment. All records are Markdown; SQLite holds operational state; LanceDB (default) or Milvus provides the derived index, which can be rebuilt from the Markdown.
- Skill Forge's catalog (SkillCorpus) holds 96,401 active skills in the reference release; deduplication merges embedding pairs above 0.995 cosine similarity and sends pairs in (0.90, 0.995] to LLM adjudication; admission requires safety ≥ 0.3 and no hard flags (Eq. 67).

## 9. [[wiki/09-query-sources-and-budgets-let-xin|Query, Sources, and Budgets: Task-Aware Skill Selection and Skill Self-Evolution]]

**In one sentence:** Raven retrieves skills from local, memory, and SkillHub sources, fuses them by name with reciprocal-rank scoring, filters and gates them into a small injected set (Algorithm 5), and evolves new skills from execution cases via quality-gated clustering and validated add/update operations (Algorithm 6), while stressing that selection, execution, confidence, and real improvement are separate quantities; the chunk ends by opening the Evaluation section with the MAOB planning benchmark.

**Key points:**

- Retrieval queries three sources, J_src = {local, memory, hub}, concurrently for up to 2·k_pool hits each; a failed source contributes an empty list and the others stay usable. Budgets limit the number of entries, not the token count of skill bodies.
- An optional rewriter returns (need, q); need = 0 gives no skill segment, and a rewriter failure keeps retrieval on with x_in as the query. The gate sees the rewritten query q, so rewriting affects both retrieval and selection.
- Fusion groups hits by exact name with weighted reciprocal rank, RRF(n) = Σ_j Σ_r I[name(h_jr)=n] · w_j / (c_RRF + r) (Eq. 71). It never compares native score scales, but the representative (the version injected) is the hit with the highest native score (Eq. 72), so rescaling a source's scores can change the injected version without changing the name's rank.
- Filtering (blocked entries, failed detail fetches, policy refusals) happens after the top-k_pool cut with no refilling, so |Pool| ≤ k_pool. The LLM gate then selects: S_sel = Take_ksel on a parsed response, Take_kfb(Pool) on gate failure, and the whole Pool if the gate is disabled (Eq. 73). A successful empty list stays empty.
- Selection, resource availability, and execution are different events: recording an injected identifier establishes only selection, and the gate's compatibility judgment does not guarantee the skill's requirements are met.
- Skill self-evolution turns an execution case c = (id, t, intent, approach, insight, qual) into skills. Cases below θ_skip, or deployments without embeddings, produce no update. Otherwise the intent is embedded and clustered incrementally by cosine similarity (Eq. 75) with a running-mean centroid update (Eq. 76).
- An LLM proposes ordered operations {add, update, none}; validation requires add bodies of at least 5 nonempty lines and 50 characters, one update per target per batch, and confidence clipped to [0, 1] (default 0.5 on add). Lineage is Λ(s⁺) = Unique(Λ(s) ++ [id_c]) (Eq. 81).
- Confidence below 0.1 does not retire a skill (retire_confidence is not invoked), and maturity scoring is skipped by default (new skills get 1.0). Case quality, catalog quality, source rank, skill confidence, and measured task outcome are all different, and an accepted update does not establish improvement.

## 10. [[wiki/10-reference-guided-construction-maob-specifies-the|Reference-Guided Construction of MAOB, Its Metrics, and Results]]

**In one sentence:** The Multi-Agent Orchestration Benchmark (MAOB) is built by fixing a reference graph first and generating the request from it (six stages plus quality control, 140 tasks), is scored with four separate domain-level graph metrics, and shows Raven beating Claude Code and Hermes Agent on all four metrics with both backbones, before the chapter moves on to harness self-evolution and Raven-Research.

**Key points:**

- MAOB fixes the reference DAG before generating the request, giving an explicit construction target. The graph is authored with Claude Opus 5, and the request text is generated backward from it with GLM-5.2. Opus 5 is from a different model family than the systems and backbones under test, to reduce shared-family labeling effects.
- A leakage filter rejects and regenerates any request that enumerates steps ("first… then… finally") or names a domain outright ("research", "write code", "make a deck"). The chunk admits that lexical filtering cannot rule out paraphrased planning cues.
- The released benchmark has 140 tasks from 137 occupations and 140 templates. Reference graphs average 2.72 nodes and 1.84 edges, with 257 edges in total. 98 tasks are serial and 42 allow parallel execution.
- Four metrics (Node F1, Edge F1, Partial Order Accuracy, Exact Match) are computed on domain-level graphs and are never combined into one score.
- Raven beats both baselines on all four metrics with both backbones. On Qwen3.8-27B its Node F1 is 0.923 against 0.776 for the best baseline (14.7 points), and its Exact Match is 0.711 against 0.607. On DeepSeek-V4-Flash-0731 its Node F1 is 0.963 and its Exact Match is 0.867 against 0.762.
- Edge F1 is lower than Node F1 for every system under both backbones, so dependency prediction is the harder part of the benchmark. Raven's Edge F1 gain over the strongest baseline is +0.068 (Qwen) and +0.084 (DeepSeek).
- Planning is measured in isolation. Each system submits its graph through a tool call and workers are never dispatched. All three systems get identical request text and the same delegation instruction.
- The chapter then starts §7.2 (HarnessBank self-evolution gains on 7 benchmarks with a frozen Qwen3.6-27B) and §7.3 (Raven-Research setup).

## 11. [[wiki/11-consistent-accuracy-gains-across-backbones-raven|Consistent Accuracy Gains Across Backbones (Raven-Research, Raven-Code, Raven-Design)]]

**In one sentence:** Raven-Research beats the strongest baseline on all three shared backbones (by 6.6, 3.3 and 7.6 points) at comparable cost, and Raven-Code and Raven-Design extend the pattern to software engineering, database analysis and slide generation, with the largest gains on repository migration and on slides with GPT-5.6 Luna.

**Key points:**

- Raven-Research has the highest pooled accuracy on all three shared backbones, ahead of the strongest baseline by 6.6 (Qwen3.6-35B-A3B), 3.3 (Qwen3.5-397B-A17B) and 7.6 points (DeepSeek-V4-Flash).
- With DeepSeek-V4-Flash it reaches 69.3% on BrowseComp and 60.0% on Humanity's Last Exam, against at most 62.4% and 43.3% for the other two harnesses. DeepSeek-Harness leads by 3.4 points on xBench-DeepSearch, and all three exceed 86% on FRAMES.
- Exact McNemar tests give p < 0.02 for five of the six same-backbone comparisons. The exception is DeepSeek-Harness on Qwen3.5-397B-A17B (+3.3 points, p = 0.21).
- On DeepSeek-V4-Flash the mean cost is 0.0242 USD per question, between the two local baselines (0.0374 and 0.0211). It uses fewer input tokens (2.380M) and more output tokens (41.6k) than the baselines. It also beats three commercial services, which score 50.3% to 63.2%.
- Raven-Code has the top score in six of eight settings in Figure 16. On SWE-Refactor it is 9.5 points ahead with DeepSeek-V4-Flash and 3.0 points ahead with GPT-5.6 Luna.
- On SWE-bench Pro it solves 15 more of 731 tasks than Claude Code with Qwen3.8-27B (54.4 vs 52.4). On SWE-bench Verified it gains 0.6 points with DeepSeek-V4-Flash (3 tasks) and 1.2 points with Claude Opus 4.8 (6 tasks), out of 500.
- On DataAgentBench, Raven-Code with Claude Opus 5 reaches Pass@1 0.8762 and Pass@5 0.9097. On August 24, 2026 this was the highest Pass@1 among the entries shown.
- Raven-Design scores 80.2 (Claude Opus 5) and 72.9 (GPT-5.6 Luna) on PresentBench, against 78.3 and 52.4 for Claude Code. That is +1.9 and +20.5 points, and both scores beat every public leaderboard entry shown.

## 12. [[wiki/12-entries-provide-product-level-reference-scores-w|Raven-Design Visual Results, Raven-Oncall Automation, and Skill Retrieval]]

**In one sentence:** Raven-Design wins all six visual-benchmark settings by small but consistent margins and composes other specialists' work into complete deliverables, Raven-Oncall beats Claude Code on long-running AI4AI and AI4S jobs at lower cost, and curated skill retrieval (SkillCorpus) improves all twelve harness-backbone-benchmark cells, with larger gains under Raven than OpenClaw.

**Key points:**

- Raven-Design scores highest in all six benchmark-backbone settings (SVG, Dashboard, GDPval × GPT-5.6 Luna and Claude Opus 5), beating the strongest alternative (Hermes Agent in four settings, Claude Code in two) by 0.3 to 2.8 points; the largest gap to one baseline is 15.5 points over Claude Code on Dashboard with GPT-5.6 Luna.
- In seven showcase case studies (four decks, two posters, one website), Raven planned a task graph ending in a Raven-Design node; the Raven-Design node took 2:58 to 64:50, and each deck cost about US$0.80.
- On AI4AI (nanochat pretraining, 5 GPU-hour budget, start 1.108 BPB), Raven-Oncall with Claude Opus 5 reaches 1.038 BPB in 4.90 h versus Claude Code's 1.053 in 4.99 h; with DeepSeek-V4.1-Flash it reaches 1.037 in 3.74 h at 0.97 USD.
- On the 17-task AI4S benchmark, Raven-Oncall with Claude Opus 5 solves 14 (82.35%) versus 11 (64.71%) for Claude Code, with average runtime 85 vs 113 min, tokens 6.123M vs 16.328M, cost 5.10 vs 13.60 USD.
- Raven-Oncall uses campaigns (persistent records with target, measurements, permitted actions, budget), sleeps without model calls, and closes only through a report gate that rejects reports without a baseline or with claims contradicted by recorded state.
- SkillCorpus skill retrieval improves all twelve cell-benchmark comparisons; pooled gains are +7.5 ± 2.3 (SkillsBench), +1.51 ± 0.49 (GDPval), +2.79 ± 0.70 (QwenClawBench), z = 3.2, 3.1, 4.0.
- Raven gains more than OpenClaw from identical skill selections on SkillsBench (6.5 and 13.4 vs 4.2 and 5.8 points) and QwenClawBench (3.9 and 4.4 vs 1.5 and 1.3), because it completes an execute–verify–fix loop.
- Ablations and coverage: off-the-shelf retriever/reranker drops Pass@1 from 22.6% to 13.8%, raw crawl (~821,000 skill files) to 14.9% (baseline 9.2%); SkillsBench gain rises from 2.2 to 6.2 to 25.1 points as skill coverage increases.

## 13. [[wiki/13-multi-agent-collaboration-can-be-organized-aroun|Related Work: Orchestration, Harness Evolution, Memory, Skills, and Conclusion]]

**In one sentence:** Raven's related-work section argues that multi-agent orchestration, harness self-evolution, long-term memory and skill acquisition are four complementary research lines, which Raven combines while keeping explicit boundaries between them (memory records vs. graph edges, skill selection vs. tool permission, harness updates vs. host routing), and the paper closes with results and a future "All-Domain Collaboration Network".

**Key points:**

- Multi-agent collaboration can be organized around conversation, a fixed workflow, a dynamically revised task state, or an executable dependency graph; the choice decides what can be inspected before execution, how intermediate results move, and where failures show up.
- Raven's Host Agent can delegate directly or submit a DAG whose nodes name an executor, a prompt template, dependencies, input bindings and optional stateful handles. The runtime checks identifiers, acyclicity, path scope, backend capabilities, registration status, recursion and the shared dispatch budget before starting any worker.
- Every completed node produces a recorded artifact that later nodes reference by content or path, so one interface covers a one-agent delegation and a multi-stage workflow.
- Harness self-evolution has a credit-assignment problem (a candidate may change a recovery branch, a memory instruction or a tool policy while one score reflects all of them); Raven factors the harness into Memory, Planning, Capability and Action strategy interfaces so the evaluator can attribute a change to an edit category, and the selected harness is frozen before service use.
- Memory work varies by record type, time scale, retrieval index, provenance and asynchronous maintenance; Raven uses EverOS (separate user and agent tracks), marks retrieved text as untrusted context, and keeps predecessor artifacts explicit in the artifact ledger.
- Skill selection in Raven is one task-aware path over three sources (local skills, memory-derived skills, SkillHub), fused by name with provenance, bounded retrieval and body budgets, and a compatibility gate before injection.
- On MAOB, Raven ranks first on all four planning metrics under both tested backbones, improving Exact Match over the strongest baseline by 10.4 and 10.5 percentage points.
- Future work: one Raven instance per device or environment, linked by agent-to-agent (A2A) protocols into an All-Domain Collaboration Network acting as a persistent assistant.

## 14. [[wiki/14-20-c-a-r-hoare-an|References [20]–[81] and Appendix A.1–A.2 (Additional Theory Details)]]

**In one sentence:** This chunk finishes the Raven reference list (entries [20]–[81], pages 61–64) and opens Appendix A, which fixes the notation (Table 6) and the execution semantics (immutable ledger, entry and transition predicates) used by the paper's theory.

**Key points:**

- The chunk is mostly the bibliography tail: entries [20] Hoare (axiomatic basis, CACM 1969) through [81] SkillRouter (arXiv:2603.22455, 2026), spread over pages 61–64.
- Cited work clusters into agent benchmarks (SWE-bench, SWE Refactor Bench, AgentBench, Terminal-Bench, BrowseComp, GDPval, AppWorld, JobBench, SkillsBench, xbench-DeepSearch-2510), agent memory systems (MemGPT, MemOS, MIRIX, A-MEM, Zep, EverMemOS, Memory OS of AI agent), and automated harness/workflow design (ADAS, AgentSquare, AFlow, Darwin Gödel Machine, HarnessBank, HarnessDev).
- Formal-methods foundations are cited too: Hoare's axiomatic basis [20], Kwiatkowska et al. assume-guarantee verification for probabilistic systems [32], O'Hearn's local reasoning [45], and Wolpert–Macready No Free Lunch [68].
- Appendix A.1 introduces Table 6 of principal notation: harness `Hi`, host controller `H`, pool `A`, composed system `H[A]`, budget `B`, tolerated failure probability `δ`, DAG `G`, ledger `ℓ`, and many contract predicates.
- All task, state, contract, and probability objects refer to fixed system versions and a stated input law; in conditional arguments the planning values (ζ, π) are fixed while execution randomness remains.
- Conditional probabilities are used only for conditioning events with positive probability; a countable encoding convention makes conditioning unambiguous without probability densities.
- Appendix A.2 defines the ledger as a finite map whose existing records are immutable; extension `ℓ[k ↦ r]` is defined only when `k ∉ dom(ℓ)`.
- Node entry `Av` and transition `Dv` predicates (eqs. 82–83) require that inputs exist, the precondition holds, and the new record's input equals the assembled input `xv`; every `Dv`/`De` also requires `ref(s′) = ref(s)`, so the task reference stays read-only.

## 15. [[wiki/15-e-u-v-put-yu|Appendix A.2–A.5: Serial Execution, Finite-Budget Limit, Workflow Reliability, Typed Task Grammar]]

**In one sentence:** The appendix finishes the serial-execution model, proves a finite-query limit on blind search, shows that local provider guarantees (conditioned on successful prefixes) compose into a workflow reliability bound without independence, and proves that a typed Seq/Par task grammar compiles soundly into a compatible plan.

**Key points:**

- Serial execution starts from the post-planning state (Σ0, L0); operation λj runs only after its predecessors completed and were accepted, and final delivery (with its cost and possible failure) belongs to the last operation.
- Extending to concurrent protocols needs a "trace-preservation" premise: every concurrent run must have a measurable serial representation with the same inputs/outputs, state transitions, acceptance outcomes, terminal record and total cost. Standalone serial error rates cannot be substituted; footprint separation alone does not guarantee this.
- Ledger extension: a fragment reads only its own record identifiers and declared interface, so adding a disjoint ledger with unread keys leaves resolvers and entry predicates unchanged and its invariants lift. No claim is made for predicates inspecting the global ledger's size or unrelated contents.
- Proposition 2 (finite-query coverage limit): any randomized, adaptive algorithm with n_qry < N_pos distinct queries on a 0/1 oracle satisfies (1/N_pos) Σ_z P_A(x̂ = z | f_z) ≤ n_qry/N_pos, so some target has success probability at most n_qry/N_pos. A host plus workers sharing n_qry queries obeys the same bound; an unevaluated final guess raises it to min{1, (n_qry+1)/N_pos}.
- Lemma 2 (local-to-workflow consistency): if the actual outcome kernel matches the local experiment (Eq. 86), then P(Ok_j^c | R_{j−1}=ϱ, F_{j−1}, Z=ζ, Π=π) ≤ ϵ_j. Conditioning on prior correctness is necessary: with a fair bit U, Ok1={U=0}, Ok2={U=1}, P(Ok2^c | R1)=1/2 but P(Ok2^c | R1, F1)=1, and joint success is zero.
- Workflow bound (Eq. 89): P(F_Kop | Z=ζ, Π=π) ≥ Π(1−ϵ_j) ≥ 1 − Σϵ_j, with no independence required. With plans of at most n0 nodes and r0 handoffs, a sufficient envelope is b_H + n0·b_V^max + r0·b_E^max ≤ B, giving p_SH(t;B) ≥ (1−η⋆)[1 − n0·ϵ_V^max − r0·ϵ_E^max]_+.
- Proposition 3 (eligible assignments): choosing σ(v) ∈ R_v per node gives Eq. (15) and Theorem 1's bound if contracts and context conditions hold; if ∩_v R_v = ∅, no constant (single-executor) assignment realizes all node contracts under the same allocations and law families.
- Proposition 4 (sound compilation): for any admitted root expression ψ, serial compilation yields a finite plan compatible with t_ψ and every I_ψ(x,u); each successful prefix enables the next operation, and complete success establishes the declared input/output relation. It is proved for serial execution only; parallel needs the trace-preservation premise.

## 16. [[wiki/16-resource-and-error-recurrences-to-account|Resource and Error Recurrences (Appendix A end, B, C start)]]

**In one sentence:** Compiled Raven plans have simple additive node/edge/cost/error counts (sequence adds one handoff, parallel adds two nodes and four handoffs), which, under a correct-planning event and uniform per-node and per-edge bounds, prove that a whole bounded task family is covered with budget B and failure risk δ; the chunk then begins the implementation appendix (interfaces, defaults, protocol provenance, skill source prior) and evaluation details.

**Key points:**

- For a primitive occurrence: nnode = 1, nedge = 0, cost = b_p, err = ε_p; repeated occurrences may carry different allocations, and an occurrence at the plan's exit includes final delivery.
- Sequence: nnode and nedge add, plus one handoff (nedge +1); cost adds b_hd_ϕ and error adds ε_ϕ (Eq. 100–101).
- Parallel: nnode = n1 + n2 + 2 (fork and join), nedge = e1 + e2 + 4; cost and error add fork, join, and four handoff terms (Eq. 102–104).
- These sums yield reliability bounds only if declared contract realizations apply to every invocation law induced by the compiled graphs; typing and structural induction do not establish this (e.g., a join input assembled from earlier outputs may have a different law than standalone inputs).
- Corollary 3: if P(B_ψ) ≥ 1−η⋆, and b_H + n0·b_V^max + r0·b_E^max ≤ B and η⋆ + (1−η⋆)(n0·ε_V^max + r0·ε_E^max) ≤ δ < 1, then T_{n0,r0} ⊆ CS_H(B, δ).
- Proof: p_SH(t_ψ;B) ≥ E[I[B_ψ] q] ≥ (1−η⋆)(1−ε⋆) ≥ 1−δ, with ε⋆ = n0·ε_V^max + r0·ε_E^max; this is only a sufficient lower bound, other planning outcomes can add success.
- Table 10 defaults include DAG concurrency 8 (fallback 5), dispatch budget 30/hour, 2 extra continuations per node, 600 s decision deadline, 128,000-character output cap, skill routing weights 1.0/0.9/0.85 (local/memory/SkillHub).
- Table 11: harness self-evolution with frozen Qwen3.6-27B raises held-out Pass@1 on all seven benchmarks, from +5.1 (SWE-bench Verified) to +15.4 (AppWorld).

## 17. [[wiki/17-grading-tokens-and-cost-an-llm|Grading, Tokens, and Cost (Appendix C.3 end – C.7, Author List)]]

**In one sentence:** The appendix spells out how Raven-Research, Raven-Code, Raven-Design, Raven-Oncall and skill retrieval were graded and budgeted (LLM-judge grading, token and cost accounting, per-benchmark protocols, and comparability caveats such as non-common cost bases and possible benchmark contamination), and reports SkillCorpus skill-gain tables (Tables 12–13).

**Key points:**

- Raven-Research answers are graded by an LLM judge (GPT-5.6 Luna Pro, temperature 0) for semantic equivalence; unanswered questions and timeouts count as wrong, and regrading the same answers moved accuracy by about 1.3 percentage points.
- Costs are not all on one basis: in the DeepSeek-V4-Flash group one DeepSeek list-price schedule is applied to all three systems' recorded usage, but Perplexity cost is measured, Gemini cost converts the billed rate, and MiroThinker cost uses its list price.
- Raven-Research limits: two web tools, at most 150 tool iterations, 16,384 output tokens per call, high reasoning effort, and 90 minutes per question on DeepSeek-V4-Flash (120 and 200 minutes on the two self-hosted models); each system answered each question once, Aug 10–18, 2026.
- The comparison is observational only (different turn limits, time limits, context policies), the questions were also used during research-flow development, and no system blocked public copies of the benchmarks, so absolute BrowseComp and Humanity's Last Exam scores may be overestimated.
- Raven-Code is evaluated with the internal AgentEval (disposable Docker containers, usage proxy, fresh-container grading); SWE-bench Pro uses 731 tasks offline with 3,600 s per task, SWE-bench Verified 500 tasks, WorkBuddy-Code 80 tasks × 3 attempts, SWE-Refactor 20 stack migrations scored 0–100.
- DataAgentBench: 270 planned trials all graded, 5 trials per query, 5,400 s per trial, 24 concurrent; run on Aug 24, 2026 with Claude Opus 5 via OpenRouter, counted as a tuned-prompt system and not yet submitted to the leaderboard maintainers.
- Raven-Oncall AI4AI caps the model at 50,332,176 parameters with 300 s per training run and 5 GPU-hours per campaign; AI4S has 17 tasks (7 engineering simulation) judged manually against hidden rubrics.
- SkillCorpus skills raise pooled scores: +7.5 ± 2.3 on SkillsBench (z = 3.2), +1.51 ± 0.49 on GDPval (z = 3.1), +2.79 ± 0.70 on QwenClawBench (z = 4.0); the ablation shows curated catalog + fine-tuned retrieval gives +13.4 versus +4.6 (off-the-shelf Qwen3) and +5.7 (raw crawl).
## The argument in five moves

1. Agent capability depends on model and harness together, and hand-built, domain-bound harnesses do not scale, so Raven treats each model–harness pair as a composable unit coordinated by a Host Agent (pages 1–2).
2. A theory of typed contracts, costs and admission checks shows a compatible plan is correct when all steps succeed, succeeds with probability at least 1 minus the summed step error bounds, and can deliver tasks no single agent solves (pages 3–4).
3. Multi-agent execution runs a checked dependency graph with an independent completion judge, host-side exception handling, and file-backed records plus shared group memory that move experience between agents without bloating prompts (pages 4–6).
4. Each agent improves over time: harnesses self-evolve through diagnosis-driven, gated edits and a Gene Bank, EverOS turns history into episodes, facts and scenes, and Skill Forge selects and evolves reusable skills (pages 6–9).
5. The new MAOB benchmark and domain benchmarks show Raven beating Claude Code, Hermes Agent and other baselines in orchestration, research, coding, design and on-call tasks, often at comparable or lower cost (pages 9–12).
6. Related work positions Raven as combining four complementary lines (orchestration, harness self-evolution, memory, skills) with explicit boundaries, and the paper closes (page 13).
7. The appendices fix the notation and execution semantics, prove the coverage and reliability results, give implementation details, and document grading, token and cost accounting with comparability caveats (pages 14–17).
