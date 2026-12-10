> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Reward Assignment in Agentic Trajectories
**In one sentence:** MaxSail assigns turn-level rewards with a correct-only adaptive efficiency penalty plus a severity-weighted turn-local reliability penalty, all executed under one shared harness that fixes tools, budgets, context policy, and termination.
## Key points
- The efficiency penalty is restricted to judged-correct trajectories to avoid a *fail-fast problem* where an agent expecting failure learns that "a quick, unsupported answer is preferable to continued evidence gathering."
- Length `T_i` counts assistant turns, not tokens or tool calls: parallel calls within one turn count once, while a turn without tool use still counts.
- Bounds are adaptive per question from the sampled correct subset `C_x`: `T_x[min] = min_{i in C_x} T_i` and `T_x[max] = max_{i in C_x} T_i`, with penalty `P_i[eff] = (T_i − T_x[min]) / (T_x[max] − T_x[min])` for `i in C_x` and `T_x[max] > T_x[min]`, else `0` (Eq. 5).
- Before the joint cap, the shortest correct trajectory incurs no efficiency deduction and the longest incurs `α` when lengths differ; incorrect trajectories, all-wrong groups, and correct subsets with no turn-count variation receive none, and the deduction is placed on the last generated token before group-relative advantages are computed.
- The reliability term is turn-local and severity-weighted: `P_{i,k}[rel] = 0` for no violation, `c` for recoverable format violation, `1` for terminal protocol violation, with `0 < c < 1` (Eq. 6); recoverable means malformed tool calls recovered by fallback parsing, terminal means missing valid final answers or failures of the forced-answer protocol including continued tool use, with higher severity taking precedence on overlap.
- Before the joint cap, recoverable and terminal violations contribute `βc` and `β` respectively; Equation 4 limits their combined deduction with the efficiency penalty only on correct trajectories while incorrect trajectories retain the full reliability deduction, tool observations are excluded from policy supervision, and the chunk states the severity weighting and correctness cap "remain to be implemented and empirically validated."
- All rollout, trajectory collection, and evaluation run through one execution harness with the same action parser, tool semantics, context policy, and termination logic, so Section 4 comparisons hold the runtime fixed and vary only the model or mechanism; the illustration uses `α = β = c = 0.5`.
---
## Efficiency penalty: correct-only adaptive SOL
**Covers:** Figure 7 through efficiency-penalty definition (Eq. 5)

![Figure 7 — Turn-level rewards along example trajectories](images/source-p11-1.png)

Verbatim caption from the chunk:

> "**Figure 7** **|** Turn-level rewards along example trajectories for the same question. (a,b) Contrast the shortest and longest correct rollouts with no protocol violations, isolating the efficiency penalty. (c) Execution recovers from a format violation, but the final answer is incorrect; no efficiency penalty is applied, and the erroneous and subsequent valid turns receive rewards of −0.25 and 0, respectively. All trajectories are schematic, with *α* = *β* = *c* = 0.5 for illustration."

Mechanism as stated in the chunk:

- "We therefore restrict the efficiency penalty to judged-correct trajectories, favoring shorter successful solutions without imposing an additional length-based penalty on unsuccessful exploration."
- Reason given verbatim: "This avoids a *fail-fast problem*: when an agent expects that it will fail, it may learn that a quick, unsupported answer is preferable to continued evidence gathering. A length penalty on failed rollouts would then train away exploration itself, rather than distinguish efficient resolution from unresolved uncertainty."
- "We use an adaptive, turn-based variant of Sample Optimal Length (SOL) from ShorterBetter (Yi et al., 2025)."
- "Length *T_i* counts assistant turns, not tokens or tool calls: parallel calls within one turn count once, while a turn without tool use still counts."
- "When the judged-correct subset C_x is nonempty," bounds are `T_x[min]` and `T_x[max]` over that subset, and the penalty is Eq. (5): `P_i[eff] = (T_i − T_x[min]) / (T_x[max] − T_x[min])` for `i in C_x, T_x[max] > T_x[min]`; `0, otherwise`.
- Contrast with SearchArt: "SearchArt uses threshold-defined utility regions over normalized turn counts (Mei et al., 2026). Such regions may require model-specific recalibration and become misaligned during training. Our adaptive reference instead recomputes both bounds from each question's sampled correct rollouts, tracking the policy's evolving successful behavior without preset length cutoffs."
- "Before the joint cap, the shortest correct trajectory incurs no efficiency deduction and the longest incurs *α* when their lengths differ. Incorrect trajectories receive no efficiency penalty; all-wrong groups and correct subsets with no turn-count variation receive none either."
- "The efficiency deduction is placed on the last generated token before group-relative advantages are computed. This is a turn-based, correct-only adaptation, rather than the original token-length penalty."

