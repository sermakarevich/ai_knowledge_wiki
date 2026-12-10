[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Your Specs Are Disposable. That's Why You're Losing the Codebase.
**In one sentence:** Spec-Driven Development only protects codebase knowledge if the spec is kept current as the source of truth, but most teams treat specs as disposable scaffolding and therefore accumulate lost intent as technical debt.
## Key points
- SDD's promise is to write intent first and keep the specification as the source of truth while the agent generates code, so knowledge stays in the spec rather than in generated files and fading chat history.
- Most teams practice only the weakest version: write a markdown file once, run the agent, ship the code, and never touch the spec again, leaving real understanding in the code and in whoever last reviewed the PR.
- Disposable specs create quiet technical debt because edge cases, constraints, and reasons behind decisions disappear, so the next change starts from incomplete context and agents rediscover or invent the same rules.
- The field distinguishes three maturity levels — spec-first, spec-anchored, and spec-as-source — and most current usage sits at the first, weakest level.
- True continuous spec-as-source, where you rarely touch the generated code and regenerate from the spec, is still uncommon and experimental.
- Leading frameworks shaping practice are GitHub Spec Kit (~131k stars), OpenSpec (~66k stars), BMAD-METHOD (~52k stars), AWS Kiro, and Tessl, each with a different spec-first vs. change-oriented vs. multi-agent vs. spec-as-source emphasis.
- The tools are not the problem; the default habit of writing the spec once and ignoring it means SDD produces better first drafts but does not stop knowledge erosion.
- One explored direction is Contract-Driven AI Development (C-DAD), defined by Enrico Piovesan: machine-readable contracts with preconditions, postconditions, invariants, and exception flows become the durable, enforceable source of truth.
---
## The SDD promise
**Covers:** disposable specs, SDD maturity levels, frameworks, and contract-driven direction.

Spec-Driven Development promised a clean fix for AI coding: write the intent first, keep the specification as the source of truth, and let the agent generate the code from it. In theory, the knowledge stays in the spec, not trapped inside generated files and fading chat history.

## The disposable-spec habit and its cost
In practice, most teams stop at the weakest version. They write a markdown file, run the agent, ship the code, and never touch the spec again. The file becomes disposable scaffolding. The real understanding of the system lives only in the code and in whoever last reviewed the PR.

That pattern creates quiet technical debt. Edge cases, constraints, and the reasons behind decisions disappear. The next change starts from an incomplete context. Agents rediscover (or invent) the same rules. Knowledge of the codebase erodes.

> "If the specification is not kept current and treated as the actual source of truth, you are not practicing Spec-Driven Development. You are writing structured prompts and calling it a methodology."

## Three maturity levels
The field distinguishes three maturity levels:

| Level | Meaning |
| --- | --- |
| Spec-first | Write the spec once, generate code, then treat the code as the main artifact. |
| Spec-anchored | Keep updating the specification as the system evolves. |
| Spec-as-source | The specification remains primary, and code is regenerated from it. |

Most current usage sits at the first level. True continuous spec-as-source (where you rarely touch the generated code) is still uncommon and experimental.

## Frameworks shaping practice
| Framework | Details from source |
| --- | --- |
| GitHub Spec Kit (~131k stars) | Open-source, works with many agents. Classic Spec -> Plan -> Tasks -> Implement flow. Best starting point, especially greenfield. |
| OpenSpec (~66k stars) | Lightweight and change-oriented. Delta markers ADDED / MODIFIED / REMOVED. Built for brownfield codebases. |
| BMAD-METHOD (~52k stars) | Multi-agent agile framework with specialized roles and structured workflows. |
| AWS Kiro | Proprietary IDE from Amazon. Requirements, design, tasks as first-class objects. |
| Tessl | Originally pushed the most radical spec-as-source vision (edit the spec, regenerate the code). Pure version remains aspirational in everyday practice. |

## Tools are not the problem
The tools are not the problem. The default habit is. As long as the specification is written once and then ignored, SDD does not protect knowledge. It just produces better first drafts. The debt still accumulates as lost intent.

## Contract-driven direction
One direction explored: Contract-Driven AI Development (C-DAD), defined by Enrico Piovesan. Machine-readable contracts, not one-off feature specs, become the durable source of truth.

A specification describes what a system does. A contract describes why it can be trusted: preconditions, postconditions, invariants, and exception flows that agents and pipelines can actually enforce.
