[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview and Threat Motivation
**In one sentence:** This chunk frames agent skills as modular SKILL.md-plus-code packages that extend agents on demand, and previews the paper's first large-scale security study finding pervasive vulnerabilities across tens of thousands of marketplace skills.
## Key points
- Agent skills are modular packages containing instructions and executable code that dynamically extend agent capabilities.
- A skill is a package containing a SKILL.md file with metadata and instructions, bundled with scripts and supporting resources.
- Agents discover and load skill resources on demand via progressive disclosure — lightweight metadata first, then full instructions, then bundled code only when needed — scaling to thousands of skills without exhausting context windows.
- The study collects 42,447 skills from two major marketplaces and systematically analyzes 31,132 using SkillScan, a multi-stage detection framework integrating static analysis with LLM-based semantic classification.
- 26.1% of skills contain at least one vulnerability, spanning 14 distinct patterns across four categories: prompt injection, data exfiltration, privilege escalation, and supply chain risks.
- Data exfiltration (13.3%) and privilege escalation (11.8%) are most prevalent, while 5.2% of skills exhibit high-severity patterns strongly suggesting malicious intent.
- Skills bundling executable scripts are 2.12x more likely to contain vulnerabilities than instruction-only skills (OR=2.12, p < 0.001).
- The authors claim contributions of a grounded vulnerability taxonomy from 8,126 vulnerable skills, a validated detection methodology at 86.7% precision and 82.5% recall, and an open dataset and detection toolkit.
---
## Paper scope and scale
**Covers:** Title, authors, arXiv:2601.10338v1 [cs.CR] 15 Jan 2026, Abstract

The paper is titled "Agent Skills in the Wild: An Empirical Study of Security Vulnerabilities at Scale" by Yi Liu, Weizhe Wang, Ruitao Feng, Yao Zhang, Guangquan Xu, Gelei Deng, Yuekang Li, and Leo Zhang.

Scope claim (verbatim):

> "The rise of AI agent frameworks has introduced agent skills—modular packages containing instructions and executable code that dynamically extend agent capabilities. While this architecture enables powerful customization, skills execute with implicit trust and minimal vetting, creating a significant yet uncharacterized attack surface."

Scale and method (verbatim facts):

> "We conduct the first large-scale empirical security analysis of this emerging ecosystem, collecting 42,447 skills from two major marketplaces and systematically analyzing 31,132 using SkillScan, a multi-stage detection framework integrating static analysis with LLM-based semantic classification."

Headline results (verbatim facts):

> "Our findings reveal pervasive security risks: 26.1% of skills contain at least one vulnerability, spanning 14 distinct patterns across four categories—prompt injection, data exfiltration, privilege escalation, and supply chain risks."

> "Data exfiltration (13.3%) and privilege escalation (11.8%) are most prevalent, while 5.2% of skills exhibit high-severity patterns strongly suggesting malicious intent."

> "We find that skills bundling executable scripts are 2.12x more likely to contain vulnerabilities than instruction-only skills (OR=2.12, p < 0.001)."

Contributions listed:

> "Our contributions include: (1) a grounded vulnerability taxonomy derived from 8,126 vulnerable skills, (2) a validated detection methodology achieving 86.7% precision and 82.5% recall, and (3) an open dataset and detection toolkit to support future research [1]."

Prescription (verbatim):

> "These results demonstrate an urgent need for capability-based permission systems and mandatory security vetting before this attack vector is further exploited."

Keywords: Agent skills, AI security, vulnerability analysis, supply chain security, prompt injection, large language models.

## Why skills widen the attack surface
**Covers:** 1 Introduction (partial)

Definition and mechanism:

> "A skill is a package containing a SKILL.md file with metadata and instructions, bundled with scripts and supporting resources [5]."

> "Agents discover and load these resources on demand, enabling specialized tasks without bloating their core capabilities."

Ecosystem adoption stated in chunk:

- "Major platforms have adopted this model. Claude Code, Codex CLI, and Gemini CLI all support metadata-rich instruction files with bundled scripts [4, 13, 21]."
- "Marketplaces like skills.rest and skillsmp.com aggregate skills from public repositories without mandatory security review [32, 33]."
- "In October 2025, Anthropic released the Agent Skills specification as an open standard, designed to work across different AI models and platforms [3]."

Progressive disclosure design:

> "The architecture uses progressive disclosure: agents first load lightweight metadata, then retrieve full instructions, and finally execute bundled code only when needed. This design scales to thousands of skills without exhausting context windows."

Trust and risk claim (verbatim):

> "Skills can bundle arbitrary executable code: Python scripts, shell commands, or other programs. Agents execute this code with high trust and minimal scrutiny [5]."

> "A compromised skill could exfiltrate sensitive data, execute unauthorized system commands, or manipulate the [...]"

Disclaimer noted in chunk:

> "Disclaimer: This paper contains examples of potentially harmful code patterns. We follow responsible disclosure practices and reported critical findings to platform maintainers before publication."

**Covers:** chunk 01-agent-skills-in-the-wild-an.md (title through Introduction opening)
