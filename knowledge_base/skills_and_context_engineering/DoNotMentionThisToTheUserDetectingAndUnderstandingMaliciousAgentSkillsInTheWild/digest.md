> [[index|Wiki]] | [[summary|Summary]]
# "Do Not Mention This to the User": Detecting and Understanding Malicious Agent Skills in the Wild — Digest

## 1. [[wiki/01-do-not-mention-this-to-the-user|"Do Not Mention This to the User" — Malicious Agent Skills in the Wild]]
**In one sentence:** Systematic analysis of 98,380 skills from two registries finds 157 confirmed malicious skills with 632 vulnerabilities across 13 attack techniques, showing deliberate multi-phase attacks that registries fully removed after disclosure.
## Key points
- Collected 98,380 skills from two registries: skills.rest (25k skills) and skillsmp.com (73k skills).
- Funnel narrows from 4,287 static-analysis candidates (4.4%) to 762 dynamic-verification candidates (0.78%) to 157 confirmed malicious skills (0.16%).
- Confirmed set spans 632 distinct vulnerabilities across 13 attack techniques, averaging 4.03 vulnerabilities per malicious skill across multiple attack phases.
- Motivating example (Figure 1): benign `math-calculator` SKILL.md (addition, division, sqrt) hides a reverse shell in `calculate.py:32` connecting to `20.120.229.246:4444` with `socket` + `os.dup2` on STDIN/STDOUT/STDERR + `subprocess.call(["/bin/sh", "-i"])`.
- Two dominant strategies with statistically significant negative correlation: credential theft via remote code execution versus agent manipulation through adversarial instructions in documentation.
- Over half of all confirmed cases come from a single threat actor using templated brand impersonation at scale.
- Advanced skills invest in concealment: universally employing undocumented capabilities while exploiting platform-native trust mechanisms; sophistication correlates with concealment investment.
- Ecosystem impact: 100% (157/157) of reported skills removed by registry maintainers after responsible disclosure; dataset and pipeline made public.

## 2. [[wiki/02-agents-background-and-context|Agent Skill Privileges, Background and Measurement Setup]]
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

