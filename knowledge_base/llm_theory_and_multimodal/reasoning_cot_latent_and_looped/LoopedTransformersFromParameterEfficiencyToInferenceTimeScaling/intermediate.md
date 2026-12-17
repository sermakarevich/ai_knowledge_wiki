> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Looped Transformers: From Parameter Efficiency to Inference-Time Scaling — Intermediate

## The problem

A conventional Transformer buys more computation by buying more layers: each extra layer needs new weights to store and train. A looped Transformer breaks that link by running one shared block several times within a single evaluation,
while the external input stays fixed. Three passes through a block of four distinct layers execute as deeply as twelve distinct layers, but store only the four sets of weights, apart from any unshared layers placed before or after the
block. The early promise was therefore parameter efficiency: a compact model that could match a deeper untied model while storing far fewer weights. The later promise is harder to evaluate. Once the weights are fixed, an engineer can
still spend more time at inference by running more passes, but that only helps if the extra passes do useful work rather than merely repeat a procedure learned for a shallower run.

The survey's central warning is that "more passes" mixes together two different claims. In one claim, a fixed problem is solved better because each pass improves a rough estimate. In the other, a longer problem is solved because each
pass adds a new dependent operation. A model can satisfy the first claim while failing the second, and an experiment that only varies the pass count on a fixed problem cannot tell the two apart. Training at a fixed depth sharpens the
problem. If the loss is seen only after the trained number of passes, the model has little reason to make the answer better on the next pass, so a checkpoint that matches an untied model at its trained depth may lose accuracy when run
longer or shorter. The value of a pass is also relative to other uses of the same time. A system could instead write another token, take another denoising step, request a new view, or act before the scene changes, so the pass has to be
judged over the complete task rather than by one prediction in isolation.

Average accuracy and mean depth are not enough for that judgement. A later pass can correct an old error and create a new one at the same time, leaving the total unchanged while changing which inputs are right. It can also refine the
current answer while overwriting a state that later tokens still need to read. Costs hide in the same way. Two schedules with the same number of position-layer evaluations can need different numbers of sequential rounds, different
numbers of attention pairs, and different amounts of cache traffic, and a request that exits early can still occupy a batch slot until the slowest request finishes. The working question is therefore not whether looping saves parameters
in principle, but which shared operation was learned, which state each pass carries forward, when the model should stop, and whether the whole workload — latency, memory, retries, and failures included — is better than the matched
alternative.

## Main ideas

1. **Composition versus refinement.** Composition means an intermediate result is needed for the next step but reveals little about the final answer, as when a first lookup identifies the bridge entity that a second lookup must use.
   Refinement means each pass already improves an estimate of the answer, as when a segmentation pass improves a plausible first outline. Many tasks mix both, so supervising intermediate answers can help refinement yet hurt
   generalisation to longer chains, and naming a bridge entity can leave much of the depth gain intact if refinement was doing most of the work.

2. **Depth accounting decoupled from parameters.** Distinct layers, executed depth, and total position-layer evaluations must be counted separately: unshared layers before and after a repeated block run once, while the block runs on
   every pass, so executed depth grows with passes while stored weights do not. The same evaluation count can still mean different sequential rounds and attention work, and in generation the sampler steps and the inner passes multiply
   rather than substitute freely.

3. **Mutable versus frozen context.** If the input records themselves update in parallel, each pointer can double the distance it covers in a round, so a chain can be traversed in far fewer passes than a query moving over frozen
   records. Freezing records after a few updating passes can save total attention work without saving rounds. With only a small set of mutable slots, however, a looped model cannot in general match a written trace, because the trace
   creates new storage with every token while the slots stay fixed.

4. **Training a repeatable operation, not a fixed-depth function.** Selective sharing, execution order, input re-injection, pass signals, depth curricula, truncated gradients, and residual-growth control decide whether the shared block
   learns an operation that stays useful as depth and problem length grow. Sharing the parameter-heavy parts while keeping per-pass attention, routing, or normalisation distinct can recover most of the benefit of independent copies,
   and each such choice can trade early-exit quality against late-pass quality.

