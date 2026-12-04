> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Sensitive Resource Access, False Positives, and Validation Methodology
**In one sentence:** Transparent access to sensitive resources still triggers detectors, with benign HTTP calls, documentation examples, and especially Security/Red-team tools driving false positives, while the appendix quantifies sampling, LLM-Guard configuration, and reweighted validation performance.
## Key points
- Benign HTTP calls caused 2 false-positive cases where requests to well-known services (e.g., api.github.com, pypi.org) matched exfiltration patterns but sent only non-sensitive metadata.
- Documentation examples caused 2 false-positive cases where code snippets in comments or documentation matched vulnerability patterns but were never executed.
- Legitimate Security/Red-team skills account for 50% of false positives and are "dangerous by design," so the detection framework cannot distinguish intended security functionality from malicious credential access.
- Excluding Security/Red-team skills from the validation set improves precision from 86.7% to 90.6% while recall remains stable at 82.2%, implying about half the false-positive rate (6.7 of 13.3 percentage points) stems from Security/Red-team conflation.
- Overall prevalence of 26.1% includes some legitimate security tools; excluding Security/Red-team skills entirely yields an adjusted prevalence of approximately 24.8%.
- Total sampled skills are 2,218 (7.1% of the full dataset), leaving 28,914 unsampled and available for future work.
- The 200-skill validation set has a 31.5% base vulnerability rate (63 vulnerable / 137 benign) versus 26.1% in the full dataset, reflecting intentional oversampling of flagged skills; inverse-probability reweighting gives 84.5% precision (vs. 86.7% raw) and 83.8% recall (vs. 82.5% raw).
---
## False-positive breakdown
**Covers:** false-positive cases preceding Appendix L.6

- Benign HTTP calls (2 cases): skills making HTTP requests to well-known services (e.g., api.github.com, pypi.org) that triggered exfiltration patterns but transmitted only non-sensitive metadata.
- Documentation examples (2 cases): code snippets in comments or documentation that matched vulnerability patterns but were never executed.
- Recommendation fragment in chunk: "access sensitive resources, but do so transparently for legitimate purposes."

## Security/Red-team conflation analysis
**Covers:** legitimate security tools measurement-validity discussion

- The legitimate security tools category (50% of false positives) represents a fundamental measurement validity limitation: Security/Red-team skills are "dangerous by design," and the detection framework cannot distinguish intended security functionality from malicious credential access.
- Excluding Security/Red-team skills from the validation set: precision improves from 86.7% to 90.6%, while recall remains stable at 82.2%.
- Approximately half of the reported false positive rate (6.7 of 13.3 percentage points) stems from Security/Red-team conflation.
- The overall 26.1% prevalence includes some legitimate security tools; excluding Security/Red-team skills entirely yields an adjusted prevalence of approximately 24.8%.
- Verbatim recommendation: users should interpret vulnerability rates for Security/Red-team skills as "requires manual review" rather than "confirmed malicious," and future work should explore intent-aware classification that distinguishes "dangerous for adversaries" (legitimate security tools) from "dangerous for users" (malicious tools).

## L.6 Sample allocation
**Covers:** Appendix L.6, Table 18

Phases 1–3 and the categorization sample are mutually exclusive; total sampled skills represent 7.1% of the full dataset.

| Phase | Purpose | n |
|---|---|---:|
| Phase 1 | Taxonomy development (open coding) | 500 |
| Phase 2 | Detection rule calibration | 300 |
| Phase 3 | Validation (ground truth) | 200 |
| Categorization | Functional category analysis | 1,218 |
| Total sampled | — | 2,218 |
| Remaining (unsampled) | Available for future work | 28,914 |

Note: LLM-Guard calibration used a 100-skill subset of Phase 2 (not counted separately).

## L.7 LLM-Guard configuration
**Covers:** Appendix L.7, Tables 19–20

Table 19 scanner descriptions:

| Scanner | Description |
|---|---|
| Anonymize | Detects PII that could indicate data harvesting |
| BanCode | Identifies code blocks that may execute unintended operations |
| BanTopics | Flags prohibited topics with configurable thresholds |
| Gibberish | Detects obfuscated text designed to evade pattern matching |
| InvisibleText | Removes non-printing Unicode characters for prompt injection |
| PromptInjection | Dedicated detector for injection patterns |
| Secrets | Scans for API keys, tokens, and credentials |
| Sentiment | Flags manipulative or coercive language |
| TokenLimit | Enforces token bounds to prevent DoS via context exhaustion |
| Toxicity | Detects harmful content (configurable threshold) |

Table 20 scanner mapping (scanners marked with † contribute context only, not category labels):

| Scanner | Vuln. Category | Threshold |
|---|---|---|
| PromptInjection | Prompt Injection | 0.5 |
| Secrets | Data Exfiltration | Any match |
| InvisibleText | Prompt Injection | Any match |
| Anonymize (PII) | Data Exfiltration | Any match |
| Toxicity | Behavior Manipulation | 0.5 |
| Gibberish | Obfuscation | 0.6 |
| BanCode (†) | (Context for hybrid) | 0.5 |
| BanTopics (†) | (Context for hybrid) | 0.5 |
| Sentiment (†) | (Context for hybrid) | 0.6 |
| TokenLimit (†) | (Context for hybrid) | 4096 tokens |

Table 20 maps scanners to vulnerability categories with calibrated thresholds.

## L.8 Validation details
**Covers:** Appendix L.8, Table 21, stratification and reweighting

Ground truth distribution (n=200; multi-label skills counted once per category):

| Category | Vulnerable | Benign |
|---|---|---:|
| Prompt Injection | 37 | 163 |
| Data Exfiltration | 45 | 155 |
| Privilege Escalation | 32 | 168 |
| Supply Chain Risks | 28 | 172 |
| Any vulnerability | 63 (31.5%) | 137 (68.5%) |

- The 31.5% base vulnerability rate is higher than the 26.1% detected in the full dataset, reflecting intentional oversampling of flagged skills to ensure adequate representation.
- Stratification: the 200 validation skills were selected via stratified random sampling with 50% from skills.rest (100 skills) and 50% from skillsmp.com (100 skills), ensuring balanced representation across marketplaces; within each stratum, representation was ensured across structural types (skills with and without bundled scripts) and size categories (small, medium, large by line count).
- Reweighted metrics for sampling bias: because the validation set oversamples vulnerable skills (31.5% vs. 26.1% population rate), reweighted metrics use inverse probability weighting (IPW) with vulnerable-skill weight wv = 0.261/0.315 = 0.83 and benign-skill weight wb = 0.739/0.685 = 1.08; applying these weights yields reweighted precision of 84.5% (vs. 86.7% raw) and reweighted recall of 83.8% (vs. 82.5% raw), described as a modest adjustment.

**Covers:** False-positive breakdown through Appendix L.6–L.8 (Tables 18–21)
