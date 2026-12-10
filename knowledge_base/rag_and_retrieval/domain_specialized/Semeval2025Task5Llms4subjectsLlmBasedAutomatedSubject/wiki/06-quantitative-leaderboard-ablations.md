[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Shared Task Leaderboard Results
**In one sentence:** The shared task ranked systems on two leaderboards — quantitative (average recall@k over k=5–50) topped by Annif/DUTIR831/RUC Team on all-subjects and RUC Team/Annif/LA2 I2 F on tib-core, and qualitative librarian review (122 records, Y/I/N labels) topped by DNB-AI/DUTIR831/RUC Team — with record-type and language breakdowns showing articles easiest, theses hardest, and no major de/en gap.
## Key points
- Two leaderboards were provided: 1) quantitative results and 2) qualitative results, with detailed leaderboards released on the shared-task website.
- Primary quantitative ranking metric was average recall across k=5 to 50 (precision@k, recall@k, F1-score@k evaluated at k=5, 10, 15, ..., 50); systems should predict relevant subjects at lower k, ideally 5–10 with maximum 20.
- Top three by average recall for all-subjects were Annif, DUTIR831, and RUC Team; for tib-core they were RUC Team, Annif, and LA2 I2 F, with DUTIR831 fourth on tib-core and top all-subjects teams maintaining strong tib-core rankings.
- Top teams consistently predicted over half of the subject annotations in both collections; LA2 I2 F ranking third on tib-core appeared more effective on the smaller tib-core taxonomy.
- At record-type level most systems achieved high recall@5 for articles in both collections, books/conference papers/reports were similar, and theses were weakest; RUC Team had consistently high precision on articles, and LA2 I2 F's tib-core boost came from article precision second only to RUC despite comparable recall.
- At language level recall and precision showed no significant de vs en difference across teams, except RUC Team slightly better on de and LA2 I2 F better on en.
- Qualitative review covered 122 test records common to all-subjects and tib-core (10 records from each of 14 classifications), extracting top-20 GND codes labeled Y/I/N-Blank, with case 1 (Y+I correct) and case 2 (only Y correct) scored as average P@20, R@20, F1@20; top 4 ranked consistently across both cases.
- Precision@k is structurally capped because TIBKAT records average ~5 true GND subjects (perfect prediction still only 0.5 precision at k=10), so precision "would never amount to one and heavily penalizes actual system performance" yet was included for comparison.
---
## Leaderboard setup
**Covers:** Section 7 introduction (two leaderboards, metrics, granularity, transparency)

- In this shared task, two leaderboards were provided: "1) quantitative results and 2) qualitative results."
- Quantitative metrics: "average precision@k, recall@k, and F1-score@k at multiple cutoffs (k = 5, 10, 15, ..., 50)" chosen because "subject tagging was treated as a bag-of-words among applicable subjects."
- Scores released at three granularities: "(1) language-level, separately for en and de, (2) record-level, across five types of technical records, and (3) combined language and record-levels."
- Transparency: "the shared task evaluation script was publicly released" at `https://github.com/jd-coderepos/llms4subjects/blob/main/shared-task-eval-script/llms4subjects-evaluation.py`.
- Qualitative evaluation: "over three weeks" by "TIB subject specialists" who "manually reviewed 122 test records common to both all-subjects and tib-core, sampling 10 records from each of 14 subject classifications."
- Qualitative protocol verbatim: "The top 20 GND codes from teams' submissions were extracted, and subject librarians labeled them as Y (correct), I (irrelevant but technically correct), or N/Blank (incorrect). Two evaluation criteria were used: case 1 - treating both Y and I as correct, and case 2 - considering only Y. Results were summarized using average P@20, R@20, and F1@20."
- "Detailed results leaderboards are released on the shared task website" at `https://sites.google.com/view/llms4subjects/team-results-leaderboard`.

## 7.1 Quantitative Evaluations
**Covers:** Section 7.1 (primary metric, Table 3 collections, precision caveat, rankings)

- "The primary evaluation metric was recall, with the overall leaderboard ranking based on average recall scores across k values from 5 to 50."
- Practical guidance verbatim: "For practical use by subject specialists, systems should predict relevant subjects at lower k values, ideally between 5 and 10, with a maximum of 20."
- "Table 3 presents the results for both collections: all-subjects and tib-core" (Table 3 values not reproduced in this chunk).
- "The top teams consistently predicted over half of the subject annotations in both collections."
- Rankings verbatim: "The top three teams based on average recall for all-subjects were Annif, DUTIR831, and RUC Team, while for tib-core, the top three were RUC Team, Annif, and LA2 I2 F."
- "Notably, the top-performing teams on all-subjects maintained strong rankings on tib-core, with DUTIR831 placing fourth."
- "LA2 I2 F, ranking third on tib-core, appeared more effective on the smaller subjects taxonomy of tib-core."
- Precision caveat verbatim: "A caveat here is that our precision score would never amount to one and heavily penalizes actual system performance. Despite this, they were included to provide a comparison."
- Footnote mechanism verbatim: "Precision@k was computed as the number of correct predictions among the top-k, divided by k. Since TIBKAT records contain on average around 5 true GND subjects, this limits how high precision can go at larger k. For example, even if a system perfectly predicts all 5 true subjects, the maximum possible precision at k = 10 would still be 0.5, since at most 5 out of 10 predictions can be correct. Therefore, for higher values of k, precision will necessarily be less than 1."

