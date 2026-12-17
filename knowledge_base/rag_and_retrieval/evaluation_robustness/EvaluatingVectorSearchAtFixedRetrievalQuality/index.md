---
type: index
title: "Evaluating Vector Search at Fixed Retrieval Quality: A Cross-Architecture CPU Benchmark of ANN Libraries"
description: "Index for a cross-architecture CPU benchmark comparing ANN libraries at a fixed retained share of exact-search quality, finding the authors' sweet-ANN cascade faster on large sets in pre-registered tests but jointly faster-and-non-inferior in only three of six pairs."
generated:
  by: claude/muse-ember-1.1
  at: 2026-12-17T09:51:18Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.14076
  - id: local-copy
    resource: source/source.md
tags:
  - vector-search
  - ann-benchmarks
  - retrieval-quality
  - cpu-benchmarking
---

# Evaluating Vector Search at Fixed Retrieval Quality: A Cross-Architecture CPU Benchmark of ANN Libraries

This folder presents a cross-architecture CPU benchmark that argues approximate nearest-neighbour indexes should be compared at the fastest setting retaining a fixed share of exact-search ranking quality, mainly 99%, rather than at a recall target. It applies that rule — development-query selection by a bootstrap lower bound, a hashed freeze, and timing only on held-out queries — to the authors' sweet-ANN binary cascade and sixteen index families from six libraries, from thousands to about one million vectors. The headline replication finds the cascade faster on all six single-query tests at 0.5M–1M vectors, but faster-and-non-inferior together in only three of six pairs, so the folder separates the durable protocol from the narrower, caveated speed claim.

## How to work through this (summary ~2 min → beginner ~5 min → intermediate ~10 min → expert ~10 min → wiki pages)

Start with [summary](summary.md) for the whole story, then [beginner](beginner.md) for plain-words definitions, [intermediate](intermediate.md) for the mechanisms and evidence in detail, and [expert](expert.md) for claims versus evidence, limitations, and applicability. Use the wiki pages below to dig into each part of the paper.

## Read This Folder

