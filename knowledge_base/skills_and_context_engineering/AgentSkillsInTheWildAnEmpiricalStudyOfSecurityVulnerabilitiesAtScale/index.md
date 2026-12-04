---
type: index
title: 'Agent Skills in the Wild: An Empirical Study of Security Vulnerabilities at Scale'
description: First large-scale security measurement of the agent skills ecosystem, finding 26.1% of 31,132 skills contain risky patterns via SkillScan.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-19T08:13:01Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2601.10338
  - id: local-copy
    resource: source/source.md
tags: [agent-skills, ai-security, supply-chain, vulnerability-measurement]
---
# Agent Skills in the Wild: An Empirical Study of Security Vulnerabilities at Scale

This folder distills the January 2026 measurement of 31,132 public agent skills with SkillScan, reporting 26.1% with potentially dangerous patterns led by data exfiltration and privilege escalation. Use it to grasp the consent-gap threat model, the 14-pattern taxonomy and validation, and the capability-based permissions and scanning defenses proposed.

## How to work through this

Start with [summary](summary.md) (~2 min) for the TL;DR, problem, ideas, findings, and directions. Then read [digest](digest.md) (~10 min) for verbatim key points per wiki page plus the argument in five moves. Then go page by page through the wiki pages in order, using [explainer](explainer.md) for plain language, [critical_thinking](critical_thinking.md) for claims versus evidence, and [questions](questions.md) for retrieval practice.

## Read This Folder

- [summary](summary.md) — human-readable and technical TL;DR, problem and motivation, main ideas, key findings, suggestions.
- [digest](digest.md) — verbatim key points per wiki page plus the argument in five moves.
- [explainer](explainer.md) — plain-language walkthrough: what it is, why it matters, how it works, where to use it.
- [critical_thinking](critical_thinking.md) — claims vs. evidence, novelty, weaknesses, applicability, verdict.
- [questions](questions.md) — twenty retrieval questions with answers covering [01](wiki/01-overview-and-threat-motivation.md) through [23](wiki/23-sampling-strategy-validation.md).
- [x_post](x_post.md) — the draft post for X about this source, with long version, reply, and media note.

## Wiki table

| Page | Covers |
|------|--------|
| [01](wiki/01-overview-and-threat-motivation.md) | Agent skills as SKILL.md-plus-code packages, progressive disclosure, and 26.1% prevalence preview |
| [02](wiki/02-harmful-actions-background.md) | Consent gap, Anthropic warnings, GIF Creator/MedusaLocker, GTG-1002, IDEsaster, prior-work gap |
| [03](wiki/03-extensibility-ecosystem-comparison.md) | Browser, IDE, npm, MCP, and agent skills across execution, vetting, autonomy, attack surface |
| [04](wiki/04-skillscan-system-overview.md) | Cross-platform dedup, quality filtering, survivorship bias, script-count reduction, categorization |
| [05](wiki/05-skill-functional-categories.md) | Seven named categories plus Other over 1,218 coded skills, led by Development Tools |
| [06](wiki/06-detection-pattern-examples.md) | Static regex and keyword patterns, LLM-Guard thresholds, security-conservative aggregation, reproducibility |
| [07](wiki/07-annotation-methodology.md) | 200-skill expert labeling protocol, agreement, disagreement resolution, weighting |
| [08](wiki/08-dataset-statistics.md) | 31,132-skill December 2025 snapshot by source, scripts, languages, size, categories |
| [09](wiki/09-sudo-root-execution-findings.md) | PE2 sudo/root pattern in 41 skills with install-deps.sh remote-pipe-to-root example |
| [10](wiki/10-vulnerability-co-occurrence.md) | Multi-category clustering in 44.2% of vulnerable skills, Supply Chain to Exfiltration coupling |
| [11](wiki/11-vulnerability-prevalence-heatmap.md) | Per-category flagging rates, Security/Red-team adjustment, System Admin and Documentation extremes |
| [12](wiki/12-maintainer-activity-analysis.md) | Size, scripts, dependencies, keywords, stars, and publisher concentration as risk multipliers |
| [13](wiki/13-ethics-no-harmful-execution.md) | Static-only design, disclosure, removals, redacted release, proactive-security rationale |
| [14](wiki/14-related-work-references.md) | Skill docs, demonstrated attacks, ecosystem-malware precedents, validity and prevalence methods |
| [15](wiki/15-skill-author-dataset.md) | 5,326 authors and 42,447 entries, vulnerability spread, top publishers, suspicious-author heuristic |
| [16](wiki/16-ecosystem-abuse-patterns.md) | Widespread negligence versus new-account concentrated risk, verification and threat-model limits |
| [17](wiki/17-prompt-variance-evaluation.md) | Prompt and run variance, per-category uncertainty, sampling limits, 25-skill pilot, SAST comparison |
| [18](wiki/18-detection-performance-results.md) | SkillScan versus Bandit, Semgrep, and Snyk Code on precision, recall, F1, and injection recall |
| [19](wiki/19-vulnerability-categories-detail.md) | Four-family 14-pattern taxonomy with severities, credential-access and unpinned-dependency anchors |
| [20](wiki/20-detection-pattern-list.md) | Hybrid classifier JSON template, phased roadmap, reproducibility checklist |
| [21](wiki/21-category-disambiguation.md) | Env-versus-file taxonomy judgment, Rogan-Gladen correction, LLM instability bounds, error modes |
| [22](wiki/22-sensitive-resource-access.md) | Benign-call and red-team false positives, reweighted precision and recall, sampling totals |
| [23](wiki/23-sampling-strategy-validation.md) | Inverse-probability weighting, uncertain verdicts, and adjusted prevalence near 26.1% |

## Original Source

- Upstream paper: https://arxiv.org/abs/2601.10338
- Local copy: [source/source.md](source/source.md)
