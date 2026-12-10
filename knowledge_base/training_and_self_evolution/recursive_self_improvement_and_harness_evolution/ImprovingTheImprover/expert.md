> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]
# Expert Analysis: Improving the Improver: Does Recursive Harness Improvement Emerge in Web Search Agents?

This is a rare clean negative result on recursive self-improvement, and its value lies
less in a new optimizer than in a stricter evaluation standard for "improver" claims.
The authors separate beating generation zero from compounding across generations, then show
the former happens without the latter in web-search harnesses.

## Claims vs. evidence

- **Claim 1: RHI does not reliably emerge under autonomous co-evolution.** Strongly supported.
- The fixed-reference protocol holds starting harness, traces, feedback, and budget constant, so
  `Q_x(C_t; k)` differences isolate creator capability rather than luck of the starting point.
- BrowseComp-Plus with DeepSeek-V4.1-Flash is the best case: every evolved creator beats C0, C8 has
  best recall and search-call reduction, yet accuracy capability peaks already at C1 and
  intermediate generations regress.
- DeepSearchQA shows adaptation-split `all-answers-correct` never declining while test F1 never
  surpasses C0; WideSearch F1 fluctuates and success-rate capability declines late.
- The first-vs-last trap is demonstrated, not merely asserted: C8 > C0 on WideSearch F1 would
  look like success without the generation-wise curve.
- **Claim 2: Co-evolution beats fixed-creator optimization on acquisition precision.** Moderately supported.
- BrowseComp-Plus: fixed creator cuts searches 67% but recall falls 83.8% to 82.3%; full and partial
  co-evolution cut searches further yet raise recall above 92%.
- WideSearch: both co-evolution settings beat fixed-creator Row-F1, and Item-F1 rises with extent
  of creator evolution, reaching 0.726 under full co-evolution.
- The effect size is meaningful but narrow: accuracy gains are small, within three of 40 test tasks
  on BrowseComp-Plus, and success rate does not move on WideSearch.
- **Claim 3: Benefits come mainly from early creator evolution.** Supported but task-dependent.
- Partial co-evolution frozen at generation 4 reaches 97.5% accuracy and 92.2% recall on
  BrowseComp-Plus, beating full co-evolution at 92.5% and 92.0% and improving steadily after freezing.
- On WideSearch the ordering reverses: full evolution is best, so freezing is not a universal rule.
- Acceleration `a_t` alternating in sign corroborates no sustained compounding of executor gains.
- **Claim 4: Good improvers measure rather than accumulate.** Plausible but qualitative.
- High performers have compact harnesses: epistemic constraints, diagnostic tools separating retrieval
  from synthesis failure, diagnose-edit-verify workflows with boundary guards, ledgers with kill rules.
- Low performers accumulate rules, middleware, and unenforced lessons and exhaust step budgets.
- Selection of top-three versus bottom-three creators is post hoc, so causality is unresolved:
  compactness may reflect easier trajectories as much as superior design judgment.
- **Claim 5: Local per-round attribution explains non-compounding.** Hypothesis, not proof.
- The paper observes creators diagnose within-round associations and miss cumulative side effects,
  with examples such as never-invoked subagents and a per-column hint raising mismatch 28% to 58%.
- No intervention tests longer-horizon attribution, so this remains the leading explanation rather
  than an established mechanism.

## Genuinely new vs. repackaged

- **Genuinely new: generation-wise creator capability benchmark.** Fixing `H_ref`, `T_ref`, `R_ref`
  and giving every saved creator one identical-budget edit cleanly separates improver skill from
  executor-state inheritance. This should become the default whenever "self-improving" is claimed.
- **Genuinely new: creator–executor co-evolution without performance gating.** Allowing regressions
  and retained failures makes recovery itself the test, unlike regression-accepted or selected
  evolution where the outer loop does part of the improving.
- **Useful refinement: dual Benchmark plus Integrity judging.** Assigning worst-case outcome on
  integrity violation prevents reward-hacked harnesses from scoring as progress, essential once the
  optimizer is rewarded for benchmark score.
- **Useful refinement: improvement acceleration metric.** Direction-adjusted second differences make
  "faster improvement over time" falsifiable instead of impressionistic.
- **Repackaged: compact measurement-centred harness lessons.** Diagnose-before-edit, few levers,
  reach estimation, kill rules, and separating retrieval from synthesis failure echo existing
  harness-engineering guidance from GEPA, Meta-Harness, AgentDisCo, EvoFSM, and practitioner work.
