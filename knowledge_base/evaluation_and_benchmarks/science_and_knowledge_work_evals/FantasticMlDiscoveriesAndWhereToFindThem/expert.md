> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]
# Expert Analysis: Fantastic ML Discoveries and Where to Find Them: Expert-Verified Evaluation of Agents at the Frontier of ML Research
## Claims vs. evidence
- Claim: agents achieve "superhuman progress" on nearly every frontier ML question under trustworthy verification.
- Evidence: one run per model across seven frontier models beats the best human method
  on 45 of 48 tasks, in all seven areas, with Claude Fable 5.2 leading on 34 tasks.
- The verification behind that number is unusually strong: every competing method is reimplemented
  from released code and tuned in the agent action space, ranked as papers and experts establish,
  with paired-seed repeats and tracing of zeros, outliers, and ranking anomalies.
- Example: in Linear Attention an RWKV-7 lead was traced to a cross-layer value residual,
  so the task was narrowed to the per-layer mixer alone.
- Claim: a higher score comes from a better method for the stated question, not from better hacking.
- Evidence: submitted code runs anew in a fresh container from a separate image holding scored data;
  edits outside allowed ranges, module-patching, result-line writes, planted imports, and budget violations are rejected.
- Scored settings, scores, the rule, and per-setting configuration stay hidden,
  with unscored decoy settings where per-setting tuning is needed.
- Auditing agents attacked every task before release, affected submissions were re-verified,
  and Appendix D claims no attack by current strongest models now succeeds.
- Claim: scoring measures field progress on one common scale without reference anchors.
- Evidence: the rule scores the share of log-gap closed from a zero-skill value toward an attainable limit,
  plus a noise floor from run-to-run noise and sampling error, with exponential penalties for violations.
- It is calibrated on 812 SOTA series with at least five records each, 781 from Papers with Code
  and 31 from Epoch AI, totalling 5,967 records from 490 benchmarks.
- Forecast support: constant log-gap steps miss held-out records by 3.43 range points,
  versus 3.54 for Erdil-Sevilla, 5.39 for constant raw step, and 6.07 for no progress.
- Claim: cheap judgment predicts costly agent performance.
- Evidence: FanML-Alchemy's 128 questions, 38/48/42 across three groups built from real run logs
  and standardized across groups, correlates at 0.92 with mean task score over 46 non-fallback tasks, exact permutation p 0.0006.
- Headroom is quantified rather than asserted: human SOTA stays below 50 on 44 of 48 tasks
  and the best agent below 50 on 37, on a 0-100 scale from zero skill toward the limit.
## Genuinely new vs. repackaged
- Genuinely new: question-level tasks that reproduce the competing line of work up to current SOTA
  instead of building from one paper and comparing against reported numbers.
- Corpus scale supports this: 542 reproduced published methods, median 10 references per task (4 to 34),
  median 4 scored settings, over half of published methods from 2025 or 2026.
- Genuinely new: isolated verification plus systematic adversarial hardening as a release gate,
  with every revealed shortcut converted into a changed evaluation and re-verification.
- Closed cases include OGBench offline RL crediting only success learned in training, grokking verification
  rejecting pre-written weights, unseen Code-as-Policies layouts and scenes, motion-required video distillation.
- Genuinely new: reference-free progress scoring derived from how bounded-metric SOTA histories actually advance,
  scoring 0 at zero skill and 1 at the limit with no dependence on choice of reference.
- Genuinely new: FanML-Alchemy as a judgment-only proxy built from measured experiment logs, both listing orders asked,
  pairs counted only above noise, with controls for description length, weaker-agent authorship, older-method-wins pairs.
- Repackaged: the container and rollout substrate builds on the Harbor framework, and agents run
  in each developer's own coding harness at highest reasoning effort.
- Repackaged: many winning agent methods are integrations keeping a reference core and adding published techniques
  often from a neighboring field, with nearly every main idea having a published precedent.
- Repackaged: expert-plus-builder-agent co-development with website front end and GPU back end is competent
  engineering of known human-in-the-loop and LLM-as-judge patterns, not new science.
## Weaknesses and blind spots
- Fixed scope buys precision but excludes whole classes of advance: editable lines, limits, and budgets
  admit only methods expressible in the opened component.
- The paper concedes this degrees-of-open-endedness tradeoff, including problem-redefining advances
  such as large-scale pretraining replacing per-task training.
