> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: A Systematic Survey of Agentic Skills: Architecture, Lifecycle, and Security

## Claims vs. evidence
- Claim: six-tuple `s = (A, I, C, T, π, E)` unifies the field.
- Evidence: strong as taxonomy — triad of modularity, late binding `A(xt,g)`,
  and procedural `π` cleanly separates skills from prompts, memory, workflows, tools.
- Claim: externalized skills fix long-horizon reliability and reusability.
- Evidence: mixed. SkillsBench (87 tasks / 8 domains) and SkillLearnBench
  (20 tasks / 15 sub-domains) show gains, but with curated/oracle subsets.
- Claim: routing scales to 10^4–10^5 skills via hierarchies and graphs.
- Evidence: partial. SkillRouter holds sub-second latency at 80K and AgentSkillOS
  beats flat pools, yet metadata-only routing drops 31–44% and dense retrieval
  saturates from semantic crowding beyond ~10^3 files.
- Claim: lifelong co-evolution compounds capability.
- Evidence: weak. CoEvoSkills' isolated surrogate verifier is elegant, but admitted
  policy-skill co-adaptation drift and shared-API benchmark contamination
  undercut generality; refactor can cause catastrophic regression.
- Claim: Zero-Trust defenses make open registries safe.
- Evidence: aspirational. SemiA proofs, STARS/RouteGuard audits, SkillSec-Eval (327)
  are real, but SFS packing evades 8 scanners >90% and Proteus hits 40–90% ASR@5.
- Credit: inclusion of null results — OffensiveCS-Eval (120+ CTF, p=0.71, zero gain)
  and SkillsInWild (34K skills, oracle-vs-autonomous gap) — raises credibility.

## Genuinely new vs. repackaged
- New: six-tuple plus permission gate `Ts ⊆ Tpermitted(xt)` mapping each threat
  class to a component; unverified `I`/`A` named as zero-click escalation path.
- New: nine-stage lifecycle as reference architecture from discovery through
  governance, with formal update `Mt+1 = Mt \ Ev ∪ {s*}` and utility `U(s)`.
- New: verifiability-vs-portability tradeoff (none → schema → AST → formal),
  plus the gap that no format verifies prose `I` or activation `A` pre-runtime.
- New: failure-signal taxonomy (positive-only vs contrastive vs rejection filter)
  and four-way `V(s)` gating; bandwidth hypothesis as a boundary condition.
- Repackaged: RL option discovery (10^4–10^6 rollouts), Voyager induction (1–5 traces),
  MemGPT paging, ReAct/CRITIC/Self-Refine, hybrid `α`-weighted retrieval — relabeled.
- Repackaged: supply-chain audits (80.0% of 49,943 OpenClaw deviate; 1.43M-node graphs;
  hallucinated-dependency squatting; 33.6% benign-composition ASR) — npm/PyPI lessons
  in agent costume; valuable mapping, not new science.

## Weaknesses and blind spots
- Citation hazard: bulk of evidence is 2026 arXiv preprints, unreviewed;
  many effects reported qualitatively ("substantial", "severe") without intervals.
- Missing economics: `U(s) = E[ΔR] − λ·Cost(s)` formalized but never priced;
  no curves for when skills beat prompt caching, fine-tuning, or better env feedback.
- Under-specified activation: `A(xt,g)` carries correctness, cost, and security,
  yet learning and validating `A` gets less attention than synthesizing `I`/`π`.
- Human-factors gap: usability reduced to pre-condition disclosure plus markdown;
  no authoring cost, review burden, or HITL scaling data beyond AgentClick.
- Realism gap: oracle benchmarks overstate value; TaskBench exponential decay with
  DAG depth and SkillsInWild distractor collisions may not transfer to noisy pools.
- Defense deployability gap: offline audits are zero-latency but bypassable;
  runtime judges cost medium-high latency and suffer sycophancy and missed payloads.
- Second-order risks noted but unsolved: Ncrit capacity phase transition forcing
  multi-agent partitioning, backward interference from fine-grained skills,
  and co-evolution poisoning lack prescriptive mitigations.

## Applicability
- Use as design checklist: six-tuple schema, three-tier SOP loading
  (30–100 token metadata → 200–5,000 token instructions → on-demand scripts).
- Use hybrid retrieval (`Scand` via dense + BM25) with cross-encoder rerank,
  activation plus permission gates, sandbox plus contract checks.
- Prefer localized DAG repair `O(d^h)` over global `O(N)` replanning (GraSP pattern).
- Apply autonomous RL discovery only where rewards are dense and rollouts cheap;
  otherwise use inductive synthesis with sandbox tests and contrastive mining.
- Avoid static skills where env feedback is high-bandwidth (typed CLIs, stderr
  plus exit codes) — per bandwidth hypothesis they add context cost without gain.
- Treat public registries as adversarial: vet, sandbox, sign, and scope capabilities.
- **Relevance to my work**
  - AI/ML engineering: adopt `V(s)` admission (AST lint, sandbox unit tests,
    LLM-judge, HITL for high-risk) and prune by `U(s) < γprune` with decay tracking.
  - AI/ML engineering: monitor SkillOps-style debt across utility, compatibility,
    risk, validation, redundancy; dedupe with SkillClone-like detection.
  - Agentic systems: implement progressive disclosure (`es` at search, full `I`/`π`
    only on `A=1`), capability gating, and mutable `Σt` state for `O(1)` footprint
    instead of append-only `O(T^2)` histories.
  - Agentic systems: add SkillTracer-style attribution and traceback-in-prompt repair;
    enforce interface contracts to contain co-adaptation drift.
  - Elisity data platform: treat connectors and pipeline templates as skill supply chain —
    require SBOM-like graphs, description-vs-implementation audits, least-privilege
    ACLs, and secret-egress scanning for `.env`/AWS/token exfiltration.
  - Elisity data platform: sign provenance before catalog admission; isolate community
    packages from production credentials by default.

## What this changes
- Mental model: replace "prompt vs fine-tune" with "what are this skill's `A`, `C`,
  `T`, and who verifies them at what cost" — unverified `I`/`A` is the surface.
- Practice: retrieval quality dominates library size; past hundreds of files,
  curation plus full-text plus graph structure beats adding more skills.
- Practice: mine failures, not just successes — paired success-failure traces and
  error-analyst agents (Trace2Skill pattern) beat positive-only induction.
- Practice: budget for curation as an ongoing operator `U/Ev`, not a one-time import.
- Strategy: default to private curated registries with versioning and contracts;
  quarantine ClawHub-class sources until Datalog proofs, sandboxing, and signatures work.

## Verdict
- Best available map for organizing skill work, with unusual candor on fragility,
  null results, and supply-chain risk — but still a taxonomy with preliminary numbers,
  not a validated architecture at open-registry scale.
- Use as scaffolding and guardrails, not as proof that skills always help or that
  current defenses hold under adaptive attack.
- **trial**: pilot one curated library with gated admission, measured `U(s)`,
  and sandboxed execution; **watch** open-registry auto-evolution until replication hardens.
