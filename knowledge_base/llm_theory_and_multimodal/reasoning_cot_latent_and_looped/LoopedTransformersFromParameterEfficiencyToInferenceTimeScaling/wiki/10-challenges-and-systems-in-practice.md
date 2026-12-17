> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Challenges and systems in practice
**In one sentence:** Packing, deferral, and batching can raise throughput even while increasing sequential rounds per token, and whether extra passes help — in speed, accuracy, or generalization — can only be judged from workload-level measurements of cache work, latency distributions, corrections versus new errors, and retained intermediate state, not from mean depth or aggregate accuracy alone.
## Key points
- On Ouro-1.4B at four passes (context length 1,024, 64 concurrent requests, H100), packing raises rounds per committed token from 0.94 to 1.15 versus placing each position in a separate row, but cuts cache reads per committed token from 6.6 to 2.0 and raises throughput from 0.49× to 1.50× ordinary autoregressive decoding (Li & Lu, 2026, Table 1).
- Schedules (2, 2, 2, 2) and (1, 1, 1, 5) both need eight useful updates, but the second fills only 8 of 20 slots; removing idle rows eliminates 12 empty slots yet leaves a chain of five dependent passes for the last request, so four passes run at batch size one unless the scheduler fills the vacated slots with other work.
- Timings at uniform depth can overstate adaptive speed: in a 370M model with per-step supervision and penalty coefficient 0.1, exit threshold 0.7 gives 2.48 steps per token at batch size 32 and decodes 1.62× as fast as fixed eight-step decoding on one H200, whereas interpolating fixed-depth timings predicts 2.25×.
- Continuous depth batching fills idle slots between successive applications of the shared block by giving each request its own cache addresses, allowing requests at different depths to combine; if unshared layers follow the block, waiting can improve final-layer utilization but delays the next token for early finishers (Schwethelm et al., 2026b).
- MixLoop makes scheduling simpler by training a separate low-rank adapter per supported depth on a frozen backbone, so pooling can serve a changing mix of budgets — although accuracy at each depth then also reflects that separate adaptation (He et al., 2026a).
- Deferring work in ScaleRLT's Ouro-1.4B rollouts — first prediction four passes over the prompt, thereafter every fourth token a four-pass readout and the others two-pass — yields 1.18 to 1.54 times the rollout throughput of immediate execution, even though most tokens eventually receive all four passes (Lu et al., 2026b, Table 4).
- Runtime validation matters as much as timing: PackLoop reproduced reference tokens under greedy decoding in FP32 tests with TF32 disabled, while deployed Maze and DeepThinking versions ran without errors yet solved none of their test mazes (Kolawole et al., 2026); for Huginn-0125 on a GH200, repeated uncached runs agreed on all 128 prompts, but supplying 496 of 512 prompt tokens from cache left only 108 matching outputs.
- A stopping policy's gain is bounded by corrections, not net accuracy: Huginn got 27 of 128 ARC-Challenge questions right at pass 24 and 27 at pass 32, overlapping on 24, so even a perfect selector solves only 27 + 27 − 24 = 30, not 54.

---
## Packing Ouro-1.4B at four passes

On Ouro-1.4B at four passes, packing increases the rounds per committed token from 0.94 to 1.15 relative to placing each position in a separate row. In exchange, cache reads per committed token fall from 6.6 to 2.0. At a context length of 1,024 with 64 concurrent requests on an H100, separate rows deliver 0.49× the throughput of ordinary autoregressive decoding. The packed layout delivers 1.50× (Li & Lu, 2026, Table 1):

| Layout | Rounds per committed token | Cache reads per committed token | Throughput vs ordinary autoregressive decoding |
|---|---|---|---|
| Separate rows | 0.94 | 6.6 | 0.49× |
| Packed | 1.15 | 2.0 | 1.50× |

> "In this setting, the layout with fewer sequential rounds has lower throughput."

The schedules (2, 2, 2, 2) and (1, 1, 1, 5) both require eight useful updates. The first fills every slot. The second fills only eight of twenty because three requests finish after one pass and the fourth needs five. Removing idle rows eliminates twelve empty slots but leaves a chain of five dependent passes for the last request. Four passes run at batch size one unless the scheduler can fill the vacated slots with other work.

For this reason, timings at a uniform depth can give an optimistic estimate of performance at the same mean depth. In a 370M model trained with per-step supervision and a penalty coefficient of 0.1, an exit threshold of 0.7 gives 2.48 steps per token at batch size 32 (Wu et al., 2026, Table 9). On one H200, this adaptive run decodes 1.62× as fast as fixed eight-step decoding. Interpolating timings from fixed-depth runs would predict a factor of 2.25.