## Record-type breakdown (Figure 1a recall@5, Figure 1b precision)
**Covers:** Section 7.1 record-type analysis

- "At the record-type level (Figure 1a), most systems achieved high recall@5 for articles in both collections, while books, conference papers, and reports showed similar performance."
- "The weakest results were observed for theses."
- "For the top teams on all-subjects (Annif, DUTIR831, and RUC Team), precision scores across record types were similar (Figure 1b)."
- "RUC Team demonstrated consistently high precision on articles in both collections."
- "On tib-core, LA2 I2 F's boost to third place stemmed from its high precision on articles — second only to RUC — despite comparable recall scores to other teams."

## Language breakdown (Figure 2a recall, Figure 2b precision)
**Covers:** Section 7.1 language-level analysis (de vs en)

- "At the language level, results from both recall (Figure 2a) and precision (Figure 2b) showed no significant difference between processing de or en records across all teams."
- "The only consistent variation was that RUC Team performed slightly better on de records, while LA2 I2 F for en records."

## 7.2 Qualitative Evaluations
**Covers:** Section 7.2, Table 4, Figures 3–4 captions

- "We now turn to the qualitative manual evaluations from the shared task's evaluation phase."
- "Table 4 shows results for both qualitative evaluation cases. Based on subject librarian assessments, both Y (correct) and I (irrelevant but technically correct) labels were counted as correct in case 1, while only Y was considered correct in case 2."
- "The top 4 teams ranked consistently across both cases, with minor changes among the remaining teams."
- "Case 1 accounts for situations where models predicted multiple semantically similar subjects as top-ranked, leading to generally higher precision scores."
- Table 4 caption verbatim: "Qualitative performance comparison across teams for two cases: case 1 — treating both Y and I as correct, and case 2 — treating only Y as correct. Metrics reported are precision and recall at k. The 'Ov. R@k' columns represent the average recall across k = 5, 10, 15, 20."
- Table 4 values (exact from chunk):

| Team Name (case 1) | P@5 | R@5 | P@10 | R@10 | Ov. R@k |
| --- | --- | --- | --- | --- | --- |
| DNB-AI | 0.74 | 0.33 | 0.65 | 0.54 | 0.57 |
| DUTIR831 | 0.7 | 0.31 | 0.61 | 0.49 | 0.53 |
| RUC Team | 0.71 | 0.28 | 0.6 | 0.46 | 0.52 |
| Annif | 0.66 | 0.28 | 0.56 | 0.46 | 0.5 |
| TartuNLP | 0.63 | 0.26 | 0.55 | 0.44 | 0.49 |
| Jim | 0.62 | 0.29 | 0.5 | 0.44 | 0.49 |
| icip | 0.57 | 0.27 | 0.48 | 0.43 | 0.48 |
| LA2 I2 F | 0.52 | 0.25 | 0.43 | 0.39 | 0.46 |
| NBF | 0.44 | 0.21 | 0.41 | 0.37 | 0.43 |
| last_minute | 0.27 | 0.15 | 0.24 | 0.25 | 0.29 |
| Homa | 0.3 | 0.16 | 0.25 | 0.26 | 0.27 |
| YNU-HPCC | 0.21 | 0.14 | 0.18 | 0.22 | 0.26 |

| Team Name (case 2) | P@5 | R@5 | P@10 | R@10 | Ov. R@k |
| --- | --- | --- | --- | --- | --- |
| DNB-AI | 0.53 | 0.34 | 0.41 | 0.5 | 0.51 |
| DUTIR831 | 0.49 | 0.32 | 0.39 | 0.46 | 0.49 |
| RUC Team | 0.48 | 0.29 | 0.38 | 0.43 | 0.47 |
| Annif | 0.46 | 0.3 | 0.33 | 0.42 | 0.45 |
| Jim | 0.4 | 0.29 | 0.29 | 0.39 | 0.43 |
| icip | 0.39 | 0.28 | 0.3 | 0.4 | 0.42 |
| TartuNLP | 0.4 | 0.26 | 0.31 | 0.38 | 0.41 |
| LA2 I2 F | 0.34 | 0.25 | 0.25 | 0.35 | 0.4 |
| NBF | 0.23 | 0.17 | 0.2 | 0.28 | 0.32 |
| Homa | 0.19 | 0.15 | 0.15 | 0.21 | 0.22 |
| last_minute | 0.13 | 0.1 | 0.11 | 0.18 | 0.2 |
| YNU-HPCC | 0.12 | 0.1 | 0.1 | 0.16 | 0.17 |

- Figure 3 caption verbatim: "Overall qualitative evaluation results w.r.t. metric@5 and averages per metric@k where k = 5, 10, 15, and 20. On the x-axis, teams are listed in ranked order of performance based on average recall@k." with "(a) Average recall@k scores per domain over k = 5, 10, 15, and 20." and "(b) Average precision@k scores per domain over k = 5, 10, 15, and 20."
- Figure 4 caption verbatim: "Qualitative results per 14 distinct domains. Acronyms used: Architecture (arc), Chemistry (che), Electrical Engineering (elt), Material Science (fer), History (his), Computer Science (inf), Linguistics (lin), Literature Studies (lit), Mathematics (mat), Economics (oek), Physics (phy), Social Sciences (sow), Engineering (tec), and Traffic Engineering (ver). On the x-axis, teams are listed in alphabetical order of names."