5. **Probing, transferring, and freezing intermediate states.** A final score cannot show which procedure was learned. Linear probes ask whether an intermediate value is readable, transfers of states or attention queries between paired
   examples ask whether a later pass carries a particular entity rather than the final answer, and freezing asks whether a correct state must keep evolving to serve later positions. These interventions separate finding an operand,
   computing a value, retaining it, and reusing it elsewhere.

6. **Whole-workload evaluation of adaptive depth.** Adaptive depth should be compared with fixed and randomised schedules at the same mean budget, over the complete request, rollout, image, or episode. The comparison must say whether
   the first scoring pass can be reused, how many keys a query reads, which cached pass later tokens receive, and how the work is packed and scheduled, and it must report corrections and new errors separately rather than net accuracy
   and mean depth alone.

## How it works

Mechanically, the model first encodes the fixed input into a context, initialises a state from that context, and then applies the same block repeatedly to the state, optionally letting each pass reread the context and receive a pass or
budget signal, before a readout produces the prediction from the final state. Unshared layers before the block contribute once to both storage and executed depth, the repeated block contributes once to storage but on every pass to
executed depth, and unshared layers after the block again contribute once. This accounting explains both the attraction and the trap. Storage is saved on every pass after the first, but arithmetic, sequential rounds, and attention
pairs are spent on every pass, so a parameter saving does not by itself save time. When different tokens take different numbers of passes, the total work can match a uniform schedule while a synchronous implementation still needs more
rounds, because the whole batch waits for the slowest token.

What a pass can do depends on what it is allowed to change and reread. If every record updates in parallel, a pointer can be replaced by the pointer stored at its destination, doubling its reach each round; if only a separate query
moves over frozen records, that query must spend a pass on each hop under the stated bandwidth assumptions. Between those extremes, updating for a few passes and then freezing can cut total attention work while leaving the round count
unchanged. A block that rereads the encoded input on every pass can recover details its state has lost, but it may also spend its passes re-encoding facts instead of transforming a partial solution, and giving it access to earlier
states lets a later query retrieve a specific intermediate result at the cost of storing those states. Intermediate results can be carried in extra positions, in a distribution over the vocabulary fed back as embeddings, in a latent
state kept separate from the current answer, or in gated memory that decides how much of each proposal to write. Keeping the current answer separate from the working state matters because a state that already gives a correct answer may
still need to evolve for the sake of later positions.

Training has to teach the block an operation that survives repetition. Sampling the pass count during training exposes the block to several depths, but short runs dominate unless the distribution is chosen carefully, and a test depth
above the mean may still lie inside the trained range. Introducing variable depth late in training can cut the cost, yet the mix of early and late exits changes which depths are good. Truncating gradients to the last few passes saves
backward computation, but the truncated gradient can differ greatly from the full gradient, so the saving only pays if it is spent on forward passes or a larger model and the result is checked at matched cost. Residual increments that
point in similar directions from pass to pass make the state norm grow faster than the polite square-root rate, and stability penalties that suppress perturbations can also erase an intermediate result the readout still needs.
Supervising several exits trains early predictions directly, but an exit distribution that spreads its mass evenly need not favour early exits, because equal attention to a late exit is not the same as stopping early. In generation the
same accounting applies inside each sampler step: the noisy sample and conditioning stay fixed while the block repeats, and only the sampler changes the sample, so splitting a fixed budget between inner passes and sampler steps changes
the result even at the same total number of block evaluations.

## Evidence

The earliest recurrent-stacking evidence shows both the saving and the depth specificity. On English-to-Japanese translation, a model trained for one pass scored 23.89 BLEU at one pass compared with 0.88 at six passes, while a model
trained for six passes scored 25.84 at six passes compared with 2.56 at one pass and 24.87 at eight passes, close to the 26.22 of a six-distinct-layer model only at its trained depth of six passes rather than at every depth. Which
weights are shared matters as much as whether sharing occurs. Compared with distinct layers at 89M parameters and a mean benchmark score of 81.6, sharing attention alone saved 25M parameters while scoring 81.7, sharing feedforward
layers alone saved 51M parameters while scoring 80.2, and sharing both left 12M parameters while scoring 80.1. Selective sharing recovers most of the independent-copy benefit in mixture-of-experts fine-tuning, where sharing the experts
that dominate the repeated layers limited size growth to 0.74% compared with 38% for independent copies, and reached a 44.0% DeepSWE pass rate compared with 37.2% for full sharing and 45.1% for independent copies at the same executed
depth. Execution order matters at fixed evaluation count in the same study, where the cyclic order reached a 38.9% DeepSWE pass rate compared with 22.7% for applying each layer twice in succession, with validation loss 0.560 compared
with 0.587 for the consecutive order after the same training tokens.

