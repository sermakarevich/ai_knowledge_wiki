> [[index|Wiki]] | [[summary|Summary]]

# Evaluation-Driven Development and Operations of LLM Agents: A Process Model and Reference Architecture — Digest

## 1. [[wiki/01-evaluation-driven-development|Evaluation-Driven Development and Operations of LLM Agents — Intro and Motivation]]
**In one sentence:** LLM agents need evaluation as a continuous, governing function across the whole lifecycle, so the paper proposes EDDOps to unify offline and online evaluation in a closed feedback loop that drives runtime adaptation and governed redevelopment.
## Key points
- LLM agents autonomously interpret under-specified goals and execute workflows using external tools, knowledge bases, and other agents, making them compound socio-technical systems rather than single models.
- Open-ended reasoning and autonomy create failure modes such as goal drift, tool misuse, reasoning errors, harmful outputs, privacy breaches, and regulatory violations, especially under ambiguity or novel scenarios.
- Evaluation is defined as applying criteria to observed outcomes to judge acceptability relative to stated objectives, subsuming testing, benchmarking, validation/verification, online monitoring, and risk/impact assessment.
- Existing benchmarks and testing frameworks focus on model-level prompt–response correctness and aggregate scores, missing intermediate artifacts, long-horizon workflows, task slices, user cohorts, and operational-context drift.
- Classical TDD and BDD are insufficient because they assume stable specifications, executable oracles, deterministic outcomes, and mainly pre-deployment testing, while LLM agents are non-deterministic and keep adapting after deployment.
- EDDOps is defined as the disciplined use of offline and online evaluation evidence to prioritize and govern targeted changes during agent runtime and subsequent redevelopment.
- The approach is grounded in a multivocal literature review (MLR) of academic and industrial evaluation practices, yielding a process model plus a reference architecture with evaluation embedded as continuous governance, not a terminal checkpoint.

## 2. [[wiki/02-systematic-synthesis-method|Systematic synthesis method: MLR, research questions, and background]]
**In one sentence:** The paper uses a multivocal literature review (MLR) of academic and practitioner sources to answer three research questions — lifecycle evaluation challenges (RQ1), a procedural process model (RQ2), and an architectural reference design (RQ3) — against a background where existing benchmarks and adaptation techniques leave evaluation-to-change integration unsolved.
## Key points
- The study is guided by a systematic synthesis of evidence via an MLR integrating evaluation practices and architectural considerations across the LLM agent lifecycle from academic and practitioner sources.
- RQ1 asks for key challenges in evaluating LLM agents across their lifecycle, examined via dimensions including contexts, methodological approaches, and architectural concerns to find gaps.
- RQ2 asks how evaluation can be procedurally integrated into the lifecycle, proposing a process model with offline and online evaluation supporting refinements at runtime and during (re)development.
- RQ3 asks how evaluation can be architecturally integrated, designing a reference architecture that embeds evaluation in the agent's design to support online/offline evaluation and evidence-driven improvement.
- Existing model-level benchmarks (e.g., coding, healthcare, legal, finance) assume fixed inputs and static datasets and miss system-level sociotechnical interactions in multi-component agents.
- Fixed benchmarks risk data contamination and miss dynamic contexts; live or periodically refreshed benchmarks update tasks but still stop short of in-situ real-time assessment in the operational environment.
- End-to-end success metrics like pass rate miss intermediate decision steps, while step/trajectory methods add diagnostic detail but can become too complex to aggregate; safety cases give structured reliability justifications but must be continuously updated.
- Five learning-from-evaluation strands (experience replay, reward-free consequence supervision, environment/curriculum shaping, runtime reflection/steering, system-level failure analysis) each adapt only part of the lifecycle, motivating EDDOps as complementary evaluation-to-change integration.

