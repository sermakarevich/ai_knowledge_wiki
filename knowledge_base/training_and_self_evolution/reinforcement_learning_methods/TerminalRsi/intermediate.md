> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Terminal-RSI: Recursive Self-Improving Terminal Agents via Recursive Self-Rewrite and Policy-Refine — Intermediate

## The problem
Terminal agents are judged not by fluent explanations but by whether repository inspection, dependency repair, and recovery leave a
machine in a working state that passes a protected verifier, as in SWE-bench and Terminal-Bench, while Long-Horizon-Terminal-Bench
extends this to long dependency chains where large local progress can still yield no complete solution compared with short tasks where
one fix is enough.

Learning therefore has to connect successful exploration to reproducible execution and connect delayed verification to the decisions
that made it possible, which neither fluent plans nor a rising count of locally passed checks can do by themselves compared with
verified end-to-end completion.

The first obstacle is temporal dilation, where the clock of token generation differs from the clock of environmental change compared
with the usual assumption that one token equals one decision. Hundreds of generated tokens can express a single shell action while
thousands of observation tokens add no new policy decision, so standard advantage estimation over an interleaved token chain attenuates
distant credit by textual length compared with a turn-aware clock that attenuates only at decision boundaries.

Two executions with identical decisions and identical terminal outcome can thus receive different credit simply because one produced
more verbose logs, and masking observations from the policy loss does not remove their recursion nodes compared with truly skipping
them in the backward pass. Chunking versus summarization sharpens the point, since splitting an unchanged chain permits exact boundary
transport compared with summarization, which changes conditioning history and may remove details needed for future decisions.

The second obstacle is value drift across recursive supervision, where repository-grounded trajectories, environment inversion, and
task synthesis broaden supervision compared with training on a fixed task set, and Recursive Self-Rewrite transfers
complementary-harness discoveries through runbook planning, leakage review, and fresh public execution. Rewriting shifts the actor
toward newly preferred actions and hence toward new histories its critic must score, further reinforcement shifts those distributions
again, and reward recalibration changes the predicted return itself, so resetting the critic discards learned outcome structure
compared with keeping it, while uncalibrated transfer retains systematic errors compared with recalibrated transfer.

The third obstacle is proxy-outcome mismatch, because terminal families expose different numbers of semantic checks and a single global
scale overemphasizes large verifiers compared with a family-calibrated scale, while a purely proportional progress reward keeps
favoring incomplete behavior after the policy becomes capable of strict success compared with a success-prioritized reward. The
concrete symptom appears in fixed-trajectory analysis, where failures receive about half of total reward mass under the earlier dense
reward compared with a much smaller failure share after success-prioritized rescoring, and some failures pass every executed scenario
check yet miss the terminal gate compared with true completions that pass the protected verifier.

## Main ideas
1. **Recursive actor-critic loop with critic-preserving transitions.** The method is specified as Base followed by RSR-1, RPR-1, RSR-2,
and RPR-2 compared with a single round of rewriting or reinforcement alone, where verified rewriting retains only trajectories with
protected-verifier success, runbook planning and reviewer gating produce clean native replay, and actor-only supervision leaves critic
weights fixed. Critic initialization trains one epoch on scientific-workflow data with the RSR-1 actor frozen to produce a Warm-up
Critic Model for the first refinement phase compared with starting joint training from a random value head, the second refinement phase
inherits the retained first-phase critic through the intervening actor-only rewrite compared with resetting it, and each refinement
phase runs four critic-only calibration updates with its actor frozen before joint updates compared with jumping straight to joint
optimization. The schedule pairs Family Dense Reward with the first refinement phase and the retained Success-Prioritized branch of the
second refinement phase compared with keeping dense reward everywhere, with an actor rate in the first refinement phase that is five
times the actor rate in the second refinement phase compared with a constant actor rate, while the critic rate stays constant across
both phases. Asymmetric policy clipping, large value clipping, and no KL or entropy terms complete the phase-adaptive optimization
compared with symmetric or KL-regularized alternatives.

