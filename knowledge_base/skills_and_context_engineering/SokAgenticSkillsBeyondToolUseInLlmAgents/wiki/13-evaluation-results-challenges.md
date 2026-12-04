[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Evaluation Results and Open Challenges
**In one sentence:** SkillsBench-style evidence shows curated, focused skills strongly improve performance while self-generated and overly comprehensive skills hurt it, and the paper frames this as a curation–scalability tradeoff plus open problems in verification, discovery, drift, and governance.
## Key points
- Mathematics-domain gain cited in the chunk fragment is +6.0 pp, with domain variance hypothesized to reflect insufficient procedural grounding in pretraining data (scope axis, §5.10.2) plus confounders such as task construction, verifier strictness, and skill-authoring quality.
- Self-generated skills average −1.3 pp versus the no-skills baseline; only Claude Opus 4.6 showed a modest +1.4 pp while Codex + GPT-5.2 degraded by −5.6 pp, consistent with quality concerns for self-evolving libraries (Pattern-4, §5.5).
- Focused skills with 2–3 modules yield +18.6 pp versus +5.9 pp for 4+ skills; "detailed" focused guidance gives +18.8 pp while "comprehensive" exhaustive documentation gives −2.9 pp, consistent with Pattern-1 progressive disclosure (§5.2).
- Curated skills improve pass rates by +16.2 pp on average versus −1.3 pp for self-generated skills, and smaller models with skills can match larger ones: Claude Haiku 4.5 with skills (27.7%) outperforms Claude Opus 4.5 without skills (22.0%).
- 16 of 84 tasks show negative deltas with skills, worst case −39.3 pp where the base model already performs well and skills add conflicting guidance, motivating the applicability condition C (§2.1) and the availability-versus-quality distinction (lifecycle model §4).
- Representation–governance coupling: code skills (Pattern-2) support static analysis, unit testing, and sandboxing while NL skills resist all three; hybrid representations (Pattern-5) compromise but introduce boundary ambiguity.
- Marketplace governance lags growth: ClawHub's 36.8% malicious-skill rate at peak is described as orders of magnitude worse than mature registries such as npm, with the VirusTotal partnership reactive rather than proactive; workflow enforcement (Pattern-3) is framed as more resilient than post-hoc detection for Pattern-7 systems.
---
## Domain variance and skill-quality effects
**Covers:** §8 results fragment through negative-delta tasks

| Claim | Exact value from chunk |
|---|---|
| Mathematics domain gain (fragment) | +6.0 pp |
| Self-generated skills vs no-skills baseline (average) | −1.3 pp |
| Claude Opus 4.6 self-generated configuration | +1.4 pp |
| Codex + GPT-5.2 self-generated configuration | −5.6 pp |
| Focused skills, 2–3 modules | +18.6 pp |
| 4+ skills | +5.9 pp |
| "Detailed" skills | +18.8 pp |
| "Comprehensive" skills | −2.9 pp |
| Claude Haiku 4.5 with skills vs Claude Opus 4.5 without skills | 27.7% vs 22.0% |
| Tasks with performance degradation | 16 of 84 |
| Worst negative-delta task | −39.3 pp |
| Curated skills average improvement (§8.4 / §9.1 restatement) | +16.2 pp |

- Domain variance is "consistent with the hypothesis that skills help most where the base model's pretraining data provides insufficient procedural grounding, which is directly relevant to the scope axis of our taxonomy (§5.10.2)."
- Same paragraph lists confounders: "task construction, verifier strictness, and skill authoring quality differences across domains."
- "Self-generated skills average −1.3 pp relative to the no-skills baseline, suggesting that models cannot yet reliably author the procedural knowledge they benefit from consuming in open-ended settings."
- "This finding is consistent with the quality concerns raised for self-evolving libraries (Pattern-4, §5.5)."
- "This pattern is consistent with Pattern-1 (metadata-driven progressive disclosure, §5.2): loading focused procedural instructions outperforms loading comprehensive reference material."
- "Skills as compute equalizers. Smaller models equipped with curated skills can match or exceed larger models without skills."
- "This highlights the importance of the applicability condition C in our formalization (§2.1): a skill should activate only when its procedural knowledge is beneficial."
- Caveat, verbatim in substance: "We present these as interpretive hypotheses grounded in the benchmark data, not causal conclusions; Voyager's self-verification success rate and AgentBench [75] cross-environment results provide partial corroboration from independent sources, even if they do not directly measure the curated-vs-self-generated comparison."
- Lifecycle framing: "discovery and storage ensure availability, while practice, evaluation, and update ensure quality" and "underscore the importance of distinguishing between skill availability (having relevant skills) and skill quality (having skills that actually help). The skill lifecycle model (§4)".

## Discussion: cross-cutting observations
**Covers:** §9.1

- Representation–governance coupling: "More formal skill representations admit stronger governance. Code skills (Pattern-2) support static analysis, unit testing, and boxed execution; natural-language skills resist all three."
- Tension statement: "the representations that are easiest to author (NL) are hardest to govern, while those amenable to formal verification (code, policy) require specialized authoring expertise. No existing system resolves this tension fully; hybrid representations (Pattern-5) attempt a compromise but introduce boundary ambiguity."
- Sparsity of the design space: "Table 5 reveals that most systems cluster in a narrow region: code-as-skill representation with self-evolving library patterns in game or SWE environments."
- Unexplored regions named: "particularly policy-based skills with marketplace distribution and NL skills with formal workflow enforcement."
- Marketplace growth outpaces governance: "The OpenClaw experience (§7.6) shows that when skill ecosystems grow quickly, governance mechanisms can lag behind."
- "ClawHub's 36.8% malicious-skill rate at its peak is orders of magnitude worse than the point-in-time malware rates observed in mature package registries such as npm, reflecting the absence of even basic supply-chain protections (package signing, automated scanning, reputation scoring) that took traditional package ecosystems years to develop."
- "The subsequent VirusTotal partnership reduced the threat surface but was reactive; proactive governance (pre-publication scanning, behavioral sandboxing, capability confinement) is necessary for Pattern-7 systems that distribute skills with full system access."
- Pattern-3 advantage: "workflow enforcement, which constrains execution sequences before skills run, is inherently more resilient to supply-chain compromise than patterns that grant broad execution permissions and attempt to detect misuse after the fact."
- Curation–scalability tradeoff: "curated skills improve pass rates by +16.2 pp on average, while self-generated skills degrade them by −1.3 pp. Self-evolving libraries (Pattern-4) are the most scalable acquisition mechanism but produce skills that hurt performance; human curation yields the most reliable skills but does not scale."
- Quality as conciseness: "the quality problem is not just accuracy but also conciseness: effective skills must distill procedural knowledge rather than dump reference material."
- Qualified exception: "Verification-gated self-generation (Voyager [33], Eureka [47]) succeeds in constrained environments with deterministic execution feedback; the SkillsBench evidence indicates this success does not yet generalize to open-ended, multi-domain settings without execution-verified practice loops."
- Proposed close: "combining autonomous generation with automated verification pipelines and length-constrained distillation."

## Limitations of this systematization
**Covers:** §9.2

- Corpus recency: "the majority of systems analyzed were published in 2023–2024" and "the LLM-specific literature may be too nascent for patterns identified here to be stable. Taxonomies may require revision as the field matures."
- Corpus coverage: "Our analysis examines 24 systems from a retained set of 65 papers" with systematic search procedures (§3); may miss industry systems, non-English publications, and concurrent preprints.
- Taxonomy validation: "The seven design patterns were derived bottom-up from the analyzed systems but have not been validated through external expert surveys or formal concept analysis. The non-exclusivity of patterns (systems combine multiple patterns) complicates categorical analysis and may limit the taxonomy's discriminative power."
- Production and safety coverage: research systems emphasized; "Several production frameworks (e.g., LangChain/LangGraph for skill composition, DSPy for declarative skill compilation) and safety-focused benchmarks (e.g., AgentHarm, InjectAgent) are relevant but under-represented ... due to limited peer-reviewed documentation."
- Benchmark reliance: "Our evaluation analysis relies on published benchmark results, which may not reflect real-world skill utility. Production deployments involve longer time horizons, messier environments, and adversarial conditions not captured by existing benchmarks."

## Open problems and research roadmap
**Covers:** §10–§11

- Framing: "Existing skill-based agents still expose several unsolved tensions that limit reliable deployment at scale."
- 10.1 Verified Autonomous Skill Generation: key obstacle "is no longer skill generation itself, but verification at the point of admission into the skill library"; proposed direction treats skills like software artifacts in CI pipelines, "newly generated skills would be evaluated against held-out task distributions before becoming reusable components"; code-centric skills may use formal/semi-formal verification, NL/hybrid skills behavioral testing and regression-style evaluation.
- 10.2 Unsupervised Skill Discovery: "most still rely heavily on external scaffolding such as predefined curricula, demonstrations, or explicit reward signals" and "fully autonomous discovery remains rare"; proposed path adapts unsupervised RL skill discovery to LLM agents using "repeated trajectory patterns, attention regularities, or recurring subgoal structures" as skill-boundary signals.
- 10.3 Formal Verification Across Representations: "Skills expressed as executable code benefit from decades of software assurance techniques, including testing, static analysis, and sandboxing" but deployed libraries rely on NL/policy skills that are "significantly harder to audit rigorously"; proposed "multiple lightweight verification layers: rule-based analysis for executable components, semantic inspection for language-based policies, and reputation or behavioral monitoring across executions"; longer-term move "from static, pre-deployment inspection toward runtime verification capable of detecting context-dependent failures or delayed activation attacks."
- 10.4 Robustness Under Environmental Drift: "Even correctly implemented skills may fail over time as their operating environments evolve. Changes in APIs, tools, data formats, or surrounding workflows can gradually invalidate assumptions embedded in a skill"; drift is an indirect attack surface via external conditions; future work: "continuous monitoring mechanisms that track execution statistics, detect deviations from historical behavior, and correlate failures with environmental change signals" with skills treated "as living components requiring maintenance."
- 10.5 Governance Economics and Liability: marketplace distribution raises unanswered responsibility/certification questions; "existing platforms rarely provide clear mechanisms for assigning responsibility when third-party skills cause harm, nor do they offer credible certification processes"; needed integration of "accountability, certification, and incentive alignment," liability models, and certification rewarding dependable skills.
- Conclusion (§11) restatement in chunk: "Agentic skills are reusable procedural modules for LLM agents. We structure the design space, analyze security risks, and show that skill quality critically affects agent performance. We close by outlining open challenges in discovery, verification, and governance for reliable skill-based agents."
**Covers:** chunk 13-and-mathematics-6-0-pp-this-domain (§8 tail, §9–§11, References)
