> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# A Deviations from the plan
**In one sentence:** Every known departure from the pre-registered plans is listed with when it happened relative to the freeze and the held-out run and where its effect is reported, and because the ratio statistic and the headline-library choice were changed after the held-out results were seen, every main-study latency ratio is exploratory.

## Key points
- The plan named the ratio of median latencies as the main statistic but did not fix how rounds combine; the first reporting script, written after the freeze, used the mean over rounds of the log round medians, and it was replaced with the median over rounds after the held-out results showed slow rounds of the cascade, so both versions are reported and every main-study latency ratio is exploratory.
- At *f* = 0.99, the geometric means under the mean of logs are 1.33 on the large sets (ours faster by point estimate in 14 of 21 cells), 0.96 on the middle sets, 0.77 on the small sets and 0.96 overall, whereas with the median over rounds they are 1.97, 0.96 and 0.77, so the large-set advantage is smaller under the statistic first used.
- The median over rounds absorbs a single slow round, but in 29 of the authors' points (all GCSN-1M, in the generator comparison) at least half of the rounds are slow, and the reported median is then a slow value; the difference between the two statistics comes from the slow rounds, which only the cascade has.
- The reporting scripts (`analyze.py`, `merge_results.py`, `paperlib.py`, `mem_patch.py`, `mktex.py`, `figures.py`) were written after the freeze and two of their rules changed after the held-out results were seen (the ratio statistic and the choice of the headline library); they call the frozen quality and statistics code and are released with the data so every table can be checked against the raw records.
- Planned analyses that did not run include variation between independent builds, isolated build-cost runs, the first 100 cold queries, the memory split into anonymous and file-backed pages with the huge-page backing, and dTLB counters; native-only timing, the shipped default and stage clocks ran only after the freeze, while tail latencies and recall@10 are computed from the held-out records.
- In the main study no arm removes the int8 stage because the *H* = *C* arm still computes and sorts the int8 scores; the post hoc bypass in Section 6.3 measures removing it on the replication sets.
- Table 8 records 2,493 held-out jobs re-run after a machine time limit with the same frozen code, and 52 of 73 frozen points at *f* = 0.99 that are configurations the product does not run because the pipeline comparison runs below the product's stage-1 floor; Table 9 records that the MS MARCO self-match rule removes one passage for 814 of 6,980 queries but that, with the rule off, no top-10 list, selection or test result changes.

---
## A.1 The ratio statistic of the main study

> "We replaced it with the median over rounds _after_ the held-out results showed slow rounds of our cascade (Section 5.4). The choice is post hoc, so we report both, and every main-study latency ratio is exploratory."

| Statistic at *f* = 0.99 | Large sets | Middle sets | Small sets | Overall |
|---|---|---|---|---|
| Mean over rounds of the log round medians (first reporting script) | 1.33 | 0.96 | 0.77 | 0.96 |
| Median over rounds (replacement) | 1.97 | 0.96 | 0.77 | — |

Under the mean of logs, ours is faster by point estimate in 14 of 21 cells on the large sets. The large-set advantage is smaller under the statistic first used, and "[t]he difference comes from the slow rounds, which only our cascade has." The median over rounds absorbs a single slow round, but in 29 of our points (all GCSN-1M, in the generator comparison) at least half of the rounds are slow, and the reported median is then a slow value (Appendix F). The overall figure for the median-over-rounds statistic is not stated in this chunk.

## A.2 Planned analyses that did not run

- Native-only timing, the shipped default and stage clocks ran only after the freeze (Section 6.1, Appendix F).
- Tail latencies and recall@10 are computed from the held-out records (Sections 4 and 7.4).
- Did not run: variation between independent builds, isolated build-cost runs, the first 100 cold queries, the memory split into anonymous and file-backed pages with the huge-page backing, and dTLB counters.
- In the main study no arm removes the int8 stage (the *H* = *C* arm still computes and sorts the int8 scores); the post hoc bypass of Section 6.3 measures it on the replication sets.
- Table 9 lists the not-run items again as: two build seeds, isolated build-cost runs, first-100 cold queries, page-policy arms, dTLB counters (Appendix A.2).

## A.3 Status of the reporting scripts

The reporting scripts (`analyze.py`, `merge_results.py`, `paperlib.py`, `mem_patch.py`, `mktex.py`, `figures.py`) were written after the freeze, and two of their rules changed after the held-out results were seen (the ratio statistic and the choice of the headline library; Table 8). They call the frozen quality and statistics code. They are released with the data so that every table can be checked against the raw records. The freeze record covers the harness, plans and set definitions, but also files unrelated to this study, and it does not hold binary hashes; those are in each machine's build record.

## Table 8: Deviations of the main study

"Before freeze" changes used dev data only.

