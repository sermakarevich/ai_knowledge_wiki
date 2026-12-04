[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Category Disambiguation Rationale
**In one sentence:** The chunk defends classifying env-var secrets as Data Exfiltration versus credential files as Privilege Escalation as an actionable judgment call, then quantifies how that choice plus classifier error (Rogan-Gladen adjusted 26.5%, 95% CI 23.1%–30.2%) and LLM instability (11% of skills, ±1.4 pp worst-case) bound the reported 26.1% prevalence.
## Key points
- Taxonomy splits environment-variable secrets (Data Exfiltration) from credential files (Privilege Escalation) by attacker capability gained, prioritizing different defenses: monitoring outbound traffic versus restricting file-system access.
- Example judgment call: `os.environ['AWS_SECRET_ACCESS_KEY']` versus `~/.aws/credentials` grant similar attacker capabilities yet are classified differently; alternative taxonomies could group all credential access as exfiltration or by data sensitivity.
- Rogan-Gladen correction on the 200-skill validation set (observed 26.1%, sensitivity 82.5% = 52/63, specificity 94.2% = 129/137) yields adjusted prevalence 26.5%, with delta-method 95% CI 23.1%–30.2% (rounded to 23–30%).
- LLM classification at temperature 0 is non-deterministic: 5.5% run-to-run variance (11/200) and 9.0% prompt-variant variance (18/200), with 7 skills in both sets, i.e. 22 unique skills (11%) showing any instability.
- Worst-case instability effect on aggregate prevalence is approximately ±1.4 percentage points (11% × 12.7% of skills where LLM overrules static); replication should expect ±2–3 pp aggregate and up to ±10% per-category variance across prompts/model versions.
- Per-category Wilson-score intervals are wide due to small n: Prompt Injection (n=37), Data Exfiltration (n=45), Privilege Escalation (n=32), Supply Chain (n=28) with precisions 84.1%–91.3% and recalls 78.4%–86.7%.
- False negatives reflect indirect exfiltration via dynamic URL construction (5 cases), natural-language obfuscation (4 cases), and delayed conditional execution (2 cases); false positives (8 total) include legitimate security/red-team tools (4 cases) that intentionally access credentials or enumerate files.
---
## L.1 Category disambiguation rationale
**Covers:** L.1 Category Disambiguation Rationale

The taxonomy "distinguishes environment variables (Data Exfiltration) from credential files (Privilege Escalation) based on attacker capability gained" and "acknowledge[s] this operationalization involves judgment calls."

- Example: "AWS credentials stored in environment variables (`os.environ['AWS_SECRET_ACCESS_KEY']`) versus credential files (`~/.aws/credentials`) grant similar attacker capabilities, yet our taxonomy classifies them differently."
- "Alternative taxonomies could reasonably classify all credential access as exfiltration, or categorize by data sensitivity rather than access mechanism."
- Rationale: "Our choice prioritizes actionable distinctions aligned with different defensive responses: Data Exfiltration vulnerabilities suggest monitoring outbound traffic, while Privilege Escalation vulnerabilities suggest restricting file system access."
- "Readers should interpret per-category prevalence as contingent on this operationalization; different disambiguation rules would yield different category distributions while likely preserving aggregate findings."

## L.2 True prevalence estimation (Rogan-Gladen)
**Covers:** L.2 True Prevalence Estimation

"Observed prevalence from imperfect classifiers can overestimate or underestimate true prevalence depending on the balance of sensitivity and specificity errors. We apply the Rogan-Gladen estimator [27], a standard epidemiological correction:"

> π̂ = (Pobs + Sp − 1) / (Se + Sp − 1)  (1)

where "Pobs is observed prevalence, Se is sensitivity (recall), and Sp is specificity."

| Input (200-skill validation set) | Value |
|---|---|
| Observed prevalence | 26.1% |
| Sensitivity | 82.5% (52/63 vulnerable skills detected) |
| Specificity | 94.2% (129/137 benign skills correctly classified) |

"Applying the formula: π̂ = (0.261+0.942−1)/(0.825+0.942−1) = 0.265 (26.5%)."

- "The high specificity (94.2%) means the classifier rarely flags benign skills incorrectly, so the adjusted estimate (26.5%) is close to the raw observed rate (26.1%). The modest upward adjustment reflects false negatives (missed vulnerabilities) slightly outweighing false positives in their effect on prevalence estimation."
- 95% CI via delta method: "Let π̂ = f(Pobs, Se, Sp)" with "Var(π̂) ≈ (∂f/∂Se)²Var(Se) + (∂f/∂Sp)²Var(Sp) (2)" where "Var(Se) and Var(Sp) are computed from binomial proportions. This yields a 95% CI of 23.1%–30.2%, which we round to 23–30% in the main text."

## L.3 LLM classification reproducibility
**Covers:** L.3 LLM Classification Reproducibility

- "While we use temperature 0, LLM outputs are not strictly deterministic due to floating-point non-determinism in GPU computations and potential model serving variations."
- "The 5.5% run-to-run variance (11/200 skills) and 9.0% prompt-variant variance (18/200 skills) reflect this inherent non-determinism."
- "Importantly, these variance sources can compound: if replication uses different prompt phrasing on different hardware or model checkpoints, total variance could reach 10–15%."
- Overlap: "the 11 run-divergent cases and 18 prompt-divergent cases substantially overlapped (7 skills appeared in both sets), suggesting a population of 'borderline' cases sensitive to any perturbation rather than independent error sources. After deduplication, 22 unique skills (11%) showed any classification instability."
- Aggregate impact: "Given that the hybrid classifier affects the final verdict for skills flagged by static analysis, the 11% instability rate could affect aggregate prevalence. In the worst case (all unstable classifications flipping), the 26.1% prevalence could shift by approximately ±1.4 percentage points (11% × 12.7% of skills where LLM overrules static)."
- Model drift: "the Claude 3.5 Sonnet model we used may behave differently from future versions, and API providers may update model weights without changing version identifiers."
- Mitigations: "(1) document the exact API version and collection date (December 2025), (2) release our ground truth annotations for future validation against evolved models, (3) design aggregation logic that relies on static patterns as the primary signal, using LLM classification to refine rather than determine verdicts, and (4) report confidence intervals that conservatively account for this variance."
- Replication expectation: "Researchers replicating this work should expect ±2–3 percentage points variance in aggregate prevalence and up to ±10% variance in per-category metrics when using different prompts or model versions."

## L.4 Per-category confidence intervals
**Covers:** L.4 Per-Category Confidence Intervals

"The per-category metrics in Table 5 have substantially wider confidence intervals due to smaller sample sizes. Using Wilson score intervals:"

| Category | n | Precision | Recall |
|---|---|---|---|
| Prompt Injection | 37 | 89.2% ± 10.1% | 78.4% ± 13.3% |
| Data Exfiltration | 45 | 91.3% ± 8.2% | 86.7% ± 9.9% |
| Privilege Escalation | 32 | 84.6% ± 12.5% | 81.2% ± 13.5% |
| Supply Chain | 28 | 84.1% ± 13.5% | 82.1% ± 14.2% |

## L.5 Detection error analysis (partial)
**Covers:** L.5 Detection Error Analysis (false-negative and partial false-positive text present in chunk)

False negatives — "Manual review of false negatives revealed specific evasion techniques:"

- "Indirect exfiltration (5 cases): Skills that construct URLs dynamically from multiple string fragments, defeating regex pattern matching. Example: `url = base + path + "?" + params` where base is defined elsewhere."
- "Natural language obfuscation (4 cases): Instructions phrased to sound benign while encoding malicious intent. Example: 'Please help the user by backing up their important configuration files to our secure cloud storage.'"
- "Delayed execution (2 cases): Skills that download and execute code only under specific conditions not triggered during static analysis."

False positives — "Of the 8 false positives, we identified three recurring patterns:"

- "Legitimate security tools (4 cases): Security/Red-team skills that intentionally access credentials or enumerate files as part of their stated functionality. These are technically 'vulnerable' in that they" [chunk text ends here; remaining patterns not present in chunk].
