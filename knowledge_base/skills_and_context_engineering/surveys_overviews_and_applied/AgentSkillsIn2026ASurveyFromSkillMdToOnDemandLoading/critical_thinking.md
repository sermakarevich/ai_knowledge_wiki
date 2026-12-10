> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: Agent Skills in 2026: A Survey from SKILL.md to On-Demand Loading,
## Claims vs. evidence
- Claim: progressive disclosure solves library fit (eager crashes at N=100; 81.7% tokens saved at N=50 with Qwen3-14B). Evidence: single controlled retrieval report; strong on its own task but narrow (one skill per task, more calls, slightly higher latency, open questions on multi-skill loading).
- Claim: SkillDelta proves fit is not worth (self-enable >91% in 14/15 panels; +4.3 over random in 15/15). Evidence: unusually broad (5 benchmarks x 3 agents); decomposition (3.72 between-group vs 0.61 within-group) is honest and weakens the selection story — most gain is triage, not fine ranking.
- Claim: HEXIS runtime control beats Skill + ReAct (+16.2 avg, 15/16; text-rendered machine loses 16.8/28.0). Evidence: best-controlled ablation in the survey — the text-vs-runtime comparison isolates the mechanism; but replay validates only recorded paths and uncovered branches are missing.
- Claim: CodeHack triples NetHack progression at -86% cost. Evidence: 14 models zero-shot plus RL confirmation; yet library is hand-written (78 skills) and mixed control result (95% at 2.3x cost, more robust to ablation) undercuts the pure skills-only pitch.
- Claim: SkillOpt is best/tied-best across 7 models x 6 benchmarks x 2 harnesses (+23.5 GPT-5.5). Evidence: widest optimization coverage; but gate is held-out validation, which SAGE later shows is itself biased (Optimizer's Curse) — headline gains may include lucky accepts.
- Claim: RLHarness co-evolution works (MetroMap 16.25 to 62.00). Evidence: weakest on cycles — only two updates, best number from an earlier branch, poor cross-task transfer admitted; direction is plausible, magnitude is fragile.
- Claim: SkillGym distills documents into weights (+199 Elo, +19.10 Terminal-Bench). Evidence: large artifact (2,756 envs, 8,364 trajectories x ~49 calls); telling detail that trained-without-skills beats skill-assisted base — capability internalized, but RL is future work so SFT-only ceiling is untested.
- Claim: READ composes LoRAs without interference (+20 SuperGLUE, 72/92 appends pass). Evidence: preregistered reliability rule is a strength; BBH cluster of all 8 terminal losses localizes failure to under-learning, not forgetting — credible scoping.
- Claim: SkillEvoReg and SAGE fix acceptance (bloat down everywhere; regressions 36.5 to 0% with top score in 20/20). Evidence: SAGE's equal-budget 20-setting sweep is the most convincing gate result; SkillEvoReg's Office dip (82.49 to 81.05) is minor but shows regularization has a cost.
- Claim: 26.1% vulnerable / 5.2% malicious across 31,132 skills. Evidence: large scan with 71 patterns x 17 categories and a crisp >51 do-not-install threshold; but static-plus-optional-LLM means many scores are static-only, and clean-scan-still-unsafe is explicitly conceded.
- Claim: Gems migrate to skills Nov 17, 2026. Evidence: single TechCrunch report; format compatibility unknown by the survey's own admission — product direction signal, not technical evidence.
- Cross-cutting caveat the survey states itself: seven of nine arXiv refs are September-2026 preprints on incomparable benchmarks; numbers travel poorly across papers.
- Positive note on method: several papers report ablations and decompositions (HEXIS text-vs-runtime, SkillDelta allocation split, READ failure localization, SkillEvoReg Office dip) rather than headline-only gains, which makes the evidence easier to trust and scope.
- Net assessment: individual effect sizes are weakly supported, but the directional pattern (disclose lazily, prove worth with/without, own control flow, gate merges statistically) is supported convergently by multiple independent designs.
## Genuinely new vs. repackaged
- Genuinely new: with/without as the universal yardstick (SkillGym task filter, SkillDelta predictor, NVIDIA tier-three ship gate) — a shared evaluation idiom across independent teams, not one paper's trick.
- Genuinely new: regression testing for natural-language artifacts (HEXIS replay, SkillOpt held-out, SkillEvoReg CCV, SAGE paired test) treated as one problem family; SAGE's asymmetric penalty plus one-sided paired test is the sharpest formulation.
- Genuinely new: READ's one-way coupling (read old input subspaces, never write output subspaces) with exact canonical rewrite and zero-inference-overhead fold-in — a concrete mechanism, not a slogan.
- Repackaged: SKILL.md progressive disclosure is AGENTS.md splitting plus lazy loading; thin discovery format is old package-metadata wisdom (name/description/version/owner) applied to prompts.
- Repackaged: HEXIS finite-state compilation restates decades of workflow-engine and dialogue-manager practice; novelty is the compile-from-document plus trace-repair loop, not states and guards.
- Repackaged: SkillOpt's "textual learning rate" and SkillEvoReg's dropout/regularization are optimizer metaphors ported to documents; useful budgeting language, but the underlying search remains propose-and-validate.
- Repackaged: Trust Pipeline's five evidences (scan, dedup, benchmark, card, sign) are standard supply-chain hygiene (SBOM, CVE scan, perf gate, provenance, sigstore-style signing) renamed for skills.
- Neutral: document-to-weight distillation (SkillGym) and harness-policy co-evolution (RLHarness) apply established SFT/RL practice to a new artifact; the artifact is new, the training machinery is not — which is reassuring rather than disqualifying.
## Weaknesses and blind spots
- All preprints, no peer review: seven September-2026 arXiv IDs; no independent replication reported; strong-model confound (HEXIS compiler, SkillOpt optimizer gains scale with optimizer strength).
- Benchmark fragmentation: each paper brings its own suite; the survey warns against cross-paper comparison, which also means no ranking of approaches is licensed.
- Selection evidence is thin where it matters: progressive disclosure tested one-skill-per-task; SkillDelta's within-group gain is only 0.61 of 4.3; multi-skill composition and conflict resolution are unmeasured.
- Execution coverage hole: HEXIS cannot invent absent branches; CodeHack needs hand-built primitives; neither addresses skills that disagree with each other at runtime.
- Security incompleteness: semantic scan optional, MCP/tool-poisoning and memory-poisoning patterns listed but detection rates per category unreported; no data on false-positive burden in CI.
- Economics and ops missing by admission: skill-vs-MCP boundary, allowed-tools client support, marketplace incentives, versioning/conflict policy, and cost of maintaining paired histories and BENCHMARK.md runs are uncovered.
- Single-source product claim: Gems migration rests on one press article; building a govern story on it overreaches.
- Missing cost accounting: token savings (81.7%, 38.4–88.9%, 74%) are reported without latency, call-count, storage, or maintenance cost in the same unit, so no total-cost comparison is possible.
- Missing human factors: who writes and owns skills, how description quality is assured, and how /-picker UX scales past dozens of skills are noted (engineers prefer /) but not studied.
- Missing adversarial depth: prompt-injection and tool-poisoning categories are named, yet there is no red-team success rate against Trust-Pipeline-gated skills — the gate's protective power is assumed, not measured.
## Applicability
- Directly applicable now: thin SKILL.md + skills-ref validate, 500-line/5000-token budget, references/ one level deep, explicit shared-file declaration — cheap, reversible, tool-agnostic.
- Applicable with setup cost: progressive disclosure default; paired with/without BENCHMARK.md for frequent skills; item-by-item SAGE-style merge gate with regression tracking; count/token/complexity budgets with periodic merges.
- Conditionally applicable: HEXIS-style runtime or script-owned control flow only for ordering-critical skills (validate-before-submit, multi-branch approvals); CodeHack-style code skills only where primitives are stable and reused.
- Not yet applicable: RLHarness rebuild-plus-second-DAPO cycle and SkillGym full distillation demand harness and data investment; READ matters only once LoRA-per-capability is the storage choice.
- Pilot proposal: pick 3–5 high-traffic skills, record paired with/without deltas for two weeks, enforce the SAGE-style item-level gate on one auto-edited skill, and scan/sign the catalog in CI — then decide on runtime compilation.
- Explicit non-goal for the trial: no weight-space work (SkillGym/READ) and no harness rebuilds (RLHarness) until document-level gates show signal on our own data.
- **Relevance to my work**
  - AI/ML engineering: adopt with/without gain tracking and SAGE-style paired gates as the merge standard for any auto-edited prompt/skill; budget edit size and keep rejected-edit buffers per SkillOpt.
  - Agentic systems: default to frontmatter-first loading; never treat self-selection (>91% always-on warning) as value evidence; move hard ordering out of prose into runtime guards or scripts with replayable traces.
  - Elisity data platform: treat each connector/skill as a supply-chain unit — owner, license, skill card with geography and risk, semantic dedup, SkillSpector-class scan in CI, detached signature verify before install; rerun with/without comparisons after every base-model upgrade since skills and policies go stale together.
## What this changes
- Skills stop being "better prompts" and become versioned artifacts with tests: validation sets, replay traces, complexity budgets, signatures — the software-engineering toolkit moves over wholesale.
- The load decision splits in two: fit (retrieval, descriptions, progressive disclosure) then worth (measured gain, allocation first, fine selection second); teams that only instrument the first will over-load.
- Knowledge and control separate: documents hold what-to-know, runtimes or code hold in-what-order; re-deriving procedure each step is reframed as the defect, not the default.
- Learning direction forks by auditability need: readable/reversible stays in documents (SkillOpt), durable capability moves into weights (SkillGym/READ), co-evolution keeps both (RLHarness) — choose explicitly per skill.
- "It works with the skill" becomes inadmissible as a claim without the without-counterfactual; BENCHMARK.md-style paired evidence becomes the price of admission to the catalog.
## Verdict
- The survey's map (write to govern) is sound and its honesty about limits (preprints, incomparable numbers, single-source Gems claim, text-vs-runtime ablation, always-on selection finding) raises trust; the thin format, progressive disclosure, and with/without-plus-regression-gate practices are actionable without waiting for replication.
- The big magnitudes (+16.2, 3x, 36.5 to 0%) should be discounted as preprint best-cases on home benchmarks until reproduced on our own tasks; adopt the disciplines, not the numbers.
- For our context the cost/benefit is asymmetric: scanning, signing, skill cards, paired evals, and merge gates are low-cost insurance against supply-chain and regression risk, while runtime compilation and weight distillation are opt-in for hot paths.
- Risk of inaction is moderate: unvetted skills accumulate silently (26.1% vulnerable baseline) and auto-edits regress solved cases; a lightweight trial now is cheaper than a catalog cleanup later.
- Ending with the call this evidence supports: **trial**
