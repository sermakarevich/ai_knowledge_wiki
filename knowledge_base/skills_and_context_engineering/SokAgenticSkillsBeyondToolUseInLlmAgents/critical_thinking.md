> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: SoK: Agentic Skills -- Beyond Tool Use in LLM Agents

## Claims vs. evidence
- S = (C, π, T, R) claimed minimal by elimination (no C loses selection,
  no T loses composability, no R loses invocability, no π loses execution).
  Asserted, not proved; orchestrator-external C/T already weaken minimality.
- Headline +16.2 pp curated (24.3% → 40.6%) vs −1.3 pp self-generated rests
  on one source: SkillsBench (86 tasks, 11 domains, 7 configs, 7,308 trajectories).
  Paper itself calls these interpretive hypotheses; benchmark is Feb 2026, non-peer-reviewed.
- Domain variance (+51.9 pp healthcare, +41.9 pp manufacturing, +4.5 pp SWE,
  +6.0 pp math) attributed to pretraining procedural-grounding gaps, but listed
  confounders (task construction, verifier strictness, authoring quality) are untested.
- Strongest result is conciseness: 2–3 modules +18.6 pp vs 4+ skills +5.9 pp;
  detailed +18.8 pp vs comprehensive −2.9 pp. Coheres with Pattern-1 disclosure; actionable.
- 16 of 84 tasks degrade with skills (worst −39.3 pp on strong baselines):
  supports C-gating, and warns skills can harm — quality beats availability.
- Compute equalizer (Haiku 4.5 + skills 27.7% beats Opus 4.5 without 22.0%)
  is single-benchmark with no token/latency accounting despite Table 4 context cost.
- Security evidence is best-grounded: ClawHavoc 1,184 malicious skills, 36.8% flaw rate,
  12 publishers (one with 677 packages), Snyk 283/3,984 leaking secrets, hundreds of
  3,016 VirusTotal-malicious, 135,000 exposed instances in 82 countries, AMOS payloads.
- Verification pilot (39 cases, 4 VirusTotal-Benign caught, zero false positives)
  is promising for skill-native audit but too small for certification claims.

## Genuinely new vs. repackaged
- New: R as explicit invocability atop Sutton options (I, π, β) with C≈I, T≈β;
  RL options lack this runtime-composition contract.
- New: tuple-level attack map (R squatting, C-poisoning, π payload, T evasion) plus
  pattern risk matrix (marketplace Critical; code/self-evolving/meta High) and Table 4
  trade-offs with co-occurrence data (median 2 patterns, 1+7 most common, 4-pattern outliers).
- New: quantified curation–scalability and availability-vs-quality theses, with defense
  in depth mapped to layers (binary scan for π-code, native audit for π-NL/C, runtime monitor for T).
- Repackaged: lifecycle restates Voyager/Reflexion/AgentTuning/FireAct/Eureka lineage;
  HTN/BDI/STRIPS and ACT-R chunking frame but add little predictive power.
- Repackaged: marketplace governance (signing, audit, monitoring, pinning) and T1–T4
  tiers rename npm/pip and sandbox privilege practice; stickiness is the main twist.
- Synthesis still valuable: first skill-centric cut from acquisition to governance, and the
  representation × scope matrix exposes real gaps (policy+marketplace, NL+workflow).

## Weaknesses and blind spots
- Single-benchmark dependence: all headline deltas trace to SkillsBench; Voyager
  self-verify and AgentBench cross-env corroboration is partial and indirect.
- No latency-accuracy economics: retrieval latency, token burn, composition multipliers
  acknowledged open, so +pp cannot be weighed against serving cost.
- No conflict resolution for C1=C2=1 beyond similarity heuristics or ad-hoc LLM
  judgment; HTN-specificity fix is future work yet composition assumes it works.
- C is binary in theory, scored-threshold in practice; calibration and adversarial
  robustness of C unexamined despite C-poisoning as first-class attack.
- NL audit is partly circular: LLM review of π-NL/C inherits the injection fragility
  it detects; 80/30 reputation bands look stipulated without calibration.
- Corpus bias: 24 deep systems from ~180→65 retained, mostly 2023–2024 research;
  LangChain/LangGraph, DSPy, AgentHarm, InjectAgent under-represented; industry missing.
- Non-exclusive patterns aid description but weaken falsifiability; Table 5 clusters
  in code+game/SWE so enterprise-data generalization is extrapolated.
- Governance economics, liability, certification incentives, and drift maintenance
  are problem statements without mechanisms, owners, or cost models.

## Applicability
- Use now: Pattern-2 code skills with container sandbox, static analysis,
  dependency scan, version pinning; Pattern-3 gates on risky sequences.
- Keep skills focused (2–3 modules, detailed not comprehensive); gate admission
  like CI against held-out verifiers before library entry.
- Avoid blind import: open Pattern-7 marketplace without provenance plus
  pre-publication scan and confinement; unconstrained Pattern-4/6 self-evolution
  in open domains (−1.3 pp average, compounding-error risk).
- **Relevance to my work**
  - AI/ML engineering: version skills like library functions with regression tests;
    require measured +pp net of token/latency cost; distill traces to compact code.
  - Agentic systems: explicit C predicates with logged thresholds, T with
    success/failure split, stable R schemas; two-stage routing (embedding recall
    + LLM precision); recovery as first-class skill at equal-or-higher trust.
  - Elisity data platform: data-access skills are Tier-4 blast radius — default Tier-1,
    runtime-enforced per-tenant sandboxing, provenance signing, dependency audit,
    version pinning, NL/code separation, continuous monitoring for drift and leakage.

## What this changes
- Default shifts from prompt-more to curate-less: fewer sharper verified skills win;
  conciseness becomes a correctness control.
- Bottleneck moves from generation to verification-gated admission: no self-generated
  candidate enters without deterministic execution feedback (Voyager/Eureka lesson).
- Marketplace velocity (10,700 ClawHub skills in weeks) becomes risk signal: 36.8%
  flaw rate without signing/scanning; VirusTotal-Benign ≠ safe for NL/C attacks.
- Representation choice becomes governance choice: NL easy to author yet hard to govern;
  code the reverse; hybrid buys flexibility at boundary-ambiguity cost.

## Verdict
- Strong as systematization and risk map, thin as causal science: adopt taxonomy plus
  trust-tier discipline and focused-skill heuristic, but replicate deltas locally first.
- Build a private curated library with CI-gated sandboxed execution now; admit community
  and self-evolving sources only behind scans, caps, and per-iteration gates.
- Overall call: **trial**
