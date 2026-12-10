> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]
# MaxSail: Navigating the Sea of Web Information with Agentic Search — Intermediate
## The problem
Open-web research asks an agent to answer obscure questions whose clues are scattered
across pages, linked through shared people, places, and relations, and only jointly
sufficient to single out one answer.
A working engineer can think of each question as a small constraint problem: the agent
must gather candidate facts, connect them across sources, revise its plan as new
evidence arrives, and tell the difference between a passage that merely mentions
a candidate and one that actually supports it.
The difficulty is that mistakes compound over a long investigation. A weak query wastes
a round, a misread page pollutes the context, and an early unsupported guess can cut off
the search before all clues are resolved, raising cost without raising accuracy.
Training such behavior is hard for three practical reasons. High-quality demonstrations
are expensive to collect, final-answer correctness alone says little about which
intermediate decision was good, and synthetic questions easily become either unanswerable
or solvable by a single direct lookup.
Filtering training data by whole-trajectory success creates its own trap: keeping only
fully successful runs discards many locally good decisions, while imitating every recorded
run reinforces redundant searches and unsupported conclusions.
MaxSail treats this as a systems problem rather than a single-model problem. It separates
reusable decision skills from complete-trajectory alignment, builds verifiable practice
questions whose answers are unique by construction, and runs training, data collection,
and evaluation through one shared harness with fixed tools, budgets, and context rules,
so gains can be attributed to data, training, or inference-time verification.
## Main ideas
1. **Two-stage capability-oriented mid-training.** Stage I trains five individual search
decisions — assessing whether search is needed, planning subgoals and stopping conditions,
reformulating failed queries, synthesizing supported answers with citations, and localizing
supporting spans — plus single-turn distillation in which a stronger teacher rewrites one
consequential turn seen against a shorter prefix, with loss only on that turn. Stage II keeps
the same turn-level pattern against longer prefixes and adds complete trajectories with loss
on verified spans plus multi-decision checks where plausible next actions are shuffled and
judged, so useful local actions from otherwise imperfect traces still teach the model.
2. **Answer-first constraint-driven task synthesis.** Synthesis starts from a known answer
entity rather than from a question, builds a connected evidence graph of answer,
intermediate entities, relations, and attributes coupled by shared entities, hides
intermediate names while keeping their relational roles, requires the full entity assignment
to be unique in the checked knowledge snapshot, prunes redundant identifying clues only while
that uniqueness holds, and then audits, obfuscates, and test-solves the resulting question
to check fidelity and solvability before it becomes training data.
3. **Correct-only adaptive efficiency with reliability penalties.** Outcome reward alone
cannot tell a short correct investigation from a long correct one, so MaxSail adds a
turn-based efficiency penalty computed only over judged-correct rollouts for the same
question, alongside a turn-local reliability penalty that treats recoverable format violations
recovered by fallback parsing as less severe than terminal protocol failures such as missing
answers or continued tool use after finalization, with tool observations excluded from policy
supervision.
4. **VeriMax verification-guided context management.** Instead of compressing a full context
into a summary or discarding it and restarting blind, VeriMax runs verification-guided episodes:
each episode produces a candidate and its trajectory, an auxiliary confidence scorer accepts
the answer only when its score clears a fixed threshold, and otherwise a trajectory auditor
returns a compact state of preserved findings, open issues, and next objective for productive
lines or orders a fresh start for unproductive or stalled ones, returning the highest-scored
candidate when the budget is exhausted without changing policy weights.
5. **Multi-agent breadth with candidate-by-clue verification.** VeriMax deepens one line of
investigation across episodes, while the multi-agent variant adds breadth inside one episode:
a lead delegates clue angles with work orders to parallel researchers, compiles their reports
into a candidate set and a verified, contradicted, or open matrix over clues, assigns fresh
checkers to close open cells, and then applies fixed disqualification and selection rules,
supported by per-node tool-result caching seeded from a shared snapshot with live fetch only
for new requests.
## How it works
Mid-training builds the building blocks first. The model practices routing decisions on factual
and freshness-sensitive questions, subgoal planning on multi-hop questions and successful traces,
query revision conditioned on retrieval feedback under a frozen backend, citation-grounded synthesis
with conflict handling and abstention, and span localization against distractors with shuffled
document order.
Single-turn distillation then teaches judgment in context: the teacher sees the request, action
history, observations, and unresolved subgoals up to a shorter prefix in Stage I compared with
a longer prefix in Stage II, rewrites only the next decision, and checks for tool validity, state
consistency, and no leakage of future information. Complete trajectories and multi-decision
interaction extend this to longer horizons without demanding that every full trace be worth
imitating end to end.
Post-training turns synthetic graphs into behavior. An answer entity anchors an evidence graph,
shared entities force branches to be solved jointly, uniqueness is checked over complete assignments
in snapshot K rather than over the final answer alone, unverified graphs are rejected rather than
assumed unique, redundant clues are removed while uniqueness is preserved, and questions are audited
for missing facts, exposed hidden names, reversed relations, and answer leakage before obfuscation
makes direct lookup harder.
Accepted tool-using rollouts that resolve these questions through grounded search become supervised
demonstrations for tool-protocol alignment, followed by reinforcement learning in which shorter
successful investigations are preferred within each question's sampled correct set while unsuccessful
exploration receives no length penalty, preserving the incentive to keep gathering evidence when
the answer is not yet supported.
At inference time the harness holds the runtime fixed. Each episode alternates free-form reasoning
with Search, Visit, and Sandbox calls under round, token, and wall-clock budgets, with rollback
of unparsable or repeat calls, deduplication of overlapping results, goal-conditioned page extraction
that degrades to cleaned page text on failure, and forced finalization that asks for a best-effort
answer from gathered evidence when budgets run out.
The baseline without verification returns its single-episode candidate directly. VeriMax instead scores
that candidate against the question and collected evidence on a bounded scale, returns it only when
the score meets its threshold, and otherwise audits which constraints remain open and carries forward
a compact audited state or restarts, so later episodes revisit the same question with explicit feedback
about what is confirmed, what is still open, and what to try next.
## Evidence
Headline accuracy shows verification doing most of the lifting on top of a capable policy. Under
averaged repeated-attempt scoring, the larger MaxSail-35B-A3B model scores 86.9% on BrowseComp
with VeriMax compared with 68.8% for the same checkpoint without VeriMax, 66.8% on xBench-DeepSearch
with VeriMax compared with 56.5% without it, and 90.7 F1 on DeepSearchQA with VeriMax compared with
79.4 F1 without it, with additional gains reported on expert-knowledge and structured-table benchmarks
under the same without-versus-with comparison.
Generalization beyond the training distribution is tested on held-out LoHoSearch, a set of 544 English
questions held out from all training and nearly twice as long as BrowseComp by median length, at
967 characters for LoHoSearch compared with 544 characters for BrowseComp. There the same 35B-A3B
checkpoint reaches 33.3% without context management compared with 34.7% for GPT-5.5, a gap of only
1.5 points, and roughly twice the accuracy of DeepSeek-V4-Pro at 16.0%, Claude-Opus-4.6 at 15.6%,
and Kimi-K2.6 at 15.5% under their published evaluations.
Adding VeriMax raises MaxSail from 33.3% without context management to 48.3% with VeriMax, a gain
of 15.0 points, placing it ahead of every listed reference model, which the authors attribute to
checking each partial candidate against collected evidence and spending further episodes on the
remaining clues rather than settling early.
Breadth and depth prove complementary when the same checkpoint is run under three harness settings.
Relative to the single-episode baseline, VeriMax adds 18.1 points on BrowseComp, 10.3 points on
XBench-DS, and 11.3 points F1 on DeepSearchQA, reaching 86.9%, 66.8%, and 90.7 F1 with VeriMax
compared with lower baseline scores without it, while multi-agent search adds a further 2.3 points,
9.2 points, and 1.0 points to reach 89.2% on BrowseComp with multi-agent search compared with 86.9%
with VeriMax, 76.0% on XBench-DS with multi-agent search compared with 66.8% with VeriMax, and 91.7 F1
on DeepSearchQA with multi-agent search compared with 90.7 F1 with VeriMax.
Efficiency results concern interaction cost under the baseline without VeriMax, not wall-clock latency.
Reinforcement learning keeps accuracy within one point of supervised fine-tuning while cutting tool-use
rounds by 39.6% on BrowseComp after RL compared with before RL and by 36.9% on xBench-DS after RL
compared with before RL, and cutting total tool calls by 19.1% on BrowseComp after RL compared with
before RL and by 21.1% on xBench-DS after RL compared with before RL, concentrating the remaining calls
into fewer rounds so the calls-per-round ratio rises.
MaxSail reports the fewest rounds and highest such ratio among the listed agents on both benchmarks
under this same no-VeriMax measurement, though redundant-call rates and VeriMax-time costs are not
directly measured.
Data ablations isolate training-data value from scale and stage by starting all variants from the same
mid-trained 9B checkpoint with fixed supervised configuration and budget and varying only the data.
MaxSail data reaches 63.0% average success on BrowseComp-50 with MaxSail data compared with 34.0% with
original OpenSeeker data and 49.8% with original REDSearcher data, and 58.0% on xBench-DS with MaxSail
data compared with 39.5% with original OpenSeeker data and 45.1% with original REDSearcher data.
The lead survives stronger controls at 63.0% and 58.0% with MaxSail data compared with 58.0% and 56.4%
with refined OpenSeeker data and 59.8% and 56.3% with refined REDSearcher data that keep the open-source
questions but regenerate trajectories through the stronger pipeline, with pass rates at 84.0% and 84.0%
with MaxSail data compared with lower pass rates without it.
Notably, MaxSail training traces are longest at 64.3 rounds and 267.0 calls with MaxSail data compared
with 39.5 rounds and 189.6 calls with OpenSeeker data and 42.0 rounds and 195.0 calls with REDSearcher
data, yet produce the lowest downstream evaluation rounds at 63.4 rounds on BrowseComp-50 with the
MaxSail-trained model compared with 70.7 rounds with the OpenSeeker-trained model and 77.7 rounds with
the REDSearcher-trained model, and 52.1 rounds on xBench-DS with the MaxSail-trained model compared with
56.5 rounds and 57.7 rounds with the two baselines, supporting the claim that longer demonstrations taught
more decisive search rather than longer search.
Cross-system comparisons carry the usual caveat: tools, backends, snapshots, budgets, and judges differ
across published reference numbers, Hugging Face access was blocked during MaxSail evaluation to reduce
leakage, and efficiency counts cover only two benchmarks without VeriMax, so they describe interaction
efficiency on those tasks rather than general latency or redundancy.
## How to apply it
Treat staged supervision as the default when intermediate decisions matter more than final answers alone.
Build unit-level practice for routing, planning, query repair, synthesis, and localization before aligning
full trajectories, keep loss on verified spans so imperfect traces still contribute useful turns, and hold
the tool contract, observation semantics, budgets, and context policy fixed between training and evaluation
so a change in scores means a change in the model or mechanism rather than a change in the harness.
Make practice questions answer-first when correctness must be checkable. Anchor each task in a known answer
and its supporting graph, require joint satisfaction of coupled clues rather than independent lookups, check
full uniqueness in a fixed snapshot, prune giveaway clues only while uniqueness holds, audit for missing
relations, exposed intermediates, reversed directions, and leaked answers, obfuscate to block surface retrieval,
and test-solve every question before spending reinforcement budget on it.
Reward efficiency only among successes and reliability on every turn. Penalize longer successful investigations
relative to shorter successful ones for the same question, never penalize continued evidence gathering on failures,
count turns rather than tokens or calls so batched calls are not punished, separate recoverable format errors
from terminal protocol failures with higher weight on the latter, and exclude tool observations from policy loss
so the model learns decisions rather than how to reproduce the web.
Deploy verification as an inference-time loop before scaling model size. Score each candidate against its own
trajectory, accept only above threshold, audit unresolved constraints into a compact carry-forward of confirmed
findings, open issues, and next objective, restart unproductive or repeated lines fresh, return the best-scored
candidate at budget exhaustion, and add parallel delegated researchers with per-candidate checkers only when one
verified line still leaves competing candidates open. Cache tool results by request with snapshot seeding and live
fetch only for misses when running at scale, so repeated evaluations stay repeatable and insulated from web drift.
