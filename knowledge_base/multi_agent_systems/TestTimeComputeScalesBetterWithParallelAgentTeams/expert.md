> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]
# Expert Analysis: Test-Time Compute Scales Better with Parallel Agent Teams
## Claims vs. evidence
- Core win claim is well supported at fixed agent budget:
  parallel teams of ten beat parallel agents on 11 of 12 tasks at 50 agents
  and 10 of 12 at 100 agents, averaging +10% at budget 10 and +27% at budget 100.
- Saturation claim is credible and quantified:
  50 agents already capture 81–100% of the 100-agent Best-of-N gain,
  and by 20 agents each task has reached 60–94% of its ~100-agent gain.
- Teams keep improving after agents flatten:
  from 10 to 20 agents each added agent contributes 1.27% for teams
  against only 0.64% for independent agents, so the gap widens with budget.
- Large-team failure is real but narrowly tested:
  ten teams of ten beat one team of 100 by 8–30%,
  the single big team drops from 64 to 100 agents on all four tasks where run,
  and falls below 100 independents on two of those four —
  but big teams exist for only 4 of 12 tasks.
- Interior optimum holds directionally:
  at fixed 100 agents the best size lies between k=1 and k=B on every tested task,
  with ten teams of ten best on three of four;
  Graph Node Classification ties at max score with two teams of 50,
  showing the optimum moves with task ceiling.
- Largest gains where solo agents rarely succeed:
  Carleson Formalization best-of-100 agents scores 19.0 vs 54.8 for best team,
  while the only agent wins are Kimi-Linear Decode and narrowly Active Learning.
- Frontier-model comparison is suggestive, not general:
  27B-model teams beat GPT-5.6-sol on 4 of 8 tasks at equal dollar cost,
  inside this harness, its judges, cooldowns, and 12h-per-agent pacing.
- Statistical mechanism gets direction better than magnitude:
  right sign on 9 of 12 tasks, good size fit on near-normal tasks
  (Graph Node Classification, Browser Exploit, Kimi-Linear Decode),
  yet overpredicts best-of-100 agents on 9 of 12.
- Longer-session test is clean within its setup:
  on Graph Node Classification 12h vs 6h moves mean only 52.0 to 52.7
  against ~3.4 points needed to justify doubling cost,
  while a team of two at equal cost adds +5.4 —
  though 6h points are read-offs from 12h-plan runs.
## Genuinely new vs. repackaged
- Repackaged: Best-of-N saturation and quality-vs-quantity tradeoff at equal compute
  restate prior inference-scaling observations the paper cites
  (Brown, Snell, Wu; sample-compute allocation literature).
- Repackaged: large-group convergence and diversity loss,
  plus flat forum sharing and orchestrator/worker variants,
  sit in the crowded ChatDev / AutoGen / debate / tree-search design space
  covered by the L–Z references.
- Genuinely useful formalization: one budget family B agents → N=B/k samples,
  spanning parallel agents (k=1) through parallel teams to one big team (k=B),
  with expected best µ+σ·a_{B/c} and leading form µ+σ·√(2 ln(B/c)).
- Genuinely actionable: the equal-budget win rule (Equation 4 / Equation 9)
  turns "teams vs agents vs longer runs vs stronger model" into a hurdle rate:
  at c=10 the required mean lift is 1.30σ, 1.09σ, 0.97σ, 0.88σ, 0.73σ
  at budgets 20, 50, 100, 200, and 1000.
- Genuinely clarifying: marginal return σ/√(B·2ln(B/c)) grows with cost c,
  so expensive teams sit on the steep early part of the Best-of-N curve
  while cheap agents are already flat (model ratio ~2.1× at B=20, measured 1.27/0.64).
- Demonstration, not theory: normal a_N≈√(2 ln N) overestimates at every tabulated N
  (N=100: exact 2.508 vs 3.035), so the Blom correction within 0.03
  is the part worth reusing.
## Weaknesses and blind spots
- Normality is load-bearing and frequently violated:
  Ad Placement Optimization agent W=0.66, Active Learning agent W=0.70,
  Multiscale Cantilever team W=0.77, MoE team W=0.59, Dabic team W=0.73.
- Ceiling and tail effects break size forecasts:
  KDA Chunk Forward looks near-normal (W=0.93) yet piles below a ceiling near 12,
  giving +0.8% predicted vs +39.8% measured;
  Ad Placement and Active Learning lower tails inflate σ and understate team gain.
