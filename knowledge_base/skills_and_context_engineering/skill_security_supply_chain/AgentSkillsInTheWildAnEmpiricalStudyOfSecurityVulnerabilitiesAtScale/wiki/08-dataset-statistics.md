> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Dataset Statistics (Table 6)
**In one sentence:** The study's final dataset contains 31,132 unique agent skills collected from two marketplaces in December 2025, of which 11.5% bundle executable scripts and 88.5% are instruction-only.
## Key points
- Final dataset contains 31,132 unique agent skills collected from two marketplaces in December 2025, approximately two months after agent skills were introduced in Claude Code.
- Pre-deduplication source counts are 27,365 from skills.rest and 15,082 from skillsmp.com; post-deduplication contributions are 20,048 skills (64.4%) from skills.rest and 11,084 skills (35.6%) from skillsmp.com.
- Only 3,574 skills (11.5%) bundle scripts, while 27,558 skills (88.5%) are instruction-only.
- Mean skill size is 287 lines and median dependencies is 4.
- Among the 3,574 skills with scripts, Python appears in 1,732 (48.5%), Shell (Bash/Sh) in 1,242 (34.8%), and JavaScript/TypeScript in 979 (27.4%), with the sum exceeding 100% because skills may bundle multiple languages.
- The dataset spans 8 functional categories, with Development Tools as the largest segment (31.8%), followed by External Integrations (19.2%).
- The authors warn the dataset is a snapshot of an extremely early-stage, unvetted ecosystem, so prevalence rates are likely unstable and should not be read as a steady-state measurement.
---
## Source distribution
**Covers:** Table 6 (Source Distribution) + Section 4.1 Dataset Overview

| Characteristic | Value |
|---|---|
| skills.rest (pre-dedup) | 27,365 |
| skillsmp.com (pre-dedup) | 15,082 |
| Total unique (post-filter) | 31,132 |
| skills.rest (post-dedup) | 20,048 (64.4%) |
| skillsmp.com (post-dedup) | 11,084 (35.6%) |

> "Our final dataset contains 31,132 unique agent skills collected from two marketplaces in December 2025 (full dataset), approximately two months after agent skills were introduced in Claude Code."
> "The two skill marketplaces contribute complementary coverage: skills.rest provides 64.4% (20,048 skills) and skillsmp.com provides 35.6% (11,084 skills) after deduplication."

## Structural properties and script languages
**Covers:** Table 6 (Structural Properties, Script Languages)

| Characteristic | Value |
|---|---|
| Skills with bundled scripts | 3,574 (11.5%) |
| Instruction-only skills | 27,558 (88.5%) |
| Mean skill size (lines) | 287 |
| Median dependencies | 4 |
| Python | 1,732 (48.5%) |
| Shell (Bash/Sh) | 1,242 (34.8%) |
| JavaScript/TypeScript | 979 (27.4%) |

> "Percentages of 3,574 scripts; sum >100% as skills may bundle multiple languages."

## Functional categories and temporal validity
**Covers:** Section 4.1 Dataset Overview (categories, Figure 4 reference, Temporal Validity)

> "The dataset spans 8 functional categories, with Development Tools as the largest segment (31.8%), followed by External Integrations (19.2%). Figure 4 shows the full distribution."
> "Temporal Validity. This dataset represents a snapshot of an extremely early-stage ecosystem. Prevalence rates are likely unstable: they may decrease as platform vetting improves and obvious vulnerabilities are removed, or increase as malicious actors discover this attack surface. Our findings should be interpreted as characterizing the initial, unvetted ecosystem state rather than a steady-state measurement."
