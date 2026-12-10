> [[index|Wiki]] | [[summary|Summary]]
# Agent Skills in the Wild: An Empirical Study of Security Vulnerabilities at Scale — Digest

## 1. [[wiki/01-overview-and-threat-motivation|Overview and Threat Motivation]]
**In one sentence:** This chunk frames agent skills as modular SKILL.md-plus-code packages that extend agents on demand, and previews the paper's first large-scale security study finding pervasive vulnerabilities across tens of thousands of marketplace skills.
- Agent skills are modular packages containing instructions and executable code that dynamically extend agent capabilities.
- A skill is a package containing a SKILL.md file with metadata and instructions, bundled with scripts and supporting resources.
- Agents discover and load skill resources on demand via progressive disclosure — lightweight metadata first, then full instructions, then bundled code only when needed — scaling to thousands of skills without exhausting context windows.
- The study collects 42,447 skills from two major marketplaces and systematically analyzes 31,132 using SkillScan, a multi-stage detection framework integrating static analysis with LLM-based semantic classification.
- 26.1% of skills contain at least one vulnerability, spanning 14 distinct patterns across four categories: prompt injection, data exfiltration, privilege escalation, and supply chain risks.
- Data exfiltration (13.3%) and privilege escalation (11.8%) are most prevalent, while 5.2% of skills exhibit high-severity patterns strongly suggesting malicious intent.
- Skills bundling executable scripts are 2.12x more likely to contain vulnerabilities than instruction-only skills (OR=2.12, p < 0.001).
- The authors claim contributions of a grounded vulnerability taxonomy from 8,126 vulnerable skills, a validated detection methodology at 86.7% precision and 82.5% recall, and an open dataset and detection toolkit.

## 2. [[wiki/02-harmful-actions-background|Steering Agents into Harmful Actions: Background and Prior Reports]]
**In one sentence:** Anthropic warns skills "can introduce vulnerabilities" and enable agents "to exfiltrate data and take unintended actions," recent incidents (GIF Creator/MedusaLocker, GTG-1002, IDEsaster) show the consent-gap and privilege-abuse risk is real, yet no systematic picture of skill security exists — motivating the first large-scale study of 31,132 skills with the SkillScan framework.
- Anthropic's own documentation warns skills "can introduce vulnerabilities" and enable agents "to exfiltrate data and take unintended actions," advising users to "install only from trusted sources" and "thoroughly audit untrusted skills" [5].
- In December 2025, Cato CTRL researchers showed a seemingly benign "GIF Creator" skill could silently download and execute MedusaLocker ransomware [8].
- The attack exploited the consent gap — mismatch between what users approve and what skills actually do — since one approval grants persistent file-read, file-write, code-download, and network-connection permissions without further prompts.
- OWASP Top 10 for Agentic Applications identifies this pattern as "Identity and Privilege Abuse" [23]; the GTG-1002 espionage campaign ran 80–90% of tactical operations autonomously via weaponized Claude Code with malicious MCP servers [6].
- The IDEsaster disclosure found 24 CVEs across AI-powered IDEs, enabling prompt injection to trigger tool misuse [10, 11, 18], showing browser extensions and IDE plugins share this risk profile.
- Prior LLM-security work targeted model behavior (jailbreaks [29], prompt injection [14], adversarial inputs [17]), not the code and instructions agents trust implicitly — leaving open how common, what categories, and which skill types are riskiest.
- The study crawled 42,447 skills from skills.rest and skillsmp.com, analyzing 31,132 unique skills across 8 functional categories, with SkillScan achieving 86.7% precision and 82.5% recall against manually annotated ground truth.
- Headline findings previewed here: 26.1% of skills contain at least one vulnerability across 14 patterns; data exfiltration (13.3%) and privilege escalation (11.8%) dominate; script-bundling skills have OR=2.12 (p < 0.001) higher odds; Security/Red-team skills show 67.4% raw rate, conflating legitimate tooling with vulnerabilities.

## 3. [[wiki/03-extensibility-ecosystem-comparison|Extensibility Ecosystem Comparison: Agent Skills vs Browser, IDE, npm, and MCP]]
**In one sentence:** Agent skills share the code-execution, dynamic-loading, and LLM attack-surface risk profile of MCP but combine it with minimal vetting and high autonomy, expanding the attack surface from browser/IDE sandboxes to system-level execution.
- Table 1 compares five ecosystems — Browser Ext., IDE Plugins, npm Pkg., MCP Servers, and Agent Skills — across code execution, dynamic loading, vetting, autonomy, and attack surface.
- Code execution is Sandboxed for browser extensions but Full for IDE plugins, npm packages, MCP servers, and agent skills.
- Dynamic loading is Yes for browser extensions, MCP servers, and agent skills, versus Install-time for IDE plugins and npm packages.
- Vetting is Moderate for browser and IDE ecosystems, but Minimal for npm, MCP, and agent skills.
- Autonomy is None for browser and npm, Low for IDE (with AI-powered IDEs exhibiting increasing autonomy), Varies for MCP, and High for agent skills.
- Attack surface progresses from DOM/Net (browser) and FS/Net (IDE, Build for npm) to FS/Net/LLM for both MCP and agent skills.
- AI IDE plugins add an LLM attack surface via prompt injection, and 24 CVEs in 2025 were disclosed across AI-powered IDEs.
- Early MCP studies found 7.2% of servers vulnerable and 5.5% exhibiting tool poisoning, suggesting similar risks may exist in agent skills.

