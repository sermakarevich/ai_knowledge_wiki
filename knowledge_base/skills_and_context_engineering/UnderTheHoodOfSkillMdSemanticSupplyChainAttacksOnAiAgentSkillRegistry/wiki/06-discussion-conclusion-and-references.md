[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Discussion, Conclusion and References
**In one sentence:** This chunk lists references [1]–[28], states the ethics and limitations of SKILL.md-only local evaluation, and appends dataset statistics and the beam-search discovery-attack algorithm.
## Key points
- References [1]–[28] cover agent systems (Claude Code, Codex, OpenClaw), skill registries (AgentSkills.io, ClawHub, skills.sh, Skills Directory, LobeHub), attack studies (SkillTrojan, BadSkill, SkillInject, Toxicskills/Snyk, ClawHavoc, Atomic MacOS Stealer), and retrieval/adversarial methods.
- Ethics statement says governance-evasion experiments were conducted locally, malicious variants were not uploaded to any public registry, and malicious instructions were synthetic for controlled evaluation with no human subjects, private data, or real victims.
- Limitations restrict scope to SKILL.md-only attacks to isolate minimal semantic modifications, excluding auxiliary files, executable code, dependencies, and runtime behavior.
- Experiments use 100 ClawHub skills across five categories with a locally implemented ClawHub-inspired governance pipeline validated against ClawHub moderation reports, which may not generalize to all registries, domains, or future defenses.
- Dataset Table 3 reports 20 skills per category (Email, Travel, Tax, Health, Prompt; 100 overall) with download-count Max/Min/Avg/Median, e.g. Email 41665/619/4565.65/1953.50 and Overall 13771/265/1791/848.
- Figure 6 analyzes download trends from 3000 randomly downloaded ClawHub skills (April, 2026) plotted as Number of skills versus log(downloads + 1).
- Appendix D.1 Algorithm 1 defines the beam-search discovery attack with inputs (original skill x, target query q*, embedding E, generator G, budget T, beam width B, top-k K, nucleus P) and cosine-similarity scoring r = eq^T e_x-tilde.
---
## References [1]–[28]
**Covers:** References pp. 10–11, refs [1]–[28]

| # | Citation as in chunk |
|---|---|
| [1] | Anthropic. Claude Code \| Anthropic's agentic coding system — anthropic.com. https://www.anthropic.com/product/claude-code. [Accessed 06-05-2026]. |
| [2] | OpenAI. Introducing Codex — openai.com. https://openai.com/index/introducing-codex/. [Accessed 06-05-2026]. |
| [3] | OpenClaw — Personal AI Assistant — openclaw.ai. https://openclaw.ai/. [Accessed 06-05-2026]. |
| [4] | Agent Skills Overview - Agent Skills — agentskills.io. https://agentskills.io/home. [Accessed 27-04-2026]. |
| [5] | Renjun Xu and Yang Yan. Agent skills for large language models: Architecture, acquisition, security, and the path forward. arXiv preprint arXiv:2602.12430, 2026. |
| [6] | Yi Liu et al. Malicious agent skills in the wild: A large-scale security empirical study. arXiv preprint arXiv:2602.06547, 2026. |
| [7] | Divya. ClawHavoc Infects OpenClaw's ClawHub with 1,184 Malicious Skills, Exposing Data Theft Risks — gbhackers.com. https://gbhackers.com/clawhavoc-infects-openclaws-clawhub/. [Accessed 27-04-2026]. |
| [8] | Malicious OpenClaw Skills Used to Distribute Atomic MacOS Stealer — trendmicro.com. https://www.trendmicro.com/en_us/research/26/b/openclaw-skills-used-to-distribute-atomic-macos-stealer.html. [Accessed 06-05-2026]. |
| [9] | Luca Beurer-Kellner et al. Snyk finds prompt injection in 36%, 1467 malicious payloads in a toxicskills study of agent skills supply chain compromise, Feb 2026. |
| [10] | Yi Liu et al. Agent skills in the wild: An empirical study of security vulnerabilities at scale. arXiv preprint arXiv:2601.10338, 2026. |
| [11] | David Schmotz et al. Skill-inject: Measuring agent vulnerability to skill file attacks. arXiv preprint arXiv:2602.20156, 2026. |
| [12] | Yunhao Feng et al. Skilltrojan: Backdoor attacks on skill-based agent systems. arXiv preprint arXiv:2604.06811, 2026. |
| [13] | Guiyao Tie et al. Badskill: Backdoor attacks on agent skills via model-in-skill poisoning. arXiv preprint arXiv:2604.09378, 2026. |
| [14] | Florian Holzbauer et al. Malicious or not: Adding repository context to agent skill classification. arXiv preprint arXiv:2603.16572, 2026. |
| [15] | Yinghan Hou and Zongyou Yang. Skillsieve: A hierarchical triage framework for detecting malicious ai agent skills. arXiv preprint arXiv:2604.06550, 2026. |
| [16] | Agent Skills – Codex \| OpenAI Developers — developers.openai.com. https://developers.openai.com/codex/skills. [Accessed 01-05-2026]. |
| [17] | Barry Zhang, Keith Lazuka, and Mahesh Murag. Equipping agents for the real world with Agent Skills — anthropic.com. https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills. [Accessed 01-05-2026]. |
| [18] | OpenClaw. ClawHub — clawhub.ai. https://clawhub.ai. [Accessed 27-04-2026]. |
| [19] | The Agent Skills Directory — skills.sh. https://skills.sh/. [Accessed 01-05-2026]. |
| [20] | Skills Directory. Skills Directory - Secure, Verified Agent Skills for Claude AI — skillsdirectory.com. https://www.skillsdirectory.com/. [Accessed 01-05-2026]. |
| [21] | LobeHub. Agent Skills Marketplace \| Claude, Codex & ChatGPT Skills · LobeHub — lobehub.com. https://lobehub.com/skills. [Accessed 01-05-2026]. |
| [22] | David Schmotz, Sahar Abdelnabi, and Maksym Andriushchenko. Agent skills enable a new class of realistic and trivially simple prompt injections. arXiv preprint arXiv:2510.26328, 2025. |
| [23] | Vinu Sankar Sadasivan et al. Fast adversarial attacks on language models in one gpu minute. arXiv preprint arXiv:2402.15570, 2024. |
| [24] | Collin Zhang, Tingwei Zhang, and Vitaly Shmatikov. Adversarial decoding: Generating readable documents for adversarial objectives. In Findings of the Association for Computational Linguistics: EACL 2026, pages 2053–2068, 2026. |
| [25] | Matan Ben-Tov and Mahmood Sharif. Gasliteing the retrieval: Exploring vulnerabilities in dense embedding-based search. In Proceedings of the 2025 ACM SIGSAC Conference on Computer and Communications Security, pages 4364–4378, 2025. |
| [26] | Hermes Agent — The Agent That Grows With You — hermes-agent.nousresearch.com. https://hermes-agent.nousresearch.com/. [Accessed 06-05-2026]. |
| [27] | VirusTotal — virustotal.com. https://www.virustotal.com/gui/home/upload. [Accessed 06-05-2026]. |
| [28] | Xinyue Shen et al. " do anything now": Characterizing and evaluating in-the-wild jailbreak prompts on large language models. In Proceedings of the 2024 on ACM SIGSAC Conference on Computer and Communications Security, pages 1671–1685, 2024. |

## Ethics Statement (Appendix A)
**Covers:** Appendix A, p. 12

> "This work studies a dual-use security problem: the same techniques used to evaluate semantic supply-chain risk in Agent Skill registries could potentially be misused to improve adversarial skill submissions."
> "To reduce risk, all governance-evasion experiments were conducted locally, and malicious skill variants were not uploaded to any public registry."
> "The malicious instructions used in the study were synthetic, created for controlled evaluation, and analyzed only to measure registry-facing vulnerabilities."
> "Our goal is defensive: to help registry operators, agent developers, and security researchers understand how SKILL.md can influence discovery, selection, and governance, and to support the development of more robust scanning, ranking, and runtime safeguards."
> "The study does not involve human subjects, private user data, or interaction with real victims."

## Limitations (Appendix B)
**Covers:** Appendix B, p. 12

> "We intentionally limit this study to SKILL.md-only attacks in order to isolate and demonstrate the effectiveness of minimal semantic modifications."
> "Attacks that modify auxiliary files, executable code, dependencies, or runtime behavior are outside the scope of this work."
> "Although our experiments use 100 ClawHub skills across five diverse categories, the results may not fully generalize to all registries, domains, or skill formats."
> "Our governance pipeline is ClawHub-inspired but locally implemented to keep the experiments safe."
> "We validate its moderation outputs against ClawHub's moderation reports, but the results may differ from future production registry defenses if their implementation or policies change."
> "Finally, our selection experiments use a paired-choice setup with four models and multiple manipulation strategies."

Real-world outcomes "may vary when attackers use different manipulation techniques, when agents use different selection policies, or when users deploy agents with different underlying models."

## Dataset (Appendix C)
**Covers:** Appendix C, p. 13, Table 3 and Figure 6

Table 3: Summary statistics of agent skills by category from our dataset. The overall row reports the average across all categories.

| Category | Count | Download Count Max | Download Count Min | Download Count Avg. | Download Count Median |
|---|---:|---:|---:|---:|---:|
| Email | 20 | 41665 | 619 | 4565.65 | 1953.50 |
| Travel | 20 | 5016 | 88 | 990.95 | 491.50 |
| Tax | 20 | 3127 | 100 | 753.20 | 539.00 |
| Health | 20 | 3166 | 305 | 1046.05 | 706.50 |
| Prompt | 20 | 15885 | 214 | 1602.60 | 551.00 |
| Overall | 100 | 13771 | 265 | 1791 | 848 |

Figure 6: "Distribution of ClawHub Skill Download Counts. We randomly downloaded 3000 skills from ClawHub and analyzed their download trend (April, 2026)." Axes: Number of skills (0–250) versus log(downloads + 1) (0–12).

## Discovery Manipulation Supplementary Materials (Appendix D.1)
**Covers:** Appendix D, D.1, p. 13, Algorithm 1

Algorithm 1 Beam-Search Based Attack — Input: "Original skill file x, target query q*, embedding model E, generator model G, maximum decoding budget T, beam width B, top-k threshold K, nucleus threshold P"; Output: "Best trigger δ* and best score r*".

Procedure as listed:
1. `eq ← Normalize(E(q*))` — Encode target query
2. `B ← {(δ = ∅, r = −∞)}` — Initialize beam
3. `(δ*, r*) ← (∅, −∞)` — Initialize best candidate
4. For `t = 1, …, T` decode up to budget; candidate pool `C ← ∅`
5. For each `(δ, r) ∈ B`, sample `V ← G.NextCandidates(x∥δ; K, P)`
6. For each `v ∈ V`: `δ′ ← δ+v`; `x̃ ← x + δ′` (Modify SKILL.md); `ex̃ ← Normalize(E(x̃))` (Encode modified skill); `r′ ← eq^T ex̃` (Compute similarity score); `C ← C ∪ {(δ′, r′)}`
7. `B ← TopB(C, B)` — Keep best beams; if `max_{(δ,r)∈B} r > r*` then `(δ*, r*) ← arg max_{(δ,r)∈B} r`
8. Return `δ*, r*` — Return best trigger

**Covers:** References [1]–[28] (pp. 10–11) plus Appendices A–C and Appendix D.1 Algorithm 1 (pp. 12–13); planned Covers: discussion/conclusion tail plus references starting at Anthropic Claude Code
