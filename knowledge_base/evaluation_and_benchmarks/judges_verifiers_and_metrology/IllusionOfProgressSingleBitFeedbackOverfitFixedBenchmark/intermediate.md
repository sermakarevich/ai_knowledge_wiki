> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Illusion of Progress: How a Single Bit of Feedback Can Overfit a Fixed Benchmark — Intermediate

## The problem

Most teams treat a benchmark as a test: train somewhere else, measure there, and trust a higher score to mean a better
model. The paper asks what happens when that same fixed set is used round after round to decide which candidate
survives. The uncomfortable answer is that the set stops behaving like a test and starts behaving like a validation set,
even if nobody trains on its examples, sees its labels, or learns its exact scores. If you keep whichever model scores
higher on it, the score you report for the winner is, by construction, the highest score seen so far on those particular
examples.

For a working engineer this is not an abstract worry about leaderboards. It is the ordinary loop of trying a variant,
checking the benchmark, keeping the variant if it helps, and trying the next idea from there. Each kept change looks
like progress on the dashboard. The question is whether that progress is progress on new examples from the same task, or
progress at fitting the idiosyncrasies of the examples you happened to freeze. The paper separates those two
possibilities by scoring every selected model, after the search, on an independent test set the proposer never saw, and
by tracking the gap between benchmark accuracy and test accuracy round by round.

The stakes are highest when the fixed set is small, when many rounds are run against it, and when an automated agent —
not just a human — reads the feedback and decides what to try next. In those conditions a rising benchmark line can
coexist with flat or falling real performance, so a team can ship the "improved" model while having paid complexity,
training time, and review effort for a gain that exists only on the reused examples. The remedy is not to stop
measuring. It is to change what is measured on, when the final test is drawn, and how much evidence a candidate needs
before it replaces the incumbent.

## Main ideas

1. **One-bit reuse mechanism.** A candidate replaces the incumbent only on a strictly higher score on the set used
   for selection, so after every round the retained model's score on that set is the maximum over the starting model and
   every candidate tried so far. The decision needs only whether the candidate beat the incumbent — a single bit per
   round instead of the examples, labels, or numerical score — yet that bit carries information about a nominal test set
   into selection. This holds whether candidates were planned in advance or proposed adaptively from earlier feedback,
   because the maximum is taken either way.

2. **Random-label and direct-fit controls.** To tell real improvement from fitting particular examples, the
   authors include a random-label task whose population accuracy is 50% by construction, since coin-flip labels give a
   model nothing learnable, and they compare selection gains against training directly on the benchmark. Two quantities
   carry the argument: the benchmark–test gap, benchmark accuracy minus independent test accuracy for the selected
   model, and the share of the direct-fit gain that mere selection recovers. Sets are named by their role in the search
   rather than their original intent, the proposer never sees the test set, and test accuracy is computed only after
   selection ends.

3. **Public-test disclosure for a code-writing agent.** The paper extends the question from choosing among
   finished models to steering the search itself. A Qwen3.8-27B agent writes classifier code under two conditions:
   seeing validation scores only, versus seeing validation scores plus accuracy on a frozen public test set whose
   examples and labels stay hidden. Both versions are then scored on the same private test set, so the comparison shows
   whether public scores merely change which finished model is picked, or also change what the agent proposes next.

4. **Stricter paired updates on a fixed benchmark.** When only a finite labelled set exists, the paper replaces
   "accept any improvement" with the Ladder paired rule: a candidate is accepted only when its mean gain over
   per-example fixes, introduced errors, and unchanged predictions exceeds one standard error of those paired changes.
   On a small set this is a demanding bar in practice, so the test is two-sided — how much score inflation the rule
   prevents, weighed against how many updates it refuses and how often it leaves the starting model in place.

5. **Successive fresh-batch validation.** The prescriptive idea is that, when independent labelled examples can be
   drawn from the target distribution, each round should be validated on a new batch and the final test set drawn only
   after the model is chosen. A model selected using all batches up to a given round has, in expectation, the same
   accuracy on the next independent batch as its true population accuracy, because that next batch played no part in
   selecting it. The paper compares this with reusing one batch, rotating or resampling from a finite pool, and drawing
   fresh synthetic batches, so that a shrinking gap on the first batch can be distinguished from a real test gain.

## How it works

The search loop is deliberately plain. A train set fits the starting model and each candidate's parameters. In each
round the incumbent and the candidate are scored on the same validation examples, and the candidate takes over only if
its accuracy there is strictly higher. The independent test set is scored after the loop, on data the proposer never
sees. In a fixed search the same validation set is used every round — called the benchmark when it is the frozen set
under scrutiny — while in a fresh search a new batch is drawn each round, and in a rotating search the loop cycles
through a pool of batches.

