# **Reward Assignment in Agentic Trajectories**

### **Reward Assignment in Agentic Trajectories**

![](../images/source-p11-1.png)

**Figure 7** **|** Turn-level rewards along example trajectories for the same question. (a,b) Contrast the shortest

and longest correct rollouts with no protocol violations, isolating the efficiency penalty. (c) Execution recovers

from a format violation, but the final answer is incorrect; no efficiency penalty is applied, and the erroneous

and subsequent valid turns receive rewards of −0 _._ 25 and 0, respectively. All trajectories are schematic, with
_𝛼_ = _𝛽_ = _𝑐_ = 0 _._ 5 for illustration.

could discourage this exploration and bias the policy toward premature termination. We therefore

restrict the efficiency penalty to judged-correct trajectories, favoring shorter successful solutions

without imposing an additional length-based penalty on unsuccessful exploration. This avoids a

_fail-fast problem_ : when an agent expects that it will fail, it may learn that a quick, unsupported answer

is preferable to continued evidence gathering. A length penalty on failed rollouts would then train

away exploration itself, rather than distinguish efficient resolution from unresolved uncertainty.

We use an adaptive, turn-based variant of Sample Optimal Length (SOL) from ShorterBetter (Yi et al.,

2025). Length _𝑇𝑖_ counts assistant turns, not tokens or tool calls: parallel calls within one turn count
once, while a turn without tool use still counts. When the judged-correct subset C _𝑥_ is nonempty,
define _𝑇_ [min] = min _𝑇_ and _𝑇_ [max] = max _𝑇_ . The efficiency penalty is

_𝑥_ [min] = min _𝑖_ ∈C _𝑥_ _𝑇𝑖_ and _𝑇𝑥_ [max]

_𝑥_ [max] = max _𝑖_ ∈C _𝑥_ _𝑇𝑖_ . The efficiency penalty is

_𝑇𝑖_ - _𝑇_ [min]

_𝑥_

_𝑥_ _,_

(5)

_𝑃𝑖_ [eff] =




_𝑥_

_𝑇_ [max] 

_𝑥_ [max] - _𝑇𝑥_ [min]

_,_ _𝑖_ ∈C _𝑥,_ _𝑇_ [max]

_𝑥_ [max] _> 𝑇𝑥_ [min]

0 _,_ otherwise _._

SearchArt uses threshold-defined utility regions over normalized turn counts (Mei et al., 2026). Such

regions may require model-specific recalibration and become misaligned during training. Our adaptive

reference instead recomputes both bounds from each question’s sampled correct rollouts, tracking

the policy’s evolving successful behavior without preset length cutoffs.

Before the joint cap, the shortest correct trajectory incurs no efficiency deduction and the longest

incurs _𝛼_ when their lengths differ. Incorrect trajectories receive no efficiency penalty; all-wrong groups

and correct subsets with no turn-count variation receive none either. The efficiency deduction is placed

11

on the last generated token before group-relative advantages are computed. This is a turn-based,

correct-only adaptation, rather than the original token-length penalty.

**Reliability Term.** Final-answer correctness does not ensure protocol-compliant execution: fallback

parsing may recover a malformed tool call and allow a correct answer. We consider a severity
weighted, turn-local penalty that distinguishes recoverable format errors from failures to complete

the interaction protocol.

For assistant turn _𝑘_ of trajectory _𝑖_, define

0 _,_ no protocol violation _,_

_𝑐,_ recoverable format violation _,_

1 _,_ terminal protocol violation _,_

_𝑃_ [rel]

_𝑖,𝑘_ [=]




0 _<_ _𝑐<_ 1 _._ (6)

Recoverable violations are malformed tool calls recovered by fallback parsing. Terminal violations are

missing valid final answers or failures of the forced-answer protocol, including continued tool use. If

checks overlap, the higher severity takes precedence.

Before the joint cap, recoverable and terminal violations contribute _𝛽𝑐_ and _𝛽_, respectively. Equation 4

limits their combined deduction with the efficiency penalty only on correct trajectories; incorrect

trajectories retain the full reliability deduction. Tool observations are excluded from policy supervision.

The proposed severity weighting and correctness cap remain to be implemented and empirically

validated.

**3.3.** **Harness and Context Management**

All rollout, trajectory collection, and evaluation in MaxSail run through one execution harness.

The harness fixes the agent–environment contract: the tool set and its observation formats, the

budgets that bound an episode, the policy that governs what the model sees once its interaction

history outgrows the context window, and an optional verification loop that decides whether a

candidate answer should be returned or followed by further investigation. The verification-guided

workflow, VeriMax (Section 3.3.4), starts with an agentic search episode that produces a candidate

and trajectory. Evidence-grounded verification checks the candidate, and trajectory auditing guides

the next episode when confidence is insufficient. The tool and context policies and the verification

loop are configurable, allowing their effects to be measured as controlled treatments of the same

checkpoint. Because training-time trajectory collection and evaluation share the same action parser,

tool semantics, context policy, and termination logic, the comparisons in Section 4 hold the runtime

fixed and vary only the model or the mechanism under study.

_**3.3.1.**_ _**Agent loop**_

An episode begins with a system prompt that declares the available tools and the final-answer

protocol, followed by the task question and, for a VeriMax refinement, the compact search state from

the preceding audit. The search policy then alternates between free-form reasoning and tool use:

