---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Demystifying Agent Skills for Smart Contract Auditing: Design, Effectiveness, Behavioral Impact

### Q1. What does the opening wiki page establish about the paper?

> [!tip]- Answer
> It establishes only the title block, author list, and affiliations, with no methods, results, or claims to summarize. The title is "Demystifying Agent Skills for Smart Contract Auditing: Design, Effectiveness, Behavioral Impact" by Gao, Zhong, Chen, Wang, and Wu across Lingnan, PolyU, Zhejiang, and HKUST affiliations. No abstract, numbers, or mechanisms can be drawn from this chunk alone. See [[wiki/01-demystifying-agent-skills-smart-contract|Demystifying Agent Skills for Smart Contract]].

### Q2. What research gap and study design motivate the work?

> [!tip]- Answer
> The gap is that general skill studies stay black-box while smart-contract work studies native LLM auditing, leaving skill-augmented auditing underexamined despite agents like Claude Code and Codex showing promise but unreliable autonomous detection. The study curates 83 wild audit skills and evaluates them on EVMBench across seven agent-model configurations along RQ1 Design, RQ2 Effectiveness, and RQ3 Behavioral Impact. Skills follow Anthropic's December 2025 Agent Skills Specification with staged discovery, activation on task match, and execution keeping context overhead minimal until needed. See [[wiki/02-introduction-background|Introduction and Background]].

### Q3. How was the 83-skill corpus curated from 3.38M candidates?

> [!tip]- Answer
> Candidates came from 6 marketplaces, 2 GitHub security collections, and SkillsBench, retrieved by the phrase "smart contract security audit" plus blockchain-plus-security keyword filtering. Retention required C1 Solidity-specific, C2 audit-specific, and C3 SKILL.md compliance, yielding 155 candidates as of 21 April 2026. Two-stage deduplication reduced 155 to 131 unique URLs to 120 by full-content hash to 83 by manual near-duplicate removal, with text-embedding-3-small similarity showing 86.5% of 3,403 pairs below 0.75 and only 0.9% at or above 0.85. See [[wiki/03-audit-skills-catalog|Audit Skills Catalog — Table I: Audit Skills Curated from Different Sources]].

### Q4. How lightweight are audit skills structurally?

> [!tip]- Answer
> SKILL.md averages 1,810 tokens and 189 lines with medians of 1,281 tokens and 120 lines, ranging from 96 tokens and 8 lines to 9,854 tokens and 860 lines and aligning with the under-500-lines best practice. Overall artifacts average 121 KB across 16 files but medians are only 25.43 KB with 3 files, indicating mostly lightweight packaging. Supporting resources favor documentation over code, with references in 44 skills, templates in 16, and scripts in 9, while agents and assets appear rarely. See [[wiki/04-skill-knowledge-representation|Skill Knowledge Representation: Types and Forms]].

### Q5. How is audit knowledge represented across the 83 skills?

> [!tip]- Answer
> Bottom-up open coding extracts 703 raw knowledge items into 15 fine-grained representation forms grouped into 5 knowledge types by audit function. The most common forms are RF02 heuristic/detection rule in 68 skills, RF01 checklist in 65, and RF04 taxonomy/catalog in 61, while RF12 formula/calculation model in 5 and RF07 decision matrix/routing table in 6 are rarest. At the type level KT02 heuristic, KT05 artifact/reporting, and KT01 procedural dominate, supporting Finding 2 that skills are hybrid auditing playbooks rather than monolithic prompts. See [[wiki/04-skill-knowledge-representation|Skill Knowledge Representation: Types and Forms]].

### Q6. What tool dependencies do audit skills carry?

> [!tip]- Answer
> Overall 73 of 83 skills (88.0%) are tool-augmented with 438 tool-dependency items, but only 19 skills (23%) carry vulnerability-analysis dependencies totaling 82 items. Static analysis appears in all 19 of those skills versus symbolic execution in 12, fuzzing in 7, and formal verification in 6. Slither is the most used direct analyzer in 18 skills followed by Mythril in 10, with every other tool under ten skills, supporting Finding 3 on static-analysis reliance. See [[wiki/05-tools-dataset-counts|Tools and Dataset Counts: Slither Dominance and Workflow Profile]].

### Q7. What is the typical audit-skill workflow profile?

> [!tip]- Answer
> The median workflow has 5 stages, 3 decision points, and 6 execution steps, with 73 skills (88.0%) concentrated between 4 and 6 stages as moderately complex executable procedures. Activation splits into feature/protocol-triggered in 28 skills, implicit/unspecified in 20, always-on in 18, and user-intent-triggered in 17. Coordination is mostly single-threaded in 62 skills, with centralized orchestration and specialist routing in 10 each and parallel specialist delegation in only 1. See [[wiki/05-tools-dataset-counts|Tools and Dataset Counts: Slither Dominance and Workflow Profile]].

### Q8. How do skills handle verification, delivery, and control flow?

> [!tip]- Answer
> Direct reporting is the most common single verification policy in 37 skills, yet 46 skills require explicit validation through evidence-gated validation or exploitability gates. Delivery is report-oriented in 51 skills versus finding-oriented in 28 and remediation in only 4. Control flow relies on milestone gates in 58 skills with parallel delegation in 11 and iteration signals in 8, yielding Finding 4 that skills encode checkpoint-driven procedures with staged validation and controlled progression. See [[wiki/06-skill-execution-behavior|Skill Execution Behavior and Vulnerability Coverage]].

