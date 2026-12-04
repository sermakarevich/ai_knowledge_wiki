# Plan — OpenEmbed: A Family of Frontier Multimodal Embedding Models with Open Data, Code, and Weights

Source: https://arxiv.org/abs/2612.02432
Type: Paper

| Chunk slug | Wiki page | Covers |
|---|---|---|
| 01-openembed-a-family-of-frontier-multimodal | 01-overview-and-frontier-claims.md | Paper framing, MMEB-V2 headline results, and fully-open post-training contributions |
| 02-infographicsvqa-page-target-answer-omitted | 02-unified-query-target-format.md | Unified retrieval-pair format with InfographicsVQA page-target example |
| 03-out-of-distribution-ood-we-build-same-source-tra | 03-training-data-coverage-and-sampling.md | Curated 109-dataset mixture, same-source OOD coverage, web pool, and sampling weights |
| 04-4-single-modality-queries-and-targets-query | 04-eight-retrieval-formats.md | Single encoder serving eight query-target modality formats with qualitative examples |
| 05-held-out-vidore-v3-and-mieb | 05-evaluation-protocol.md | MMEB-V2 / held-out ViDoRe V3 / MIEB setup, error bars, and noise threshold |
| 06-7-5-2-how-should-the-vision | 06-vision-tower-adaptation.md | Vision-tower adaptation study (LoRA vs frozen vs full fine-tuning) |
| 07-8-passes-public-benchmark-results-for | 07-api-and-industry-comparison.md | Comparison against public commercial API benchmark results (Gemini, Nova, Voyage) |
| 08-9-18-matt-deitke-christopher-clark | 08-references-part-1.md | Bibliography entries around Deitke/Clark citation block |
| 09-10-puter-vision-and-pattern-recognition | 09-references-part-2.md | Bibliography entries around CVPR citation block |
| 10-11-zhang-sheng-shen-and-yong | 10-references-part-3.md | Bibliography entries around Zhang/Shen citation block |
| 11-12-parekh-jordi-pont-tuset-garrett-tanzer | 11-references-part-4.md | Bibliography entries around Parekh/Pont-Tuset citation block |
| 12-13-21-26-reasoning-enriched-edits-in | 12-supplementary-edits-and-details.md | Supplementary reasoning-enriched edits and supporting details |
| 13-b-complete-results-on-mmeb-v2-table | 13-appendix-b-mmeb-v2-full-results.md | Appendix B complete MMEB-V2 per-task results |
| 14-cat-task-split-qwen3-vl-2b-wemm-2b-qwen3-vl-8b | 14-per-task-model-comparison.md | Per-category task-split comparison across Qwen3-VL / WeMM baselines |
| 15-20-table-s5-vidore-v3-graded | 15-vidore-v3-graded-results.md | Table S5 ViDoRe V3 graded nDCG results |
| 16-vidore-v2-ndcg-10-docci-test-r-1 | 16-vidore-v2-and-docci-results.md | ViDoRe V2 nDCG and DOCCI test recall results |
| 17-setting-cls-vqa-ret-grd-overall | 17-ablation-settings-by-task-group.md | Ablation settings broken down by CLS / VQA / RET / GRD groups |
| 18-10-5-0-5-10-15 | 18-ablation-delta-plots.md | Ablation delta plots (numeric figure chunk, exact axes TBD by wiki worker) |
| 19-g-negative-results-and-vision-tower-swap | 19-appendix-g-negative-results.md | Appendix G negative results and vision-tower swap experiment |
| 20-table-s19-system-throughput-on-a | 20-system-throughput.md | Table S19 system throughput measurement |
| 21-dataset-sig-records-pairs-lic-dataset | 21-dataset-license-manifest.md | Full dataset manifest: records, pairs, license, and distribution mode |
| 22-test-task-s-flagged-exact-excluded-scienceqa | 22-train-test-decontamination.md | Train-test overlap filtering with flagged/excluded exact matches (e.g. ScienceQA) |
