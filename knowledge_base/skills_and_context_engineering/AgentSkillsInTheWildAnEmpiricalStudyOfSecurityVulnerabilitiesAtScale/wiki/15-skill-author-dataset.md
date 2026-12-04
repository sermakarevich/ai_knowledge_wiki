[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Skill Author Dataset Overview
**In one sentence:** The skill ecosystem spans 42,447 skill entries from 5,326 authors (83.3% individuals, mean 7.97 skills/author), with 26.1% of 31,132 scanned skills flagged vulnerable across 2,891 authors, concentrated among top publishers and 753 suspicious authors, and structurally less protected than browser/IDE extension ecosystems.
## Key points
- Corpus scale is 42,447 skill entries (pre-filter) from 5,326 unique authors, averaging 7.97 skills per author with median 3.
- Author types are 4,436 individuals (83.3%) and 890 organizations (16.7%); 4,530 authors (85.1%) matched to scan reports and 1,291 (24.2%) have high-risk skills.
- Author accounts average 8.2 years old (median 8.5 years, oldest 17.9 years, newest 0.02 years / 7 days), with 584 accounts (11.0%) under 1 year old.
- Community presence is weak: median 8 followers (mean 218.7, max 111,157), 953 authors (17.9%) with zero followers and 2,785 (52.3%) with <10 followers; mean repos 63.9 (max 7,764) with 766 (14.4%) having <5 repos.
- Of 31,132 scanned skills, 23,006 (73.9%) had no vulnerabilities and 8,126 (26.1%) had vulnerabilities across 2,891 authors, including 87 high-risk skills (0.3% of scanned, 1.1% of vulnerable) across 71 authors.
- The top 15 publishers contribute 3,523 skills (11.3% of analyzed dataset) with flagging rates from 16.9% (Publisher N) to 72.0% (Publisher O, 95/132) and 55.8% (Publisher J, 87/156).
- A heuristic score (new account <6 months: +2; no followers and no bio: +2; <3 repos: +1; +3 per high-risk skill) flags 753 authors (14.1%) at score ≥5, showing established-account negligence and purpose-built-account patterns.
---
## Table 11: Skill author dataset overview
**Covers:** Author-level dataset breakdown and provenance

| Metric | Value |
|---|---|
| Total skill entries (pre-filter) | 42,447 |
| Unique authors | 5,326 |
| Average skills per author | 7.97 |
| Median skills per author | 3 |

Author Type Distribution:

| Type | Count (% ) |
|---|---|
| Individual users | 4,436 (83.3%) |
| Organizations | 890 (16.7%) |

Authors with Security Scans:

| Category | Count (%) |
|---|---|
| Matched to scan reports | 4,530 (85.1%) |
| With high-risk skills | 1,291 (24.2%) |

## Author profile characteristics (Table 12)
Completeness = % with non-empty field values.

Account Age:

| Characteristic | Value | Notes |
|---|---|---|
| Mean | 8.2 years |  |
| Median | 8.5 years |  |
| Oldest | 17.9 years |  |
| Newest | 0.02 years | 7 days |
| Accounts <1 year | 584 (11.0%) | Newer entrants |

Follower Statistics:

| Characteristic | Value | Notes |
|---|---|---|
| Maximum | 111,157 | High-profile dev |
| Mean | 218.7 |  |
| Median | 8 | Right-skewed |
| Zero followers | 953 (17.9%) |  |
| <10 followers | 2,785 (52.3%) |  |

Repository Statistics:

| Characteristic | Value | Notes |
|---|---|---|
| Maximum repos | 7,764 |  |
| Mean repos | 63.9 |  |
| <5 repos | 766 (14.4%) | Limited activity |

Profile Completeness:

| Characteristic | Value |
|---|---|
| With display name | 4,343 (81.5%) |
| With bio | 2,284 (42.9%) |
| With company | 1,561 (29.3%) |
| With location | 2,870 (53.9%) |
| With website/blog | 2,418 (45.4%) |

> "The majority of skill authors (89%) have accounts older than one year, suggesting the ecosystem attracts established developers rather than newly created accounts. However, the 11% of authors with accounts less than one year old warrant attention, as some may represent purpose-built accounts for skill distribution."
> "The high proportion of authors with few followers (52.3% with <10) and incomplete profiles indicates many contributors are not prominent community members, making reputation-based trust assessment difficult."

## Risk distribution by author (Table 13)
High-risk = obfuscation, exfiltration, or credential harvesting.

| Category | Skills | % of Scanned | Authors |
|---|---|---|---|
| No vulnerabilities detected | 23,006 | 73.9% | 3,847 |
| Vulnerabilities detected | 8,126 | 26.1% | 2,891 |
| of which: high-risk | 87 | 0.3% | 71 |
| Total scanned | 31,132 | 100% | 4,530 |

> "The 26.1% vulnerability rate indicates widespread security issues in the skills ecosystem. Within the vulnerable population, 87 skills (1.1% of vulnerable skills) exhibit high-risk patterns such as credential theft with confirmed exfiltration endpoints, obfuscated code payloads, or remote code execution patterns."
> "Notably, 2,891 authors (63.8% of those with scanned skills) have published at least one skill with detected vulnerabilities, suggesting the problem is not concentrated among a small number of malicious actors but reflects widespread security negligence or unawareness of secure development practices."

## Publisher concentration analysis (Table 14)
Top 15 publishers by volume (anonymized). Vuln. = skills flagged; %Vuln. = flagging rate.

| Rank | Publisher | Skills | Vuln. | % Vuln. |
|---|---|---|---|---|
| 1 | Publisher A | 672 | 145 | 21.6% |
| 2 | Publisher B | 347 | 68 | 19.6% |
| 3 | Publisher C | 297 | 89 | 30.0% |
| 4 | Publisher D | 282 | 71 | 25.2% |
| 5 | Publisher E | 276 | 94 | 34.1% |
| 6 | Publisher F | 245 | 52 | 21.2% |
| 7 | Publisher G | 206 | 61 | 29.6% |
| 8 | Publisher H | 174 | 38 | 21.8% |
| 9 | Publisher I | 160 | 42 | 26.3% |
| 10 | Publisher J | 156 | 87 | 55.8% |
| 11 | Publisher K | 149 | 51 | 34.2% |
| 12 | Publisher L | 143 | 28 | 19.6% |
| 13 | Publisher M | 142 | 39 | 27.5% |
| 14 | Publisher N | 142 | 24 | 16.9% |
| 15 | Publisher O | 132 | 95 | 72.0% |

> "The top 15 publishers contribute 3,523 skills (11.3% of the analyzed dataset), indicating significant concentration. Most prolific publishers maintain vulnerability rates near or below the ecosystem average (26.1%), suggesting volume does not necessarily correlate with poor security practices."
> "However, two outliers warrant attention: Publisher J (55.8% vulnerable) and Publisher O (72.0% vulnerable) show dramatically elevated rates. Publisher J's account is notably recent (68 days old at time of analysis), raising concerns about purpose-built accounts for distributing risky skills."

## Suspicious author patterns
Heuristic scoring weights: new accounts (<6 months: +2), minimal community presence (no followers and no bio: +2), limited repository history (<3 repos: +1), and high-risk skill count (+3 per skill, where high-risk skills are those with obfuscated code, confirmed exfiltration, or credential harvesting). Authors scoring ≥5 were flagged for further analysis.
- Summary Statistics: 753 authors (14.1% of the author population) met the suspicion threshold, contributing "a disproportionate share of vulnerable skills relative to their population percentage."
- Pattern 1 — Established accounts with security issues: "Some authors with long account histories (5–12 years) exhibit high vulnerability counts. These cases likely reflect security unawareness or negligent development practices rather than malicious intent, as the accounts show legitimate activity histories predating the agent" skills ecosystem.
- Pattern 2 context — legitimate dual-use caveat: "Security and red-team skills intentionally perform credential access and privilege escalation for authorized testing. Our detection framework flags these patterns regardless of intent; distinguishing malicious from legitimate security tools requires context our automated analysis cannot provide."

## Browser extension comparison (Table 15)
To contextualize threat model limitations, the chunk compares the agent skills ecosystem to more mature extension platforms, noting "structural parallels to the early browser extension landscape that preceded widespread security incidents."

| Characteristic | Browser Ext. | IDE Plugins | Agent Skills |
|---|---|---|---|
| Execution sandbox | Yes | Partial | No |
| Mandatory review | Yes† | No | No |
| Permission model | Manifest | Limited | None |
| Code signing | Yes | No | No |
| Vuln. rate | 5–8%* | 5.6%‡ | 26.1% |
| Attack surface | Browser | IDE | System |
| Semantic attacks | No | No | Yes |

Notes: † Chrome Web Store; * [11]; ‡ [10].

**Covers:** Table 11 author dataset overview with Tables 12–15: author counts/types, profile characteristics, vulnerability distribution by author, top-15 publisher concentration, suspicious-author heuristic, and browser/IDE/skills comparison