Continuous depth batching lets a scheduler fill idle slots between successive applications of the shared block. By assigning each request its own cache addresses, the scheduler can combine requests at different depths (Schwethelm et al., 2026b). If unshared layers follow the block, another decision remains. Waiting for several requests to finish their passes can improve utilization in the final layers but delay the next token for requests that finish early.

Scheduling is simpler when the requested depth is known in advance. MixLoop trains a separate low-rank adapter for each supported depth on a frozen backbone and schedules calls to that backbone across requests (He et al., 2026a). Pooling requests allows the system to serve a changing mix of budgets, although accuracy at each depth also reflects separate adaptation. A comparison with independent models needs to specify how capacity is divided among them and how quickly the mix of requests changes.

The effect on total latency also depends on how much time the system spends processing the prompt (Schwethelm et al., 2026b).

## Deferring work in a rollout

**Deferring work in a rollout.** A decoder can also process several positions together by postponing some of their updates. In ScaleRLT's mixed-depth policy for Ouro-1.4B, the first prediction uses four passes over the prompt. Thereafter every fourth input token receives a four-pass readout and the others a two-pass readout. A later four-pass prediction still needs deeper keys and values at preceding positions, but the decoder can wait and compute them together. Under the same readout policy, deferral yields 1.18 to 1.54 times the rollout throughput of immediate execution. Each of the four configurations was timed once on a GH200 in FP32 with CUDA graphs (Lu et al., 2026b, Table 4). Batching saves time even though most tokens eventually receive all four passes.

Under greedy decoding, the accelerated and reference decoders must produce identical tokens. PackLoop reproduced the reference tokens in the authors' FP32 tests with TF32 disabled (Li & Lu, 2026, Sec. 4 and Table 9). In reduced precision, batch shape can affect even the reference decoder, and the authors assess task performance separately. For stochastic decoding, the requirement is to preserve the output distribution. Identical seeds need not yield identical sequences if the implementations assign random draws to different positions.

When these rollouts supply data for reinforcement learning, the probabilities used in the loss must reflect the policy that sampled the tokens. Grouping updates can change those probabilities through floating-point rounding. ScaleRLT replays the rollout schedule without gradients to recover the log probabilities of the sampled tokens, then differentiates through a dense computation (Lu et al., 2026b, Eq. 1 and Table 2). The replay supplies the numerical values for the loss, while the dense computation supplies the gradients.

## 8.7. Reproducible comparisons across workloads

The throughput of a decoder captures only part of the cost of generating a rollout. More generally, the unit of evaluation should reflect the task (Table 13). In robotic control, a fall in mean depth can leave the longest delays unchanged. Relating the iterations in RD-VLA (Tur et al., 2026, Table II) to the rate of new observations requires timing the interval from image capture to action. In visual question answering, several questions may refer to the same image. A system can share the encoding cost up to the first operation that uses information specific to a question.

_Table 13._ Conditions and measurements for comparing complete workloads. When a task has a deadline, the denominator for success includes failures and timeouts. Reporting latency only for successes can understate the cost of an attempt.

| Unit of evaluation | Conditions to match or report | Measurements |
|---|---|---|
| **Text request** (Schwethelm et al., 2026b) | Prompt and output lengths, arrival times, exit rule, cache layout, and concurrency | Time to first token, distribution of inter-token latency, generated tokens, and peak memory |
| **Software agent rollout** (Zeng et al., 2026b) | Repository snapshot, available tools, execution limits, retries, and test harness | Task success, model calls, generated tokens, time in tools, and total elapsed time |
| **Generated image** (Chng et al., 2026) | Resolution, sampler, guidance, denoiser calls, and loop schedule | Quality across seeds, network evaluations, elapsed time, and peak memory per image |
| **Image and question** (Zhou et al., 2026a) | Resolution, visual prefix length, questions per image, and prefix reuse | Accuracy, visual prefill time, bytes retained per image, and incremental cost per question |
| **Robot episode** (Tur et al., 2026) | Observation frequency, action horizon, stopping rule, and time limit | Success, observation-to-action delay distribution, missed deadlines, and interventions |

**Runtime validation.** A timing comparison is meaningful only if the implementations still perform the intended computation. In an audit of iterative networks, deployed versions of Maze and DeepThinking ran without reporting errors yet solved none of the mazes in their respective tests (Kolawole et al., 2026). The authors detected divergence by comparing early hidden states with a reference run.