### Q9. What vulnerability coverage do skills provide and how is effectiveness tested?

> [!tip]- Answer
> From 2,482 extracted items the authors build a validated taxonomy of 37 atomic vulnerability categories with broad but skewed coverage led by reentrancy in 41 skills, arithmetic precision in 40, and access control in 33. Protocol-specific DeFi risks like MEV, flash-loan exploits, and governance manipulation form a fragmented long tail, and per-skill breadth ranges from 1 to 26 categories with median 9. Effectiveness is tested on EVMBench with 40 real-world tasks and 120 annotated vulnerabilities using latest CLIs as of 28 May 2026 with native flagships plus a same-backend DeepSeek-V4-Pro control. See [[wiki/06-skill-execution-behavior|Skill Execution Behavior and Vulnerability Coverage]].

### Q10. How do audit skills change Detect Score, precision, award, and cost under flagship models?

> [!tip]- Answer
> Detect Score improves in all four flagship configurations but unevenly: Codex/GPT-5.5 from 79/120 to 97/120 (+22.8%), OpenCode/GLM-5.1 +13.9%, Antigravity/Gemini-3.5-Flash +6.4%, and Claude/Opus-4.8 +3.2%, with narrow bootstrap 95% intervals. Disclosure Precision moves modestly within ±7.5% except Codex +14.8%, while Detect Award is mixed with Antigravity +94.1% and Codex +43.2% versus OpenCode −25.6% and Claude −2.8%. Codex is a Pareto improvement with lower cost per run and faster runtime, while only Antigravity becomes both slower (+24.09%) and more expensive (+11.90%). See [[wiki/07-detection-scores-models|Model Detect Score Agent CLI Model]].

### Q11. What token-cost and runtime overhead appears under the DeepSeek-V4-Pro setting?

> [!tip]- Answer
> Token cost varies narrowly from −6.35% to +0.91% while runtime consistently decreases from −3.07% to −25.14% across harnesses. Reported fragments include costs around 0.07–0.08 USD and runtimes such as 1086, 813, 684, 602, 537, and 521 seconds. Finding 7 states that under the weaker backend, skill effectiveness drops consistently, indicating backend model dominates harness design. See [[wiki/08-token-cost-analysis|Average Token Cost and Runtime]].

### Q12. What is the RQ2 takeaway on model capability versus harness design?

> [!tip]- Answer
> Finding 6 states flagship Detect Score gains of 3.2%–22.8% with limited configuration-dependent precision and award effects plus non-uniform overhead, Codex/GPT-5.5 being strongest by improving accuracy while reducing cost and runtime. Under the unified DeepSeek-V4-Pro backend across three harnesses, skill effects turn negative from −5.9% to −9.4%. With fixed model capability, harnesses vary within about 11% with a consistent downward trend, so model capability rather than harness governs effectiveness. See [[wiki/09-rq2-effectiveness-summary|RQ2 Summary: Audit-Skill Effectiveness]].

### Q13. Why is skill triggering the primary bottleneck?

> [!tip]- Answer
> Only Codex/GPT-5.5 triggers in 40/40 audits with 27 distinct skills and 119 reads, while others range 0/40 to 13/40 with at most 6 distinct skills and 0–31 reads, and at most 27 of 83 skills are ever invoked. The same Codex CLI yields 40/40 for GPT-5.5 versus 0/40 for DeepSeek-V4-Pro, and DeepSeek stays near zero across harnesses, so model capability drives triggering. Universal activation coincides with the only large gains (+22.8% score, +14.8% precision, +43.2% award), supporting Finding 9, with early pre-analysis loading except late OpenCode/GLM-5.1 and single versus chained modes like blockchain-auditor to proxies in the 2024-03-taiko audit. See [[wiki/10-skill-triggering-table|Skill Triggering (Table VII)]].

### Q14. What footprints do skills leave in the 57 activated audits?

> [!tip]- Answer
> Comparing 57 skill-activated audits to paired without-skill runs, Codex/GPT-5.5 shows a comprehensive footprint with K1 checklists and K2 incident reasoning, expanded Slither, Aderyn, and Semgrep use, and staged severity-bucketed scaffolds such as .vigilo reaching 100/120 (+28.2%). Antigravity/Gemini-3.5-Flash shows a partial tool-concentrated footprint with only Slither and Aderyn increases, while both OpenCode setups show no consistent footprint. Finding 10 states invocation preserves the six-stage backbone of reading, exploration, README inspection, code analysis, grep/testing, and reporting while varying activation position and single-versus-chained usage. See [[wiki/11-checklist-ablation|Checklist Ablation (K1/R1) and Skill Activation Footprints]].

### Q15. Should audit teams invest in building larger skill libraries or in ensuring capable models actually trigger skills?

> [!tip]- Answer
> Teams should prioritize capable backends and reliable triggering over library size, since the conclusion finds skills lightweight yet heterogeneous with benefits depending mainly on model capability and triggering as the key bottleneck. When invoked, skills preserve the core workflow, and robustness repeats show stable Codex/GPT-5.5 gains, but weak-model and sparse-trigger setups gain little or lose accuracy. The best return comes from pairing a strong model like GPT-5.5 with trigger-aware deployment and footprint monitoring rather than accumulating uninvoked skills. See [[wiki/12-behavioral-impact-conclusion|Behavioral Impact and Conclusion]].