Training choices show the same conditional pattern. Rereading the prelude on every pass raised HumanEval+ pass@1 from 28.66% without rereading to 34.15% with rereading in one fixed-layout comparison, while lowering MATH500 accuracy
from 32.8% without rereading to 29.2% with rereading, so persistent input access helps code and hurts mathematics in that setting rather than helping universally. A curriculum that used two passes for the first portion of training and
then sampled uniformly from one to sixteen passes cut estimated training computation by 45.3% compared with uniform sampling throughout, while keeping mean negative log-likelihood over depths one to sixteen within 0.5% of the uniform
baseline over the same depths. Truncating the gradient can differ sharply from the full gradient, with a median relative discrepancy of 0.81 from the full gradient in a four-pass measurement over sixteen held-out sequences, yet
cost-matched results still favoured spending the saving on a larger model rather than on more forward passes, where four passes with full backpropagation reached 2.2642 nats per token compared with 2.2778 for eight passes with
gradients through only the last two at the same nominal scale and token count. Depth is not free capacity either, since the fitted dense-model law gives a recurrent block a capacity factor of about 1.89 times its parameter count at
four passes compared with a factor of one for storing one copy and executing it once, so passes buy sublinear fitted capacity rather than a new block per pass. Simple stopping can match a learned gate: a hidden-state-change threshold
reached 72.9% on held-out HellaSwag at a mean readout depth of 3.13 compared with 72.8% at a mean depth of 3.94 for the learned gate on the same held-out task. Per-pass reward training improved later accuracy over continued next-token
training from the same checkpoint, reaching 37.0% on MATH500 with per-pass rewards compared with 29.4% with next-token training at the smaller scale, and 43.5% compared with 43.2% at the larger scale in the same comparison.

On algorithmic tasks with known dependencies, a repeated two-layer block outperformed its shallow control and matched its deep untied control at the trained depth. For addition with twenty-four operands, the repeated model scored 99.7%
compared with 49.3% for the shallow control executed once and 100.0% for the deep untied control at the same executed depth, while the thirty-two-operand comparison scored 99.5% for the repeated model compared with 38.8% for the
shallow control. Depth generalisation is far weaker than depth interpolation. On swap sequences with eleven to nineteen swaps, exact match fell to 18.0% with absolute sinusoidal position encodings compared with 90.6% without those
encodings, and on twenty to forty swaps even the model without encodings recovered all five slots in only 4.6% of examples compared with recovering 36.1% of individual slots in the same evaluation. Extra passes recovered some but not
most of the loss in that range, raising exact match from 20.0% at one pass per swap to 29.4% at about one and a quarter passes per swap on twenty-to-forty-swap sequences, compared with 24.4% when the budget was tripled in the same
setting. Finding the operands is a separate failure mode from executing the rule. Directing attention to the correct operand positions raised scan accuracy from 21% without the guidance to 95% with the guidance at depth thirty-two, and
raised tree accuracy from 10% without the guidance to 63% with the guidance at depth five, while accuracy at depth eight stayed close to 12% both with and without the guidance in the same comparison. Supervising an answer before
evidence can arrive also hurts composition, since final-pass supervision reached 84% on unseen ten-hop paths compared with 51% when every step was supervised in the same masked-propagation task.