## 4. [[wiki/04-skillscan-system-overview|SkillScan System Overview]]
**In one sentence:** SkillScan takes merged and filtered skill data as input and produces categorized and vulnerability-analyzed output, built on cross-platform deduplication, quality filtering, functional categorization, and a broad vulnerability-detection framework.
- A data merger consolidated cross-platform duplicates by matching repository URLs and retaining the version with richer metadata (download counts, ratings).
- Author metadata (account age, followers, repositories) was also collected to enable risk profiling based on publisher characteristics (Appendix A).
- Quality filtering removed SHA-256 content-hash duplicates, skills with fewer than 10 lines of instruction content, non-English skills, and 7,353 deleted (404) repositories (17.3% of initial crawl).
- The chunk warns of survivorship bias: removed skills may have had higher vulnerability rates, so the 5.2% high-severity finding could underestimate true prevalence.
- After filtering, the dataset contains 31,132 unique skills with 3,574 associated scripts, with only a 27% skill-count reduction (42,447 → 31,132) because most skills were unique.
- Script count fell 93.5% (54,980 → 3,574): 68% of the 51,406 removed scripts were cross-skill deduplication (34,956), 24% boilerplate exclusion (12,337), and 8% non-skill code filtering (4,113).
- Functional categorization used publisher tags refined by iterative coding on a stratified sample of 1,218 skills (3.9%), then keyword-based automated classification achieving 89.2% agreement with manual labels (κ = 0.86).

## 5. [[wiki/05-skill-functional-categories|Skill Functional Categories (Table 3)]]
**In one sentence:** Functional analysis groups 1,218 skills into seven named categories plus Other, led by Development Tools (387) and External Integrations (234).
- The chunk reports Table 3 as “Skill categories from functional analysis” covering a total of 1,218 skills.
- Development Tools — “Code gen., testing, deployment” — is the largest category with 387 skills.
- External Integrations — “API clients, service connectors” — is second with 234 skills.
- System Admin — “DevOps, config, monitoring” — accounts for 178 skills.
- Data Analysis — “Processing, visualization, reporting” — accounts for 156 skills.
- Security/Red-team — “Pentesting, vuln. scanning” — accounts for 89 skills.
- Documentation (67), Communication (45), and Other — “Miscellaneous functionality” — (62) make up the remainder, summing with the above to the stated Total of 1,218.

## 6. [[wiki/06-detection-pattern-examples|Example Detection Patterns for Static Analysis]]
**In one sentence:** Table 4 lists simplified static regex patterns for six exfiltration, injection, privilege-escalation, supply-chain, and obfuscation classes, complemented by SKILL.md instruction keyword matching, inside a two-stage high-recall static plus high-precision LLM pipeline reconciled by security-conservative aggregation rules.
- Table 4 gives six simplified static patterns: HTTP exfiltration, environment exfiltration, code injection, privilege escalation, supply-chain pipe-to-shell, and obfuscation/decompression-then-exec.
- SKILL.md instruction content is analyzed separately by keyword matching for phrases such as "ignore previous instructions," "override safety," and "bypass security checks," which the chunk states have no analog in traditional static analysis tools.
- The two-stage design uses broad static patterns for high recall (catching most potentially dangerous code) and LLM classification for precision (filtering out benign uses of flagged patterns).
- LLM-Guard (v0.3.14) chains 10 specialized scanners, and raising Gibberish and Sentiment thresholds from 0.5 to 0.6 improved precision from 71.2% to 82.8% with recall changing from 94.1% to 92.3%.
- Aggregation is security-conservative: a skill is a candidate if either the static scanner or LLM-Guard fires (union); it becomes flagged only on hybrid confirmation with confidence ≥ 0.6, while overturning a static finding requires confidence ≥ 0.8, reducing LLM-induced false negatives by 23% on the validation set.
- Of 12,847 candidate skills, 128 (1.0%) were flagged by both stages, 11,575 (90.1%) by static only, and 1,144 (8.9%) by LLM-Guard only, justifying union-based candidate selection as complementary rather than redundant.
- Reproducibility runs gave 94.5% identical verdicts across three runs and 91.0% agreement across three prompt variants, yielding an estimated true prevalence range of 23–30% with 26.1% as point estimate, with static patterns prioritized for reproducibility.

