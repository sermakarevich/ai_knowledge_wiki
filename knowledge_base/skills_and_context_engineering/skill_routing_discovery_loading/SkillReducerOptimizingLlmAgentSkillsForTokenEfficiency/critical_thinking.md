> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: SkillReducer: Optimizing LLM Agent Skills for Token Efficiency

## Claims vs. evidence

- Claim: 48.0% description and 39.0% body reduction with preserved quality. Evidence is strong on its own terms: N=600 skills, 95% CIs reported, hybrid scoring with kappa=0.939 judge validation.
- Claim: 100% routing preservation. Holds only after excluding 10.7% obsolete skills that never triggered even with originals, and Qval is conditioned on queries the original already passed — a forgiving denominator.
- Claim: retention 0.949 beating four token-matched baselines (p<=0.003). Controlled-budget design is a real strength; N=50 is modest but sign tests on non-tied pairs are appropriate.
- Claim: less-is-more (86.0% scoreC>=scoreA, C3 dedup-only 0.944>0.939). Plausible attention-dilution story, but retention caps at 1.0, so magnitude of wins and losses is hidden.
- Claim: end-to-end 26.8% input savings, theory 30.9-57.4%. Theory (rho=0.383, alpha~0.63, p~0.30) brackets measurement, yet p=0.30 comes from Gate 2 tool-call logs, not production traffic.
- Claim: generalization (mean retention 0.965 across five models, 0.944 on OpenCode). Directionally convincing; OpenCode slice is only 30 skills x 3 tasks, and GPT-OSS-120B used flat injection, weakening the progressive-disclosure part of that claim.
- Claim: wild-scale 77.5% core reduction (198 skills). Achieved with Gate 1 only, no Gate 2 feedback, and faithfulness pass 74.7% — not comparable to the 39% Gate-2-guarded figure.
- Note: 600-skill eval mixes 87 official, 464 community, and 49 wild skills, so headline means skew toward short community bodies while SkillsBench (359K to 84K) shows the long-skill upside.
- Note: per-unit paraphrase-and-polish after DDMIN is accepted only if routing still passes, which disciplines the 56.5% compress-only vs. 44.6% generate-then-compress description gains.

## Genuinely new vs. repackaged

- New: framing skill cost as Cost(s)=|s.d|+|s.b|+sum|r| with routing-equivalence plus functional-retention constraints, and mapping each empirical finding to a pipeline stage.
- New: Stage 1 adversarial delta debugging over semantic clauses — TF-IDF distractors plus an LLM-generated shadow skill, DDMIN to 1-minimal, then Claude Code CLI REALTRIGGER validation with up-to-three-step selective restore.
- New: taxonomy-driven progressive disclosure for skills — classify into core/background/example/template/redundant, keep only compressed core always-loaded, annotate references with when/topics for agent-driven read_file.
- Repackaged: software debloating and program-slicing analogies, DDMIN itself, and the compression baselines (LLMLingua, direct LLM rewrite, truncation).
- Repackaged: progressive disclosure as an authoring pattern; the contribution is automating monolithic-to-tiered conversion with Gate 1 faithfulness and Gate 2 promote-to-core repair, not inventing the pattern.
- Synthesis judgment: the pieces are borrowed, the composition — routing oracle plus structure-aware split plus task-gated repair — is a genuine, well-scoped engineering contribution.

## Weaknesses and blind spots

- Oracle realism: simulated router (4 TF-IDF distractors + 1 shadow) is far simpler than production routing over hundreds of skills; order randomization helps but semantic-clause monotonicity required by DDMIN is asserted, not shown, and contradicted by the paper's own less-is-more finding.
- Circularity: DeepSeek-V3 segments, classifies, compresses, and partially judges; Qwen3.5 evaluates and judges the rest. Silhouette 0.393 is moderate, not strong, and the n=15,107 taxonomy rests on a 90-skill stratified sample.
- Evaluation construction: 5 LLM-generated tasks per skill, mixing core-only and needs-reference, cannot cover deployment tail; authors concede failures come from incomplete Gate 2 coverage and interleaved rules-in-examples (14% regress).
- Metric leniency: retention defaults to 1.0 when the original fails, and 19.8% ceiling cases (D=A=C=1.0) are excluded in non-ceiling analysis — both flatter reported quality.
- Missing systems costs: up to 6 read_file calls per task add latency, failure modes, and output-token risk; output inflation is reported tiny (+1.7% mean) but not broken down by needs-reference tasks where loading is heaviest.
- Cost arithmetic: $14-18 for 600 skills assumes $0.3/M open-model pricing and 20-40 calls/skill; at frontier pricing or with Gate 2 re-runs the payback period lengthens, and no production A/B on spend is shown.
- Single-ecosystem validation: REALTRIGGER depends on Claude Code CLI stream-event parsing; cross-framework evidence is one 30-skill OpenCode snapshot.
- Reporting gap: marketing-strategy-pmm (87 to 32 tokens, 2,543 to 540 body, 12,019 to 540 core-only) is a best-case showcase; variance across the 490 analyzed skills is acknowledged but not decomposed by skill type.

## Applicability

- Directly applicable as a build-time skill linter/preprocessor: description minimization, body-reference split, dedup, when/topics annotations, and Gate-2-style task gates in CI.
- Most valuable where skills are large, reference-heavy, or frequently invoked; tiny single-file skills (<500 tokens, 58.8% reduction class) save little in absolute terms.
- Requires a router that supports lazy reference loading (read_file/skill tool); flat-injection agents keep bodies but lose the expected-cost benefit.
- **Relevance to my work**
  - AI/ML engineering: adopt the taxonomy checklist (core vs. background/example/template/redundant) and Gate 1 faithfulness check as a code-review gate before merging prompt or skill changes.
  - Agentic systems: trial Stage 1 description tightening plus selective-restore validation to cut router candidate-pool tokens, and instrument reference-load rate p per skill instead of assuming 0.3.
  - Elisity data platform: trial progressive disclosure for data-connector and policy skills (keep connection rules and guardrails in core; defer schema dumps, examples, runbooks to annotated references), and use Gate-2-style core-only vs. needs-reference tasks to catch over-eager deferral before rollout.

## What this changes

- Shifts skill optimization from uniform pruning to structure-aware separation of concerns: route with minimal descriptions, execute with minimal cores, document on demand.
- Makes reference deduplication the safe default — C3 alone retains 1.000 and slightly beats the original — while full taxonomy compression needs the feedback loop.
- Reframes skill maintenance as lifecycle management: ~10% of skills are obsolete against stronger models, and Gate 2 doubles as a retirement detector, not just a quality gate.
- Lowers the bar for aggressive compression: retention holds flat (0.910-0.956) from <20% to >80% compression, so the risk is in misclassification of interleaved content, not in ratio itself.
- Still leaves open production proof: expected savings assume eval-time loading behavior; real savings need per-skill load logging and latency accounting.

## Verdict

- Strongest result: token-matched outperformance with taxonomy as the decisive component (6.8pp gap without it, 81.6% feedback recovery).
- Biggest caveat: quality is guarded by LLM-generated tasks and a lenient retention metric, with production loading behavior unmeasured.
- Practical path: run dedup plus description tightening first, gate body restructuring behind task tests, measure p and latency live.
- For teams with a growing skill library and tool-capable agents, the evidence justifies piloting rather than ignoring or blindly adopting.
- **trial**
