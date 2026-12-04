> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: An Empirical Study of Agent Skills' Downstream Utility
## Claims vs. evidence
- Utility is defined as pass-rate change versus No-Skill on the same tasks
  under the same model–harness configuration (Eq. 1–2), tested on 87
  SkillsBench tasks across nine configurations (3 LLMs × 3 harnesses).
- Same Skills improve overall pass rates everywhere (+4.60 to +19.54pp,
  e.g. GPT + OpenCode 24.14% to 43.68%), yet help some configurations
  and hurt others on 32/87 tasks (36.78%), so sign does not transfer.
- Execution-burden claim is grounded in trajectories: on exam-block-sequencing
  DeepSeek + Codex passes 3/3 No-Skill runs but times out 3/3 with Skills
  debugging integer programming, while GPT under the same harness
  switches to an allowed heuristic and delivers.
- Relevance-overlooks-utility claim holds in-sample: in 16/69 groups (23.19%)
  M1 loses to a lower-ranked candidate, and aggregated best ranks are
  never M1 (M3 for GPT + Codex, M4 for DeepSeek + OpenClaw, M2 for Qwen).
- Operation-support reranking raises first-choice pass rates by 4.35pp,
  4.35pp, and 5.80pp across the three selected configurations, reusing
  the same candidates and executions; under Qwen + OpenCode this turns
  a loss (14.49% vs 17.39%) into a gain (20.29%).
- Organization claim holds with Skill set fixed on 41 tasks: DAG beats Flat
  by 6.50, 11.38, 6.50pp; Stage Plan and DAG beat Sequence everywhere;
  jpg-ocr-stat goes 0/3 to 3/3 only under DAG via saved OCR text.
- The 17 practices across five stages are the weakest evidential link:
  induced from 10 initial groups (9 tasks, 210 trajectories) via
  Claude-opus-4.6 plus two-author review, and the paper notes controlled
  validation of individual requirements is still needed.
## Genuinely new vs. repackaged
- New: the model–harness configuration as the unit of utility, motivated
  by Skill-Use evidence that the same model behaves differently
  across harnesses.
- New: head-to-head execution of published alternatives with original
  instructions and resources, separating described support from
  support actually used via traces and final artifacts.
- New: atomic-operation Match score (Full 1 / Partial 0.5 / Absent 0 /
  Conflicting −1, Eq. 3) as an explicit reranker, and organization
  comparison holding content fixed (Flat vs Sequence vs Stage Plan vs DAG).
- Repackaged: progressive disclosure, retrieve-then-rerank, and
  dependency-graph coordination restate SkillRet, SkillRouter, SSL/SkVM,
  Graph-of-Skills, SkillDAG, GraSP, and AgentSkillOS.
- Repackaged: most authoring items (applicability bounds, env and access
  prerequisites, acceptance criteria, retry bounds) codify prior content
  studies and standard operational hygiene; measurement is the advance.
## Weaknesses and blind spots
- Only three runs per task-condition-configuration, so task pass rates
  have four possible values and stay sensitive to randomness.
- Reranking is in-sample: motivated on the current 23-task set and scored
  by reusing its executions; stability on independent tasks is untested.
- RQ3 subgroups are tiny: five- and six-Skill groups hold only 6 and
  5 tasks, so DAG-over-Stage-Plan extras (+3.03–12.12pp) may be composition.
- LLM circularity: Claude-opus-4.6 ranks M1–M5, extracts operations,
  and judges support labels; heuristic weights (1/0.5/0/−1) are unvalidated.
- Prompting confound: Skill conditions add content plus an explicit
  consult-and-use request, while No-Skill has neither.
- Narrow scope: English-only, complete, ≥100-download Skills from two
  August-2026 snapshots; 23 single-skill and 41 multi-skill subsets only.
- Outcome blindness: verifier pass/fail ignores partial completion,
  execution time, token use, and maintenance effort.
- Library scale untested: top-five candidates per task only; interference
  and selection in larger live libraries remain open.
## Applicability
- Use operation-coverage checks before promoting any Skill to first choice;
  topical similarity alone is shown to miss gaps the agent must fill.
- Replace bare use-order lists with stage objectives and artifact contracts
  when three or more Skills cooperate, especially at five-plus Skills.
- Adopt V3 revalidation triggers and C3 preserving justified acceptance
  criteria as mandatory review gates for every Skill revision.
**Relevance to my work**
- AI/ML engineering: add operation-support scoring to Skill review CI;
  record tasks and configurations with every reported gain;
  regression-test Skills whenever models or harnesses change.
- Agentic systems: track which guidance was read, used, skipped, or
  supplemented; retain intermediate artifacts; flag downstream checks
  invalidated by upstream edits.
- Elisity data platform: declare units, missing-value rules, auth, and
  environment prerequisites in every data Skill; check final deliverables,
  not just tool calls; pilot DAG-style handoffs for multi-step flows.
## What this changes
- No Skill ships with a global "+Xpp" claim; report deltas per
  model–harness configuration with run counts, tasks, and cost.
- Skill templates must force executable detail: invocation, arguments,
  formats, ordering, acceptance criteria, and recheck conditions.
- Multi-Skill prompts must name prerequisite artifacts and consumers
  so corrections propagate to the final deliverable.
- Selection pipelines gain a cheap intermediate step: rerank by required
  operations before expensive execution, then verify with traces.
## Verdict
- Careful, honestly scoped empirics whose two sharpest numbers still need
  out-of-sample and cost-aware replication before they guide budgets.
- Read the 17 practices as hypotheses with trace evidence, useful as
  review discipline rather than proven causal levers.
- Overall judgment: **trial**
