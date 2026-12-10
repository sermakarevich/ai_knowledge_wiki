> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Training Language Models to Orchestrate Their Own Exploration — Intermediate

## The problem

Long chain-of-thought reasoning looks like search, but in practice it stops searching.
On TCSBench, a set of 120 research-level theoretical computer science problems built from 60 recent STOC and FOCS papers, the authors annotate failed Qwen3.5-9B trajectories by splitting each into eight equal-token octiles and labeling every high-level direction as new, continuation, or verification.

The share of reasoning devoted to genuinely new directions falls from 58% in the first octile to less than 5% in the last octile, even though every trajectory in this sample is a failure scoring below 5 out of 7.
In other words, the moment when the model most needs an alternative is exactly when it keeps refining and verifying the approach that is already failing.

Token-level measurements tell the same story.
Averaged next-token entropy in non-overlapping 1,024-token windows decreases with position, so later tokens become more predictable than earlier tokens.
When the authors delete either the four immediately preceding 4,096-token blocks or the four earliest blocks and measure the entropy increase, the penalty for deleting recent blocks is consistently larger than for deleting equally sized early blocks, yet both penalties shrink with depth.
Later reasoning is therefore both more predictable than early reasoning and more locally dependent on recent context than on distant context.

The practical consequence is that outcome-based supervision, which rewards only reaching a correct answer within a fixed budget, gives the model little control over how it spends test-time compute.
Settling early on a plausible approach and spending the remaining budget refining, verifying, or repairing it is locally rewarded, while a jump to a qualitatively different region of the search space becomes harder to generate as a natural continuation once one approach has been developed at length.

Standard harnesses that add more calls do not fix this by themselves.
Reasoning Cache, which extends sequential reasoning through compaction, and Recursive Self-Aggregation, which combines parallel sampling with iterative aggregation, both still show a sharp decline in new-direction share as the number of sequential turns grows, compared with the high early-turn exploration rate.
The diagnosis is architectural: both harnesses still rely on individual chain-of-thought calls to discover new directions, so if each call contracts toward established approaches, more calls mainly produce more refinement of the same region.

## Main ideas

1. **Exploration contraction as a measurable failure mode.** The paper turns a vague feeling that long reasoning gets stuck into a direction-level metric plus token-level corroboration. Directions are defined as distinct high-level lines of work on the problem or a substantial subproblem, and the drop from 58% new-direction reasoning in the first octile to under 5% in the last octile on failed trajectories, paired with falling entropy and shrinking context-deletion penalties relative to full-context baselines, makes contraction falsifiable rather than anecdotal.

2. **The LOrE orchestrator-executor harness.** The fix separates what to try from how to try it. An orchestrator proposes K explicit directions per turn from the problem plus accumulated context, independent executors investigate them in parallel and return compact summaries, and the summaries concatenate into growing context for up to T turns until the orchestrator stops and writes the final answer. Exploration then proceeds through explicit jumps across calls, while each executor retains pressure to develop its assigned direction in depth.

3. **Synthetic midtraining for orchestration priors.** Because prompted base models orchestrate poorly and their proposal traces reproduce the same pathologies, the pipeline discards proposer chain-of-thought entirely and trains only on curated outputs plus judgments. It proposes up to five candidates per turn from a model mixture, uses GPT-5.6-Luna to remove overlaps and rank by expected usefulness for further exploration rather than eventual correctness, executes up to three with DeepSeek-V4-Flash, iterates until a judge deems coverage of the reference answer sufficient, and then synthesizes forward-looking orchestration reasoning that explicitly considers and rejects redundant or lower-ranked options. Applied to FineProofs and TCSTraining, this yields about 30k orchestration plus 50k execution plus 6.5k final-answer examples used to produce LOrE-MidT-9B and LOrE-MidT-27B.

