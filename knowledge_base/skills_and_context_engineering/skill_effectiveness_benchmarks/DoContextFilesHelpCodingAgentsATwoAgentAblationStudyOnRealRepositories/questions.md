---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Do Context Files Help Coding Agents? A Two-Agent Ablation Study on Real Repositories

### Q1. What contradictory evidence about persistent context files motivates this paper, and what study does it propose?

> [!tip]- Answer
> Persistent context files (AGENTS.md, CLAUDE.md) are described as standard practice for guiding AI coding agents, yet evidence for their effectiveness is contradictory across two prior studies. Those studies differ in agent (Codex-family vs. Claude-family), evaluation method, and experimental control, making reconciliation impossible without a controlled comparison. The paper therefore proposes a controlled ablation of context-injection strategy across two frontier agents (Claude Code and Codex) on real merged pull requests. See [[wiki/01-do-context-files-help-coding-agents|Do Context Files Help Coding Agents?]].

### Q2. How does the study design its within-task ablation, and which repositories and tasks does it use?

> [!tip]- Answer
> Each task is run under all three strategies (NONE, ALWAYS ON, SELECTIVE) with 3 repeats on 2 agents, totaling 291 completed runs with 288 evaluated cells after excluding 3 Claude runs that failed gold-test evaluation. Three Python repositories survive from ~40 surveyed on four criteria (exactly one root AGENTS.md, Good/Excellent quality, feasible setup, Python-only): pdm (477 words), firebase-admin-python (1236 words, Excellent), and opshin (248 words). Tasks are mined from merged PRs (description as prompt, base commit as start state, PR test files as gold evaluation), yielding 17 Codex tasks and 15 Claude tasks after a screening sweep over 84 candidates. See [[wiki/02-arxiv-2607-27250v1-cs-se-28-jul-2026-repositorie|Repositories and Method]].

### Q3. What are the three injection strategies, and what does Table 1 report for correctness?

> [!tip]- Answer
> NONE removes AGENTS.md with no context, ALWAYS ON injects the full file into the system prompt every turn, and SELECTIVE places topic-organized wiki files read on demand via a system-prompt hint; the SELECTIVE corpus is content-matched only for opshin and is ~10x (pdm) and ~18x (firebase) larger elsewhere. Table 1 reports Claude pass rates of 53.3% NONE, 55.6% ALWAYS ON, 55.6% SELECTIVE (omnibus p=1.00) and Codex rates of 58.8%, 56.9%, 52.9% (p=0.66), with pairwise differences ≤2.3pp for Claude and at most 5.9pp for Codex. Neither agent shows a statistically significant strategy effect on correctness. See [[wiki/02-arxiv-2607-27250v1-cs-se-28-jul-2026-repositorie|Repositories and Method]].

### Q4. What do per-task pass rates and the borderline subset show about where context could help?

> [!tip]- Answer
> Per-task pass rates (3 repeats) mostly coincide across strategies at floor (0) or ceiling (1), separating only on a handful of agent-specific borderline tasks such as pdm#3790 for Claude and pdm#3769 or firebase#926 for Codex. On the 4 Codex-borderline tasks (17-67% baseline pass rate), NONE achieves 58% versus 42% for both ALWAYS ON and SELECTIVE, so injection does not help even with dynamic range. Descriptive TOST on the task-clustered bootstrap bounds every pairwise difference to <10pp for Claude and <15pp for Codex with point estimates near zero, which is compatible with the >30pp MDE and not a powered equivalence claim. See [[wiki/03-0-1-3-2-3-1-0-1-3|Per-Task Pass Rates and Equivalence]].

### Q5. What are the only two efficiency signals, and how are they interpreted?

> [!tip]- Answer
> Claude SELECTIVE uses significantly less cache-creation tokens than NONE (unanimous 11/11 tasks lower; p=0.001, pHolm=0.012), read as delivery mechanics (short retrieval hint plus on-demand reads versus re-presenting the whole file each turn) rather than greater capability, while all Codex efficiency metrics are flat. A narrow exploratory effect on opshin — whose AGENTS.md warns the full suite takes >20 minutes — shows Claude wall-clock ~24% lower under context (NONE 2689s vs. ALWAYS ON 2066s vs. SELECTIVE 2032s) with blind full-suite runs falling 3.67 to 2.44 to 1.67 per cell. Both are process effects (how the agent works), not outcome effects, since correctness remains null. See [[wiki/03-0-1-3-2-3-1-0-1-3|Per-Task Pass Rates and Equivalence]].