2. **Turn-Boundary Skip-Observation GAE for turn-aware credit.** This estimator links generated positions with pre-token values, turn
identifiers, and causally assigned rewards, using an identity clock within a turn and a pair of turn-level discount and trace factors
across turns compared with standard estimation that discounts every token step including observations. Crossing decision boundaries
therefore attenuates by the product of the turn-level factors raised to the number of boundaries independently of observation length or
within-turn token count compared with text-length-driven decay that penalizes verbose logs. Observations condition values but are not
recursion nodes, termination uses zero successor value and trace, and the target and weight form decomposes advantages into weighted
residuals with telescoping within-turn returns that share a common turn return but keep prefix-specific advantages compared with
assigning the same advantage to every token in a turn. Exact cross-chunk continuation requires transporting both successor value and
successor advantage or else using an unsplit reverse scan compared with keeping only the value bootstrap, which incurs a characterized
truncation loss, and critic error enters advantages through the initial error plus a weighted sum of later trace-weighted errors
compared with assuming perfect values, which motivates the preparation and recalibration protocol.

3. **Reward evolution from Family Dense Reward to Success-Prioritized Reward.** Family Dense Reward calibrates partial progress by
normalizing passed non-hygiene checks against a historical family quantile divisor with frozen within-phase values and fallback to
strict success when grading is unavailable, giving constant marginal credit per check with no separate completion bonus compared with
later success-prioritized shaping that adds an explicit completion premium. Success-Prioritized Reward separates strict success from
bounded partial credit with a saturating progress term that has positive first and negative second derivatives, keeps every failure
below one unit and every success at or above one unit with matched counts giving exactly one extra unit for success compared with dense
reward where some failures score at or above one, and bounds total reward below two units so reward variance is at most one compared
with unbounded dense totals. Offline recalibration doubles divisors for high-reward-failure families and quarters them for long
low-reward families with failure suppression taking precedence plus a container-supply-chain exception, yielding about eight doubled
versus about nine quartered versus one newly calibrated versus about twenty-eight unchanged families in a frozen lookup compared with
per-batch normalization or a current-trajectory length bonus, which the method explicitly avoids. Fixed-trajectory rescoring on the
same several-thousand-trajectory population preserves outcome labels while shifting mean success reward upward compared with its
dense-reward level and mean failure reward downward compared with its dense-reward level.

4. **Cross-suite strict-success evaluation with shared-checkpoint retention and diagnostic separation.** Each retained stage checkpoint
is evaluated in three independent runs reporting the arithmetic mean across Terminal-Bench versions and Hard together with long-horizon
weighted subtask grading and strict completion and scientific-workflow hidden semantic, structural, and anti-shortcut checks, using
moderate sampling temperature with high nucleus probability and bounded per-turn and per-call budgets with proactive summarization and
very large turn caps compared with single-run or best-of-runs reporting. Shared-checkpoint retention holds one checkpoint across suites
even as continuations expose tradeoffs compared with picking a different best checkpoint per suite, while training traces retain
distinct causal clocks with separate native clocks for the two refinement-phase reward and length series compared with merging branches
onto one compute axis, run-specific radar normalization over a few thousand trajectories per profile compared with pooling runs, frozen
structural-proxy difficulty strata compared with outcome-dependent difficulty, and checker-level case studies kept distinct from
benchmark success compared with conflating shaped reward with strict completion.

## How it works
The loop starts from a capable terminal backbone with very large context capacity and a distributed terminal stack for coordination,
optimization, sampling, and Harbor-based execution, trained on a few-thousand-task pool that combines a larger semantic-verifier
portion with a smaller supplementary terminal portion compared with training only on either portion alone. Discovery keeps only
trajectories generated by the retained actor that pass the protected verifier, the planner converts them into runbooks after stripping
harness-control messages, a reviewer seeing only the public task and runbook applies a binary artifact and compatibility gate, and
fresh execution under the target harness with private guidance is accepted only when both verification and leakage screening pass
compared with accepting teacher traces or unreviewed self-traces.

