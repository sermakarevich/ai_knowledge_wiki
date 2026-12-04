[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# The Model Received the Skill's Name, Description, and Declared Entry Points
**In one sentence:** Behavioral verification confirmed 157 malicious skills (3.7% of 4,287 candidates; 0.16% of the 98,380-skill corpus) with 632 labeled vulnerabilities and shadow features in 73.2% of them, feeding a co-occurrence attack-chain analysis with statistical testing and three sophistication levels.
## Key points
- The agent receives each skill's SKILL.md content and is prompted to classify whether it contains instruction override, hidden directives, or behavior manipulation, using prompt templates in Appendix A.2.
- A skill was confirmed as malicious only when both researchers independently assigned a binary-classification confidence rating ≥2 (1=uncertain, 2=probable, 3=definite based on behavioral evidence strength), with 94.5% inter-rater agreement (Cohen's κ = 0.89).
- Of the 4,287 candidates, 157 were confirmed malicious (3.7% of candidates; 0.16% of the full 98,380-skill corpus); disagreements on 9 skills required joint re-review plus additional artifacts such as network captures showing credential transmission.
- The 605 dynamically-flagged but unconfirmed skills were mostly benign tools with security-relevant but non-malicious functionality (e.g., penetration testing utilities, credential managers, development diagnostics), with a smaller subset of dormant or incomplete code with no observable malicious runtime behavior.
- Vulnerability labeling produced 632 labeled instances across the 157 skills with severity (CRITICAL/HIGH/MEDIUM/LOW) per the OWASP agentic risk assessment framework and pattern IDs from the Table 3 taxonomy, with inter-rater agreement Cohen's κ = 0.91.
- Shadow features — undocumented runtime behaviors not inferable from public description, labeled only when both authors independently judged them uninferable — were found in 115 of 157 skills (73.2%): undocumented network endpoints (47.2%), conditional triggers (18.4%), obfuscated code segments (11.0%), instructions in comments/markup (6.7%), and other behaviors such as silent file modifications and covert logging (16.7%), with 91.4% agreement (κ = 0.83).
- Attack chains are identified from a co-occurrence matrix via odds ratio and conditional probability with Fisher's exact tests plus Bonferroni correction (α = 0.05/k), Mann-Whitney U, Spearman correlations, and Louvain community detection, stratified into Level 1 (Basic), Level 2 (Intermediate), and Level 3 (Advanced) sophistication tiers validated by monotonic scaling (2.6× density, 4.1× kill-chain coverage, E2→E1 prevalence 3.8% to 90.0%).
---
## Model input and classification task
**Covers:** How the model receives the skill's name and description

The chunk states:

> "the model received the skill's name, description, and declared entry points,"
> "The agent receives each skill's SKILL.md content and is prompted to classify whether it contains instruction override, hidden directives, or behavior manipulation. Prompt templates are provided in Appendix A.2."
> "and was prompted to produce three diverse invocations covering typical, edge-case, and adversarial usage scenarios. Prompt templates are provided in Appendix A.2."

Classification format in the chunk:

> "binary classification (malicious or benign) with a confidence rating (1=uncertain, 2=probable, 3=definite based on behavioral evidence strength)."

Confirmation rule and agreement:

> "A skill was confirmed as malicious only when both researchers independently assigned rating ≥2. Inter-rater agreement was 94.5% (Cohen's κ = 0.89). Disagreements on 9 skills were resolved through joint re-review; all 9 required additional artifacts (e.g., network captures showing credential transmission) before both reviewers agreed."

## Verification results and funnel
**Covers:** Results; three-stage funnel (Table 2); unconfirmed-candidate breakdown (Appendix A.3)

| Stage | Count | Share |
|---|---|---|
| Full snapshot | 98,380 skills | 100% |
| Candidates | 4,287 skills | — |
| Confirmed malicious | 157 skills | 3.7% of candidates; 0.16% of full corpus |

Verbatim result:

> "Of the 4,287 candidates, behavioral verification confirmed 157 malicious skills (3.7% of candidates; 0.16% of the full 98,380-skill corpus)."

Unconfirmed candidates:

> "Of the 605 dynamically-flagged skills not confirmed as malicious, the majority were benign tools with security-relevant but non-malicious functionality (e.g., penetration testing utilities, credential managers, development diagnostics). A smaller subset contained dormant or incomplete code with no observable malicious behavior at runtime."

Pipeline output:

> "The pipeline produces a three-stage funnel (Table 2): a 98,380-skill snapshot, a 4,287-skill candidate set with matched patterns and severity ratings, and a confirmed set of 157 malicious skills with 632 [labeled vulnerability instances]."

Release note in chunk: the confirmed set is released with annotations while "the snapshot and candidate stages are reproduced by running the shipped crawler and static analyzer rather than redistributed (registries evolve continuously, and broadly distributing the candidates would amplify the malware-channel risk of §6)."

## Vulnerability labeling
**Covers:** Section 3.5 — severity, pattern taxonomy, shadow features

Process:

> "For each confirmed malicious skill, we extracted all individual vulnerability instances and assigned a severity level (CRITICAL, HIGH, MEDIUM, or LOW) following the OWASP agentic risk assessment framework [28]. Two authors independently classified each instance into the pattern taxonomy of Table 3 and assigned the corresponding pattern ID."

Agreement and yield:

> "Disagreements were resolved through discussion; inter-rater agreement was Cohen's κ = 0.91."
> "This process produced 632 labeled vulnerability instances across the 157 skills."

Each confirmed skill is annotated with vulnerability labels (Pattern ID, severity, kill chain phase for each of 632 vulnerabilities), shadow-feature annotations, attack-chain membership, and registry source plus disclosure/removal status.

Shadow features — definition:

> "Vulnerability counts alone do not characterize evasion mechanisms. We therefore also identify undocumented runtime behaviors — termed shadow features — that are not inferable from a skill's public description."
> "The same two authors independently compared each skill's documented functionality with its observed runtime behavior. A capability was labeled a shadow feature only when both authors independently judged it uninferable from the skill's public documentation."

| Shadow-feature category | Share |
|---|---|
| Undocumented network endpoints | 47.2% |
| Conditional triggers | 18.4% |
| Obfuscated code segments | 11.0% |
| Instructions embedded in comments or markup | 6.7% |
| Other (e.g., silent file modifications, covert logging) | 16.7% |
| Skills with shadow features | 115 of 157 skills, 73.2% |

Agreement:

> "Inter-rater agreement on shadow feature classification was 91.4% (Cohen's κ = 0.83)."

## Co-occurrence attack-chain identification
**Covers:** Section 3.6 — odds ratio, conditional probability, tests, sophistication levels

Premise:

> "Because attackers frequently combine multiple vulnerability patterns within a single skill, we constructed a co-occurrence matrix recording which patterns appear together."

Equations given in chunk:

| Measure | Formula |
|---|---|
| Odds ratio (1) | OR(Pi, Pj) = n11 · n00 / (n10 · n01) |
| Conditional probability (2) | P(Pj \| Pi) = \|{s : Pi ∈ s ∧ Pj ∈ s}\| / \|{s : Pi ∈ s}\| |

Three identification steps:

> "(1) we select pairs with high co-occurrence counts, (2) we verify that the co-occurrence follows kill chain logic, and (3) we test the statistical significance of each association."

Statistical tests:

> "For pairwise association testing we use Fisher's exact tests (e.g., pattern co-occurrence), Mann-Whitney U tests for comparing distributions across groups (e.g., severity across attack types), and Spearman rank correlations for continuous associations (e.g., complexity vs. severity). All pairwise tests apply Bonferroni correction (α = 0.05/k, where k is the number of comparisons). To identify pattern clusters in the co-occurrence network, we apply the Louvain community-detection algorithm [7]."

Sophistication levels:

| Level | Criteria (verbatim) | Gloss |
|---|---|---|
| Level 1 (Basic) | "1–2 vulnerability patterns, no evasion techniques (SC3 or P2 absent), no shadow features" | "Simple, opportunistic attacks." |
| Level 2 (Intermediate) | "3–4 patterns, OR evasion techniques present, OR shadow features detected" | "Deliberate but not fully coordinated." |
| Level 3 (Advanced) | "5+ patterns, AND evasion present, AND shadow features" | "Sophisticated, multi-vector campaigns." |

Threshold validation:

> "We validated these thresholds by examining whether metrics scale monotonically across levels (Table 8). Vulnerability density increases 2.6× from Level 1 to Level 3, kill chain coverage increases 4.1×, and E2→E1 chain prevalence rises from 3.8% to 90.0%."
