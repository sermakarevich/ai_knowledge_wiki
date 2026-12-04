> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Ecosystem Abuse Patterns — Pattern 2: New Accounts with Concentrated Risk
**In one sentence:** While vulnerable skills are widely distributed across 2,891 authors (63.8% of scanned authors) suggesting widespread negligence, a subset of recently created (<6 months old) low-presence accounts publishes numerous vulnerable skills and warrants closer scrutiny via verification and graduated trust, within a threat model limited to individual-skill static analysis.
## Key points
- Pattern 2 identifies recently created accounts (<6 months old) with minimal community presence that publish numerous vulnerable skills as concentrated-risk cases.
- The combination of new account, limited history, and high-risk output could indicate either aggressive security-testing content distribution or potentially malicious intent.
- Wide distribution across 2,891 authors (63.8% of scanned authors) suggests the problem reflects widespread security negligence rather than a small number of malicious actors.
- Concentrated risk among new, low-engagement accounts highlights the importance of author reputation signals in skill trust assessment.
- Proposed platform mitigations are author verification and graduated trust based on account history.
- The study's threat model covers only individual skill vulnerabilities and excludes multi-tenant interactions and skill chaining, the latter requiring dynamic analysis beyond the static approach.
- The chunk reports severity-tiered prevalence (Section 4.3.1): 5.2% high-severity patterns, 12.8% only low-severity practices, and 26.1% to be read as potentially dangerous patterns warranting review.
- The detection framework achieves 86.7% precision and 82.5% recall on a 200-skill validation set, with 5.5% run-to-run variance from the hybrid LLM classifier.
---
## Pattern 2: New accounts with concentrated risk
**Covers:** skills ecosystem, Pattern 2

A subset of recently created accounts (<6 months old) with minimal community presence publish numerous vulnerable skills.

> "These accounts warrant closer scrutiny, as the combination of new account, limited history, and high-risk output could indicate either aggressive security testing content distribution or potentially malicious intent."

## Interpretation: widespread negligence with concentrated risk
**Covers:** Interpretation of author distribution

> "The wide distribution of vulnerable skills across 2,891 authors (63.8% of scanned authors) suggests the problem reflects widespread security negligence rather than a small number of malicious actors."

However, the concentrated risk patterns among new, low-engagement accounts highlight the importance of author reputation signals in skill trust assessment.

Proposed platform-level interventions:

| Proposed intervention | Mechanism in chunk |
|---|---|
| Author verification | Establish identity/history signal for trust assessment |
| Graduated trust based on account history | Tier permissions or trust by account age and history |

> "Platform-level interventions such as author verification and graduated trust based on account history could help mitigate these risks."

Related platform template noted in chunk:

> "Chrome's Manifest V3 — restricting remote code execution and limiting API access — offers a template for agent platforms."

> "malicious extensions now target AI chatbot users [24], suggesting agent skills may require aggressive security measures."

## Threat model scope limitations
**Covers:** Appendix B, Threat Model Scope Limitations

The preceding author analysis reveals who contributes to the ecosystem; the threat model focuses on individual skill vulnerabilities and does not address:

| Out-of-scope scenario | Mechanism / example from chunk |
|---|---|
| Multi-tenant interactions | Skills from different users share agent context or system resources; could enable cross-skill data leakage even when individual skills appear benign |
| Skill chaining | Individually benign skills combine to create malicious workflows (e.g., Skill A collects credentials that Skill B exfiltrates) |

> "Detecting such compositional vulnerabilities requires dynamic analysis beyond our static approach."

## Detailed validity analysis
**Covers:** Appendix D, Detailed Validity Analysis (construct and internal validity)

Context sentence from chunk:

> "Having established the ecosystem context, we now examine potential threats to our study's validity."

Limitations are organized following standard validity threat categories [34].

### Construct validity: what "vulnerability" measures

Operationalization of "vulnerability" conflates three phenomena:

1. intentionally malicious code
2. negligent insecure practices
3. dangerous patterns with ambiguous intent

> "This inclusive definition inflates prevalence relative to a stricter 'confirmed exploitable' standard."

Severity-tiered prevalence reported to address this (Section 4.3.1):

| Tier | Share of skills |
|---|---|
| High-severity patterns strongly suggesting malicious intent | 5.2% |
| Only low-severity insecure practices | 12.8% |
| Overall flagged (interpret as potentially dangerous patterns warranting review, not confirmed malicious skills) | 26.1% |

> "Readers should interpret 26.1% as 'potentially dangerous patterns warranting review' rather than 'confirmed malicious skills.'"

Security/Red-team conflation (Section 4.3.2):

> "dangerous by design" tools are indistinguishable from "dangerous by defect" via static analysis.

### Internal validity: detection framework accuracy

| Metric | Value |
|---|---|
| Precision on 200-skill validation set | 86.7% |
| Recall on 200-skill validation set | 82.5% |
| Hybrid LLM classifier run-to-run variance | 5.5% |

- False positives arise from legitimate uses of flagged patterns (e.g., security skills accessing credentials).
- False negatives occur with obfuscated or delayed-execution attacks.

**Covers:** chunks/16-skills-ecosystem-pattern-2-new-accounts.md — Pattern 2 new-account risk, author-distribution interpretation (2,891 authors, 63.8%), threat-model scope limits, and validity analysis (5.2% / 12.8% / 26.1%; 86.7% precision, 82.5% recall, 5.5% variance)