- **Repackaged: task-shaped search strategies.** Clue-ranked retrieval selection on fixed corpora,
  source selection on open web, snippet-as-pointer precision, coverage-oriented table completion
  are sensible adaptations, but they are benchmark-specific policies rather than general improver skill.
- The cross-benchmark transfer results reinforce this: BrowseComp-Plus transfers as precision,
  WideSearch as efficiency, DeepSearchQA hardly at all, and later generations do not generalize better.

## Weaknesses and blind spots

- **Small-N, high-variance regime:** 120 tasks per benchmark, 1:2 evolution-to-meta split, K=8 rounds,
  and retained stochastic regressions mean several headline deltas rest on a handful of queries.
- **Single-judge dependence:** DeepSeek-V4.1-Flash judges all runs including its own co-evolution,
  risking model-family bias in both benchmark correctness and integrity verdicts.
- **Fixed-reference realism gap:** One-round improvement from `H_ref` with empty modification history
  measures cold-start editing, not continued stewardship of a lineage the creator itself built.
- **Minimal-seed starting point inflates early gains:** Much of the C0-to-C1 jump may be obvious
  hygiene rather than improved improving; the flat curve afterward is then less surprising.
- **Stopping rule is retrospective:** Partial freezing at generation 4 is chosen and evaluated after
  the fact; there is no online stopping criterion a practitioner could deploy.
- **No cost accounting:** Search rollouts across eight generations plus meta-evaluation are expensive,
  yet there is no compute-per-point comparison against simpler fixed-creator plus human review.
- **Qualitative analysis is under-controlled:** Top-versus-bottom harness comparison does not control
  for base-model editing style, benchmark, or trajectory luck, and "local attribution" is diagnosed
  from traces rather than varied experimentally.
- **Scope boundary around parameters:** Model weights are fixed by definition of harness, so results say
  nothing about joint weight-plus-harness recursion such as Darwin–Gödel-style or RL-trained searchers.
- **Integrity judge is BrowseComp-Plus-anchored:** Generalization of the anti-hacking apparatus to table
  and set-valued tasks is less transparent than the main-task metrics.

## Applicability

- Do not treat generation count as a scaling axis for search-agent harnesses; budget additional rounds
  only with held-out generation-wise tracking and a pre-registered stopping rule.
- Prefer short co-evolution followed by freezing over open-ended recursion: evolve the creator for a few
  rounds, freeze the improver, then continue executor-only optimization while monitoring recall and cost.
- Copy the evaluation discipline even if you skip the method: fixed reference, identical budget,
  adaptation/test split, first-vs-last plus full trajectory, integrity check on traces.
- Copy the harness patterns with highest signal: epistemic failure thresholds, retrieval-vs-synthesis
  diagnostics, lightweight diagnose-edit-verify loop, per-round ledger with explicit kill rules.
- Resist middleware growth: added tools, subagents, and rules that never fire are a measured failure mode.
- **Relevance to my work**
  - **AI/ML engineering:** adopt `Q_x(C_t)`-style fixed-reference checks for any prompt, tool, or workflow
    optimizer; require repeated inter-generation gains on unseen tasks before claiming a better optimizer.
  - **Agentic systems:** trial partial co-evolution with early freeze for research and retrieval agents;
    track evidence recall per search call alongside accuracy, and enforce integrity judging on traces.
  - **Elisity data platform:** apply compact measurement-centred improver design to data-discovery and
    governance agents; demand per-edit attribution, kill rules for unused subagents and hints, and
    cross-workload transfer tests before promoting an evolved harness to production.

## What this changes

- It raises the bar for self-improvement papers: endpoint C0-vs-CK comparisons are now insufficient
  evidence, and reviewers should demand generation-wise creator curves on held-out tasks.
- It reframes harness-optimization budgets: the scarce resource is trustworthy meta-evaluation and
  stopping decisions, not merely more evolution rounds.
- It weakens near-term "intelligence explosion via harness recursion" narratives for web search while
  leaving open longer-horizon attribution, cross-lineage memory, and weight-plus-harness co-evolution.
- Practically, it suggests the current frontier is better measurement and diagnosis tooling for improvers,
  not autonomous recursion at greater depth.

## Verdict

Use this paper as a methodological corrective and a source of harness-design heuristics, not as a recipe
for recursive gains. Its negative result is credible within its scope, its protocol is worth copying, and
its stopping-time warning should constrain production ambitions. Overall: **watch**