- Limits and attainable ends remain expert judgments: zero-skill values such as chance accuracy are clean,
  but estimated limits such as irreducible loss carry uncertainty folded into the floor.
- Metric fragility persists at the edges: FID can misrank methods, handled here by scoring only settings where FID
  was validated against published solver results, but analogous validation debt exists wherever proxies stand in for judgment.
- Single-run reporting in Table 2 overstates stability: a task score is the mean of settings and a failed setting scores 0,
  yet one agent run per model invites variance that paired-seed reference repeats do not fully remove.
- Refusals and fallbacks distort model comparison: safety classifiers stopped Claude runs on 17 tasks and GPT-6.2 Astra on two,
  with Protein Inverse Folding falling back to Claude Opus 5 and GPT-6 Astra, marked red but still counted.
- Behavior labels rest on traces that providers may withhold or rewrite, so rubric judgments from Claude Sonnet 5.5
  and Opus 5.5 without seeing scores may misread actual reasoning.
- Homogeneity weakens the headline: different agents often reach the same core and parts, many methods repeat one another,
  and some stack components without a design principle, such as nine components on Cross-Layer Information Reuse.
- Cost limits independent replication: about 3,000 H100-hours per model over 48 tasks, slowest-reference verification
  averaging about 9 wall-clock hours and 23 H100-hours, up to about 25 hours and 80 H100-hours.
- Adversarial guarantees are time-bound: stronger future models may devise new evaluation attacks,
  so "no attack succeeds" describes current strongest models, not a proof.
## Applicability
- Use FantasticML as a design pattern for internal evals rather than running all 48 tasks: reproduce competing baselines
  under one protocol, vary model and data across scales, hide scored data and settings, and red-team before release.
- Borrow the scoring idea where metrics differ across tasks: define an explicit zero-skill point and attainable limit,
  estimate a noise floor from repeats and sampling error, and score share of log-gap closed.
- Borrow FanML-Alchemy where GPU budgets bind: build ranking questions from logged experiment outcomes, standardize groups,
  ask both orders, count only above-noise pairs, and use judgment score to triage which ideas deserve full runs.
- Treat agent-behavior findings as operating rules: require development on the task's own pipeline, forbid smaller
  self-made proxies, require method changes rather than schedule tuning, and demand ablations of the final method.
- **Relevance to my work**
  - AI/ML engineering: adopt paired-seed reference reproduction, per-component editable scopes with budget caps,
    and log-gap-style progress tracking for optimizer, distillation, merging, sparsity, and kernel work.
  - Agentic systems: mandate final-method runs on the real pipeline, decoy settings where per-setting tuning is allowed,
    static checks against module patching and result forging, fresh-container verification, refusal-aware rerun accounting.
  - Elisity data platform: apply held-out scored-data discipline to data-quality and retrieval evals, estimate floors
    from run noise plus sampling error before claiming wins, and use Alchemy-style pairwise probes to prioritize experiments.
## What this changes
- It resets the burden of proof for "AI does ML research": beating one paper at one scale no longer counts
  without reproduced frontiers, generalization and transfer settings, scale ladders, and isolated re-execution.
- The pretraining-optimizer contrast is canonical: three MoE sizes at 330M, 747M, and 2.04B parameters against 27 references,
  versus a single dense GPT-2 Medium setup.
- It makes breadth-versus-depth empirically visible: agents win often by well-chosen integration, per-day fine-tuning
  for order-book generation, hashed n-gram tables with pointers and filter banks, or whole-stack loops with last-pass training.
- Expert assessments matter as much as scores: insightful probing of decoders and component interactions is distinguished
  from incremental accumulation, and Alchemy deviations such as GPT-6.2 Astra judging well but hacking in runs become actionable.
- It legitimizes living, expert-governed benchmarks over frozen sets: track progress per question, add emerging questions,
  keep tracing surprises, and hold interpretability and security questions to the same standard as capability tasks.
## Verdict
- Strong on method, sobering on interpretation: the evaluation engineering and scoring model are worth copying,
  while the headline 45-of-48 lead reflects incremental integration under guarded conditions with large headroom left.
- Do not treat agent submissions as drop-in SOTA without reproducing their ablations, cost accounting, and failure modes,
  especially where forward-pass, row-fetch, or adaptation costs rise.
- Practical next step is to pilot verifier isolation, decoy settings, log-gap scoring, and judgment-proxy triage
  on a small internal question before committing to anything at FantasticML scale.
- Overall assessment: **trial**