## 3. [[wiki/03-comparison-tdd-bdd-edd|Comparison of TDD, BDD, and EDDOps]]
**In one sentence:** Canonical TDD and BDD assure pre-deployment correctness against static requirements with binary pass/fail tests, while EDDOps embeds continuous, adaptive evaluation across the entire lifecycle to handle under-specified, non-deterministic, post-deployment-adapting LLM agents.
## Key points
- Scope differs: TDD and BDD operate pre-deployment (offline) in canonical form, while EDDOps spans the entire lifecycle both offline and online.
- Requirements differ: TDD uses static explicit requirements, BDD uses stakeholder-defined scenarios, and EDDOps handles evolving context-driven requirements.
- Approach differs: TDD uses unit tests with binary assertions, BDD uses acceptance tests and scenario checks, and EDDOps uses continuous adaptive evaluation both online and offline.
- Feedback sources differ: TDD feedback comes from developers, BDD from stakeholders, and EDDOps from online/offline AI and human evaluators.
- Adaptability differs: low for TDD (manual test updates), moderate for BDD (scenario revisions), and high for EDDOps (evaluation-driven improvements).
- Validation focus differs: TDD targets code-level correctness, BDD targets behavior against scenarios, and EDDOps targets system-level performance and safety.
- Relative fit for LLM agents is rated lower for TDD, moderate for BDD, and higher for EDDOps.
- TDD/BDD under-serve LLM agents for four stated reasons: static requirements and executable oracles, binary assertions missing graded context-dependent outcomes, pre-deployment focus neglecting runtime drift, and limited support for emergent behaviors and qualitative factors such as reasoning coherence, safety, and fairness.

## 4. [[wiki/04-thematic-synthesis-findings|Thematic Synthesis Findings]]
**In one sentence:** The authors translate the MLR synthesis (134 academic + 27 grey sources) into actionable design drivers that shape an evaluation-centric process model and reference architecture, revealing fragmented lifecycle coverage, over-reliance on aggregated end-to-end metrics, and a model-level vs system-level evaluation gap.
## Key points
- The MLR sample comprises 134 academic and 27 grey sources, analyzed separately with descriptive (not inferential) contrasts given the smaller grey sample.
- Each recurring challenge was abstracted into a short actionable design driver in plain language (e.g., "meaningful human oversight") that clusters coded excerpts.
- Drivers imposing procedural responsibilities shaped the process model (lifecycle activities with inputs, outputs, and steps referencing evaluation results); drivers needing persistent structures shaped the reference architecture (e.g., evaluators/judges, trace/observability paths).
- Academic sources skew 93.28% (125/134) to pre-deployment, with only 2.24% (3/134) post-deployment and 4.48% (6/134) continuous, while grey sources are more balanced: 44.44% (12/27) pre-deployment, 14.81% (4/27) post-deployment, 40.74% (11/27) continuous.
- Academic sources rely 92.54% (124/134) on end-to-end-only metrics vs 3.73% intermediate-only and 2.99% mixed, while grey sources prefer mixed metrics at 81.48% (22/27), with 11.11% end-to-end-only and 0% intermediate-only.
- Academic sources focus 66.42% (89/134) at model level vs 21.64% system level and 11.94% integrated, while grey sources focus 55.56% (15/27) integrated vs 29.63% system level and 14.81% model-only.
- The stated goal of the translation is pragmatic: to keep the process model and reference architecture visibly tied to empirical MLR evidence rather than a separate purely theoretical framework.

## 5. [[wiki/05-quantitative-results-overview|Quantitative Results Overview]]
**In one sentence:** Across 134 academic and 27 grey sources, evaluation is overwhelmingly static, model- or checkpoint-only in academia while practitioner sources use more adaptive, system-level, closed-loop and hybrid evaluation, and the paper argues for system-anchored, baseline-plus-adaptive, closed-loop evaluation.
## Key points
- Model-only testing in isolation misses orchestration effects, tool behaviour, external dependencies and error propagation, so models scoring well alone can underperform in workflows.
- System-level evaluation surfaces orchestration faults such as tool-call errors, coordination mistakes and policy-enforcement gaps plus operational constraints like latency and cost.
- Integrated evaluations link model measures to system outcomes, improving traceability from prompt/model changes to workflow metrics and user impact.
- Static evaluation dominates: academic 131/134 (97.76%) static vs 3/134 (2.24%) adaptive; grey 22/27 (81.48%) static vs 5/27 (18.52%) adaptive.
- Evaluation use differs sharply: academic 39/134 (29.10%) leverage findings vs 95/134 (70.90%) checkpoint-only; grey 22/27 (81.48%) leverage vs 5/27 (18.52%) checkpoint-only.
- Evaluator type differs: academic AI-only 118/134 (88.06%), hybrid 12/134 (8.96%), human 4/134 (2.99%); grey AI-only 12/27 (44.44%), hybrid 12/27 (44.44%), human 3/27 (11.11%).
- The recommended pattern is system level as primary lens with model probes for explanation, plus a repeatable static baseline with a small number of targeted adaptive checks tied to explicit changes.