4. **Multi-turn reinforcement learning with early exploration regularization and context reuse.** Both orchestrators start from LOrE-MidT with a frozen midtrained executor, propagate final-answer reward across all orchestration turns, add a small bonus of 0.05 per progressive nonredundant direction capped at 0.25 per turn during only the first 100 steps compared with no bonus or an always-on bonus, and reuse a context buffer that stores problems with up to three completed turns and samples starting depths up to two. Training runs about 200 CISPO steps with up to 8 turns and 5 directions per turn, balancing breadth early against outcome-driven depth later without regenerating every trajectory from scratch.

5. **Why diversity matters and why orchestration still plateaus.** The paper isolates breadth from depth by restricting the 9B RL model to 1 or 3 directions with compensating extra turns at matched token budgets versus the default 5 directions, and by replacing distinct directions with duplicates at fixed compute, then traces key directions and commitment to unsound approaches with selectivity and oracle-hint interventions. Breadth proves causal rather than incidental, yet accumulated context dominated by established approaches plus outcome pressure to answer within budget still makes abandonment harder with depth compared with early-turn behavior.

## How it works

At inference time the system runs a loop, not a single long generation.
The context starts empty, and at each turn the orchestrator reads the original problem plus all prior direction-summary pairs and writes a short serial chain-of-thought that ends in an explicit list of new directions.
Those directions are dispatched in parallel, each with the problem, the shared accumulated context, and one assigned direction, and each executor returns a compact summary of what it found rather than a full trace.

The next turn appends every direction plus its summary to the shared context, so the orchestrator can develop a promising line, revisit an earlier one, or abandon a line entirely.
It chooses the turn count itself up to a maximum such as 8 turns during training or 12 turns during evaluation, compared with a forced-answer baseline of zero exploration turns, and then switches prompts from explore to answer and writes the final solution from the accumulated findings.
Because only summaries accumulate rather than every generated token, context grows far more slowly than in a single chain-of-thought of equal token cost, which delays the point where established approaches dominate the conditioning context.

Training mirrors that loop in two stages.
Midtraining teaches the shape of good orchestration: propose useful directions, keep them diverse, avoid repeating previous or concurrent work, and keep going while useful work remains, as judged by progress and redundancy rather than by whether a direction turned out correct.
Reinforcement learning then optimizes for downstream task success while counteracting two failure modes observed without intervention: early collapse to fewer than two directions per turn when no bonus is used versus about 4.5 directions per turn with the default early-only bonus, and breadth-without-depth when the bonus is left on for the whole run, which pushes proposals to about 6.2 per turn while cutting sustained exploration from about 7.6 turns to about 6.3 turns.
The context buffer makes deeper training affordable by resuming from stored partial contexts instead of replaying the first turns of every rollout, and ablations show the resulting policy generalizes from training horizons up to 8 turns to evaluation horizons up to 12 turns.

A crucial engineering detail is role separation.
The orchestrator is trained not to solve the problem inline, not to back-generate directions it already explored itself, and not to terminate while useful budget remains.
Executor and final-answer training matter as well: removing executor data hurts TCSBench and IMO-ProofBench most relative to removing other roles, while removing orchestrator data hurts ArxivMath most, so the pipeline trains all three roles rather than the orchestrator alone.

## Evidence

Midtraining alone substantially increases the payoff of the LOrE harness, particularly for the larger 27B model compared with its prompted base counterpart.
Where base Qwen3.5-9B under LOrE proposes nearly 50% redundant directions compared with far lower redundancy after midtraining, the midtrained model maintains roughly one new direction per exploration turn late into reasoning compared with the base model whose new-direction rate contracts sharply with depth.
It also reduces back-generation of already-explored directions and early termination relative to base-model levels, and the ArxivMath result is diagnostic: direct chain-of-thought improves only slightly there compared with large proof-benchmark gains, while LOrE-harness evaluation still gains substantially, which points to learned orchestration rather than just better proof writing.

