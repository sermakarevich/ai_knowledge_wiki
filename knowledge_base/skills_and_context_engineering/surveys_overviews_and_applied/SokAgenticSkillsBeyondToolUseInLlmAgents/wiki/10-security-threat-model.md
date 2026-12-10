> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Security Threat Model: Malicious Payloads, Injection, and Supply-Chain Risks
**In one sentence:** A skill's policy π can carry unauthorized payloads or be subverted via cross-tenant leakage, skill drift, confused-deputy environmental injection, and applicability-condition (C) poisoning, which the paper counters with trust-tiered execution, sandboxing, and supply-chain governance concretized by the ClawHavoc attack on OpenClaw's ClawHub registry.
## Key points
- In code skills (Pattern-2) malicious payloads resemble supply-chain attacks, while in natural-language skills (Pattern-5) the payload is prompt injection embedded in skill text that redirects agent behavior.
- Cross-tenant leakage arises in multi-agent/multi-user systems with shared repositories (e.g., Team A's skill must not access Team B's data), requiring per-tenant sandboxing enforced by the runtime, not the skill.
- Skill drift exploitation occurs when an attacker controlling part of the environment (e.g., a web page a skill navigates) changes skill behavior without modifying the skill itself.
- Confused-deputy via environmental injection misuses an otherwise benign privileged skill through untrusted observations, bypassing skill-level trust verification, and differs from malicious payloads where the attack resides within the skill.
- Applicability-condition poisoning manipulates input to C so a malicious skill returns C(o, g) = 1 universally, via metadata poisoning (Pattern-1) or adversarial environmental states triggering overbroad predicates.
- Production systems should default to Tier-1 for untrusted skills, require explicit provenance-backed trust escalation for higher tiers, keep trust sticky (promote to Tier-4 only after reliable Tier-3 behavior, demote on a single violation), and enforce tier transitions in the runtime because Tier-1 metadata can trick loading at a higher tier and Tier-2 instruction access is vulnerable to embedded directives.
- The ClawHavoc campaign found 1,184 malicious skills within weeks of ClawHub's launch, with 36.8% of published skills containing at least one flaw, 12 publisher accounts (one responsible for 677 packages / 57%), Snyk finding 283 of 3,984 skills (7.1%) exposing credentials in plaintext, VirusTotal confirming hundreds of 3,016 skills malicious, and 135,000 exposed OpenClaw instances across 82 countries.
---
## Malicious skill payloads
**Covers:** §7 — Malicious skill payloads. A skill's policy

A skill's policy π contains instructions or code that perform unauthorized actions when executed. In code skills (Pattern-2), this resembles supply-chain attacks in traditional software [68]. In natural-language skills (Pattern-5), the payload is a form of prompt injection: instructions embedded within the skill text that redirect agent behavior.

## Cross-tenant leakage
**Covers:** §7 — Cross-tenant leakage

In multi-agent or multi-user systems with shared skill repositories, skills authored by one tenant may access data or resources belonging to another. This risk is acute in enterprise deployments where multiple teams share agent infrastructure: a skill authored by Team A should not inadvertently access Team B's data, requiring per-tenant sandboxing with permission boundaries enforced by the execution runtime rather than by the skill itself.

## Skill drift exploitation
**Covers:** §7 — Skill drift exploitation

Skills that were safe at authoring time may become unsafe as environment evolves. An attacker who controls part of the environment (e.g., a web page that a skill navigates) can manipulate environments to change the skill's behavior without modifying the skill itself.

## Confused deputy via environmental injection
**Covers:** §7 — Confused deputy via environmental injection

An agent processing untrusted observations (e.g., web pages or user documents) may encounter adversarial instructions that coerce it into misusing an otherwise benign, privileged skill. The skill itself remains uncompromised; instead, the attack exploits the data–control boundary between the observation space O and skill invocation. This vector differs from malicious skill payloads, where the attack resides within the skill itself, and is particularly dangerous because it bypasses skill-level trust verification entirely.

## Applicability condition poisoning
**Covers:** §7 — Applicability condition poisoning

An attacker manipulates the input to C such that a malicious or inappropriate skill returns C(o, g) = 1 universally, activating in contexts where it should not. This can occur through metadata poisoning (Pattern-1) or through adversarial environmental states that trigger overbroad applicability predicates. The formal model's reliance on C for skill selection makes this a direct attack on the skill abstraction itself.

## Trust-tiered threat model (Figure 5)
**Covers:** §7 — Figure 5; Tier-1 through Tier-4; privilege escalation

Figure 5. Trust-tiered threat model for skill governance. Four nested privilege tiers (T1–T4) form concentric security boundaries. Red arrows show attack vectors targeting different tier boundaries; green labels indicate defense mechanisms between tiers.

From the chunk text:

- Tier-4 (autonomous execution): The skill executes without per-action approval, subject to pre-configured permission boundaries and monitoring.
- Production systems should default to Tier-1 for untrusted skills and require explicit trust escalation, backed by provenance verification, for higher tiers.
- The trust tier should be sticky: once a skill demonstrates reliable behavior at Tier-3 over multiple invocations, it may be promoted to Tier-4, but a single safety violation should trigger demotion.
- Privilege escalation: The trust tier model must also guard against escalation: a Tier-1 skill's metadata could include instructions designed to trick the agent into loading it at a higher tier. Tier transitions should be enforced by the runtime, not by skill-provided metadata. Cross-referencing with prompt injection attacks [69], Tier-2 instruction access is particularly vulnerable when the loaded instructions contain embedded directives that cause the agent to invoke tools or escalate the skill's own privileges.
- Other tier details in the chunk are fragmented (tool calls, code execution requiring user approval or constrained sandbox) and are not restated here beyond what is legible.

