[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Related Work and References
**In one sentence:** This chunk is the paper's bibliography entries [5]–[36] plus the opening of Appendix A, grounding agent-skill security in official skill docs, demonstrated skill/MCP/IDE attacks, ecosystem-malware measurements, and standard validity/prevalence methods.
## Key points
- Official agent-skill architecture sources cited are Anthropic Claude Code Skills docs [5], Gemini CLI Skills docs using `SKILL.md` in `.gemini/skills/` [13], and Codex CLI Skills docs using `SKILL.md` in `.codex/skills/` [21].
- Demonstrated skill/agent attacks cited include weaponizing legitimate Claude skills to deliver MedusaLocker ransomware with a consent-gap, disclosed to Anthropic Oct 30, 2025 [8], and prompt injection through skill files bypassing Claude Code guardrails [28].
- State-sponsored AI-orchestrated espionage (GTG-1002) is cited as weaponizing Claude Code with malicious MCP servers, with 80–90% of tactical operations executed autonomously [6].
- IDE/agent supply-chain vectors cited include the Rules File Backdoor via hidden instructions in AI IDE config files [25] and 24 CVEs across AI-powered IDEs with a prompt-injection → tool-misuse → IDE-exploitation chain [18].
- Ecosystem-scale malware precedents cited include 339 malware packages across npm/PyPI/RubyGems [9], 5.6% of 52,880 VS Code extensions with suspicious behavior [10], 4,410 extensions stealing search queries [11], 900K+ downloads of malicious AI-themed Chrome extensions [24], and 2,051 misused GPTs out of 755,297 collected [30].
- Appendix A opens a skill-author risk analysis over repository metadata for 5,326 unique authors contributing 42,447 skill entries (pre-filtering), including account creation dates, follower counts, repository statistics, and profile-completeness indicators.
- Method references cited are Rogan–Gladen (1978) prevalence correction for imperfect screening tests [27], Landis–Koch kappa interpretation (0.61–0.80 substantial, 0.81–1.00 almost perfect) [16], and Wohlin et al. validity threats (construct, internal, external, conclusion) [34].
---
## Official skill documentation
**Covers:** Refs [5], [13], [21]

- [5] Anthropic. 2025. Claude Code Skills Documentation. `https://docs.anthropic.com/en/docs/claude-code/skills`. Described as: "Official documentation for agent skills architecture."
- [13] Google. 2025. Gemini CLI Skills Documentation. `https://geminicli.com/docs/cli/skills`. Described as: "Agent skills for Gemini CLI using SKILL.md format in .gemini/skills/ directory."
- [21] OpenAI. 2025. Codex CLI Skills Documentation. `https://developers.openai.com/codex/skills/`. Described as: "Agent skills for Codex CLI using SKILL.md format in .codex/skills/ directory."
- Related registries/marketplaces cited: SkillsMP aggregating skills from public GitHub repositories with "search, categorization, and quality indicators" [32]; Skills.rest registry "with automated indexing from GitHub repositories" [33].

## Demonstrated attacks on skills, MCP, and AI IDEs
**Covers:** Refs [6], [8], [25], [18], [28], [14], [17]

- [6] Anthropic. 2025. "Disrupting the First Reported AI-Orchestrated Cyber Espionage Campaign." GTG-1002 campaign: "state-sponsored actors weaponized Claude Code with malicious MCP servers; 80-90% of tactical operations executed autonomously."
- [8] Inga Cherny. 2025. "Cato CTRL Threat Research: From Productivity Boost to Ransomware Nightmare – Weaponizing Claude Skills with Medusa-Locker." Verbatim description: "Demonstrates weaponizing legitimate skills to deliver ransomware; highlights consent gap vulnerability; disclosed to Anthropic Oct 30, 2025."
- [28] Schmotz, Abdelnabi, and Andriushchenko. 2025. "Agent Skills Enable a New Class of Realistic and Trivially Simple Prompt Injections." arXiv:2510.26328 [cs.CR]. Described as: "Demonstrates prompt injection through agent skill files; shows how to bypass Claude Code guardrails."
- [25] Pillar Security. 2025. "New Vulnerability in GitHub Copilot and Cursor: How Hackers Can Weaponize Code Agents." Described as: "Rules File Backdoor: supply chain attack via hidden instructions in AI IDE config files."
- [18] Ari Marzouk. 2025. "IDEsaster: 30+ Critical Vulnerabilities Found in AI IDEs (Cursor, Copilot, Windsurf)." Described as: "24 CVEs across AI-powered IDEs; attack chain: prompt injection to tool misuse to IDE feature exploitation."
- Foundational indirect-prompt-injection reference [14]: Greshake et al. 2023, "Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection," AISec '23, pp. 79–90, doi:10.1145/3605764.3623985.
- Prompt-injection benchmarking reference [17]: Liu et al. 2024, "Formalizing and Benchmarking Prompt Injection Attacks and Defenses," USENIX Security, pp. 1831–1847, Penn State and Duke University.

## Ecosystem-malware and permission precedents
**Covers:** Refs [7], [9], [10], [11], [12], [24], [30], [31], [35], [36], [15], [20], [29]

| Ref | Population measured | Finding as stated in chunk |
|---|---|---|
| [9] Duan et al., NDSS '21 | npm, PyPI, RubyGems | "Identified 339 malware packages across npm, PyPI, and RubyGems; Georgia Tech." |
| [10] Edirimannage et al. 2024 | 52,880 VS Code extensions | "found 5.6% with suspicious behavior" |
| [11] Eriksson et al., SAC '22 | Browser extensions | "Found 4,410 extensions stealing search queries; Chalmers University." |
| [24] OX Security 2025 | Chrome extensions | "Malicious AI-themed extensions with 900K+ downloads exfiltrating LLM conversations." |
| [30] Shen et al., S&P '25 | 755,297 GPTs | "identified 2,051 misused GPTs" |
| [35] Zhang et al., TOSEM 2025 | NPM and PyPI | "Detected 683 and 799 new malicious packages in PyPI and NPM." |

- Browser-extension architecture precedent [7]: Barth et al., NDSS '10, "Protecting Browsers from Extension Vulnerabilities," "Early analysis of Firefox extension security; proposed Chrome extension architecture."
- Browser-extension hardening precedent [11 context]: "Hardening the Security Analysis of Browser Extensions," SAC '22, ACM pp. 1694–1703, doi:10.1145/3477314.3507098.
- Permission-fatigue precedent [12]: Felt et al., SOUPS '12, "Android Permissions: User Attention, Comprehension, and Behavior," "Foundational study on permission consent fatigue."
- 2025 malicious-extension study [31]: Singh et al., arXiv:2503.04292 [cs.CR], IIT Jammu.
- npm risk reference [36]: Zimmermann et al., USENIX Security 2019, "Small World with High Risks: A Study of Security Threats in the npm Ecosystem," pp. 995–1010.
- MCP security/maintainability reference [15]: Hasan et al. 2025, arXiv:2506.13538.
- Supply-chain review [20]: Ohm et al., DIMVA '20, "Backstabber's Knife Collection: A Review of Open Source Software Supply Chain Attacks," Springer pp. 23–43.
- Jailbreak characterization [29]: Shen et al., CCS '24, "'Do Anything Now': Characterizing and Evaluating In-The-Wild Jailbreak Prompts on Large Language Models," doi:10.1145/3658644.3670388.

## Taxonomies, defenses, and methods
**Covers:** Refs [19], [22], [23], [26], [16], [27], [34], [48-line context]

- [19] MITRE Corporation. 2024. MITRE ATT&CK: Privilege Escalation. `https://attack.mitre.org/tactics/TA0004/`. Defined as "techniques to gain higher-level permissions on a system or network."
- [22] OWASP Foundation. 2025. OWASP Top 10 for Large Language Model Applications. Described as: "Industry standard taxonomy of LLM security risks including prompt injection, insecure output handling, supply chain vulnerabilities, and data leakage."
- [23] OWASP GenAI Security Project. 2025. OWASP Top 10 for Agentic Applications. Described as: "Industry framework for agentic AI risks: Agent Goal Hijack, Identity Abuse, RCE, Tool Misuse, Supply Chain, Memory Poisoning, etc."
- [26] Protect AI. 2024. LLM Guard. `https://llm-guard.com/`. Described as: "Open-source library providing modular input/output scanners for LLM security: prompt injection detection, PII anonymization, secrets detection, toxicity filtering, and more."
- [16] Landis and Koch. 1977. "The Measurement of Observer Agreement for Categorical Data." Biometrics 33, 1, pp. 159–174, doi:10.2307/2529310. Glossed as: "Classic reference for interpreting Cohen's kappa: 0.61–0.80 substantial, 0.81–1.00 almost perfect agreement."
- [27] Rogan and Gladen. 1978. "Estimating Prevalence from the Results of a Screening Test." Am. J. Epidemiology 107, 1, pp. 71–76, doi:10.1093/oxfordjournals.aje.a112510. Glossed as: "Standard epidemiological method for correcting prevalence estimates when using imperfect diagnostic tests."
- [34] Wohlin et al. 2012. Experimentation in Software Engineering. Springer, doi:10.1007/978-3-642-29044-2. Glossed as: "Standard reference for validity threats in empirical software engineering: construct, internal, external, and conclusion validity."

## Appendix A — Skill author analysis (opening)
**Covers:** Appendix A through A.1 Dataset Overview

> "To understand the agent skill ecosystem's risk landscape, we collected and analyzed repository metadata for all skill authors. This analysis reveals patterns in author profiles, skill publishing behavior, and risk concentration that complement our vulnerability detection findings."

- Table 11 context: "Table 11 summarizes the skill author population. We collected repository metadata for 5,326 unique authors contributing 42,447 skill entries (pre-filtering). The dataset includes account creation dates, follower counts, repository statistics, and profile completeness indicators."
- Heading present: "A.1 Dataset Overview" (table body itself is not in this chunk).
