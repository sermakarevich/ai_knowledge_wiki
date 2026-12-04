[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Ethics — No Harmful Execution
**In one sentence:** The authors conducted a purely static analysis without executing malicious skills, interacting with external services, testing exploitability, or weaponizing findings, and paired this with pre-publication disclosure, a redacted dataset release, and a proactive-security rationale.
## Key points
- No execution of potentially malicious skills: the study did not run skill code or interact with external services referenced in skill code.
- Analysis was purely static: the authors examined code and instructions without running them.
- No exploitability testing or weaponization: they did not test whether identified vulnerabilities are exploitable in practice nor attempt to weaponize any findings.
- Responsible disclosure before publication: following established practices [29, 30], all identified high-risk skills were disclosed to platforms, with sufficient technical detail for remediation while avoiding public disclosure of exploitation techniques.
- Remediation outcome stated: over a hundred skills have since been removed, with platforms acknowledging the reports.
- Dataset-release precautions to prevent misuse: redacted or anonymized harmful snippets, withheld repository URLs for clearly malicious skills, provided detection signatures rather than complete exploit code, and used synthesized non-working examples to illustrate patterns.
- Broader-impact claim: documenting the current lack of security is intended to catalyze platform measures, developer education, and user awareness while the ecosystem is still early enough for proactive intervention.
---
## No Harmful Execution
**Covers:** Ethics guardrails and no-live-exploitation commitment

> "We did not execute potentially malicious skills or interact with external services referenced in skill code. Our analysis is purely static: we examined code and instructions without running them. We did not test whether identified vulnerabilities are exploitable in practice, nor did we attempt to weaponize any findings."

## Responsible Disclosure
> "Following established practices [29, 30], we disclosed all identified high-risk skills to platforms before publication. Over a hundred skills have since been removed, with platforms acknowledging our reports. We provided sufficient technical detail for platforms to understand and remediate issues while avoiding public disclosure of exploitation techniques."

## Dataset Release precautions
The chunk lists four precautions for the released annotated dataset, collection pipeline, and detection tools [1]:

- Potentially harmful code snippets are redacted or anonymized
- Repository URLs for clearly malicious skills are withheld from public release
- Detection signatures are provided rather than complete exploit code
- Synthesized examples in the paper illustrate vulnerability patterns without providing working exploits

## Broader Impact
> "We hope this work contributes to a more secure agent skills ecosystem. By documenting the current state of security (or lack thereof), we aim to catalyze improvements in platform security measures, developer education, and user awareness. The agent skills ecosystem is at an early stage where proactive security intervention can prevent the costly reactive cycle that plagued browser extensions and other extensibility platforms."

## Source context in this chunk
The same extracted chunk also carries the paper's Conclusion (first large-scale analysis via SkillScan of 31,132 unique skills from two marketplaces across 8 categories; 26.1% with at least one vulnerability across 14 patterns; data exfiltration 13.3% and privilege escalation 11.8% most prevalent; script-bundling skills OR=2.12, 𝑝 < 0.001), Generative AI Usage disclosure (Claude 3.5 Sonnet in hybrid classification per Section 3.3.2, validated on n=200 at 86.7% precision and 82.5% recall with human review; Claude for grammar/style edits with human authors retaining responsibility), and the opening of Ethical Considerations / Risks and Benefits (characterizing vulnerabilities users may unknowingly install to enable community defense).