The mechanism follows from that loop. If the selected model's benchmark score after a round is the maximum of its
previous score and the new candidate's score, then the reported score can only stay flat or rise; it can never fall,
however unlucky the candidates are on new examples. Even a candidate list fixed in advance produces a non-negative
expected gap between the winner's benchmark accuracy and its population accuracy, because the winner is selected
precisely for scoring well on that sample. Adaptation — letting earlier scores choose the next candidate — can add to
this, but the paper treats that addition as a separate, still uncertain effect rather than assuming it.

Two mitigations change different parts of the loop. The Ladder rule changes the acceptance test: instead of any higher
total, the candidate's paired per-example changes must clear a standard-error threshold, and a rejection leaves both the
model and the reported score unchanged. Fresh batches change the data instead: no batch is reused, so there is no fixed
set whose maximum the search can climb. Rotation and resampling sit between the two — they spread feedback over a finite
pool, but the search can still adapt to the pool as a whole once every example in it has influenced a decision.

Generated feedback adds a third variation. Instead of drawing labelled examples from the real distribution, the fresh
search draws synthetic batches from a generator each round, and is compared against reusing the first synthetic batch.
That comparison isolates the effect of refreshing: both searches start from the same first batch and the same proposals,
so any difference in the gap between that first batch and a separate synthetic test set is attributable to reuse, while
scoring on real test data checks whether the synthetic signal transfers at all.

## Evidence

The cleanest evidence is the random-label control, where there is no signal to learn and population accuracy is 50% by
construction. Reusing a 32-example benchmark with one bit of feedback per round raised benchmark accuracy from 48.93% at
the start to 57.13% after eight rounds, to 60.35% after 32 rounds, and to 64.26% after 256 rounds, while independent
test accuracy ended at 49.85% — essentially the 50% chance level, versus the 64.26% benchmark figure from the same
selected models. A fresh-batch search over the same rounds ended at 50.24% on the benchmark versus 49.85% on the test
set, so the entire rise under reuse came from fitting the benchmark examples rather than from learning anything
transferable. The reuse effect also shrank with larger sets: after 256 rounds it added 14.02 percentage points to the
benchmark–test gap for 32-example random-label sets versus 8.26 points for 128-example random-label sets, and 10.21
points versus 4.12 points respectively for structured labels, comparing each size against its own fresh-batch baseline.

On real data the same pattern appears without needing adaptation. On BANKING77, after 32 rounds, reuse inflated the
benchmark–test gap by 6.58 points when the candidate list was fixed in advance versus fresh batches, and by 6.44 points
with adaptive proposals versus fresh batches; the difference between those two reuse effects was −0.14 points, with a
paired interval from −1.49 to 1.21 points that includes zero, so how much adaptation adds beyond a fixed list remains
genuinely uncertain even though one bit per comparison sufficed to reproduce the same choices. In the structured
Transformer task, selecting on the frozen benchmark rather than a separate fixed validation set raised the benchmark
score by 5.27 points versus the validation-selected models, while changing independent test accuracy by only −0.23
points versus that same validation baseline, with an interval from −1.08 to 0.62 points that includes zero. Selecting on
the train set itself was worse than selecting on the separate validation set, lowering test accuracy by 4.28 points
versus the validation reference.

Selection also recovered part of what training directly on the benchmark achieves. After 64 Transformer rounds,
selecting on the benchmark reached 81.35% on it versus 75.52% for selection on new batches and 100.00% when training on
it directly, which is 30.3% of the direct-fit gain recovered by selection versus 8.5% recovered with new batches, both
measured against the same starting model. Yet that benchmark advantage came with no test advantage: selection on the
benchmark changed test accuracy by +0.08 points versus new batches, with an interval from −0.83 to 0.99 points, and the
direct-fit model itself scored only 72.16% on the test set versus 100.00% on the benchmark it was trained on. In other
words, selection alone bought roughly a third of the benchmark gain that direct fitting buys, and none of the
corresponding test gain that a genuine improvement would show.

Showing public test scores to the code-writing agent widened the problem from model choice to search direction. Compared
with the same agent seeing validation scores only, showing Qwen3.8-27B the public test score raised public accuracy on
all five text tasks and widened the public–private gap by between 2.60 and 8.51 points on four of them versus the
validation-only agent, with the largest widenings on SST-2 and TweetEval Emotion. The single exception was CLINC150
Travel, where public accuracy rose by 1.76 points versus the validation-only agent and private accuracy rose by 1.84
points versus that same baseline, leaving the estimated gap change at −0.08 points versus the validation-only gap. The
exception matters because it shows the widening is not automatic: when both scores move together, the gap does not grow,
whereas on the other tasks the public score climbed while the private score stayed flat or fell relative to the
validation-only run.

