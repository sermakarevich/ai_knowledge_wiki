[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Repositories and Method: Two-Agent Ablation of Context-File Injection
**In one sentence:** The study ablates three context-injection strategies (NONE, ALWAYS ON, SELECTIVE) across 15 shared + 2 Codex-only tasks on real repositories with gold-test evaluation over 288 evaluated runs on two frontier agents, finding no measurable correctness effect bounded to ≤10–15pp.
## Key points
- Design is a within-task paired ablation: each task run under all 3 strategies × 3 repeats on 2 agents, totaling 291 completed runs with 288 evaluated cells after excluding 3 Claude runs that failed gold-test evaluation.
- Repositories are 3 survivors (pdm with 477-word file, firebase-admin-python with 1236-word file rated "Excellent", opshin with 248-word file) selected from ~40 surveyed on 4 criteria including exactly one root AGENTS.md and Python-only.
- Tasks are mined from merged PRs (description = prompt, base commit = start state, PR test files = gold evaluation), yielding 12 initial tasks plus 4 borderline tasks from a Codex screening sweep over 84 candidates, for 17 Codex tasks and 15 Claude tasks.
- Injection strategies differ only in delivery channel: NONE removes AGENTS.md with no context, ALWAYS ON injects the full file every turn, SELECTIVE places topic-organized wiki files read on demand via a system-prompt hint.
- SELECTIVE corpus is content-matched to AGENTS.md for only one repository (opshin: single overview.md equal to the 256-word file) but is a broader auto-generated wiki roughly 10× (pdm) and 18× (firebase) the AGENTS.md word count, so it varies both channel and corpus.
- Agents are Claude Code (claude-sonnet-4-6) and Codex CLI (gpt-5.5) sharing the same workspace, prompt, and pipeline, with asymmetric injection (system prompt vs. user-prompt prepend) noted as a confound.
- Correctness shows no strategy effect: Claude pairwise differences ≤2.3pp and Codex largest difference 5.9pp (NONE vs. SELECTIVE), with omnibus permutation p=1.00 (Claude) and p=0.66 (Codex).
---
## Introduction and contributions
**Covers:** §1 Introduction + contributions list (§3.3 caveat pointer, §§4.1–4.3 previews)

Repository context files — AGENTS.md, CLAUDE.md, and similar project-level guides — are described as "ubiquitous infrastructure," auto-loaded by platforms like Claude Code, with practitioners investing effort in "coding conventions, architectural constraints, and workflow guidance."

Prior evidence is contradictory:

- Lulla et al. (2026) report AGENTS.md files "improve agent efficiency (lower wall-clock runtime and fewer output tokens)."
- Gloaguen et al. (2026) "find no significant effect on task completion when context files are present versus absent."

Contributions as stated:

> 1. A controlled, two-agent ablation (288 evaluated runs: 15 Claude tasks + 17 Codex tasks, each × 3 strategies × 3 repeats) with SWE-bench-style gold-test evaluation on real repositories, yielding a bounded null: the correctness effect is ≤10pp (Claude) / ≤15pp (Codex).
> 2. A failure-mode triage and manipulation probe demonstrating that real tasks fail on implementation skill, not missing repository knowledge — and that the real AGENTS.md cannot convert a near-miss failure to a pass on either agent.
> 3. Evidence that borderline task difficulty is agent-specific: the same task may be trivially solvable for one agent yet challenging for another, explaining why single-agent studies reach contradictory conclusions.

Preview claims in chunk: "Context strategy does not measurably move correctness on either agent (bounded to ≤10–15pp via equivalence testing)"; agents fail "on implementation skill — feature design, pattern selection, exact wiring — not missing repository knowledge"; "a manipulation probe confirms the real AGENTS.md never converts a near-miss to a pass"; "borderline task difficulty is agent-specific (Spearman ρ=0.75)."

## Related work
**Covers:** §2 Related Work

- Coding agents and benchmarks: "SWE-bench (Jimenez et al., 2024) established the issue-to-PR evaluation paradigm," and "harness design (tool ordering, context budgets, retry logic) materially affects performance independent of the underlying model" (Yang et al., 2024); this work studies "persistent repository context rather than harness mechanics."
- Context and memory: ranges "from operating-system-style memory management (Packer et al., 2023) to session-accumulated skill libraries (Wang et al., 2023)," plus "loops that interleave reasoning, acting, and self-reflection (Yao et al., 2023; Shinn et al., 2023)"; long-context arrangement matters because models "often underus[e] material placed mid-context (Liu et al., 2024a) — directly relevant to whether an always-on AGENTS.md in the system prompt is actually attended to."
- Positioning vs. Lulla et al. (2026) and Gloaguen et al. (2026): Lulla studies "Codex-family agents, measuring wall-clock time and token usage" with "efficiency improvements but do[es] not control for injection strategy"; Gloaguen runs "a larger naturalistic study with Claude-family agents and find[s] no significant effect on correctness"; neither "isolates injection strategy as an independent variable, nor do they test across agent families."
- Repository-level context / RAG: "Retrieval-augmented generation (RAG) (Lewis et al., 2020)" retrieves "relevant files, functions, or documentation before generation"; REPO CODER (Zhang et al., 2023), CROSS CODE EVAL (Ding et al., 2023), and REPO BENCH (Liu et al., 2024b) target "cross-file and repository-scale context"; SWE-bench Verified (OpenAI, 2024) "refines the benchmark with human-validated instances." Distinction: these "focus on what context to retrieve from the codebase at query time, whereas AGENTS.md files represent a static, author-curated context layer orthogonal to retrieval."
- Equivalence testing: "Traditional null-hypothesis testing cannot confirm the absence of an effect (Schuirmann, 1987)"; "Two one-sided tests (TOST) provide bounded equivalence claims, but remain rare in agent evaluation"; the study adopts "TOST alongside permutation tests and power analysis," following "empirical software engineering methodology (Wohlin et al., 2012)."

## Method overview and design
**Covers:** §3–§3.1 Overview

Independent variable has three levels (NONE, ALWAYS ON, SELECTIVE); dependent variables are "binary correctness (gold tests pass/fail) and continuous efficiency metrics (tool calls, wall-clock time, output tokens, cache usage)."

Design: "Each task is run under all three strategies with 3 independent repeats, on two agents, yielding a within-task paired design."

Run counts:

| Count | Value in chunk |
|---|---|
| Completed agent runs | 291 |
| Excluded (Claude crash/timeout, no valid gold-test evaluation) | 3 |
| Evaluated cells for correctness | 288 |
| Efficiency metrics | use all completed runs, so per-cell n varies slightly |

> "Figure 1 illustrates the three injection strategies."

## Task selection and evaluation (Tier-C)
**Covers:** §3.2 Task Selection and Evaluation

Repositories surveyed: "~40 repositories drawn from three sources: our own manual scan, and the repository sets of Lulla et al. (2026) and Gloaguen et al. (2026)."

Excluded "SWE-bench repositories (none maintain AGENTS.md files)" and filtered on four criteria:

> (1) exactly one root AGENTS.md with no competing instruction stack; (2) file quality rated Good or Excellent on a structured rubric (coverage of build/test/style conventions, architectural guidance, specificity); (3) feasible pilot setup (no oversized monorepos); (4) Python-only, to avoid confounding context effects with build-system or language differences.

Survivors:

| Repository | Domain | Context-file size / rating |
|---|---|---|
| pdm | package manager | 477-word context file |
| firebase-admin-python | cloud SDK | 1236-word file rated "Excellent" |
| opshin | domain-specific compiler | 248-word file |

Range stated as "distinct domains (tooling, cloud infrastructure, compilers) and AGENTS.md quality levels (248–1236 words)"; narrowed from six survivors to three "for budget feasibility."

Task mining via GitHub API: "the PR description becomes the agent prompt, the base commit the starting state, and the PR's own test files the gold evaluation." Kept PRs that "(1) add or modify test files (required for gold-test scoring; without tests one falls back to fuzzy diff-overlap, which inflates apparent variance), (2) are non-trivial (multiple files or >50 LOC), and (3) need no external credentials or services (for the egress-locked pod)."

Staged counts: "initial batch of 12 tasks (4 per repository, spanning medium and complex difficulty)"; then "a Codex screening sweep over 84 candidate tasks (3 strategies × 1 repeat) to locate the borderline band (0<pass<1), adding 4 borderline tasks"; screening "also surfaced a portability bug in our effort classifier (§4.4)."

Final set: "17 tasks for Codex and 15 for Claude; two high-effort tasks are Codex-only, dropped from the Claude arm under an Anthropic budget cap." Because "the borderline band was calibrated on Codex, the screened tasks need not be borderline for Claude — an instance of the agent-specific difficulty we analyze in §4.3."

Evaluation (Tier-C): "After the agent completes, we extract test files from the gold PR diff, apply them onto the agent's workspace, and run them against the agent's code. The task passes if and only if all gold tests pass." This "follows the SWE-bench evaluation protocol: the agent never sees the test files; they serve as an oracle."

Safety and isolation: "All runs execute on an egress-locked pod with GitHub DNS blackholed. Git remotes are scrubbed, credentials are stripped, and git push/commit commands are denied via PATH shims. Future commit history is pruned so the agent cannot read gold solutions from git log."

## Independent variable: injection strategy
**Covers:** §3.3 Independent Variable: Injection Strategy (incl. caveat)

| Strategy | File in workspace | In system prompt | Retrievable wiki files |
|---|---|---|---|
| NONE | — | — | — |
| ALWAYS ON | — | full AGENTS.md | — |
| SELECTIVE | — | retrieval hint | wiki/*.md |

Definitions verbatim in substance:

- NONE: "The AGENTS.md file is removed from the workspace. No repository context is provided in the system prompt or accessible to the agent. The agent works from the codebase alone."
- ALWAYS ON: "The full AGENTS.md content is injected into the system prompt every turn," preceded by a framing sentence ("The following is the repository's AGENTS.md guide..."). "The file is removed from the workspace to prevent double-reading."
- SELECTIVE: "Topic-organized wiki files (e.g., wiki/architecture.md, wiki/error-handling.md) are placed in the workspace, and a system-prompt hint tells the agent to consult wiki/*.md; the agent retrieves relevant files on demand via its Read tool."

Corpus caveat (explicit confound):

> "Caveat on the SELECTIVE corpus. The wiki is content-matched to the AGENTS.md for only one repository (opshin: a single overview.md equal to the 256-word file). For pdm and firebase the wiki is a broader, auto-generated repository wiki — roughly 10× and 18× the words of the AGENTS.md, respectively — so for those repositories SELECTIVE varies both the delivery channel and the context corpus."

Interpretation given: "We treat this as a known confound: it means SELECTIVE is best read as 'on-demand retrieval from a repository wiki' rather than a pure re-packaging of the AGENTS.md." Direction of bias: "Notably, the larger corpus only strengthens the correctness null — it gave the agent strictly more material and still did not raise pass-rates (§4.1)."

Common control: "In all conditions, the AGENTS.md file itself is removed from the workspace, so each strategy delivers only what it explicitly provides. The within-strategy contrasts are clean; the corpus caveat above qualifies the SELECTIVE arm and is revisited in the Limitations."

## Agents
**Covers:** §3.4 Agents

> "We run two frontier coding agents from different providers:"

- Claude Code (claude-sonnet-4-6, Anthropic): "Multi-turn, tool-use agent invoked via claude --print --bare --output-format stream-json. Context injected via --append-system-prompt. Cost-capped at $6/run."
- Codex CLI (gpt-5.5, OpenAI, ChatGPT-plan auth): "Single-session agent invoked via codex exec --json. Context injected by prepending to the user prompt (Codex lacks a system-prompt flag). Turn-capped at 120 via watchdog."

> "Both agents use the same workspace, task prompt, and evaluation pipeline. The injection-channel asymmetry (system prompt vs. user-turn prepend) is a noted confound (see Limitations)."

## Efficiency metrics
**Covers:** §3.5 Efficiency Metrics

- Portable (comparable across agents): "tool calls, wall-clock duration, output tokens."
- Agent-specific: "cache-read tokens, cache-creation tokens (Claude only; Codex folds cached input into input tokens with no separate accounting)."
- Excluded: "Turns are excluded as a cross-agent metric: Codex emits exactly 1 turn.completed event per session regardless of work performed (a classifier artifact we discovered during screening; §4.4)."

## Statistical analysis
**Covers:** §3.6 Statistical Analysis

Unit of analysis: "The unit of analysis is the task (not the repeat). For each (task, strategy) pair, the 3 repeats are averaged to yield one value per task per strategy."

Methods:

- Omnibus permutation test: "strategy labels permuted within-task (10,000–20,000 iterations); test statistic = variance of marginal strategy pass-rates."
- Paired Wilcoxon signed-rank tests with Holm-Bonferroni correction for efficiency metrics ("family of 12 tests across 3 pairs × 4 metrics").
- TOST equivalence: "task-clustered bootstrap (10k) on paired strategy differences; equivalence declared if 95% CI falls within ±δ."
- Monte Carlo power: "simulate binary outcomes under varying true ∆ and ntasks to determine minimum detectable effect (MDE) and sample size for 80% power."

## Correctness result: no strategy effect
**Covers:** §4 Results through §4.1 Correctness (Table 1 + Figure 2 description)

Table 1 as given — "Pass-rate by strategy and agent. Omnibus permutation p-values test whether strategy explains correctness beyond task difficulty.":

| Strategy | Claude (15 tasks) | Codex (17 tasks) |
|---|---|---|
| NONE | 53.3% (24/45) | 58.8% (30/51) |
| ALWAYS ON | 55.6% (25/45) | 56.9% (29/51) |
| SELECTIVE | 55.6% (25/45) | 52.9% (27/51) |
| Omnibus p | 1.000 | 0.66 |

Findings stated: "Neither agent shows a statistically significant strategy effect."

- Claude: "all pairwise strategy differences are ≤2.3pp."
- Codex: "the largest difference is 5.9pp (NONE vs. SELECTIVE), driven by per-task noise at n=3 repeats."
- Omnibus: "no detectable strategy effect (p=1.00 Claude; p=0.66 Codex)," with the warning that "this test is intrinsically low-power here: the floor/ceiling structure (§4.3) leaves little marginal-pass-rate variance to permute, so the p=1.00 is close to mechanical and the substantive null is carried by the dynamic-range (borderline) subset analyzed below, not by the omnibus alone."

Task-level pattern (Figure 2): "for almost every task the three strategy markers coincide at a pass-rate of 0 or 1 (the floor/ceiling structure of §4.3), and the few tasks where the markers separate are precisely the agent-specific borderline tasks — different tasks for each agent."

Robustness note: "The null holds with dynamic range. A potential objection is that the null reflects floor/ceiling effects (tasks too easy or too hard for context to [matter]...)" [chunk truncates here].

Figure task lists visible in chunk (per-agent panels for Claude Code sonnet-4-6 and Codex gpt-5.5) include identifiers such as pdm#3781, pdm#3769, opshin#616, firebase#940, firebase#939, firebase#932, opshin#595, firebase#906, pdm#3790, pdm#3797, opshin#610, opshin#605, opshin#598, firebase#926, firebase#920 for Claude; and pdm#3781, opshin#616, opshin#614, opshin#609, opshin#595, firebase#940, firebase#939, pdm#3769, firebase#926, firebase#906, opshin#598, firebase#932, pdm#3797, pdm#3790, opshin#610, opshin#605, opshin#598, firebase#920 for Codex — ordering/values beyond the labels are not legible in this chunk.

**Covers:** arXiv:2607.27250v1 [cs.SE] 28 Jul 2026 chunk "repositories" (§1–§4.1, lines 1–248: framing, related work, method §§3.1–3.6, correctness Table 1 and Figure 2 task lists).
