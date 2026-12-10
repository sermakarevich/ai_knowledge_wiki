> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Trigger-Condition Clause
**In one sentence:** Gate 2 validates a compressed skill by running five diverse tasks under no-skill, original-skill, and compressed-skill conditions with hybrid deterministic/LLM-judge scoring and a retention metric, repairing failures through a bounded promote-to-core feedback loop, as illustrated by the marketing-strategy-pmm example.
## Key points
- Gate 2 generates five diverse evaluation tasks per skill, mixing "core-only" tasks answerable from the compressed core alone and "needs-reference" tasks requiring at least one reference module.
- Each task runs under three conditions: Condition D (no skill content, lower bound), Condition A (original body plus all references, baseline), and Condition C (compressed core with references accessible via read_file).
- Under Condition C the agent autonomously decides which references to load from when/topics annotations using a natively supported read_file tool, up to six tool calls per task.
- Scoring is hybrid: 52.3% of evaluations are code-execution tasks verified by assertion-based test scripts, and 47.7% are rubric tasks scored by an LLM judge against criteria derived from the original body.
- Compression uses DeepSeek-V3 while evaluation uses Qwen3.5, and the LLM judge is validated against the deterministic verifier on 1,646 overlapping tasks with Cohen's κ=0.939.
- A skill passes Gate 2 only if Retention(t) = 1.0 for all tasks, where Retention defaults to 1.0 when the original skill already fails and 19.8% of skills are excluded "ceiling" cases with D=A=C=1.0.
- The feedback loop promotes failed non-core items to core_rule in original uncompressed form, re-runs Gate 1 structural check without re-running it after promotion and re-runs Gate 2 on the expanded core, capped at two iterations but formally guaranteed to terminate in at most |I| − |Icore| steps.
---
## Gate 2: Task-Based Evaluation
**Covers:** Gate 2 task design, execution conditions, and scoring (chunk lines 9–56)

Gate 2 "evaluates functional quality by testing whether an LLM agent can still complete real tasks using the compressed skill." Each task includes "a rubric of required criteria derived from the original body."

Execution conditions (verbatim):

- "Condition D (lower bound): no skill content."
- "Condition A (baseline): original body s.b and all references s.R."
- "Condition C (compressed): core body b*, with references R* accessible via read_file."

| Aspect | Detail from chunk |
|---|---|
| Tasks per skill | 5, mixing "core-only" and "needs-reference" |
| Reference loading | Agent decides via when/topics annotations, max six tool calls per task |
| Code-execution tasks | 52.3% of all Gate 2 evaluations, verified by assertion-based test scripts "analogous to pytest" |
| Rubric tasks | 47.7%, scored by LLM judge against rubric criteria |
| Compression model | DeepSeek-V3 |
| Evaluation model | Qwen3.5 [11] |
| Judge validation | 1,646 overlapping tasks, Cohen's κ=0.939 |

Retention metric (Eq. 4, verbatim structure):

> Retention(t) = 1.0 if scoreA(t) = 0, else min(scoreC(t) / scoreA(t), 1.0)

The chunk states: "When scoreA = 0 (the original skill already fails), retention defaults to 1.0 since there is no baseline to degrade." Also: "19.8% of skills are 'ceiling' cases where D=A=C=1.0 (the task is too easy for all conditions); these are excluded in our non-ceiling analysis." Pass criterion: "A skill passes Gate 2 if Retention(t) = 1.0 for all tasks t."

The opening fragment's trigger-condition clause reads (garbled): "clause describing the trigger condition (e.g., 'you need to reference modules'". No further trigger-condition examples are present in this chunk.

## Feedback loop
**Covers:** Self-correcting promotion loop and termination guarantee (chunk lines 4–21, 57–66)

If Gate 2 reveals tasks where scoreC < scoreA, "the system analyzes the failed rubric criteria and identifies which non-core items (examples, background, or templates) are needed to satisfy them." These items "are promoted to core rules: their classification is changed to core_rule and they are included in the always-loaded module."

Key mechanisms (verbatim/paraphrased without invention):

- "Promoted items are appended to the core in their original form without further compression, preserving the content that Gate 2 identified as necessary; only the non-promoted core items retain their compressed form."
- "Gate 1 is not re-run after promotion because the core set only grows (Icore(i) ⊆ Icore(i+1)), so the faithfulness property (Eq. 3) is maintained."
- "Gate 2 is then re-run on the expanded core."
- "This loop executes at most twice; if retention remains below 1.0 after two iterations, the current best compression is used."
- Rationale: "the system trades a small increase in token cost (promoted items) for full functional retention."
- Termination: "the core set Icore(i) grows monotonically (Icore(i) ⊆ Icore(i+1)) within a finite item set I, reaching a fixpoint in at most |I| − |Icore(0)| steps"; "In practice, we cap the loop at two iterations to bound computational cost."

## Running example: marketing-strategy-pmm
**Covers:** Full-pipeline illustration on marketing-strategy-pmm (chunk lines 22–40)

Skill scope (verbatim): "marketing-strategy-pmm skill (product marketing, positioning, GTM)."

| Stage | Numbers from chunk |
|---|---|
| Stage 1 description | 87 to 32 tokens, 63% reduction; "trigger-phrase list is redundant because the router can infer triggers from the feature keywords alone" |
| Stage 2 body classification | 2,543-token body into core rules (KPIs, methodology steps, decision criteria), background (workflow explanations), examples (persona-specific messaging), templates (HubSpot configuration snippets) |
| Compressed core | 540 tokens, 79% reduction |
| Reference modules | templates.md (327 tok), examples.md (684 tok), background.md (602 tok) |
| Invocation cost | "drops from 12,019 to 540 tokens for core-only tasks, or to 7,231 tokens if all references are loaded" |
| Gate 2 result | "scoreC = 1.0 vs. scoreA = 0.93, demonstrating the less-is-more effect" |

The chunk notes: "A detailed walkthrough with before/after excerpts is provided in Appendix A."

## Evaluation setup fragment
**Covers:** Evaluation scope and dataset curation start (chunk lines 43–66, 67–71)

- "We evaluate SKILLREDUCER on 600 skills (87 official from SkillHub, 464 community, and 49 wild sampled from GitHub) and one external benchmark."
- Research questions (verbatim): "RQ1: How much token reduction does SKILLREDUCER achieve? RQ2: Does compression preserve functional quality? RQ3: What components drive the quality preservation? RQ4: Do the results generalize across models and frameworks?"
- Curation: "(1) Official (87 evaluable skills from the 100 SkillHub skills; 13 excluded due to missing bodies or unparseable content), (2) Community (464 community-shared skills from the 620 in our empirical study; 156 excluded due to empty bodies or duplicate content), and (3) Wild (49 skills sampled from the 55,315 GitHub skills, stratified by body length to cover the full size spectrum)."
- Distinguished from the empirical study: "Unlike the empirical study (Section III), which analyzes 55,315 skills for distributional patterns, the evaluation requires running each skill through the full compression and evaluation pipeline, which is substantially more expensive."
- Trailing fragment notes 171 of 600 skills had existing descriptions and a Stage 1/Stage 2 token figure, but the figure body is cut off in this chunk.

**Covers:** trigger-condition clause fragment plus Gate 2 task-based evaluation, promote-to-core feedback loop, marketing-strategy-pmm running example, and evaluation setup start (chunk 07-clause-describing-the-trigger-condition-e-g.md, lines 1–71)
