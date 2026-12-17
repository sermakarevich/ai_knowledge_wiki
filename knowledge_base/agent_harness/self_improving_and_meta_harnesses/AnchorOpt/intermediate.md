> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]
# AnchorOpt: Structured Runtime Optimization in Agent Harnesses — Intermediate

## The problem

If you maintain an agent harness, the failure you see at the end of a run is rarely where the run went wrong. An
answer can fail because a tool was never called, because a fact was retrieved too late, because a memory write was
rejected when storage was full, or because a recovery action looked sensible locally and then pushed the agent into a
worse state. Those steps can also leave persistent state behind, so an early mistake changes what every later step
sees. The visible symptom and the consequential decision are therefore often separated by several steps.

That separation makes harness improvement hard to search jointly. A useful change must settle where in the loop to
intervene, what information is available at that point, what action can still be executed there, and how it will
interact with other installed changes. Searching all of those choices together invites plausible-sounding proposals
that cannot work, such as inspecting a tool error before the tool has run or suppressing a call that has already
completed. Prompt tuning does not remove the difficulty: a global instruction is applied everywhere and mediated by
the host model, so it can help in aggregate while hurting a particular memory backend or state. AnchorOpt is for
engineers who already have a working harness and want to improve it without redesigning the agent loop, the memory
system, or the host model.

## Main ideas

1. **Boundary-conditioned local controllers:** An intervention is a small controller anchored at one runtime boundary,
   rather than a free-form edit anywhere in the code. The boundary jointly restricts what can be observed and what can
   still be changed, so invalid combinations are excluded before evaluation.

2. **Backward localization:** Search starts from residual failures under the current system and traces them back to
   the earlier consequential decision. A fact missing at retrieval may trace back to a rejected write, in which case
   fixing the later retrieval message cannot create the fact that was never stored.

3. **Alternating signal–policy search:** At a fixed boundary, first search for good actions under the signals already
   available. Only when that budgeted search finds no acceptable controller while important failures remain, expand
   the checkable signals. Changing the boundary and enriching the signal are different moves.

4. **Sequential portfolio construction against a moving incumbent:** Add controllers one at a time rather than
   designing a joint portfolio in isolation. After each acceptance, regenerate trajectories and re-mine failures, so
   each candidate is judged by what it adds in the context where it will run.

5. **Adapter-separated optimization and deployment:** A reusable optimization core handles diagnosis, search, and
   evaluation, while a harness-specific adapter declares boundaries, observable signals, and executable actions. A
   stronger model can help offline, but the deployed runtime evaluates conditions itself, so the optimization model is
   not needed at inference.

## How it works

Start from the native harness with its host model fixed. The adapter exposes where control is possible:
pre-generation, where context and persistent state are visible but no proposed call exists yet;
post-generation/pre-execution, where a proposed response or tool call and its arguments are visible and can still be
passed through, reconsidered, suppressed, or replaced; and post-execution, where the realized result or error is
visible for recovery or transformation, but a completed call cannot be undone by suppressing it afterwards. Choosing
the boundary therefore constrains signal and action together.

Each candidate is a location–signal–action triple. The signal is a checkable condition extracted from information
available at that boundary, and the action comes from a small operator vocabulary: preserve native execution, reprompt
the model, suppress a pending call, substitute a pending call or its arguments, or transform intermediate information.
The runtime, not the host model, evaluates the condition and dispatches the action. A reprompt is therefore issued
reliably when its condition holds, but the host may still not comply with the request, whereas suppression or
substitution before execution is executed control flow rather than advice in a prompt.

The loop then runs against the current incumbent. Execute the system, collect residual failures, and localize them
backward to consequential decisions. Propose candidates only at those localized boundaries, using only feasible
signals and actions. Evaluate each candidate counterfactually against the incumbent on the whole corpus, not only on
episodes where it fires, because a change to persistent state can help or hurt later episodes without firing again at
the affected point. Promote a candidate only when it is mechanically executable at its declared boundary, improves
training success compared with the incumbent, and maintains or improves development success compared with the
incumbent; for hosts whose generations vary a lot between runs, average repeated evaluations before deciding.

If a candidate passes, append it to the portfolio, regenerate trajectories under the new incumbent, and re-mine
residuals, because the next best intervention may change once the first is installed. If no candidate passes under the
current signals while consequential failures remain, hold the portfolio fixed, expand the checkable signals at the
localized boundaries, and search again. Stop when the budget is exhausted compared with the planned search budget,
when no consequential residuals remain compared with the starting incumbent, or when signal expansion adds nothing
compared with the previous signal set. Freeze the final portfolio before test evaluation, so test queries never
influence selection.

