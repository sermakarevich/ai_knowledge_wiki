> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# darkrishabh/agent-skills-eval — X post

## Post

Interesting read on Agent Skills from darkrishabh's agent-skills-eval, a TS runner, suggesting run each prompt with and without it.
Judge grades both pass/fail.
Useful shift, but prompt-level only — demo is 1 eval, 3-row CSV.
Ship a skill without this A/B?
https://github.com/darkrishabh/agent-skills-eval

## Long version

Interesting read on Agent Skills from darkrishabh's agent-skills-eval, a TS runner, suggesting run each prompt with and without it.
You write SKILL.md + evals, it runs both modes, a judge model grades pass/fail with cited evidence, and you get JSON artifacts + static HTML report.
My take: useful shift from "ship skill and assume better" to side-by-side receipts, but prompt-level only, not an agentic evaluator.
Evidence is thin: demo is 1 eval on a 3-row CSV where February/18 wins, and grading tests use mock providers.
Caveat: default judge = target, so use a stronger judge, temp 0, more evals.
Would you gate skill changes in CI on this A/B?
https://github.com/darkrishabh/agent-skills-eval

## Reply

darkrishabh, agent-skills-eval (v0.1.1, 2026)

## Media

none

## Why this angle

Core idea: agent-skills-eval proves a SKILL.md helps by running each prompt with-skill vs without-skill for judge-graded side-by-side receipts; carried by "suggesting run each prompt with and without it."
Chose the prompt-level-only take over tool-assertions/report details because the verdict ("clean prompt-level A/B harness, not a benchmark suite and not yet an agentic evaluator") is what changes how to use it; evidence is the 1-eval February/18 demo plus mock-provider grading, which keeps the claim honest.
