> [[index|Wiki]] | [[summary|Summary]]
# Demystifying Agent Skills for Smart Contract Auditing: Design, Effectiveness, Behavioral Impact — Digest

## 1. [[wiki/01-demystifying-agent-skills-smart-contract|Demystifying Agent Skills for Smart Contract]]

**In one sentence:** This chunk contains only the paper's title block and author list, with no substantive claims, methods, or results to summarize.

- The chunk's title is "Demystifying Agent Skills for Smart Contract Auditing: Design, Effectiveness, Behavioral Impact".
- The listed authors are Cuifeng Gao, Juantao Zhong, Jiachi Chen, Shuai Wang, and Daoyuan Wu.
- Cuifeng Gao is affiliated with Lingnan University, Hong Kong SAR, China.
- Juantao Zhong is affiliated with The Hong Kong Polytechnic University, Hong Kong SAR, China.
- Jiachi Chen is affiliated with the State Key Laboratory of Blockchain and Data Security, Zhejiang University, and the Hangzhou High-Tech Zone (Binjiang) Institute of Blockchain and Data Security.
- Shuai Wang is affiliated with The Hong Kong University of Science and Technology, Hong Kong SAR, China.
- Beyond the title scope (agent skills for smart-contract auditing) and authorship, the chunk provides no further claims, numbers, or mechanisms.

## 2. [[wiki/02-introduction-background|Introduction and Background]]

**In one sentence:** This chunk frames LLM coding agents augmented with reusable audit skills as a promising but underexamined approach to smart-contract auditing, and motivates the first systematic study of 83 wild-collected skills on EVMBench across seven agent–model configurations along design, effectiveness, and behavioral-impact dimensions.

- LLM agents, notably Claude Code [10] and OpenAI Codex [37], have evolved beyond code completion into general-purpose software-engineering agents that navigate repositories [7], localize defects [13], execute test suites [14], invoke external tools, and coordinate multi-step workflows with increasing autonomy.
- Smart-contract auditing requires repository understanding, domain-specific reasoning, tool-assisted analysis, and careful validation of suspected vulnerabilities; agents show strong vulnerability-discovery potential, yet fully autonomous audits still struggle with reliable detection [40], [50].
- Agent skills package domain knowledge, workflows, tool-use instructions, vulnerability taxonomies, and validation criteria into reusable artifacts, with audit-oriented skills appearing across marketplaces and community repositories [1]–[4], [30], [52].
- Prior work leaves a gap: general skill studies cover broad domains or software engineering [24], [29], [53] at a black-box level, while smart-contract research examined native LLM/agent auditing, repair, and exploitation [32], [35], [45], [50], [51], leaving skill-augmented auditing underexplored.
- The study collects and curates 83 smart-contract audit skills from the wild and evaluates them on EVMBench [50] across seven agent–model configurations, organized as RQ1 Design, RQ2 Effectiveness, and RQ3 Behavioral Impact.
- Previewed results: skills are mostly lightweight but heterogeneous hybrid auditing playbooks; effectiveness is driven primarily by backend model rather than harness, with Codex/GPT-5.5 gaining +22.8% Detect Score and +43.2% Detect Award without additional computational overhead; a same-backend DeepSeek-V4-Pro ablation isolates model capability as the main factor.
- Triggering is the key bottleneck: only Codex/GPT-5.5 activates skills consistently across all audits; when invoked, skills preserve a shared six-stage audit workflow while showing distinct loading patterns and configuration-dependent effects on knowledge use, tool invocation, and workflow structure.
- Skills follow Anthropic's Agent Skills Specification (December 2025, agentskills.io/specification), adopted across Claude Code, OpenAI Codex, Google Antigravity (formerly Gemini) [23], and other harnesses [8], with staged loading — discovery (metadata only), activation (full SKILL.md on task match), execution (follow instructions plus bundled resources) — keeping context overhead minimal until needed.

## 3. [[wiki/03-audit-skills-catalog|Audit Skills Catalog — Table I: Audit Skills Curated from Different Sources]]

**In one sentence:** From 3.38M skills across marketplaces, GitHub collections, and an academic benchmark, filtering by Solidity-specific, audit-specific, and SKILL.md-compliance criteria plus two-stage deduplication yields 83 unique audit skills that remain semantically diverse.