Multi-turn reinforcement learning improves further over midtraining on nearly every benchmark at up to 12 turns.
For the 9B line, TCSBench moves from 26.7 with midtraining alone to 34.2 with RL compared against a base chain-of-thought score of 11.1, ArxivMath moves from 29.9 to 40.6 compared against a base score of 20.8, IMO-ProofBench moves from 51.7 to 62.2 compared against a base score of 25.8, FrontierScience Olympiad moves from 62.3 to 66.7 compared against a base score of 54.3, and HLE-Diamond moves from 12.4 to 13.3 compared against a base score of 4.6.
For the 27B line, TCSBench moves from 52.9 to 56.7 compared against a base score of 21.3, ArxivMath moves from 56.2 to 64.6 compared against a base score of 34.7, IMO-ProofBench moves slightly from 83.6 to 82.5 compared against a base score of 44.8 and is described as near saturation, FrontierScience Olympiad moves from 71.0 to 74.0 compared against a base score of 68.3, and HLE-Diamond moves from 22.8 to 26.5 compared against a base score of 11.5.
The out-of-domain natural-science gains matter because training used only theoretical computer science plus mathematics, so improvement on FrontierScience and HLE-Diamond relative to midtraining suggests general orchestration skill rather than domain memorization.

Test-time scaling shows the same pattern in compute terms.
When final answers are forced at increasing depths and plotted against mean total generated tokens, RL models consistently outperform their midtrained counterparts at matched token budgets and keep improving beyond one million generated tokens on TCSBench and ArxivMath, compared with midtrained models that terminate earlier and plateau sooner even when allowed extra turns.
Behaviorally, RL relative to midtraining further reduces orchestrator problem-solving, back-generation, and premature termination on incorrect trajectories, while increasing both directions per turn and turns used, with redundancy rising only slightly despite many more proposals compared with base-model redundancy levels.

Specialized orchestration training proves necessary because stronger general reasoning does not substitute for it.
Under LOrE inference with matched compute, LOrE-RL-9B outperforms standard-RL baselines trained with 16 rollouts per problem and up to 300 steps compared with LOrE-RL training that uses 8 parallel trajectories per problem for about 200 steps, even though those baselines beat it under direct chain-of-thought inference on TCSBench and ArxivMath; applying LOrE RL directly to the base 9B model without midtraining reaches only 13.4 on TCSBench versus 11.1 for base chain-of-thought and 34.2 for full LOrE-RL, with 21.9 on ArxivMath versus 20.8 for base and 40.6 for full LOrE-RL, and 32.2 on IMO-ProofBench versus 25.8 for base and 62.2 for full LOrE-RL.
PARL multi-agent training reaches only 19.0 on TCSBench compared with 11.1 for base and 34.2 for LOrE-RL, plus 12.5 on ArxivMath compared with 20.8 for base and 40.6 for LOrE-RL, while trained Reasoning Cache reaches 29.9 on TCSBench compared with 34.2 for LOrE-RL, 22.9 on ArxivMath compared with 40.6 for LOrE-RL, and 51.1 on IMO-ProofBench compared with 62.2 for LOrE-RL.
Distillation matched to about 1.8B midtraining tokens followed by standard RL also underperforms full LOrE under harness inference, confirming that the orchestration data composition matters beyond token budget.

Stronger executors help without retraining the orchestrator, while stronger orchestrators do not help without orchestration training.
Pairing the trained LOrE-RL-27B orchestrator with a DeepSeek-V4-Flash executor scores 68.2 on TCSBench, an improvement of 17.8 over DeepSeek direct chain-of-thought, compared with 61.3 and an improvement of only 10.9 when DeepSeek orchestrates itself; pairing it with Inkling-2-Small scores 74.1, an improvement of 10.1, compared with 69.0 and an improvement of only 5.0 for Inkling self-orchestration.
Using the stronger model as orchestrator with the midtrained 27B executor does worse in both cases, scoring 58.3 versus 68.2 for the DeepSeek pair and 67.0 versus 74.1 for the Inkling pair.

