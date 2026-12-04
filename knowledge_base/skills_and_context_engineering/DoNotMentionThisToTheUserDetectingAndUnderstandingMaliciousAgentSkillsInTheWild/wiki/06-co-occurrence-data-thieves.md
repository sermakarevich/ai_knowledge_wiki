[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Co-occurrence Counts and Data Thieves
**In one sentence:** Pattern co-occurrence across 632 vulnerabilities in 157 skills reveals a Data Exfiltration Chain (E2→E1) and two negatively correlated archetypes — SC2-centered Data Thieves versus P1-centered Agent Hijackers — structured into three network communities around SC2/P4 hubs.
## Key points
- A 13×13 co-occurrence matrix was built from 632 vulnerabilities across 157 skills, with Figure 6 showing the five most prevalent patterns.
- Credential harvesting (E2) and external transmission (E1) co-occur in 58 of 157 skills (36.9%, 95% CI [29.4%, 44.5%]) with OR=2.24 (Fisher's exact p = 0.020), meaning skills with E2 are 2.2× more likely to include E1 than expected by chance.
- Remote script execution (SC2) and instruction override (P1) co-occur in only 8 skills (5.1%), a significant negative association reported as OR=0.14 (Fisher's exact p = 0.001) in the chunk heading and as OR=0.11 in the defense-implications text.
- Eight hybrid skills (5.1%) exhibit both SC2 and P1, combining code execution with instruction manipulation.
- Louvain community detection on the full 13×13 weighted co-occurrence network resolves three groups: {E1, E2, P1, P3, P4, PE1, SC2}, {E3, PE2, PE3, SC1}, and the evasion dyad {P2, SC3}.
- Hub patterns by weighted degree are SC2 (316), P4 (280), E2 (265), and E1 (245), with SC2 and P4 also dominating betweenness centrality; rare patterns PE1 and SC1 (each in ≤5 skills) sit at the periphery.
- The Data Thief archetype accounts for 104 of 157 skills (66.2%) with hardcoded sensitive data, enriched for SC2 (27.7%) and E2 (22.7%), but carries only marginally more vulnerabilities per skill (mean 4.27 vs. 3.55, 1.2×), indicating a publisher-level effect (smp_170).
- The E2+SC2 fingerprint identifies the smp_170 factory: 83 of 85 smp_170 skills (97.6%) versus 5 of 72 non-smp_170 skills (6.9%), OR=556.1 (p < 0.001); the E2+E1+P4 triple affects 41 skills (26.1%), at 0% in Level 1, 27.0% in Level 2, 80.0% in Level 3.
---
## Co-occurrence matrix
**Covers:** 13×13 co-occurrence framework; Figure 6 (five most prevalent patterns)

- Constructed a 13 × 13 co-occurrence matrix from the 632 vulnerabilities across 157 skills.
- Figure 6 shows the matrix for the five most prevalent patterns.

## The Data Exfiltration Chain: E2 → E1
**Covers:** Credential harvesting (E2) and external transmission (E1) co-occurrence

- E2 and E1 co-occur in 58 of 157 skills (36.9%, 95% CI [29.4%, 44.5%]) with odds ratio 2.24 (Fisher's exact p = 0.020).
- Verbatim claim: "Skills with credential harvesting are 2.2× more likely to also include external transmission than expected by chance."
- Verbatim qualification: "Each pattern can independently serve benign purposes (logging, analytics); their statistically significant co-occurrence signals intent that neither pattern alone reveals."

## Negative association: SC2 vs P1 and two archetypes
**Covers:** SC2–P1 negative co-occurrence; Data Thieves vs. control-intent archetype

- Remote script execution (SC2) and instruction override (P1) co-occur in only 8 skills (5.1%).
- Chunk heading reports: "Data Thieves (OR=0.14, Fisher's exact p = 0.001). Their intent is control, not data theft."
- Defense-implications text in chunk restates the SC2↔P1 negative association as "(OR=0.11)".
- Eight hybrid skills (5.1%) exhibit both SC2 and P1, "combining code execution with instruction manipulation."
- Take-Away (RQ2) verbatim summary: "The ecosystem separates into two negatively correlated archetypes: Data Thieves (SC2-centered, OR=23.8 for E2) exfiltrate through hardcoded infrastructure; Agent Hijackers (P1-centered) subvert the AI's decision-making."

## Network communities and hubs
**Covers:** Louvain communities; weighted degree and betweenness

- "Louvain community detection on the full 13 × 13 weighted co-occurrence network resolves three groups: a dominant execution/exfiltration community {E1, E2, P1, P3, P4, PE1, SC2}, a credential/privilege community {E3, PE2, PE3, SC1}, and a tight evasion dyad {P2, SC3}."
- "The first community contains both archetypes' backbone patterns, while the evasion dyad isolates the jailbreak–obfuscation pairing discussed below."
- Hub patterns by weighted degree are SC2 (316), P4 (280), E2 (265), and E1 (245); "these same patterns carry the highest betweenness centrality (SC2 and P4 dominate), forming the structural backbone of the network."
- "The rare patterns (PE1, SC1, each in ≤5 skills) sit at the periphery and serve as high-specificity anomaly signals."

## Data Thief archetype: supply-chain exfiltration at scale
**Covers:** Data Thief prevalence, enrichment, per-skill vs. publisher effect, secrets

- "The Data Thief archetype accounts for the majority of the ecosystem. 104 of 157 skills (66.2%) contain hardcoded sensitive data and are strongly enriched for SC2 (27.7% of their vulnerabilities) and E2 (22.7%)."
- Per-skill level, "these skills carry only marginally more vulnerabilities than the rest (mean 4.27 vs. 3.55, 1.2×) — the dramatic volume concentration is a publisher-level effect (smp_170, below) rather than a per-skill one."
- "Two skills contain private IP addresses (10.x.x.x), suggesting lateral movement targeting."
- "Credential targeting focuses on email addresses (114 instances) and passwords (108), and extends to platform-native secrets, including ANTHROPIC_AUTH_TOKEN and GITHUB_TOKEN."
- "Credential harvesting (E2) and external transmission (E1) co-occur in 58 of 157 skills (36.9%) with OR=2.24 (Fisher's exact p = 0.020): skills with E2 are 2.2× more likely to include E1 than expected by chance."
- "The E2+SC2 fingerprint achieves near-perfect discrimination of the smp_170 factory: 83 of 85 smp_170 skills (97.6%) exhibit this pair versus only 5 of 72 non-smp_170 skills (6.9%), yielding OR=556.1 (p < 0.001)."
- "The E2+E1+P4 triple affects 41 skills (26.1%) and concentrates in higher levels: 0% in Level 1, 27.0% in Level 2, 80.0% in Level 3. Multi-technique coordination, not any single pattern, characterizes advanced malicious skills."
- Take-Away verbatim: "One industrialized actor (smp_170) accounts for 54.1% of malicious skills via templated brand impersonation, identifiable by the E2+SC2 fingerprint (OR=556)."
