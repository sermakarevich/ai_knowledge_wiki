> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: What Improves, Who Drives It: A Roadmap Towards Reliable Recursive Self-Improvement

## Claims vs. evidence

- Central claim: scope expansion plus feedback automation does not guarantee
  reliable improvement, and stronger agents do not imply stronger improvers.
- Formalism makes the claim testable: agent A(k) = (M(k), H(k); E(k))
  with improvement X(k+1) = I(k)(X(k); Φ(k)), so wrong target and
  invalid signal are independent failure modes.
- Strongest evidence is negative: HGM shows present scores diverge from
  descendant productivity, so successor performance alone cannot prove
  improver progress.
- That single HGM result justifies the survey's controlled-continuation
  apparatus: common starts, independent continuation tasks, matched budgets.
- Only positive controlled result: MetaRSI-v1 reports second-term gains of
  7.2 points with meta-update vs 4.9 without, and five-term cumulative
  26.2 vs 20.7.
- That win is thin: marginal gains decline on both paths, meta-update costs
  are counted separately, and the survey itself calls it setting-specific,
  not proof of accelerating recursion.
- Companion result cuts the other way: AIDE2 compares discovered vs original
  outer improvers from a common inner-agent start, three 50-step runs per arm,
  ending ~0.780 vs ~0.782 — effectively a tie.
- Including its own counterexample is honest; treat RSI as unproven, not imminent.
- Environment-grounded feedback (AlphaCode filtering, CodeT dual execution
  agreement, STaR/ReST-EM generate-filter-finetune, DeepSeek-R1 verifiable
  rewards) is bounded by test coverage, reference correctness, and rule quality.
- AI judges extend reach but carry documented limits: position bias and artifacts,
  JETTS finding competitive reranking yet weak step-level search and ineffective
  critique-guided refinement, plus correlated decision-model/generative-judge
  errors that cap cascade gains without workload-specific thresholds.
- Co-evolution mechanism is concrete: async loops vs sync joint updates with
  shared-parameter form θ(t+1) = θ(t) + α∇(R_env + R_task), via SPADE, EvoEnv,
  Self-Play SWE-RL, Absolute Zero, SPICE — but cross-generation compounding
  is still undemonstrated.

## Genuinely new vs. repackaged

- Genuinely useful: the orthogonal two-axis framing — What Improves
  (Output/Model/Harness/Environment/Improver) × Who Drives Improve
  (Human-steered/Environment-grounded/AI-facilitated/Evolving).
- It forces the question most papers dodge: what was revised versus what
  evidence guided it, encoded in Table 1 as F1–F4 feedback × T/C/G scope.
- Genuinely useful: the verifiable-RSI protocol — common starts, independent
  continuation tasks, matched continuation budgets, separately reported
  improver-construction costs.
- Companion acceptance machinery is actionable: SGM erroneous-commitment control,
  SAGE paired regression-aware acceptance, anytime-valid certificates, plus
  independent anchors when evaluators evolve (RQGM, Who Grades the Grader).
- Mostly synthesis, not novelty: Milestone II intrinsic-vs-adaptive training
  (FLAN, InstructGPT SFT+PPO, DPO/KTO/ORPO/SimPO, STaR/ReST/SPIN/Quiet-STaR,
  GRPO, SCoRe, Toolformer/ToolLLM, Memory-R1, SkillRL/SkillGym, AutoTool).
- Similarly Milestone III tool-integration (LATM/CRAFT, TroVE/ReGAL,
  ToolLibGen consolidation, GATE merge-check-prune, ContDa doc/fallback updates)
  collects known results under new labels.
- The boundary rule — only revisions changing reusable capabilities count as
  persistent, and a larger toolset alone need not improve utilization — is
  clarifying but definitional, not empirical.
- Evolving feedback (DynamicRubric/EvoRubric/GenRubric, SERPO, EvoRS,
  diagnostic reward refinement) restates evaluator drift, but anchor-removal
  evidence makes stale-feedback failure concrete rather than theoretical.

## Weaknesses and blind spots

- Thin positive base: one small MetaRSI-v1 win with declining marginals plus
  one AIDE2 null is the entire quantitative case for better improvers.
