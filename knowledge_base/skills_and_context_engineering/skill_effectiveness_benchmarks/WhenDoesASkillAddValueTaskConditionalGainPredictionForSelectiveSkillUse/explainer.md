> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# When Does a Skill Add Value? Task-Conditional Gain Prediction for Selective Skill Use — In Plain Language

## What is this about?

AI agents can be given "skills" — reusable how-to guides that steer
several tool calls at once, like a calculator routine, a spreadsheet
playbook, or a coding checklist.

The surprise in this paper: those skills often do not help.
Sometimes they add nothing, sometimes they make the agent worse,
and they almost always cost extra tokens.

So the authors ask a practical question before running anything:
for this task and this fixed agent, will the skill actually raise
the chance of success?

Their answer is SKILL DELTA, a small predictor that looks at paired
history — the same agent run with the skill and without it — and
transfers what helped or hurt on similar past tasks to a new task.

If the predicted gain is positive, use the skill; otherwise skip it.

## Why does it matter?

It is easy to confuse "the agent succeeded with the skill" and
"the skill caused the success."

Imagine two questions that both score 80% with the skill.
One also scores 80% without it, the other only 40% without it.
Only the second one truly benefited, but a success-only score
treats them the same.

That mistake is expensive: skills consume tokens, and blindly
turning them always on wastes budget on tasks that never needed them.

Asking the agent itself ("do you need this skill?") barely helps here:
in 14 of 15 test settings it said "yes" over 91% of the time,
acting almost like always-on plus an extra routing bill.

Selective use matters because it keeps most of the success gain
while cutting tokens — about 21% saved on average — and because it
tells builders which kinds of tasks deserve a skill and which do not.

## How does it work?

Think of it as learning from controlled before-and-after trials.

1. Build a history bank. For each past task, run the same agent
   twice under the same setup: once with the skill, once without.
   The difference is the observed gain: +1 helped, -1 hurt, 0 no change.
2. Repeat when you can. One paired run is noisy, so averaging
   several runs sharpens each history entry without changing anything else.
3. Find comparable past tasks. For a new question, keep only
   eligible history — same skill or same task family — then pick up
   to 6 nearest neighbors by question-text similarity.
4. Average their gains. Weight closer neighbors more, keep zero-gain
   neighbors in the average so they pull the estimate toward zero,
   and fall back to a simple average if similarities are all zero.
5. Decide with a threshold. Use the skill only when the predicted gain
   beats the cutoff — by default, anything strictly above zero.

The theory names three ways this can go wrong: poor coverage
(no close neighbors), a misleading representation (similar wording,
different skill benefit), and noisy history (too few repeats).

It also connects prediction error to decision regret: mistaking a
tiny 1-point gain costs little, mistaking a 20-point gain costs a lot,
so both ranking quality and gain size must be measured.

No agent retraining is needed, and each prediction can point back
to the neighbor records and weights that produced it.

## Where can this be used?

Anywhere an agent reuses the same helpers on a stream of similar work:

- Tool-using assistants deciding per question whether to load
  a heavy workflow, search guide, or calculator routine.
- Medical or finance helpers where a calculation aid helps unit
  conversions but not definition questions on the same topic.
- Coding agents choosing when a bundle of coding guidelines is
  worth its token cost for the file at hand.
- Spreadsheet automation splitting cell-level fixes from
  sheet-level restructuring under one shared skill.
- Cost-aware routing: a DeepSeek Harness plugin in the paper gates
  skill injection before the first model step, so skipped tasks
  never pay the skill's tokens.
- Benchmark and deployment triage: reuse a paired-evaluation bank
  across many incoming tasks while the agent and skills stay stable,
  and recheck the bank when either changes.

The biggest win so far is steering skills toward the task groups
that benefit most, rather than micro-picking inside every group.

## Conclusions & takeaways

Skills are not automatically helpful; measure the change they cause,
not just success with them turned on.

Paired with/without history beats skill-only history at ranking
which tasks gain: better in 12 of 15 agent-benchmark settings tested
across five benchmarks and three agent stacks.

Selective use beats random use at the same skill-use rate everywhere
tested, by 4.3 points on average — mostly by sending skills to
higher-gain groups, with clear extra fine-grained wins on ToolQA.

Bigger history pools and more repeats generally help, neighborhood
size is a locality-versus-noise trade-off, and plain word overlap
can sometimes beat fancy embeddings at matching skill benefit.

Caveat: reported savings exclude building the bank itself, so the
deal is best when one bank serves many future tasks unchanged.

## Jargon decoder

| Term | What it means in plain words |
| --- | --- |
| Skill | A reusable how-to guide the agent reads, steering several tool steps at once |
| Gain | How much the skill changes success chance: with-skill rate minus without-skill rate |
| Paired execution | Running the same task twice, once with and once without the skill, for a fair comparison |
| Support / bank | The stored library of past paired runs used as evidence for new decisions |
| Neighbor transfer | Guessing a new task's gain by averaging gains of similar past tasks |
| Coverage | Whether the bank holds close-enough past tasks for the new question |
| Representation mismatch | When similar wording hides different skill needs, fooling similarity search |
| Execution noise | Random wobble in results from a single run; repeats smooth it out |
| Threshold policy | The rule "use the skill only if predicted gain beats a cutoff" |
| Regret | Success lost by making the wrong use-or-skip call versus knowing the true gain |
