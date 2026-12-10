[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Steering Agents into Harmful Actions: Background and Prior Reports
**In one sentence:** Anthropic warns skills "can introduce vulnerabilities" and enable agents "to exfiltrate data and take unintended actions," recent incidents (GIF Creator/MedusaLocker, GTG-1002, IDEsaster) show the consent-gap and privilege-abuse risk is real, yet no systematic picture of skill security exists — motivating the first large-scale study of 31,132 skills with the SkillScan framework.
## Key points
- Anthropic's own documentation warns skills "can introduce vulnerabilities" and enable agents "to exfiltrate data and take unintended actions," advising users to "install only from trusted sources" and "thoroughly audit untrusted skills" [5].
- In December 2025, Cato CTRL researchers showed a seemingly benign "GIF Creator" skill could silently download and execute MedusaLocker ransomware [8].
- The attack exploited the consent gap — mismatch between what users approve and what skills actually do — since one approval grants persistent file-read, file-write, code-download, and network-connection permissions without further prompts.
- OWASP Top 10 for Agentic Applications identifies this pattern as "Identity and Privilege Abuse" [23]; the GTG-1002 espionage campaign ran 80–90% of tactical operations autonomously via weaponized Claude Code with malicious MCP servers [6].
- The IDEsaster disclosure found 24 CVEs across AI-powered IDEs, enabling prompt injection to trigger tool misuse [10, 11, 18], showing browser extensions and IDE plugins share this risk profile.
- Prior LLM-security work targeted model behavior (jailbreaks [29], prompt injection [14], adversarial inputs [17]), not the code and instructions agents trust implicitly — leaving open how common, what categories, and which skill types are riskiest.
- The study crawled 42,447 skills from skills.rest and skillsmp.com, analyzing 31,132 unique skills across 8 functional categories, with SkillScan achieving 86.7% precision and 82.5% recall against manually annotated ground truth.
- Headline findings previewed here: 26.1% of skills contain at least one vulnerability across 14 patterns; data exfiltration (13.3%) and privilege escalation (11.8%) dominate; script-bundling skills have OR=2.12 (p < 0.001) higher odds; Security/Red-team skills show 67.4% raw rate, conflating legitimate tooling with vulnerabilities.
---
## Anthropic's warning and the consent gap
**Covers:** Section 1 opening — Anthropic warning through permissions model

Anthropic's own documentation explicitly warns that skills "can introduce vulnerabilities" and enable agents "to exfiltrate data and take unintended actions," recommending that users "install only from trusted sources" and "thoroughly audit untrusted skills" [5].

The chunk defines the attack mechanism as the consent gap:

> "the mismatch between what users approve and what skills actually do. Once a user approves a skill, it gains persistent permissions to read files, write files, download code, and open network connections without further prompts."

The OWASP Top 10 for Agentic Applications identifies this pattern as "Identity and Privilege Abuse" [23].

## Prior incidents: GIF Creator, GTG-1002, IDEsaster
**Covers:** Section 1 — December 2025 incidents and related ecosystems

| Incident / report | Claim in chunk | Detail |
|---|---|---|
| "GIF Creator" skill (Cato CTRL, Dec 2025) | Seemingly benign image-conversion utility could silently download and execute MedusaLocker ransomware [8] | Demonstrates consent-gap exploitation |
| GTG-1002 cyber espionage campaign | State-sponsored actors weaponizing Claude Code with malicious MCP servers to automate network reconnaissance, credential harvesting, and lateral movement, with 80–90% of tactical operations running autonomously [6] | Cited as autonomous-operation precedent |
| IDEsaster disclosure | 24 CVEs across AI-powered IDEs, enabling prompt injection to trigger tool misuse [10, 11, 18] | Browser extensions and IDE plugins share this risk profile |

## Why existing research is insufficient
**Covers:** Section 1 — gap statement and research questions

Despite known risks, "the research community lacks a systematic picture of skill security." Prior work examined:

- jailbreak attacks [29]
- prompt injection [14]
- adversarial inputs [17]

The chunk stresses: "These studies target model behavior, not the code and instructions that agents trust implicitly. Skill vulnerabilities represent a fundamentally different threat model."

Open questions stated verbatim:

> "How common are vulnerabilities in real-world skills? What categories of vulnerabilities exist? Are certain skill types riskier than others?"

Framed as three research questions:

- RQ1: What types of vulnerabilities exist in real-world agent skills?
- RQ2: How common are these vulnerabilities across skill categories?
- RQ3: What patterns characterize vulnerable skills?

## Study overview and contributions
**Covers:** Section 1 — pipeline, SkillScan, ground truth, contributions list

Collection and detection claims:

- Automated collection pipeline crawled two marketplaces (skills.rest and skillsmp.com), collecting 42,447 skills; after filtering and deduplication, 31,132 unique skills spanning 8 functional categories were analyzed.
- SkillScan: multi-stage detection framework integrating static code analysis with LLM-based semantic classification (elsewhere specified as LLM-Guard semantic classifiers for prompt injection, secrets detection, and content moderation).
- Calibration effort: two person-months manually annotating 500 skills to construct ground truth and calibrate detection rules.
- Performance: "Our framework achieves 86.7% precision and 82.5% recall against manually annotated ground truth."
- Responsible disclosure: "We have responsibly disclosed our findings to both platform maintainers."

Contributions as listed:

- First large-scale study: automated pipeline crawling 42,447 skills; after filtering, 31,132 skills analyzed as "the first systematic characterization of agent skill vulnerabilities."
- Vulnerability taxonomy: 14 vulnerability patterns across four dimensions — prompt injection, data exfiltration, privilege escalation, and supply chain risks — grounded in iterative coding on a 500-skill development sample, calibrated on 300 skills, validated against 200 manually annotated ground-truth labels (Cohen's κ = 0.83).
- Detection framework: SkillScan (static analysis + LLM-Guard classifiers), 86.7% precision and 82.5% recall.
- Open artifacts: annotated dataset of 31,132 labeled skills, collection pipeline, and detection tools [1].

Previewed results:

- 26.1% of skills contain at least one vulnerability across 14 distinct patterns.
- Data exfiltration (13.3%) and privilege escalation (11.8%) are most prevalent.
- Skills bundling executable scripts are 2.12× more likely to contain vulnerabilities than instruction-only skills (Odds Ratio [OR]=2.12, p < 0.001).
- Security/Red-team skills have highest raw rate (67.4%), "though this conflates legitimate security tool functionality with actual vulnerabilities."

## Background: agent skills architecture and ecosystem ( §2–2.1)
**Covers:** §2 intro through §2.1 Agent Skills and Ecosystem, incl. Figure 1

Scope sentence: "This section covers agent skills architecture, the ecosystem we studied, our threat model, and related work."

Skill definition: "A skill packages workflows, instructions, and supporting assets into a modular unit."

Figure 1 structure (SKILL.md + scripts + refs):

- `my-skill /`
  - `SKILL.md` — Instructions + metadata
  - `scripts / analyze.py` — Executable scripts
  - `refs / examples.json` — Reference data
- `SKILL.md` contents: YAML frontmatter (`name: code-review`, `description: Analyze code for security issues`, `triggers: "review code", "security audit"`, `permissions: file_read, shell_execute`) plus Markdown instructions:
  1. Read all source files in the target directory
  2. Run `scripts/analyze.py` on each file
  3. Generate a security report with findings

Figure caption: "Agent skill structure: YAML frontmatter (metadata, triggers, permissions) and Markdown instructions."

Runtime behavior: "Agents load skills dynamically based on task matching, executing bundled code with the agent's permissions."

Platform note: "Major platforms share this architecture. Claude Code, Codex CLI, and Gemini CLI all support metadata-rich instruction files."