- [Summary](summary.md) — Two-minute overview: a human-readable TL;DR and a technical TL;DR, the problem and motivation, the five main ideas, key findings on recall failure, the pre-registered replication, the size-dependent main study and the mechanism checks, suggestions and future directions, and authors and institutions.
- [Beginner](beginner.md) — Plain-language walkthrough defining every term it uses in plain words, inline and in its jargon decoder: vector, embedding model, exact and approximate search, recall@10, development and held-out queries, latency, sign code, page cache, geometric mean, non-inferior, GiB and the rest. It explains the protocol and the cascade in plain steps, gives the replication ratios of 1.45–2.83 with a geometric mean of 2.25 and the three-of-six joint result, and notes scale, memory, build and page-cache limits.
- [Intermediate](intermediate.md) — Explanation for a working engineer: the fixed 99% retained-quality point guarded by a one-sided 97.5% cluster-bootstrap lower bound, development selection with a hashed freeze and fresh-data testing, the two-level generator-versus-pipeline comparison and admission ceiling, evidence that recall fails in both directions, replication caveats around the page-fault rule and the grid floor, the confounded size pattern, mechanism counters, and how to apply the protocol.
- [Expert](expert.md) — Critical assessment of claims versus evidence: the strongest contribution is the comparison protocol rather than sweet-ANN itself, what is genuinely new versus repackaged, weaknesses and blind spots including author conflict and provenance, the exploratory core, artefacts moving ratios by at least 1.2×, harness and tuning asymmetries, narrow scope and the page-cache hazard, applicability, and a verdict to adopt the protocol now and trial sweet-ANN only as a shadow candidate.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-introduction-and-fixed-quality-claim.md) | Introduction and the fixed-quality claim: because a recall target can both reject configurations that preserve final retrieval quality and accept configurations that miss it, indexes should be compared at the fastest configuration retaining mainly 99% of exact MRR@10 or nDCG@10, selected on development queries by a bootstrap lower bound and frozen before held-out queries run. |
| [02](wiki/02-related-work.md) | Related work: prior ANN benchmarks mainly ranking by recall against exact neighbours and by throughput or cost, alternatives to neighbour recall, indexes and quantisation, binary codes with rescoring, why search engines are not compared, and the paper's positioning on fixing a share of exact-search quality, development selection, freezing and fresh-data single-query latency. |
| [03](wiki/03-fixed-quality-protocol-and-systems.md) | Fixed-quality protocol and systems: every system compared at the fastest configuration that on development queries provably retains a fixed fraction, mainly 99%, of exact float32 search quality and is frozen before held-out timing, plus the cascade, the libraries, sets and machines, and the two-level generator and pipeline comparisons. |
| [04](wiki/04-recall-misjudges-retrieval-quality.md) | Recall misjudges retrieval quality in both directions, in theory by construction in Proposition 2 and in measurement on these sets, because recall counts how many exact neighbours a list keeps while quality depends only on where relevant documents land: low-recall code points keeping 99% quality, and fresh-set 0.9 and 0.95 gates still admitting failures and rejecting successes. |
| [05](wiki/05-pre-registered-replication-0-5m-to-1m-vectors.md) | Pre-registered replication at 0.5M–1M vectors on CQADupStack and MS MARCO across three cloud CPUs: design, frozen points and the grid floor, latency wins in six of six Holm-corrected tests at 1.45–2.83×, the page-fault rule and preloaded rerun, and quality non-inferiority in only three of six pairs, all on MS MARCO. |
| [06](wiki/06-why-the-binary-walk-is-faster.md) | Why the binary walk is faster, in a post hoc equal-settings analysis: FAISS and USearch binary HNSW 1.6–4.7× slower on the same codes, bucket queues accounting for about 15% of the M3 Max gap, far fewer instructions and branch misses per distance despite slightly more distances, common SIMD kernels in shared stages, the int8 screen, and wider 768-bit codes for small-budget quality. |
| [07](wiki/07-scale-regimes-7k-to-1m-vectors-and-costs.md) | Scale regimes from 7k to 1M vectors and costs in the exploratory main study: generator comparison, pipeline comparison by size band with large-set geometric mean 1.97 and small code sets 0.77, primary quality tests passing non-inferiority in 12 of 13 confirmatory pairs, and where the cascade loses on small sets and budgets, tail latency, page-cache dependence, memory and build cost. |
| [08](wiki/08-limitations-conclusion-and-availability.md) | Limitations, conclusion and availability: results hold only for the tested sets, models and CPUs up to 1M × 768-dimensional vectors, with exploratory code sets, machines and measurement, interfaces and configurations, engines and harness, and post hoc rules as limits, the conclusion at fixed exact-quality share, public release of records and scripts for reproduction without rerunning timing, and declarations. |
| [09](wiki/09-references.md) | References: the paper's bibliography of 50 numbered references grounding ANN and HNSW search, quantisation, Faiss, hnswlib and USearch, benchmarking statistics, and code-search datasets and embeddings, with no prose argument, tables or figures. |
| [10](wiki/10-deviations-from-the-plan.md) | Deviations from the plan: every known departure listed with when it happened relative to the freeze and the held-out run and where its effect is reported, the ratio statistic and headline-library choice changed after held-out results were seen making main-study latency ratios exploratory, planned analyses that did not run, and the status of the reporting scripts. |
| [11](wiki/11-protocol-details.md) | Protocol details fixing the datasets, models and exact-search ground truth, quality fractions, selection and the non-inferiority margin, timing and round protocol, five CPUs, and freeze-and-repair discipline behind the held-out comparisons, plus cascade build, kernel tuning and the stage-1 floor. |
| [12](wiki/12-stage-1-512-bit-sign-code.md) | Stage 1 uses a 512-bit sign code of the first 512 L2-normalised dimensions searched by Hamming distance, by exact scan up to a fixed 150,000-vector cap and by an adaptive HNSW walk above it, with kernel tuning and the stage-1 floor, library builds and interfaces, generator grid and efforts, pipeline departures from production, and the replication plan record and set construction. |
| [13](wiki/13-power-of-the-primary-comparisons.md) | Power of the primary comparisons: analytic power across the 15 primary pairs fixed on development data, at a true quality difference of 0 for δ = 0.005 ranging 0.59 to 1.00 with pairs below 0.8 descriptive, Holm conservatism from CPU-repeated quality comparisons, set construction, frozen points with development latency, the full replication tables and reproduction. |
| [14](wiki/14-pipeline-comparison-per-cell.md) | Pipeline comparison per cell: Tables 18–20 giving every main-study cell at f = 0.98, 0.99 and 0.995 as exploratory ratios of development-fastest-library latency to the authors' frozen-point latency, Table 21 naming the development-fastest library at f = 0.99, and ratios varying more between data sets than between CPUs and rising as the target loosens. |
| [15](wiki/15-generator-comparison-per-cpu.md) | Generator comparison per CPU: at C = 400, H = 100 and smaller declared effort one of the authors' two generators is fastest in all 34 of 34 CPU-and-set cells among generators keeping at least 99% of exact quality and in 21 of 21 AWS cells after removing the estimated scalar-rescoring difference, with the scalar estimate, every model, budget and effort, generator speed, the int8 screen, and Figure 6 and Tables 22–26. |
| [16](wiki/16-post-freeze-rerun-quora-and-gcsn-1m.md) | Post-freeze rerun on Quora and GCSN-1M and the slow rounds: at f = 0.99 the frozen cascade faster by point estimate in 13 of 15 cells with geometric-mean ratio 1.72, slow rounds clustering on a few instances with every post-freeze slow round carrying at least 12,306 major page faults, the main-study tail, and appendices on the code ablation, float16 refine, Hamming ties, document-level recall and the self-match check. |
| [17](wiki/17-memory-and-cold-start.md) | Memory and cold start: at 1M vectors the cascade uses more resident memory than most library points at 3.8 GiB on Intel, AMD and Graviton4, but has a shorter measured cold start at 3.5 s on Intel versus 4.1–23.8 s for the libraries, with the warning that the two measure different work and no conclusion drawn, plus method and Quora and GCSN-140k results. |
| [18](wiki/18-tuning-budget-and-build-cost.md) | Tuning budget and build cost: each system given its own declared development grid, up to 84 configurations per set and model for graph families with refine versus 11 for the cascade whose production defaults were tuned earlier on GCSN-7k development queries, the cascade's single-threaded 1M build longest in wall time at 20,303 s while eight library families exceed it in core-seconds at their largest configuration, and the common-kernels mechanism check per set. |

## Original Source

- Original paper: [Evaluating Vector Search at Fixed Retrieval Quality: A Cross-Architecture CPU Benchmark of ANN Libraries](https://arxiv.org/pdf/2612.14076) (arXiv).
- Local copy: [source/source.md](source/source.md).