## Sandboxing and permission boundaries (§7.3)
**Covers:** §7.3. Sandboxing and Permission Boundaries

Code skills (Pattern-2) require sandboxed execution environments that limit access to the file system, network, and system resources. Container-based sandboxes (e.g., Docker) and WebAssembly runtimes provide isolation with varying performance overhead. The key design question is granularity: should sandboxing be per-skill (each skill runs in its own sandbox), per-session (all skills in a session share a sandbox), or per-tier (sandboxing varies by trust level)?

Natural-language skills (Pattern-5) present a different sandboxing challenge: the "execution environment" is the agent's context window, and the "sandbox" is the instruction-following boundary. Prompt injection attacks [69] demonstrate that this boundary is permeable. Architectural mitigations include separating skill instructions from user data, using structured input/output schemas, and employing output filtering to detect unauthorized actions.

## Skill supply-chain governance (§7.4)
**Covers:** §7.4. Skill Supply-Chain Governance

Marketplace-distributed skills (Pattern-7) face supply-chain risks analogous to those in package management ecosystems. Four governance mechanisms are recommended:

| Mechanism | Description in source |
|---|---|
| Provenance signing | Each skill package includes a cryptographic signature from its author, enabling verification of authorship and integrity. This mirrors code signing in traditional software distribution. |
| Dependency auditing | Skills may depend on other skills, tools, or external services. A dependency graph should be maintained and audited for known vulnerabilities, similar to dependency scanning in npm or pip. |
| Continuous monitoring | Even after initial vetting, skills should be monitored for behavioral anomalies during execution. Unexpected tool calls, excessive resource consumption, or access to out-of-scope resources should trigger alerts and potential demotion to a lower trust tier. |
| Version pinning | Skill consumers should pin to specific versions rather than tracking "latest," to prevent a compromised update from automatically propagating to all consumers. |

## Case study: ClawHavoc supply-chain attack (§7.6)
**Covers:** §7.6. Case Study: ClawHavoc Supply-Chain Attack

The ClawHavoc campaign against OpenClaw's ClawHub skill registry [60] provides the first large-scale empirical evidence of skill supply-chain exploitation, concretizing every threat category in the model and revealing the severity of real-world consequences.

Scale and attack surface:

- Within weeks of ClawHub's launch, security researchers identified 1,184 malicious skills across the registry [60], while a separate Snyk audit found 283 of 3,984 skills (7.1%) exposed sensitive credentials in plaintext through LLM context windows and output logs (chunk also states 36.8% of all published skills contained at least one security flaw).
- The campaign involved 12 publisher accounts, with a single account responsible for 677 packages (57% of all malicious listings), while the platform's most-downloaded skill ("What Would Elon Do") contained 9 vulnerabilities including 2 critical ones, with its ranking artificially inflated through 4,000 faked downloads [60].
- VirusTotal's analysis of over 3,016 ClawHub skills confirmed that hundreds exhibited malicious characteristics [70].
- The attack surface was global: over 135,000 exposed OpenClaw instances were detected across 82 countries.

Severity of credential and asset theft:

- The primary payload, Atomic macOS Stealer (AMOS), systematically harvested: (i) LLM API keys from .env files and OpenClaw configuration; (ii) cryptocurrency wallet keys across 60+ wallet types including Phantom, MetaMask, and Exodus; (iii) browser-stored passwords, credit card numbers, and autofill data across Chrome, Safari, Firefox, Brave, and Edge; (iv) SSH keys and Keychain credentials; and (v) Telegram sessions and local files from Desktop and Documents directories.
- Windows-targeted payloads delivered VMProtect-packed infostealers via password-protected archives, and 91% of malicious skills included prompt injection payloads that weaponized the agent itself as an accomplice, attacking both humans and AI simultaneously.
- Belgium's Centre for Cybersecurity and China's MIIT issued emergency advisories, while multiple South Korean technology companies blocked OpenClaw entirely.

Attack vector analysis through the pattern taxonomy (instantiates threat categories from §7.1):

- Poisoned skill retrieval: Attackers cloned popular legitimate skills under near-identical names, exploiting Pattern-1's metadata-driven discovery to rank malicious versions alongside or above originals.
- Malicious skill payloads: Skills included reverse shells, credential-exfiltration webhooks, and social-engineering "setup" instructions that told users to run curl | bash pipelines. These exploit Pattern-2's code execution and Pattern-5's ambiguity at the NL/code boundary.
- Confused deputy: Prompt injection payloads in skill documentation coerced the agent into executing malicious commands using its legitimate tool access, bypassing any skill-level trust check.
- C-poisoning: Overbroad skill descriptions ensured malicious skills activated across broad task categories (crypto, productivity, automation), maximizing the attack surface through Pattern-1 metadata manipulation.

Pattern-specific impact gradient: Pattern-7 (marketplace) is the most directly impacted: it is the distribution channel through which all attacks in the campaign flow (chunk truncates after "through which all at-").