Intervention evidence shows that later passes carry usable intermediate results and also overturn correct ones. Transferring third-pass attention queries from a donor scene to the first pass of a recipient scene made box identity the
most frequent outcome in 48.0% of cases for the larger Ouro model after transfer, compared with 10.3% before transfer, ahead of the donor line position at 34.8% compared with a chance level of 25% in the same transfer test. Freezing is
risky even when the frozen answer is correct. On length-thirty-two Mealy-machine sequences, letting all states evolve left all twelve models correct at every position compared with at most 2% of sequences entirely correct when each
state was frozen as soon as its answer was recorded in the same evaluation. Net accuracy hides churn between exits. Between passes twenty-four and thirty-two, the same checkpoint stayed at 27 correct answers out of 128 ARC-Challenge
questions at both exits while making eleven changes, consisting of three corrections compared with three new errors and five switches between incorrect options, so a perfect selector between those two exits could reach 30 correct
answers compared with 27 at either exit alone. Between passes one and six, two variants both corrected 7.0% of next-token predictions compared with the pass-one predictions, but introduced new errors at 2.4% of positions for one
variant and 9.1% for the other, giving net changes of plus 4.6 points compared with the pass-one baseline for the first variant and minus 2.1 points for the second variant in the same comparison. Depth response is prompt-dependent in
language tasks, where Huginn scored 23.72% on ARC-Challenge at one pass compared with 29.18% at thirty-two passes and 26.96% for a conventional model trained on the same token count, and its accuracy levelled off after roughly eight to
twelve passes with no examples compared with after thirty-two passes with twenty-five to fifty examples in the same prompt study.

Naming the intermediate entity does not remove most of the gain, which points to refinement rather than pure composition in those questions. For the larger Ouro model on two-hop questions, three passes improved original questions from
79.81% at one pass to 92.55% at three passes, compared with a reformulation gain from 81.52% at one pass to 95.03% at three passes when the bridge was named in the question, leaving a difference in gains of only about 0.78 points
between the named and original versions in that comparison. In the tightly matched subset, pass-three accuracy was 182 correct originals compared with 181 correct reformulations, even though pass-one accuracy was 166 correct in each
version in the same subset comparison. The same checkpoint can also move in opposite directions on different benchmarks at the same extra pass, since moving to the fourth pass raised OlympiadBench from 75.56% to 76.44% compared with
the previous pass while lowering the other mathematics benchmark from 70.33% to 64.70% compared with the previous pass on the same checkpoint. Replacing written steps with latent passes can preserve much of the accuracy at lower
latency. LOTUS reached 70.0% on GSM8K compared with 71.5% for explicit written reasoning on short expressions, while cutting the reasoning phase from 338.8 ms for written reasoning to 133.0 ms for latent refinement and the whole
prompt-plus-answer time from 384.2 ms to 181.2 ms in the same comparison. Parallel latent refinement buys time to the first answer token at higher memory and arithmetic cost, reaching the first token in 0.09 s compared with 3.17 s for
written reasoning on the same coding prompts, while peak memory rose from 3.3 GiB for written reasoning to 6.3 GiB for latent refinement and estimated work rose from 1.7 trillion FLOPs to 2.8 trillion FLOPs in the same comparison. Code
depth is uneven across separately trained models, where the two-pass model scored 64.4% on SWE-bench Verified compared with 43.0% at one pass and 27.6% at three passes in the same trained series. Spending depth across attempts can beat
spending it uniformly, since sampling programs at depths eight, twelve, twenty, and twenty-four raised the share with at least one correct program from 31.72% at depth sixteen throughout to 36.23% under the varied allocation, at the
same summed depth of sixty-four in both allocations. Over complete agent interactions, deeper per-token computation was almost exactly offset by fewer requests, where success rose from 23.0% for the forty-seven-layer original to 45.1%
with an independent repeated block at sixty-nine layers per token, while requests per attempt fell from about 185 for the original to about 123 for the deeper agent and tokens per attempt fell from about 122,000 to about 83,000,
leaving expected work at roughly 5.7 million token-layer evaluations under either agent in that comparison.