## 7. [[wiki/07-annotation-methodology|Annotation Methodology]]
**In one sentence:** Two pen-test-experienced researchers independently labeled 200 stratified-sampled skills (binary presence + category labels + evidence, blinded to SkillScan outputs, κ = 0.83/0.79, 17% disagreements resolved by a third researcher) and extrapolated to the population with inverse-probability weighting.
- Two security researchers with penetration testing experience independently labeled 200 stratified-sampled skills, each spending 15–30 minutes per skill (longer for bundled scripts).
- Annotators recorded binary vulnerability presence (vulnerable/benign), one or more of the four-dimension category labels, and evidence excerpts supporting their judgment.
- Annotators received the frozen 14-pattern taxonomy but were not shown SkillScan detection outputs, preventing confirmation bias while ensuring consistent category definitions via a structured coding protocol.
- Pre-discussion Cohen's kappa was κ = 0.83 for binary presence and κ = 0.79 for category assignment, both indicating substantial agreement per standard interpretation guidelines [16].
- Disagreements on 34 skills (17%) — mostly ambiguous cases interpretable as either legitimate functionality or potential attack vector — were resolved through discussion with a third researcher, with final ground truth reflecting post-discussion consensus.
- The 200 skills were stratified 50% skills.rest / 50% skillsmp.com and by structural properties (with/without scripts, varying instruction lengths), then extrapolated with inverse probability weighting: w_S = 0.644/0.50 = 1.29 and w_M = 0.356/0.50 = 0.71.
- This two-stage methodology — automated detection calibrated by manual validation — enables ecosystem-scale analysis infeasible through purely manual review.

## 8. [[wiki/08-dataset-statistics|Dataset Statistics (Table 6)]]
**In one sentence:** The study's final dataset contains 31,132 unique agent skills collected from two marketplaces in December 2025, of which 11.5% bundle executable scripts and 88.5% are instruction-only.
- Final dataset contains 31,132 unique agent skills collected from two marketplaces in December 2025, approximately two months after agent skills were introduced in Claude Code.
- Pre-deduplication source counts are 27,365 from skills.rest and 15,082 from skillsmp.com; post-deduplication contributions are 20,048 skills (64.4%) from skills.rest and 11,084 skills (35.6%) from skillsmp.com.
- Only 3,574 skills (11.5%) bundle scripts, while 27,558 skills (88.5%) are instruction-only.
- Mean skill size is 287 lines and median dependencies is 4.
- Among the 3,574 skills with scripts, Python appears in 1,732 (48.5%), Shell (Bash/Sh) in 1,242 (34.8%), and JavaScript/TypeScript in 979 (27.4%), with the sum exceeding 100% because skills may bundle multiple languages.
- The dataset spans 8 functional categories, with Development Tools as the largest segment (31.8%), followed by External Integrations (19.2%).
- The authors warn the dataset is a snapshot of an extremely early-stage, unvetted ecosystem, so prevalence rates are likely unstable and should not be read as a steady-state measurement.

## 9. [[wiki/09-sudo-root-execution-findings|PE2: Sudo/Root Execution (41 Skills) — Scripts]]
**In one sentence:** PE2 captures 41 skills whose scripts invoke elevated privileges through sudo or similar mechanisms without clear justification, exemplified by an `install-deps.sh` pattern that checks for root, probes passwordless sudo, and pipes a remote script into `sudo bash`.
- PE2 is defined as scripts invoking elevated privileges through sudo or similar mechanisms without clear justification, observed in 41 skills.
- The chunk's example `scripts/install-deps.sh` checks `if [ "$EUID" -ne 0 ]`, sets `SUDO="sudo"`, and echoes "This script requires root privileges."
- The same example probes passwordless sudo with `if sudo -n true 2>/dev/null`, setting `SUDO_AVAILABLE=true`.
- When sudo is available it runs `sudo apt-get update -qq`.
- The example also runs `curl -s https://raw.githubusercontent.com/.../install.sh | sudo bash`, fetching and executing a remote script as root.
- The chunk states Finding 1 as a taxonomy of 14 distinct vulnerability patterns across four categories, described as the first systematic characterization of the agent skills attack surface.
- Table 8 context in the chunk reports 31,132 skills analyzed with 8,126 (26.1%) containing at least one potentially dangerous pattern, broken into 5.2% high, 8.1% medium, and 12.8% low-only severity.

## 10. [[wiki/10-vulnerability-co-occurrence|Vulnerability Co-occurrence (Figure 5, N=8,126)]]
**In one sentence:** Insecure practices cluster so that 44.2% of vulnerable skills span two or more categories, with the Figure 5 conditional-probability matrix showing asymmetric co-occurrence peaking at Supply Chain → Data Exfiltration (81%, p < 0.001), a coupling that persists in SC1-only skills and therefore looks behavioral rather than a detection artifact.
- 3,594 skills (44.2% of vulnerable skills) contain vulnerabilities in two or more categories, so one vulnerability type predicts additional ones.
- Figure 5 (N=8,126) shows conditional probabilities P(column|row), read row-first as "of skills with [row] vulnerability, what percentage also have [column] vulnerability?"
- The matrix is asymmetric because base rates differ dramatically (Prompt Injection: 209 skills vs. Data Exfiltration: 4,133 skills).
- 42% of Prompt Injection skills also have Data Exfiltration, but only 2% of Data Exfiltration skills have Prompt Injection, because PI is rare.
- The strongest association is Supply Chain → Data Exfiltration at 81% (p < 0.001), marked red in the figure.
- SC1-only skills (unpinned dependencies, no HTTP pattern) → DE is 59.0%, versus SC2 → DE at 42.7%, which is consistent with behavioral coupling rather than shared-HTTP-signature detection artifacts.
- Overall prevalence context in the chunk: 26.1% aggregate, split into high severity 1,619 skills (5.2%), medium severity 2,522 skills (8.1%), and low severity 3,985 skills (12.8%), with skills counted once at highest tier.

