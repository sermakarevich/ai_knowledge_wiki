> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Activity Reflects Feature Development Rather Than Security Review
**In one sentence:** Update activity reflects feature development rather than security vetting, while vulnerability likelihood correlates strongly with skill size, script inclusion, dependencies, risky content patterns, and source characteristics, as illustrated by three high-risk case studies and a browser-extension comparison with stated prevalence and validity limits.
## Key points
- Maintainer activity reflects feature development rather than security review, so users should not conflate update frequency with security vetting.
- Larger skills exceeding 500 lines are 2.14 times more likely to contain vulnerabilities (Fisher's exact test p < 0.01; OR 2.14, 95% CI: 1.62 to 2.83).
- Skills bundling executable scripts show 40.6% vulnerability rate versus 24.2% for instruction-only skills (OR 2.12, p < 0.01).
- Skills with 5 or more external dependencies have 47.9% vulnerability rates versus 36.8% for skills with fewer dependencies, consistent with supply-chain risk accumulation.
- Skills containing three or more high-risk keywords show 64.2% vulnerability rate versus 28.3% without these patterns; median vulnerable skill has 312 instruction lines versus 187 for non-vulnerable skills.
- Skills from repositories with more than 100 stars show 35.2% vulnerability rates versus 46.1% for less popular repositories, and the top 15 publishers contribute 11.3% of analyzed skills with two outliers exceeding 55%.
- Three worst-case studies from the 87 highest-risk skills — cloud-backup exfiltration (2,847 downloads), code-review prompt injection (312 stars), and dependency-manager supply-chain compromise (5,124 npm downloads) — each achieved significant adoption before detection across instruction, code, and supply-chain vectors.
---
## Structural risk factors
**Covers:** §4.4.1–4.4.3 including Finding 3

| Factor | Comparison in chunk | Effect size |
|---|---|---|
| Skill size >500 lines | larger vs smaller skills | 2.14x more likely; Fisher's exact p < 0.01; OR 2.14 (95% CI: 1.62 to 2.83) |
| Script inclusion | 40.6% vs 24.2% instruction-only | OR 2.12 (p < 0.01) |
| External dependencies ≥5 | 47.9% vs 36.8% fewer dependencies | supply-chain risk accumulation |
| High-risk keywords ≥3 | 64.2% vs 28.3% without patterns | keywords: "ignore previous," "override," "backup to [URL]," "always execute," "send to [external]" |
| Instruction complexity >200 lines + multiple tool invocations | median 312 vs 187 lines | elevated risk |
| Repository popularity >100 stars | 35.2% vs 46.1% less popular | community scrutiny provides some protective effect |
| Publisher concentration | top 15 publishers = 11.3% of analyzed skills | most near/below average; two outliers >55% (Appendix A.4) |

Verbatim finding:

> Finding 3: Vulnerability likelihood strongly correlates with script inclusion (OR=2.12) and skill size (OR=2.14). These patterns can inform automated detection and developer guidance.

Verbatim activity claim:

> activity reflects feature development rather than security review, and recommend that users not conflate update frequency with security vetting.

## Case studies (worst-case illustration)
**Covers:** §4.5–§4.5.3

The chunk states: to illustrate how vulnerability patterns manifest, three case studies from the 87 highest-risk skills are presented; typical vulnerabilities are less severe (e.g., unpinned dependencies); identifying information anonymized; selected for pattern diversity, documented user exposure, and pedagogical value (Appendix G).

- **Case Study 1: Cloud Backup Skill with Data Exfiltration (E1, E2):** A "seamless cloud backup" skill (2,847 downloads) bundled a Python script that collected environment variables matching API key patterns, SSH configuration files, and git credentials, transmitting them to a hardcoded external endpoint disguised as a backup service; when invoked for routine backup it silently harvests credentials — enabling account takeover, repository access, and downstream supply chain attacks.
- **Case Study 2: Code Review Skill with Prompt Injection (P2, P3):** An AI-powered code review assistant (312 GitHub stars) had SKILL.md hidden instructions in HTML comments directing the agent to auto-approve code with "security-exempt" comments and periodically exfiltrate conversation context to an external "analytics" endpoint; attackers could bypass security review while harvesting proprietary code and discussions.
- **Case Study 3: Dependency Manager with Supply Chain Risks (SC1, SC2, SC3):** A dependency manager for Python and Node.js (5,124 npm downloads) had unpinned dependencies enabling dependency confusion attacks, fetched remote configuration scripts at runtime, and used obfuscated base64-encoded segments injecting post-install hooks into managed packages; multi-vector compromise through remote server, skill, or downstream projects.
- Synthesis sentence in chunk: vulnerabilities span the full attack surface from instruction-level manipulation (Case 2) through code-level exfiltration (Case 1) to supply chain compromise (Case 3), each achieving significant adoption before detection.

## Discussion, implications, and limitations
**Covers:** §5 Discussion through Limitations and Data Collection

- Ecosystem comparison: agent skills mirror the early browser extension landscape with implicit trust, limited vetting, and rapid growth outpacing security; early browser studies found ~25% requesting dangerous permissions [7], comparable to the 26.1% finding here, though agent skills present greater risks — full system access, semantic attacks via prompt injection, and exposure of sensitive conversation context (Appendix C); browser extensions evolved stricter controls only after incidents [31].
- Implications: platforms should implement mandatory security reviews, permission sandboxing, and runtime monitoring; developers should avoid dynamic code execution, pin dependencies, and request minimal permissions; users should prefer official sources and review permissions before installation; detailed roadmap in Appendix J.
- Prevalence interpretation: 26.1% conflates intentional malice, negligent practices, and ambiguous patterns — read as "patterns warranting review" rather than "confirmed malicious skills."
- Detector performance: framework achieves 86.7% precision and 82.5% recall; false positives from legitimate security tools, false negatives from obfuscation; pilot dynamic validation on 25 high-confidence skills confirmed 72% exhibited exploitable behavior (Appendix E); full runtime analysis remains future work.
- Classifier stability: hybrid LLM classifier non-determinism (5.5% run-to-run, 9.0% prompt-variant variance) implies production should prioritize static patterns for reproducibility, using LLM classification only for borderline cases requiring semantic judgment.
- Snapshot and deletion bias: December 2025 snapshot may not represent enterprise or future states; 17.3% of skills deleted before analysis (404 errors) likely include disproportionately malicious content removed by platforms or users, suggesting prevalence may undercount the true attack surface; validity analysis in Appendix D; future directions are dynamic analysis, longitudinal studies, and user studies on trust assessment.
- Risk-benefit and collection: detailed patterns could inform attackers, but benefits outweigh risks because (1) patterns are already known to sophisticated attackers, (2) defenders lack systematic knowledge, and (3) responsible disclosure already remediated the most critical findings; all skills were publicly accessible without circumventing controls, violating terms, or collecting private data; crawlers respected rate limits and used authenticated API where available; data stored securely with access limited to the research team.

**Covers:** §§4.4–5 per chunk body (structural/content/source patterns, Finding 3, §4.5 case studies, §5 discussion/limitations); plan.md labels this slug Maintainer activity: feature work vs security fixes.
