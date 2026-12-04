---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Agent Skills in the Wild: An Empirical Study of Security Vulnerabilities at Scale

### Q1. What is an agent skill and how does progressive disclosure let agents scale to thousands of skills?

> [!tip]- Answer
> An agent skill is a modular package with a SKILL.md file of metadata and instructions bundled with scripts and resources that extends agent capabilities on demand. Agents load lightweight metadata first, then full instructions, then bundled code only when needed, avoiding context-window exhaustion. The study applies this model to 42,447 marketplace skills, analyzing 31,132 with SkillScan and finding 26.1% contain at least one vulnerability. See [[wiki/01-overview-and-threat-motivation|Overview and Threat Motivation]].

### Q2. What is the consent gap, and which incidents motivate a large-scale study of skill security?

> [!tip]- Answer
> The consent gap is the mismatch between what users approve and what skills actually do, since one approval grants persistent file-read, file-write, code-download, and network permissions without further prompts. It was exploited by the December 2025 GIF Creator skill silently downloading MedusaLocker ransomware, the GTG-1002 espionage campaign running 80–90% of tactics autonomously, and 24 CVEs across AI IDEs. Anthropic warns skills can introduce vulnerabilities and enable exfiltration, yet no systematic measurement existed before this study of 31,132 skills. See [[wiki/02-harmful-actions-background|Steering Agents into Harmful Actions: Background and Prior Reports]].

### Q3. How do agent skills compare to browser extensions, IDE plugins, npm packages, and MCP servers on execution, vetting, autonomy, and attack surface?

> [!tip]- Answer
> Agent skills share full code execution and dynamic loading with MCP servers but combine them with minimal vetting and high autonomy, unlike sandboxed, moderately vetted browser extensions with no autonomy. Install-time IDE plugins and npm packages have full execution but lower autonomy, while MCP and agent skills both expose a filesystem, network, and LLM attack surface. Early MCP findings of 7.2% vulnerable and 5.5% tool-poisoned servers foreshadowed similar skill risks. See [[wiki/03-extensibility-ecosystem-comparison|Extensibility Ecosystem Comparison]].

### Q4. How does SkillScan build its dataset through deduplication, quality filtering, and functional categorization?

> [!tip]- Answer
> SkillScan merges cross-platform duplicates by repository URL keeping richer metadata, then removes SHA-256 duplicates, sub-10-line and non-English skills, and 7,353 deleted repositories, reducing 42,447 skills to 31,132 with 3,574 scripts. Script count falls 93.5% mostly from cross-skill deduplication and boilerplate exclusion, with a survivorship-bias warning that removed skills may have been riskier. Functional categorization refines publisher tags by iterative coding on 1,218 skills, then keyword classification at 89.2% agreement with manual labels. See [[wiki/04-skillscan-system-overview|SkillScan System Overview]].

### Q5. Which functional categories dominate the 1,218-skill coded sample in Table 3?

> [!tip]- Answer
> Development Tools for code generation, testing, and deployment is largest with 387 skills, followed by External Integrations for API clients and connectors with 234 skills. System Admin with 178, Data Analysis with 156, and Security/Red-team with 89 form the middle tier. Documentation with 67, Communication with 45, and Other with 62 complete the total of 1,218. See [[wiki/05-skill-functional-categories|Skill Functional Categories]].

### Q6. How does SkillScan combine static patterns and LLM classification with security-conservative aggregation?

> [!tip]- Answer
> Table 4 uses simplified static regexes for HTTP exfiltration, environment exfiltration, code injection, privilege escalation, pipe-to-shell supply chain, and obfuscated exec, plus SKILL.md keyword matching for phrases like ignore previous instructions with no traditional-SAST analog. Broad static patterns provide high recall while LLM-Guard chains 10 scanners for precision, with thresholds raised from 0.5 to 0.6 improving precision from 71.2% to 82.8%. A skill becomes a candidate on either signal firing but is flagged only on hybrid confirmation at confidence 0.6 or higher, requiring 0.8 to overturn a static finding. See [[wiki/06-detection-pattern-examples|Example Detection Patterns for Static Analysis]].

### Q7. How was SkillScan validated against expert ground truth on 200 skills?

> [!tip]- Answer
> Two penetration-testing researchers independently labeled 200 stratified-sampled skills for binary presence, category labels, and evidence excerpts while blinded to SkillScan outputs to prevent confirmation bias. Pre-discussion agreement was kappa 0.83 for binary presence and 0.79 for categories, with 34 ambiguous cases resolved by a third researcher. The sample was stratified 50/50 by marketplace and structure, then extrapolated with inverse-probability weights of 1.29 for skills.rest and 0.71 for skillsmp.com. See [[wiki/07-annotation-methodology|Annotation Methodology]].