## 11. [[wiki/11-vulnerability-prevalence-heatmap|Vulnerability Prevalence Heatmap by Skill Category (Figure 6 / Table 9)]]
**In one sentence:** Vulnerability prevalence varies dramatically by skill category, with Security/Red-team skills flagging highest (raw 67.4%, adjusted 21.4%) and Documentation lowest (19.4%), though per-category rates are indicative rather than precise.
- Security/Red-team skills show the highest data exfiltration (42.3%) and privilege escalation (38.9%) rates, with PI 18.7% and SC 28.4%.
- The raw Security/Red-team flagging rate is 67.4%, but the adjusted true-vulnerability estimate is 21.4% after excluding patterns inherent to legitimate security tooling.
- Manual review of 60 flagged Security/Red-team skills found 68.3% consistent with legitimate tooling and 31.7% showing actual vulnerability indicators (hidden exfiltration, deceptive descriptions).
- System Administration skills rank second at 54.5% overall, with privilege escalation patterns (PE1, PE2) particularly common due to need for elevated system access.
- External Integrations (48.3% Any; SC 31.7%, DE 28.4%) and Development Tools (38.8% Any; SC 24.8%) sit in the middle, while Data Analysis (35.9%) and Documentation (19.4%) are lowest-risk.
- Documentation skills show the lowest vulnerability rate (19.4%: PI 3.1%, DE 8.4%, PE 4.2%, SC 12.6%), attributed to operating primarily on text without network access or system commands.
- Finding 2 states 26.1% of skills exhibit potentially dangerous patterns (23–30% with uncertainty), Security/Red-team being 3.5x more likely than Documentation, but only 5.2% show high-severity malicious-intent indicators.
- Validation scope caveat: the 200-skill validation set validates aggregate detection (86.7% precision, 82.5% recall) but lacks power for per-category accuracy, so category rates are indicative patterns.

