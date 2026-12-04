[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Audit Skills Catalog — Table I: Audit Skills Curated from Different Sources
**In one sentence:** From 3.38M skills across marketplaces, GitHub collections, and an academic benchmark, filtering by Solidity-specific, audit-specific, and SKILL.md-compliance criteria plus two-stage deduplication yields 83 unique audit skills that remain semantically diverse.
## Key points
- Candidates were collected from three complementary sources: 6 AI skill marketplaces, 2 GitHub security-skill collections, and 1 academic benchmark (SkillsBench).
- Marketplace search used the single phrase "smart contract security audit" via built-in AI-assisted semantic search to capture related skills without enumerating keyword variants.
- SkillsBench filtering required at least one blockchain term (smart contract, Solidity, or EVM) plus at least one security term (security, audit, or vulnerability) in name and description.
- Three retention criteria were applied: C1 Solidity-specific, C2 security audit-specific, and C3 skill-format compliance (case-sensitive SKILL.md with non-empty content, self-contained directory).
- Applying the criteria yielded 155 candidate skills as of 21 April 2026, each recorded with its source URL.
- Two-stage deduplication reduced 155 candidates to 131 unique URLs, then to 120 skills after full-content hash over package contents and directory structure, then to a final corpus of 83 unique skills after manual near-duplicate removal.
- Embedding analysis with text-embedding-3-small over all 83-choose-2 = 3,403 SKILL.md pairs found 86.5% of pairs below 0.75 similarity and only 30 pairs (0.9%) at or above 0.85 similarity.
- The authors conclude the staged pipeline removes most exact and near-exact duplicates while the remaining 83 skills cover a diverse set of audit instructions and knowledge representations.
---
## Skill sources
**Covers:** Audit-skills catalog from Table I (skill inventory).

As shown in Fig. 1, candidate audit skills are collected from three complementary sources:

1. AI skill marketplaces: SkillNet [30] (skill dependency and collaboration networks); SkillsVote [5] (community-driven voting and ranking); SkillsMP [4] (structured and searchable marketplace with rich metadata); SkillHub [3] (centralized directory for skill categorization); Skills.sh [1] (search-based aggregator for cross-platform skill discovery); and ClawHub [2] (developer-centric platform with version control and community ratings.
2. GitHub repositories: community-maintained smart contract security collections, including pashov/ai-web3-security [52] and shuvonsec/web3-bug-bounty-hunting-ai-skills [44].
3. Academic benchmarks: relevant skills from SkillsBench [29].

Query method:

- For AI skill marketplaces, query the built-in web search interfaces using the phrase "smart contract security audit". The chunk states: "Because these marketplaces provide AI-assisted semantic search, this broad query is intended to capture semantically related audit skills without manually enumerating all possible keyword variants."
- For SkillsBench, where skills are available as a structured dataset, filter candidates by matching keywords in the skill name and description, requiring at least one blockchain-related term (smart contract, Solidity, or EVM) together with at least one security-related term (security, audit, or vulnerability).
- For GitHub repositories, include all skills from the selected collections because the repositories are explicitly curated for smart contract security or Web3 bug-bounty auditing.

## Table I: Audit skills curated from different sources
| Source | Total Skills | Retrieved & Selected Skills |
|---|---|---|
| SkillNet | 500K | 45 |
| SkillsVote | 1,681K | 15 |
| Skills.sh | 91K | 15 |
| SkillsMP | 934K | 29 |
| SkillHub | 66K | 9 |
| ClawHub | 57K | 2 |
| pashov/ai-web3-security | 21* | 33 |
| shuvonsec/web3-bug-bounty-hunting-ai-skills | 11 | 4 |
| SkillsBench | 47K | 3 |
| Total | 3.38M | 155 |
| Unique Audit Skills after Deduplication | | 83 |

Note from source: "* indicates the number of referenced repositories instead of skills."

## Selection criteria
After obtaining the initial query results, each retrieved skill is retained only if it satisfies:

- C1 Solidity-specific. The skill targets Solidity or EVM-compatible smart contracts; excludes skills designed for other programming languages, non-EVM blockchains, or general multi-language frameworks.
- C2 Security audit-specific. The skill supports security auditing or vulnerability detection; excludes skills intended primarily for development, testing, deployment, documentation, or other auxiliary tasks.
- C3 Skill format compliance. The skill contains a case-sensitive SKILL.md file with non-empty content. To ensure that each skill can be independently installed and analyzed, all necessary resources must be self-contained within the skill directory.

Result: "As shown in Table I, applying these selection criteria yields 155 candidate skills as of 21 April 2026, each recorded with its source URL."

## Deduplication
Two-stage pipeline to remove exact duplicates and near-duplicate skill packages:

- Stage 1 — exact duplicates: remove repeated source URLs, reducing the candidate pool to 131 unique URLs; then download the corresponding skill packages and compute a full-content hash over each package, covering both file contents and directory structure, to identify exact duplicates that appear under different URLs. The chunk states: "This exact deduplication step yields an intermediate set of 120 skills."
- Stage 2 — manual near-duplicate resolution: manually inspect the remaining skills to resolve near-duplicate and borderline cases; for skills with similar names, descriptions, or repository structures, conduct pairwise comparisons and remove entries that differ only in superficial attributes, such as version numbers, timestamps, or minor metadata changes. Result: "After this careful curation, we obtain the final corpus of 83 unique smart contract audit skills."

## Skill similarity analysis
To assess whether the deduplicated skills still exhibit substantial semantic overlap, an embedding-based similarity analysis is performed on the final dataset:

- Model: text-embedding-3-small to encode each SKILL.md file.
- Pairs: pairwise cosine similarity for all 83-choose-2 = 3,403 skill pairs.
- Fig. 2 shows similarity scores are broadly distributed; the chunk reports: "In particular, 86.5% pairs fall below 0.75. By contrast, only 30 pairs (0.9%) reach at least 0.85 similarity."
- Interpretation given in chunk: "These results suggest that our staged deduplication pipeline removes most exact and near-exact duplicates, while the remaining corpus still covers a diverse set of audit instructions and knowledge representations."

**Covers:** Audit-skills catalog from Table I (skill inventory).