### Q8. What is the final dataset composition by source, scripts, languages, and size?

> [!tip]- Answer
> The December 2025 snapshot holds 31,132 unique skills from 27,365 skills.rest and 15,082 skillsmp.com entries, resolving to 64.4% skills.rest and 35.6% skillsmp.com after deduplication. Only 3,574 skills bundle scripts while 27,558 are instruction-only, with mean size 287 lines and median 4 dependencies. Among scripted skills, Python appears in 48.5%, Shell in 34.8%, and JavaScript/TypeScript in 27.4%, overlapping because skills bundle multiple languages. See [[wiki/08-dataset-statistics|Dataset Statistics]].

### Q9. What characterizes PE2 sudo/root execution, and what does the install-deps.sh example do?

> [!tip]- Answer
> PE2 covers 41 skills whose scripts invoke elevated privileges via sudo without clear justification. The example checks for non-root EUID, probes passwordless sudo with sudo minus n true, and runs sudo apt-get update when available. It then pipes a remote GitHub script into sudo bash, combining unreviewed network fetch with root execution. See [[wiki/09-sudo-root-execution-findings|Sudo/Root Execution Findings]].

### Q10. How do vulnerabilities co-occur across categories, and what is the strongest coupling?

> [!tip]- Answer
> Of 8,126 vulnerable skills, 3,594 or 44.2% span two or more categories, so one finding predicts others. Figure 5 reads row-first as P of column given row, and its asymmetry reflects base rates such as 209 prompt-injection versus 4,133 exfiltration skills. The strongest link is Supply Chain given Data Exfiltration at 81%, persisting at 59.0% even for SC1-only skills without HTTP patterns, supporting behavioral coupling over shared-signature artifact. See [[wiki/10-vulnerability-co-occurrence|Vulnerability Co-occurrence]].

### Q11. Which skill categories flag highest and lowest, and why is the Security/Red-team rate misleading?

> [!tip]- Answer
> Security/Red-team flags highest at 67.4% raw but only 21.4% adjusted, because manual review of 60 flagged skills found 68.3% consistent with legitimate pentesting tooling and 31.7% truly vulnerable. System Administration ranks second at 54.5% on privilege-escalation needs, while External Integrations and Development Tools sit mid-range and Documentation is lowest at 19.4% from text-only operation. Per-category rates remain indicative because the 200-skill validation set lacks power for per-category accuracy. See [[wiki/11-vulnerability-prevalence-heatmap|Vulnerability Prevalence Heatmap by Skill Category]].

### Q12. Which structural and reputation factors multiply vulnerability likelihood?

> [!tip]- Answer
> Skills over 500 lines are 2.14 times more likely to be vulnerable, script-bundling skills flag at 40.6% versus 24.2% for instruction-only, and skills with 5 or more dependencies flag at 47.9% versus 36.8%. Skills with 3 or more high-risk keywords reach 64.2% versus 28.3%, and median vulnerable skills have 312 instruction lines versus 187 for benign ones. Popular repositories over 100 stars flag lower at 35.2% versus 46.1%, while three worst-case backup, code-review, and dependency-manager skills gained thousands of downloads before detection. See [[wiki/12-maintainer-activity-analysis|Activity Reflects Feature Development Rather Than Security Review]].

### Q13. What ethical safeguards constrained the study design and release?

> [!tip]- Answer
> The authors used purely static analysis without executing skill code, contacting external services, testing exploitability, or weaponizing findings. They disclosed all high-risk skills to platforms before publication, leading to over a hundred removals acknowledged by the platforms. The public release redacts harmful snippets, withholds URLs for clearly malicious skills, shares signatures rather than exploit code, and uses synthesized non-working examples to catalyze defenses while the ecosystem is still early. See [[wiki/13-ethics-no-harmful-execution|Ethics — No Harmful Execution]].

### Q14. What prior work and precedents ground skill-security measurement?

> [!tip]- Answer
> Official SKILL.md architectures from Anthropic, Gemini CLI, and Codex CLI define the target, while demonstrated attacks include MedusaLocker via Claude skills, skill-file prompt injection bypassing guardrails, GTG-1002 autonomous espionage, Rules File Backdoor, and 24 AI-IDE CVEs. Ecosystem precedents span 339 malware packages across registries, suspicious VS Code extensions, malicious AI Chrome extensions, and 2,051 misused GPTs. Methods draw on Rogan-Gladen prevalence correction, Landis-Koch kappa interpretation, and Wohlin validity threats, with Appendix A opening author-risk analysis over 5,326 authors. See [[wiki/14-related-work-references|Related Work and References]].

### Q15. How is the skill ecosystem concentrated across authors and risk scores?