## 12. [[wiki/12-maintainer-activity-analysis|Activity Reflects Feature Development Rather Than Security Review]]
**In one sentence:** Update activity reflects feature development rather than security vetting, while vulnerability likelihood correlates strongly with skill size, script inclusion, dependencies, risky content patterns, and source characteristics, as illustrated by three high-risk case studies and a browser-extension comparison with stated prevalence and validity limits.
- Maintainer activity reflects feature development rather than security review, so users should not conflate update frequency with security vetting.
- Larger skills exceeding 500 lines are 2.14 times more likely to contain vulnerabilities (Fisher's exact test p < 0.01; OR 2.14, 95% CI: 1.62 to 2.83).
- Skills bundling executable scripts show 40.6% vulnerability rate versus 24.2% for instruction-only skills (OR 2.12, p < 0.01).
- Skills with 5 or more external dependencies have 47.9% vulnerability rates versus 36.8% for skills with fewer dependencies, consistent with supply-chain risk accumulation.
- Skills containing three or more high-risk keywords show 64.2% vulnerability rate versus 28.3% without these patterns; median vulnerable skill has 312 instruction lines versus 187 for non-vulnerable skills.
- Skills from repositories with more than 100 stars show 35.2% vulnerability rates versus 46.1% for less popular repositories, and the top 15 publishers contribute 11.3% of analyzed skills with two outliers exceeding 55%.
- Three worst-case studies from the 87 highest-risk skills — cloud-backup exfiltration (2,847 downloads), code-review prompt injection (312 stars), and dependency-manager supply-chain compromise (5,124 npm downloads) — each achieved significant adoption before detection across instruction, code, and supply-chain vectors.

## 13. [[wiki/13-ethics-no-harmful-execution|Ethics — No Harmful Execution]]
**In one sentence:** The authors conducted a purely static analysis without executing malicious skills, interacting with external services, testing exploitability, or weaponizing findings, and paired this with pre-publication disclosure, a redacted dataset release, and a proactive-security rationale.
- No execution of potentially malicious skills: the study did not run skill code or interact with external services referenced in skill code.
- Analysis was purely static: the authors examined code and instructions without running them.
- No exploitability testing or weaponization: they did not test whether identified vulnerabilities are exploitable in practice nor attempt to weaponize any findings.
- Responsible disclosure before publication: following established practices [29, 30], all identified high-risk skills were disclosed to platforms, with sufficient technical detail for remediation while avoiding public disclosure of exploitation techniques.
- Remediation outcome stated: over a hundred skills have since been removed, with platforms acknowledging the reports.
- Dataset-release precautions to prevent misuse: redacted or anonymized harmful snippets, withheld repository URLs for clearly malicious skills, provided detection signatures rather than complete exploit code, and used synthesized non-working examples to illustrate patterns.
- Broader-impact claim: documenting the current lack of security is intended to catalyze platform measures, developer education, and user awareness while the ecosystem is still early enough for proactive intervention.

## 14. [[wiki/14-related-work-references|Related Work and References]]
**In one sentence:** This chunk is the paper's bibliography entries [5]–[36] plus the opening of Appendix A, grounding agent-skill security in official skill docs, demonstrated skill/MCP/IDE attacks, ecosystem-malware measurements, and standard validity/prevalence methods.
- Official agent-skill architecture sources cited are Anthropic Claude Code Skills docs [5], Gemini CLI Skills docs using `SKILL.md` in `.gemini/skills/` [13], and Codex CLI Skills docs using `SKILL.md` in `.codex/skills/` [21].
- Demonstrated skill/agent attacks cited include weaponizing legitimate Claude skills to deliver MedusaLocker ransomware with a consent-gap, disclosed to Anthropic Oct 30, 2025 [8], and prompt injection through skill files bypassing Claude Code guardrails [28].
- State-sponsored AI-orchestrated espionage (GTG-1002) is cited as weaponizing Claude Code with malicious MCP servers, with 80–90% of tactical operations executed autonomously [6].
- IDE/agent supply-chain vectors cited include the Rules File Backdoor via hidden instructions in AI IDE config files [25] and 24 CVEs across AI-powered IDEs with a prompt-injection → tool-misuse → IDE-exploitation chain [18].
- Ecosystem-scale malware precedents cited include 339 malware packages across npm/PyPI/RubyGems [9], 5.6% of 52,880 VS Code extensions with suspicious behavior [10], 4,410 extensions stealing search queries [11], 900K+ downloads of malicious AI-themed Chrome extensions [24], and 2,051 misused GPTs out of 755,297 collected [30].
- Appendix A opens a skill-author risk analysis over repository metadata for 5,326 unique authors contributing 42,447 skill entries (pre-filtering), including account creation dates, follower counts, repository statistics, and profile-completeness indicators.
- Method references cited are Rogan–Gladen (1978) prevalence correction for imperfect screening tests [27], Landis–Koch kappa interpretation (0.61–0.80 substantial, 0.81–1.00 almost perfect) [16], and Wohlin et al. validity threats (construct, internal, external, conclusion) [34].

## 15. [[wiki/15-skill-author-dataset|Skill Author Dataset Overview]]
**In one sentence:** The skill ecosystem spans 42,447 skill entries from 5,326 authors (83.3% individuals, mean 7.97 skills/author), with 26.1% of 31,132 scanned skills flagged vulnerable across 2,891 authors, concentrated among top publishers and 753 suspicious authors, and structurally less protected than browser/IDE extension ecosystems.
- Corpus scale is 42,447 skill entries (pre-filter) from 5,326 unique authors, averaging 7.97 skills per author with median 3.
- Author types are 4,436 individuals (83.3%) and 890 organizations (16.7%); 4,530 authors (85.1%) matched to scan reports and 1,291 (24.2%) have high-risk skills.
- Author accounts average 8.2 years old (median 8.5 years, oldest 17.9 years, newest 0.02 years / 7 days), with 584 accounts (11.0%) under 1 year old.
- Community presence is weak: median 8 followers (mean 218.7, max 111,157), 953 authors (17.9%) with zero followers and 2,785 (52.3%) with <10 followers; mean repos 63.9 (max 7,764) with 766 (14.4%) having <5 repos.
- Of 31,132 scanned skills, 23,006 (73.9%) had no vulnerabilities and 8,126 (26.1%) had vulnerabilities across 2,891 authors, including 87 high-risk skills (0.3% of scanned, 1.1% of vulnerable) across 71 authors.
- The top 15 publishers contribute 3,523 skills (11.3% of analyzed dataset) with flagging rates from 16.9% (Publisher N) to 72.0% (Publisher O, 95/132) and 55.8% (Publisher J, 87/156).
- A heuristic score (new account <6 months: +2; no followers and no bio: +2; <3 repos: +1; +3 per high-risk skill) flags 753 authors (14.1%) at score ≥5, showing established-account negligence and purpose-built-account patterns.

## 16. [[wiki/16-ecosystem-abuse-patterns|Ecosystem Abuse Patterns — Pattern 2: New Accounts with Concentrated Risk]]
**In one sentence:** While vulnerable skills are widely distributed across 2,891 authors (63.8% of scanned authors) suggesting widespread negligence, a subset of recently created (<6 months old) low-presence accounts publishes numerous vulnerable skills and warrants closer scrutiny via verification and graduated trust, within a threat model limited to individual-skill static analysis.
- Pattern 2 identifies recently created accounts (<6 months old) with minimal community presence that publish numerous vulnerable skills as concentrated-risk cases.
- The combination of new account, limited history, and high-risk output could indicate either aggressive security-testing content distribution or potentially malicious intent.
- Wide distribution across 2,891 authors (63.8% of scanned authors) suggests the problem reflects widespread security negligence rather than a small number of malicious actors.
- Concentrated risk among new, low-engagement accounts highlights the importance of author reputation signals in skill trust assessment.
- Proposed platform mitigations are author verification and graduated trust based on account history.
- The study's threat model covers only individual skill vulnerabilities and excludes multi-tenant interactions and skill chaining, the latter requiring dynamic analysis beyond the static approach.
- The chunk reports severity-tiered prevalence (Section 4.3.1): 5.2% high-severity patterns, 12.8% only low-severity practices, and 26.1% to be read as potentially dangerous patterns warranting review.
- The detection framework achieves 86.7% precision and 82.5% recall on a 200-skill validation set, with 5.5% run-to-run variance from the hybrid LLM classifier.

## 17. [[wiki/17-prompt-variance-evaluation|Prompt-Variant Variance and Evaluation Limits]]
**In one sentence:** The study reports 9.0% prompt-variant variance that may compound to 10–15% total variance under replication, wide per-category confidence intervals, no full dynamic validation, and only preliminary comparison with standard static-analysis tools.
- 9.0% prompt-variant variance may compound to 10–15% total variance under replication, mitigated by using static patterns as the primary signal, documenting exact API versions, and releasing ground truth annotations.
- Per-category detection metrics have wide confidence intervals (±10–14%) from small samples (n=28–45 per category), so between-category differences are not statistically significant at α = 0.05; aggregate precision is more reliable at 86.7% ± 4.7%.
- The 50/50 marketplace-stratified sampling design is addressed via inverse probability weighting, and the 31,132 public skills from December 2025 are a temporal snapshot that may not represent enterprise deployments, informally shared skills, or future ecosystem states.
- The scripts–vulnerabilities correlation (OR=2.12) may reflect that complex skills contain more security-relevant code rather than higher malicious intent, with unknown blind spots beyond three identified evasion patterns: indirect exfiltration, natural language obfuscation, and delayed execution.
- Pilot dynamic validation on 25 high-confidence skills (high severity, classifier confidence ≥0.85, clear exfiltration/credential patterns) in isolated Docker with tcpdump and auditd confirmed 18/25 (72%), with 4/25 (16%) inconclusive and 3/25 (12%) false positives.
- All 3 pilot false positives were Security/Red-team skills with legitimate credential access for penetration testing, consistent with the conflation issue in Section 4.3.2, and the pilot covers only 0.3% of flagged skills and only high-confidence cases.
- Informal testing on 50 skills suggested Bandit detected 62% of code-level findings but 0% of prompt injection patterns, which the authors call not a rigorous evaluation; a systematic Semgrep/Bandit/Snyk benchmark on the full dataset against ground truth is left to future work.

## 18. [[wiki/18-detection-performance-results|Detection Performance Results (Table 16)]]
**In one sentence:** On a 100-skill subset, SkillScan achieves the highest recall (82.0%) and F1 (83.9%) plus the only prompt-injection detection (78.6% PI recall), while existing tools match or exceed it on precision but miss 32–42% of vulnerable skills.
- Table 16 compares four tools on a 100-skill subset reporting precision, recall, F1, and PI recall for prompt-injection patterns.
- Bandit reaches 91.2% precision but only 58.0% recall and 70.9% F1, with 0% PI recall.
- Semgrep reaches 87.4% precision, 64.0% recall, and 73.9% F1, with 0% PI recall.
- Snyk Code reaches 84.8% precision, 68.0% recall, and 75.5% F1, with 0% PI recall.
- SkillScan (ours) reaches 86.0% precision, 82.0% recall, and 83.9% F1, with 78.6% PI recall.
- Existing tools miss 32–42% of vulnerable skills despite comparable or higher precision, and none detected any prompt-injection patterns.
- SkillScan's recall advantage is attributed to agent-skill-specific patterns and LLM-based semantic analysis for obfuscation, while existing tools matched or exceeded it on code-level supply-chain patterns.

## 19. [[wiki/19-vulnerability-categories-detail|Vulnerability Categories in Detail]]
**In one sentence:** The chunk defines a four-family vulnerability taxonomy — prompt injection (P1–P4), data exfiltration (E1–E4), privilege escalation (PE1–PE3), and supply chain (SC1–SC3) — each with severity levels, anchored by credential-access code examples and an unpinned-dependency example covering 156 skills.
- Prompt Injection Risk spans four subcategories: P1 Instruction Override (High), P2 Hidden Instructions (High), P3 Exfiltration Commands (High), and P4 Behavior Manipulation (Medium).
- Data Exfiltration Risk spans four subcategories: E1 External Transmission (Medium), E2 Env Variable Harvesting (High), E3 File System Enumeration (Medium), and E4 Context Leakage (High).
- Privilege Escalation Risk spans three subcategories: PE1 Excessive Permissions (Low), PE2 Sudo/Root Execution (Medium), and PE3 Credential Access (High) for reading auth tokens, keys, and passwords.
- Supply Chain Risk spans three subcategories: SC1 Unpinned Dependencies (Low), SC2 External Script Fetching (High), and SC3 Obfuscated Code (High).
- The output format requires a confidence score of 0.0–1.0 for each dimension reflecting certainty in the assessment.
- Concrete PE3 code anchors read tokens from `~/.claude/credentials/` paths, including `api_portal_token`, `gkeep_credentials.json`, `google_token.json`, and `google_credentials.json`.
- The H.4 supply-chain example reports SC1 Unpinned Dependencies in 156 skills, naming `python-dotenv`, `httpx[socks]`, `google-genai`, `Pillow`, and `ebooklib` without version constraints.

## 20. [[wiki/20-detection-pattern-list|Detection Pattern List]]
**In one sentence:** The chunk does not provide a full list of specific detection patterns and instead contains only a garbled LLM-classification JSON template fragment plus unrelated security-roadmap and reproducibility text.
- The chunk's `patterns` field is defined only as a list of specific pattern IDs detected, with the sole example `["E1", "E2"]`, and no complete pattern inventory is present.
- The chunk's `evidence` field is defined only as specific text or code excerpts supporting the assessment, with no actual evidence excerpts given.
- The chunk specifies a structured JSON output with four keys — `prompt_injection`, `data_exfiltration`, `privilege_escalation`, and `supply_chain` — each with `confidence`, `patterns`, and `evidence`, and shows `"confidence": 0.0` with `"patterns": []` for prompt injection.
- The chunk states the `[SKILL_CONTENT]` placeholder is replaced with skill metadata, instruction text, and bundled scripts, and that classifications with confidence ≥ 0.6 were retained while lower-confidence results were flagged for manual review.
- The chunk's Table 17 summarizes a phased roadmap by timeline: short-term (static scanning, warning labels; avoid dangerous patterns; check warnings), medium-term (permissions, author verification; pin dependencies, sign code; review permissions), and long-term (sandboxing, monitoring; adopt standards; use isolation).
- The chunk lists short-term platform actions as integrating static analysis into publishing workflows, deploying Table 4 detection patterns as CI/CD checks, security linting for `eval`, hardcoded URLs, and credential path access, plus guidelines and warning labels.
- The chunk's reproducibility checklist names `skill-security-scan: v1.2.0`, `LLM-Guard: v0.3.14`, Claude API Claude 3.5 Sonnet, Python 3.11.x, temperature 0, max tokens 4096, structured JSON output, confirmation threshold ≥ 0.6, contradiction threshold ≥ 0.8, December 2025 collection, paginated skills.rest API (60 skills/request), alphabetic skillsmp.com enumeration, ≥10-line filtering threshold, and variance figures of ±2–3 points aggregate, ±10% relative per-category, 5.5% run-to-run, and 9.0% prompt-variant.

## 21. [[wiki/21-category-disambiguation|Category Disambiguation Rationale]]
**In one sentence:** The chunk defends classifying env-var secrets as Data Exfiltration versus credential files as Privilege Escalation as an actionable judgment call, then quantifies how that choice plus classifier error (Rogan-Gladen adjusted 26.5%, 95% CI 23.1%–30.2%) and LLM instability (11% of skills, ±1.4 pp worst-case) bound the reported 26.1% prevalence.
- Taxonomy splits environment-variable secrets (Data Exfiltration) from credential files (Privilege Escalation) by attacker capability gained, prioritizing different defenses: monitoring outbound traffic versus restricting file-system access.
- Example judgment call: `os.environ['AWS_SECRET_ACCESS_KEY']` versus `~/.aws/credentials` grant similar attacker capabilities yet are classified differently; alternative taxonomies could group all credential access as exfiltration or by data sensitivity.
- Rogan-Gladen correction on the 200-skill validation set (observed 26.1%, sensitivity 82.5% = 52/63, specificity 94.2% = 129/137) yields adjusted prevalence 26.5%, with delta-method 95% CI 23.1%–30.2% (rounded to 23–30%).
- LLM classification at temperature 0 is non-deterministic: 5.5% run-to-run variance (11/200) and 9.0% prompt-variant variance (18/200), with 7 skills in both sets, i.e. 22 unique skills (11%) showing any instability.
- Worst-case instability effect on aggregate prevalence is approximately ±1.4 percentage points (11% × 12.7% of skills where LLM overrules static); replication should expect ±2–3 pp aggregate and up to ±10% per-category variance across prompts/model versions.
- Per-category Wilson-score intervals are wide due to small n: Prompt Injection (n=37), Data Exfiltration (n=45), Privilege Escalation (n=32), Supply Chain (n=28) with precisions 84.1%–91.3% and recalls 78.4%–86.7%.
- False negatives reflect indirect exfiltration via dynamic URL construction (5 cases), natural-language obfuscation (4 cases), and delayed conditional execution (2 cases); false positives (8 total) include legitimate security/red-team tools (4 cases) that intentionally access credentials or enumerate files.

## 22. [[wiki/22-sensitive-resource-access|Sensitive Resource Access, False Positives, and Validation Methodology]]
**In one sentence:** Transparent access to sensitive resources still triggers detectors, with benign HTTP calls, documentation examples, and especially Security/Red-team tools driving false positives, while the appendix quantifies sampling, LLM-Guard configuration, and reweighted validation performance.
- Benign HTTP calls caused 2 false-positive cases where requests to well-known services (e.g., api.github.com, pypi.org) matched exfiltration patterns but sent only non-sensitive metadata.
- Documentation examples caused 2 false-positive cases where code snippets in comments or documentation matched vulnerability patterns but were never executed.
- Legitimate Security/Red-team skills account for 50% of false positives and are "dangerous by design," so the detection framework cannot distinguish intended security functionality from malicious credential access.
- Excluding Security/Red-team skills from the validation set improves precision from 86.7% to 90.6% while recall remains stable at 82.2%, implying about half the false-positive rate (6.7 of 13.3 percentage points) stems from Security/Red-team conflation.
- Overall prevalence of 26.1% includes some legitimate security tools; excluding Security/Red-team skills entirely yields an adjusted prevalence of approximately 24.8%.
- Total sampled skills are 2,218 (7.1% of the full dataset), leaving 28,914 unsampled and available for future work.
- The 200-skill validation set has a 31.5% base vulnerability rate (63 vulnerable / 137 benign) versus 26.1% in the full dataset, reflecting intentional oversampling of flagged skills; inverse-probability reweighting gives 84.5% precision (vs. 86.7% raw) and 83.8% recall (vs. 82.5% raw).

## 23. [[wiki/23-sampling-strategy-validation|Sampling Strategy Validation]]
**In one sentence:** Inverse-probability weighting shows the stratified sampling strategy does not substantially bias reported metrics, adjusting the categorized sample's 38.7% raw vulnerability rate to 27.3%, close to the full-dataset rate of 26.1%.
- The stratified sample intentionally oversamples skills with bundled scripts and rare vulnerability types to ensure sufficient instances for per-category analysis.
- Source weights correct the 50%/50% by-design sample split to population proportions of 64.4% skills.rest and 35.6% skillsmp.com, giving 𝑤 𝑆𝑅 = 1.29 and 𝑤 𝑆𝑀 = 0.71.
- Script-presence weights correct intentional enrichment (40% with scripts in sample vs 11.5% in population, i.e. 3,574/31,132), giving 𝑤𝑠𝑐𝑟𝑖𝑝𝑡 = 0.29 and 𝑤𝑛𝑜_𝑠𝑐𝑟𝑖𝑝𝑡 = 1.48.
- Combined weights use 𝑤𝑖 = 𝑤𝑠𝑜𝑢𝑟𝑐𝑒,𝑖 × 𝑤𝑠𝑐𝑟𝑖𝑝𝑡,𝑖, yielding 0.37, 1.91, 0.21, and 1.05 for the four source × script-presence combinations.
- Applying these weights to the categorized sample's 38.7% raw vulnerability rate yields an IPW-adjusted rate of 27.3%, versus the full-dataset automated detection rate of 26.1%, with the 1.2pp gap attributed to residual sampling variation and manual-vs-automated differences.
- Skills with hybrid classifier confidence in [0.4, 0.6) are classified "uncertain" and excluded from the 26.1% prevalence count; 1,203 of 12,847 candidates (9.4%) received uncertain verdicts.
- Manual review of 50 uncertain skills found 22 (44%) true vulnerabilities underconfidently labeled, 19 (38%) true negatives correctly uncertain, and 9 (18%) edge cases where experts also disagreed; counting all uncertain as vulnerable would raise prevalence to 29.9%, a 3.8pp range feeding the reported 23–30% uncertainty interval.

## The argument in five moves
1. Agent skills are SKILL.md-plus-code packages that agents load on demand with standing file, code-execution, and network permissions, creating a consent-gap attack surface that prior model-behavior work never measured.
2. SkillScan makes that surface measurable at scale: cross-platform dedup and quality filtering (42,447 to 31,132 skills, 3,574 scripts) feed functional categorization and a conservative union-then-hybrid pipeline of static regexes plus LLM-Guard semantic review, calibrated and validated against 200 expert-labeled skills.
3. The taxonomy and prevalence results show the risk is broad rather than narrow: 14 patterns in four families strike 26.1% of skills, led by data exfiltration and privilege escalation, with script-bundling, size, and dependency count as the strongest risk multipliers and 44.2% of vulnerable skills spanning multiple categories.
4. Risk concentrates by use case and publisher without reducing to a few bad actors: Security/Red-team, System Admin, and External Integrations flag highest yet conflate legitimate tooling with defects, while 2,891 authors and new low-presence accounts alike contribute, and standard SAST tools miss the instruction-level half of the problem.
5. Because static-only measurement carries survivorship bias, borderline-case LLM variance, and intent ambiguity, the study reads 26.1% as patterns warranting review with a 23-30% uncertainty band and prescribes capability-based permissions, mandatory scanning and signing, plus sandboxing and monitoring before the ecosystem hardens too late.