## Reliability term: severity-weighted turn-local penalty
**Covers:** Reliability Term definition (Eq. 6 and Eq. 4 cap)

- Motivation stated verbatim: "Final-answer correctness does not ensure protocol-compliant execution: fallback parsing may recover a malformed tool call and allow a correct answer."
- The chunk states: "We consider a severity weighted, turn-local penalty that distinguishes recoverable format errors from failures to complete the interaction protocol."
- For assistant turn `k` of trajectory `i`, Eq. (6):

| `P_{i,k}[rel]` | Meaning |
|---|---|
| `0` | no protocol violation |
| `c` | recoverable format violation |
| `1` | terminal protocol violation |

with `0 < c < 1`.

- "Recoverable violations are malformed tool calls recovered by fallback parsing. Terminal violations are missing valid final answers or failures of the forced-answer protocol, including continued tool use. If checks overlap, the higher severity takes precedence."
- "Before the joint cap, recoverable and terminal violations contribute *βc* and *β*, respectively. Equation 4 limits their combined deduction with the efficiency penalty only on correct trajectories; incorrect trajectories retain the full reliability deduction."
- "Tool observations are excluded from policy supervision."
- Status stated verbatim: "The proposed severity weighting and correctness cap remain to be implemented and empirically validated."

## Harness and context management
**Covers:** Section 3.3 through 3.3.3 plus Table 1 (as present in this chunk)

The chunk includes the start of Section 3.3:

> "All rollout, trajectory collection, and evaluation in MaxSail run through one execution harness. The harness fixes the agent–environment contract: the tool set and its observation formats, the budgets that bound an episode, the policy that governs what the model sees once its interaction history outgrows the context window, and an optional verification loop that decides whether a candidate answer should be returned or followed by further investigation."

Further claims present in the chunk:

- "The verification-guided workflow, VeriMax (Section 3.3.4), starts with an agentic search episode that produces a candidate and trajectory. Evidence-grounded verification checks the candidate, and trajectory auditing guides the next episode when confidence is insufficient."
- "The tool and context policies and the verification loop are configurable, allowing their effects to be measured as controlled treatments of the same checkpoint."
- "Because training-time trajectory collection and evaluation share the same action parser, tool semantics, context policy, and termination logic, the comparisons in Section 4 hold the runtime fixed and vary only the model or the mechanism under study."

### Agent loop
- "An episode begins with a system prompt that declares the available tools and the final-answer protocol, followed by the task question and, for a VeriMax refinement, the compact search state from the preceding audit."
- "The search policy then alternates between free-form reasoning and tool use: each assistant turn may issue one or more tool calls, the harness executes them and appends the observations to the history, and the next turn is generated from the extended history."
- "The episode ends when the model emits a candidate answer under the declared protocol, yielding both the answer and its evidence-bearing trajectory. Without VeriMax, this candidate is returned directly; with VeriMax, it is passed to the confidence scorer before the harness decides whether to return it or continue investigating."
- "An episode is bounded by an interaction-round cap, a visible-context token budget, and the time available under the per-sample wall-clock limit."
- "Context exhaustion first invokes the configured context policy (Section 3.3.3). When an episode can no longer continue under its budgets, the harness performs *forced finalization*: it appends a closing instruction that forbids further tool use and requests a best-effort answer from the evidence gathered so far, so a budget-bound trajectory is scored on what it found rather than counted as an automatic failure."
- "A tool call that cannot be parsed, or a byte-identical repeat of an earlier call, is rolled back: the offending turn is removed from the visible history and the model regenerates from the previous state. Rollbacks draw on a bounded attempt budget separate from the round cap, so a policy that keeps emitting invalid actions runs out of budget instead of looping indefinitely."

