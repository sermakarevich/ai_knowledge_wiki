> [[index|Wiki]] | [[summary|Summary]]
# Do Context Files Help Coding Agents? A Two-Agent Ablation Study on Real Repositories — Digest
## 1. [[wiki/01-do-context-files-help-coding-agents|Do Context Files Help Coding Agents?]]
**In one sentence:** The paper frames persistent context files (AGENTS.md, CLAUDE.md) as standard practice with contradictory evidence, and proposes a controlled ablation of context-injection strategy across Claude Code and Codex to reconcile prior Codex-family vs. Claude-family studies.
## Key points
- Persistent context files (AGENTS.md, CLAUDE.md) are described as standard practice for guiding AI coding agents.
- Evidence for the effectiveness of these files is described as contradictory in the abstract fragment.
- Two prior studies differ in agent (Codex-family vs. Claude-family), evaluation method, and experimental control.
- The chunk states those differences make reconciliation impossible without a study varying injection strategy under controlled conditions across both agent families.
- This paper presents such a study: a controlled ablation of context-injection strategy across two frontier agents (Claude Code and Codex).
- The study uses 17 real tasks from 3 [chunk truncates mid-phrase after "3"] on real merged pull requests, evaluated with hid- [chunk truncates mid-word].
## 2. [[wiki/02-arxiv-2607-27250v1-cs-se-28-jul-2026-repositorie|Repositories and Method: Two-Agent Ablation of Context-File Injection]]
**In one sentence:** The study ablates three context-injection strategies (NONE, ALWAYS ON, SELECTIVE) across 15 shared + 2 Codex-only tasks on real repositories with gold-test evaluation over 288 evaluated runs on two frontier agents, finding no measurable correctness effect bounded to ≤10–15pp.
## Key points
- Design is a within-task paired ablation: each task run under all 3 strategies × 3 repeats on 2 agents, totaling 291 completed runs with 288 evaluated cells after excluding 3 Claude runs that failed gold-test evaluation.
- Repositories are 3 survivors (pdm with 477-word file, firebase-admin-python with 1236-word file rated "Excellent", opshin with 248-word file) selected from ~40 surveyed on 4 criteria including exactly one root AGENTS.md and Python-only.
- Tasks are mined from merged PRs (description = prompt, base commit = start state, PR test files = gold evaluation), yielding 12 initial tasks plus 4 borderline tasks from a Codex screening sweep over 84 candidates, for 17 Codex tasks and 15 Claude tasks.
- Injection strategies differ only in delivery channel: NONE removes AGENTS.md with no context, ALWAYS ON injects the full file every turn, SELECTIVE places topic-organized wiki files read on demand via a system-prompt hint.
- SELECTIVE corpus is content-matched to AGENTS.md for only one repository (opshin: single overview.md equal to the 256-word file) but is a broader auto-generated wiki roughly 10× (pdm) and 18× (firebase) the AGENTS.md word count, so it varies both channel and corpus.
- Agents are Claude Code (claude-sonnet-4-6) and Codex CLI (gpt-5.5) sharing the same workspace, prompt, and pipeline, with asymmetric injection (system prompt vs. user-prompt prepend) noted as a confound.
- Correctness shows no strategy effect: Claude pairwise differences ≤2.3pp and Codex largest difference 5.9pp (NONE vs. SELECTIVE), with omnibus permutation p=1.00 (Claude) and p=0.66 (Codex).
## 3. [[wiki/03-0-1-3-2-3-1-0-1-3|Per-Task Pass Rates, Efficiency Signals, and Agent-Specific Difficulty]]
**In one sentence:** Strategy does not move correctness — tasks sit at floor/ceiling except for agent-specific borderline tasks — with only two narrow process (not outcome) efficiency signals and underpowered equivalence bounds.
## Key points
- Per-task pass rates (3 repeats) mostly coincide across NONE/ALWAYS ON/SELECTIVE at floor (0) or ceiling (1), separating only on a handful of agent-specific borderline tasks (e.g. pdm#3790 for Claude; pdm#3769, firebase#926 for Codex).
- On 4 Codex-borderline tasks (17–67% baseline pass rate), NONE achieves 58% vs. ALWAYS ON 42% and SELECTIVE 42% — context injection does not help even where the design has power to detect an effect.
- TOST on the task-clustered bootstrap bounds every pairwise strategy difference to <10pp for Claude and <15pp for Codex, with observed point estimates ≈0, compatible with the >30pp MDE (§4.5) and not a powered equivalence claim given n=15–17 clusters.
- Claude SELECTIVE uses significantly less cache-creation tokens than NONE (unanimous 11/11 tasks lower; p=0.001, pHolm=0.012), read as delivery mechanics (short retrieval hint + on-demand reads vs. re-presenting whole AGENTS.md each turn), not greater capability; Codex efficiency metrics are flat (tool calls 32/32/32, output tokens ±3.8%, duration ±3.8%, all |dz|<0.2).
- A narrow exploratory within-agent effect on opshin — whose AGENTS.md warns "the full test suite takes >20 minutes" — shows Claude wall-clock ~24% lower under context (NONE 2689s vs. ALWAYS ON 2066s vs. SELECTIVE 2032s) with blind full-suite runs per cell falling NONE 3.67 → ALWAYS ON 2.44 → SELECTIVE 1.67, but only for Claude and only on opshin.
- The same task occupies different difficulty bands by agent (Spearman ρ=0.75, p=0.001; Pearson r=0.77 across 15 shared tasks), with 6 borderline for exactly one agent and 6 differing in floor/ceiling status, so ~40% of tasks have a different informative agent.
- Turn-based effort classification (turns≥30) silently misclassified all Codex tasks as "trivial" because Codex emits exactly 1 turn.completed event per session, incorrectly dropping 8 high-effort tasks (18–51 tool calls, 410–1220s), recovered by reclassifying on tool calls.
- Monte Carlo simulation (§3.6) shows MDE at n=17, reps=3 catches even ∆=30pp only 57% of the time, detecting ∆=10pp at 80% power requires ~120–200 tasks, and adding repeats (3→10) raises power only 13%→58% for ∆=15pp — task-level variance dominates.
## 4. [[wiki/04-5-discussion-907-firebase-0-3|Discussion: Why the Null Holds — Skill, Not Knowledge (firebase 907)]]
**In one sentence:** Context files do not help because the near-miss failures gate on implementation skill rather than missing repository-private facts, and the real, unmodified AGENTS.md never flips a near-miss to a pass in a 36-cell probe.
## Key points
- Near-miss failures (1–4 failing gold tests) — the tasks most likely to flip with one more fact — fail on engineering precision and pattern choice, not on a knowable-fact gap an AGENTS.md could fill.
- Task 907 (firebase) required proactive auth-token refresh but the agent implemented reactive retry; the gap is architectural pattern choice, not secret knowledge.
- Task 510 (opshin) built the whole union-expansion optimization pass but introduced a correctness bug; task 554 knew the V3 rule from code but miswired the V2-argument rejection check; task 593 required deep type-system reasoning via isinstance + assert.
- Manipulation-validity probe re-ran the two convention-closest near-misses (opshin 554, firebase 907) under all three strategies × 3 repeats × both agents (36 cells) to test whether the real AGENTS.md can flip a near-miss to a pass.
- No helpful flip anywhere: Codex fails 18/18 regardless of strategy, and task 907's NONE near-miss of 109 pass / 1 fail never crosses; task 554 is Claude-floored, another instance of agent-specific difficulty.
- On the one task with cross-agent range (907, Codex-hard but Claude-borderline), Claude passes 2/3 under NONE, 1/3 under ALWAYS ON, 0/3 under SELECTIVE — a clearly non-positive trend at n=3 repeats, with no general downward effect claimed.
- The manipulation is not inert — it can perturb behavior and the files rate Good/Excellent on the authors' own rubric (not a third-party audit) — but it "simply does not supply the implementation skill that gates these tasks."
## 5. [[wiki/05-the-triage-motivates-an-obvious-objection|The Triage Motivates an Obvious Objection]]
**In one sentence:** The chunk argues the correctness null is not an inert-manipulation artifact — the files rate “Good”/“Excellent” and the pre-registered probe shows they perturb behavior without ever converting a near-miss to a pass — and reconciles prior contradictions as injection-mechanics cost effects plus agent-specific borderline effects, with correctness bounded to <10–15pp across 291 runs (288 evaluated).
## Key points
- The objection is that the null reflects an inert manipulation (“we injected text that did nothing measurable”), addressed directly with a pre-registered 36-cell manipulation-validity probe.
- Context-file quality is validated by a structured rubric applied across a 40-repository AGENTS.md corpus (coverage of build/test/style conventions, architectural guidance, specificity): firebase rates “Excellent,” pdm and opshin rate “Good.”
- The probe finding is that the real AGENTS.md can perturb behavior — including strategy shifts and a dose-dependent reduction in blind full-suite test runs on the one repository whose context file warns about test cost — but “never converts a near-miss to a pass.”
- The stated failure mechanism is that real coding tasks fail on “implementation skill, not missing repository knowledge that a context file could supply”; the single Claude task with cross-agent dynamic range at n=3 repeats showed a non-positive trend, explicitly “a single-task observation, not a general downward effect.”
- The Paper 1 / Paper 2 reconciliation is offered “as a hypothesis, since we do not have access to their exact task sets”: (1) no correctness gain on either agent family (confirming Paper 2); (2) Paper 1’s efficiency gain and Paper 2’s “over 20%” inference-cost increase both reflect “the mechanical cost of context injection (larger prompts → more tokens), not a task-performance improvement”; the authors’ own SELECTIVE cache-efficiency reduction (pHolm =0.012) is “likewise an artifact of injection mechanics, not agent capability.”
- Scoped practitioner read (3 Python repositories, naturalistic style-guide-type context, injection channel rather than content) is that generic context files “do not measurably improve coding-agent correctness (bounded to <10–15pp)”, so effort may pay off less than task decomposition, tooling, or example-driven prompting — but SELECTIVE still “measurably reduces wasted full-suite test runs (Table 2)”, so context “may still earn its place on cost and latency grounds.”
## 6. [[wiki/06-noah-shinn-federico-cassano-edward-berman|Noah Shinn, Federico Cassano, Edward Berman — References Tail, Per-Task Results and Reproduction Details]]
**In one sentence:** This tail chunk lists six references (Reflexion, Voyager, Experimentation in Software Engineering, SWE-agent, ReAct, RepoCoder) and gives Appendix B per-task pass-rates with full-suite invocation counts plus Appendix C reproduction artifacts and repository link.
## Key points
- The chunk cites Shinn et al. 2023 Reflexion (NeurIPS, ArXiv:2303.11366) as verbal reinforcement learning for language agents.
- The chunk cites Wang et al. 2023 Voyager (TMLR, ArXiv:2305.16291) as an open-ended embodied agent with large language models.
- The chunk cites Wohlin et al. 2012 Experimentation in Software Engineering (Springer) and Yang et al. 2024 SWE-agent (NeurIPS, ArXiv:2405.15793).
- The chunk cites Yao et al. 2023 ReAct (ICLR, ArXiv:2210.03629) and Zhang et al. 2023 RepoCoder (EMNLP, ArXiv:2303.12570).
- Figure 2 plots per-task pass-rates for both agents, with complete per-task pass/fail counts in supplementary `results summary.csv` alongside `experiment full.db`.
- Opshin full-suite test runs report blind full-suite pytest counts (NONE / mean-context): task 595 2.50/0.75, task 605 1.20/1.25, task 610 2.50/0.67, task 616 9.33/6.25.
- Three of four tasks run fewer full-suite invocations under context while task 605 runs counter to the trend.
- The authors release the harness, context-injection strategies (NONE/ALWAYS ON/SELECTIVE), safety layer, task specs, analysis code, 291-run ablation dataset (288 evaluated cells), 36-cell probe (`experiment full.db`, `probe codex.db`, `probe claude.db`), and `results summary.csv` at `https://github.com/codeprakhar25/context-files-coding-agents`, with raw transcripts available on request.
## The argument in five moves
1. The paper starts from contradictory prior evidence on AGENTS.md/CLAUDE.md files and motivates a controlled cross-family ablation varying injection strategy on Claude Code and Codex.
2. It implements a within-task paired design (NONE vs ALWAYS ON vs SELECTIVE) on 17 real PR-derived tasks from 3 Python repositories with gold-test evaluation over 288 evaluated runs, finding no correctness effect (≤2.3pp Claude, ≤5.9pp Codex, omnibus p=1.00/0.66).
3. Per-task analysis shows floor/ceiling structure with only agent-specific borderline tasks separating, underpowered equivalence bounds (<10pp Claude, <15pp Codex), and only narrow process-level efficiency signals (Claude SELECTIVE cache footprint; opshin full-suite avoidance).
4. Failure triage and a 36-cell manipulation-validity probe show near-misses gate on implementation skill — not missing repository knowledge — and the real Good/Excellent-rated AGENTS.md never converts a near-miss to a pass.
5. It therefore reconciles prior work as injection-mechanics cost effects plus agent-specific borderline bands, scopes the null to generic style-guide context (<10–15pp, MDE >30pp without ~120 tasks), and releases the harness and 291-run dataset.