### Q6. Why is borderline difficulty agent-specific, and what methodological lessons follow for power and metrics?

> [!tip]- Answer
> The same task occupies different difficulty bands by agent (Spearman rho=0.75, p=0.001; Pearson r=0.77 across 15 shared tasks), with 6 borderline for exactly one agent and 6 differing in floor/ceiling status, so ~40% of tasks have a different informative agent. A turn-based effort classifier (turns>=30) silently misclassified all Codex tasks as trivial because Codex emits exactly 1 turn.completed event per session, wrongly dropping 8 high-effort tasks until reclassification on tool calls. Monte Carlo simulation shows MDE at n=17 with 3 repeats catches even a 30pp effect only 57% of the time, detecting 10pp at 80% power needs ~120-200 tasks, and raising repeats from 3 to 10 lifts power only 13% to 58% for 15pp. See [[wiki/03-0-1-3-2-3-1-0-1-3|Per-Task Pass Rates and Equivalence]].

### Q7. Why does the failure-mode triage conclude the null reflects skill, not missing knowledge?

> [!tip]- Answer
> Near-miss failures (1-4 failing gold tests) — the tasks most likely to flip with one more fact — fail on engineering precision and pattern choice rather than a knowable-fact gap. Task 907 (firebase) needed proactive auth-token refresh but the agent built reactive retry; task 510 built a whole union-expansion pass with a correctness bug; task 554 knew the V3 rule from code but miswired the V2-argument check; task 593 required deep type-system reasoning. None of these isolates a gap an AGENTS.md could fill, so the failures gate on implementation skill, not missing repository-private knowledge. See [[wiki/04-5-discussion-907-firebase-0-3|Why the Null Holds]].

### Q8. What does the 36-cell manipulation-validity probe show about the inert-manipulation objection?

> [!tip]- Answer
> The probe re-ran the two convention-closest near-misses (opshin 554, firebase 907) under all three strategies with 3 repeats on both agents (36 cells) to test whether the real, unmodified AGENTS.md can flip a near-miss to a pass. No helpful flip occurs anywhere: Codex fails 18/18 regardless of strategy, task 907's NONE near-miss of 109 pass / 1 fail never crosses, and task 554 is Claude-floored. On the one task with cross-agent range (907), Claude passes 2/3 under NONE, 1/3 under ALWAYS ON, and 0/3 under SELECTIVE — a clearly non-positive trend at n=3 repeats with no general downward effect claimed. See [[wiki/05-the-triage-motivates-an-obvious-objection|Inert-Manipulation Objection and Probe]].

### Q9. What reproduction artifacts does the paper release, and what do the Appendix B full-suite counts show?

> [!tip]- Answer
> The authors release the harness, injection-strategy implementations, safety layer, task specs, analysis code, the 291-run dataset (288 evaluated cells), the 36-cell probe databases (experiment full.db, probe codex.db, probe claude.db), and results summary.csv at the stated GitHub repository, with raw transcripts on request. Appendix B reports blind full-suite pytest counts (NONE vs. mean-context): task 595 at 2.50/0.75, 605 at 1.20/1.25, 610 at 2.50/0.67, and 616 at 9.33/6.25. Three of four tasks run fewer full-suite invocations under context while task 605 runs counter to the trend. See [[wiki/06-noah-shinn-federico-cassano-edward-berman|References and Reproduction Details]].

### Q10. Your team maintains generic AGENTS.md style guides and asks whether to expand them or redirect effort — what should you recommend?

> [!tip]- Answer
> Recommend against expanding generic style-guide context as a correctness lever: within this scope (3 Python repositories, naturalistic style-guide context, injection channel rather than content) no correctness benefit was detected, bounded to <10-15pp, and effort may pay off less than task decomposition, tooling, or example-driven prompting. Keep or adopt SELECTIVE-style on-demand retrieval where expensive-suite warnings exist, since it measurably reduces wasted full-suite test runs and can earn its place on cost and latency grounds. Treat purpose-built task-specific context, other languages, and larger repositories as open questions, since the study cannot rule out benefits there. See [[wiki/05-the-triage-motivates-an-obvious-objection|Inert-Manipulation Objection and Probe]].