each assistant turn may issue one or more tool calls, the harness executes them and appends the

observations to the history, and the next turn is generated from the extended history. The episode ends

when the model emits a candidate answer under the declared protocol, yielding both the answer and

its evidence-bearing trajectory. Without VeriMax, this candidate is returned directly; with VeriMax,

it is passed to the confidence scorer before the harness decides whether to return it or continue

investigating.

An episode is bounded by an interaction-round cap, a visible-context token budget, and the time

12

available under the per-sample wall-clock limit. Context exhaustion first invokes the configured

context policy (Section 3.3.3). When an episode can no longer continue under its budgets, the harness

performs _forced finalization_ : it appends a closing instruction that forbids further tool use and requests

a best-effort answer from the evidence gathered so far, so a budget-bound trajectory is scored on

what it found rather than counted as an automatic failure.

Defective actions are handled inside the loop. A tool call that cannot be parsed, or a byte-identical

repeat of an earlier call, is rolled back: the offending turn is removed from the visible history and the

model regenerates from the previous state. Rollbacks draw on a bounded attempt budget separate

from the round cap, so a policy that keeps emitting invalid actions runs out of budget instead of

looping indefinitely.

_**3.3.2.**_ _**Tool layer**_

The search policy uses Search and Visit to retrieve web results and evidence, and Sandbox to perform

computation. All three return observations to the policy, with observation semantics held fixed across

all experiments.

**Search.** The search tool returns an aggregated result page: ranked entries carrying title, URL, snippet,

and publication date where available. Search trajectories often re-issue near-duplicate queries, so the

harness can additionally track, per trajectory, which results the model has already seen. When a fresh

result page overlaps almost entirely with previously shown entries, the harness retrieves a deeper

candidate pool for the same query and returns the highest-ranked entries that are new to the model;

when that pool is itself used up, the observation states so explicitly and directs the model away from

repeating the query. Both behaviors surface as ordinary observations the policy can react to, not as

silent rewrites of its requests.

**Visit.** Copying a full page into the context is the fastest way to exhaust a context window, and most

of any page is irrelevant to the question at hand. The visit tool therefore takes a target URL together

with a short statement of what the model wants from the page. The harness fetches and normalizes

the page, then hands content and goal to an auxiliary extractor model, which returns the passages

relevant to the goal — verbatim evidence plus a brief summary — and only this extraction enters

the policy context. If extraction fails, or the call carries no goal, the tool degrades to returning the

cleaned page text, and the whole mechanism can be switched off per run to measure its contribution.

**Sandbox.** A Python execution tool backed by a sandbox pinned to the trajectory: variables and files

persist across calls within one episode, and the sandbox is destroyed when the episode ends, so no

state leaks between samples.

Across all tools, failures are policy inputs rather than events the harness papers over: an unreachable

page, a rate-limited domain, and an exhausted result pool each produce a distinct observation, and

deciding what to do next is left to the model.

_**3.3.3.**_ _**Context management**_

Long-horizon search can exhaust a context window within an episode and can require further

investigation after a candidate answer has been produced. The harness manages both cases without

requiring the search policy to expose a dedicated compression action. The first three settings below

govern history at the context limit; VeriMax governs the state passed between completed episodes,

using verification and auditing rather than context exhaustion to decide whether and how to continue.

**Off.** In `off`, the history grows untouched. When the next request would exceed the context budget,

the harness rolls back the newest tool interaction and proceeds directly to forced finalization. This is

the baseline: one window of evidence, answered from what fits.

13

**Table 1** **|** Three families of context management and verification-based scaling. Families are non-exclusive.

Summary examples include teacher rollouts (DeepSearch-World) and a machine-learning-engineering

trajectory-collection harness (Agents-A1). Verification controls inference effort and does not necessarily

compress context.

Method Family Representative Systems Mechanism

Summary QUEST (Xie et al., 2026a);

Step-DeepResearch (StepFun Agent-Team,

2025); DeepSearch-World (Geng et al.,

2026); Agents-A1 (Bai et al., 2026); AREX

(Lu et al., 2026); SearchArt

(DeepResearch) (Mei et al., 2026).

Discard-All QUEST (Xie et al., 2026a);

MiroThinker-1.7 (MiroMind Team et al.,

2026); FORT-Searcher (Deng et al., 2026);

SearchArt (DeepSearch) (Mei et al., 2026);

Marco DeepResearch (Zhu et al., 2026).

Verification-Based

Scaling

AREX (Lu et al., 2026); SearchArt (Mei

et al., 2026); Marco DeepResearch (Zhu

et al., 2026); MiroThinker-H1 (MiroMind

Team et al., 2026); Apodex-1.0-H (Apodex

Team, 2026a).

Compress accumulated history into a compact

research state containing useful findings, sources,

unresolved issues, and next steps. Compression can be

triggered by a context threshold or an explicit agent

action. Subsequent reasoning uses this state,

optionally together with recent interactions or

retrievable external memory.

Clear accumulated interaction history when a context

or turn budget is exhausted, or when the trajectory

becomes unproductive. Restart from the original

question and system instructions without carrying a

summary of the discarded trajectory.

Check intermediate decisions, candidate answers, or

complete evidence chains, and use the feedback to

allocate further inference effort. Insufficient support

prompts additional search, refinement, or resampling;

verified evidence guides answer acceptance or

selection. This control can be combined with summary

or discard-all policies.