### Tool layer
- "The search policy uses Search and Visit to retrieve web results and evidence, and Sandbox to perform computation. All three return observations to the policy, with observation semantics held fixed across all experiments."
- Search: "returns an aggregated result page: ranked entries carrying title, URL, snippet, and publication date where available." The harness can track per-trajectory already-seen results; "When a fresh result page overlaps almost entirely with previously shown entries, the harness retrieves a deeper candidate pool for the same query and returns the highest-ranked entries that are new to the model; when that pool is itself used up, the observation states so explicitly and directs the model away from repeating the query." Both behaviors "surface as ordinary observations the policy can react to, not as silent rewrites of its requests."
- Visit: "takes a target URL together with a short statement of what the model wants from the page. The harness fetches and normalizes the page, then hands content and goal to an auxiliary extractor model, which returns the passages relevant to the goal — verbatim evidence plus a brief summary — and only this extraction enters the policy context." "If extraction fails, or the call carries no goal, the tool degrades to returning the cleaned page text, and the whole mechanism can be switched off per run to measure its contribution."
- Sandbox: "A Python execution tool backed by a sandbox pinned to the trajectory: variables and files persist across calls within one episode, and the sandbox is destroyed when the episode ends, so no state leaks between samples."
- "Across all tools, failures are policy inputs rather than events the harness papers over: an unreachable page, a rate-limited domain, and an exhausted result pool each produce a distinct observation, and deciding what to do next is left to the model."

### Context management and Table 1
- "Long-horizon search can exhaust a context window within an episode and can require further investigation after a candidate answer has been produced. The harness manages both cases without requiring the search policy to expose a dedicated compression action."
- "**Off.** In `off`, the history grows untouched. When the next request would exceed the context budget, the harness rolls back the newest tool interaction and proceeds directly to forced finalization. This is the baseline: one window of evidence, answered from what fits."

**Table 1 |** Three families of context management and verification-based scaling. Families are non-exclusive. Verbatim notes from the chunk: "Summary examples include teacher rollouts (DeepSearch-World) and a machine-learning-engineering trajectory-collection harness (Agents-A1). Verification controls inference effort and does not necessarily compress context."

| Family | Representative Systems | Mechanism |
|---|---|---|
| Summary | QUEST (Xie et al., 2026a); Step-DeepResearch (StepFun Agent-Team, 2025); DeepSearch-World (Geng et al., 2026); Agents-A1 (Bai et al., 2026); AREX (Lu et al., 2026); SearchArt (DeepResearch) (Mei et al., 2026) | Compress accumulated history into a compact research state containing useful findings, sources, unresolved issues, and next steps. Compression can be triggered by a context threshold or an explicit agent action. Subsequent reasoning uses this state, optionally together with recent interactions or retrievable external memory. |
| Discard-All | QUEST (Xie et al., 2026a); MiroThinker-1.7 (MiroMind Team et al., 2026); FORT-Searcher (Deng et al., 2026); SearchArt (DeepSearch) (Mei et al., 2026); Marco DeepResearch (Zhu et al., 2026) | Clear accumulated interaction history when a context or turn budget is exhausted, or when the trajectory becomes unproductive. Restart from the original question and system instructions without carrying a summary of the discarded trajectory. |
| Verification-Based Scaling | AREX (Lu et al., 2026); SearchArt (Mei et al., 2026); Marco DeepResearch (Zhu et al., 2026); MiroThinker-H1 (MiroMind Team et al., 2026); Apodex-1.0-H (Apodex Team, 2026a) | Check intermediate decisions, candidate answers, or complete evidence chains, and use the feedback to allocate further inference effort. Insufficient support prompts additional search, refinement, or resampling; verified evidence guides answer acceptance or selection. This control can be combined with summary or discard-all policies. |

**Covers:** chunk `04-reward-assignment-in-agentic-trajectories.md` (Figure 7 through Table 1; Sections 3.3–3.3.3 as included in this chunk)