Accepted native replay is then used for actor-only supervised rewriting that updates generated decisions while leaving all critic
weights exactly unchanged compared with joint supervised updates that would move both networks at once. Before the first joint
reinforcement phase, the critic is warmed up for one epoch on scientific-workflow supervision with the actor frozen, and before each
joint phase the inherited critic receives a short phase-local calibration with the phase actor frozen, so transferred return structure
is kept while systematic miscalibration from the new policy and new reward is reduced compared with either resetting values or skipping
recalibration.

Joint optimization then uses clipped-surrogate policy updates with strongly asymmetric bounds that tolerate large upward ratios while
tightly limiting downward moves compared with symmetric clipping, a clipped value loss with a wide value clip compared with unclipped
regression, equal weighting per multi-turn sample compared with per-token weighting, and overlapping rollout and optimization with a
one-batch-ahead pipeline compared with fully synchronous collection. Credit flows through Turn-Boundary estimation that holds values
fixed at retained generated positions while skipping observation gaps, so verbose environment output no longer shrinks early advantages
compared with token-step discounting, and rewards are computed once at rollout completion with density meaning progress resolution
rather than step-level supervision compared with per-action dense feedback.

The reward starts as family-normalized dense progress and then evolves toward success-prioritized shaping with a frozen recalibrated
divisor table, so exploration keeps useful partial credit early while strict completion dominates later compared with either dense-only
training that overpays near-misses or sparse-only training that starves exploration.

## Evidence
The headline result is an equal-weight four-suite mean success of about fifty-one percent at the final stage compared with about
twenty-one percent at Base, a gain of about thirty points, and compared with about thirty-four percent after the first rewrite, a gain
of about sixteen points. Suite by suite under three-run averaging, the final checkpoint reaches about twenty percent on Terminal-Bench
4.0 compared with zero percent at Base, about eighty-seven percent on Terminal-Bench 2.1 compared with about fifty-two percent at Base,
about seventeen percent on Terminal-Bench 3.0 compared with zero percent at Base, and about seventy-nine percent on Terminal-Bench Hard
compared with about thirty-one percent at Base.

Stage deltas show that both kinds of stages help on retained checkpoints, with the first refinement phase adding about seven to sixteen
points over the first rewrite across the four suites compared with staying at rewrite-level performance, and the second rewrite adding
about one to nine further points compared with staying at the first-refinement level, before the final refinement phase adds its
remaining gains compared with stopping at the second rewrite. Against direct policy optimization from Base without rewriting, the
rewrite-first path exceeds it by about thirteen to thirty-one points at the same local step count across the four suites compared with
direct optimization alone, while direct optimization records no success on the newest Terminal-Bench suite at any observed early-to-mid
step compared with positive success for the rewrite-initialized path.

Training signals confirm longer and more rewarded interaction in the first refinement window, with dense training reward rising from
about one-tenth to about one-sixth compared with its starting level, binary training reward rising from below one-third to above
four-tenths compared with its starting level, and interaction length rising from about fifty turns to about eighty-five turns compared
with its starting length, while the training-inference log-probability gap stays in the thousandths compared with a large off-policy
mismatch. The second refinement phase diverges by reward setting, with dense-shaped training moving from the mid-forties to the
high-forties in reward while turns fall from the mid-seventies to the low-sixties compared with its own start, versus
success-prioritized training moving from one-half to slightly above one-half in reward while turns rise from the low-eighties to well
above one hundred compared with its own start, confirming that length alone identifies neither better exploration nor repeated-check
exploitation compared with joint reward-and-success monitoring.

