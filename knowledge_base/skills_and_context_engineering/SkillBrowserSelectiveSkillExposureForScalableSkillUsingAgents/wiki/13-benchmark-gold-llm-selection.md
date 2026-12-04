[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Benchmark SkillBrowser Gold Exposure LLM Selection
**In one sentence:** This chunk fragment reports GLM-5.1 per-instance latency by benchmark, macro-averaged Gold Exposure vs SkillBrowser correctness transitions, and pooled McNemar comparisons of SkillBrowser against Static SKILL GREP, LLM Selection, and Gold Exposure.
## Key points
- The fragment contains Table 14 reporting average GLM-5.1 latency in seconds per instance across six benchmarks with three numeric columns per benchmark.
- Table 14's note states that LLM Selection latency excludes precomputed BM25 retrieval, while SkillBrowser latency includes online retrieval and skill loading.
- Table 15 reports correctness transitions macro-averaged across 30 model–dataset settings, with shares of 5.0%, 72.1%, 9.9%, and 12.9% across the four Gold/SkillBrowser outcome pairs.
- The largest Table 15 share is 72.1% for Correct–Correct, while 12.9% are Incorrect–Incorrect, 9.9% are Correct–Incorrect, and 5.0% are Incorrect–Correct.
- Table 16 reports pooled valid-pair accuracy and two-sided exact McNemar tests where b/c count exclusive SkillBrowser/comparator wins.
- Against Static SKILL GREP, SkillBrowser accuracy is 78.59% vs 74.64% (N=11,736, b=1,110, c=647, p=1.46 × 10⁻²⁸).
- Against LLM Selection, SkillBrowser accuracy is 75.93% vs 72.82% (b=646, c=440, p=4.41 × 10⁻¹⁰, N unavailable), and against Gold Exposure it is 78.59% vs 80.52% (b=692, c=920, p=1.49 × 10⁻⁸, N unavailable).
- Table 16 explicitly warns that dashes denote paired sample sizes unavailable in the aggregate statistics and they must not be assumed equal across comparators.
---
## Latency per instance (Table 14)
**Covers:** Table 14 latency fragment

Table 14 as given in the chunk:

| Benchmark | Col 1 | Col 2 | Col 3 |
|---|---|---|---|
| TheoremQA | 23.384 | 8.601 | 10.055 |
| LogicBench | 42.356 | 14.203 | 14.582 |
| CHAMP | 63.435 | 10.357 | 16.785 |
| MedCalcBench | 31.063 | 9.881 | 11.148 |
| ToolQA | 36.937 | 18.500 | 33.139 |
| BigCodeBench | 19.050 | 5.649 | 7.427 |

Verbatim note:

> "Table 14: Average GLM-5.1 latency in seconds per instance. LLM Selection excludes precomputed BM25 retrieval; SkillBrowser includes online retrieval and Skill loading."

The chunk header line for this table reads "Benchmark SkillBrowser Gold Exposure LLM Selection", but the fragment does not unambiguously label which numeric column corresponds to which method, so no column-to-method mapping is asserted here.

## Correctness transitions (Table 15)
**Covers:** Table 15 correctness-transition fragment

| Gold Exposure | SkillBrowser | Share (%) |
|---|---|---|
| Incorrect | Correct | 5.0 |
| Correct | Correct | 72.1 |
| Correct | Incorrect | 9.9 |
| Incorrect | Incorrect | 12.9 |

Verbatim note:

> "Table 15: Correctness transitions, macro-averaged across 30 model–dataset settings."

## Pooled McNemar comparisons (Table 16)
**Covers:** Table 16 McNemar-test fragment

| Comparator | SB acc. | Ref. acc. | N | b | c | p |
|---|---|---|---|---|---|---|
| Static S KILL G REP | 78.59 | 74.64 | 11,736 | 1,110 | 647 | 1.46 × 10⁻²⁸ |
| LLM Selection | 75.93 | 72.82 | – | 646 | 440 | 4.41 × 10⁻¹⁰ |
| Gold Exposure | 78.59 | 80.52 | – | 692 | 920 | 1.49 × 10⁻⁸ |

Verbatim notes:

> "Table 16: Pooled valid-pair accuracy (%) and two-sided exact McNemar tests. b/c count exclusive SkillBrowser/comparator wins. Dashes denote paired sample sizes unavailable in the aggregate statistics; they must not be assumed equal across comparators."

**Covers:** Covers benchmark comparing SkillBrowser against gold exposure and LLM selection