Diversity itself is causal, not a proxy for more tokens.
Restricting LOrE-RL-9B to the first 1 or 3 directions per turn with extra compensating turns at matched token budgets fails to recover the 5-direction performance on TCSBench and ArxivMath, while 3 directions approximately matches 5 directions on the easier IMO-ProofBench compared with the large gap on the harder sets.
Holding compute fixed but replacing distinct directions with duplicates lowers TCSBench from 31.8 with two retained distinct directions to 29.0 with one retained direction, ArxivMath from 36.8 to 32.6 on the same comparison, and IMO-ProofBench from 61.9 to 57.8, so distinct high-level directions beat repeated investigation of fewer directions even with stochastic execution.
Among successful TCSBench trajectories scoring at least 5 out of 7 with up to 12 turns, half contain at least one key rubric-contributing direction at turn five or later compared with the other half whose key directions all arrive earlier, and one fifth contain one at turn seven or later, with new directions accounting for a substantial share of those late contributions compared with continuations and verifications.

The eventual plateau reflects persistent commitment, not exhausted headroom.
Sampling k independent complete LOrE trajectories with up to 12 turns each keeps improving pass-at-k substantially with larger k on ArxivMath, compared with the plateau of any single trajectory continued further, which shows the same policy can solve from a fresh start problems where a single run stalls.
On ArxivMath with the 27B RL orchestrator, the fraction of directions pursuing unsound approaches stays relatively stable across turns compared with a rising share, but selectivity in abandoning unsound over promising approaches declines substantially with depth, and after abandonment the orchestrator increasingly returns to old approaches rather than new ones compared with early-turn behavior.
Even oracle hints that identify the current approach as unsound, which consistently increase abandonment relative to no hint at the same depth, become less effective with depth: late continuations with hints abandon less often than early continuations without hints, indicating unwillingness to abandon rather than mere failure to recognize flaws.

## How to apply it

Use orchestration when the bottleneck is finding the right approach, not executing a known procedure.
Good fits are research-level proofs, hard mathematics with long search, and debugging or design tasks where several competing hypotheses must be ruled out, compared with routine tasks where direct chain-of-thought already succeeds and the extra executor parallelism mainly adds cost.

Keep the roles strict in prompts and training.
Instruct and reward the orchestrator for proposing complementary, non-overlapping directions and for delegating substantive work, and penalize solving inline, repeating concurrent or prior directions with superficial rewording, and stopping early while budget remains, compared with prompts that only ask for a final answer and let delegation emerge implicitly.
If data is limited, prioritize executor and final-answer quality first because poisoned summaries propagate: the ablations show executor omission hurts TCSBench and IMO-ProofBench most relative to other omissions, so a weak executor can undo a good orchestrator.

Train breadth first, then let outcomes decide.
A small per-direction bonus for progressive nonredundant directions during early RL, such as 0.05 per direction capped at 0.25 per turn for the first 100 steps compared with zero bonus or an always-on bonus, prevents collapse to under two directions per turn without permanently biasing the policy toward breadth over sustained multi-turn depth.
Reuse partial contexts to afford deeper training, evaluate by forcing answers at each depth against mean tokens generated rather than by natural termination alone, and when scaling inference, add parallel directions before adding turns on hard problems, since the depth-versus-breadth experiments show extra turns do not recover the loss from cutting 5 directions to 1 or 3 at matched budgets.

Expect and instrument the plateau.
Track new-direction rate per turn, redundancy judged against prior and concurrent directions, early-termination rate on failures, and selectivity in abandoning unsound versus promising approaches, all compared turn by turn rather than as single aggregates.
When trajectories stall but fresh restarts succeed, treat accumulated context as the suspect: preserve useful findings while discarding or compressing unproductive context that reinforces commitment, add explicit recovery training for revisiting assumptions and making larger jumps, and consider stronger executors under the same trained orchestrator, which improved TCSBench by about 7 points over self-orchestration in the reported swaps compared with retraining the whole system.