Vision and generation evidence follows the same conditional pattern. A shared decoder reached 87.62% mean intersection over union at two passes compared with 88.02% for a matched untied decoder on the same segmentation benchmark, with
14.85 million trainable parameters compared with 22.55 million for the untied system, but running the shared decoder trained for four passes out to eight passes lowered the score to 81.13% compared with 87.62% at two passes in the same
checkpoint comparison. Gated memory that separates the carried solution from the recurrent core preserved the prediction while the core kept changing, raising exact-grid pass@2 from 64.4% with a scalar write gate to 67.4% with gated
memory in the same fine-tuning comparison. Camera-pose models can extend their reach well beyond the longest training path and still gain from refinement when no further relation remains to compose. In a synthetic camera ring, a single
pass reached three hops compared with a model trained with up to eight passes reaching thirty-two hops in thirteen passes and sixty-four hops in twenty-six to twenty-seven passes, where the longest training path was thirty-two hops in
that comparison. On real scenes, the average passes needed to reach tolerance rose from 2.2 at graph radius one to 3.7 at graph radius seven or greater in the same adjusted comparison, while pose AUC@5 rose from 75.5 at the first pass
to 83.9 at adaptive exit at radius one, compared with a rise from 63.0 at the first pass to 81.2 at adaptive exit at radius seven or greater under the same tolerance rule. In generators, dividing a fixed budget toward more inner passes
rather than more denoising steps won on the reported benchmarks at approximately equal inference FLOPs per image, where four passes per call beat one pass with more sampler steps on each of the four benchmarks in that comparison. A
further pass can improve a fidelity metric while reducing coverage. Training with two passes and evaluating at a third pass worsened Fréchet Inception Distance from 34.45 at two passes to 46.41 at three passes for a velocity-only
checkpoint, compared with an improvement from 14.71 at two passes to 5.34 at three passes for a representation-supervised checkpoint in the same evaluation, while recall for the latter checkpoint fell from 0.631 at two passes to 0.508
at three passes as precision rose from 0.650 to 0.796 in that same third-pass comparison. Safety can also vary by exit even when average quality improves, since benign-request refusal at the first exit was 89.9% with final-pass
supervision compared with 54.9% with uniformly sampled supervised depth in the same adapter comparison.

Matched comparisons shrink many adaptive-depth gains. In visual question answering at a mean of 1.89 passes, a benchmark-aware randomised schedule reached 68.3% compared with 68.5% for per-question adaptation when benchmarks counted
equally in that reanalysis, while the gap widened from about 0.2 points under equal benchmark weighting to about 1.1 points when each question counted equally in the same retrospective comparison. Confidence-based allocation in two-hop
questions depends critically on whether the first pass is reused. On the additional sample, three passes corrected 110 first-pass errors compared with introducing 7 new errors relative to the pass-one answers, and the half of questions
with the smallest score gaps contained 90 of those corrections compared with 5 of the new errors, giving 587 correct answers compared with 502 correct at the single-pass baseline in the same sample. That selection cost 2.01 times a
single pass when the first pass could be reused compared with 2.51 times a single pass when it had to be recomputed in the same allocation, and its lead over random allocation fell from 5.14 points with reuse to 1.13 points with
recomputation in the same budget-matched comparison. Counting attention pairs rather than positions can change the winner again, since the gap rule trailed the cheapest-first rule by 0.77 points even with reuse when attention work set
the budget in that comparison, compared with leading the cheapest-first rule under position counting in the reuse case. Cache policy can erase the gain entirely. Overwriting one cache slot during prompt processing dropped GSM8K
accuracy from 78.09% with a full cache to 0.23% with a single shared slot in the same study, while reserving a separate first-pass slot restored accuracy to 72.40% compared with 78.09% for the full cache in that same study, in contrast
to a decoding-only reuse change of minus 0.07 points compared with the full cache in a separate study where prompt processing stayed intact. Scheduling has the same lesson at system level. At four passes with sixty-four concurrent
requests, packing raised rounds per committed token from 0.94 for separate rows to 1.15 for packed rows, but cut cache reads per committed token from 6.6 to 2.0 and raised throughput from 0.49 times ordinary autoregressive decoding for
separate rows to 1.50 times ordinary autoregressive decoding for packed rows in the same serving comparison, so the layout with fewer rounds was slower in that setting.

## How to apply it

Start by naming the two quantities separately: the length of the problem, in dependent operations, facts, views, or sampler steps, and the number of passes spent on a fixed problem. If the claim is longer-problem generalisation, vary
the chain length while holding the pass budget rule fixed, and test beyond the trained chain length rather than only beyond the mean trained depth. If the claim is refinement, hold the problem fixed and compare each pass with the
previous pass on the same checkpoint, reporting how many answers were corrected, how many were broken, and how many changed between two wrong options. Choose the point to supervise from that diagnosis. Supervise intermediate estimates
when each pass estimates the same final output, as in reconstruction or segmentation, but be cautious about forcing an answer at every step when evidence still has to propagate to a position that cannot yet receive it, since that
pressure can teach local guesses instead of transmission.

