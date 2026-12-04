[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Prompt-Variant Variance and Evaluation Limits
**In one sentence:** The study reports 9.0% prompt-variant variance that may compound to 10–15% total variance under replication, wide per-category confidence intervals, no full dynamic validation, and only preliminary comparison with standard static-analysis tools.
## Key points
- 9.0% prompt-variant variance may compound to 10–15% total variance under replication, mitigated by using static patterns as the primary signal, documenting exact API versions, and releasing ground truth annotations.
- Per-category detection metrics have wide confidence intervals (±10–14%) from small samples (n=28–45 per category), so between-category differences are not statistically significant at α = 0.05; aggregate precision is more reliable at 86.7% ± 4.7%.
- The 50/50 marketplace-stratified sampling design is addressed via inverse probability weighting, and the 31,132 public skills from December 2025 are a temporal snapshot that may not represent enterprise deployments, informally shared skills, or future ecosystem states.
- The scripts–vulnerabilities correlation (OR=2.12) may reflect that complex skills contain more security-relevant code rather than higher malicious intent, with unknown blind spots beyond three identified evasion patterns: indirect exfiltration, natural language obfuscation, and delayed execution.
- Pilot dynamic validation on 25 high-confidence skills (high severity, classifier confidence ≥0.85, clear exfiltration/credential patterns) in isolated Docker with tcpdump and auditd confirmed 18/25 (72%), with 4/25 (16%) inconclusive and 3/25 (12%) false positives.
- All 3 pilot false positives were Security/Red-team skills with legitimate credential access for penetration testing, consistent with the conflation issue in Section 4.3.2, and the pilot covers only 0.3% of flagged skills and only high-confidence cases.
- Informal testing on 50 skills suggested Bandit detected 62% of code-level findings but 0% of prompt injection patterns, which the authors call not a rigorous evaluation; a systematic Semgrep/Bandit/Snyk benchmark on the full dataset against ground truth is left to future work.
---
## Reliability: prompt-variant variance
**Covers:** prompt-variant variance and mitigation

The chunk states that "9.0% prompt-variant variance may compound to 10–15% total variance under replication."

Mitigations stated verbatim:

> "We mitigate this by: (1) using static patterns as the primary signal, (2) documenting exact API versions, and (3) releasing ground truth annotations."

## External validity: generalizability
**Covers:** dataset scope and temporal snapshot

- Dataset: 31,132 public skills from December 2025.
- May not represent: "(1) enterprise deployments with proprietary skills, (2) skills shared informally outside marketplaces, or (3) future ecosystem states as platforms mature."
- Quote: "The temporal snapshot limitation is fundamental—prevalence may decrease as vetting improves or increase as attackers develop evasion techniques."
- Quote: "Our findings characterize the initial ecosystem state; longitudinal studies are needed."

## Statistical conclusion validity
**Covers:** confidence intervals and sampling design

- Per-category detection metrics: wide confidence intervals "±10–14%" due to "small sample sizes (n=28–45 per category)".
- Consequence: "differences between categories are not statistically significant at α = 0.05."
- Aggregate metrics are more reliable: "Precision 86.7% ± 4.7%".
- Design note: "The stratified sampling design used 50/50 allocation between marketplaces, which we address via inverse probability weighting."

## Additional limitations
**Covers:** correlation interpretation and blind spots

- "The correlation between scripts and vulnerabilities (OR=2.12) may reflect that complex skills inherently contain more security-relevant code rather than higher malicious intent."
- "Our detection may have unknown blind spots beyond the three evasion patterns identified in false negative analysis (indirect exfiltration, natural language obfuscation, delayed execution)."

## Absence of dynamic analysis validation
**Covers:** static-only design and rationale

- "Our study relies entirely on static and semantic analysis; we did not execute flagged skills in sandboxed environments to confirm exploitability."
- Rationale given: "ethical and practical constraints: executing potentially malicious code—even in isolation—risks unintended consequences (e.g., network callbacks to attacker infrastructure that could signal researcher interest), and building a sufficiently realistic sandbox for agent skill execution would require replicating full agent runtime environments with credential stores, file systems, and network access."
- Proposed strengthening: "A small-scale dynamic validation (e.g., 20–30 high-confidence flagged skills executed in isolated VMs with network monitoring) would strengthen confidence that detected patterns correspond to actual exploitable behaviors."
- Actionability claim: "our static findings remain actionable for platform-level blocking even without dynamic confirmation—blocking curl | bash patterns is prudent regardless of whether each instance is confirmed exploitable."

## Pilot dynamic validation (Appendix E)
**Covers:** Appendix E selection, method, results, limits

Selection — "We selected 25 skills meeting all criteria: (1) High severity classification, (2) hybrid classifier confidence ≥ 0.85, and (3) clear network exfiltration or credential access patterns."

Method: "Skills were executed in isolated Docker containers with network monitoring (tcpdump) and file system auditing (auditd)."

Results — "Of 25 tested skills:"

| Outcome | Count | Share |
|---|---|---|
| Confirmed malicious behavior matching static predictions (successful credential reads, outbound connections to flagged domains) | 18 | 72% |
| Suspicious but inconclusive (attempted but failed connections, partial file enumeration) | 4 | 16% |
| False positives (legitimate functionality misclassified as malicious) | 3 | 12% |

- Interpretation: "The 72% confirmation rate on high-confidence predictions suggests our static analysis meaningfully identifies exploitable vulnerabilities, though the small sample size (n=25) limits generalizability."
- False-positive detail: "Notably, all 3 false positives were Security/Red-team skills with legitimate credential access for penetration testing—consistent with the conflation issue discussed in Section 4.3.2."
- Limits: "This validation covers only 0.3% of flagged skills and only high-confidence cases. Lower-confidence predictions and subtle vulnerabilities (e.g., delayed execution, conditional triggers) remain unvalidated. Full dynamic validation across the dataset would require infrastructure and ethical review beyond this study's scope."

## Comparison with existing static analysis tools (Appendix F)
**Covers:** Appendix F subset, tools, and informal 50-skill observation

- Stated gap: "We did not benchmark SkillScan against established static analysis tools such as Semgrep, Bandit, or Snyk. This comparison would quantify the incremental detection value of our agent-skill-specific patterns."
- Hypothesis: "We hypothesize that standard tools would achieve high recall on code-level vulnerabilities (e.g., eval, unpinned dependencies) but miss instruction-level threats entirely, as these tools lack parsers for SKILL.md semantic content."
- Informal observation: "Preliminary informal testing on 50 skills suggested Bandit detected 62% of our code-level findings but 0% of prompt injection patterns; however, this was not a rigorous evaluation."
- Formal design described: comparison on "a 100-skill subset (50 vulnerable, 50 benign per ground truth)" against:
  - "Bandit: Python-focused security linter"
  - "Semgrep: Multi-language pattern matching with OWASP rules"
  - "Snyk Code: Commercial SAST with ML-augmented detection"
- Future benchmark: "A systematic comparison—running Semgrep, Bandit, and Snyk on our full dataset and computing precision/recall against our ground truth—would clarify whether SkillScan's value lies in novel pattern detection or in unified analysis across code and instructions."