This design leaves every accepted controller inspectable as an explicit condition, boundary, and action, which you can
audit, revalidate, or retire as models and workflows drift. It also makes the adapter a real engineering cost rather
than a flag: the BFCL adapter, exposing tool calls, container identity, retrieval results and similarity, capacity,
and error signals, took roughly 3.3K lines compared with roughly 1.9K lines for the AppWorld adapter exposing proposed
code and API targets, execution results, errors, and pagination indicators. That work buys the guarantee that signals
exist at the boundary and actions can execute there.

## Evidence

On BFCL Agent Memory, AnchorOpt improved strict test success on several hosts compared with each host’s native
harness, and the contrast with open-ended source-level editing is clear. Self-Harness, which searches broader harness
edits, deployed a successful modification on two of the six BFCL hosts compared with retaining the native harness on
the other four hosts, whereas AnchorOpt improved strict test success by 4.0 percentage points over the native harness
with MiniMax M2.5. The paper reports each method’s change relative to its own recorded native harness on matched
within-host queries, so read the gains as within-host improvements rather than as a fully paired race between absolute
scores.

On AppWorld, where the metric is task-goal completion rather than completion of every task in a scenario, AnchorOpt
improved MiniMax test task-goal completion from 55.2% under its native reference to 60.6% with learned controllers,
and improved Granite 4.1-30B from 26.7% under its native reference to 30.0%. In the Granite case that gain of 3.3
percentage points over the native reference came from a controller acting after generation but before tool execution,
addressing proposed actions that could otherwise produce incomplete data or target nonexistent APIs, while
Self-Harness retained the native harness in that same comparison.

The comparison with GEPA, which optimizes a shared globally applied prompt, shows that local and global optimization
solve different problems. GEPA raised Qwen test success on BFCL from 19.1% under the native harness to 35.7% with the
learned prompt, a large aggregate gain over the native reference. That aggregate concealed opposite backend effects on
the frozen test split compared with the native harness: key–value fell from 3/24 native successes to 2/24 with GEPA,
while recursive-summary rose from 7/20 native successes to 17/20 with GEPA and vector rose from 6/40 native successes
to 11/40 with GEPA. A prompt can carry backend-specific advice, but AnchorOpt dispatches an intervention only in the
local state it was designed for, leaving other states on native execution.

Combining a frozen GEPA prompt with a frozen AnchorOpt portfolio helped when the two addressed different failures, and
overlapped when they addressed the same ones. On Granite 4.2-30B the combination reached 36/84 test successes,
compared with 30/84 for GEPA alone relative to its native reference and 29/84 for AnchorOpt alone relative to its
native reference, although that increment over GEPA alone was not statistically distinguishable from no gain compared
with GEPA. On Gemma 4 12B the combination reached 38/84 test successes, compared with 25/84 for GEPA alone and 27/84
for AnchorOpt alone on the same test split. Focused MiniMax studies make the mechanism explicit: a vector read-side
controller added no net benefit over the frozen GEPA incumbent, staying at 29/104 successes with the controller
compared with 29/104 without it, whereas a key–value capacity controller addressing rejected writes added further
successes over that frozen GEPA incumbent. Re-mine against the current incumbent instead of assuming frozen components
compose additively.

Transfer across hosts was conditional rather than universal. A frozen portfolio of 11 controllers learned on Granite
4.2-30B was installed unchanged on other BFCL hosts, with no relearning or target-specific selection, and test gains
relative to each target’s native harness were concentrated where the target’s failures resembled the source’s. Gemma 4
12B gained 19.0 percentage points over its native test result, Granite 4.2-8B gained 4.8 percentage points over its
native test result, and MiniMax M2.5 gained 3.3 percentage points over its native test result, while Qwen3.6-35B
showed no net test change compared with its native result because that host already issued tool calls in almost all
episodes. A compatible interface made the portfolio executable on the new host, but compatibility alone did not make
it beneficial there.

Reliability on τ-bench improved in specific cells compared with the corresponding native harness, not uniformly. With
Granite 4.1-30B on airline tasks, AnchorOpt raised single-run success from 0.188 under the native harness to 0.350,
and raised success in every repeated trial of the same task from 0.000 under the native harness to 0.350, with seven
of the twenty airline tasks succeeding in every trial compared with none of the twenty under the native harness.
Across the nine host–domain cells studied, the mean single-run gain over the corresponding native harness was 3.6
percentage points, yet MiniMax on airline tasks saw every-trial reliability fall from 0.600 under the native harness
to 0.450 even though its single-run success rose compared with the native harness. Average success and consistency are
different properties.