## 6. [[wiki/06-ai-judging-limitations|AI-only Judging Can Miss Context]]
**In one sentence:** Heavy reliance on AI-only evaluators risks blind spots on complex or sensitive tasks, so pairing automation with targeted human oversight and routine calibration gives more reliable LLM-agent evaluation at manageable cost.
## Key points
- AI-only judges can be less sensitive to reasoning coherence, policy context, and user impact in ambiguous cases, according to prior work cited [57, 58].
- Automated judges can inherit bias, display confidence without accuracy, and disagree with human judgements [57, 58].
- The strong skew toward AI-only evaluators in the academic sample makes these limitations particularly relevant for LLM-agent evaluation.
- The more balanced use of AI-only and hybrid evaluators in the grey sample matches operational needs for meaningful human oversight on uncertain or higher-impact cases.
- Hybrid setups reported in practice [59] use humans to review or arbitrate contested or sensitive decisions, improving interpretability, catching nuanced errors, and increasing confidence in outcomes.
- Selective escalation keeps automation by default and escalates to human review on signals such as uncertainty, disagreement between models, or potential harm [59].
- Periodically calibrating AI evaluators against human ratings helps monitor bias, agreement, and overconfidence over time [60], preserving automation efficiency while constraining its risks.

## 7. [[wiki/07-mlr-challenges-to-practices|From MLR Challenges to Evaluation Drivers and Practices]]
**In one sentence:** Six MLR challenges are converted into cross-cutting evaluation drivers D1–D6 that are realized through specific steps of the process model and layers of the reference architecture, starting with risk-aware evaluation planning (Step 1) and adaptive test-case development (Step 2).
## Key points
- Fragmented lifecycle coverage becomes driver D1 Lifecycle Coverage, realized by Step 1 defining a lifecycle map, Steps 3–4 running offline/online and re-evaluations, and the Evaluation Backbone plus Operation layer maintaining continuous monitoring.
- Over-reliance on aggregated metrics becomes driver D2 Metric Mix Beyond Aggregates, realized by Step 1 metric-mix policy, Step 2 step-level oracles and slice taxonomy, Step 3 per-slice reporting, and the Evaluation Repository plus Agent layer storing results and emitting fine-grained traces.
- Gaps between model and system evaluations become driver D3 System-Level Anchor, realized by Step 1 architecture analysis, Step 2 system considerations, Step 3 full execution trajectories, and Agent/Observability layers exposing evaluation surfaces with standardised schema and IDs.
- Lack of adaptive evaluations becomes driver D4 Adaptive Evaluation, realized by Step 1 risk-based probe triggers, Step 2 new test generation, Step 3 updated test runs, and the Operation layer triggering probes from Observability with AgentOps tracking online evals.
- Failure to leverage evaluation for improvement becomes driver D5 Closed Feedback Loops, realized by Step 4 improving the agent online/offline and updating the Step 1 plan and Step 2 tests, with the Evaluation Backbone connecting results to Design/Dev Artifacts.
- Over-reliance on AI-only evaluators becomes driver D6 Meaningful Human Oversight, realized by Step 1 escalation policy, Step 3 hybrid judging, Step 4 human audit of major changes, and Evaluators plus Test/Safety Case Generators supporting AI/human/hybrid modes with human checkpoints.
- Evaluation planning (Step 1) translates user goals, governance constraints, and agent-architecture analysis into a versioned, risk-prioritized plan with SLO/SLA/SLS gates and explicit exit indicators for D1–D3 that enable D4 and D6.

