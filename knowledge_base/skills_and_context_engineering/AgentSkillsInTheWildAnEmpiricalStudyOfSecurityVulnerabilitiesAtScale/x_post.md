> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Agent Skills in the Wild: An Empirical Study of Security Vulnerabilities at Scale — X post

## Post

Interesting read on agent skills from Liu et al, security researchers: 1 in 4 public skills has a risky pattern.
31,132 scanned; skills with scripts flag 40.6% vs 24.2%.
Treat SKILL.md as untrusted code. Static flags, not exploits.
Scan before publish?
https://arxiv.org/abs/2601.10338

## Long version

Interesting read on agent skills from Liu et al, security researchers: 1 in 4 public skills has a risky pattern. My take: treat every SKILL.md as untrusted code.
They scanned 31,132 marketplace skills with SkillScan, static patterns plus LLM review. Data exfiltration (13.3%) and privilege escalation (11.8%) dominate; 5.2% look high-severity. Skills bundling scripts flag at 40.6% vs 24.2% without, and standard scanners miss the instruction-level attacks entirely.
Caveat: static flags, not confirmed exploits - a 25-skill pilot confirmed 18 of 25.
Should installing a skill need a scan the way app stores review apps?
https://arxiv.org/abs/2601.10338

## Reply

Liu et al., arXiv Jan 2026.

## Media

Table 16, SkillScan vs Bandit/Semgrep/Snyk precision, recall, F1 and prompt-injection recall on a 100-skill subset.

## Why this angle

The source's core idea is that roughly one-quarter of public agent skills carry risky patterns, carried by the post's line "1 in 4 public skills has a risky pattern". The script-bundling evidence (40.6% vs 24.2%, OR=2.12) was chosen because it is the strongest validated triage signal and gives the take ("treat SKILL.md as untrusted code, review scripts first") a concrete action; the Bandit-misses-instructions point and the static-flags caveat from critical_thinking.md back the take's strength without overselling the 26.1% as confirmed exploits.