The CCTU constraint study shows why intervention frequency belongs in the objective. A single
post-generation/pre-execution controller on Qwen3.6-35B reduced total constraint violations by 11.6% on training
episodes compared with the native harness and by 8.8% on test episodes compared with the native harness, without
changing solve rate compared with the native harness on either split. Allowing intervention on every eligible turn
removed 326 length violations compared with 188 removed under a selective policy on training episodes, but introduced
409 redundant identical tool calls compared with only 23 introduced under the selective policy. Preventing more local
violations than a selective policy is not the same as improving the task compared with that policy.

Autonomous discovery recovered useful controllers without prior controller identities, signals, policies, or reported
gains. In the blind Opus-to-Granite setting, a portfolio of 5 controllers raised optimization-set success from 30.0%
under the native harness to 37.6%, and raised test success from 16.7% under the native harness to 21.4%; a portfolio
of 2 controllers for MiniMax raised test success from 42.7% under the native harness to 46.7%, while the Qwen
workstream retained the native harness compared with deploying a learned portfolio. The learner independently found a
thin-retrieval-content condition — a successful tool call returning insufficient evidence — and learned a selective
cross-container merge for it, while human-guided search reached a larger training gain under a distinct, unmatched
protocol compared with the blind protocol and should not be read as a matched estimate of the value of human guidance.

Costs must be budgeted in both directions. At matched optimization-token budgets, AnchorOpt achieved higher
training-plus-development success than the comparator in five of the six comparisons made at the same budget, without
establishing uniform superiority over every comparator at that budget. Checking an activation condition at deployment
took roughly 4 microseconds per decision with no optimization-model call in that check, compared with host-model calls
an intervention can trigger, yet end-to-end input-token consumption rose by 18–43% relative to the native harness
across the BFCL hosts studied, mainly when interventions triggered retrieval or verification. Cheap checks do not
imply a cheap run compared with the native harness.

## How to apply it

Treat your existing harness as the starting point. Where your loop already exposes lifecycle or tool-call hooks,
declare the boundaries you can genuinely observe and act on — before generation, after a proposal exists but before it
executes, and after a result returns — and record for each boundary which signals exist there and which actions are
executable there. Do not borrow a signal from later in the episode just because it would be diagnostic: if the
information does not exist at the boundary compared with later boundaries, the controller cannot use it, and the
diagnosis becomes an unexecutable proposal.

Instrument for localization, not just failure counting. For the incumbent you actually run, record residual failures,
the consequential decisions that plausibly caused them, and whether a feasible alternative action existed at each
decision point. Work backward from the failure to the earliest decision that could have prevented it — a write that
never landed, a retrieval never attempted, or a proposed call whose arguments cannot succeed — and propose controllers
at that point rather than patching the final answer. Keep the format strict: boundary, locally checkable condition,
and executable action, or the candidate is not yet a controller compared with an accepted one.

Evaluate against the whole corpus and the current incumbent. Promote a candidate only when training success improves
compared with the incumbent and development success does not regress compared with the incumbent, averaging repeated
runs for variable hosts compared with a single lucky run. Freeze the portfolio before touching test data compared with
selection data, and never use test queries for discovery or selection. Trigger-filtered gains are diagnostic only
compared with whole-corpus gains, because changed persistent state can affect later episodes without firing again.

Install sequentially and re-mine after each acceptance compared with installing a designed portfolio all at once. If
you tune a prompt, re-mine the failures remaining under that prompt and test local controllers against the prompt as
incumbent compared with assuming the old portfolio still adds value. Treat a transferred portfolio the same way:
revalidate it on your host’s failures compared with the source host’s failures, and retire individual controllers when
the model, workflow, or task distribution drifts compared with the conditions under which they were accepted. Include
firing rate, extra retrieval and verification calls, violations, latency, and token cost in acceptance compared with
task success alone, because a controller that prevents more violations than a selective alternative while introducing
far more redundant calls than that alternative can be worse overall compared with the selective policy. Remember the
boundary of the method itself: it improves runtime control inside your current harness compared with redesigning
memory, orchestration, or the agent loop, its structured space deliberately restricts what can be learned compared
with open-ended edits, sequential acceptance can reject combinations that would only help together compared with
single controllers, and empirical acceptance on selection data does not guarantee safety or generalization compared
with an untouched test.
