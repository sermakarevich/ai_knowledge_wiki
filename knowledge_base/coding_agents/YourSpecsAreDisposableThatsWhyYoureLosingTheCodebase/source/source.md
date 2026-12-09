# # Your Specs Are Disposable. That's Why You're Losing the Codebase.
Source: /private/tmp/sdd-sources/daan-mac-disposable-specs.md
Kind: article
Fetched: 2026-12-09T12:45:43.192791+00:00
Tool: local-file

# Your Specs Are Disposable. That's Why You're Losing the Codebase.
By Daan Mac, Aug 22, 2026. Source: https://medium.com/@Daan.mac/your-specs-are-disposable-thats-why-youre-losing-the-codebase-95056a2d9bb3

Spec-Driven Development promised a clean fix for AI coding. Write the intent first. Keep the specification as the source of truth. Let the agent generate the code from it. In theory, the knowledge stays in the spec, not trapped inside generated files and fading chat history.

In practice, most teams stop at the weakest version. They write a markdown file, run the agent, ship the code, and never touch the spec again. The file becomes disposable scaffolding. The real understanding of the system lives only in the code and in whoever last reviewed the PR.

That pattern creates quiet technical debt. Edge cases, constraints, and the reasons behind decisions disappear. The next change starts from an incomplete context. Agents rediscover (or invent) the same rules. Knowledge of the codebase erodes.

The field distinguishes three maturity levels:
- Spec-first: write the spec once, generate code, then treat the code as the main artifact.
- Spec-anchored: keep updating the specification as the system evolves.
- Spec-as-source: the specification remains primary, and code is regenerated from it.

Most current usage sits at the first level.

Frameworks shaping practice:
- GitHub Spec Kit (~131k stars). Open-source, works with many agents. Classic Spec -> Plan -> Tasks -> Implement flow. Best starting point, especially greenfield.
- OpenSpec (~66k stars). Lightweight and change-oriented. Delta markers ADDED / MODIFIED / REMOVED. Built for brownfield codebases.
- BMAD-METHOD (~52k stars). Multi-agent agile framework with specialized roles and structured workflows.
- AWS Kiro. Proprietary IDE from Amazon. Requirements, design, tasks as first-class objects.
- Tessl. Originally pushed the most radical spec-as-source vision (edit the spec, regenerate the code). Pure version remains aspirational in everyday practice.

True continuous spec-as-source (where you rarely touch the generated code) is still uncommon and experimental.

The tools are not the problem. The default habit is. As long as the specification is written once and then ignored, SDD does not protect knowledge. It just produces better first drafts. The debt still accumulates as lost intent.

If the specification is not kept current and treated as the actual source of truth, you are not practicing Spec-Driven Development. You are writing structured prompts and calling it a methodology.

One direction explored: Contract-Driven AI Development (C-DAD), defined by Enrico Piovesan. Machine-readable contracts, not one-off feature specs, become the durable source of truth. A specification describes what a system does. A contract describes why it can be trusted: preconditions, postconditions, invariants, and exception flows that agents and pipelines can actually enforce.

