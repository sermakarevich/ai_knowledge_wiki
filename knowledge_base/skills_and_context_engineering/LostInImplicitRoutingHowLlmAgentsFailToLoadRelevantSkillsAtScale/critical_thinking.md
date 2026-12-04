> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: Lost in Implicit Routing: How LLM Agents Fail to Load Relevant Skills at Scale
## Claims vs. evidence
- Core collapse claim is strongly evidenced on fixed tasks and golden skills.
- Loaded-skill recall falls 73.6% to 27.4% as irrelevant skills grow 0 to 1,000.
- Zero-load rate rises 9.3% to 51.6% over the same scale range.
- Average skills loaded fall 1.72 to 0.66, confirming under-loading, not substitution.
- Loaded precision stays high (76–89% open-weight; up to 100% proprietary).
- Non-golden loads are rare (2.32%) and above-threshold alternatives rarer (0.95%).
- Same models still select golden skills at 73.9% recall when routing is the sole task.
- Per-model implicit-vs-explicit gap is stark (e.g. GLM-5 loads 20.9%, selects 82.5%).
- Semantic-interference claim is supported by masking on the 10-task subset.
- Masking descriptions alone restores recall to 63.3% vs. 63.9% full masking.
- Baseline on that subset is only 18.6% recall with 62.2% zero-load.
- Masking names (43.7%) or locations (47.5%) helps materially less.
- Instruction-interference claim is supported by plan-first vs. isolated selection.
- Plan-first planned recall is 39.9% vs. 70.6% for isolated LLM preselection.
- Figure 5 traces show planned skills going unloaded before failure.
- Mitigation claim is quantified: LLM preselection lifts recall 53.3% to 73.0% at 100 skills.
- Hybrid reaches 67.1% recall at 1k and 55.2% at 10k distractors.
- Routing cuts agent input from 1952k to ~500k total tokens at 1k skills.
- Caveat: numbers mix aggregates (86-task, 82-task, 10-task, 37-task slices).
- So cross-section comparisons are directional, not exact.
## Genuinely new vs. repackaged
- New: skill-keep protocol (Ss = G ∪ Ds) holding goldens fixed while scaling distractors.
- New: routing-health metrics as first-class citizens alongside Pass@3.
- Loaded recall, zero-load rate, and all-gold coverage expose failure Pass@3 hides.
- New: empirical split of semantic vs. instructional interference via ablations.
- New: scale-conditioned router ranking (LLM ~100 skills, hybrid ~1k–10k).
- New: quota aggregation beating max/mean merging on all-gold coverage at 10k.
- Repackaged: progressive-disclosure fragility echoes lost-in-the-middle findings.
- Repackaged: "task success masks system failure" parallels long-context literature.
- Repackaged: hybrid RAG-plus-LLM pipeline is standard retrieval practice.
- Its novelty is evaluation as interference reducer, not architecture.
## Weaknesses and blind spots
- Masking rests on a 10-task subset with fewer repetitions than full masking.
- Field-level contrasts establish ordering only, not equivalence.
- Proprietary check covers 37 tasks and not every routing setting.
- Frontier-model "same collapse" is a consistency signal, not a second benchmark.
- Proprietary Pass@3 looks stable (Claude ~60) while recall still collapses (81.3% to 30.9%).
- Golden counts skew low: 26 of 82 tasks need a single skill.
- Distractors are non-duplicates by construction, unlike real versioned libraries.
- Similarity screening finds plausible, not interchangeable, alternatives.
- Near-duplicate loads (pdf-reader for pdf) concentrate at 1k but are underexplored.
- Preselection coverage loss is real: goldens exposed fall 2.52 to 1.78–1.97 at 1k.
- RAG exposes more goldens yet scores lower Pass@3 than LLM preselection.
- So selection quality, not coverage alone, drives task success.
- Cost accounting is partial: RAG embeddings are precomputed, hiding online cost.
- Latencies are serving-dependent medians with no end-to-end speedup claim.
- Fixed preselection can omit later-needed skills, with no dynamic re-routing tested.
- Description "dual roles" is behavioral inference, not internal measurement.
## Applicability
- Rule: above ~100 installed skills, never expose full metadata to the executor.
- Insert an explicit routing stage capped at ~5 visible skills.
- Monitor recall and zero-load, not task success alone.
- Prefer LLM preselection at tens of skills, hybrid multi-query at hundreds–thousands.
- Expect RAG-only to be cheapest but lossy at 10k (recall 62.0% vs. hybrid 72.2%).
- Treat descriptions as executable surface: terse, trigger-precise wording.
- Audit distractor-heavy namespaces first; partition skills per domain.
- **Relevance to my work**
  - AI/ML engineering: add loaded recall, zero-load, all-gold to agent eval gates.
  - AI/ML engineering: block releases when routing metrics decay even if Pass@3 holds.
  - Agentic systems: implement preselector π(I, Ss) → compact P → executor pattern.
  - Agentic systems: use quota-aggregated multi-query pool (budget ~100, final k=5).
  - Elisity data platform: preselect connector and governance skills per task scope.
  - Elisity data platform: partition SQL, lineage, and PII-guard skills by domain.
  - Elisity data platform: apply description hygiene to cut semantic interference.
## What this changes
- Design default flips from implicit listing to explicit routing at scale.
- Skill scaling becomes a routing problem first, retrieval second.
- Eval practice must stratify by golden-count (≥4-golden naive recall is 14.8%).
- Per-task heatmaps matter because aggregates hide which workflows break first.
- Preselection is mitigation, not cure: hybrid recall still decays to 55.2% at 10k.
- Latency and coverage costs persist, leaving re-routing and curation open.
## Verdict
- Collapse result is credible, triangulated across models, scales, and ablations.
- Limits (subsets, partial costing, behavioral inference) bound but do not sink it.
- Prescription (capped preselection plus routing metrics) is cheap to pilot.
- Ignoring it risks silent skill-system failure behind stable task scores.
- **trial**
