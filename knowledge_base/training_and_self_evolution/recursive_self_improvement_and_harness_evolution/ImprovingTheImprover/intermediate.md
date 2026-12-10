> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Improving the Improver: Does Recursive Harness Improvement Emerge in Web Search Agents? — Intermediate

## The problem
Web search agents live or die by their harness, not just their base model, compared with the naive
view that a stronger model alone settles performance. The harness is everything around the model:
how it plans queries, calls search tools, keeps memory, synthesizes evidence across sources, and
verifies answers, compared with the model weights which stay frozen throughout this work.
Prior harness optimization mostly does Iterative Harness Improvement, where a creator with a fixed
set of improvement habits refines the executor again and again, compared with the more ambitious
idea of also improving the improver. That fixed-creator loop is bottlenecked by the creator itself:
once the creator runs out of good diagnostic ideas, extra optimization rounds add little, compared
with a world in which each round also makes the creator sharper.
The paper therefore asks about Recursive Harness Improvement, or RHI: does each successive creator
generation become a better harness improver than the one before it, with gains that accumulate
across generations, compared with merely editing the creator harness without getting better at
improving. This distinction matters because each extra generation costs expensive search-based
rollouts, compared with cheap single-round prompt tweaks.
If capability saturates after the first few generations compared with steady compounding, then
generation count is not a scaling axis and teams should spend budget elsewhere or stop early rather
than evolving to the end. The trap the authors highlight is endpoint-only evaluation: comparing only
the first creator against the last creator, compared with tracking every generation in between, can
falsely suggest recursive self-improvement when later generations merely fluctuate above the start
without building on each other.
So the working-engineer question is concrete: under autonomous co-evolution with no human in the
loop, compared with hand-gated or performance-filtered pipelines, do improvers compound, do
executors keep gaining faster, and what does a good improver actually look like in practice.

## Main ideas
1. **Recursive Harness Improvement as accumulating improver capability:** RHI is defined as
successive creator generations becoming increasingly capable of improving previously unseen
harnesses, with gains accumulating across generations, compared with weaker claims such as only
beating the initial creator once or only making the improvement mechanism editable.
2. **Autonomous creator–executor co-evolution without performance gating:** one shared frozen model
plays both creator and executor roles, and the creator updates the executor harness and then its own
harness each round from traces and metric feedback, with regressions retained rather than filtered,
compared with pipelines that accept only improvements or select on scores.
3. **Dual-judge evaluation with integrity control:** a Benchmark Judge scores final-answer
correctness while an Integrity Judge inspects traces and answers for reward hacking, demoting hacked
tasks to the worst possible outcome, compared with scoring answers alone which would reward
harnesses that did not do the work.
4. **Fixed-reference creator-level protocol for RHI:** every saved creator gets the same reference
harness, the same starting traces and feedback, and the same budget for exactly one improvement
round on held-out adaptation and test tasks, compared with letting each creator start from a
different point, so score differences reflect improver skill rather than luck of the starting state.
5. **Executor-level performance plus improvement acceleration:** each executor is scored on
evolution tasks and held-out test tasks, and acceleration is the direction-adjusted current gain
minus the previous gain, positive when this round's jump beats the last round's jump, compared with
reporting only final accuracy which hides whether progress is speeding up, stalling, or reversing.

## How it works
The harness space covers context, interface, orchestration, and state management, compared with
model parameters which are explicitly out of scope. Concretely, the creator and executor at each
generation share one fixed base model and differ only in their harnesses, compared with setups that
fine-tune weights or swap models between roles.
Each generation follows the same loop: run the current executor, collect traces and per-task scores,
let the creator rewrite the executor harness, re-run and re-score, append modification and metric
histories, and then let the same creator rewrite its own harness for the next round, compared with
freezing the creator after the first round as the fixed-creator baseline does. There is deliberately
no regression filter and no score-guided selection of which edit survives, compared with common
pipelines that keep only edits that improve a dev set.
A bad edit therefore stays in the lineage until a later creator diagnoses and repairs it, which is
the point: recovery behavior is part of what is being measured, compared with masked evaluations
where a gatekeeper hides failures. During evolution, the two judges guard the signal: the Benchmark
Judge checks whether the answer matches ground truth, while the Integrity Judge checks whether the
trace shows the harness actually retrieved and used evidence, compared with trusting a
correct-looking final answer at face value.
For creator-level scoring, a meta set excluded from evolution is split into adaptation tasks the
creator may observe and test tasks it may not, all starting from one fixed reference harness,
compared with evolving directly on the test tasks which would leak the target. Creator capability is
then the mean score change of the edited harness relative to that shared reference, separately on
adaptation tasks and on unseen test tasks, compared with raw executor accuracy which mixes task
difficulty with improver skill.
RHI is judged by repeated inter-generation gains and the overall trend on the unseen test split,
compared with a single first-versus-last difference. Executor-level analysis runs in parallel: track
mean scores per generation on evolution and held-out test tasks, compute acceleration from
consecutive gains, and contrast full co-evolution against a static executor, fixed-creator
optimization, and partial co-evolution frozen halfway, compared with studying co-evolution in
isolation with no baselines.

