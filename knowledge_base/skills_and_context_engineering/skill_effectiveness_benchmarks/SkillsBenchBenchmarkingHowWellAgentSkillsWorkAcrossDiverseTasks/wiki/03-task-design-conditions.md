[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# SkillsBench Task Design and Evaluation Conditions
**In one sentence:** Each SkillsBench task is a containerized module with instruction, expert-curated skills, and withheld oracle/verifier scored by one deterministic pytest battery, evaluated under matched arms differing only in skill access (A: instruction only, B: curated bundle, C: self-authored skills) with efficacy measured as paired lifts Δcurated = rB − rA and Δself = rC − rA.
## Key points
- Each task ships with four components — containerized environment (Dockerfile), human-authored instruction, expert-curated skills bundle, and withheld oracle solution plus verifier tests/labels — scored by one deterministic pytest battery as fraction passed (rA, rB, rC ∈ [0, 1]).
- The three arms differ only in skill access: Condition A gets instruction alone, Condition B gets the curated skills bundle mounted for the agent to discover, and Condition C authors its own skill documents then solves with them.
- Curated skills are expert-authored and reusable, never named in the instruction, while the oracle solution and verifier tests/labels are withheld from the agent.
- The public evaluation aggregate retains 87 tasks across 8 domains, stratified by estimated human-specialist time without AI: 6 Core (<60 min), 53 Extended (1–4 h), 28 Extreme (>4 h), with per-domain counts from N = 5 to N = 16.
- The sourcing pipeline grew a 1,400-member contributor community, onboarded 200+ task authors, ingested 400 candidate submissions, applied four automated PR gates plus ≥30-minute maintainer review, and rejected tasks with no measurable separation between conditions as low-signal.
- The latest aggregate evaluates 18 configurations across four terminal-agent harnesses (OpenHands, Gemini CLI, Claude Code, Codex CLI) under matched no-skills vs. curated-skills conditions, with a third self-generated-skills condition on three dedicated-harness configurations.
- The primary metric is task-macro pass rate (per-task pass/fail averaged over a three-trial frame, then across the fixed 87-task inventory), complemented by normalized gain g = (pass_skill − pass_vanilla) / (1 − pass_vanilla), computed as paired differences at the (configuration, task) level.
- Skills give broad but non-uniform gains: every one of the 18 configurations improves (average +16.6 pp, spread +4.1 to +25.7 pp), while the highest absolute with-skills rates (OpenHands + GPT-5.5 at 67.3%, Codex + GPT-5.5 at 66.5%, Claude Code + Opus 4.7 at 61.2%) differ from the largest lifts (OpenHands + GLM 5.1 at +25.7 pp / 38.1% normalized gain, Gemini CLI + Gemini 3.1 Pro at +24.8 pp, OpenHands + DeepSeek V4 Pro at +23.2 pp).
---
## Task anatomy and conditions
**Covers:** Figure 3; Condition A / B / C definitions; skill efficacy formulas

Each task ships with a containerized environment, human-authored instruction, expert-curated skills bundle, and withheld oracle/verifier/labels.

| Arm | What the agent gets | Score |
|---|---|---|
| Condition A · no skills | Instruction only | rA = fraction passed |
| Condition B · curated skills | Skills bundle mounted, same tests and tolerance | rB = fraction passed |
| Condition C · self-generated | Authors its own skills, paired across arms | rC = fraction passed |

Skill efficacy:

- `Δcurated = rB − rA`
- `Δself = rC − rA`

> "The arms differ only in Skill access (A: instruction alone; B: curated bundle mounted for the agent to discover; C: the agent authors its own skill documents, then solves with them); one deterministic pytest battery scores every arm as the fraction of checks passed, rA, rB, rC ∈ [0, 1]."

Given to agent: container (Dockerfile), instruction, input data and output sink. Curated skills bundle: expert-authored, reusable, never named in instruction. Withheld: oracle solution, verifier tests and labels. Each skill folder uses the standard layout: a required `SKILL.md` plus optional scripts, references, and assets, following the Agent Skills format.

## Sourcing and filtering
**Covers:** Contributor pipeline; four automated gates; 87-task aggregate

- 1,400-member contributor community; 200+ task authors onboarded through scoping interviews; 400 candidate submissions ingested from public PR history.
- Every PR clears four automated gates before human review: structural integrity, oracle execution, instruction provenance (AI-text detector plus human label, yielding a 100% human-authored release set), and skill-to-solution leakage (rejecting task-specific filenames, paths, magic numbers, verbatim oracle commands, or expected outputs).
- PRs that pass receive at least one 30-minute maintainer review; tasks with no measurable separation between conditions are rejected as low-signal.
- Current public evaluation aggregate retains 87 tasks; per-gate rejection counts and the full rubric are in Appendix M.

## Composition: domains and difficulty
**Covers:** Figure 4; 87 tasks across 8 domains; Core / Extended / Extreme

| Domain | Tasks |
|---|---|
| Software Engineering | 16 |
| Industrial & Physical Systems | 14 |
| Natural Science | 14 |
| Office & White Collar | 14 |
| Finance & Economics | 9 |
| Mathematics & OR | 8 |
| Cybersecurity | 7 |
| Media & Content Production | 5 |

| Difficulty | Estimated human-specialist time without AI | Tasks |
|---|---|---|
| Core | <60 min | 6 |
| Extended | 1–4 h | 53 |
| Extreme | >4 h | 28 |

> "SKILLSBENCH spans 8 domains (87 tasks total), weighted toward production workflows rather than classroom problem sets."

Per-domain counts range from N = 5 to N = 16; domain definitions and per-task mapping appear in Table 19.

## Experiment: models, harness, and protocol
**Covers:** Section 4; 18 configurations; BenchFlow protocol; metrics

Models, harnesses, and conditions:

- 18 configurations across four terminal-agent harnesses: OpenHands, Gemini CLI, Claude Code, and Codex CLI.
- Each task runs under two matched conditions: no skills (task instruction only) and curated skills (the task's full environment/skills/ directory).
- A third self-generated skills condition — the agent first authors skill packs with Anthropic's skill-creator, then solves with only those packs — is evaluated on the three dedicated-harness configurations and reported separately (Appendix D.6).

Evaluation harness and protocol (BenchFlow):

- Instantiated on BenchFlow, an open-source multi-turn agent benchmarking framework with uniform skill injection, sandboxing, and trajectory logging.
- For each (configuration, task, condition) triple, BenchFlow builds a fresh pinned container, hands the agent the task instruction (and skills under the relevant condition), and runs until final submission; the deterministic test-script verifier then emits a pass/fail result.
- Unscored, stale, or rate-limited trajectories are treated as incomplete coverage for rerun/audit; timeout rows are used only when healthy pass/fail replacements are unavailable and then scored as failures.
- Latest aggregate targets three selected public trials per (configuration, task, condition) cell against the fixed 87 × 3 frame.

Metrics:

- Primary metric is task-macro pass rate: per-task pass/fail outcomes averaged over the three-trial frame, then across the fixed 87-task inventory.
- Normalized gain: `g = (pass_skill − pass_vanilla) / (1 − pass_vanilla)` — the fraction of remaining headroom skills close.
- Because every condition runs on the same task in the same container, deltas are paired differences at the (configuration, task) level, not unpaired-pool differences; for rows summarizing multiple configurations, g is computed separately per configuration at full precision and macro-averaged, so mean g can differ slightly from recomputing g from mean pass rates.

## Results: skills efficacy across model–harness combinations
**Covers:** Section 5.1, Main Results; Finding 1; Finding 2

Finding 1: Skills provide broad but non-uniform gains.

> "Every one of the 18 model–harness configurations improves with curated Skills. The average gain is +16.6 pp, but the spread is large (+4.1 to +25.7 pp)."

Most configurations see double-digit gains, while OpenHands + Gemini 3.1 Flash Lite is nearly flat (+4.1 pp). Skill efficacy is therefore an empirical property of a specific agent stack rather than a universal constant.

Finding 2: The strongest absolute systems are not always the largest beneficiaries.

| Highest with-skills pass rates | Largest lifts |
|---|---|
| OpenHands + GPT-5.5 (67.3%) | OpenHands + GLM 5.1 (+25.7 pp; 38.1% normalized gain) |
| Codex + GPT-5.5 (66.5%) | Gemini CLI + Gemini 3.1 Pro (+24.8 pp) |
| Claude Code + Opus 4.7 (61.2%) | OpenHands + DeepSeek V4 Pro (+23.2 pp) |

Conversely, OpenHands + Gemini 3.5 Flash starts from a strong no-skills baseline (41.1%) but gains only +7.1 pp, showing that high base capability does not imply high skill leverage.

**Covers:** chunk 03-3-skillsbench-task-condition-a.md (Figures 3–4; Sections 3–5.1.1, Table 2 ordering reference)