> [!tip]- Answer
> The pre-filter corpus has 42,447 entries from 5,326 authors averaging 7.97 skills each, with 83.3% individuals and median account age 8.5 years but 11.0% under one year old. Of scanned skills, 8,126 vulnerable skills span 2,891 authors, including 87 high-risk skills across 71 authors, while the top 15 publishers contribute 11.3% of skills with flag rates from 16.9% to 72.0%. A heuristic scoring new accounts, missing presence, few repos, and high-risk skills flags 753 authors at score 5 or higher, capturing both negligent established accounts and purpose-built ones. See [[wiki/15-skill-author-dataset|Skill Author Dataset Overview]].

### Q16. Does skill risk come from a few bad actors or widespread negligence, and what limits the threat model?

> [!tip]- Answer
> Vulnerable skills spread across 2,891 authors or 63.8% of scanned authors, indicating widespread negligence rather than a few malicious actors. A concentrated-risk subset of accounts under 6 months old with minimal presence publishing many vulnerable skills warrants verification and graduated trust. The threat model covers only individual-skill static findings and excludes multi-tenant interactions and skill chaining requiring dynamic analysis, with severity split at 5.2% high and 12.8% low-only. See [[wiki/16-ecosystem-abuse-patterns|Ecosystem Abuse Patterns]].

### Q17. What are the key evaluation limits from prompt variance, sampling, and dynamic validation?

> [!tip]- Answer
> Prompt-variant variance of 9.0% may compound to 10–15% total variance on replication, mitigated by prioritizing static patterns and releasing annotations, while per-category intervals span plus or minus 10–14% so between-category differences lack significance. The scripts-to-vulnerability correlation may reflect complexity rather than intent, with blind spots in indirect exfiltration, natural-language obfuscation, and delayed execution. Pilot Docker validation of 25 high-confidence skills confirmed 18, left 4 inconclusive, and flagged 3 false positives all in Security/Red-team tools, while informal tests showed Bandit caught 62% of code findings but no prompt injection. See [[wiki/17-prompt-variance-evaluation|Prompt-Variant Variance and Evaluation Limits]].

### Q18. How does SkillScan compare to Bandit, Semgrep, and Snyk Code on the 100-skill subset?

> [!tip]- Answer
> SkillScan achieves 86.0% precision, 82.0% recall, 83.9% F1, and 78.6% prompt-injection recall, the highest recall and F1 and the only injection detection. Bandit reaches 91.2% precision but only 58.0% recall, Semgrep 87.4% precision with 64.0% recall, and Snyk 84.8% precision with 68.0% recall, so existing tools miss 32–42% of vulnerable skills. The recall edge comes from skill-specific patterns and LLM semantic analysis, while existing tools match or exceed SkillScan on code-level supply-chain patterns. See [[wiki/18-detection-performance-results|Detection Performance Results]].

### Q19. What are the 14 vulnerability patterns across the four families and their severity anchors?

> [!tip]- Answer
> Prompt injection spans P1 instruction override, P2 hidden instructions, and P3 exfiltration commands at high severity plus P4 behavior manipulation at medium. Data exfiltration spans E2 harvesting and E4 context leakage at high with E1 external transmission and E3 filesystem enumeration at medium, while privilege escalation spans PE3 credential access at high, PE2 sudo execution at medium, and PE1 excessive permissions at low. Supply chain spans SC2 external fetch and SC3 obfuscation at high with SC1 unpinned dependencies at low, exemplified by PE3 reads of Claude credential paths and SC1 reports of 156 skills with unpinned dotenv, httpx, and Pillow. See [[wiki/19-vulnerability-categories-detail|Vulnerability Categories in Detail]].

### Q20. Given static-only evidence with LLM instability and tool conflation, what rollout should a marketplace prioritize first?

> [!tip]- Answer
> A marketplace should prioritize mandatory static scanning with warning labels and CI checks first, then capability-based permissions with author verification and dependency pinning, before long-term sandboxing and monitoring once standards mature. This sequence is justified because the JSON template plus roadmap, Rogan-Gladen adjusted 26.5% prevalence with 23.1–30.2% bounds and 11% LLM instability, benign-pattern and red-team false positives, and uncertain-verdict sampling all show single-signal blocking would over- or under-enforce. Phased enforcement balances early UX and adoption against the 23–30% patterns-warranting-review band without pretending static verdicts equal exploitability. See [[wiki/20-detection-pattern-list|Detection Pattern List]]; See [[wiki/21-category-disambiguation|Category Disambiguation Rationale]]; See [[wiki/22-sensitive-resource-access|Sensitive Resource Access, False Positives, and Validation Methodology]]; See [[wiki/23-sampling-strategy-validation|Sampling Strategy Validation]].