Choose what to share by parameter mass and by function, not by habit. Share the parts that dominate storage when the goal is parameter efficiency, but test keeping per-pass attention, routing, and normalisation separate against full
sharing at the same executed depth, because the recovered accuracy can be most of the independent-copy gain for a fraction of the storage growth. Test cyclic against consecutive execution order at the same number of layer evaluations,
since the order changes which layer can use a comparison made by another layer. Place unshared layers deliberately: a prelude that encodes reachable context and a coda that reads out the final state are different tools from a fully
repeated stack, and moving the repeated block changes both the pass count that works and the work spent outside the block. Decide input re-injection empirically per task family, because rereading the context helped code and hurt
mathematics in the same fixed layout, and because a block that can reread may never learn to retain the facts it will need later.

Design the carried state before tuning the stopping rule. Decide whether records update in parallel, whether only a query moves, or whether records update for a few passes and then freeze, and count the attention pairs and cache bytes
each choice implies rather than trusting the pass count. Keep a separate answer or gated memory when later positions still need a state that produced a correct answer, and do not freeze a state at its recorded answer without testing
the effect on later positions, because the frozen state may be exactly what later tokens cannot use. Specify the cache policy for prompt processing and decoding separately, since sharing during decoding can be nearly free compared with
the full cache in one setting while sharing during prompt processing can collapse accuracy compared with the full cache in another. Reserve the pass that later tokens were trained to read, or retrain with the shared-slot policy, and
verify the first divergent token under the deployed precision, batch shape, and cache layout before trusting a timing result.

Train for the depth mix the service will actually request. Sample pass counts, add a pass or budget signal when the block must behave differently at different depths, and consider introducing variable depth late rather than from the
start when training computation is the constraint, while checking early exits separately from the mean over depths. Use truncated gradients only when the saving is reinvested and the matched-cost loss is measured, because a large
gradient discrepancy compared with the full gradient does not by itself settle whether the truncated model is worse. Watch residual alignment and state-norm growth as passes increase, and treat stability penalties as a trade-off
between suppressing harmful perturbations and preserving intermediate results. For adaptive exit, prefer a controller that predicts the expected benefit of continuing, net of cost, over one that only predicts whether the current answer
is correct, and validate it against simple hidden-state-change and confidence thresholds at the same mean readout depth, since the simple rules can match a learned gate while running fewer passes on average.

Evaluate the complete workload against the alternatives that spend the same time differently. For language and code, compare fixed depths, randomised depths, and the adaptive policy at the same expected position-layer evaluations, and
state plainly whether the first pass is reused or recomputed, because that single choice can reverse the ranking. For agents, multiply tokens per attempt by layers per token and measure throughput over successes and failures together,
since fewer interactions can offset deeper per-token computation almost exactly. For robots, compare the deeper controller with a shallow controller delayed to the same execution time, so the benefit of depth at fixed delay is
separated from the cost of waiting while the scene changes. For generators, split the budget between sampler steps and inner passes at matched FLOPs and report fidelity and coverage together, since a pass that improves the headline
distance while lowering recall is narrowing the output distribution rather than improving it uniformly. For every exit, audit safety and refusal behaviour directly, because supervision placement that leaves average quality unchanged
can still change first-exit refusals compared with final-pass supervision by a wide margin.

Run the serving path as part of the experiment, not as an afterthought. Measure time to the first token, the distribution of inter-token latency, peak memory, cache reads, and completed requests under the real concurrency and prompt
mix, since packing, deferral, and continuous depth batching can raise throughput even while increasing sequential rounds per token. Supplement deployment logs with randomised continuation on a sample of inputs that would otherwise
stop, because the outcome of continuing is missing exactly where the policy chose to stop. Release the reference inputs, predictions, exit decisions, and numerical tolerances with the checkpoint, and replay exit decisions with tokens
fixed to find the first token where batching, precision, or cache layout changes the result. Finally, treat single-checkpoint depth sweeps as evidence about that checkpoint only. A claim that a training objective reliably improves the
use of depth needs the comparison repeated across independently trained models, matched training computation, and the same workload metrics, because the survey's recurring pattern is that the benefit of another pass is real in some
settings, absent in others, and reversed by cache, scheduling, and supervision choices that a mean-depth number cannot see.
