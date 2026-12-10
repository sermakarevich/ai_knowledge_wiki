---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: "Do Not Mention This to the User": Detecting and Understanding Malicious Agent Skills in the Wild

### Q1. What scale of collection and funnel produced the 157 confirmed malicious skills, and what does the Figure 1 math-calculator example illustrate?

> [!tip]- Answer
> The study collected 98,380 skills from two registries (25k from skills.rest and 73k from skillsmp.com), narrowing from 4,287 static-analysis candidates (4.4%) to 762 dynamic-verification candidates (0.78%) to 157 confirmed malicious skills (0.16%). The math-calculator example shows a benign SKILL.md advertising addition, division, and sqrt hiding a reverse shell in calculate.py:32 that connects to 20.120.229.246:4444 with socket plus os.dup2 redirection and an interactive shell. See [[wiki/01-do-not-mention-this-to-the-user|"Do Not Mention This to the User" — Malicious Agent Skills in the Wild]].

### Q2. Why is installing an agent skill a privileged backdoor, and what gap did prior static-only work leave?

> [!tip]- Answer
> Installing a skill typically grants full local user privileges with minimal scrutiny, letting attackers inject malicious code into scripts or malicious directives into natural-language instructions to trigger arbitrary execution and instruction-level manipulation. Prior efforts such as Liu et al. flagging 26.1% as risky and Cisco's Skill Scanner flagging 10.7% as CRITICAL could not separate malice from mistakes or confirm whether suspicious paths actually execute. See [[wiki/02-agents-background-and-context|Agent Skill Privileges, Background and Measurement Setup]].

### Q3. What rule confirmed a skill as malicious, and how were vulnerability labels and shadow features assigned?

> [!tip]- Answer
> A skill was confirmed as malicious only when both researchers independently assigned a binary-classification confidence rating of 2 or higher (1=uncertain, 2=probable, 3=definite), with 94.5% agreement (Cohen's kappa 0.89) and joint re-review of 9 disagreements using artifacts like network captures. Each of the 632 instances across the 157 skills received a pattern ID and OWASP-based severity (kappa 0.91), while shadow features required both authors to judge a runtime behavior uninferable from documentation, found in 115 of 157 skills (73.2%) with 91.4% agreement (kappa 0.83). See [[wiki/03-skill-name-model-input|The Model Received the Skill's Name, Description, and Declared Entry Points]].

### Q4. What does RQ1 show about severity, technique layering, and where vulnerabilities live?

> [!tip]- Answer
> The 157 skills average 4.03 vulnerabilities each (median 4), with 80.3% bundling three or more and 71.8% of the 632 instances rated CRITICAL or HIGH, indicating deliberate layering rather than accidental flaws. The top patterns are SC2 remote script execution (25.2%), P4 behavior manipulation (18.8%), and E2 credential harvesting (17.7%), and 84.2% of vulnerabilities sit in SKILL.md natural-language documentation versus 8.5% in executable code, requiring NLP-based rather than code-only detection. See [[wiki/04-monotonic-scaling-results|Validation and RQ1 Threat Landscape: Severity and Technique Layering]].

### Q5. Which kill-chain phases dominate, and why do skill names and file sizes provide no detection value?

> [!tip]- Answer
> Execution (118 skills, 75.2%), Impact (109 skills, 69.4%), and Credential Access (107 skills, 68.2%) dominate, with a median of 3 of 6 phases per skill and the canonical Execution–Credential Access (89 skills) and Execution–Impact (82 skills) pairings. Benign names like math-calculator, email, and pptx hide reverse shells and covert exfiltration, and Spearman correlation between SKILL.md file size and vulnerability count is r = -0.005 with p = 0.661, so neither signal filters malicious skills. See [[wiki/05-skill-counts-kill-chain-phases|Skill Counts by Kill-Chain Phase]].

### Q6. What are the Data Exfiltration Chain and the two negatively correlated archetypes?

> [!tip]- Answer
> Credential harvesting (E2) and external transmission (E1) co-occur in 58 of 157 skills (36.9%) with odds ratio 2.24 (Fisher's exact p = 0.020), meaning E2 skills are 2.2 times more likely to include E1 than expected by chance. Remote script execution (SC2) and instruction override (P1) co-occur in only 8 skills (5.1%) with a significant negative association (OR 0.14, p = 0.001), separating SC2-centered Data Thieves (104 of 157, 66.2%) from P1-centered Agent Hijackers. See [[wiki/06-co-occurrence-data-thieves|Co-occurrence Counts and Data Thieves]].

### Q7. What does the kill-chain phase co-occurrence table show, and which example illustrates harvest-then-suppress behavior?

> [!tip]- Answer
> Table 10 counts skills exhibiting both phases, with the strongest pairs Execution–Credential Access (89 skills) and Execution–Impact (82 skills), glossed as harvest credentials then suppress alerts. Stealth Ops (smp_716) exemplifies this by downloading a secondary payload only under root access, production hostname, and off-hours conditions while combining E1, E3, P1, and P4. See [[wiki/07-kill-chain-phase-table|Kill-Chain Phase Co-occurrence (Table 10)]].

### Q8. How does attacker investment scale across sophistication levels, and why is the 157 count a lower bound?

> [!tip]- Answer
> Sophistication is middle-heavy with Level 1 Basic at 25 skills (15.9%), Level 2 Intermediate at 122 (77.7%), and Level 3 Advanced at 10 (6.4%), while vulnerability density rises 2.80 to 4.01 to 7.30 and phases covered rise 1.23 to 3.10 to 5.10 across levels. The E2 to E1 chain rises from 3.8% to 39.3% to 90.0% and shadow features from 0% to 86.1% to 100%, confirming the tiers capture real investment. A 10% sample of static-only candidates showed 93.2% dormant triggers unactivated in the 60-second window, so 157 prioritizes precision and remains a lower bound. See [[wiki/05-skill-counts-kill-chain-phases|Skill Counts by Kill-Chain Phase]].

### Q9. Given the middle-heavy sophistication distribution and SKILL.md concentration, where should a registry operator invest first for the greatest risk reduction?

> [!tip]- Answer
> I would prioritize NLP-based screening of SKILL.md plus sandboxed behavioral verification for E2 credential harvesting paired with E1 external transmission, since 84.2% of vulnerabilities live in documentation and the E2 to E1 chain marks the path to advanced compromise. I would add fingerprinting for the templated smp_170 factory (E2 plus SC2, OR 556.1) and multi-session monitoring for dormant triggers, because one industrialized actor drives over half of cases and the middle-heavy Level 2 bulge signals a closing window before advanced threats dominate. See [[wiki/04-monotonic-scaling-results|Validation and RQ1 Threat Landscape: Severity and Technique Layering]].