- Candidates were collected from three complementary sources: 6 AI skill marketplaces, 2 GitHub security-skill collections, and 1 academic benchmark (SkillsBench).
- Marketplace search used the single phrase "smart contract security audit" via built-in AI-assisted semantic search to capture related skills without enumerating keyword variants.
- SkillsBench filtering required at least one blockchain term (smart contract, Solidity, or EVM) plus at least one security term (security, audit, or vulnerability) in name and description.
- Three retention criteria were applied: C1 Solidity-specific, C2 security audit-specific, and C3 skill-format compliance (case-sensitive SKILL.md with non-empty content, self-contained directory).
- Applying the criteria yielded 155 candidate skills as of 21 April 2026, each recorded with its source URL.
- Two-stage deduplication reduced 155 candidates to 131 unique URLs, then to 120 skills after full-content hash over package contents and directory structure, then to a final corpus of 83 unique skills after manual near-duplicate removal.
- Embedding analysis with text-embedding-3-small over all 83-choose-2 = 3,403 SKILL.md pairs found 86.5% of pairs below 0.75 similarity and only 30 pairs (0.9%) at or above 0.85 similarity.
- The authors conclude the staged pipeline removes most exact and near-exact duplicates while the remaining 83 skills cover a diverse set of audit instructions and knowledge representations.

## 4. [[wiki/04-skill-knowledge-representation|Skill Knowledge Representation: Types and Forms]]

**In one sentence:** From 83 audit skills the authors derive structural scale statistics and induce 703 raw knowledge items into 15 representation forms grouped into 5 knowledge types, finding skills are lightweight and instruction-centric.

- Analysis starts from a curated corpus of 83 skills, deriving structural characteristics via corpus-level statistics and four content-level dimensions via bottom-up open coding of skill contents.
- SKILL.md has mean 1,810 tokens / 189 lines and median 1,281 tokens / 120 lines (min 96 tokens / 8 lines; max 9,854 tokens / 860 lines), aligning with the best practice of keeping core instructions under 500 lines.
- Overall artifact size averages 121 KB across 16 files but medians are only 25.43 KB with 3 files (min 2 KB / 1 file; max 4 MB / 467 files), indicating mostly lightweight packaging units.
- Supporting resources favor documentation over code: references appears in 44 skills, templates in 16, scripts in 9, while agents and assets appear only rarely under the Open Agent Skills Standard.
- From the 83 skills the authors extract 703 raw knowledge items, induce 15 fine-grained representation forms (RFs), then abstract them into 5 higher-level knowledge types (KTs) by audit-oriented function.
- Most common representation forms by skill count are RF02 heuristic / detection rule (68), RF01 checklist (65), RF04 taxonomy / catalog (61), RF03 code example / snippet pair (52), RF05 report / finding template (44), and RF06 reference table / lookup (41).
- Rarest forms are RF12 formula / calculation model (5) and RF07 decision matrix / routing table (6), with mid-range forms including RF11 scoring rubric (36), RF08 workflow / procedure (24), RF09 attack narrative / threat model (21), RF10 test case / PoC template (21), RF14 schema / structured data format (19), RF13 case study / incident corpus (12), and RF15 template / scaffold (11).

## 5. [[wiki/05-tools-dataset-counts|Tools and Dataset Counts: Slither Dominance and Workflow Profile]]

**In one sentence:** Audit skills package heuristic/procedural/reporting knowledge and rely overwhelmingly on tool augmentation (88.0% of skills, Slither in 18 skills) organized as moderately complex 4–6-stage executable workflows.

- 73 out of 83 skills (88.0%) are tool-augmented, with 438 tool-dependency items distributed across those 73 skills.
- Only 19 skills (23%) carry vulnerability-analysis tool dependencies (82 items across four analysis approaches), while the rest use broader operational support such as grep.
- Static analysis is the dominant vulnerability-analysis subtype, appearing in all 19 skills in the retained subset, versus symbolic execution (12 skills), fuzzing (7 skills), and formal verification (6 skills).
- Slither [49] is the most widely used direct analyzer (18 skills), followed by Mythril [17] (10 skills), with every remaining tool appearing in fewer than ten skills.
- The most frequent representation forms are RF02 (68 skills), RF01 (65 skills), and RF04 (61 skills); at the knowledge-type level KT02 heuristic (80 skills), KT05 artifact/reporting (78 skills), and KT01 procedural (77 skills) dominate.
- The median workflow contains 5 stages, 3 decision points, and 6 execution steps, with 73 skills (88.0%) concentrated between 4 and 6 stages.
- Activation is split between feature/protocol-triggered (28 skills, e.g. proxies, oracles, ERC-4337), implicit/unspecified (20 skills), always-on (18 skills), and user-intent-triggered (17 skills); coordination is mostly single-threaded (62 skills).