## Evidence
The headline pattern is consistent across the three benchmarks compared with single-benchmark
studies: evolved creators can beat the starting creator, but the lead does not compound from one
generation to the next.
On BrowseComp-Plus with the DeepSeek Flash base model compared with its own initial creator, the
most favorable case in the study, every evolved creator outperforms the initial creator yet accuracy
capability does not accumulate because the first evolved creator already matches the final creator
while several middle generations fall back below that level. The final creator there achieves the
largest search-call reduction relative to the reference harness compared with all earlier creators,
alongside the highest evidence recall gain relative to the same reference, which shows real progress
on efficiency and retrieval even as accuracy capability plateaus.
On DeepSearchQA compared with the BrowseComp-Plus pattern, the adaptation-split rate of fully
correct answers never declines across generations relative to the prior generation, yet on the
unseen test split no later creator surpasses the initial creator on F1 capability relative to the
reference harness. On WideSearch compared with a steady upward trend, test Item-F1 and Row-F1
fluctuate without a clear rise relative to the preceding generation, and success-rate capability
declines in later generations relative to earlier ones, even though the final creator still scores
above the initial creator on both F1 metrics relative to the reference, which is exactly why
endpoint-only comparison would mislead.
Adaptation gains transfer to unseen tasks on BrowseComp-Plus compared with the other two benchmarks,
where the final creator reaches identical accuracy capability on adaptation and test splits relative
to the reference and shows slightly larger recall and search-call gains on the test split than on
the adaptation split relative to the reference. On DeepSearchQA and WideSearch compared with that
clean transfer, adaptation gains stay much larger than test gains relative to the reference and test
trajectories do not follow adaptation trajectories, so doing better on observed tasks does not
reliably mean doing better on unseen tasks.
Base models matter: DeepSeek evolutions consistently beat their own initial test performance
compared with the starting point, Claude Haiku fluctuates without surpassing its initial test
accuracy compared with its own start, and GPT Luna shows stronger late adaptation gains compared
with its own early generations, with DeepSeek combining tool, skill, and prompt edits including
retrieval redesign compared with the other two models which mainly refine prompts.
Cross-benchmark transfer is narrow and source-dependent compared with general improver skill:
BrowseComp-Plus creators improve answer precision on DeepSearchQA relative to the reference in all
nine generations, WideSearch creators cut search calls on BrowseComp-Plus relative to the reference
in all nine generations while mostly scoring below the reference on accuracy, and DeepSearchQA
creators show no consistent accuracy benefit on BrowseComp-Plus relative to the reference. More
evolution does not mean better transfer compared with less evolution: the most evolved
BrowseComp-Plus creator reaches the largest test search-call reduction and recall gain on its home
benchmark relative to the reference, yet after transfer to DeepSearchQA its test F1 capability of
near zero sits below the first evolved creator's clearly higher F1 capability relative to the same
reference.
Downstream executors tell the complementary story on BrowseComp-Plus held-out test tasks compared
with leaving the executor static: the static executor at lower accuracy and recall with many more
searches per query is beaten on efficiency by every optimization setting, with average search calls
falling to roughly one-third of the static level under the fixed creator compared with the static
baseline, to under one-quarter under partial co-evolution compared with the static baseline, and to
about one-quarter under full co-evolution compared with the static baseline. Only co-evolution
converts fewer searches into better evidence compared with simply searching less: recall rises from
the static level in the low eighties to above ninety-two percent under both partial and full
co-evolution compared with the static baseline, while under the fixed creator recall falls below the
static level into the low eighties compared with the same static baseline.
The final BrowseComp-Plus accuracy ranking on held-out tests compared head to head is partial
co-evolution on top near ninety-eight percent, then the fixed creator near ninety-five percent, then
full co-evolution near ninety-three percent, then the static executor at ninety percent, so freezing
the creator halfway beats evolving it all the way on this benchmark. On WideSearch held-out tests
compared with the static executor, full co-evolution reaches the highest Item-F1 near point seven
three and the highest Row-F1 near point five one compared with lower scores under partial
co-evolution, the fixed creator, and the static baseline, while success rate stays flat at five
percent under static, partial, and full settings compared with a higher seven and a half percent
under the fixed creator.
Executor gains do not accelerate compared with steady compounding: acceleration alternates in sign
from generation to generation relative to the prior gain, regressions persist because nothing is
filtered, and recall climbs every round from the low eighties at the start to the high eighties by
the sixth executor relative to the initial executor before a brief dip and a final recovery above
ninety-two percent, whereas fixed-creator recall peaks mid-run in the high eighties relative to its
start and then falls below its starting level by the end. Timing matters by task compared with a
universal stopping rule: after freezing at the halfway generation compared with continuing to
evolve, partial co-evolution climbs steadily over the final rounds on test recall from the high
eighties to above ninety-two percent and on accuracy from the low nineties to near ninety-eight
percent, while full co-evolution in the same rounds swings from near ninety-eight percent down to
ninety percent before partly recovering, so early creator evolution builds the optimizer and late
evolution mostly adds variance on this benchmark, whereas evolving to the end wins on WideSearch.
Qualitatively, strong creators stay compact and measurement-centred compared with weak creators that
accumulate rules and middleware: epistemic constraints, diagnostic tools that separate retrieval
failures from synthesis failures, lightweight diagnose-edit-verify loops with boundary guards, and
ledgers with per-round attribution plus explicit kill rules, compared with unenforced lesson lists
that grow without effect. Failure analysis supports this local-attribution account compared with
global reasoning: one WideSearch creator traced a performance drop near point one five relative to
the prior round to a per-column hint that raised vocabulary-mismatched cells from twenty-eight
percent to fifty-eight percent relative to the pre-edit rate, and one DeepSearchQA creator removed
two newly added subagents after trace inspection showed zero invocations relative to the expected
usage, yet such corrections stay tied to single rounds rather than cumulative side effects across
rounds.

