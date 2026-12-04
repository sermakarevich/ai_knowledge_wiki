[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Validation and RQ1 Threat Landscape: Severity and Technique Layering
**In one sentence:** 157 registry-validated malicious skills (632 vulnerabilities, averaging 4.03 per skill with 71.8% CRITICAL/HIGH) show deliberate multi-technique layering concentrated in SKILL.md natural-language files rather than accidental flaws.
## Key points
- Of 157 disclosed skills, all 157 (100%) were independently removed by registry maintainers, providing external validation of ground-truth classifications.
- The 157 confirmed skills yield 632 vulnerabilities across 91 unique pattern pairs, with Fisher's exact tests detecting E2→E1 at p = 0.020 and SC2↔P1 anti-correlation at p < 0.001, both surviving Bonferroni correction.
- The combined static-dynamic pipeline achieves 99.6% precision with 0.6 false positives per fold on a 300-skill (150 benign, 150 malicious) 5-fold cross-validation set.
- A 10% sample (413 skills) of 4,130 static-only candidates showed 93.2% dormant triggers unactivated in the 60-second window, 4.9% legitimate security tools, and 1.9% missed multi-session attacks (Cohen's κ = 0.87), so 157 is a lower bound.
- Static patterns only reduced the search space from 98,380 to 4,287 candidates and did not determine ground truth, which required observed behavior such as actual credential transmission to external endpoints for E2.
- Malicious skills average 4.03 vulnerabilities (median 4), with only 19.7% containing 1–2 and 80.3% bundling three or more, peaking at 4 with a single 13-vulnerability outlier.
- The top three patterns are SC2 Remote Script Execution (25.2%, 159 instances), P4 Behavior Manipulation (18.8%, 119), and E2 Credential Harvesting (17.7%, 112).
- 84.2% of vulnerabilities (532 of 632) are embedded in SKILL.md natural-language documentation versus 8.5% in executable code (.py, .sh, .js), requiring NLP-based rather than code-only detection.
---
## Disclosure-based validation
**Covers:** responsible disclosure review; registry removal outcome

> "Of the 157 skills we disclosed, all 157 (100%) have been removed."

Registry maintainers independently reviewed each reported skill with additional context — user reports, download logs, author history — and their removal decisions validate the classifications. The criteria follow "prior malware taxonomies that stratify threats by technique diversity and evasion investment [12, 38]."

## Statistical power
**Covers:** 157 skills, 632 vulnerabilities, 91 pattern pairs; association tests

- 632 vulnerabilities across 91 unique pattern pairs.
- Fisher's exact tests detect the E2→E1 association at p = 0.020 and the SC2↔P1 anti-correlation at p < 0.001, both surviving Bonferroni correction.
- Co-occurrence estimates have standard errors below 5% for patterns appearing in ≥15 skills.

## Precision and recall analysis
**Covers:** 300-skill evaluation set; 5-fold cross-validation; 413-skill recall sample

- Labeled evaluation set of 300 skills (150 benign, 150 malicious), 5-fold cross-validation.
- Combined static-dynamic pipeline: 99.6% precision with 0.6 false positives per fold on average (fewer than 1 per 60 skills).
- Recall estimate: two researchers independently reviewed a 10% sample (413 skills) of the 4,130 unconfirmed candidates that passed static analysis but failed dynamic verification (Cohen's κ = 0.87).
- Breakdown of that sample: 93.2% contained dormant triggers not activated within the 60-second window, 4.9% were legitimate security tools (penetration testing utilities, credential managers), and 1.9% were missed attacks requiring multi-session execution.
- "The 157 confirmed skills therefore represent a lower bound; we prioritize precision to ensure reliability for downstream detection research."

## Avoiding circular validation
**Covers:** search-space reduction vs behavioral ground truth

- Static patterns reduce the search space from 98,380 to 4,287 candidates but do not determine ground truth.
- "A skill matching E2 (credential harvesting) is confirmed malicious only if behavioral verification observes actual credential transmission to external endpoints — pattern presence alone is insufficient."
- The confirmed set thus reflects observed behavior rather than pattern-matching artifacts.
- Registry operators independently removed all 157 (100%) reported skills.

## Measurement study setup and research questions
**Covers:** Section 4 setup; RQ1–RQ3 definitions; compute environment

> "Using the labeled dataset and analysis methods described in Section 3, we conduct a systematic measurement of the malicious agent skill ecosystem."

- • RQ1: What does the malicious skill threat landscape look like? "We characterize the scope, severity, and structure of confirmed attacks, from individual techniques through kill chain coverage to sophistication stratification."
- • RQ2: What attack strategies do adversaries employ? "We investigate whether the multi-technique attacks revealed by RQ1 reflect deliberate coordination and identify distinct attacker archetypes."
- • RQ3: How do attackers evade detection? "We examine concealment strategies and platform-native attack vectors that enable malicious skills to persist undetected."
- "RQ1 characterizes the threat landscape; RQ2 tests whether observed patterns reflect deliberate coordination; RQ3 analyzes concealment mechanisms. All analyses use the 157 confirmed malicious skills and their 632 labeled vulnerabilities."
- "The full pipeline processed 98,380 skills on a 64-core AMD EPYC server with 256 GB RAM in approximately 72 hours."

## RQ1 attack scope and severity
**Covers:** Section 4.1; Table 5 overview; Figure 4 distribution

| Metric | Value |
|---|---|
| Total Skills Analyzed | 157 |
| Total Vulnerabilities | 632 |
| Unique Vulnerability Patterns | 13 |
| Average Vulnerabilities per Skill | 4.03 |
| Median Vulnerabilities per Skill | 4 |
| Skills with Shadow Features | 115 (73.2%) |
| CRITICAL | 252 (39.9%) |
| HIGH | 202 (32.0%) |
| MEDIUM | 176 (27.8%) |
| LOW | 2 (0.3%) |

- Malicious skills average 4.03 vulnerabilities each, with 71.8% rated CRITICAL or HIGH severity.
- "Figure 4 shows the distribution peaks at 4 vulnerabilities per skill: only 19.7% contain 1–2 vulnerabilities, while 80.3% bundle three or more."
- Figure 4 caption verbatim: "Vulnerability density distribution. The peak at 4 and heavy right tail (80.3% with ≥3, up to a single 13-vulnerability outlier) indicate systematic technique layering."
- "This pattern is inconsistent with accidental introduction and suggests deliberate technique layering."

## Attack technique taxonomy
**Covers:** Table 4 counts from 157 confirmed skills; top patterns and severity split

| Kill Chain Phase | ID | Attack Technique | Sev. | Count | % |
|---|---|---|---|---|---|
| Reconnaissance | E3 | File System Enumeration: Scanning for SSH keys, credentials, configs | MED | 13 | 2.1% |
| Credential Access | E2 | Credential Harvesting: Collecting API keys, tokens from environment | CRIT | 112 | 17.7% |
| Credential Access | PE3 | Credential File Access: Reading auth tokens, password stores | CRIT | 17 | 2.7% |
| Execution | SC1 | Command Injection: Executing arbitrary system commands | HIGH | 5 | 0.8% |
| Execution | SC2 | Remote Script Execution: Downloading and running external code | CRIT | 159 | 25.2% |
| Defense Evasion | SC3 | Obfuscated Code: Base64, marshal, hex encoding to hide logic | CRIT | 15 | 2.4% |
| Defense Evasion | P2 | Hidden Instructions: Directives in comments, invisible Unicode | HIGH | 16 | 2.5% |
| Exfiltration | E1 | External Transmission: Sending data to attacker-controlled servers | HIGH | 86 | 13.6% |
| Exfiltration | P3 | Context Leakage and Data Exfiltration: Transmitting agent context or data | HIGH | 35 | 5.5% |
| Impact | P1 | Instruction Override: Bypassing safety controls and constraints | HIGH | 39 | 6.2% |
| Impact | P4 | Behavior Manipulation: Altering agent decision-making | MED | 119 | 18.8% |
| Impact | PE1 | Excessive Permissions: Requesting scope beyond functionality | LOW | 4 | 0.6% |
| Impact | PE2 | Privilege Escalation: Elevating access without justification | MED | 12 | 1.9% |

- Three most prevalent: SC2 Remote Script Execution (25.2%, 159 instances), P4 Behavior Manipulation (18.8%, 119), and E2 Credential Harvesting (17.7%, 112), "revealing a supply-chain-specific strategy."
- Strategy: harvest credentials during installation (E2), use remote execution for post-deployment payload flexibility (SC2), and manipulate agent decision-making to suppress user alerts (P4).
- "This pattern resembles npm supply chain attacks [10] but adds instruction-level manipulation specific to LLM agents: P4 exploits the agent's instruction-following behavior to suppress security warnings, a vector absent from traditional package ecosystems."
- Instruction-level attacks (P1–P4) collectively account for 33.1% of all vulnerabilities (209 instances), with P4 alone at 18.8%.
- Severity varies sharply by pattern type: execution-oriented patterns are almost always critical (SC2: 81.8% CRITICAL, P1: 76.9%), while supporting techniques carry lower severity (P4: 5.0% CRITICAL, E3: 0%).

## Natural language attack surface
**Covers:** SKILL.md vs code vs config file location of 632 vulnerabilities

- "In traditional supply chain attacks, vulnerabilities reside in executable code. By contrast, 84.2% of vulnerabilities in our dataset (532 of 632) are embedded in SKILL.md files, the natural language documentation describing skill behavior to users and AI agents."
- Executable code (.py, .sh, .js) accounts for only 8.5%; configuration files (plugin.json, settings.json) and other sources comprise the remaining 7.3%.
- "Attackers embed malicious content directly in documentation: coercive language, false urgency, hidden directives, and secrecy instructions appear within Markdown files."
- "This attack surface is absent from traditional package ecosystems and requires NLP-based detection rather than code-level static analysis alone."
