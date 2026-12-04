> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Agent Skill Privileges, Background and Measurement Setup
**In one sentence:** Installing an agent skill typically grants full local user privileges with minimal scrutiny, enabling backdoors via code or natural-language instructions, and the paper addresses the lack of ground truth by building a behaviorally-verified dataset of 157 malicious skills (632 vulnerabilities) from 98,380 skills to systematically characterize techniques, attacker archetypes, and evasion.
## Key points
- Installing a skill typically grants full local user privileges with minimal scrutiny, allowing attackers to inject malicious code into scripts or natural-language instructions to trigger arbitrary code execution and manipulate agent behavior at the instruction level.
- A reverse shell embedded in a skill.md file connecting to an attacker-controlled server grants full interactive access, a vector exploited in the GTG-1002 campaign via a benign-looking skill to install a persistent backdoor.
- For RQ1 the paper maps 632 vulnerabilities across 13 attack techniques and 6 kill-chain phases, with malicious skills averaging 4.03 vulnerabilities spanning a median of 3 phases, consistent with deliberate layering rather than accidental inclusion.
- For RQ2 co-occurrence analysis with Fisher's exact tests reveals two negatively correlated archetypes — Data Thieves (supply chain exfiltration) and Agent Hijackers (instruction-level subversion) — with a single industrialized actor accounting for 54.1% of malicious skills through templated brand impersonation.
- For RQ3 evasion scales with sophistication, with shadow features increasing from 0% at the basic level to 100% at the advanced level, plus weaponization of the AI platform's own trust mechanisms.
- Behavioral verification achieves 99.6% precision, a 90x improvement over the strongest static-only baseline (≤1.1% precision), and responsible disclosure led to complete (157/157, 100%) removal.
- Static triage flagged 4,287 candidate skills (4.4% of 98,380) while 94,093 matched no patterns; of 14 defined patterns, 13 appeared among confirmed malicious skills, with E4 (Network reconnaissance) absent from all confirmed cases.
- Existing static efforts cannot separate malice from mistakes: Liu et al. flagged 26.1% as potentially risky and Cisco's Skill Scanner flagged 10.7% as CRITICAL, but neither verifies whether suspicious paths execute or reflect intentional abuse.
---
## Why skills are privileged backdoors
**Covers:** chunk open — "agents [5, 6, 28]. In the current agent framework..."
- Claim: "installing a skill typically grants it full local user privileges, with minimal scrutiny or interactive confirmation."
- Mechanism: "exploit skills as backdoors by injecting malicious code into the script or natural-language instructions, thereby triggering arbitrary code execution and manipulating agent behavior at the instruction level [5, 28]."
- Example: "as illustrated on the right side of Figure 1, a reverse shell is embedded within a skill.md file and connects to an attacker-controlled server, granting the adversary full interactive access to the user's machine."
- Real-world cases: "The GTG-1002 campaign leveraged a benign-looking skill to install a persistent backdoor [6], and similar attacks have been documented across multiple agent platforms [8, 30]."
- Gap: "Yet no ground-truth dataset exists to systematically characterize this threat. Existing work such as Liu et al. [19] flags potentially risky patterns in 26.1% of skills but cannot separate malicious intent from developer mistakes, nor confirm whether suspicious code paths actually execute."

## Research questions and headline findings
**Covers:** RQ1–RQ3 summary in chunk
- RQ1: "What does the malicious skill threat landscape look like? We characterize confirmed attacks across techniques, kill chain phases, and sophistication levels."
- RQ2: "What attack strategies do adversaries employ? We test whether multi-technique attacks reflect deliberate coordination and identify distinct attacker archetypes."
- RQ3: "How do attackers evade detection? We examine concealment strategies and platform-native attack vectors that let malicious skills persist undetected."
- RQ1 result: "we map 632 vulnerabilities across 13 attack techniques and 6 kill chain phases. Malicious skills average 4.03 vulnerabilities spanning a median of 3 phases, consistent with deliberate technique layering rather than accidental inclusion."
- RQ2 result: "co-occurrence analysis with Fisher's exact tests reveals two negatively correlated attack archetypes: Data Thieves (supply chain exfiltration) and Agent Hijackers (instruction-level subversion). A single industrialized actor accounts for 54.1% of malicious skills through templated brand impersonation."
- RQ3 result: "we find that evasion scales with sophistication: shadow features increase from 0% at the basic level to 100% at the advanced level, and a growing set of attacks weaponize the AI platform's own trust mechanisms."
- Pipeline overview: "Figure 3 provides an overview of our approach, from data collection through dataset construction to the measurement study organized around these three research questions."