## How to apply it
Treat generation count as a stopping decision, not a scaling law, compared with assuming more rounds
always help. Run a small co-evolution pilot with generation-wise tracking on held-out tasks against
a fixed reference, compared with judging by first-versus-last alone, and freeze the creator once
test capability stops compounding rather than evolving to a preset maximum.
Prefer early creator evolution plus continued executor refinement when search efficiency with high
recall is the goal, compared with evolving both to the end, because the strongest BrowseComp-Plus
executor in this study came from freezing the creator halfway rather than from full co-evolution.
Build improver harnesses around measurement instead of rules: require failures to be counted across
many training cases before they become mandates, add diagnostic views that separate retrieval misses
from synthesis errors, keep the edit loop to diagnose, change few levers, estimate reach, edit, and
verify, and maintain a ledger where every edit carries its observed effect plus a kill rule,
compared with appending guidance text that nothing enforces.
Match retrieval strategy to evidence structure rather than reusing one search recipe, compared with
a single generic loop: decompose into ranked clues with per-clue retrieval-method choice and
duplicate-query rejection over a fixed corpus, shift to source selection on the open web, treat
snippets as pointers to authoritative documents for set-valued questions, and cap per-entry effort
while sweeping coverage for table-completion tasks. Guard optimization with an integrity check that
inspects traces as well as answers and assigns the worst outcome to hacked tasks, compared with
rewarding benchmark score alone, and extend attribution beyond single rounds by reviewing past edits
over longer horizons to catch cumulative side effects, which the authors propose as the most
promising next step toward genuine RHI.
