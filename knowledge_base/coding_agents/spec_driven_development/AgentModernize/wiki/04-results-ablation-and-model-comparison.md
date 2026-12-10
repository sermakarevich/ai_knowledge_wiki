> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Results: Ablation, BSG Quality, and Model Comparison
**In one sentence:** Feedback helps only selectively, the BSG captures most business rules (92.3% recall) while end-to-end preservation stays low so generation is the bottleneck, and the pipeline's advantage over single-prompt baselines disappears on stronger models.
## Key points
- Feedback helps selectively: it raises BER on S4 (0 to 25%), S6 (0 to 53.3%), and S7 (0 to 43.6%) where iteration-1 code had the correct endpoint shape but localized errors (a wrong constant, a missing branch), motivating regression-aware patching that reverts to the best iteration.
- Feedback degrades performance on S2 (75.8% to 12.1%) and S8 (28.9% to 0%) because the Validator's corrections introduced cascading regressions; on S2, fixing 2 rules broke 7 others.
- Baselines are not uniformly zero: SP-LLM achieves 48.9% on S8 (banking), where self-contained transaction types align with single-prompt generation, and CoT-LLM achieves 30.0% on S6 (pricing); gold-standard tests are scenario-specific, generated from each method's own API surface.
- The BSG achieves 92.3% mean recall and 90.2% precision, versus 23.0% end-to-end BER for AM with feedback, locating the bottleneck in code generation and structural alignment rather than extraction; BRI-to-BSG transfer is lossless.
- Per-scenario extraction varies: S1 and S6 have 100% recall but lower precision (48.0% and 80.0%) from additional plausible rules, while S5 has the lowest recall (76.9%), missing 3 SLA-tracking-threshold rules buried in nested conditionals.
- Qualitative results: S1 preserves the implicit suspended-account exemption (BR-004) with AM and SP-LLM both at 50.0%; S8 (held-out, authored post-freeze) gives SP-LLM 48.9% versus AM 0.0%; S3 scores 0.0% for all methods due to unwired multi-step orchestration.
- Model comparison shows the pipeline benefit is inversely correlated with model capability: with GPT-4o-mini AM (23.0%) beats SP-LLM (12.4%), but with GPT-4o SP-LLM (19.6%) beats AM (15.3%), and with GPT-5.3-codex SP-LLM (16.0%) beats AM (7.8%, non-zero on only 2/8 scenarios); costs are mini $5, GPT-4o $12, codex $18.
---
**Covers:** Chunk sections E–H plus Discussion, Threats to Validity, and Conclusion: selective feedback effects, non-zero baselines, RQ5 BSG quality and matching protocol, qualitative analysis, RQ6/RQ6b model comparison, BSG trust boundary, limitations, and validity threats.
## Selective feedback effects and baselines
The extraction-BSG-generation pipeline produces better initial code than single-prompt approaches even before feedback.
**Feedback helps selectively.** Adding feedback raises BER on S4 (0 to 25%), S6 (0 to 53.3%), and S7 (0 to 43.6%), where iteration 1 code had the correct endpoint shape but localized errors (a wrong constant, a missing branch). On S2 (75.8 to 12.1%) and S8 (28.9 to 0%), feedback degrades performance: the Validator's corrections introduced cascading regressions. This motivates regression-aware patching that reverts to the best iteration rather than always applying the latest patch.
**Baselines are not uniformly zero.** SP-LLM achieves 48.9% on S8 (banking), where the scenario's self-contained transaction types align well with single-prompt generation. CoT-LLM achieves 30.0% on S6 (pricing). The gold-standard tests are not too strict; they are scenario-specific, generated from each method's own API surface, and test for specific business rules that any correct implementation must satisfy.
## RQ5: BSG quality
Table VII evaluates the Behavioral Specification Graph as an intermediate representation by measuring how many gold-standard business rules are captured (recall) and what fraction of extracted rules correspond to real rules (precision).
**Matching protocol.** Extracted BSG rules and gold-standard rules use different phrasings, so matching was manual. For each scenario the primary annotator compared the extracted rule list against the gold-standard list side by side. A rule was a true positive if it referred to the same behavioral decision (same trigger, same effect) as a gold-standard rule regardless of wording. Gold-standard rules with no match were misses; extras with no match were classified as *plausible* (a real business decision the annotator did not include) or *hallucinated* (unsupported by the legacy source). A second annotator spot-checked S1, S5, and S8 with full agreement on true-positive judgments; inter-rater kappa is not reported due to the small spot-check sample. Single-annotator matching is a threat to validity (Section VII).
The BSG achieves 92.3% mean recall and 90.2% precision across the benchmark: the extraction pipeline captures most gold-standard business rules even though downstream code generation fails to preserve many in executable form. The gap between BSG recall (92.3%) and end-to-end BER (23.0% for AM with feedback) locates the bottleneck in code generation and structural alignment, not extraction. S8 (banking) achieves 100% recall with 93.8% precision (one plausible extra rule), so extraction quality is not restricted to the telecom scenarios used during development.
| ID | Gold | BSG Rules | Precision (%) | Recall (%) | Missed |
|---|---|---|---|---|---|
| S1 | 12 | 25 | 48.0 | 100.0 | 0 |
| S2 | 12 | 10 | 100.0 | 83.3 | 2 |
| S3 | 14 | 13 | 100.0 | 92.9 | 1 |
| S4 | 13 | 12 | 100.0 | 92.3 | 1 |
| S5 | 13 | 10 | 100.0 | 76.9 | 3 |
| S6 | 12 | 15 | 80.0 | 100.0 | 0 |
| S7 | 15 | 14 | 100.0 | 93.3 | 1 |
| S8 | 15 | 16 | 93.8 | 100.0 | 0 |
| Avg | 13.3 | 14.4 | 90.2 | 92.3 | 1.0 |
S1 and S6 have 100% recall but lower precision (48% and 80%): the Legacy Analyzer extracted additional plausible business rules the human annotator did not include. S5 has the lowest recall (76.9%), missing 3 rules related to SLA tracking thresholds buried in nested conditional logic.
The BRI-to-BSG transfer is lossless: every rule extracted by Agent 1 is represented in Agent 2's BSG output. For practitioners: if the BSG looks right after Agent 2, the problem is downstream in code generation, not upstream in extraction.
## Qualitative analysis
**Implicit Rule Preservation (S1).** The Legacy Analyzer correctly identified a suspended-account exemption (BR-004) implicit in COBOL control flow; the BSG encoded it and the Transformer preserved it. S1 scores 50.0% for both AM and SP-LLM.
**Held-Out Scenario (S8).** SP-LLM achieves 48.9% on this banking scenario (authored post-freeze), outperforming AM (0.0%). S8's self-contained transaction types suit single-prompt generation; feedback corrections to one type destabilize another. A single scenario is not a generalization claim.
**Failure (S3).** All methods score 0.0%: generated code implements individual validators but fails to wire multi-step orchestration.
**Feedback Success (S6).** AM with feedback: 53.3%; without: 0.0%. Three iterations fixed localized pricing-tier errors.
**Feedback Regression (S2).** AM-NoFB: 75.8% (9/11 rules). With feedback: 12.1% — fixing 2 rules broke 7 others.
## RQ6: Model comparison
To evaluate how model capability affects modernization quality, the full AgentModernize pipeline was run with GPT-4o and GPT-5.3-codex (a code-specialized frontier model) on all eight scenarios under the same per-method fair evaluation protocol.
**The pipeline architecture is model-agnostic**, but whether the pipeline actually helps depends on the model. Mini benefits: AM (23.0%) beats SP-LLM (12.4%). GPT-4o does not: SP-LLM (19.6%) beats AM (15.3%). Codex is worse still: SP-LLM 16.0%, AM only 7.8% (non-zero on 2/8 scenarios). Weaker models need the structure; stronger models produce good enough initial code that feedback-loop corrections introduce regressions.
| Scenario | GPT-4o-mini | GPT-4o | GPT-5.3-codex |
|---|---|---|---|
| S1 | 50.0 | 0.0 | 33.3 |
| S2 | 12.1 | 18.2 | 0.0 |
| S3 | 0.0 | 40.0 | 0.0 |
| S4 | 25.0 | 0.0 | 0.0 |
| S5 | 0.0 | 0.0 | 0.0 |
| S6 | 53.3 | 0.0 | 0.0 |
| S7 | 43.6 | 30.8 | 0.0 |
| S8 | 0.0 | 33.3 | 28.9 |
| Avg | 23.0 | 15.3 | 7.8 |
| Non-zero | 4/8 | 4/8 | 2/8 |
Codex SP-LLM scores 100% on S5, the only perfect BER; codex AM scores 0% on the same scenario. No model dominates.
## RQ6b: Frontier model study
For both GPT-4o and codex, SP-LLM alone outperforms AM (19.6% vs. 15.3% and 16.0% vs. 7.8%). Stronger models make the pipeline unnecessary for BER alone. But no single configuration wins everywhere, and SP-LLM produces no intermediate artifacts. In regulated domains, the audit trail (rule inventory, BSG, equivalence report) matters regardless of BER. Cost: mini $5, GPT-4o $12, codex $18.
## Discussion
**BSGs as a Trust Boundary.** The BSG creates a trust boundary: upstream is extraction (noisy, confidence-scored); downstream is generation under contract (verifiable). The 67–69-point gap between BSG recall (92.3%) and end-to-end BER (23.0%) confirms that Agent 3 (code generation), not extraction, is the bottleneck.
**Why the Feedback Loop Is Decisive.** AM with feedback (23.0%) and without (23.8%) achieve similar averages on different scenario subsets. Feedback helps on S4, S6, S7 (localized errors: wrong constants, missing branches) but degrades S2 (−63.7pp) and S8 (−28.9pp) through cascading regressions. This motivates regression-aware feedback that retains the best iteration. S3 remains 0.0% everywhere, confirming structural mismatches resist point-error patching.
**The Implicit Rule Problem.** The chunk uses *implicit rule* for behavioral requirements inferable from code patterns (default values, error handlers doubling as constraints, cross-module dependencies) rather than stated in source. This is distinct from *data constraints* (type restrictions, value ranges), which the BSG captures as node annotations. These categories are separated because the gap between explicit and implicit preservation rates reveals where LLM-based extraction struggles.
**Statistical Power.** With *N* = 8 scenarios and 3 trials strong statistical claims cannot be made. Of 32 scenario-method cells, 20 yield *σ* = 0.0; the largest *σ* is 48.1 (AM-NoFB on S5). A larger benchmark would strengthen confidence.
**Comparison Scope.** Comparison is against LLM baselines, not commercial tools (IBM Rational, Micro Focus) or agentic coding systems. Commercial tools do not publish BER metrics; agentic systems target different problems (e.g., resolving GitHub issues). A missing baseline is "LLM + feedback without BSG": the ablation shows BSG-based decomposition produces better initial code, but does not prove BSG is required in addition to feedback.
**Limitations.** Evaluation used 100–310 line scenarios; real legacy systems are orders of magnitude larger and would require hierarchical BSGs and incremental validation. The pipeline's benefit is inversely correlated with model capability: AM outperforms SP-LLM only with GPT-4o-mini (23.0% vs. 12.4%); with GPT-4o and codex, SP-LLM wins because stronger models produce initial code good enough that feedback introduces regressions.
## Threats to validity
**Internal validity.** All eight scenarios are synthetic and authored by a single annotator. They reflect realistic complexity but lack the messiness of production code.
**External validity.** Seven telecom and one banking scenario in COBOL/PL-SQL. Healthcare, government, and other domains remain untested.
**Construct validity.** Test-based verification covers tested paths only; untested edge cases may harbor regressions.
**Reliability.** Temperature 0.0 for generation and 3 trials are used. Of 32 cells, 20 yield *σ* = 0.0; the largest is 48.1 (AM-NoFB on S5). Five cells report 0% BER due to non-executable code (prose output or Pydantic v1/v2 incompatibility). GPT-5.3-codex has restricted availability; results may not transfer to other model families.
**Selection bias.** The primary annotator designed scenarios and gold-standard rules. S8 (banking, authored after pipeline freeze) acts as a held-out probe but does not eliminate authoring bias; an independent benchmark would strengthen validity.
**LLM-as-evaluator.** Gold-standard tests are synthesized by GPT-4o-mini from each method's own code and the specification, then executed deterministically by pytest. BER depends on the test-generation prompt but not on any pipeline artifact.
**Artifact availability.** Framework implementation, benchmark scenarios, BSG schemas, evaluation scripts, and prompts are available at *[anonymized for double-blind review]*. AI tools (GPT-4o) were used only for grammar editing during manuscript preparation; all research content was produced by the authors.
## Conclusion
The work started by treating legacy modernization as a translation problem, and it did not work. AgentModernize reframes it as behavioral preservation, decomposing the task into extraction, specification, code generation, and validation, linked by Behavioral Specification Graphs.
With GPT-4o-mini, BSG-guided generation (23.9%) nearly doubles the best baseline (SP-LLM, 12.4%). With stronger models, SP-LLM wins — the pipeline's benefit is inversely correlated with model capability. The BSG captures 92.3% of gold-standard rules at 90.2% precision; code generation, not extraction, is the bottleneck. Even when SP-LLM beats the pipeline on BER, only the pipeline produces inspectable artifacts that regulated industries require. Future work: regression-aware feedback, per-scenario model selection, and human trust studies of BSG-inspectable modernization.