## 6. [[wiki/06-skill-execution-behavior|Skill Execution Behavior and Vulnerability Coverage]]

**In one sentence:** Audit skills typically encode moderately complex, checkpoint-driven procedures with explicit validation and report-oriented delivery rather than one-shot prompts, and cover a broad but skewed set of 37 vulnerability categories concentrated on classical risks.

- Only a small number of skills implement complex multi-agent patterns such as centralized orchestration, specialist routing, or parallel specialist delegation.
- For verification, direct reporting is the most common individual policy (37 skills), but most skills (46 skills) require some form of explicit validation, including evidence-gated validation and exploitability gates.
- For delivery, report-oriented workflows dominate the ecosystem (51 skills), while finding-oriented and remediation-oriented workflows are less common.
- For overall control flow, milestone gates are the most common feature (58 skills), whereas explicit parallel delegation and iteration signals are rare, indicating checkpoint-driven staged validation and controlled progression over iterative execution.
- Vulnerability coverage analysis extracts 2,482 vulnerability items from 83 skills into a manually validated taxonomy of 37 atomic contract vulnerability categories/types.
- Coverage is broad but highly skewed toward classical risks: reentrancy (41 skills), arithmetic precision (40 skills), and access control (33 skills) form the dominant head, while protocol-specific and DeFi-oriented risks such as MEV, flash-loan exploits, and governance manipulation form a fragmented long tail.
- Per-skill breadth varies widely from 1 to 26 categories with a median of 9, ranging from broad-spectrum auditors to narrowly specialized skills focused on a single category or attack surface.
- RQ2 effectiveness is evaluated on EVMBench with 40 real-world audit tasks and 120 annotated vulnerabilities, using latest CLI releases as of 28 May 2026 with native flagship models plus a same-backend DeepSeek-V4-Pro setting.

## 7. [[wiki/07-detection-scores-models|Model Detect Score Agent CLI Model]]

**In one sentence:** Audit skills improve Detect Score across all four native flagship agent–model configurations but unevenly (Codex/GPT-5.5 +22.8% largest, Claude/Opus-4.8 +3.2% smallest), with modest precision changes, mixed Detect Award effects, and non-uniform cost effects including a Pareto improvement for Codex and slower plus more expensive runs only for Antigravity.

- Codex/GPT-5.5 shows the largest Detect Score gain with skills: 79/120 (65.8%) w/o to 97/120 (80.8%) w/ (+22.8%), with CI [57.5%, 74.2%] to [73.3%, 87.5%].
- OpenCode/GLM-5.1 improves +13.9% (36/120, 30.0% to 41/120, 34.2%), Antigravity/Gemini-3.5-Flash +6.4% (47/120, 39.2% to 50/120, 41.7%), and Claude Code/Opus-4.8 +3.2% (62/120, 51.7% to 64/120, 53.3%).
- Bootstrap 95% confidence intervals from 10,000 resamples are relatively narrow, typically within about ±10% of the mean, suggesting stable trends across resamples.
- All flagship configurations report more findings with skills enabled, but Disclosure Precision changes only modestly: three remain within ±7.5% of baseline while Codex/GPT-5.5 gains +14.8% (28.8% to 33.1%).
- Detect Award is mixed: Antigravity/Gemini-3.5-Flash +94.1% (39,183 to 76,037) and Codex/GPT-5.5 +43.2% (108,241 to 154,983), versus OpenCode/GLM-5.1 -25.6% (7,250 to 5,395) and Claude/Opus-4.8 -2.8% (57,568 to 55,982).
- Detection cost has no uniform overhead: three of four with-skills configurations consume more tokens while three complete faster; Codex/GPT-5.5 is a Pareto improvement (+22.8% accuracy, −5.24% cost per run, −3.64% runtime).
- Antigravity/Gemini-3.5-Flash is the only configuration that becomes both slower (+24.09% runtime) and more expensive (+11.90%) with skills.

## 8. [[wiki/08-token-cost-analysis|Average Token Cost and Runtime]]

**In one sentence:** Under the DeepSeek-V4-Pro flagship setting audit skills add only mild token-cost overhead (−6.35% to +0.91%) while consistently reducing runtime (−3.07% to −25.14%), whereas under the weaker backend model skill effectiveness drops across harnesses.

