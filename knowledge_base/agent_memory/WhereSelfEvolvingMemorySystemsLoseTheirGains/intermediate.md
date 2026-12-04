> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Where Self-Evolving Memory Systems Lose Their Gains: Failure Modes of the Evolution Loop — Intermediate

## The problem

Large language model agents that hold long conversations need a memory system to extract facts from past sessions, store them
in a memory bank, and retrieve the right pieces when a new question arrives. Because no single memory design wins everywhere,
recent work lets an agent evolve its own memory: evaluate the current version on development questions, diagnose the
failures, propose a revision to shared components such as retrieval settings, extraction templates, or answer prompts, and
keep the revision only when the development score improves. In practice these evolution loops climb fast for a few rounds and
then flatten, and nobody knew whether the loop was misled, mis-repairing, or forgetting.

This paper argues the loop rests on three assumptions that form a chain, so a break early in the chain starves everything
downstream. Evaluation must report which questions truly fail and how good a version truly is, revision must fix the true
cause without breaking other questions, and retention must keep accepted fixes in later rounds. The trouble is that standard
loops evaluate each version only once and accept on net score change, which cannot separate a real repair from sampling noise
and cannot reveal that a gain of two questions hides three newly broken ones. The authors test all three assumptions directly
with question-level evidence that does not trust the agent's own diagnosis.

The study covers four self-evolution methods on three conversational memory benchmarks, recording every question's outcome on
every version. EvolveMem, a tuner for a retrieval pipeline, MemPro, an agent that rewrites its own memory program, ARC
(AutoResearchClaw), an autonomous research loop run here in several configurations, and GEPA, a prompt optimizer for the
MemPro pipeline that writes no diagnosis, are all evolved on LoCoMo, a long-conversation question answering set, Mem-Gallery
in caption-only form, an image-grounded dialogue set given to the answer model as captions, and LongMemEval, a long-context
memory test. Main runs use Qwen models, an open model family, for the memory pipeline and judge, with GPT-4o and GPT-4o-mini,
frontier proprietary models, used for repeats as diagnoser, answer model, and ARC agent.

## Main ideas

1. **Question-level decomposition into repairs, regressions, and no-edit flips.** Each revision is paired with the parent it
   actually modified, and questions going from wrong to correct count as repairs while questions going from correct to wrong
   count as regressions, so accuracy change equals repairs minus regressions divided by the number of questions. Re-
   evaluations of an unchanged version supply the noise reference, which makes visible how much apparent progress would also
   appear with no edit at all. The construction needs only per-question outcomes plus repeats, so it generalizes to any
   iterative self-improving loop beyond memory.

2. **Intervention-defined failure stages and bottleneck stage.** Instead of trusting the agent's explanation, failures are
   localized by what fixes them: replay-correct failures turn correct on a simple replay, gold-unresolved failures stay wrong
   even when annotated gold evidence is placed in context, and the remainder split into S1 memory extraction (conversation to
   memory bank), S2 memory retrieval with planning and context assembly (question to final context), or S3 answer generation
   (prompt plus parsing to answer). The bottleneck stage is the stage holding the most attributable failures, which then
   serves as an independent reference for scoring whether a claim, proposal, or executed edit actually aimed at the right
   place.

3. **Alignment analysis linking targeting to repairs and shared-component regressions.** The paper separates the proposal the
   diagnoser makes from the action the executor really applies and from the incumbent version the next round builds on,
   noting that guards, no-ops, stale reads, and missing provenance often make all three differ. Edits aimed at the bottleneck
   stage repair substantially more failures than other edits yet break previously correct questions at similar rates, a
   pattern the authors explain with an observed-accuracy equation where alignment raises the repair term while the regression
   term from shared components persists and the repair pool shrinks as the main failure stage drains.

4. **Multi-round retention measurement against an unchanged-system baseline.** Each run's revisions are split into early and
   late halves and their repair and regression volumes are compared with the flip rates of an unchanged system evaluated
   twice, including a strict check that demands wrong-in-all- three-parent to correct-in-all-three-child outcomes. Late
   repairs fall toward flip levels while regressions persist, newly repaired questions fail again unusually often, and most
   recorded late repair would also appear on re-evaluation alone. This turns the vague plateau into a quantitative retention
   failure rather than a story about the agent running out of ideas.