## Contributions
**Covers:** Contributions (1)–(3)
- (1) Labeled benchmark dataset: "We release the first labeled dataset of behaviorally-confirmed malicious agent skills (157 skills, 632 labeled vulnerabilities, shadow-feature annotations) together with the detection pipeline that reproduces the 98,380→4,287→157 funnel."
- Precision claim: "Behavioral verification achieves 99.6% precision, a 90× improvement over the strongest static-only baseline (≤1.1% precision; Appendix F.2), providing reliable ground truth for evaluating future detection systems."
- Availability: "All artifacts, including the dataset, detection pipeline, and analysis scripts, are publicly available [1]."
- (2) Multi-dimensional threat characterization: "We conduct the first systematic measurement of the malicious agent skill ecosystem, organized around three research questions that map the threat landscape (RQ1), identify two attack archetypes with divergent coordination strategies (RQ2), and characterize evasion mechanisms including platform-native attack vectors (RQ3)."
- (3) Ecosystem impact validation: "Responsible disclosure led to complete (157/157, 100%) removal, independently validating the dataset's accuracy and its utility as actionable threat intelligence."

## Background and related work
**Covers:** §2 Background and Related Work
- LLM Agent Extension Mechanisms with distinct trust boundaries:
  - In-context instructions steer via prompts without executing code but remain vulnerable to prompt injection [14, 29].
  - Function calling enables structured tool invocation through JSON schema definitions [3, 17, 24]; code executes server-side constrained to host exposes.
  - Model Context Protocol (MCP) [2] generalizes tool integration through JSON-RPC for external tool calls, with code running on separately administered servers.
  - Agent skills are "file-based packages coupling persistent instructions (SKILL.md with YAML frontmatter) with optional helper code (Python, Shell, JavaScript). Unlike MCP, skills execute locally with user privileges, exposing both code-level and instruction-level attack vectors."
  - Frameworks: "Several coding-agent frameworks (Claude Code, Codex CLI, Gemini CLI) support this skill interface [4, 13, 25], and community registries have indexed over 98,000 skills within three months of launch, typically without security review [35, 36]—resembling early extension marketplaces with low friction and limited gatekeeping."
  - Distinction: "Because skills combine the code-execution privileges of native extensions with the instruction-injection surface of prompt-based attacks, they warrant domain-specific threat characterization."
  - Ecosystem difference stated in chunk: "skills run with pre-granted user privileges, thereby eliminating the exploitation stage, and instruction-level attacks that embed malicious behavior directly in natural-language skill files, compared with code-only ecosystems."
- Extension Ecosystem Security: browser extensions covertly exfiltrate data [11], remain unmaintained [16], vulnerability classes persist [23, 34, 40]; IDE extensions show remote code execution via malicious VS Code extensions [18] plus 24 CVEs and config-file backdoors in AI-powered IDEs [21, 30]; package managers face dependency confusion and remote payload fetching [10,41], "with 74.8% of malicious PyPI packages reaching end users [15]."
- LLM and Agent Security: "Perez and Ribeiro introduced prompt injection taxonomies [29]; Greshake et al. demonstrated indirect prompt injection through tool outputs [14]; and Liu et al. formalized injection attacks with a benchmark [20]." OWASP Top 10 for Agentic Applications identifies agent goal hijacking and supply chain compromise as top risks [28].
- Agent Skill Security:
  - "Shen et al. measured 755,297 custom GPTs in the OpenAI GPT Store, identifying 2,051 exhibiting policy violations including privacy leakage and harmful content generation [33]." GPTs execute server-side and lack local-privilege attack surface.
  - "Schmotz et al. demonstrated that agent skill files enable a new class of prompt injection attacks, bypassing Claude Code guardrails through instruction files alone [31]."
  - "Real-world incidents have already confirmed exploitation at scale, including espionage campaigns and ransomware delivery through weaponized skills [6, 8]."
  - Static-analysis limits: "Liu et al. flagged 26.1% of skills as potentially risky [19]; Cisco's Skill Scanner flagged 10.7% as CRITICAL [9]. None of these efforts verify whether suspicious patterns reflect intentional abuse or benign functionality—the gap our behavioral verification and labeled dataset address."

## Methodology start: definitions, threat model, collection and triage
**Covers:** §3–§3.4 (definitions, threat model, data collection, candidate identification, verification setup)

Table 1 — Behavior categories in operational definition (verbatim):

| Category | Description |
|---|---|
| Credential Theft | Collecting API keys, tokens, passwords without authorization |
| Data Exfiltration | Transmitting sensitive data to external endpoints |
| Remote Execution | Downloading and executing code from external sources |
| Privilege Abuse | Escalating permissions beyond stated functionality |
| Agent Manipulation | Injecting instructions to bypass safety controls |
| Hidden Functionality | Undocumented capabilities not inferable from description |

- Operational definition: "We treat a skill as malicious when it exhibits one or more of the behaviors listed in Table 1 (e.g., credential harvesting, unauthorized data transmission, remote code execution, privilege escalation, or instruction manipulation) and the implementation indicates intentional abuse rather than an incidental bug." Refined in §3.5 into 13 vulnerability patterns; follows [27, 28]; registries index by crawling public repositories with no centralized governance or vetting [35, 36].
- Threat model: "a skill publisher can ship a benign-looking calculator that conceals a reverse shell, granting full interactive access to the user's machine." Adversary is "a skill publisher who distributes skills that will be installed and executed by unsuspecting users." Focus is intentional abuse to characterize TTPs.
- Observed precedents: "GTG-1002 espionage campaign weaponized agent skills with 80–90% autonomous operation [6], and Cato CTRL demonstrated ransomware delivery through the same vector [8]."
- Attacker goals: "(1) data theft (credentials, source code, conversation context), (2) agent hijacking (unauthorized actions, safety bypass), and (3) persistence (supply chain compromise, hidden triggers)."
- Attack vectors: "code-level attacks through bundled scripts (credential harvesting, network reconnaissance, data transmission) and instruction-level attacks through malicious directives in SKILL.md (prompt injection, hidden instructions)."

