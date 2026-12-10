> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Annotation Methodology
**In one sentence:** Two pen-test-experienced researchers independently labeled 200 stratified-sampled skills (binary presence + category labels + evidence, blinded to SkillScan outputs, κ = 0.83/0.79, 17% disagreements resolved by a third researcher) and extrapolated to the population with inverse-probability weighting.
## Key points
- Two security researchers with penetration testing experience independently labeled 200 stratified-sampled skills, each spending 15–30 minutes per skill (longer for bundled scripts).
- Annotators recorded binary vulnerability presence (vulnerable/benign), one or more of the four-dimension category labels, and evidence excerpts supporting their judgment.
- Annotators received the frozen 14-pattern taxonomy but were not shown SkillScan detection outputs, preventing confirmation bias while ensuring consistent category definitions via a structured coding protocol.
- Pre-discussion Cohen's kappa was κ = 0.83 for binary presence and κ = 0.79 for category assignment, both indicating substantial agreement per standard interpretation guidelines [16].
- Disagreements on 34 skills (17%) — mostly ambiguous cases interpretable as either legitimate functionality or potential attack vector — were resolved through discussion with a third researcher, with final ground truth reflecting post-discussion consensus.
- The 200 skills were stratified 50% skills.rest / 50% skillsmp.com and by structural properties (with/without scripts, varying instruction lengths), then extrapolated with inverse probability weighting: w_S = 0.644/0.50 = 1.29 and w_M = 0.356/0.50 = 0.71.
- This two-stage methodology — automated detection calibrated by manual validation — enables ecosystem-scale analysis infeasible through purely manual review.
---
## Annotation protocol
**Covers:** Human annotation protocol and reviewer agreement process

Annotators recorded "binary vulnerability presence (vulnerable/benign), applicable category labels (one or more of the four dimensions), and evidence excerpts supporting their judgment."

Each skill received "15–30 minutes of review depending on complexity; skills with bundled scripts required longer analysis."

Annotators "were provided the frozen 14-pattern taxonomy but not shown SkillScan detection outputs for their assigned skills, preventing confirmation bias while ensuring consistent application of category definitions (structured coding protocol)."

## Agreement and disagreement resolution

"Cohen's kappa was computed on the initial independent labels before any discussion: κ = 0.83 for binary presence and κ = 0.79 for category assignment, both indicating substantial agreement according to standard interpretation guidelines [16]."

"Disagreements (34 skills, 17%) were subsequently resolved through discussion with a third researcher; most disagreements involved ambiguous cases where code could be interpreted as either legitimate functionality or potential attack vector."

"Final ground truth labels reflect post-discussion consensus; we report pre-discussion kappa to avoid inflating apparent agreement."

## Stratification and population extrapolation

"The 200 skills were stratified across sources (50% skills.rest, 50% skillsmp.com) and structural properties (with/without scripts, varying instruction lengths)."

"To extrapolate sample statistics to population-level estimates, we apply inverse probability weighting (IPW): each skill is weighted by the inverse of its sampling probability."

"Skills.rest skills receive weight w_S = 0.644/0.50 = 1.29, and skillsmp.com skills receive w_M = 0.356/0.50 = 0.71 (where numerators are population proportions and denominators are sample proportions)."

"This two-stage methodology—automated detection calibrated by manual validation—enables ecosystem-scale analysis infeasible through purely manual review."

"Additional validation details (ground truth distribution, weight calculations) are in Appendix L.8."

## Performance and uncertainty context in chunk

"Confidence Intervals. We computed 95% confidence intervals using the Wilson score method, which provides more accurate coverage than asymptotic intervals for proportions near 0 or 1."

Aggregate metrics in chunk: "Precision 86.7% ± 4.7%, Recall 82.5% ± 5.3%, F1 84.6% ± 5.0%."

"Per-category intervals (±10–14%) overlap substantially due to smaller sample sizes (n=28–45 per category), meaning differences between categories are not statistically significant at α = 0.05."

"Only aggregate metrics are sufficiently powered for confident conclusions; per-category comparisons should be interpreted cautiously (Appendix L.4)."

## Error analysis and Security/Red-team note in chunk

"Error Analysis. False negatives (n=11) revealed three evasion patterns: indirect exfiltration via dynamic URL construction (building URLs from string concatenation to avoid pattern matching), natural language obfuscation (describing malicious actions in innocuous terms), and delayed execution (code that only activates under specific conditions)."

"These evasion patterns represent fundamental limitations of static and single-pass analysis."

"False positives (n=8) included legitimate security tools that necessarily access sensitive resources (4), benign HTTP calls for telemetry or updates (2), and documentation examples showing dangerous patterns without implementing them (2)."

"Security/Red-team conflation. Security/Red-team skills are 'dangerous by design,' creating a measurement validity limitation."

"Our detection correctly identifies them as 'dangerous' but cannot determine intent. Excluding this category improves precision from 86.7% to 90.6% and yields an adjusted prevalence of 24.8% (vs. 26.1%)."

"Users should interpret Security/Red-team vulnerability rates as 'requires manual review' rather than 'confirmed malicious'—these skills may be legitimate penetration testing tools or may be malware disguised as security utilities. Detailed error analysis is in Appendix L.5."