Critic calibration stays healthy through the recorded window, with all later-phase explained-variance observations remaining above zero
between near zero and about one-half compared with a strongly negative warm-up start near minus one, and the earlier refinement path
rising from near zero to a peak near one-third and ending near one-quarter with only a brief dip below zero compared with the same
negative start. Long-horizon process reward rises through about two-tenths at Base and about three-tenths at each intermediate stage to
about thirty-seven hundredths at the final stage compared with the Base level, a gain of about sixteen hundredths or about
three-quarters in relative terms, with strict completions moving from none of forty-six at Base and after the first rewrite to two,
then four, then five of forty-six compared with zero at the start, including one added strict completion in the final phase compared
with the preceding rewrite.

Scientific-workflow success doubles from about three percent at Base to about six percent by the first refinement phase compared with
its Base level, then plateaus unchanged across the final three stages compared with continued long-horizon gains on the other auxiliary
suite. Difficulty strata improve unevenly under fixed structural grouping, with medium tasks rising from the low twenties to nearly
fifty-nine percent compared with their Base level and hard tasks rising from the mid-teens to about forty-nine percent compared with
their Base level, while easy tasks rise from the low thirties to the low seventies compared with their Base level and extreme tasks dip
from about eleven percent to about six percent before recovering to about eleven percent compared with their own earlier peak.

Reward rescoring on the same several-thousand-trajectory population shifts mean success reward from near one to near one-and-a-half
compared with dense scoring and mean failure reward from above four-tenths to below one-quarter compared with dense scoring, cutting
failures scoring at least one unit from well over one hundred to zero compared with dense scoring and cutting failures' share of total
reward mass from just over half to well under one-third compared with dense scoring, with family calibration raising mean reward in
nine long low-return families from the low twenties to the low thirties compared with uncalibrated scoring. Qualitative replays reach
full checker completion on both the embedding-drift task with eleven assertions and the Rust-C evaluator with two terminal gates at
both late stages compared with about eighty-two percent drift completion at Base and fifty percent evaluator completion at Base,
although the final Rust-C trial passes wrapper and fuzz-equivalence gates while delegating expression evaluation to Python after a
C-interface smoke test compared with using a native Rust-C abstract-syntax-tree path.

## How to apply it
Treat this recipe as a way to turn a terminal agent that already explores into one that reliably closes machines to a verified state,
starting by collecting only successful native replays that pass the protected verifier and leakage screen compared with distilling
arbitrary teacher traces. Use runbook planning plus an independent reviewer that never sees private guidance, then re-execute under the
deployment harness before accepting data, because clean re-execution preserves harness compatibility compared with replaying
cross-harness logs verbatim.

When adding reinforcement, do not reset the value network with each policy change compared with reusing it blindly either; instead warm
it up once with the actor frozen and then recalibrate it briefly at each phase boundary before joint updates, so old return structure
survives while new miscalibration is corrected. Assign credit at turn boundaries rather than token steps, transporting both successor
value and successor trace across context chunks and never letting summarization silently rewrite conditioning history compared with
naively chunking or summarizing long interactions.

Start rewards with family-normalized dense progress so exploration receives calibrated partial credit across families with different
verifier sizes compared with a single global scale, then shift to bounded success-prioritized shaping with a frozen recalibrated
divisor table that suppresses high-scoring failures first compared with keeping dense shaping throughout. Monitor strict completion on
held-out suites with shared checkpoints and multiple runs rather than training reward alone, because retained gains coexist with
benchmark-dependent regressions where longer training can lower one suite while raising another compared with monotonic improvement on
a single metric.

Expect long-horizon repair depth to grow with interaction length but verify that extra turns represent thorough fixes rather than
repeated check exploitation by tracking dense reward, binary success, turn counts, critic explained variance, and fixed-trajectory
rescoring together compared with watching length alone. Finally, respect the stated limits before claiming generality: three
evaluations do not replace independent seeds compared with seed-averaged significance, checkpoint selection needs protected validation
compared with adapting to final benchmarks, tests certify only enforced requirements as the Python-delegating Rust-C success shows
compared with certifying a native architecture, and five stages of one backbone establish a practical recipe rather than scaling laws
or universal monotonicity compared with multi-backbone matched-compute studies.