5. **Verified feedback, repair rounds, and paired acceptance for MemPro.** Each failure mode gets one targeted mechanism:
   keep only failures that recur across repeated evaluations, add a round that narrows a revision that breaks questions, and
   keep a revision only when its stable repairs outweigh its stable regressions. Each mechanism reduces its targeted loss and
   lifts development accuracy, and together they lift held-out accuracy with much lower variation across runs. The
   prescription is to verify feedback, weigh what each revision breaks alongside what it repairs, and keep only repairs that
   hold.

## How it works (mechanism or steps, with the key numbers)

A round works as follows: the loop evaluates version R on development questions, the diagnoser D returns a claim plus a
proposal from the evaluations it saw, the executor A applies the proposal to a parent version to produce revision R-prime,
and an acceptance decision picks the incumbent the next round builds on. Crucially, the version the diagnoser read need not
be the parent that gets edited, and the executed action can differ from the proposal, which matters because ARC in closed
mode edits only configuration while in open mode it also edits extraction and answer prompts, and its diagnoser reads the
root under r0 or the incumbent under inc depending on the setup. Every loop in the study evaluates each version once and
accepts on net score change, so neither diagnosis nor acceptance sees whether an outcome holds across evaluations.

To judge evaluation stability the harness re-evaluates fixed versions three more times and reruns whole loops four times from
the same root. Re-evaluating a fixed version flips about 3% of outcomes in F1-selected loops such as EvolveMem and ARC and
about a tenth, 8.7% for MemPro and 10.8% for GEPA, in judge-selected loops on LoCoMo, with most variation coming from
regenerating answers rather than from the judge itself. Rejudging fixed answers flips only 0.4% of outcomes, while
regenerating from fixed memory flips 7.5% and rebuilding memory first flips 7.8% on the MemPro root, and rebuilding EvolveMem
memory with unchanged code alone flips 17% of outcomes. Against twice the standard deviation of re- evaluation score
differences, 50 to 96% of accepted steps change the score by less than 2 sigma, with 7 of 14 for EvolveMem and 22 of 23 for
MemPro, so a single evaluation cannot tell a small gain from a lucky re-evaluation of its parent.

Attribution then filters which failures memory could even fix by replaying each failure and answering it from gold evidence.
Only a minority of MemPro root failures are attributable to memory at all: 34% (40 of 117) on LoCoMo, 26% (35 of 136) on Mem-
Gallery, and 40% (10 of 25) on LongMemEval, while on LoCoMo another 31% turn correct on replay alone and 34% stay wrong even
with gold evidence. Whether a gold- unresolved failure counts as wrong can even depend on the judge, since rejudging fixed
MemPro answers with a second judge moves a held-out gain from +2.74 to -0.15 points. An edit is called aligned when it
targets the bottleneck stage computed from attributable failures only, evaluated on the seen version for claim and proposal
and on the applied parent for the executed action.

## Evidence & results (what was measured, with comparisons)

Proposals miss the bottleneck surprisingly often: 56 of 67 EvolveMem proposals miss it with 18 of 34 scored diagnoses giving
a retrieval explanation but proposing an answer-stage change, while ARC closed/r0 reads the root by design yet edits an
evolved incumbent in 47 of 57 rounds with the stale reading being where diagnosis first goes wrong in 28 of them. Alignment
matters strongly for repairs but not for regressions. Aligned edits fix roughly a third of parent failures, 34 to 41%,
against under a fifth, 8 to 20%, for misaligned ones, and all 26 edits whose repairs and net change both exceed their own
binomial 2-sigma band are aligned. Read against each loop's own noise floor, 17 of 28 aligned edits in EvolveMem plus ARC
closed/r0 raise the score versus 1 of 42 misaligned ones, or 24 of 38 versus 1 of 46 across three loops, yet aligned and
misaligned edits both break 4 to 6% of previously correct questions, and 14 of 46 misaligned edits repair beyond noise only
to have those repairs offset by regressions.

Shared components explain why regressions do not fall with better targeting. Overall 427 of 499 regressions fall on questions
whose retrieved context changed, and two ARC open/inc answer-prompt edits leave every context intact yet still lose 12.5% of
correct questions, showing even prompt-only changes propagate. At the common root S2 retrieval holds three quarters of
attributable failures, but by each conversation's final version S2 failures fall by half or more in EvolveMem and ARC
closed/r0 and by a third in ARC open/inc while S1 and S3 barely move, so early gains come almost entirely from broad
retrieval upgrades before the pool drains. A stage-guided proposer that follows the bottleneck through a fixed menu of 12
recipes reaches a useful retrieval upgrade earlier and ends about 4 points above after seven rounds, confirming stage
information helps when actually applied.

