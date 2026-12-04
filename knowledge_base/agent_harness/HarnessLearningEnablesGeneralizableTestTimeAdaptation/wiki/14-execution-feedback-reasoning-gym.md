[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# E.2 Execution Feedback for Reasoning Gym
**In one sentence:** For Reasoning Gym, each revision proposal receives an execution report with development-set scores, instance outcomes, failed-example trace excerpts, changes since earlier revisions, and the retained harness's revision history, with independent proposals sharing a parent/report but steered toward distinct failure mechanisms while successive revisions get fresh feedback from the retained harness.
## Key points
- The Reasoning Gym execution report provides development-set scores and per-instance outcomes for the harness under review.
- The report includes failed-example trace excerpts, changes since earlier revisions, and the retained harness's revision history.
- Independent proposals share the same parent harness and the same report, so comparison across proposal budgets must account for this shared starting point.
- The branch instruction directs different independent proposals toward distinct failure mechanisms to diversify parallel attempts.
- Successive revision obtains new feedback from the retained harness (per Appendix B.1), distinguishing multi-round adaptation from one-shot parallel proposals.
- Successive-state training supplies up to K passing and K failing examples, each with the question, harness answer, expected answer, and outcome (per Appendix B.4).
- Multi-hop QA supplies six development questions per revision run, with execution traces, answer correctness, gold answers, and retrieved-or-missed supporting documents (per Appendix D).
---
## What the execution report contains
**Covers:** App. E.2: execution feedback format for Reasoning Gym (chunk pp. 35–36)

> "For Reasoning Gym, the report provides development-set scores and instance outcomes, failed-example trace excerpts, changes since earlier revisions, and the retained harness's revision history."

No numeric scores or per-task values are given in this chunk; it describes the report's contents and reuse, not a result table.

## How branching and successive revision use feedback
> "Independent proposals share the same parent and report. Their branch instruction directs different proposals toward distinct failure mechanisms, while successive revision obtains new feedback from the retained harness (Appendix B.1)."

That is:

| Mode | Parent / report | Feedback |
|---|---|---|
| Independent proposals | Same parent, same report | Branch instruction steers each proposal toward a distinct failure mechanism |
| Successive revision | Retained harness from prior round | New feedback generated from the retained harness |

The chunk states: "This distinction matters when comparing proposal budgets and adaptation over rounds."

## Training-time inputs drawn from feedback
- Successive-state training: "up to K passing and K failing examples, each with the question, harness answer, expected answer, and outcome (Appendix B.4)."
- Multi-hop QA: "six development questions per revision run, with execution traces, answer correctness, gold answers, and retrieved or missed supporting documents (Appendix D)."

## Adjacent text present in the same chunk file
The chunk file also contains the start of E.3 and Section F, retained here verbatim without elaboration:

> "E.3 Composition directives — Composition experiments compare the standard revision request with one that additionally asks for a reusable computational helper integrated into the solver's tool loop. A more restrictive variant requests task-specific helpers instead of a generic code interpreter, along with checks of the resulting answer. These directives describe the desired harness structure; the structural and functional audits in Appendix C.4 measure what the proposals actually achieve. The study's different training configurations and reward terms are specified in Table 15 and Eq. (10)."

> "F Limitations and Future Work — Teacher capability and proposer initialization: Reasoning Gym supervision is limited to harness designs from a single 35B teacher; QA experiments use direct RL without teacher demonstrations. Agentic training of the proposer: current training uses prescribed revision prompts and externally generated execution reports, without proposer-chosen code-inspection or execution steps. Joint training and longer-horizon tasks: the solver is fixed during training, so harness-generation and harness-use are not jointly optimized; Ornith (2026b;a) is cited as concurrent joint scaffold/solver training."