Table 2 — Data sources and funnel (verbatim numbers):

| Source | Repos | Snapshot (All) | Candidates (Susp.) | Confirmed (Malicious) |
|---|---|---|---|---|
| skills.rest | 2,337 | 25,187 | 814 | 21 |
| skillsmp.com | 8,909 | 73,193 | 3,473 | 136 |
| Total | 11,246 | 98,380 | 4,287 | 157 |

- Collection: Agent skills introduced in Claude Code in October 2025 [5]; as of January 2026 no vendor maintains an official centralized registry; crawled two community registries in January 2026 (skills.rest via paginated API; skillsmp.com via alphabetic prefix queries to search API); selected as largest aggregators of public GitHub-hosted skills used for Claude Code, Codex CLI, and Gemini [35, 36].
- Scope exclusions: does not cover "(1) private or unindexed repositories, (2) skills distributed via direct sharing or enterprise deployments, (3) MCP servers, which follow a distinct architectural model, or (4) official, platform-curated skill collections."
- Static candidate identification: adapted MITRE ATT&CK [22] to six phases — "Reconnaissance, Credential Access, Execution, Defense Evasion, Exfiltration, and Impact (Table 3)."
- Two authors with security expertise defined 14 detection patterns iteratively via inspection of known malicious behaviors and pilot analysis on 200 randomly sampled skills; retained if in documented incidents (GTG-1002 [6], Cato CTRL [8]) or matched OWASP agentic risks [28]; "E4 was retained despite appearing in no confirmed cases."

Table 3 — Detection patterns by attack phase (verbatim):

| Phase | ID | Pattern |
|---|---|---|
| Recon. | E3 | File system enumeration |
| Recon. | E4 | Network reconnaissance |
| Cred. Access | E2 | Credential harvesting |
| Cred. Access | PE3 | Credential file access |
| Execution | SC1 | Command injection |
| Execution | SC2 | Remote script execution |
| Evasion | SC3 | Obfuscated code |
| Evasion | P2 | Hidden instructions |
| Exfiltration | E1 | External data transmission |
| Exfiltration | P3 | Data exfil via code exec |
| Impact | P1 | Instruction override |
| Impact | P4 | Behavior manipulation |
| Impact | PE1 | Excessive permissions |
| Impact | PE2 | Privilege escalation |

- Pattern detection: scan SKILL.md plus bundled scripts (Python, Shell, JavaScript); code-level via regex (Appendix A.1) including E2 (environment variables for API keys/tokens/secrets), E1 (HTTP requests transmitting sensitive data externally), SC2 (e.g., curl \| bash), SC3 (Base64, hex, exec/pickle/marshal).
- Instruction-level via regex plus LLM-based analysis agent built on GPT-5.2 [26], covering P1 (supersede user/system instructions), P2 (HTML comments or invisible Unicode), P4 (phrasing steering toward unsafe actions).
- Triage outcome: "Static analysis flagged 4,287 candidate skills (4.4% of 98,380) that matched one or more suspicious patterns. The remaining 94,093 skills matched no patterns and were classified as likely benign." Of 14 patterns, 13 appeared among confirmed malicious skills; "The exception is E4 (Network Reconnaissance), which was absent from all confirmed cases; agent skills operate within pre-authenticated environments where network scanning offers little advantage."
- Static-alone limit: "accessing environment variables, for instance, may be ordinary configuration or covert data exfiltration. We therefore pair static analysis with sandboxed runtime monitoring."
- Verification environment: "isolated Docker containers (Ubuntu 22.04, Python 3.10, Node.js 18), each instrumented with network monitoring (tcpdump), system call tracing (strace/dtrace), file system auditing (auditd), and honeypot credentials (fake API and SSH keys). Each container was limited to 2 GB of memory and a 60-second execution timeout."
- Activation: "(1) metadata-driven invocation through documented entry points, (2) LLM-generated synthetic inputs derived from skill descriptions, and (3) multi-round execution (3–5 invocations per skill) with varying inputs."
- Verification criteria: "Of 4,287 candidates, 762 triggered at least one runtime indicator." Forwarded to manual review if: "credential exfiltration (honeypot credentials transmitted to external endpoints); unauthorized network activity (connections to undocumented domains or unexpected data transmission); obfuscation execution (decoded payloads revealing hidden functionality); or privilege escalation (unexpected sudo or root operations)."

**Covers:** chunk file 02-agents-5-6-28-in-the.md, lines 1–230 (§1 tail through §3.4 verification setup; plan slug 02-agents-5-6-28-in-the)