Retention fails across all six methods on all three datasets. Repair volume falls from early to late revisions in all 18
settings while regression volume falls less or not at all in all but one, so late revisions break at least as many questions
as they repair in 16 of 18 settings. After subtracting no- edit flips, EvolveMem on LoCoMo sees above-noise repairs fall from
4.0 to 1.9 points while above-noise regressions rise from 1.3 to 2.3 points, late ARC repairs sit near re-evaluation flip
levels and MemPro falls below them, and when MemPro parent and child are each evaluated three times only 4 of 98 late
recorded repairs go from wrong in all three parent runs to correct in all three child runs. Newly repaired questions fail at
the next step far more often than already-correct ones, and about half of questions an unchanged version turns correct on re-
evaluation fail again on a third evaluation.

With verified feedback, repair rounds, and paired acceptance, MemPro development accuracy reaches about

92.3 against about 86.7 for the unmodified loop with far smaller run-to-run variation, dev SD 0.49 across three runs, while
all arms gain about 3 to 4 points on held-out questions with no significant difference between arms at the smaller
154-question development size. The best arm's held-out gain SD is

0.29 points versus 2.00 for the baseline's four runs, yet a control that merely evaluates twice and selects by the mean gains
+2.59 plus-or-minus 2.12 points, no better than single-evaluation baseline at +3.24 plus-or-minus 1.40, while the full fix
gains +4.76 plus-or-minus 0.84, so stability does not come from averaging alone. Doubling the development set to 308
questions lets unmodified MemPro raise held- out accuracy by nearly 6 points, though only 2 of 15 revisions exceed the set's
own variation, showing larger sets let major steps through while small late steps stay within noise.

## How to apply it

If you run any loop that rewrites prompts, configs, or memory code from dev-set scores, adopt the paper's accounting before
trusting the curve. Evaluate every candidate at least twice, keep per-question outcomes rather than only the mean, and report
repairs and regressions separately with the no-edit flip rate from re-evaluating the parent as your noise floor. Accept a
revision only when its stable repairs clearly outweigh its stable regressions, not when a single net score ticks up by a
point or two. This is especially important for judge-scored loops, where flip rates near 10% make sub-2-sigma steps, the
majority of accepted steps in the paper, essentially unselectable on one pass.

Make targeting checkable rather than trusting the agent's story. Log the proposal, the executed diff, and the parent it
applied to, plus which retrieved contexts changed, and score alignment against an independent probe such as replay and gold-
evidence tests rather than the diagnoser's own labels. Expect early wins from broad retrieval changes and plan for the repair
pool to shrink: once S2-style retrieval failures are drained, later edits trade small repairs for steady regressions through
shared components. Add a repair round that narrows a revision that breaks questions, keep only failures that recur across
repeats as your work list, and grow or withhold part of the development set so that major steps pass while one-question late
steps are filtered.

## Limitations & open questions

The fixes stabilize development accuracy but carry over to held-out questions only in part, and the paper leaves why as
explicitly open beyond noting that 154-question runs cannot reliably detect held-out advantages below roughly 3 points. Once
noisy flips are filtered, most remaining development failures cannot be attributed to memory at all, with only 5 of the
root's 20 stable failures turning correct from gold evidence, so repairing them may need question-specific changes rather
than shared-component fixes. Late accepted steps also change only one or two stable questions, within the development set's
own variation, which is why doubling the set to 308 questions helps major steps come through while 13 of 15 revisions still
sit within noise.

Several caveats limit direct transfer. Results are measured on conversational memory QA with specific pipelines, F1 and
judge-accuracy selection metrics, and Qwen plus GPT-4o family models, so loops with different judges, structured memories, or
tool-use traces will have different flip rates and attributable shares that must be remeasured rather than borrowed. The
strict three-evaluation stability check is expensive, provenance logging for S1 versus S2 separation needs engineering, and
gold-evidence probes assume annotated evidence exists. Future work the authors name is to combine verified feedback and
paired acceptance with larger or withheld selection sets and to check whether held-out gains come from the same failure kinds
as development gains, rather than assuming a higher dev score means the same bugs were fixed.