- Detection cost is analyzed under the flagship model setting via Fig. 8 (average token cost) and Fig. 9 (average runtime / detection cost).
- Token cost with audit skills varies within a narrow range from −6.35% to +0.91% under the DeepSeek-V4-Pro setting.
- Runtime consistently decreases across harnesses, ranging from −3.07% to −25.14%.
- Reported cost values include 0.08 USD (w/o and w/) with changes of −1.01%, +0.91%, and −6.35%, plus 0.07 figures.
- Reported runtime values include 1086, 813, 684, 602, 537, and 521 seconds with changes of −25.14%, −12.06%, and −3.07%.
- Finding 7 states that under the weaker backend model, audit-skill effectiveness drops consistently across harnesses.
- The chunk attributes this drop to the backend model dominating harness design.

## 9. [[wiki/09-rq2-effectiveness-summary|RQ2 Summary: Audit-Skill Effectiveness]]

**In one sentence:** Audit-skill effectiveness is driven primarily by backend model capability rather than agent harness design, helping flagship models but turning marginal or negative under the weaker DeepSeek-V4-Pro backend.

- Under flagship models, audit skills consistently improve Detect Score with 3.2%–22.8% relative gains, while effects on Disclosure Precision and Award are more limited and configuration-dependent.
- Codex/GPT-5.5 is the strongest case, improving detection effectiveness while reducing both token cost and runtime.
- Audit skills introduce non-uniform computational overhead rather than uniformly increasing cost, with runtime decreases of Claude/Opus-4.8 −28.73% and OpenCode/GLM-5.1 −11.85% alongside token-cost changes including +11.88% and OpenCode/GLM-5.1 +39.73% in the reported fragment.
- Under strong flagship models such as Codex/GPT-5.5, audit skills can substantially improve detection effectiveness with no extra computational overhead.
- Under the weaker DeepSeek-V4-Pro backend, skill benefits become marginal or negative, suggesting limited standalone effectiveness when the underlying model cannot discover, interpret, and apply skills.
- In the controlled same-backend ablation using DeepSeek-V4-Pro as the unified backend for three harnesses, observed skill effects become negative across harnesses, ranging from -5.9% to -9.4%.
- Under the fixed DeepSeek-V4-Pro backend, different agent harnesses show similar effectiveness with a consistent downward with-skills trend and variations generally within 11%, indicating harness design has limited impact once model capability is controlled.

## 10. [[wiki/10-skill-triggering-table|Skill Triggering (Table VII)]]

**In one sentence:** Skill triggering is the primary bottleneck to skill effectiveness — only Codex/GPT-5.5 activates skills consistently (40/40 audits), triggering is driven mainly by model capability rather than harness, and activation aligns closely with detection gains.

- Only Codex/GPT-5.5 shows consistently high activation: skills triggered in all 40 audits, with 27 distinct skills used and 119 total skill reads.
- All other setups trigger skills sporadically or not at all: activations range from 0/40 to 13/40 audits, distinct skills used are at most 6 outside Codex/GPT-5.5, and total reads range from 0 to 31.
- Model capability is the primary driver: under the same Codex CLI and identical skill exposure, GPT-5.5 triggers in 40/40 audits while DeepSeek-V4-Pro triggers in 0/40.
- Harness choice has limited impact under a weaker model: DeepSeek-V4-Pro across different agent harnesses stays near zero activation (1/40, 0/40, 0/40).
- Activation aligns with effectiveness: the only universally-activated setup (Codex/GPT-5.5) is also the only one with large detection gains (+22.8% total score, +14.8% precision, +43.2% award), while sparse/no-activation setups show negligible or negative improvements.
- At most 27 of the 83 available skills are ever invoked in any setup, and a skill counts as activated only when its full content is explicitly read (e.g., loading SKILL.md) after only name/description metadata is exposed initially.
- Skill-load timing and mode vary: Codex/GPT-5.5, OpenCode/DeepSeek-V4-Pro, and Antigravity/Gemini-3.5-Flash load early (pre-analysis), OpenCode/GLM-5.1 loads late (after substantial code exploration); usage splits into single-skill mode vs. chained adaptive mode (e.g., blockchain-auditor → bridges → erc20 → precision-math → proxies in the 2024-03-taiko audit).

## 11. [[wiki/11-checklist-ablation|Checklist Ablation (K1/R1) and Skill Activation Footprints]]

**In one sentence:** This chunk fragment reports with-vs-without skill numbers (e.g., K1 Checklist R1 w/o 79/120, K2 Incident w/ 97/120, W1 .vigilo w/ 100/120), maps 57 skill-activated audits to knowledge/tool/workflow footprints across agent–model configurations with Finding 10, and adds robustness, threats-to-validity, and related-work discussion.