| Deviation | When | Effect and where reported |
|---|---|---|
| Our pipeline-comparison grid widened (*S*1 = 1500, 2000, 3000), because GCSN-1M with bge reached 99% only at the grid's top | Before freeze, after the first dev sweep | Frozen points at these values: GCSN-1M–bge at *f* = 0.99 on all AWS CPUs, GCSN-140k–bge at 0.995, one FiQA point; library effort grids were not widened (IVF probes and ScaNN leaves were, for coverage) |
| Warm page cache added before each job; only our pipeline-comparison and all generator-comparison dev jobs rerun | Before freeze | Library dev selection in the pipeline comparison uses the first sweep; held-out uses the warm protocol for every system |
| Our pipeline comparison runs below the product's stage-1 floor (a bench-only override) and ties *ef* to *S*1 | Declared before freeze | 52 of our 73 frozen points at *f* = 0.99 (counted per CPU, set and model) are configurations the product does not run (Appendix B.6) |
| Freeze record rewritten after a run-script change | Before any held-out job | File hashes unchanged (commit `f9e04955`); record at `ab48ad61` |
| EPYC Milan VM and M3 Max: points borrowed from the AMD and Graviton4 shortlists; *R* from their own A/A runs (10 and 4) | After freeze | Secondary rows; not comparable with the AWS geometric means (Section 8.1) |
| EPYC Milan VM GCSN-1M: only DiskANN ran (disk full) | Held-out run | EPYC Milan VM GCSN-1M left out of all tables |
| 2,493 held-out jobs re-run after a machine time limit (AMD FiQA–jina, AMD Quora–jina, Intel GCSN-140k–bge, Intel GCSN-140k–jina, Graviton4 GCSN-140k–jina, Graviton4 FiQA–CRE) | Held-out run, same frozen code | Complete records for every planned job (Appendix B.5) |
| Reporting code written after the freeze: `analyze.py`, `merge_results.py`, `paperlib.py`, `mem_patch.py`, `mktex.py`, `figures.py` | After the held-out run | See the next three rows |
| Ratio statistic: median over rounds with a bootstrap interval; the first reporting script used the mean of log round medians (Welch *t*) | Changed after the held-out results were seen (slow rounds of ours) | Both reported (Appendix A.1) |
| Headline library: first chosen as the fastest library meeting *f* on held-out; now the library fastest on dev | Changed after the held-out results were seen | Dev rule is the plan's; held-out rule not reported |
| Memory on Linux read from the right field; M3 Max memory not reported | After the held-out results | Appendix I |
| Primary pairs with dev power below 0.8 made descriptive (the plan's rule) | After the held-out results (the rule was not applied at first) | 2 pairs descriptive |
| Generator comparison: the shared screen and rescoring are bit-identical in output but run in our SIMD kernels for ours and in a scalar C++ path for the libraries; library graphs *M* = 32, ours *M* = 64 | Design, before freeze | Ratios with the rescoring difference removed by estimate (Appendix E); measured in Section 6 |
| Pipeline comparison: library refine is one harness routine, not each library's own; the library timer includes an unneeded query conversion | Design, before freeze | Appendix B.9; not measured separately |
| Post-freeze experiments: stage clocks in the generator comparison, *M* = 64 library graphs, our walk with fixed *ef*, page-fault counts, pipeline rerun on Quora and GCSN-1M with native-only clocks and the shipped default; harness changes add clocks and switches only (record `POSTFREEZE.json`) | After the held-out run | Sections 5.4 and 6.1, Appendix F, reported apart |

## Table 9: Deviations of the replication, and the post hoc analyses

Continued from Table 8.

| Deviation | When | Effect and where reported |
|---|---|---|
| Replication: CQADupStack files taken from the MTEB copy on Hugging Face (revisions recorded), because the BEIR server was too slow | Before any replication data | Same BEIR data; Section 5 |
| Replication: plan amended after two pre-run reviews (instance as the unit, equal effort grids, fault rule on the timed pass, joint quality bootstrap, stratified CQADupStack split) | Before any replication timing | `REPLICATION_PLAN.md` history |
| Replication: the first Intel and Graviton4 dev runs hit a 150-minute machine stop and were lost; the same dev jobs ran again in chunks; Intel and Graviton4 were selected and frozen after AMD | Dev phase, before any Intel or Graviton4 held-out job | Section 5 |
| Replication: the first freeze commit for Intel and Graviton4 (`397d2ba4`) left out the held-out plan files; machines started on empty plans (and, after a cloud API error was read as "no machines running", on a second launch) ran no job and were stopped | Before any Intel or Graviton4 held-out job | Freeze record completed at `08678b52`; every held-out job ran from it |
| Replication: the plan's self-match rule (meant for Quora) also applies to MS MARCO, whose query and passage ids share one number range; for 814 of 6,980 queries one passage is removed for every system and for exact search | In the plan | None of the removed passages is relevant to its query; with the rule off no top-10 list, selection or test result changes (Appendix H) |
| Replication: on CQADupStack every dev-fastest library was frozen at the lowest effort of the shared grid (50); a plan issue, not a departure | In the plan | Post hoc sweep below the grid: effort 40 qualifies for two of them, about 1.2× faster (Section 5) |
| Replication: retained-share bounds, the sensitivity with the dropped block and the dev quality–latency curves (`rep_describe.py`, `rep_pareto.py`) | After the held-out run | Descriptive; the pre-registered tests are unchanged (Section 5) |
| Main study: equal-settings ratios split by distance type; recall counted per distinct operating point | After the replication | Descriptive (Sections 4 and 6.1) |
| Post hoc, after the replication: MS MARCO self-match check, document-level and replication recall, code ablation (768-bit codes, rotation; quality only), mechanism check on the M3 Max (bucket queues against heaps, FAISS counting top-*k*; new search-only FAISS parameter, record `MECHFREEZE.json`), CQADupStack dev sweep below the effort grid, laptop example | After the replication | Descriptive (Sections 4, 5, 6.2 and 6.3, Appendix B.11) |
| Post hoc, after the replication (second set): the six replication tests with the index preloaded, the generator comparison with common SIMD kernels and a true int8 bypass, float16 refine for the libraries, `perf` profiles (record `POSTHOCFREEZE.json`); new product option `SS_HNSW_PRELOAD` and bench-only switches | After the replication | Descriptive (Sections 5.4, 6.2 and 6.3) |
| Not run: two build seeds, isolated build-cost runs, first-100 cold queries, page-policy arms, dTLB counters | — | Appendix A.2 |

**Covers:** Appendix A (A.1–A.3, Tables 8–9)
