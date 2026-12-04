> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Skill Characteristics — Size, Coverage, and Structure
**In one sentence:** Agent skills follow a heavy-tailed log-normal size distribution with a ~1.2k-token SKILL.md median and ~1.8k-token bundle median, span 12 broad categories with no dominant area, and are mostly minimal single-file markdown-heavy bundles.
## Key points
- SKILL.md instructions have a median of 4.8 KB (~1.2k tokens at 4 bytes/token; IQR 2.4–9.2 KB) in the reachable-clone sample (n=767,425).
- Total bundle size has a median of 7.2 KB (~1.8k tokens; IQR 3.0–17.4 KB), with a dramatic tail: the largest skill bundle exceeds 1.6 GB.
- Skills span 12 marketplace-assigned categories (n=1,031,651 assignments, multiple tags per skill) with no single dominant area and no category exceeding a quarter of the corpus.
- The top categories are Tools 22.4% (231,109), Business 17.0% (175,585), and Development 14.3% (147,122), followed by Testing & Security 9.8% and Data & AI 9.2%.
- Most skills are structurally minimal: 59.9% contain a single file (just SKILL.md) and 86.4% contain five or fewer files (n=767,430, median 1, mean 5.6 inflated by the long tail).
- The file mix across 4,272,636 files (1,825 extensions) is documentation-heavy: .md alone is 51.7% (2.21M), followed by .py 6.9%, .ts 6.1%, .js 5.7%, and .json 4.8%.
- Ecosystem mean quality is 6.2/12 (SD=2.8) on completeness, clarity, specificity, and examples (0–3 points each), motivating benchmark skill selection from the top quartile (score ≥ 9/12) and an 8K context budget informed by the ~1.8k-token median size.
---
## Size distribution
**Covers:** A.2, Size Distribution (Figure 7)

Skill sizes follow a heavy-tailed log-normal distribution (Figure 7). SKILL.md instructions (panel a, 99.5th percentile shown) have a median of 4.8 KB (~1.2k tokens at 4 bytes/token; IQR 2.4–9.2 KB), while total bundle size including all resources but excluding metadata.json (panel b, 99th percentile shown) has a median of 7.2 KB (~1.8k tokens; IQR 3.0–17.4 KB).

| Measure | Median | IQR | Sample |
|---|---|---|---|
| SKILL.md instructions | 4.8 KB (~1,196 tokens) | 2.4–9.2 KB | n=767,425 |
| Total bundle (excl. metadata.json) | 7.2 KB (~1,802 tokens) | 3.0–17.4 KB | n=767,425 |

> "Both distributions are highly skewed toward concise artifacts but the bundle-size tail extends several orders of magnitude."

Tail extreme: the largest skill bundle exceeds 1.6 GB. Tokens approximated as bytes/4.

## Domain coverage
**Covers:** A.2, Domain Coverage (Figure 8)

Skills span 12 marketplace-assigned categories with broad coverage and no single dominant area (Figure 8; n=1,031,651 category assignments, snapshot 2026-04-30, where a skill may carry multiple tags):

| Category | Share | Count | Gloss in source |
|---|---|---|---|
| Tools | 22.4% | 231,109 | CLIs, terminal utilities, build tools |
| Business | 17.0% | 175,585 | workflows, productivity, ops |
| Development | 14.3% | 147,122 | general software engineering |
| Testing & Security | 9.8% | 101,355 | test scaffolds, security scans |
| Data & AI | 9.2% | 95,076 | data pipelines, ML, analytics |
| DevOps | 7.8% | 80,255 | Docker, Kubernetes, CI/CD |
| Documentation | 6.6% | 67,824 | technical writing, API docs |
| Content & Media | 6.0% | 61,538 | writing, design, media |
| Research | 3.6% | 37,018 | — |
| Lifestyle | 1.4% | 14,543 | — |
| Databases | 1.1% | 11,785 | — |
| Blockchain | 0.8% | 8,441 | — |

Long tail (Research, Lifestyle, Databases, Blockchain combined): 6.9%. Verbatim: "No single category exceeds a quarter of the corpus, reflecting broad developer interest in software-engineering tooling, business workflows, testing/security, and data/AI."

## Structural patterns
**Covers:** A.2, Structural Patterns (Figure 9)

Most skills with reachable cloned source are minimal (Figure 9, panel a; n=767,430, excluding metadata.json): 59.9% contain a single file (just SKILL.md) and 86.4% contain five or fewer files; median 1, mean 5.6 inflated by the long tail.

The file-extension mix (panel b; top 12 of 1,825 extensions; 4,272,636 total) confirms the ecosystem is documentation-heavy:

| Extension | Count | Share |
|---|---|---|
| .md | 2.21M | 51.7% |
| .py | 293K | 6.9% |
| .ts | 260K | 6.1% |
| .js | 242K | 5.7% |
| .json | 206K | 4.8% |
| (no extension) | 144K | 3.4% |
| .map | 86K | 2.0% |
| .sh | 72K | 1.7% |
| .txt | 65K | 1.5% |
| .svg | 52K | 1.2% |
| .yaml | 51K | 1.2% |
| .png | 45K | 1.1% |

> "Natural-language instructions dominate over executable implementations."

## Quality indicators and benchmark implications (as present in chunk)
**Covers:** A.3–A.4 (partial in chunk)

Quality rubric (0–3 points each): 1. Completeness: presence of required components; 2. Clarity: readability and organization; 3. Specificity: actionable vs. vague guidance; 4. Examples: presence and quality of examples. Mean quality score across the ecosystem is 6.2/12 (SD=2.8).

This analysis informed SkillsBench construction: domain selection mirrors ecosystem coverage; quality awareness (mean 6.2/12) motivated the leakage audit and authoring guidelines; benchmark skills were selected from the top quality quartile (score ≥ 9/12); median skill size (~1.8k tokens) informed the 8K context budget allocation. Limitation stated in source: 87 tasks with high-quality skills (benchmark mean 10.1/12 vs. ecosystem mean 6.2/12) represent an optimistic scenario.