- Paper's own takeaway is honest but thin:
  "captures the mechanism; accurate forecasts need a fit to the upper tail" —
  yet no upper-tail estimator is built or validated here.
- Large-budget team-of-two lead is fragile:
  75.5 vs 71.4 observed at 120 agent-hours on ten team runs,
  while normal fits predict 69.8 vs 71.6 the other way;
  the 120-hour team point is simply the best of all ten.
- Cost is agents × fixed wall-clock, not tokens or judge load:
  120s cooldowns, 36-min and 2-min re-run caps, CPU-only judges,
  zero-for-crash scoring, and capped 0–100 mappings shape µ/σ but are not varied.
- Team-size guidance stops at "interior is best":
  Equation 10 needs smooth µ_k and σ_k, which are not shown,
  and only k=10 is tested broadly — production still needs per-task k search.
- Collaboration mechanism is described, not identified:
  ALLCAPS tags in 99–100% of runs, 13-min median reply for Qwen (48-min DeepSeek),
  no deference to the run leader, best-agent posts read 1.26× vs 0.85× worst —
  none of which isolates what causes the +0.5σ to +4.4σ mean lift.
- Leader evidence is one anecdote by design:
  5 of 707 Qwen forum runs are leader-dominated, and the dissected Borden run
  (60.3 at takeover → 67.9 at last post → 73.05 final, fourth of ten k=5 runs)
  is explicitly "an observation, not a causal claim" with ~50 min of waiting cost.
- Scope is verifiable optimization only:
  every task keeps the best verified submission;
  the two MLS-Bench tasks with no running judge are the closest to messy work,
  and team results are weakest near that family.
## Applicability
- Fits directly wherever a cheap verifier exists and only the best ships:
  kernel and speedup work, heuristic and hyperparameter search,
  proof closure, code repair with hidden tests, config and prompt sweeps.
- Does not fit human-judged, taste-based, or single-shot work:
  the expected-max estimator needs resampling plus a trustworthy scorer.
- Port the hurdle-rate habit:
  pilot small, estimate Δµ and σ, compute the Equation 9 threshold for your B and c,
  and only pay 10× per sample when mean lift clears ~1σ at B≈50–100.
- Watch ceilings before scaling budget:
  KDA-style pile-ups and Graph Node Classification max-score ties mean
  harder judges or more diverse hypotheses beat more samples.
- **Relevance to my work**
  - AI/ML engineering: run parallel small-team sweeps for kernel tuning,
    training-recipe search, and harness optimization where a scorer already exists;
    keep Best-of-N over short runs as the baseline long runs must beat.
  - Agentic systems: spend multi-agent budget as several small flat forums (k≈5–10),
    not one large room or N loners; log µ/σ per team size,
    enforce distinct-hypothesis portfolios, and cap rooms before
    newest-100-titles truncation hides signal.
  - Elisity data platform: restrict to verifiable pipeline pieces —
    parser accuracy, query latency, detection rules with labeled replay;
    exclude open-ended investigation and customer-facing narrative
    where no verifier keeps the best, since variance gain does not compound there.
## What this changes
- Default scaling recipe under verification changes:
  sample teams, not agents, and stop growing one team once N=1 kills sampling gain.
- Cost argument changes:
  replace "stronger/longer/bigger must help" with a measured mean-lift hurdle;
  otherwise buy more cheap samples.
- Evaluation practice changes:
  single-agent scores understate team-sampled capability,
  including on the patched-2024 ExploitBench task in its per-agent VM,
  so safety and benchmark reports should disclose the sampling regime.
- Model selection does not change:
  DeepSeek V4.1 Flash results show teams add little once Best-of-N already
  saturates near the top on easy-for-the-model tasks.
- Statistics need does not go away:
  whole-distribution normal fits mislead exactly where teams matter most,
  making upper-tail modeling the next bottleneck.
## Verdict
- Strengths: large compute commitment (~100 independents plus 10 teams of ten per task,
  12h each, 6h on Browser Exploit), exact subset-averaged expected-best estimator
  with worked 2/4/5/7/9 example, and a falsifiable cost model that survives
  a stronger-model transfer test.
- Limits: big-team and long-session ablations are narrow,
  distributional assumptions fail where gains are largest,
  and forum-mechanism evidence is descriptive rather than causal.
- Practical read: adopt the budgeting math now,
  pilot team sampling on one verifiable workload,
  and hold off on platform-wide rollout until per-task k,
  judge cost, and tail behavior are measured locally.
- **trial**
