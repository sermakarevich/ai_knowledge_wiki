> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: Building shared coding guidelines for AI (and people too) - Stack Overflow

## Claims vs. evidence
- **Claim: engineers now design while agents write.** Framed as 2026 norm where review is first contact with code. Plausible as direction, but digest/wiki offer no adoption data, no team size or codebase evidence.
- **Claim: agents differ from juniors because they lack tacit context.** Supported by quotes from Foster on implicit absorption and Abrams on DRY/config separation, plus "smells/vibes" contrast. Persuasive mechanism, but anecdotal rather than measured.
- **Claim: guidelines inject determinism into non-deterministic process.** Attractive metaphor. No quantification of variance reduction, pass rate, or review-time savings; determinism here means fewer surprises, not guarantees.
- **Claim: interoperability first — same stack, builds, platform.** Strongest claim, with concrete violation example (Express frontend extended with React). Evidence is by assertion and practitioner consensus, not case study.
- **Claim: explicit, boring, example-driven docs work for both people and agents.** Supported by author conversion story on examples/templates and Kilpatrick quote on big-company guides as ripe context. Still advice, not experiment.
- **Claim: correct/incorrect pairs plus gold-standard file beats rules-alone.** Presented as unit tests vs. end-to-end test. Wiki honestly flags open question: gold file alone vs. combined approach needs testing.
- **Claim: errors-as-feedback flywheel improves agents.md.** Supported by Slack quote on updating rules after mistakes and Majors/CI-CD analogy. No data on convergence, churn, or when to stop updating.
- **Claim: artisanal best practices may need revisiting when review dominates.** Raised as open question (e.g. duplication aiding review visibility). Honest hedge, but left unresolved with no criteria for when to deviate.
- **Claim: methodology cannot be assumed.** Illustrated by DRY and config/code separation needing explicit prompts. Strong on intuition, thin on which deviations matter most or how to prioritize them.
- Overall pattern: high face validity, low empirical weight. Practitioner testimony substitutes for controlled comparison.

## Genuinely new vs. repackaged
- **Genuinely useful reframing:** review-as-first-read changes what guidelines are for — not just consistency but legibility under agent-scale output.
- **New packaging:** `agents.md` checked into standard repo or shipped as Claude skill, treated with deployment-pipeline rigor. Elevates style guide to runtime input.
- **New operational heuristics:** bad-faith misinterpretation test, cover edge cases so AI makes zero decisions, give objective reason per rule (e.g. tabs for Python indentation consistency).
- **Repackaged fundamentals:** naming, tabs/spaces, layout, logging, comments, DRY, config/code separation, linters/formatters/static analysis. Decades-old style-guide canon.
- **Repackaged docs wisdom:** clear/consistent, non-idiomatic English, correct vs. incorrect examples. Good technical writing applied to a new reader (the model).
- **Repackaged process wisdom:** living docs, open dialogue, CI/CD fast feedback. Majors loop and wiki culture restated for agents.
- **Revisited but not resolved:** whether readability-optimized rules still fit review-only workflows. Article poses duplication-for-visibility trade-off without decision rule.
- **Missing operationalization:** no templates for rule format, severity levels, or exception process. Teams get principles, not a starter schema.
- Net: ~30% new framing and placement, ~70% disciplined restatement. Value is synthesis and timing, not novel research.

## Weaknesses and blind spots
- **No measurement:** no before/after on defect rate, review latency, agent acceptance rate, or guideline compliance. Cannot size ROI or prioritize rules.
- **Maintenance cost ignored:** living `agents.md` plus per-rule examples plus gold file implies curation burden. No guidance on ownership, review cadence, deprecation, or conflict resolution.
- **Scale and retrieval unaddressed:** what happens at 500+ rules? Context limits, precedence, layering (org vs. repo vs. directory), and contradiction handling are missing.
- **Security/compliance gap:** no treatment of secrets, PII, dependency allow-lists, license constraints, or secure-coding rules beyond generic logging/exceptions.
- **Greenfield bias:** interoperability rule assumes stable production stack. Migration, polyglot repos, and intentional stack evolution get one exemption clause.
- **Human factors thin:** "good docs serve all" glosses over differences — humans tolerate ambiguity and learn from one example; agents need exhaustive edge cases and consistency.
- **English-centric simplicity:** "boring, non-idiomatic" helps non-natives and models, but no note on multilingual teams, domain jargon, or when precision requires technical idiom.
- **Failure modes underexplored:** prompt injection via guidelines repo, stale gold file drifting from rules, over-constraining creativity, and linter/guideline duplication.
- **Evaluation blind spot:** no A/B proposal (rules-only vs. examples-only vs. gold-file-only), no suggested metrics, no warning that more examples can bloat context and dilute signal.
- **Team-culture romanticism:** open-dialogue editing assumes goodwill and bandwidth. No handling of guideline disputes, style wars, or veto when agent output forces a choice.
- **Toolchain specificity lacking:** which generators support which guideline files, precedence, and skill packaging details are gestured at, not mapped.

## Applicability
- Directly applicable to any team already using coding agents with supported guidelines files. Indirectly useful as style-guide audit checklist even without agents.
- Presupposes existing stack, CI, linters, and docs repo (Stack Internal equivalent). Least useful for solo prototypes with no review step.
- Transferability caveat: examples like Express/React, tabs/Python, FactoryBuilder naming travel well; platform-engineering specifics need local translation.
- **Relevance to my work**
  - **AI/ML engineering:** adopt bad-faith test and reason-per-rule for prompts, eval harnesses, and notebook-to-pipeline code; require correct/incorrect examples for data-validation, logging, and experiment tracking conventions.
  - **Agentic systems:** treat `agents.md` + gold-standard file as versioned agent contract; add layering (global vs. repo vs. task), output schema, tool-use and failure-handling rules missing from article; measure acceptance and rework rate.
  - **Elisity data platform:** enforce interoperability rule strictly — same languages/libs, build/deploy hooks, platform paradigms; codify naming, exception/logging, comment/API-doc standards for data paths where review is first look and production impact is high.

## What this changes
- Shifts guideline audience from human-only to human-plus-model, raising bar for explicitness, consistency, and edge-case coverage.
- Makes examples first-class: every non-trivial rule ships with counter-example; repo ships a tested gold-standard file alongside linters.
- Turns mistakes into curation input: failed generations trigger guideline patch, not just code fix, creating flywheel if ownership is clear.
- Reframes review work: design and architecture up front, pattern-matching review after. Small arbitrary choices get decided once to unblock review throughput.
- Does not replace enforcement: linters, formatters, static analysis stay as deterministic backstop for what prose cannot guarantee.
- Practical next step is audit-then-trial: inventory current tacit rules, write minimal `agents.md`, add examples, track review comments caused by style drift.
- Extends documentation definition of done: merged PR should update guidelines, examples, or gold file when agent misread reveals a gap.

## Verdict
- Useful synthesis, weak evidence, strong practicality. Nothing to disagree with, little to blindly trust at scale without local testing.
- Big-company quote bias: assumes mature guides and pipelines exist to feed models. Smaller teams must build that context first.
- Best used as implementation checklist plus writing rubric, not as empirical proof that gold files beat per-rule examples.
- For Elisity context with shared data platform and agent-assisted development, cost of trial is low and reversibility high.
- Verdict: **trial**
