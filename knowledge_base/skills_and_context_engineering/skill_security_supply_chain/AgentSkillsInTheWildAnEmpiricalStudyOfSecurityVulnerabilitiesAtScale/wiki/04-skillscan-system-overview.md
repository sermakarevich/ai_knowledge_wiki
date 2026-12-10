[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# SkillScan System Overview
**In one sentence:** SkillScan takes merged and filtered skill data as input and produces categorized and vulnerability-analyzed output, built on cross-platform deduplication, quality filtering, functional categorization, and a broad vulnerability-detection framework.
## Key points
- A data merger consolidated cross-platform duplicates by matching repository URLs and retaining the version with richer metadata (download counts, ratings).
- Author metadata (account age, followers, repositories) was also collected to enable risk profiling based on publisher characteristics (Appendix A).
- Quality filtering removed SHA-256 content-hash duplicates, skills with fewer than 10 lines of instruction content, non-English skills, and 7,353 deleted (404) repositories (17.3% of initial crawl).
- The chunk warns of survivorship bias: removed skills may have had higher vulnerability rates, so the 5.2% high-severity finding could underestimate true prevalence.
- After filtering, the dataset contains 31,132 unique skills with 3,574 associated scripts, with only a 27% skill-count reduction (42,447 → 31,132) because most skills were unique.
- Script count fell 93.5% (54,980 → 3,574): 68% of the 51,406 removed scripts were cross-skill deduplication (34,956), 24% boilerplate exclusion (12,337), and 8% non-skill code filtering (4,113).
- Functional categorization used publisher tags refined by iterative coding on a stratified sample of 1,218 skills (3.9%), then keyword-based automated classification achieving 89.2% agreement with manual labels (κ = 0.86).
---
## Figure 3: SkillScan pipeline
Input — SkillScan — Output. The chunk body gives only the figure caption "Figure 3: SkillScan pipeline" with the labels "Input", "SkillScan", "Output"; no stage-level details appear in this chunk beyond the data-preparation and analysis components below.
**Covers:** Figure 3: SkillScan pipeline (Input / SkillScan / Output labels only)

## Data merger and author metadata
A data merger consolidated cross-platform duplicates: "skills appearing on multiple marketplaces were matched using repository URLs, and when duplicates occurred, we retained the version with richer metadata (download counts, ratings)."
Beyond skill content, "we also collected author metadata (account age, followers, repositories) to enable risk profiling based on publisher characteristics (Appendix A)."
**Covers:** Data merger and author-metadata collection

## Filtering
"We applied quality filters: removed duplicates based on content hash (SHA-256), excluded skills with fewer than 10 lines of instruction content (typically placeholder text), and filtered non-English skills for consistency in LLM-assisted analysis."
"Skills with 404 (deleted) repositories were excluded (N=7,353, 17.3% of initial crawl)."
Methodological caveat, verbatim: "This exclusion introduces a methodological caveat: survivorship bias may affect our findings, as malicious skills are likely disproportionately removed after detection by platforms or users."
"If removed skills had vulnerability rates even modestly higher than the retained population, our high-severity findings (5.2%) could underestimate true prevalence."
"Our findings characterize the currently accessible ecosystem at the time of collection; longitudinal analysis tracking skill removal patterns is needed to quantify this bias."
After filtering: "our dataset contains 31,132 unique skills with 3,574 associated scripts."

| Measure | Value in chunk |
|---|---|
| Deleted (404) repositories excluded | N=7,353, 17.3% of initial crawl |
| Minimum instruction content | fewer than 10 lines excluded |
| Dedup method | content hash (SHA-256) |
| Language filter | non-English skills filtered |
| Final dataset | 31,132 unique skills, 3,574 scripts |
| High-severity finding referenced | 5.2% (possibly underestimated) |

**Covers:** Filtering and survivorship-bias caveat

## Script vs. skill reduction breakdown
"The 93.5% reduction in script count (54,980 → 3,574) reflects three factors applied to the 51,406 removed scripts: cross-skill deduplication accounted for 68% of removals (34,956 scripts appeared in multiple skills and were deduplicated to a single copy), boilerplate exclusion accounted for 24% (12,337 common templates such as setup.py scaffolding), and non-skill code filtering accounted for 8% (4,113 unrelated repository files such as test fixtures)."
"In contrast, the modest 27% reduction in skill count (42,447 → 31,132) reflects that most skills were unique; duplicates arose primarily from cross-platform listings."
"Sensitivity analysis is in Appendix M.1."

| Removal factor | Share | Count |
|---|---|---|
| Cross-skill deduplication | 68% | 34,956 |
| Boilerplate exclusion | 24% | 12,337 |
| Non-skill code filtering | 8% | 4,113 |
| Total removed scripts | — | 51,406 (54,980 → 3,574; 93.5% reduction) |
| Skill-count reduction | 27% | 42,447 → 31,132 |

**Covers:** Script and skill count reduction accounting

## 3.2 Skill Categorization
"We developed a functional taxonomy to categorize skills by intended purpose (Table 3). Initial categories came from skill metadata (publisher-assigned tags); we refined them through iterative coding on a stratified sample of 1,218 skills (3.9% of the dataset), ensuring representation across sources and structural properties."
"Two researchers independently categorized each skill, discussing disagreements to refine category boundaries (e.g., distinguishing "External Integrations" from "Development Tools" when a skill provides both API access and code generation)."
"After establishing the taxonomy, we applied automated classification to the full dataset using keyword matching on skill titles, descriptions, and SKILL.md content (e.g., skills containing "docker" or "kubernetes" map to System Administration; skills mentioning "API", "webhook", or specific service names map to External Integrations)."
"Automated classification achieved 89.2% agreement with manual labels (κ = 0.86), indicating excellent inter-method reliability."
"Misclassifications primarily affected boundary cases between related categories (e.g., a deployment automation skill classified as Development Tools vs. System Admin)."
"These boundary cases do not affect our security analysis, as vulnerability patterns are detected independently of category assignment."
**Covers:** Section 3.2 Skill Categorization

## Sampling note
"The categorized sample (n=1,218) intentionally oversamples rare vulnerability types (e.g., prompt injection) to ensure sufficient instances for per-category analysis; consequently, prevalence rates in this sample should not be interpreted as population estimates."
"Category-level vulnerability analysis is reported in Section 4; additional sampling caveats are in Appendix M.1."
**Covers:** Sampling note on n=1,218 categorized sample

## 3.3 Vulnerability Detection Framework (partial in chunk)
"Operationalizing "Vulnerability". We use "vulnerability" broadly to encompass three phenomena that our detection cannot reliably distinguish: (1) Intentionally malicious code designed to harm users (e.g., credential-stealing malware); (2) Negligent insecure code" — chunk ends mid-enumeration here, so the third phenomenon and any further framework detail are not present in this chunk.
**Covers:** Section 3.3 opening definition (truncated in chunk)
