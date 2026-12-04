[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Train-Test Decontamination: Flagged and Exact Excluded Matches
**In one sentence:** The paper quantifies train-test overlap with flagged vs exact-excluded counts (e.g. ScienceQA 2,598 flagged / 1,596 exact) and shows document-overlap contamination is tiny and score-insensitive, then releases weights, code, and 109 curated datasets with provenance and exclusion lists.
## Key points
- Flagged means a page or normalized query (≥30 characters) match; exact means a record pairs both a matching test query and one of its relevant pages.
- Across listed tasks, 47,190 records were flagged and 5,624 were exact-excluded, including ScienceQA (2,598 / 1,596) and EDIS (7,004 / 1,464).
- Document scan covers all 26 document training sets (2.67M records, 4.06M page images) against 24 MMEB-V2 VisDoc tasks (12,590 queries) and 8 public ViDoRe V3 datasets (2,419 English queries).
- Only 9 training records reproduce 8 VisDoc test items, and all 17 document sets added in the final recipe were proactively filtered (0 matches).
- Removing the 8 exact VisDoc items without retraining shifts OpenEmbed-2B from 80.482 to 80.478 and baselines by at most 0.02.
- On ViDoRe V3, excluding either the 7 touched queries or the 25 shared pages shifts 8-dataset means by at most 0.04 while preserving the +8.2 stage-2 gain on finance (fr).
- Release spans 0.8B–9B weights under CC BY-NC 4.0 plus training/evaluation code under Apache-2.0, with unified records, cached teacher embeddings for all 75 distilled sets, and contamination exclusion lists for all 109 curated datasets.
---
## Flagged vs exact (excluded) counts by test task
**Covers:** chunk table "Test task(s) Flagged Exact (excluded)"

| Test task(s) | Flagged | Exact (excluded) |
|---|---|---:|
| ScienceQA | 2,598 | 1,596 |
| EDIS | 7,004 | 1,464 |
| MSCOCO i2t | 872 | 824 |
| Wiki-SS-NQ | 799 | 779 |
| VisualNews i2t | 1,679 | 724 |
| SUN397 | 185 | 184 |
| 9 more tasks | 10,026 | 53 |
| 14 tasks with no exact item | 24,027 | 0 |
| All listed tasks | 47,190 | 5,624 |

## K.2 Document overlap: scope and matching
**Covers:** K.2 scope and matching

- Scope: "We scan all 26 document training sets (2.67M records, 4.06M page images) against the 24 MMEB-V2 VisDoc tasks (12,590 queries) and 8 public ViDoRe V3 datasets (2,419 English queries), achieving 99% page recall"
- Recall detail: 99% "on re-encoded, resized, or grayscale copies (96% at 2% crop)."
- Verbatim rule: "Records matching any evaluation corpus page or normalized query (≥ 30 characters, supplemented by an unthresholded text check) are flagged; records pairing both a matching test query and one of its relevant pages are exact."

## VisDoc findings
**Covers:** K.2 VisDoc paragraph

- "Across earlier benchmark training splits, 9 records reproduce 8 VisDoc test items (Tab. S25): 6/816 VisRAG ArxivQA queries and 1/1,646 TAT-DQA queries in the 7,609-row ColPali subset, plus two DocVQA records reproducing query 4."
- "All 17 document sets added in our final recipe were proactively filtered against VisDoc test pages and queries during construction (0 matches)."
- "Another 2,863 flagged records share a corpus page or generic question template without reproducing a test item (including 12 VisDoc pages paired with distinct questions); DocBank and Docmatix have zero page overlap."

## Table S25: Training records matching document evaluation tasks
**Covers:** Table S25

> "Table S25. Training records matching document evaluation tasks (unlisted tasks have zero matches). Flagged: page or normalized text (≥ 30 chars) match. Exact: verified test query–page pairs (records) and unique reproduced test items (items)."

| Task | Queries | Flagged records | Exact records | Exact items |
|---|---|---:|---:|---:|
| MMEB-V2 VisDoc | | | | |
| VisRAG-Ret-Test-ArxivQA | 816 | 130 | 6 | 6 |
| VisRAG-Ret-Test-ChartQA | 63 | 14 | 0 | 0 |
| VisRAG-Ret-Test-InfoVQA | 718 | 6 | 0 | 0 |
| VisRAG-Ret-Test-MP-DocVQA | 591 | 99 | 0 | 0 |
| arxivqa | 500 | 5 | 0 | 0 |
| docvqa | 451 | 2,556 | 2 | 1 |
| infovqa | 494 | 20 | 0 | 0 |
| syntheticDocQA healthcare industry | 100 | 1 | 0 | 0 |
| tatdqa | 1,646 | 41 | 1 | 1 |
| all 24 tasks | 12,590 | 2,872 | 9 | 8 |
| ViDoRe V3 | | | | |
| energy (fr) | 308 | 27 | 0 | 0 |
| finance (fr) | 320 | 4 | 0 | 0 |
| all 8 datasets | 2,419 | 31 | 0 | 0 |

## ViDoRe V3 and score sensitivity
**Covers:** K.2 ViDoRe V3 and score sensitivity paragraph + Table S26

- "No exact ViDoRe V3 test items occur in training, though 31 French vdr-multilingual records share 25/19,252 public-report pages in energy (fr) and finance (fr) paired with different questions, touching 7 test queries (5 in energy, 2 in finance)."
- "Rescoring frozen models without the 8 exact VisDoc items shifts OpenEmbed-2B from 80.482 to 80.478 and baselines by at most 0.02; on ViDoRe V3 (Tab. S26), excluding either the 7 queries or the 25 shared pages shifts 8-dataset means by at most 0.04 while preserving the +8.2 stage-2 gain on finance (fr) (Sec. C.1)."

> "Table S26. ViDoRe V3 (graded nDCG@10) rescored without retraining after excluding either the 7 queries referencing a shared page (queries out) or the 25 shared pages from the corpus (pages out)."

|  | Full | Queries out | Pages out |
|---|---:|---:|---:|
| OpenEmbed-2B | 56.85 | 56.87 | 56.84 |
| stage 1 | 52.83 | 52.87 | 52.83 |
| WeMM-2B | 55.28 | 55.29 | 55.27 |
| Qwen3-VL-2B | 55.96 | 55.98 | 55.96 |
| final − stage 1, 8 datasets | +4.02 | +4.00 | +4.02 |
| final − WeMM-2B, 8 datasets | +1.58 | +1.58 | +1.57 |
| final − Qwen3-VL-2B, 8 datasets | +0.89 | +0.89 | +0.88 |
| final − stage 1, French documents (3) | +5.24 | +5.19 | +5.23 |
| final − stage 1, energy (fr) | +4.52 | +4.32 | +4.46 |
| final − stage 1, finance (fr) | +8.18 | +8.24 | +8.19 |

## L. Release and licensing
**Covers:** Section L + Table S27

- "We release model weights from 0.8B to 9B under CC BY-NC 4.0 alongside training and evaluation code and configurations under Apache-2.0 (Tab. S27)."
- "For all 109 curated datasets, we release unified processed records with per-record provenance, cached teacher embeddings (for all 75 distilled sets), sampling weights, license metadata, and contamination exclusion lists."
- "The open-weight base models and both teachers are already public under Apache-2.0; their upstream pre-training assets are outside our scope."

> "Table S27. Post-training materials released across multimodal embedding models. ✓: released; ◦: partial (KD: judge scores only); adapt.: fine-tuning examples only; ✗: not found on official pages (as of November 2026); –: not applicable (closed API). Data: processed training records, annotations, and pairs sufficient to reconstruct training inputs (a list of dataset names alone does not qualify); Train: training code and recipe; Eval: evaluation code; KD: cached teacher embeddings."

| Model | Data | Train | Eval | KD | Weights |
|---|---|---|---|---|---|
| VLM2Vec-V2 | ✓ | ✓ | ✓ | ✗ | ✓ |
| UniME-V2 | ✓ | ✓ | ✓ | ◦ | ✓ |
| Qwen3-VL-Embedding | ✗ | ✗ | ✓ | ✗ | ✓ |
| WeMM-Embedding | ✗ | ✗ | ✓ | ✗ | ✓ |
| Nemotron 3.5 Embed [82] | ✗ | adapt. | ✓ | ✗ | ✓ |
| Gemini Embedding 2 [96] | ✗ | ✗ | – | – | ✗ |
| Amazon Nova Multimodal Embeddings [88] | ✗ | ✗ | – | – | ✗ |
| Voyage Multimodal 3.5 [108] | ✗ | ✗ | – | – | ✗ |
| Seed1.6-Embedding [7] | ✗ | ✗ | – | – | ✗ |
| OpenEmbed (ours) | ✓ | ✓ | ✓ | ✓ | ✓ |

- "Nemotron 3.5 Embed releases an adaptation pipeline [83] with representative configurations, without the post-training records or exact configurations of its released checkpoints."

### Source terms and data distribution
- "A release manifest documents upstream terms and distribution modes for every dataset (Tab. S23): among the 109 curated sets, 48 are permissive or our own annotations, 14 provide open annotations over third-party images, 21 carry non-commercial, research-only, or redistribution restrictions, and 26 state no license."
- "Released records preserve exact training pairs, hard negatives, and filtering decisions so users need not re-clean or re-pair data (for MS MARCO, Quora, and Pico-Banana, loaders hydrate texts from official releases via source IDs)."
- "Images are distributed directly where terms permit and otherwise fetched from pinned upstream sources by automated loaders with bounding-box cropping and SHA-256 verification."
- "Records derived from NC or NS sources carry research-use restrictions, and we honor takedown requests."

### Web pool and reproduction
- "For the 13 web-pool datasets used in 9B stage 1, we release image IDs, source URLs, alt-texts, recaptions, and Gemma 4 synthetic captions and questions without redistributing web images."
- "End-to-end training is reproducible from the released records, image assets and loaders, cached teacher embeddings, and TPU configurations (Sec. I), subject to upstream URL availability for the 9B web pool and minor source re-encoding differences."

**Covers:** chunk 22-test-task-s-flagged-exact-excluded-scienceqa.md (flagged/exact table, K.2 Document overlap with Tables S25–S26, L. Release and licensing with Table S27); plan.md slug 22-test-task-s-flagged-exact-excluded-scienceqa → 22-train-test-decontamination.md
