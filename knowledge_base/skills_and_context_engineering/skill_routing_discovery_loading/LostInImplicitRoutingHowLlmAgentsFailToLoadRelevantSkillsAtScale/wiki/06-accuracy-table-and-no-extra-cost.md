[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Accuracy Tables, Hybrid Pool Recall, and Why Agents Are Lost in Implicit Routing
**In one sentence:** Hybrid multi-query pooling modestly improves candidate recall at scale, while masking experiments show implicit-routing collapse comes from meaningful distractor metadata — especially descriptions — rather than context length, and explicit preselection only partly mitigates it at the cost of coverage loss and latency.
## Key points
- Hybrid pooling raises candidate recall from 88.2% to 91.8% at 10,000 irrelevant skills and all-gold coverage from 78.0% to 86.2%, versus no gain at 0–100 distractors (99.4% vs. 99.4%, +0.0).
- Fixed-quota merging of per-query lists gives higher all-gold coverage at 10,000 (86.2%) than max-score (80.5%) or mean-score (78.2%) merging.
- On the 10-task subset with 1,000 irrelevant skills, original implicit routing reaches only 18.6% loaded-skill recall with 62.2% zero-load rate and 6.7% all-gold, versus 73.5% recall, 5.6% zero-load, and 52.2% all-gold with no extra skills.
- Masking all distractor name/description/location fields with length-matched `<mask>` placeholders largely restores loading (63.9% recall, 23.6% zero-load, 49.4% all-gold), competitive with the strongest preselection row (hybrid: 61.1% recall, 11.1% zero-load, 38.9% all-gold).
- Masking only descriptions raises loaded-skill recall to 63.3%, close to full masking (63.9%), while masking only names (43.7%), only locations (47.5%), or names plus locations (51.7%) helps less.
- Preselection coverage falls as distractors grow from 10 to 1,000: mean golden skills exposed to the executor drop from 2.21 to 1.78 (LLM), 2.38 to 1.85 (RAG), and 2.21 to 1.97 (hybrid), versus 2.52 when all golden skills are visible.
- Coverage alone does not determine success: at 1,000 distractors RAG exposes more golden skills than LLM preselection but reaches lower Pass@3 (46.5% vs. 51.6%), and preselection adds routing latency (LLM median 8s to 19s; hybrid 33s to 41s with two LLM calls).
---
## Hybrid candidate pool vs. single-query RAG@100
**Covers:** Table 6 and pooling/merging method

Method per chunk: generate multiple queries, retrieve candidates for each, and let an LLM select from the pooled candidates. To merge per-query lists, take a fixed quota of top unseen skills from each query.

| Distractors (s) | Single-query RAG@100 | Hybrid pool | Delta |
|---:|---:|---:|---:|
| 0 | 99.4 | 99.4 | +0.0 |
| 10 | 99.4 | 99.4 | +0.0 |
| 100 | 99.4 | 99.4 | +0.0 |
| 1000 | 93.6 | 96.3 | +2.7 |
| 10000 | 88.2 | 91.8 | +3.6 |

Table 6 top (individual recall, %).

| Distractors (s) | SQ All | Hybrid All | Delta All |
|---:|---:|---:|---:|
| 0 | 98.8 | 98.9 | +0.1 |
| 10 | 98.8 | 98.9 | +0.1 |
| 100 | 98.8 | 98.9 | +0.1 |
| 1000 | 87.8 | 92.0 | +4.1 |
| 10000 | 78.0 | 86.2 | +8.2 |

Table 6 bottom (all-gold coverage, %).

Merging comparison at 10,000: fixed-quota merging gives 86.2 all-gold coverage versus 80.5 (max-score) and 78.2 (mean-score); see Appendix H.

## Routing results on the 10-task subset (Table 7)
**Covers:** Table 7; no-extra-skills reference; implicit routing and explicit preselection at 1,000 irrelevant skills

Table 7 reports percentages; all rows except the first use 1,000 irrelevant skills. Load Rec. is loaded-skill recall; Zero is the zero-load rate; All-gold is the share of runs that load or select every golden skill.

| Setting | Load Rec. | Zero | All-gold |
|---|---:|---:|---:|
| No extra skills | 73.5 | 5.6 | 52.2 |
| Implicit routing, 1,000 irrelevant skills — Original | 18.6 | 62.2 | 6.7 |
| Implicit routing, 1,000 irrelevant skills — Masked | 63.9 | 23.6 | 49.4 |
| Implicit routing — Plan-first prompt | 44.6 | 15.7 | 25.8 |
| Explicit preselection, 1,000 irrelevant skills — LLM | 50.4 | 10.0 | 30.0 |
| Explicit preselection, 1,000 irrelevant skills — RAG | 56.4 | 21.6 | 29.5 |
| Explicit preselection, 1,000 irrelevant skills — Hybrid | 61.1 | 11.1 | 38.9 |

## Why agents are lost in implicit routing: setup
**Covers:** Section 4 / 4.1 Experimental setup

- Uses a 10-task subset at 1,000 irrelevant skills (Appendix C) and three open-weight models.
- Tests two interventions, each run three times per model:
  - Masked: keeps every distractor slot but replaces name, description, and location with `<mask>` placeholders of approximately the original length.
  - Plan-first prompt: keeps metadata intact but instructs the agent to consider skills before execution.
- Table 7 adds the no-extra-skills reference and preselection-plus-execution on the same subset.
- Field-level variants mask only names, descriptions, locations, or names plus locations; each runs once per task and model and is compared with a single run of the original condition, with full masking as the three-run reference.
- In every variant, golden-skill metadata stays readable (prompts in Appendix L.5).

## Results and discussion: semantic interference
**Covers:** Section 4.2 Results and discussion

- Claim: skill metadata creates semantic interference.
- Masking keeps the context long, yet largely restores no-extra-skills loading (63.9% vs. 73.5% recall) and cuts the zero-load rate from 62.2% to 23.6%; it is competitive with the strongest preselection row (61.1%).
- Because the slots and approximate length are preserved, the gain is not an artifact of a shorter context.
- Interpretation stated in chunk: long metadata alone does not cause routing collapse; the failure appears when distractors carry meaningful descriptions that look like plausible alternative actions.
- Claim: descriptions dominate the field-level effect; masking only descriptions raises loaded-skill recall to 63.3%, close to full masking (63.9%).

## Field-level masking (Table 8)
**Covers:** Table 8

Avg. loaded is the mean number of skills loaded; ZeroLoad and Load Rec. are percentages. The first five rows use one run per task and model; full masking is the three-run reference.

| Setting | Avg. loaded | ZeroLoad | Load Rec. |
|---|---:|---:|---:|
| Original metadata | 0.50 | 60.0 | 18.3 |
| Mask names | 0.93 | 40.0 | 43.7 |
| Mask descriptions | 1.17 | 23.3 | 63.3 |
| Mask locations | 0.90 | 36.7 | 47.5 |
| Mask names + locations | 1.10 | 36.7 | 51.7 |
| Mask all distractor (reference) | 1.26 | 23.6 | 63.9 |

## Coverage and latency trade-offs of preselection
**Covers:** Coverage and latency discussion; Appendix J and Table 31 references

- Fixed preselection can omit skills that become necessary later.
- As distractors grow from 10 to 1,000, average golden skills exposed to the executor fall from 2.21 to 1.78 for LLM preselection, from 2.38 to 1.85 for RAG, and from 2.21 to 1.97 for hybrid preselection, compared with 2.52 when all golden skills are visible (Appendix J).
- Coverage alone does not determine success: at 1,000, RAG exposes more golden skills than LLM preselection but reaches lower Pass@3 (46.5% vs. 51.6%), suggesting that which skills survive selection also matters.
- Preselection adds latency before execution even when it saves tokens: from 10 to 1,000 distractors, median routing time rises from 8 to 19 seconds for LLM preselection and from 33 to 41 seconds for hybrid preselection, which makes two LLM calls (Table 31).
- RAG needs no LLM call; because all skills and task instructions were embedded in a batch before the experiments, its preselection reduces to a similarity lookup, so no separate latency is reported for it.
- Stated conclusion: preselection is a useful mitigation rather than a complete solution, and its benefit must be weighed against coverage loss and response time.

## Failure cases: verbatim plan excerpts
**Covers:** Case 1 and Case 2

Case 1: planned but not loaded. Task/model: adaptive-cruise-control, GLM-5.

> "Let me load the relevant skills first: 1. pid-controller – For implementing PID control loops; 2. vehicle-dynamics – For vehicle motion simulation and cruise control modes; 3. simulation-metrics – For calculating performance metrics."

Actually loaded: pid-controller. Missed: vehicle-dynamics, simulation-metrics. The run fails.

Case 2: no skill plan. Task/model: data-to-d3, MiniMax M2.5.

> "Explore the input data files; set up the output directory; copy the input data; download D3.js v6; create the visualization with bubble chart and data table; add interactive features."

Actually loaded: none. Missed: d3-visualization. The run fails.

**Covers:** Tables 6–8 and Section 4–4.2 (10-task subset; 0–10,000 irrelevant-skill scale; masking, plan-first, and preselection conditions)
