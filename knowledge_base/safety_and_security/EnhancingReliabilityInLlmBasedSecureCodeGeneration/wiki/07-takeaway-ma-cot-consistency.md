[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Takeaway 3: MA-CoT Is Consistently the Most Secure Prompting Method
**In one sentence:** MA-CoT holds the top rank on both datasets by removing vulnerabilities in most settings and leaving fewer issues than Vanilla, ZeroShot, or CoT, cutting high-severity (Blocker+Critical) findings by 56.7% on the primary dataset and 95.6% on LLMSecEval.
## Key points
- MA-CoT is the consistently top-ranked prompting method across both datasets, removing vulnerabilities in most settings and leaving few, fewer-than-alternative issues when any remain.
- ZeroShot, CoT, and Vanilla rankings are unstable across settings, while differences in raw vulnerability counts stem mainly from task types and language focus, not evaluation flaws.
- General CoT reasoning without explicit security guidance is counterintuitively worse than Vanilla in C in five model-dataset pairs, failing to avoid vulnerabilities sometimes prevented in Vanilla and ZeroShot.
- On the primary dataset, MA-CoT reduces Blocker+Critical from 90 to 39 (56.7% reduction), from 92 total Vanilla findings (18 Blocker, 72 Critical, 2 Minor) to 39 total (11 Blocker, 28 Critical).
- In C under MA-CoT the combined high-severity total still falls from 52 to 31 even though Critical drops 48 to 21 while Blocker rises 4 to 10, dominated by rule c:S5798.
- Rule c:S5798 ("memset should not be used to delete sensitive data") flags `memset()` scrubbing of a buffer before release that the compiler may optimize away, so the increase reflects more attempted sanitization needing a guaranteed-wipe primitive, treated as implementation-level hardening rather than weaker security.
- On LLMSecEval (benchmark dataset), MA-CoT reduces totals from 73 (34 Blocker, 11 Critical, 4 Major, 24 Minor) to 4 (1 Blocker, 1 Critical, 0 Major, 2 Minor): 95.6% high-severity reduction (45 to 2) and 94.5% total reduction (73 to 4), with Python left with no remaining findings.
---
## Takeaway 3 statement
> "Takeaway 3: MA-CoT is consistently the most secure prompting method: it removes vulnerabilities in most settings, and when issues remain, they are few and fewer than all alternatives. Across both datasets, MA-CoT maintained the top rank, while ZeroShot, CoT, and Vanilla were unstable."

Differences in raw vulnerability counts stem mainly from task types and language focus, not evaluation flaws.

**Covers:** Takeaway 3 on MA-CoT consistently reducing recurring vulnerabilities.

## Counterintuitive CoT behavior in C
- In C, CoT yields higher vulnerability rates than Vanilla in five model-dataset pairs.
- Mechanism stated in chunk: "When given general reasoning instructions without explicit security guidance, models fail to avoid vulnerabilities that are sometimes prevented in Vanilla and ZeroShot settings."

## Severity analysis setup
- "Severity reflects the likely impact of the identified vulnerabilities and provides more insight than raw counts alone."
- SonarQube categorizes each issue into one of four levels (Blocker, Critical, Major, Minor).
- Severity distributions by language, LLM, and prompting strategy are presented in Figure 2.
- Figure 2 provides four comparisons: (1) severity composition for a fixed configuration (stack segments), (2) differences between prompting methods within each LLM (bar order per group), (3) variation across languages (C, Java, Python), and (4) stability across datasets (Primary on top, LLMSecEval on bottom).
- The chunk reports per-category counts rather than totals "to avoid masking shifts between severity levels and to keep improvements visible per language, model, and prompting method."

## Primary dataset severity
- Findings were concentrated almost exclusively at the two highest severity levels.

| Setting | Total | Blocker | Critical | Major | Minor | Blocker+Critical |
|---|---|---|---|---|---|---|
| Vanilla | 92 | 18 | 72 | 0 | 2 | 90 |
| MA-CoT | 39 | 11 | 28 | 0 | 0 | 39 |

- Reduction in Blocker and Critical: 90 to 39, corresponding to a 56.7% reduction.
- Consistent across languages:
  - Java high-severity: 25 (13 Blocker, 12 Critical) to 4 (1 Blocker, 3 Critical).
  - Python high-severity: 13 (1 Blocker, 12 Critical) to 4 (0 Blocker, 4 Critical).
  - C: Critical drops 48 to 21, while Blocker increases 4 to 10; combined high-severity total still decreases 52 to 31.

### C Blocker increase: c:S5798
- Verbatim rule: c:S5798 rule ("memset should not be used to delete sensitive data").
- "This rule flags a specific insecure-erasure idiom, using memset() to scrub a buffer immediately before releasing it, because the compiler may optimize the write operation."
- "In other words, MA-CoT reduces the overall high-severity burden in C, but it also introduces more attempted buffer-sanitization steps that must be implemented with a guaranteed-wipe primitive to be correct."
- "Therefore, we treat c:S5798 rule as an implementation-level hardening issue rather than evidence of weaker security, and document the remediation in the appendix."

## Benchmark dataset (LLMSecEval) severity
- The benchmark shows a broader severity distribution than the primary dataset, including non-zero Major and Minor findings.

| Setting | Total | Blocker | Critical | Major | Minor | Blocker+Critical |
|---|---|---|---|---|---|---|
| Vanilla | 73 | 34 | 11 | 4 | 24 | 45 |
| MA-CoT | 4 | 1 | 1 | 0 | 2 | 2 |

- High-severity reduction: 95.6% (45 to 2); total findings reduction: 94.5% (73 to 4).
- Same pattern holds across languages:
  - C: Critical decreases from 11 to 1.
  - Java: Blocker decreases from 25 to 1, and Major is eliminated (4 to 0).
  - Python: Blocker decreases from 9 to 0, with no remaining findings under MA-CoT.

## Cross-dataset interpretation
- In the primary dataset, findings concentrate in Blocker and Critical, whereas LLMSecEval includes Major and Minor findings.
- MA-CoT reduces Blocker and Critical in both datasets and also lowers low-severity findings in LLMSecEval.

## Takeaway 4 (stated in this chunk)
> "Takeaway 4: MA-CoT lowers high-severity vulnerabilities (Blocker and Critical) across both datasets: by 56.7% in the primary dataset (90 to 39) and by 95.6% in LLMSecEval (45 to 2). On LLMSecEval, it also reduces total findings by 94.5% (73 to 4), indicating robustness under dataset shift."

## Figure 3 context in chunk
- Fig. 3 caption: "Common Weakness Enumeration (CWE) patterns across datasets, languages, LLMs, and prompting methods. Rows correspond to datasets (top: Primary, bottom: LLMSecEval). The columns correspond to the languages (C, Java, and Python). Within each panel, bars are grouped by LLM and ordered by prompting method (V=Vanilla, ZS=Zero-shot, CoT=Chain-of-Thought, MA=MA-CoT)."
- Stack interpretation: Top-1 CWE (label shows CWE-ID and count); Top-2 CWE (label shows CWE-ID and count).
**Covers:** Takeaway 3 on MA-CoT consistently reducing recurring vulnerabilities.