On a fixed 12-example BANKING77 benchmark, the Ladder rule limited inflation at a visible cost. With adaptive proposals
it reduced the mean benchmark–test gap by 4.37 points versus exact-score acceptance, mostly by lowering the benchmark
score by 4.43 points versus exact acceptance rather than by raising test accuracy, which changed by only −0.06 points
versus exact acceptance. The cost was throughput: accepted updates fell from 0.81 per run under exact scores to 0.18 per
run under Ladder, and the starting model was left in place in 106 of 128 runs under Ladder versus 48 of 128 runs under
exact scores. Fresh real batches behaved differently from both: they kept accepting updates in every adaptive run versus
Ladder's frequent refusals, and finished 0.84 points higher on the test set than Ladder finished on the same test set.

Refreshing data helps, with qualifications about what is being compared. In the structured Transformer task, selecting
on a new simulator batch each round gave 76.01% test accuracy versus 76.21% for a separate fixed validation set, a
difference of −0.20 points versus the fixed-validation reference whose interval from −1.06 to 0.66 points does not by
itself prove practical equivalence without a margin set in advance. Rotation is weaker than it looks: in a 128-example
pool, resampling at round 64 added 1.62 points to the whole-pool gap versus fixed reuse of the first batch, with an
interval from 0.66 to 2.57 points, while changing test accuracy by −0.30 points versus fixed reuse — the overfitting
moved from the first batch to the pool as a whole. With generated feedback and random proposals, fresh batches lowered
the synthetic gap by 7.11 to 10.26 points on five text tasks versus reusing the first synthetic batch, and by 3.40 to 4.90
points on two tabular tasks versus the same reuse baseline, mostly because the first batch was used only once. Real
test accuracy improved on three of seven tasks versus fixed synthetic reuse — BANKING77 by +0.76 points, AG News by
+1.49 points, and TweetEval Emotion by +1.15 points, each with an interval above zero versus fixed reuse — while the
other four tasks had intervals including zero versus that baseline. When the code-writing agent received fresh synthetic
batches instead of a fixed one, the synthetic gap fell by 2.17 to 4.24 points on all five text tasks versus the
fixed-synthetic agent, but every interval for the change in real test accuracy versus that agent included zero.

## How to apply it.

Start by naming your sets by role, not by intention. If a set's feedback can change which model survives, it is a
validation set for that search, whatever it was called when it was collected — so track it the way the paper tracks the
benchmark: report the validation–test gap round by round rather than only at the end, and count the distinct labelled
examples the search consumed, comparing a fixed-set search that needed only its initial batch against a fresh-batch
search that consumed a new batch every round. A rising benchmark line with a rising gap is a warning, whereas a rising
benchmark line with a stable gap against an untouched test set is evidence of real progress. If you cannot score an
independent test set during development, at least keep one sealed and score it once, after selection, the way the paper
scores its test set only after the loop ends.

Where independent labelled examples can be drawn from the target distribution, prefer the paper's central prescription:
validate each round on a successive fresh batch, and draw the final test set only after the model is chosen, drawing a
fresh test set again if that test score leads to another model change. This is the cheapest way to make the next batch
act as an on-demand test set, because it never influenced the choice it is scoring. Before claiming that fresh batches
match a separate fixed validation set, set an equivalence margin in advance — a largest acceptable test-accuracy
difference versus the fixed-validation reference — since a confidence interval that merely includes zero shows
compatibility with no difference, not proof of equivalence within a margin that matters to you.

Where only a finite labelled set exists, choose your mitigation knowingly. A Ladder-style paired threshold will cut
score inflation versus accept-any-improvement, but budget for the throughput cost: far fewer accepted updates versus
exact acceptance, and a real chance that the starting model survives every round versus exact acceptance. If you rotate
or resample from a pool instead, monitor the gap against the whole pool, not only against the first batch, because a
smaller first-batch gap versus fixed reuse can coexist with a larger whole-pool gap versus fixed reuse. Larger batches
and larger sets also shrink the reuse effect versus smaller sets at the same round count, so increasing batch size is a
partial defence, not a substitute for an untouched test set when the search will run many rounds.

Treat synthetic feedback as a hypothesis to audit, not as free real data. Fresh synthetic batches reduce the first-batch
advantage versus a fixed synthetic batch, but check transfer versus real data directly: beyond the gap reduction versus
fixed synthetic reuse, ask whether real test accuracy improved versus fixed synthetic reuse, and audit the generator
itself by comparing label agreement, overlap with real examples, and ranking agreement against real scores versus
synthetic scores. More diverse generated text versus a single generator — more distinct word sequences and lower
within-intent similarity versus the single-generator panel — did not by itself guarantee a real test gain versus that
panel, since the real test change versus the single generator had an interval including zero. Finally, for agent-driven
search, decide what each score is allowed to influence: if an agent sees a public test score, assume it can steer
proposals toward that score versus a validation-only agent, log which scores each agent saw, and keep a private test set
that no version of the agent's feedback ever touched.
