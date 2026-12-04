> [[index|Wiki]] | [[summary|Summary]]
# What Are AI Guardrails? | AI Coding Agents | Sonar — Digest
## 1. [[wiki/01-what-are-ai-guardrails|What Are AI Guardrails?]]
**In one sentence:** AI guardrails are layered technical and procedural controls at the prompt, tool, and output stages — with independent output verification before merge as the mandatory layer — that keep agent-generated code within security, quality, and compliance boundaries at machine speed and scale.
## Key points
- AI guardrails constrain how an agent generates, acts on, and outputs code, spanning prompt/context received, tools it can call, and output produced — none of the three alone is sufficient.
- Guardrails are preventive (block unsafe action before it happens) or detective (surface problems after generation but before production); they constrain or detect behavior but do not certify intent.
- Only 48% of developers in Sonar's State of Code Developer Survey completely agree they always check AI-assisted code before committing, while 96% say they do not fully trust AI-generated code is functionally correct.
- The exploitation window collapsed from Mandiant's average time-to-exploit of 63 days in 2018–2019 to five days in 2023, with Google Threat Intelligence estimating negative exploitation beginning before a patch exists, while average fix time for high/critical app vulnerabilities is roughly 55 days.
- A peer-reviewed Carnegie Mellon study of 806 open-source projects adopting Cursor found a 3–5x increase in lines added in the first month that dissipated after two, while code complexity rose 41% and stayed elevated ("complexity debt").
- Common agentic failure modes are insecure code at machine speed, hardcoded secrets in config/test files, unvetted dependencies with transitive CVEs/license exposure, and logic flaws (broken access control, business logic) that pattern matching misses.
- Enterprise governance is centralized definition with distributed automated enforcement: one rule set via quality profiles/policies, a mandatory quality-gate checkpoint at the merge boundary, and AI-generated code held to the same bar as any other code.
## 2. [[wiki/02-build-the-audit-trail-as-a-byproduct|Build the audit trail as a byproduct]]
**In one sentence:** Automatic verification at every commit produces a consistent, timestamped audit record for frameworks like CRA and DORA as a byproduct, without a separate bolted-on compliance process.
## Key points
- Regulated enterprises must demonstrate what was scanned, when, and what was found, and automatic per-commit verification generates that consistent timestamped record as a workflow byproduct.
- Enterprise guardrails must simultaneously scale to agent-generated code volume/speed and produce auditable evidence, which rules out patchworks of point tools with separate records and partial coverage.
- Unified coverage under one standard must span application vulnerabilities, supply-chain risk, exposed secrets, IaC misconfigurations, and logic flaws pattern matching misses; fragmented scanners fail to link related risks such as a vulnerable dependency containing a hardcoded secret.
- Accuracy is a hard control requirement: high false-positive rates train developers to ignore findings and quietly disable the control, while SonarQube's 3.2% false-positive rate keeps developers acting on findings.
- Verification must sit where code is created — in the IDE and inside the agentic loop, not only at pull request — so issues are caught while cheap to fix and context is fresh.
- Effectiveness is measured by production outcomes and developer action: vulnerability escape rate, false-positive rate, full-risk-profile coverage, enforcement consistency across teams/tools, and how early catches happen (IDE/agentic loop vs late CI).
- SonarQube enforces the boundary via configurable quality gates as the merge boundary, centrally defined quality profiles, Sonar Vortex embedding verification in Claude Code/Cursor/Windsurf/GitHub Copilot via Model Context Protocol, and a standards-mapped record (OWASP, CWE).
## The argument in five moves
1. AI coding agents generate code faster than human review can scale, with only 48% of developers always checking AI-assisted code and 96% not fully trusting it.
2. That speed compounds concrete risks — insecure patterns at machine speed, hardcoded secrets, unvetted dependencies, and logic flaws — against a collapsed exploitation window (63 days to five days) and ~55-day fix times plus CRA/DORA audit obligations.
3. The response is layered guardrails across prompt/context, tool permissions, and output, where only independent output verification before merge confirms what was actually produced.
4. Enterprise enforcement makes that layer stick: centrally defined standards, a mandatory quality-gate checkpoint at the merge boundary, and the same bar for AI-generated and human-written code.
5. Running that verification automatically at every commit scales to agent volume while producing a consistent timestamped audit record as a byproduct, with unified coverage, low false positives, and IDE/agentic-loop placement.
6. Effectiveness is therefore judged by production outcomes and developer action — escape rate, false-positive rate, coverage, consistency, and earliness — with SonarQube as the independent verification layer inside the agentic loop.
