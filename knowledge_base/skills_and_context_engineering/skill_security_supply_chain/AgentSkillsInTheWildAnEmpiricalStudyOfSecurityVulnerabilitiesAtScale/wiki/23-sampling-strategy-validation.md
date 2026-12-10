[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Sampling Strategy Validation
**In one sentence:** Inverse-probability weighting shows the stratified sampling strategy does not substantially bias reported metrics, adjusting the categorized sample's 38.7% raw vulnerability rate to 27.3%, close to the full-dataset rate of 26.1%.
## Key points
- The stratified sample intentionally oversamples skills with bundled scripts and rare vulnerability types to ensure sufficient instances for per-category analysis.
- Source weights correct the 50%/50% by-design sample split to population proportions of 64.4% skills.rest and 35.6% skillsmp.com, giving 𝑤 𝑆𝑅 = 1.29 and 𝑤 𝑆𝑀 = 0.71.
- Script-presence weights correct intentional enrichment (40% with scripts in sample vs 11.5% in population, i.e. 3,574/31,132), giving 𝑤𝑠𝑐𝑟𝑖𝑝𝑡 = 0.29 and 𝑤𝑛𝑜_𝑠𝑐𝑟𝑖𝑝𝑡 = 1.48.
- Combined weights use 𝑤𝑖 = 𝑤𝑠𝑜𝑢𝑟𝑐𝑒,𝑖 × 𝑤𝑠𝑐𝑟𝑖𝑝𝑡,𝑖, yielding 0.37, 1.91, 0.21, and 1.05 for the four source × script-presence combinations.
- Applying these weights to the categorized sample's 38.7% raw vulnerability rate yields an IPW-adjusted rate of 27.3%, versus the full-dataset automated detection rate of 26.1%, with the 1.2pp gap attributed to residual sampling variation and manual-vs-automated differences.
- Skills with hybrid classifier confidence in [0.4, 0.6) are classified "uncertain" and excluded from the 26.1% prevalence count; 1,203 of 12,847 candidates (9.4%) received uncertain verdicts.
- Manual review of 50 uncertain skills found 22 (44%) true vulnerabilities underconfidently labeled, 19 (38%) true negatives correctly uncertain, and 9 (18%) edge cases where experts also disagreed; counting all uncertain as vulnerable would raise prevalence to 29.9%, a 3.8pp range feeding the reported 23–30% uncertainty interval.
---
## Inverse Probability Weighting Details
**Covers:** L.9 — sampling strategy validation and representativeness check

> "indicates that our sampling strategy does not substantially bias the reported metrics."

> "Our stratified sample intentionally oversamples skills with bundled scripts and rare vulnerability types to ensure sufficient instances for per-category analysis. To extrapolate sample statistics to population-level estimates, we compute combined inverse probability weights accounting for multiple stratification dimensions."

Source Weights: "Population proportions: skills.rest 64.4%, skillsmp.com 35.6%. Sample proportions: 50%/50% by design. Weights: 𝑤 𝑆𝑅 = 0.644/0.50 = 1.29 for skills.rest, 𝑤 𝑆𝑀 = 0.356/0.50 = 0.71 for skillsmp.com."

Script Presence Weights: "Population: 11.5% of skills have bundled scripts (3,574/31,132), 88.5% are instruction-only. Sample: 40% have bundled scripts (intentional enrichment to capture code-level vulnerabilities). Weights: 𝑤𝑠𝑐𝑟𝑖𝑝𝑡 = 0.115/0.40 = 0.29 for skills with scripts, 𝑤𝑛𝑜_𝑠𝑐𝑟𝑖𝑝𝑡 = 0.885/0.60 = 1.48 for instruction-only skills."

Combined Weights: "For skills with multiple stratification factors, we compute:"

| Combination | Calculation | Weight |
|---|---|---|
| skills.rest skill with scripts | 1.29 × 0.29 | 0.37 |
| skills.rest instruction-only | 1.29 × 1.48 | 1.91 |
| skillsmp.com skill with scripts | 0.71 × 0.29 | 0.21 |
| skillsmp.com instruction-only | 0.71 × 1.48 | 1.05 |

Formula:

> 𝑤𝑖 = 𝑤𝑠𝑜𝑢𝑟𝑐𝑒,𝑖 × 𝑤𝑠𝑐𝑟𝑖𝑝𝑡,𝑖 (3)

Validation result: "Applying these weights to the categorized sample's 38.7% raw vulnerability rate yields an IPW-adjusted rate of 27.3%, closer to the full-dataset automated detection rate of 26.1%. The remaining 1.2pp discrepancy reflects residual sampling variation and potential differences between manual categorization and automated detection."

## Uncertain Skills
**Covers:** L.9 continued — uncertain-classifier handling

> "Skills receiving hybrid classifier confidence scores in the range [0.4, 0.6) are classified as "uncertain" and excluded from the 26.1% prevalence count. Of the 12,847 candidate skills (flagged by static scanner or LLM-Guard), 1,203 (9.4%) received uncertain verdicts."

| Uncertain-set manual review (n=50) | Count | Share |
|---|---|---|
| True vulnerabilities underconfidently labeled | 22 | 44% |
| True negatives correctly uncertain | 19 | 38% |
| Edge cases where expert annotators also disagreed | 9 | 18% |

> "If all uncertain skills were counted as vulnerable, prevalence would increase to 29.9%; if excluded entirely (our approach), prevalence is 26.1%. This 3.8 percentage point range contributes to our reported 23–30% uncertainty interval."

## Open Science
**Covers:** M — transparency and reproducibility artifacts

> "To support transparency and reproducibility, we make all artifacts underlying this study publicly available [1]."

Artifacts Provided:

| Artifact | Contents in chunk |
|---|---|
| Annotated dataset | 31,132 skills with vulnerability labels and metadata |
| Detection tools | SkillScan scanner implementation and configuration |
| Collection pipeline | Crawlers for skills.rest and skillsmp.com |
| Ground truth annotations | 200-skill validation set with expert labels |
| Analysis scripts | All scripts used for statistical analysis and figure generation |

Artifacts Not Shared: "Repository URLs for confirmed malicious skills are withheld to prevent misuse. Redacted versions with anonymized identifiers are provided instead. Additionally, API credentials used for data collection are not shared; researchers can obtain their own credentials following the documented process."

## Data Collection Details
**Covers:** M.1 — filtering sensitivity and sample-rate note

Filtering Sensitivity Analysis: "The 10-line threshold for minimum instruction content was chosen based on pilot analysis: skills below this threshold typically contain only boilerplate metadata or placeholder text without actionable content. Sensitivity analysis varying this threshold from 5 to 20 lines showed minimal impact on vulnerability prevalence rates (±1.2 percentage points absolute change, i.e., 24.9%–27.3% vs. our reported 26.1%), indicating our findings are robust to this parameter choice."

Note on Sample Vulnerability Rates: "The 1,218-skill categorized sample exhibits higher vulnerability rates (38.7% aggregate) than the full dataset (26.1%) due to stratification design ensuring representation across structural properties. This enrichment ensures adequate representation of structural variation across sources, but readers should not interpret categorized-sample vulnerability rates as population estimates. Full-dataset prevalence statistics use the complete N=31,132 with automated detection."