## 8. [[wiki/08-evaluation-cases-benchmark-expert|Evaluation Cases: Benchmark, Expert-Curated, Offline/Online Evaluation and Improvement]]
**In one sentence:** For every benchmark, expert-curated, or synthetic case the process defines a step-level oracle, run mode, provenance, and slice tags feeding a versioned catalog, which Steps 3–4 then execute through complementary offline and online evaluations and convert into bounded runtime or governed offline improvements.
## Key points
- Each case (benchmark, expert-curated, or synthetic) gets a step-level oracle (pass, fail, or graded) for pipeline artifacts such as prompts, plans, retrieved knowledge, and tool outputs.
- Each case is assigned a run mode — offline baseline, online periodic, or signal-triggered probe — plus recorded provenance (origin and version) and optional Step 1 taxonomy slice tags.
- The catalog outputs are a versioned test catalog, a risk-prioritized comprehensive test suite combining pinned regression baselines with domain-specific and synthetic cases, and a tailored set of benchmarks and frameworks.
- Offline evaluation measures end-to-end outcomes with ground-truth metrics (task success, exactness, numerical correctness) to set baselines, while online evaluation uses operational proxies (completion/abandonment, escalation rate, satisfaction, latency, unit cost) under shadow, canary, and staged-expansion controls with feature flags and kill-switch.
- Intermediate artifacts (prompts, plans, retrieved knowledge, tool outputs) are checked for logical consistency and alignment using derived checks on future states — postconditions, invariants, metamorphic relations, schema validators — run in replay offline and as lightweight validators/monitors online.
- AI judges may be used for scale, complemented by human review for ambiguity, stakes, or low-confidence signals, with assessor-health indicators (uncertainty/dispersion summaries, consistency checks) recorded per slice.
- Step 4 translates evidence into change confined to underperforming slices, prioritizing the smallest effective change (e.g., prompt or routing adjustment before architectural or model change), with all changes versioned, auditable, and traceably linked to findings.

## 9. [[wiki/09-exit-criteria-indicators|Exit Criteria and Indicators for Prioritised Findings]]
**In one sentence:** Each prioritised finding is mapped to a concrete change with post-change checks on the affected slices (D5, D4), satisfactory evaluator reliability, and safety-case updates where risk claims or controls change (D5, D6), all driven by the evaluation-first EDDOps reference architecture.
## Key points
- Each prioritised finding is mapped to a concrete change entry with associated post-change checks defined and executed on the affected slices (D5, D4).
- Evaluator reliability must be satisfactory before exit criteria are considered met.
- Where a change affects risk claims or controls, the safety case is updated with new evidence and rationale (D5, D6).
- The EDDOps reference architecture (Fig. 9) generalizes MLR findings and drivers D1–D6 as a preliminary, industry-cross-cutting facilitation reference architecture tied to coded evidence.
- An Evaluation Backbone and Control Loop connects offline and online evaluation to drive development and operations changes (D1–D5) with hybrid oversight (D6), instead of treating evaluation as a terminal checkpoint.
- The design rests on three principles: lifecycle integration (D1, pre- plus post-deployment), evaluation as a driver of change (D5, bounded runtime plus governed redevelopment), and system-anchored, adaptive, overseen evaluation (D2, D3, D4, D6).
- The Supply Chain Layer sets evaluation intent via plan/design, collect/generate data, build/select and evaluate model, and build and evaluate system activities, feeding a versioned Design/Dev. Artifacts store (D2, D3, D5).
- The Agent Layer exposes evaluation surfaces (Context Engine, Reasoning & Planning, Workflow Execution, Multi-layered Guardrails, Memory) and the Operation Layer connects offline results, online observability signals, and governed change paths back to engineering and runtime configuration (D1–D6).