For a recurrent Transformer, feeding both implementations the same sequence of tokens prevents differences in earlier predictions from changing later inputs. Comparing hidden states at each pass then reveals where cached and uncached runs first diverge. The tolerance must reflect numerical precision. For deliberately approximate compression, the effect on task quality also matters.

Stochastic initialization complicates this comparison. Huginn can initialize a token from fresh noise or the preceding token's final state (Geiping et al., 2025, Sec. 6.3). With fresh noise, reusing a prefix can change which random draws reach later tokens. In a study of Huginn-0125 on a GH200, Lu et al. (2026a, Sec. 4.4) associate the noise with the request seed, position, and channel. Repeated uncached runs agree token for token on all 128 prompts. When the cache supplies 496 of 512 prompt tokens, only 108 outputs match the uncached run. The GPU processes a shorter suffix, which can change rounding even when each position receives the same noise. Reproducing the comparison requires the initialization rule, assignment of random draws, and prefill chunk size as well as the seed.

**Reproducing depth comparisons.** A fixed checkpoint allows several inference policies to be compared without retraining. For example, the Huginn implementation (Geiping et al., 2025) exposes the pass count at inference, and the Ouro checkpoints (Zhu et al., 2025) allow separate depth sweeps for the base and reasoning models. Even with identical weights, a change in the prompt, tokenizer, or scoring rule can alter which examples benefit from another pass.

Reproducing a speedup also requires matching how the policy runs. In Mixture-of-Recursions, the router chooses which tokens continue and the attention policy determines which keys remain visible (Bae et al., 2025b). Even with both choices fixed, the cost of gathering tokens and reading the cache can vary, as the FlashLoop kernels illustrate (Yang & Liu, 2026). Replaying the same routes isolates this cost. Repeating the evaluation with the router active tests whether numerical differences also change which tokens continue.

Measuring how much work a system saves establishes the budget available for harder inputs. Deciding where to spend it requires predicting which problems the model could solve with more time.

## 9. Challenges and Future Directions

Can a looped Transformer solve longer problems by repeating a procedure it learned on shorter ones? In the state-tracking task of Section 4.4, the model must report the final contents of five slots after a sequence of swaps. For sequences of 20–40 swaps, allowing about 1.25 passes per swap instead of one raised exact-match accuracy from 20.0% to 29.4%. For 40–80 swaps, the same model scored at most 0.2% across the five budgets tested (Jung et al., 2026, Table D.1).

Longer sequences introduce no new operation, but the model may have to retain a value through many more updates before it needs that value again. A model that has yet to complete the last few swaps may benefit from another pass. One that has overwritten a value may need to reconstruct part of the sequence. The final score cannot distinguish these failures, yet the distinction matters for deciding which inputs merit more computation.

### 9.1. When does a learned operation generalize?

**Finding and using intermediate results.** A swap can go wrong because the model selects the wrong slots or because it has already lost track of their contents. One way to separate these possibilities is to tell the model where to look without telling it what it should find. In the expression tree experiments of Section 4.4, directing attention to the correct operand positions raised accuracy from 10% to 63% on trees of depth five. At depth eight, accuracy remained near 12% with or without that guidance (Guilhot et al., 2026).

Consider a model trained to evaluate (*a* + *b*)(*c* + *d*) by storing each sum at its plus sign. Suppose it gives the wrong product even when the multiplication step can read only those two positions. We could then supply the correct sums at the same positions. If the model now succeeds, comparing each original sum immediately after addition and just before multiplication could help distinguish a calculation error from the loss of a correct value.

Even if a model retains a value, can it use that value in a different calculation? Suppose two calculations both yield seven. The next instruction doubles that value in one calculation and subtracts three in the other. If the instructions occupy separate positions, we can exchange the states that encode seven while leaving the instructions intact. A transferable representation should preserve both answers, 14 and 4. Substituting a state that encodes eight should change them to 16 and 5. A control would exchange states between computations with identical next instructions. A failure even in this case could mean that the intervention disrupted the state or that it targeted the wrong pass. A failure confined to exchanges across instructions would suggest that the model encodes a value differently depending on how it will use it.

**Training for revision and retention.** A model may need to retain one value while updating the rest of its state. TRM keeps its current answer separate from the latent state it uses for further computation (Jolicoeur-Martineau, 2025). The experiments of Zhou et al. (2026b) suggest why this separation can help. Freezing a state that already yields a correct answer can deprive other positions of information they need on later passes.

