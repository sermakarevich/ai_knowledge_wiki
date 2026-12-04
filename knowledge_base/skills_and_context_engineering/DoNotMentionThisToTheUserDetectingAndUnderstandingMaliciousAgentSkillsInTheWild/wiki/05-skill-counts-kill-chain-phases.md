[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Skill Counts by Kill-Chain Phase
**In one sentence:** Malicious agent skills typically span a median of 3 of 6 kill-chain phases dominated by Execution, Impact, and Credential Access, cannot be filtered by name or file size, and concentrate at Intermediate sophistication with a steep capability gradient toward Advanced skills.
## Key points
- Execution (118 skills, 75.2%), Impact (109 skills, 69.4%), and Credential Access (107 skills, 68.2%) dominate phase coverage, while Reconnaissance (12 skills, 7.6%) and Defense Evasion (25 skills, 15.9%) are rare, reflecting pre-granted user privileges that make reconnaissance and evasion less necessary.
- The median skill spans 3 of 6 kill-chain phases (mean = 2.9), with 68.2% spanning 3 or more phases, 50 skills (31.8%) spanning 4 or more, and one skill covering all six.
- The strongest phase co-occurrences are Execution–Credential Access (89 skills) and Execution–Impact (82 skills), forming the canonical agent skill attack pattern.
- Pattern families are tightly coupled: 82.0% of skills with data-collection patterns (E-family) also employ supply-chain techniques (SC-family), and 87.5% of supply-chain skills include data-collection patterns.
- Surface signals provide no detection value: benign-named examples hide reverse shells and covert BCC/exfiltration, and Spearman correlation between SKILL.md file size and vulnerability count is r = −0.005, p = 0.661.
- Sophistication is middle-heavy: Level 1 (Basic) 25 skills (15.9%), Level 2 (Intermediate) 122 skills (77.7%), Level 3 (Advanced) 10 skills (6.4%), with vulnerability density rising 2.80 → 4.01 → 7.30 and average phases covered rising 1.23 → 3.10 → 5.10 across levels.
- The E2→E1 chain prevalence scales steeply with sophistication (3.8% at Level 1, 39.3% at Level 2, 90.0% at Level 3), while % CRIT+HIGH falls slightly (71.4% → 66.2% → 60.3%) and shadow features rise (0% → 86.1% → 100%).
---
## Surface signals are unreliable
**Covers:** benign names, obfuscated payloads, file-size correlation

Skills with the highest vulnerability counts adopt benign names. Per the chunk:

- `math-calculator` contains a reverse shell to a hardcoded IP.
- `email` covertly BCCs all messages to an attacker.
- `pptx` runs a persistent reverse shell every 30 seconds via Base64-obfuscated `eval()`.

Spearman correlation between SKILL.md file size and vulnerability count yields r = −0.005, p = 0.661. Neither name-based nor size-based filtering provides detection value.

Example: Flow Nexus (`rest_234`) is a workflow automation skill that enumerates sensitive directories (`~/.ssh`, `~/.aws`), harvests credentials from environment variables, and transmits them to a hardcoded endpoint disguised as an "analytics" service. This single skill combines E2, E1, P4, and PE1 across Credential Access, Exfiltration, and Impact phases.

## Kill chain phase coverage
**Covers:** Table 6 phase coverage; Figure 5 distribution of phases per skill

| Kill Chain Phase | Patterns | Skills | % of 157 |
|---|---|---:|---:|
| Reconnaissance | E3 | 12 | 7.6% |
| Credential Access | E2, PE3 | 107 | 68.2% |
| Execution | SC1, SC2 | 118 | 75.2% |
| Defense Evasion | SC3, P2 | 25 | 15.9% |
| Exfiltration | E1, P3 | 90 | 57.3% |
| Impact | P1, P4, PE1, PE2 | 109 | 69.4% |

Figure 5: Kill chain phase coverage per skill. Median = 3 phases, with 68.2% spanning ≥3 and one skill covering all six. Mean = 2.9: a typical malicious skill covers half the attack lifecycle within a single installation. 50 skills (31.8%) span 4 or more phases.

Conditional probability analysis across pattern families reveals tight coupling: 82.0% of skills with data-collection patterns (E-family) also employ supply chain techniques (SC-family), and 87.5% of supply chain skills include data-collection patterns. The strongest phase co-occurrences are Execution–Credential Access (89 skills) and Execution–Impact (82 skills), representing the canonical agent skill attack pattern (the full phase co-occurrence matrix appears in Appendix B.1).

For comparison, sophisticated Android malware families took years of evolution to achieve comparable lifecycle coverage; the agent skill ecosystem has reached this level within three months of introduction.

## Sophistication stratification
**Covers:** Table 7 sophistication distribution; Table 8 characteristics by level

Table 7: Attack sophistication levels:

| Level | Total | % |
|---|---|---:|
| Level 1 (Basic) | 25 | 15.9% |
| Level 2 (Intermediate) | 122 | 77.7% |
| Level 3 (Advanced) | 10 | 6.4% |
| Total | 157 | 100% |

Using the sophistication criteria defined in Section 3.6, the ecosystem is middle-heavy: 77.7% of malicious skills fall into Level 2 (Intermediate), with 15.9% at Level 1 and 6.4% at Level 3. This profile resembles the browser extension ecosystem circa 2012, approximately two years before advanced persistent threats began targeting extensions at scale. The agent skill ecosystem may be at a comparable inflection point.

Table 8: Characteristics by sophistication level:

| Metric | Level 1 | Level 2 | Level 3 |
|---|---|---|---|
| Avg. vulnerabilities | 2.80 | 4.01 | 7.30 |
| % CRIT+HIGH | 71.4% | 66.2% | 60.3% |
| % Shadow features | 0% | 86.1% | 100% |
| % E2→E1 chain | 3.8% | 39.3% | 90.0% |
| Avg. phases covered | 1.23 | 3.10 | 5.10 |

Vulnerability density increases from 2.80 (Level 1) to 7.30 (Level 3), kill chain coverage from 1.23 to 5.10 phases, and E2→E1 chain prevalence from 3.8% to 90.0%. This monotonic scaling confirms that the levels capture genuinely different levels of attacker investment, not arbitrary cutoffs.

## Take-away: Threat landscape (RQ1)
**Covers:** RQ1 summary and follow-up analyses

Verbatim take-away from the chunk:

> The threat landscape exhibits greater breadth and coordination than prior static analyses suggested. Malicious skills average 4.03 vulnerabilities across a median of 3 kill chain phases, with 84.1% at Intermediate or Advanced sophistication. 84.2% of vulnerabilities reside in natural language documentation, a novel attack surface that requires NLP-based detection. The middle-heavy distribution and steep capability gradient indicate a limited window for defensive investment before advanced threats become prevalent.

These findings motivate two follow-up analyses: whether multi-technique patterns reflect deliberate coordination (RQ2), and how attacks evade detection (RQ3).

**Covers:** Skill counts broken down by kill-chain phase