- No multi-lab replication, no cost-normalized Pareto frontier, no evidence
  that larger one-generation gains shorten the next generation.
- Cost accounting is hand-waved: Hyperagents improvement@k fixes candidate
  counts but not inference/verification cost, as the survey itself notes,
  yet offers no standard cost unit.
- Without cost normalization, "better improver" claims stay incomparable
  across harnesses.
- Judge reliability understates operational pain: correlated compact-vs-strong
  judge errors, Jev/Trust-or-Escalate threshold sensitivity, and benchmark
  poisoning that induces retained unsafe instructions even under later clean
  benchmarks.
- Survey names anchored references without pricing them; independence is
  expensive and slow.
- Safety is catalog, not control: memory accumulation degrading alignment,
  tool creation introducing vulnerabilities, SEABench locally-beneficial yet
  globally-unsafe updates, SkillJack contamination persisting after deletion,
  RSI-Control covert behaviors during next-generation training.
- Pre-commit gating and rollback are recommended but not benchmarked for
  false-positive cost or latency.
- Multi-agent RSI honestly admits social learning does not yet consistently
  beat independent learning under matched budgets, leaving GEA/Meta-Team/MASS/
  EvoMAS/SwarmRSI without a decision rule for when to use groups.
- Interference and distribution shift are under-quantified: dependency
  diagnostics, MemDerive, repository overlap, stale guidance, and interface
  change appear as qualifiers rather than measured effects.

## Applicability

- Directly applicable as an evaluation discipline, not as a turnkey RSI stack.
- Use the What/Who split to label every "self-improvement" ticket: which
  component persists, which feedback drove it, what scope (T/C/G) the test covers.
- Adopt acceptance machinery before autonomy: SGM/SAGE-style paired regression
  gating, frozen-harness transfer tests, paired runs with and without retained
  updates, versioned tasks and verifiers to separate generator from learner gains.
- For feedback design, follow the staging: environment-grounded checks where
  tests are trustworthy; AI judges only with workload-specific thresholds and
  joint error analysis; co-evolved rubrics/critics against anchored references.
- For co-evolution, prefer explicit async loops with versioned environments
  unless the team can afford coupled debugging of shared-θ updates.
- **Relevance to my work**
  - AI/ML engineering: treat post-training loops (SFT/DPO/GRPO, STaR/ReST
    generate-filter-finetune, Agent Lightning trajectory conversion) as
    intrinsic-vs-adaptive choices tested by matched-budget continuations,
    with improver-construction cost reported separately.
  - Agentic systems: apply harness lessons (LATM/CRAFT creation, ToolLibGen/GATE
    consolidation and pruning, ContDa doc/fallback upkeep, ExpeL/ReasoningBank/
    SkillWeaver retention) with empty-library and stale-skill controls, gating
    every retained skill, rule, or memory on paired regression tests.
  - Elisity data platform: map the infrastructure pattern (OpenRSI/InfraRSI
    external harness with independent verification, RSIGym/Athanor persistent
    records, RSI-Env cross-generation inheritance, rollback) onto versioned
    data, pipeline, and evaluator lineage; instrument drifted-critic,
    contaminated-experience, and poisoned-benchmark risks before automating
    curation or threshold tuning.

## What this changes

- Raises the acceptance bar: successor lift alone is disqualified; claims require
  common-start continuations, matched budgets, independent tasks, and separate
  construction-cost reporting.
- Redirects investment from bigger tool libraries toward cheaper verifiable gates:
  paired tests, anchored references, anytime-valid certificates.
- Favors async versioned co-evolution with frozen transfer checks over entangled
  shared-parameter training for most teams.
- Keeps near-term autonomy guarded: declining marginals, the AIDE2 tie,
  unverified compounding, and unpriced validation argue for retain-more,
  auto-accept-less.

## Verdict

- Best available checklist for separating persistent improvement from task-local
  luck and evaluator drift, but reliable RSI remains a protocol in search of
  a second positive result.
- Enforce its measurement rules on one existing agent loop for a quarter before
  funding any "self-evolving" expansion.
- Final call: **trial**
