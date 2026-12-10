> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Statistical Inference Procedures (C.6)
**In one sentence:** All reported tests and intervals use paired resampling that respects benchmark structure — source-stratified question resampling for MemoryAgentBench and whole-episode resampling for MEME — with Cochran's Q / McNemar for coverage, bootstrap sign tests for utilization, and Holm correction over 21 pairwise comparisons per benchmark–metric family.
## Key points
- All procedures operate on paired outcomes from completed conditions, with the resampling unit following benchmark structure and keeping repeated judgments of each answer together.
- Reported intervals cover question/episode sampling uncertainty conditional on observed reader and semantic-judge outputs, store builds, and sufficiency labels, including those from the deterministic MEME verifier.
- MemoryAgentBench coverage omnibus uses Cochran's Q on seven paired binary sufficiency outcomes followed by exact paired McNemar tests, with intervals from 50,000 source-stratified paired bootstrap samples.
- Because utilization has a system-specific denominator, its omnibus and pairwise tests instead use a centered max-range bootstrap and two-sided bootstrap sign tests.
- MemoryAgentBench resampling shares question indices across systems within each of 14 sources; MEME resampling resamples 100 whole episodes with shared indices across systems, including all questions and before/after pairs, using 50,000 replicates.
- Holm adjustment is applied over the 21 pairwise comparisons within one benchmark–metric family; retrieval-design ablations instead use 20,000 paired source-stratified resamples with Holm correction and capability-weighted (not pooled) source scores, comparing final-k against default k = 15.
- Complete-store contrasts use 20,000 paired bootstrap replicates of 100 episodes (keeping all questions and both phases together), recompute the six-task macro-average in both conditions and their difference, and take the 2.5th/97.5th percentiles as pointwise intervals without multiplicity correction.
---
## General setup
**Covers:** Appendix C.6, general paragraph (p. 37)

All procedures below operate on paired outcomes from completed conditions. Verbatim scope:

> "The resampling unit follows the benchmark structure and keeps repeated judgments of each answer together. Reported intervals cover question/episode sampling uncertainty conditional on the observed reader and semantic-judge outputs, store builds, and sufficiency labels, including those from the deterministic MEME verifier."

## Coverage and utilization
**Covers:** Appendix C.6, "Coverage and utilization" (Table 25; Section 5 omnibus tests)

- Table 25 gives the four omnibus tests underlying Section 5.
- MemoryAgentBench coverage: Cochran's Q on the seven paired binary sufficiency outcomes, followed by exact paired McNemar tests; intervals use 50,000 source-stratified paired bootstrap samples.
- Utilization: because it has a system-specific denominator, omnibus and pairwise tests use a centered max-range bootstrap and two-sided bootstrap sign tests.
- Resampling alignment: MemoryAgentBench shares question indices across systems within each of the 14 sources; MEME resamples 100 whole episodes with shared indices across systems, including all questions and before/after pairs from each sampled episode, with 50,000 replicates.
- Multiplicity: "In every case, Holm adjustment is applied over the 21 pairwise comparisons within one benchmark–metric family."

## Retrieval-design ablations
**Covers:** Appendix C.6, "Retrieval-design ablations" (Section 4.3)

- 20,000 paired, source-stratified bootstrap resamples with Holm correction, as reported in Section 4.3.
- Source scores are recomputed under the benchmark's capability-weighting scheme rather than pooling all questions.
- Final-k intervals compare each condition with the default k = 15; capability-specific contrasts use their stated task family.

## Complete-store contrasts
**Covers:** Appendix C.6, "Complete-store contrasts" (Figure 5 aligned scores)

- For each contrast, 20,000 paired bootstrap replicates sample 100 episodes with replacement, keeping all questions and both phases of an episode together.
- Each replicate recomputes the six-task macro-average in both conditions and then their difference; the 2.5th and 97.5th percentiles give the interval.
- The R − C intervals use the same after-phase scores as Figure 5; the C − N intervals use those same complete-store scores and the aligned Native scores.
- These are pointwise intervals, without multiplicity correction, conditional on observed reader and judge outputs and store builds.
- RAG Native aggregates three judge calls, while its complete-store and raw controls use one.
- Question identities and after-phase scores are aligned across compared conditions; the original random seeds for the R − C bootstrap are unavailable, so new resamples may yield slightly different interval endpoints.

## Chunk tail: reproducibility / benchmark-description lead-in
**Covers:** Appendix D–D.1.4 lead-in text included in this chunk extraction (pp. 38–39)

- This chunk extraction continues into Appendix D ("Experimental Implementation and Reproducibility") and D.1 benchmark descriptions (LoCoMo 10-conversation / 1,540 questions; LongMemEval-S 500 examples; MEME 32k-token distractor condition with 100 episodes and 1,188 phase-specific questions; MemoryAgentBench 2,071 questions from 14 sources).
- Detail on those benchmarks belongs to their dedicated wiki pages; they are noted here only because they are physically present in this chunk's text.
