> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: Raven: The Harness of Harnesses for Composable Agentic Intelligence

Basis: the digest and wiki pages only. Not checked against the source paper or any outside material.

## Claims vs. evidence

- **Claim: orchestration planning beats the strongest baselines.** Exact Match is 0.711 vs 0.607 on Qwen3.8-27B and 0.867 vs 0.762 on DeepSeek-V4-Flash, on MAOB (140 tasks). Raven wins all four metrics under both backbones.
  - Weak spot: MAOB is new, built by the authors, and only two baselines are compared (Claude Code, Hermes Agent).
  - Reference graphs are small (2.72 nodes and 1.84 edges on average), and 98 of 140 tasks are serial.
  - Planning is measured alone: no worker is ever dispatched. This shows the Host can draw a graph, not that the graph yields better outcomes.
  - The reference graph is authored by Claude Opus 5, so "correct" means "matches one model's decomposition".
- **Claim: Raven-Research is best on three backbones.** Gains are +6.6, +3.3 and +7.6 points, with McNemar p < 0.02 in five of six comparisons.
  - The appendix concedes the comparison is observational: turn limits, time limits and context policies differ.
  - Costs are not on a common basis (list price for some systems, measured for others, a converted rate for one).
  - The questions were used while developing the research flow, and benchmark copies were not blocked. The paper admits BrowseComp and HLE scores may be overestimated.
  - Each system answered each question once, so there is no run-to-run variance.
- **Claim: coding gains.** SWE-bench Pro is 54.4 vs 52.4 (+2.0 pp, 15 tasks of 731). SWE-bench Verified gains are 3 and 6 tasks of 500. These are small and probably inside run-to-run noise. The larger SWE-Refactor gain (+9.5) comes from only 20 stack migrations.
- **Claim: Raven-Oncall is better and cheaper.** 14 of 17 tasks solved vs 11, at $5.10 vs $13.60 per case. This is one difference of 3 tasks on 17 tasks, graded manually against hidden rubrics. There is no significance test.
- **Claim: skills help.** The SkillCorpus gains are small but statistically supported (z = 3.1 to 4.0). The cleanest evidence is the ablation: an off-the-shelf retriever or a raw crawl gives far less than the curated catalog with the tuned retriever.
- **Claim: harness self-evolution works.** Held-out Pass@1 rises on all 7 benchmarks (+5.1 to +15.4) with a frozen Qwen3.6-27B. This is the most convincing result. Even so, the paper says the archive guarantee covers training only, with no family-wise significance for repeated adaptive screening.
- **Claim: theory proves composition widens coverage.** The result is a conditional bound. Success is at least 1 minus the sum of per-step errors, assuming the per-step error rates hold on the actual inputs.
  - The paper itself says "measured average success rates alone do not establish the conditional reliability premises", so nothing in the evaluation checks the theorem's hypotheses.
  - Group memory is disabled by default and not evaluated, yet it is a large part of the design.

## Genuinely new vs. repackaged

**New or at least distinctive:**
- Typed pre/post/transfer contracts with a Hoare-style compatibility definition for agent DAGs. Costs are charged once, and the bound is proved without an independence assumption.
- An explicit statement that a DAG or disjoint file names alone do not guarantee safe parallelism. This needs a certified serial linearization.
- Five-group admission checks before any worker starts, so a bad graph never causes a partial run.
- The Host handling judge failures with continue / abandon / replan. Also the rule that the memory layer never answers approval requests (push, delete, pay).
- The Gene Bank: one elite harness per (edit category, failure diagnosis) cell, with screening gates. This is a quality-diversity archive applied to harnesses.
- Treating third-party agents (Claude Code, Codex) as nodes through adapters.

**Largely repackaged:**
- Orchestrator plus workers, DAG planning, LLM-as-judge completion check, and artifacts passed by file are all standard.
- EverOS (episodes, facts, scenes, RRF hybrid retrieval, fenced "untrusted" recall) follows known memory systems (MemGPT, A-MEM, Zep).
- Skill Forge follows SkillsBench-style catalogs, with RRF fusion and an LLM gate.
- HarnessBank-style evolution is an external system the paper builds on.
- The "harness of harnesses" label is branding for a meta-orchestrator.

