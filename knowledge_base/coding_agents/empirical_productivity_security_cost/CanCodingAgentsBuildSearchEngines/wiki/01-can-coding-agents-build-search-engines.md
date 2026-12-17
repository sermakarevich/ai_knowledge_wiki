> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Can Coding Agents Build Search Engines?
**In one sentence:** Coding agents evaluated on 47 Search-Engine Bench tasks remain far from solving the benchmark, with the best configuration scoring 52.7% Overall Score@1 and all open-weight models scoring below 30%.

## Key points
- The paper titled “Can Coding Agents Build Search Engines?” reports Figure 1, “Overall Score@1 (%) across all 47 Search-Engine Bench tasks for the 14 evaluated agent configurations.”
- The 14 evaluated agent configurations comprise six proprietary models shown in solid bars and eight open-weight models shown in hatched bars.
- Each model runs at its highest available reasoning effort, so the Figure 1 scores are not low-effort or default-reasoning results.
- Claude Fable 5.2 with Claude Code leads at 52.7%, and all other configurations stay below 50%.
- All open-weight models score below 30%, creating a gap of more than 22.7 percentage points between the leader at 52.7% and every open-weight model.
- The title page lists 13 authors — Jianlyu Chen, Bingyu Yan, Haoran Jin, Niklas Muennighoff, Jianjin Zhang, Nan Wang, Jiahao Wang, Lei Xiong, Siqi Bao, Chaozhuo Li, Qiwei Ye, Defu Lian, and Zheng Liu — across nine numbered affiliations.
- Equal contribution (†) is marked for Jianlyu Chen, Bingyu Yan, and Haoran Jin; Zheng Liu is marked as project lead (‡) and, with Defu Lian, as a corresponding author (*).

---
## Title page

The chunk is the paper title page. It contains the title, the author list, the nine affiliations, the contribution footnotes, and Figure 1. It does not contain abstract text.

### Authors and affiliations

| Author | Affiliation numbers | Notes in source |
|---|---|---|
| Jianlyu Chen | 1, 2, 8 | † |
| Bingyu Yan | 2 | † |
| Haoran Jin | 1, 2, 8 | † |
| Niklas Muennighoff | 3 | — |
| Jianjin Zhang | 2 | — |
| Nan Wang | 4 | — |
| Jiahao Wang | 2, 5 | — |
| Lei Xiong | 2, 6 | — |
| Siqi Bao | 7 | — |
| Chaozhuo Li | 2 | — |
| Qiwei Ye | 2 | — |
| Defu Lian | 1, 8 | * |
| Zheng Liu | 2, 9 | ‡, * |

| Number | Affiliation |
|---|---|
| 1 | University of Science and Technology of China |
| 2 | Beijing Academy of Artificial Intelligence |
| 3 | Stanford University |
| 4 | Independent |
| 5 | Institute of Automation, Chinese Academy of Sciences |
| 6 | Renmin University of China |
| 7 | Hong Kong University of Science and Technology |
| 8 | State Key Laboratory of Cognitive Intelligence |
| 9 | Hong Kong Polytechnic University |

> _†_ Equal contribution _‡_ Project lead _∗_ Corresponding authors

## Figure 1: Headline result

![Figure 1: Overall Score@1 (%) across all 47 Search-Engine Bench tasks for the 14 evaluated agent configurations](images/source-p1-1.png)

Figure 1 caption, verbatim in substance:

> “Overall Score@1 (%) across all 47 Search-Engine Bench tasks for the 14 evaluated agent configurations, covering six proprietary models in solid bars and eight open-weight models in hatched bars. Each model runs at its highest available reasoning effort. Search-Engine Bench remains challenging: Claude Fable 5.2 with Claude Code leads at 52.7%, all other configurations stay below 50%, and all open-weight models score below 30%.”

| Measure in Figure 1 | Exact value / claim in source |
|---|---|
| Metric | Overall Score@1 (%) |
| Tasks | 47 Search-Engine Bench tasks |
| Evaluated agent configurations | 14 |
| Proprietary models | 6, in solid bars |
| Open-weight models | 8, in hatched bars |
| Reasoning effort | Each model at its highest available reasoning effort |
| Leader | Claude Fable 5.2 with Claude Code — 52.7% |
| All other configurations | Below 50% |
| All open-weight models | Below 30% |

Model labels visible in the extracted chart include Claude Fable 5.2, Claude Opus 5.5, GPT-6.1 Sol, GPT-6 Astra, GPT-6.1 Terra, DeepSeek V4.1 Flash, Kimi K3.1 Pro, Kimi K3, Step 5 Preview, MiMo-V2.6-Pro, GLM 5.3 / GLM Flash labels, MiMo-V2.6-Flash, and GPT-6 Luna. The chart's text extraction is garbled and repeats values across columns, so this page assigns a per-model score only where the caption assigns one — Claude Fable 5.2 with Claude Code at 52.7%.

**Covers:** Paper title page (title, 13 authors, affiliations 1–9, contribution footnotes) and Figure 1 — Overall Score@1 (%) across all 47 Search-Engine Bench tasks for 14 agent configurations (6 proprietary, 8 open-weight); no abstract text is present in this chunk.