In the multiplication task, we could supply the first sum either before the model computes the second or just before it multiplies them. Only the first condition requires it to retain the value across a delay. Occasionally correcting the supplied sum during the delay would test whether the model can revise a value it has learned to protect. With a nonzero second sum and a reliable multiplication step, the product distinguishes the original value from the correction.

### 9.2. How much can a stopping policy gain?

The same tension between preservation and revision arises when a model chooses which prediction to return. If a later pass only corrects errors, an early exit can save work but cannot improve on the later prediction. If that pass also introduces new errors, a policy that recognizes those cases can in principle outperform either fixed exit.

**Limits of aggregate accuracy.** Huginn answered 27 of 128 ARC-Challenge questions correctly at pass 24 and 27 at pass 32 (Section 4.6). If the two sets of correct answers were disjoint, a selector with access to the answer key could solve 54 questions. In fact, the sets overlap on 24 questions (Luo & Yu, 2026, Table 7), so even a perfect selector could solve only 27 + 27 − 24 = 30.

More generally, suppose we score both predictions on each example as correct or incorrect and weight all examples equally. Let *Cᵣ* and *Cₛ* denote correct predictions at depths *r* < *s*, with accuracies *p* = Pr(*Cᵣ*) and *q* = Pr(*Cₛ*). An oracle chooses a correct prediction whenever either exit supplies one (Lu et al., 2026c, Sec. 4.6, Eq. 13). Its gain over always stopping at *r* is the fraction of examples corrected at *s*, *b* = Pr(¬*Cᵣ*, *Cₛ*). If only *p* and *q* are known, the Fréchet–Hoeffding bounds (Lin et al., 2014, Eq. 1) give

max(0, *q* − *p*) ≤ *b* ≤ min(*q*, 1 − *p*). (24)

The more often the two exits get the same examples right, the fewer mistakes the later exit can correct. Maximum overlap gives the lower bound and minimum overlap the upper bound.

To assess the benefit of selecting an exit for each input, a natural baseline uses whichever fixed exit has higher accuracy overall. The oracle gains *p* + *b* − max(*p*, *q*) over this baseline. By Equation (14), the gain equals the smaller of the correction rate and the new-error rate.

Figure 12 shows why a net gain in accuracy can be misleading. In both panels, accuracy rises from 60% to 70% between exits. In (a), the later exit corrects one mistake and introduces none. A selector can save work but cannot improve on 70%. In (b), the later exit corrects four mistakes and introduces three. Retaining the three earlier answers that would otherwise become incorrect lets the oracle reach 100%.

![Figure 12(a): one correction, no new errors — accuracy 60% → 70%, oracle accuracy 70%](images/source-p48-1.png)

![Figure 12(b): four corrections, three new errors — accuracy 60% → 70%, oracle accuracy 100%](images/source-p48-2.png)

_Figure 12._ **The same gain in accuracy can conceal different numbers of corrections and new errors.** Each column is one item. Dots denote correct predictions and crosses denote errors. The last row marks a correction (+), a new error (−), or unchanged correctness (=). An oracle keeps a correct prediction from either exit. In (a) it matches the later exit. In (b) it also preserves three earlier correct answers. The correction rates *b* = 0.1 and 0.4 attain the bounds in Equation (24).

The results on two-hop questions in Figure 10 are close to the first pattern. Across five comparisons, accuracy rises by 9.76–15.94 percentage points from one pass to three. So few correct answers are lost that an oracle choosing between the two exits can gain only another 0.43–1.09 points over three passes.

The overlap needed for this calculation is rarely apparent from a benchmark score. All 20 checkpoint–benchmark pairs in Figure 6 score lower at eight passes than at four. The lower scores are compatible both with no corrections and with many corrections offset by even more new errors. For binary outcomes, reporting the number of examples both exits solve would suffice to recover that count. Repeated generations and category averages also require a rule for pairing and weighting observations. Distributional metrics such as Fréchet Inception Distance do not assign a binary outcome to each example.

**Estimating the value of continuing.** To approach the oracle in practice, a controller has to anticipate the effect of another pass from what it has seen so far. Even defining that effect requires care when the model knows its budget in advance. In LoopFormer, the planned depth can affect the very first update (Section 3.2). Extending a short run midway can then produce a different answer from a run planned to be long from the outset. To measure the benefit of continuing, both choices must start from the same state.

