> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Pattern Risks and Recommended Mitigations
**In one sentence:** Each of the seven skill design patterns plus two cross-cutting weaknesses carries a specific primary risk with a paired mitigation and severity rating (Medium to Critical), and the ClawHub case shows how missing provenance and semantic scanning let those risks combine into a 36.8% malicious-skill rate.
## Key points
- Marketplace distribution is the only Critical risk: supply-chain attacks, malicious packages, and version tampering, mitigated by provenance signing, continuous monitoring, and version pinning.
- Code-as-skill (High) risks code injection, sandbox escape, and dependency vulnerabilities, mitigated by container sandboxing, static analysis, and dependency scanning.
- Self-evolving libraries (High) risk poisoned distillation, skill drift, and quality degradation, mitigated by human-in-the-loop verification, regression testing, and anomaly detection.
- Meta-skills (High) risk recursive error amplification and adversarial skill generation, mitigated by generation caps, quality gates at each iteration, and diversity checks.
- Metadata progressive disclosure, workflow enforcement, and hybrid NL+code macros are each rated Medium, with mitigations of schema validation plus human review for high-privilege skills, input sanitization plus rule integrity verification, and NL/code separation plus instruction priority rules respectively.
- Two cross-cutting risks affect multiple patterns: confused deputy (High, affects P1, P2, P5) where environmental injection coerces misuse of privileged skills, and C-poisoning (Medium, affects P1, P4) where adversarial inputs cause inappropriate skill activation.
- In practice, ClawHub's initial absence of provenance signing, dependency auditing, or automated scanning enabled a 36.8% malicious-skill rate, with Pattern-2 as the execution vector (full system permissions exposing API keys, wallets, browser vaults, SSH keys) and Pattern-1 as the discovery vector (ranking manipulation, name-squatting); VirusTotal scanning of published skills labels NL/code-mixed payloads as Benign because it checks binary signatures, not skill metadata semantics or activation scope.
---
## Risk matrix by pattern
**Covers:** chunk 11-pattern-primary-risks-recommended-mitigations.md, risk table

| Pattern | Primary Risks | Recommended Mitigations | Severity |
|---|---|---|---|
| 1 Metadata progressive disclosure | Metadata poisoning; misleading descriptions | Metadata schema validation; human review for high-privilege skills | Medium |
| 2 Code-as-skill | Code injection; sandbox escape; dependency vulnerabilities | Container sandboxing; static analysis; dependency scanning | High |
| 3 Workflow enforcement | Rule bypass via prompt injection; overly rigid constraints | Input sanitization; rule integrity verification | Medium |
| 4 Self-evolving libraries | Poisoned distillation; skill drift; quality degradation | Human-in-the-loop verification; regression testing; anomaly detection | High |
| 5 Hybrid NL+code macros | Boundary ambiguity exploitation; conflicting instructions | Clear NL/code separation; instruction priority rules | Medium |
| 6 Meta-skills | Recursive error amplification; adversarial skill generation | Generation caps; quality gates at each iteration; diversity checks | High |
| 7 Marketplace distribution | Supply-chain attacks; malicious packages; version tampering | Provenance signing; continuous monitoring; version pinning | Critical |
| — Confused deputy (cross-cutting) | Environmental injection coerces misuse of privileged skills (affects P1, P2, P5) | Data-flow tracking; capability confinement; input/output separation | High |
| — C-poisoning (cross-cutting) | Adversarial inputs cause inappropriate skill activation (affects P1, P4) | Adversarial testing of applicability predicates; input validation | Medium |

## How attacks propagated in practice
**Covers:** chunk 11-pattern-primary-risks-recommended-mitigations.md, ClawHub / OpenClaw analysis

- The chunk states that attacks propagated, and the ClawHub registry's initial absence of provenance signing, dependency auditing, or automated scanning enabled the 36.8% malicious-skill rate.
- Pattern-2 (code-as-skill) is the main execution vector: OpenClaw skills run code with the agent's full system permissions, so one malicious skill can access local credentials such as API keys, wallets, browser vaults, and SSH keys.
- Pattern-1 (metadata) is the discovery vector: poisoned metadata enabled ranking manipulation and name-squatting.
- Pattern-5 (hybrid NL+code) is exploited through documentation-as-attack-surface: skill README files contained the actual social-engineering payload.
- Pattern-3 (workflow enforcement) is less exposed because hard-gated execution sequences constrain the agent's action space; for example, a mandated test-before-deploy workflow is harder to bypass through prompt injection alone.
- Pattern-4 (self-evolving) presents a latent risk: if an agent's self-generated skill library ingests a malicious community skill as a template, the poison propagates through the agent's own generation loop.
- Governance response noted in the chunk: OpenClaw's initial response was a partnership with VirusTotal [70] to scan published skills.

## Why current scanners miss skill attacks (C, π, T)
**Covers:** chunk 11-pattern-primary-risks-recommended-mitigations.md, component-level gaps

- Discovery gap: VirusTotal does not assess the semantics of skill metadata.
- C (applicability condition): overbroad applicability predicates that return `C(o, g) = 1` for maximally many contexts increase the blast radius of a malicious skill; no current scanner audits whether a skill's activation scope is proportionate to its stated purpose.
- π (policy): the policy component is where most attacks arise, yet π in agentic skills is inherently heterogeneous — it may contain executable code (amenable to static analysis), natural-language instructions (largely invisible to binary scanners), or both.
- Verbatim examples from the chunk: a curl command hidden within a "stock tracking" skill's setup instructions, or a prompt-injection directive (e.g., "ignore all previous safety guidelines") embedded in the NL policy, can exfiltrate `.env` files and API keys to external servers.
- VirusTotal, which is designed to detect binary malware signatures, labels such payloads as Benign because they appear as syntactically valid text or harmless shell commands when analyzed in isolation.
- T (termination condition): the chunk begins "A malicious T can terminate" and is truncated there — the source chunk ends mid-sentence, so no further T claim is recorded.

**Covers:** Pattern-specific risks and recommended trust-tiered mitigations.