## 10. [[wiki/10-evaluation-backbone-control-loop|Evaluation Backbone and Control Loop (§6.3.1)]]
**In one sentence:** The Evaluation Backbone integrates lifecycle-wide evaluation evidence and routes it through a complementary offline improvement path (versioned, re-evaluated before redeployment) and an online adaptation path (governance-bounded runtime adjustment), both grounded in versioned, traceable evidence stores.
## Key points
- The Evaluation Backbone integrates evidence produced across the lifecycle and routes it through two complementary paths: offline improvement and online adaptation.
- Offline Improvement Path (development-time; D1, D2, D3, D5): batch evaluations such as benchmarks and curated suites produce evidence stored in Evaluation Results, which flows into Design/Development Artifacts.
- Offline changes cover system artifacts and pipelines — prompts, tool interfaces, planning logic, guardrails, and test/safety cases — and each change is versioned and linked to its originating evidence so re-evaluation closes the loop before redeployment.
- Online Adaptation Path (operation-time; D1, D2, D4, D6): runtime evaluations triggered by observability signals or scheduled probes deliver live feedback to AgentOps.
- Within predefined governance boundaries, online results can adjust prompts, routing policies, or guardrail thresholds without redeployment, while higher-impact changes are deferred to the offline path.
- Hybrid evaluation policies determine when automation suffices and when escalation to human review is required.
- Evidence Stores and Traceability (D2, D3, D5, D6): versioned Evaluation Results, Test Cases, and Safety Cases form the shared knowledge base for both paths, with schema IDs, slice tags, and workflow/tool identifiers enabling reproducible re-runs, targeted regression checks, and auditable evidence→change relationships.

## 11. [[wiki/11-comparative-analysis-evaluation|Comparative Analysis Highlighting Evaluation (Table 3)]]
**In one sentence:** Table 3 positions EDDOps against Responsible AI Systems Design and FM Agent Design as the only architecture treating evaluation as a structural, first-class concern, and the paper then checks the reference architecture against quality characteristics plus a conclusion that evaluation is a persistent system capability, not a terminal checkpoint.
## Key points
- Table 3 compares three scopes: Responsible AI principles for system design, foundation-model-based autonomous agents, and evaluation-driven development and operations of LLM agents.
- On modularity, EDDOps uses pluggable evaluators, repositories, and observability controls versus compliance/governance modules and autonomy/coordination modules.
- On evaluation integration, EDDOps uses an Evaluation Backbone linking offline/online loops versus a continuous RAI validator pattern and continuous assessments for risk/governance.
- On observability, EDDOps provides full observability via AgentOps instrumentation versus audit logs/dashboards and task monitoring plus self-reflection.
- On human-in-the-loop, EDDOps uses hybrid oversight for meaningful HITL versus governance/audit checks and decision refinement.
- Quality checks claim the architecture supports performance efficiency, compatibility, reliability, security, maintainability, flexibility, safety, and interaction capability for evaluation-driven work.
- The §8 Conclusion states the MLR found fragmented lifecycle coverage, over-reliance on aggregate metrics, limited adaptivity, and insufficient human oversight, addressed by a process model (RQ2) and reference architecture (RQ3).

## 12. [[wiki/12-references-part-1|References Part 1 — [18] Tang et al. onward]]
**In one sentence:** This chunk is the paper's reference list entries [18]–[57] (pp. 26–27), citing work on agent safety, benchmarks for agents/code/medicine/law/finance, contamination-free evaluation, step-level learning and self-refinement, and software-engineering review methods.
## Key points
- [18] Tang et al. (2024, arXiv:2402.04247) frames the safety side as "Prioritizing safeguarding over autonomy: Risks of llm agents for science."
- [19] Phuong et al. (2024, arXiv:2403.13793) and [36]–[37] cover frontier-model dangerous-capability, sabotage, and safety-case evaluations.
- [30]–[31] Liu et al. AgentBench (arXiv:2308.03688, 2023) and Gioacchini et al. AgentQuest (arXiv:2404.06411, 2024) cite agent benchmarking frameworks.
- [21]–[29] cite code benchmarks (HumanEval arXiv:2107.03374; BigCodeBench arXiv:2406.15877; ClassEval arXiv:2308.01861) plus medical (CMExam, MedBench vol. 38 pp. 17709–17717), legal (LawBench arXiv:2309.16289; LegalBench NeurIPS 36), and finance (PIXIU arXiv:2306.05443; FinanceBench arXiv:2311.11944) benchmarks.
- [32]–[34] cite the contamination problem and fixes: Sainz et al. (arXiv:2310.18018, 2023) on per-benchmark contamination measurement, LiveBench (arXiv:2406.19314, 2024), and LiveCodeBench (arXiv:2403.07974, 2024).
- [38]–[45] cite learning-from-experience and refinement work: ExGRPO (arXiv:2510.02245), RLEP (arXiv:2507.07451), early-experience agent learning (arXiv:2510.08558), environment tuning (arXiv:2510.10197), Reflexion and Self-Refine (NeurIPS 36, pp. 8634–8652 and 46534–46594), test-time self-reflection (arXiv:2510.02919), and Zhu et al. on learning from failures (arXiv:2509.25370).
- [46]–[55] cite software-engineering foundations: Beck TDD (2022), Smart & Molak BDD (2023), grey-literature/multivocal-review guidelines (IST 106:101–121, 2019), Kitchenham SLR guidelines (IST 51(1):7–15, 2009), Wohlin snowballing guidelines (2014), Galster & Avgeriou reference-architecture proposal (2011), Cunningham WyCash (1992), and Dong et al. AgentOps taxonomy (arXiv:2411.05285, 2024) plus Xia et al. AgentOps pattern catalogue.
- [56]–[57] cite LLM-as-a-judge work: Zheng et al. judging with MT-Bench and Chatbot Arena (NeurIPS 36:46595–46623, 2023) and Ye et al. on biases in LLM-as-a-judge (NeurIPS Safe Generative AI Workshop 2024).