Let *Zᵣ* denote the information available at depth *r*, *Yₜ* the indicator of a correct answer at exit *t*, and Δ*c* the additional cost of continuing to *s*. If each unit of cost carries a penalty *λ* ≥ 0, the expected advantage of continuing is

*g*(*z*) = E[*Yₛ* − *Yᵣ* − *λ*Δ*c* | *Zᵣ* = *z*]. (25)

If costs add across inputs and the decision affects no other prediction, continuing when *g*(*z*) > 0 maximizes expected reward after costs. The difficulty is predicting which errors the model can correct. A model may be uncertain because it has yet to find a fact in the prompt or because the prompt omits that fact. A useful controller would distinguish these cases from the sequence of states it has observed.

An alternative to estimating this gain directly is to predict whether the current answer is correct. Mu et al. (2026, Fig. 3 and Table 5) trained two controllers for a conventional 24-layer model. One predicted current correctness and the other predicted the change in correctness under a specified continuation policy. At single-query latencies matched to within 2%, the first policy gave higher task accuracy in 21 of 33 comparisons, the second in 11, with one tie. The comparisons span 16 combinations of task and random seed.

Estimating *g* from ordinary deployment logs is particularly difficult. For each input on which the model stopped, the outcome of continuing is missing. One option is to run both paths on held-out inputs. Another is to continue on a random sample of inputs that would otherwise have stopped. Weighting these observations by the inverse of their sampling probabilities would estimate how often another pass helps or hurts.

**Interactions between exit decisions.** Early-exit classifiers can bound the risk of error when selecting a prediction (Jazbec et al., 2023; 2024). In recurrent generation, the decision at one position can also affect other positions and requests. A later token may need an updated version of a state that already yielded a correct answer (Section 4.6). An extra pass can fill an idle slot in a batch or delay every request in it.

Consider a prompt that states a fact and later asks about it. Vary the depth at the fact and at the question independently, using two depths at each position. Comparing all four combinations would show whether more work on the question can compensate for an early exit at the fact. A decoder that can revisit the earlier position would also let us measure the cost of recovering the missing state.

### 9.3. How should training and inference budgets be coupled?

The same model may have time for only a few passes in an interactive service and many more when processing documents overnight. A controller can choose the depth of each prediction, but training determines which depths offer useful predictions in the first place. How should a model learn to make accurate early predictions while retaining the ability to improve them?

**Training for a mix of requests.** Two training decisions affect that balance. One is when to introduce a range of depths (Piterbarg et al., 2026). Training first on short runs rewards the model for making useful predictions early. The other is how far to propagate gradients through the recurrent block (Xiong et al., 2026). Truncating backpropagation can prevent the final loss from rewarding an early update whose benefit appears several passes later. Varying both schedules at fixed pretraining cost would test when better early predictions come at the expense of later ones.

Training a separate model for each workload avoids this compromise but requires more storage. A single model running at variable depth can leave processors idle as requests finish at different times. Comparing these alternatives requires specifying the mix of requests and how many requests will share the cost of training.

**Reinvesting parameter savings.** Sharing weights also frees space for other parameters. At similar parameter and computation budgets, adding experts or redistributing capacity between depth and width yields nearly identical mean validation losses. The preferred design varies across datasets (Bai et al., 2026). Other uses of the available space include enlarging the input encoder or learning a small correction for each pass (Bae et al., 2025a). These choices affect how much training data each parameter sees. The encoder processes every input, an expert processes only tokens routed to it, and a late correction applies only to tokens that reach that pass.

In sparse models, the amount of training each expert receives also depends on how often the routers select it across passes. In MiMiMo, a separate router selects experts on each pass (Zeng et al., 2026b). The two passes effectively have separate pools if no expert used on the first pass is ever used on the second. Even when the pools overlap, an individual token may visit entirely different experts.

Some tokens will revisit an expert simply because that expert is popular. Shuffling second-pass assignments among tokens within each layer and sequence would preserve expert frequencies and give the overlap expected from random pairing.

**Covers:** the packing and deferral discussion preceding §8.7 (Ouro-1.4B at four passes, continuous depth batching, MixLoop, ScaleRLT deferral), §8.7 "Reproducible comparisons across workloads" including Table 13 and runtime validation, §9 "Challenges and Future Directions", §9.1 "When does a learned operation generalize?", §9.2 "How much can a stopping policy gain?" including Equations (24)–(25) and Figure 12, and the opening of §9.3 "How should training and inference budgets be coupled?" through the MiMiMo router discussion.
