---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: What Are AI Guardrails? | AI Coding Agents | Sonar

### Q1. What are AI guardrails and which three stages of the agentic loop do they span?

> [!tip]- Answer
> > AI guardrails are technical and procedural controls that keep agent behavior within defined security, quality, and compliance boundaries. They span the prompt and context the agent receives, the tools and actions it may call, and the output it produces, and none of the three alone is sufficient. Output verification is the mandatory layer because only it confirms what was actually produced. See [[wiki/01-what-are-ai-guardrails|What Are AI Guardrails?]].

### Q2. What is the difference between preventive and detective guardrails, and what can guardrails not do?

> [!tip]- Answer
> > Preventive guardrails block an unsafe action before it happens, while detective guardrails surface a problem after generation but before production. A guardrail constrains or detects behavior but does not certify intent, so it cannot guarantee the agent's reasoning was sound. Layering is therefore required with output-stage detection remaining mandatory. See [[wiki/01-what-are-ai-guardrails|What Are AI Guardrails?]].

### Q3. Why do AI guardrails matter given developer review habits and the current exploitation window?

> [!tip]- Answer
> > Only 48% of developers in Sonar's State of Code Developer Survey completely agree they always check AI-assisted code before committing, while 96% say they do not fully trust AI-generated code is functionally correct. Mandiant average time-to-exploit collapsed from 63 days in 2018–2019 to five days in 2023, with Google Threat Intelligence estimating exploitation frequently beginning before a patch exists. Average fix time for high or critical application vulnerabilities is roughly 55 days, so machine-speed generation outpaces human review and patching. See [[wiki/01-what-are-ai-guardrails|What Are AI Guardrails?]].

### Q4. What are the common failure modes in AI-assisted development, including the Carnegie Mellon finding?

> [!tip]- Answer
> > Common modes are insecure patterns at machine speed, hardcoded secrets in config and test files, unvetted dependencies with transitive CVEs and license exposure, and logic flaws such as broken access control that pattern matching misses. A Carnegie Mellon study of 806 open-source projects adopting Cursor found a 3–5x lines-added surge in the first month that dissipated after two, while complexity rose 41% and stayed elevated as complexity debt. The common thread is agent-produced volume versus verification capacity, leaving verification debt when manual review cannot scale. See [[wiki/01-what-are-ai-guardrails|What Are AI Guardrails?]].

### Q5. What must enterprise AI-coding guardrails provide in practice for scale, coverage, accuracy, and placement?

> [!tip]- Answer
> > Enterprise guardrails must handle agent volume and speed while producing auditable evidence, which rules out patchworks of point tools with separate records and partial coverage. They need unified coverage under one standard across application vulnerabilities, supply-chain risk, exposed secrets, IaC misconfigurations, and logic flaws, since separate scanners rarely link a vulnerable dependency that also contains a hardcoded secret. Accuracy is a hard control requirement because high false-positive rates train developers to ignore findings, while SonarQube's 3.2% false-positive rate keeps developers acting on findings. Verification must sit where code is created — in the IDE and inside the agentic loop, not only at pull request — to catch issues while cheap to fix and context is fresh. See [[wiki/02-build-the-audit-trail-as-a-byproduct|Build the audit trail as a byproduct]].

### Q6. How is guardrail effectiveness measured and how does SonarQube enforce the boundary?

> [!tip]- Answer
> > Effectiveness is judged by production outcomes and developer action: vulnerability escape rate, false-positive rate, full-risk-profile coverage, enforcement consistency across teams and tools, and earliness of IDE and agentic-loop catches versus late CI. SonarQube acts as the independent verification layer applying deterministic, multilayered analysis to every line regardless of author before merge. It enforces via configurable quality gates at the merge boundary, centrally defined quality profiles, and Sonar Vortex embedding in Claude Code, Cursor, Windsurf, and GitHub Copilot through Model Context Protocol with an OWASP and CWE-mapped timestamped record. The outcome signal is that SonarQube users were 24% more likely to report a positive AI-code impact on vulnerability rates (39% versus 31%). See [[wiki/02-build-the-audit-trail-as-a-byproduct|Build the audit trail as a byproduct]].

### Q7. (Evaluation) A team with fast agent output proposes relying on prompt rules plus tool permissions and skipping independent output verification to preserve velocity — should they?

> [!tip]- Answer
> > No, they should keep mandatory independent output verification before merge and use prompt and tool layers around it rather than instead of it. Context can be ignored and tool scope does not read code, so a correctly scoped agent can still generate a vulnerability, and only output verification confirms what was actually produced under a zero-trust model. Well-designed guardrails preserve velocity because IDE and agentic-loop catches are cheaper than late CI or post-release discovery with accumulated verification debt. See [[wiki/01-what-are-ai-guardrails|What Are AI Guardrails?]].