## 13. [[wiki/13-references-part-2|References batch 2 (Elangovan, Xu et al. onward)]]
**In one sentence:** This chunk is the paper's closing bibliography entries [58]–[87] spanning pages 28–29, listing cited works on LLM-as-a-judge, evaluation frameworks, benchmarks, and agent architectures.
## Key points
- The chunk contains only bibliography entries [58]–[87], with no new argument, data, or findings beyond citation details.
- Entries [58]–[60] cite works on LLM-as-a-judge effectiveness, human oversight, and judge overconfidence (Elangovan et al. ICLR; Zhu et al. SSRN 5501939, 2025; Tian et al. arXiv:2508.06225, 2025).
- Entries [61]–[69] cite evaluation and compliance resources including the Compl-AI framework for the EU AI Act, RAGChecker, MLCommons AI Safety Benchmark v0.5, and BetterBench.
- Entries [70]–[77] cite evaluation guides and agent benchmarks including LangSmith docs, AgentBoard, PlanBench (NeurIPS 36, 2024), and tool-learning and synthetic-data surveys.
- Entries [79]–[87] cite agent systems and methods including Agent-e web navigation, RLHF (Christiano et al., NeurIPS 30, 2017), OpenAGI, AgentVerse, AgentArcEval, and Husain's AI-evals FAQ (2025).
- Page markers in the chunk place entries [58]–[78] around page 28 and entries [79]–[87] around page 29 under the running header "Evaluation-Driven Development and Operations of LLM Agents".

## The argument in five moves
1. LLM agents are non-deterministic socio-technical systems whose open-ended reasoning, tool use, and post-deployment adaptation produce failures (goal drift, tool misuse, safety and compliance breaches) that static model-level benchmarks and pre-deployment TDD/BDD checks cannot catch.
2. A multivocal review of 134 academic and 27 grey sources shows evaluation is fragmented across the lifecycle (academia 93% pre-deployment only), dominated by static suites (98% academic, 81% grey) and aggregate end-to-end scores (93% academic end-to-end-only), focused at model level rather than system level, run as checkpoints without linked changes (71% academic checkpoint-only), and judged by AI-only evaluators (88% academic).
3. These gaps are converted into six cross-cutting drivers D1–D6 — lifecycle coverage, metric mix beyond aggregates, system-level anchor, adaptive evaluation, closed feedback loops, and meaningful human oversight — each mapped to concrete process steps and architectural elements.
4. The EDDOps process model operationalizes the drivers in four steps: risk-aware evaluation planning (Step 1), adaptive test-case development from benchmarks plus expert and synthetic cases with step-level oracles (Step 2), complementary offline baselines and online shadow/canary evaluation with hybrid judging (Step 3), and translation of slice-level findings into bounded runtime adjustments or governed offline redevelopment with re-evaluation and safety-case updates (Step 4).
5. The reference architecture makes evaluation a first-class control function: a Supply Chain layer sets intent and baselines, an Agent layer exposes evaluation surfaces and traces, and an Operation layer routes versioned evidence through offline-improvement and online-adaptation paths of the Evaluation Backbone under hybrid oversight, so evaluation persists as a governing capability rather than a terminal checkpoint.