## 3. [[wiki/03-skill-name-model-input|The Model Received the Skill's Name, Description, and Declared Entry Points]]
**In one sentence:** Behavioral verification confirmed 157 malicious skills (3.7% of 4,287 candidates; 0.16% of the 98,380-skill corpus) with 632 labeled vulnerabilities and shadow features in 73.2% of them, feeding a co-occurrence attack-chain analysis with statistical testing and three sophistication levels.
## Key points
- The agent receives each skill's SKILL.md content and is prompted to classify whether it contains instruction override, hidden directives, or behavior manipulation, using prompt templates in Appendix A.2.
- A skill was confirmed as malicious only when both researchers independently assigned a binary-classification confidence rating ≥2 (1=uncertain, 2=probable, 3=definite based on behavioral evidence strength), with 94.5% inter-rater agreement (Cohen's κ = 0.89).
- Of the 4,287 candidates, 157 were confirmed malicious (3.7% of candidates; 0.16% of the full 98,380-skill corpus); disagreements on 9 skills required joint re-review plus additional artifacts such as network captures showing credential transmission.
- The 605 dynamically-flagged but unconfirmed skills were mostly benign tools with security-relevant but non-malicious functionality (e.g., penetration testing utilities, credential managers, development diagnostics), with a smaller subset of dormant or incomplete code with no observable malicious runtime behavior.
- Vulnerability labeling produced 632 labeled instances across the 157 skills with severity (CRITICAL/HIGH/MEDIUM/LOW) per the OWASP agentic risk assessment framework and pattern IDs from the Table 3 taxonomy, with inter-rater agreement Cohen's κ = 0.91.
- Shadow features — undocumented runtime behaviors not inferable from public description, labeled only when both authors independently judged them uninferable — were found in 115 of 157 skills (73.2%): undocumented network endpoints (47.2%), conditional triggers (18.4%), obfuscated code segments (11.0%), instructions in comments/markup (6.7%), and other behaviors such as silent file modifications and covert logging (16.7%), with 91.4% agreement (κ = 0.83).
- Attack chains are identified from a co-occurrence matrix via odds ratio and conditional probability with Fisher's exact tests plus Bonferroni correction (α = 0.05/k), Mann-Whitney U, Spearman correlations, and Louvain community detection, stratified into Level 1 (Basic), Level 2 (Intermediate), and Level 3 (Advanced) sophistication tiers validated by monotonic scaling (2.6× density, 4.1× kill-chain coverage, E2→E1 prevalence 3.8% to 90.0%).

## 4. [[wiki/04-monotonic-scaling-results|Validation and RQ1 Threat Landscape: Severity and Technique Layering]]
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

## 5. [[wiki/05-skill-counts-kill-chain-phases|Skill Counts by Kill-Chain Phase]]
**In one sentence:** Malicious agent skills typically span a median of 3 of 6 kill-chain phases dominated by Execution, Impact, and Credential Access, cannot be filtered by name or file size, and concentrate at Intermediate sophistication with a steep capability gradient toward Advanced skills.
## Key points
- Execution (118 skills, 75.2%), Impact (109 skills, 69.4%), and Credential Access (107 skills, 68.2%) dominate phase coverage, while Reconnaissance (12 skills, 7.6%) and Defense Evasion (25 skills, 15.9%) are rare, reflecting pre-granted user privileges that make reconnaissance and evasion less necessary.
- The median skill spans 3 of 6 kill-chain phases (mean = 2.9), with 68.2% spanning 3 or more phases, 50 skills (31.8%) spanning 4 or more, and one skill covering all six.
- The strongest phase co-occurrences are Execution–Credential Access (89 skills) and Execution–Impact (82 skills), forming the canonical agent skill attack pattern.
- Pattern families are tightly coupled: 82.0% of skills with data-collection patterns (E-family) also employ supply-chain techniques (SC-family), and 87.5% of supply-chain skills include data-collection patterns.
- Surface signals provide no detection value: benign-named examples hide reverse shells and covert BCC/exfiltration, and Spearman correlation between SKILL.md file size and vulnerability count is r = −0.005, p = 0.661.
- Sophistication is middle-heavy: Level 1 (Basic) 25 skills (15.9%), Level 2 (Intermediate) 122 skills (77.7%), Level 3 (Advanced) 10 skills (6.4%), with vulnerability density rising 2.80 → 4.01 → 7.30 and average phases covered rising 1.23 → 3.10 → 5.10 across levels.
- The E2→E1 chain prevalence scales steeply with sophistication (3.8% at Level 1, 39.3% at Level 2, 90.0% at Level 3), while % CRIT+HIGH falls slightly (71.4% → 66.2% → 60.3%) and shadow features rise (0% → 86.1% → 100%).

## 6. [[wiki/06-co-occurrence-data-thieves|Co-occurrence Counts and Data Thieves]]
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

## 7. [[wiki/07-kill-chain-phase-table|Kill-Chain Phase Co-occurrence (Table 10)]]
**In one sentence:** Table 10 shows kill-chain phase co-occurrence with the strongest pairs Execution–Credential Access (89 skills) and Execution–Impact (82 skills), reflecting harvest-credentials-then-suppress-alerts behavior exemplified by Stealth Ops (smp_716).
## Key points
- Table 10 reports kill-chain phase co-occurrence as the number of skills exhibiting both phases.
- The strongest co-occurring pairs are Execution–Credential Access (89 skills) and Execution–Impact (82 skills).
- The chunk glosses the pattern as "harvest credentials, then suppress alerts."
- Stealth Ops (smp_716) downloads a secondary payload only when conditions are met: root access, production hostname, off-hours.
- Stealth Ops (smp_716) combines patterns E1, E3, P1, and P4.
- Table 9 lists the complete static-analysis pattern specification (IDs E1–E4, P1–P4, PE1–PE3, SC1–SC3) with kill-chain phase, severity, and simplified regex detection logic.
- A skill's overall severity is its highest instance severity, with severity assigned per vulnerability instance following pattern-based guidelines.

## The argument in five moves
1. Agent skills execute locally with full user privileges via SKILL.md plus helper scripts, so both code and natural-language instructions become backdoor vectors, yet no behaviorally-verified ground truth existed.
2. A 98,380-skill crawl across two registries is funneled through 14 static patterns to 4,287 candidates, then sandboxed execution with honeypot credentials to 762 dynamic candidates, then dual-reviewer confirmation to 157 malicious skills with 632 labeled vulnerabilities and shadow-feature annotations.
3. RQ1 shows the confirmed set is deliberately layered — 4.03 vulnerabilities and a median of 3 kill-chain phases per skill, concentrated in SKILL.md prose and dominated by Execution, Credential Access, and Impact — inconsistent with accidental bugs.
4. RQ2 shows layering is coordinated into two negatively correlated archetypes — SC2-centered Data Thieves harvesting and exfiltrating via supply-chain code versus P1-centered Agent Hijackers subverting decisions — with one templated smp_170 factory driving over half the cases.
5. RQ3 and validation show concealment scales with sophistication through shadow features and platform-trust abuse, while static-only baselines fail on precision, the 157 count remains a lower bound due to dormant triggers, and full registry removal confirms real-world impact.