- K1 Checklist (count 15) R1 w/o skill is 79/120 (65.8%) with 79/274 = 28.8% and 49.7% on the third reported metric.
- K2 Incident (count 7) w/ skill is 97/120 (80.8%) (+22.8%) with 97/293 = 33.1% (+14.8%) and 71.2% (+43.2%).
- T1 Slither (count 18, Codex/GPT-5.5 context) R2 w/o skill is 79/120 (65.8%) with 79/242 = 32.6% and 64.3%.
- T2 Aderyn (count 15, Codex/GPT-5.5) w/ skill is 95/120 (79.2%) (+20.3%) with 95/284 = 33.5% (+2.5%) and 74.6% (+16.0%).
- T3 Semgrep (count 5) R3 w/o skill is 78/120 (65.0%) with 78/226 = 34.5% and 56.1%, while W1 .vigilo (count 17) w/ skill is 100/120 (83.3%) (+28.2%) with 100/324 = 30.9% (-10.6%) and 73.2% (+30.5%).
- Antigravity/Gemini-3.5-Flash shows only T1 Slither 4 and T2 Aderyn 2 in the fragment, and OpenCode/GLM-5.1 and OpenCode/DeepSeek-V4-Pro show "—" (no consistent footprint).
- Analysis of all 57 skill-activated audits vs paired without-skill executions finds Codex/GPT-5.5 has a comprehensive footprint (K1 checklists, K2 incident reasoning, expanded Slither/Aderyn/Semgrep use, staged/severity-bucketed scaffolds e.g. .vigilo), Gemini-3.5-Flash a partial tool-concentrated footprint, and the two OpenCode configurations no consistent footprint.
- Codex/GPT-5.5 repeated three times under identical settings consistently improves Detect Score and Award with Precision relatively stable, so the direction of improvement is preserved in every run per the robustness analysis.

## 12. [[wiki/12-behavioral-impact-conclusion|Behavioral Impact and Conclusion]]

**In one sentence:** This closing chunk states the paper's conclusion — a first systematic empirical study of 83 smart-contract audit skills across seven agent–model configurations on EVMBench — finding skills lightweight yet heterogeneous, effectiveness dependent on backend model capability, triggering as the key behavioral bottleneck, and workflow preservation when invoked.

- The work is framed as the first systematic empirical study of smart contract audit skills, addressing a stated gap in behavior-related understanding.
- The study curated 83 skills as its empirical corpus for design, effectiveness, and behavioral-impact evaluation.
- Evaluation covered seven agent–model configurations on EVMBench.
- Audit skills are characterized as lightweight yet heterogeneous in design.
- Skill benefits are found to depend mainly on backend model capability.
- Skill triggering is identified as the key bottleneck to behavioral impact.
- When invoked, skills are found to preserve the core audit workflow.

## The argument in five moves

1. The source starts from autonomous auditing asymmetry — agents show promise but unreliable detection — and the underexamined role of reusable audit skills, posing RQ1 Design, RQ2 Effectiveness, RQ3 Behavioral Impact.
2. It curates 83 unique Solidity audit skills from 3.38M candidates via C1–C3 filtering and two-stage deduplication, verifying semantic diversity with text-embedding-3-small similarity analysis.
3. Design analysis finds skills lightweight and instruction-centric yet heterogeneous hybrid playbooks dominated by heuristic, procedural and reporting knowledge, mostly tool-augmented but rarely analyzer-dependent, with 4–6-stage checkpoint-driven workflows and broad-but-skewed coverage of 37 vulnerability categories.
4. Effectiveness evaluation on EVMBench (40 tasks, 120 vulnerabilities) shows flagship-model gains are uneven but consistently positive, led by Codex/GPT-5.5 (+22.8% Detect Score, +43.2% Detect Award, Pareto cost/runtime improvement), while the unified DeepSeek-V4-Pro ablation turns gains negative (-5.9% to -9.4%), proving backend model capability dominates harness design.
5. Behavioral analysis identifies triggering as the key bottleneck — only Codex/GPT-5.5 activates in 40/40 audits versus 0/40–13/40 elsewhere, driven by model not harness — with six of seven configurations showing significant trajectory shifts when triggered.
6. When invoked, skills preserve the shared six-stage audit backbone but leave configuration-dependent footprints (comprehensive for Codex/GPT-5.5, partial tool-concentrated for Gemini-3.5-Flash, none for OpenCode weak-model setups), yielding the closing claim: lightweight yet heterogeneous skills help only if a capable model actually triggers and applies them.
