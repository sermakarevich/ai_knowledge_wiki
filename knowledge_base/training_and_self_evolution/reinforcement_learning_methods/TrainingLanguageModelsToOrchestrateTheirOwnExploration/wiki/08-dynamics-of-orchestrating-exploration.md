[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# The Dynamics of Orchestrating Exploration
**In one sentence:** LOrE's gains come specifically from exploring diverse parallel directions — which sequential depth cannot replace — but its orchestrator still becomes increasingly committed to unsound approaches with depth, causing the eventual test-time plateau.
## Key points
- Restricting LOrE-RL-9B to K = 1 or K = 3 directions per turn, even when compensated with more turns at matched token budgets, fails to recover K = 5 performance on TCSBench and ArxivMath, while K = 3 matches K = 5 on the easier IMO-ProofBench.
- Replacing distinct orchestrator-proposed directions with duplicates at fixed compute consistently lowers performance: D = 1 gives 29.0 / 32.6 / 57.8 versus D = 2 giving 31.8 / 36.8 / 61.9 on TCSBench / ArxivMath / IMO-ProofBench.
- New directions keep contributing late: among successful LOrE-RL-9B TCSBench trajectories (≥ 5/7, up to T = 12), half contain at least one key direction at turn five or later and 20% at turn seven or later, with new directions accounting for a substantial share.
- Pass@k over k independently sampled complete LOrE trajectories (each up to T = 12) on ArxivMath keeps improving substantially with k, even though single-trajectory test-time scaling plateaus — the same policy can solve from a fresh start problems where a single trajectory stalls.
- On ArxivMath with LOrE-RL-27B, the fraction of directions pursuing unsound approaches stays relatively stable across turns, but the orchestrator's selectivity in abandoning unsound over promising approaches declines substantially with depth, and after abandoning an unsound approach it increasingly returns to old approaches rather than new ones.
- Oracle hints identifying the current approach as unsound consistently increase abandonment, yet even with hints late-stage continuations abandon unsound approaches less often than early-stage continuations without intervention, indicating a behavioral unwillingness to abandon rather than mere failure to recognize flaws.
- The chunk hypothesizes contraction persists because the orchestrator conditions on growing accumulated context dominated by established approaches — LOrE accumulates it more slowly than a CoT by retaining only compact execution summaries, delaying but not removing contraction — and outcome-based RL further rewards producing a final answer within budget.
---
## 6.1 Does Exploration Diversity Matter?
**Covers:** Section 6–6.1 (depth-vs-breadth tradeoff; reduced-diversity ablation; key directions over time)

The chunk asks whether LOrE benefits specifically from exploring diverse directions, or only from more general test-time compute such as additional sequential refinement/verification or more independent parallel attempts:

> "Neither mechanism requires exploring more broadly, and both could be amplified through training within existing reasoning harnesses."

### Parallel breadth vs sequential depth (Figure 10)
Setup: evaluate LOrE-RL-9B restricted to the first K ∈ {1, 3} directions proposed per turn (default K = 5), compensating smaller K with more turns, and compare at matched token budgets. The default K = 5 run is evaluated at turns T ∈ {0, 2, ..., 12} by forcing final-answer generation at each depth for non-terminated trajectories; performance is plotted against mean total tokens generated.

![Depth vs breadth tradeoff: IMO-ProofBench](images/source-p19-1.png)
![Depth vs breadth tradeoff: TCSBench](images/source-p19-2.png)
![Depth vs breadth tradeoff: ArxivMath](images/source-p19-3.png)

Figure 10 caption (verbatim): *"Depth-vs.-breadth tradeoff for test-time scaling performance of LOrE-RL-9B."* Finding (verbatim): *"Maintaining sufficient parallel breadth generally yields better performance than compensating for fewer directions with additional sequential depth, particularly on TCSBench and ArxivMath."*

Details:
- Even with extra sequential turns, K = 1 or K = 3 fails to recover K = 5 on TCSBench and ArxivMath.
- On IMO-ProofBench, K = 3 achieves comparable performance to K = 5, suggesting less parallel exploration may suffice on relatively easier problems.
- K = 1 and K = 3 perform similarly on TCSBench and ArxivMath; one possible explanation offered is that *"sufficiently challenging problems require broader exploration before good approaches are discovered."*
- Summary claim: *"sequential depth cannot always substitute for broader parallel exploration, particularly on challenging problems."*

### Reducing direction diversity at matched compute (Table 8)
Setup: LOrE-RL-9B with T = 12 as usual; at each turn t, let K_t be the number of directions proposed, retain the first d_t = min(D, K_t) directions in original generation order, and replace the remaining K_t − d_t directions with duplicates sampled uniformly from those retained. All K_t directions are executed; because execution is stochastic, repeated directions can still yield different findings, as in parallel sampling. Unlike the breadth-depth experiment, compute allocation is held fixed, testing whether explicitly proposing distinct directions helps beyond stochastic exploration.

| Directions retained | TCSBench | ArxivMath | IMO-ProofBench |
|---|---|---|---|
| D = 1 | 29.0 | 32.6 | 57.8 |
| D = 2 | 31.8 | 36.8 | 61.9 |

Table 8 caption (verbatim): *"Benchmark performance of LOrE-RL-9B under reduced exploration-direction diversity."* Finding (verbatim): *"Exploring a greater diversity of directions consistently improves performance."* The chunk adds that replacing distinct directions with duplicates consistently lowers performance with especially large effects on TCSBench and ArxivMath, and retaining two directions recovers some gap but remains below the unaltered setup — allocating attempts to distinct high-level directions beats repeatedly investigating fewer directions even with independent rollouts, particularly on open-ended problems.

### New directions contribute key ideas throughout exploration (Figure 11)
Setup: analyze successful LOrE-RL-9B trajectories on TCSBench (defined as scoring ≥ 5/7) with up to T = 12 turns; use GPT-6.1-Sol (`medium`) to classify each executed direction as new / continuation / verification and to identify key directions that make explicit contributions toward at least one rubric item; analyze cumulatively backward from each turn cutoff (key directions at that turn or later).

![Key directions across turns in successful rollouts](images/source-p20-1.png)

Figure 11 caption (verbatim): *"Key directions identified across turns in successful LOrE-RL-9B rollouts."* The orange line is the % of rollouts with at least one key direction at or after each cutoff; the blue line is the % of those later key directions classified as new directions. Finding (verbatim): *"New key directions continue to emerge late into exploration."* Numbers: half of successful trajectories contain at least one key direction at turn five or later, and 20% contain one at turn seven or later, with new directions accounting for a substantial fraction of these contributions.

## 6.2 Why Does LOrE Eventually Plateau?
**Covers:** Section 6.2 (pass@k vs orchestration plateau; orchestrator commitment analysis; oracle-hint intervention; contraction hypothesis)

Although LOrE sustains productive exploration beyond 1M tokens, its performance eventually plateaus (Figure 7 in the paper). Two candidate limits are discussed: accumulating executor errors (supported by executor-swapping experiments in Section 5.3, mitigable by stronger executors via normal RL techniques) and, studied here, the orchestrator itself becoming increasingly committed to existing directions — i.e., *"exploration contraction persists even under learned orchestration, despite its substantially delayed onset relative to standard CoT reasoning."*

### Parallel sampling and the limits of orchestration-based exploration (Figure 12)
Setup: on ArxivMath, independently sample k complete LOrE trajectories each with up to T = 12 orchestration turns, and measure pass@k (probability at least one produces the correct answer).

![Pass@k scores on ArxivMath](images/source-p21-1.png)

Figure 12 caption (verbatim): *"Pass@k scores on ArxivMath."* Finding: pass@k *"continues to improve substantially with k"*, which together with the single-trajectory plateau suggests LOrE *"does not recover all the benefits of parallel exploration through additional orchestration turns, as individual trajectories can stop making progress even on problems that the same policy can solve from a fresh start."* Hypothesis: accumulated context, which independent restarts discard, increasingly constrains the orchestrator to established approaches, including bad ones.

### The orchestrator becomes increasingly committed to unsound approaches (Figure 13)
Setup: analyze directions proposed by LOrE-RL-27B on ArxivMath; use GPT-6.1-Sol to identify each direction's underlying approach and classify it as promising (useful toward solving), unsound (unable to succeed even if executed correctly), or unclear, using the reference solution; track approaches across turns, where the orchestrator abandons an approach if no direction in the next three turns pursues it.

Three findings:
- (a) The fraction of directions pursuing unsound approaches remains relatively stable across turns — the orchestrator does not increasingly pursue them at greater depths.
- (b) While the orchestrator initially abandons unsound approaches far more readily than promising ones, this selectivity declines substantially with depth.
- (c) Even after abandoning an unsound approach, it increasingly returns to previously explored (old) approaches rather than pursuing new ones with increasing depth.

Cost (verbatim mechanism): *"each turn spent on an unsound approach adds its findings to the accumulated context, where subsequent directions and executors may build on them"* — diverting compute from better alternatives and propagating flawed results into the final answer, likely contributing to the plateau.

### Targeted feedback does not fully restore abandonment (Figure 14)
Setup: resume LOrE-RL-27B trajectories from intermediate states where an unsound approach is still pursued and not explicitly rejected; allow up to three additional orchestration turns; compare continuing without intervention versus an oracle hint identifying the current approach as unsound without revealing a correct approach.

![Abandonment of unsound approaches under targeted feedback](images/source-p22-1.png)

Figure 14 caption (verbatim): *"Abandonment of unsound approaches under targeted feedback at different turns."* Finding (verbatim): *"Oracle hints increase the likelihood of abandoning unsound approaches, but become less effective at greater exploration depths."* Specifically, even with oracle hints, late-stage continuations abandon unsound approaches less often than early-stage continuations without intervention. The chunk concludes the issue is behavioral — *"the orchestrator becoming increasingly unwilling to abandon bad approaches even if it knows they are unsound"* — not solely failure to recognize flaws.

### Why exploration contraction persists in LOrE
Hypothesis: contraction persists because the orchestrator, unlike a single CoT, conditions exploration on growing context containing prior work. LOrE accumulates this context far more slowly than a CoT because it retains only compact execution summaries rather than every generated token — likely delaying contraction's onset — and can explore several directions in parallel for broader coverage. Nevertheless, accumulated context becomes increasingly dominated by established approaches, making qualitatively different directions progressively harder to generate as natural-language continuations (as in CoTs); outcome-based RL further reinforces this by rewarding a final answer within budget. This motivates future context-management work that preserves useful findings while discarding unproductive context that reinforces contraction.