## Weaknesses and blind spots

- **Theory is vacuous in practice.** The bound 1 − Σε is useful only if you can measure each ε on real, correlated inputs. No experiment estimates ε, so the headline "new capability" corollary is demonstrated only by a two-bit parity toy.
- **The judge is not ground truth.** The paper says a judge verdict does not certify correctness, and if the judge fails or times out a normally returned call counts as accomplished. That is fail-open, which undercuts the reliability story.
- **Self-built benchmark.** MAOB, the oncall suites and the PresentBench / DataAgentBench setups were run by the authors with tuned prompts (DataAgentBench is not yet submitted to the maintainers). Baselines are less tuned by construction.
- **Moving parts, no cost accounting for overhead.** Host, judge, memory extraction, skill gate, rewriter and evolver all spend tokens. Evolution utility carries no cost penalty. Per-task cost is shown for some tasks only.
- **Single-run results.** Few seeds, small N on several suites, and gains that sometimes fall below 1 task.
- **Security surface is large.** A shared 96k-skill catalog is injected into agents. Memory is "untrusted but fenced", skill injection is not sandboxed, and the layer neither expires records nor reviews workers' native writes. The paper handles this with conventions, not measurements.
- **Retrieval defaults look arbitrary.** Example: an adapter-assigned score of 1.0 for the profile, which the paper calls "a placement convention".
- **Unfalsified claims.** There is no ablation of the Host vs a single strong agent given the same total budget. The paper says orchestration is not computationally more powerful than a single simulating program, so the gain is empirical and unproven.
- **Dated and unusual model names** (GPT-5.6 Luna, Opus 5, Qwen3.8) mean results can't be re-run from this text alone.

## Applicability

- Useful when tasks cross domains (research, then code, then a deck) and you already have several specialist agents.
- Less useful for a single well-defined workflow, where a plain pipeline with checks is cheaper and easier to debug.
- The reusable parts are separable: admission checks, artifact ledger, evolve-then-gate harness edits, curated skills.
- The full stack (EverOS, Skill Forge, Gene Bank, Host) is heavy to operate.

**Relevance to my work**

- **AI/ML engineering**
  - Copy the evaluation hygiene: paired tests with the task, not the attempt, as the unit; frozen model during harness search; held-out tasks never used in search.
  - Treat the "LLM judge accepts" signal as weak and keep it separate from ground-truth metrics.
  - Skill / prompt catalog quality matters more than size (curated 22.6% vs off-the-shelf 13.8% Pass@1).
- **Agentic systems**
  - Add pre-dispatch admission checks (format, graph, capability, status, environment) to any multi-agent runner.
  - Pass handoffs as recorded artifacts, not chat text.
  - Make failure handling explicit: continue / abandon / replan with a deadline.
  - Never let memory auto-approve destructive actions.
  - Be cautious about parallel nodes without a serialization argument.
- **Elisity data platform**
  - A graph of specialist agents fits multi-step data work: query the data lake (Athena), analyze, then report. Typed contracts on each handoff (schema, row count, time window) would catch silent errors early.
  - The Oncall pattern (persistent campaign, sleep without model calls, a report gate that rejects claims without a baseline or contradicted by recorded state) maps to investigation and monitoring jobs.
  - Network-security data raises the stakes of skill and memory injection, so apply the untrusted-data fencing and approval rules strictly.

## What this changes

- It makes me more explicit about separating planning quality from execution quality when I evaluate an orchestrator.
- It supports gating any self-modifying prompt / harness change behind validity, activation and paired-gain checks.
- It lowers my trust in headline benchmark gains of 1–3 points on a few hundred tasks from a single run.
- It suggests building a small contract layer (preconditions, output checks, handoff checks) before adding more agents.
- I would not adopt the memory and group-memory stack on this evidence, since the latter is explicitly unevaluated.

## Verdict

Raven is a well-engineered and unusually candid system paper. Its best evidence is held-out harness evolution and curated skill retrieval. The orchestration and theory claims are plausible but weakly tested, on self-built benchmarks, with single runs and several small-sample comparisons. Borrow the ideas (admission checks, contracts at handoffs, gated harness evolution, curated skills) and do not adopt the whole stack.

Trial selected components only; watch the full system until independent replication. **trial**
