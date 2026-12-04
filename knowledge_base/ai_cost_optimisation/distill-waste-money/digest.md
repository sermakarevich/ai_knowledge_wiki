> [[index|Wiki]] | [[summary|Summary]]
# How Do AI Agents Waste Your Money? — Digest
## 1. [[wiki/01-introduction-cost-vs-waste|Introduction: Token Cost vs Token Waste]]
**In one sentence:** The paper argues token consumption and token waste are different quantities, and introduces a unified trace–identify–verify framework that finds 41–46% of agent reasoning removable without breaking task performance.
- Token cost (the overall bill) and token waste (tokens useless and removable in the trajectory) are distinct: a long trajectory can be necessary while a short one can still waste tokens on repetition or redundant tool calls.
- Prior work on agent economics mostly reports aggregates — token usage, latency, overall monetary cost — which show how much computation was used but not how much was necessary.
- Cutting total tokens is risky: it can remove reasoning and interaction the task needs while leaving removable content in place.
- The framework has three stages — tracing, identifying, and verifying — and connects heterogeneous benchmarks/harnesses with only a few lines of code, normalizing trajectories into a common representation.
- Identification uses an LLM-as-a-Judge (LLMaJ): it records and normalizes complete trajectories, identifies removable spans, and maps spans back to the original trajectory for token-level measurement.
- Verification is interventional: marked spans are removed, execution resumes, and changes in task outcomes and subsequent actions are measured.
- Online pruning experiments remove 41–46% of the model's reasoning while largely preserving task performance across two distinct agent benchmarks.
- System-level findings previewed here: waste varies more across tasks and agent settings than across models; reasoning and visible execution show different waste patterns; different harnesses introduce distinct inefficiency sources under the same model and task.
## 2. [[wiki/02-unified-tracking-and-judge|Unified Tracking and Waste Identification]]
**In one sentence:** The paper defines waste as removable spans across reasoning, visible responses, and tool interactions — split into directly removable strict waste versus reasonable-but-unnecessary exploratory detours — captured through a unified proxy-based tracker and verified by provider-native token recounting and by removing the waste to check that task outcomes hold.
- Waste is defined at span level across three places: model reasoning, visible responses, and tool interactions.
- The framework splits waste into directly removable strict waste versus exploratory detours that were reasonable during execution but unnecessary in hindsight.
- Identified waste is verified and quantified with token-counting tools from the original model providers, under each provider's native accounting scheme, while using one shared span-level definition across heterogeneous systems.
- Validation directly intervenes on trajectories: removing identified waste generally preserves task performance and produces limited behavioral changes.
- Online pruning while the agent runs removes 41–46% of the model's reasoning while largely preserving task performance on SWE-bench Verified and MCP-Atlas.
- Agent trajectories are normalized as a sequence of turns: each turn the harness sends context, the model returns reasoning plus visible response plus tool calls, and the provider reports token usage.
- A minimally invasive proxy (built on LiteLLM) captures every turn without rewriting harness code: the harness points its API base URL at the proxy, requests are forwarded unchanged, and a logging callback records messages, response content, tool calls, and normalized token usage (uncached input, cache-read, cache-write, output tokens).
- The waste definition follows minimalism: a trajectory should contain no more generated content than necessary to preserve the useful work for the task, and content counts as waste when it can be removed without eliminating useful work.
## 3. [[wiki/03-waste-taxonomy-four-patterns|Waste Taxonomy: Four Patterns (Strict Waste vs Detour)]]
**In one sentence:** The paper splits token waste into directly removable strict waste (Restate, Duplicate-Fetch, Padding) and hindsight-unnecessary Detours, identifies spans with an LLM-as-a-Judge, and validates removability through intervention experiments.
- **Detour** is exploratory work that looked reasonable at the time but proved unnecessary, such as pursuing a plausible approach that leads nowhere or retrieving information never used later.
- **Strict waste** comprises Restate, Duplicate-Fetch, and Padding, which can generally be removed without eliminating useful work, while detours are separated because exploration is sometimes necessary given the information available at that step.
- **Strict waste is directly avoidable** whereas detours are unnecessary only in hindsight and could potentially be reduced through better optimization.
- **LLM-as-a-Judge (LLMaJ)** marks removable spans per the four-pattern criteria, the framework deletes them and recounts tokens, and the original-minus-cleaned difference gives wasted tokens, cost, and waste ratio.
- **Reconstructed token counts** closely match provider-reported output-token usage apart from small provider-specific formatting differences, supporting cost estimates under each provider's native accounting.
- **Removing strict waste generally preserves task performance** (e.g. SWE-bench Verified solved stays 81.7% / 86.0% / 91.3% at 25% / 50% / 75% interventions), except the first-turn MCP-Atlas intervention where solved drops from 75.3% to 65.6%.
- **Removing marked waste barely shifts the next action** (3.0% changed turns on SWE-bench Verified, 10.5% on MCP-Atlas) versus removing all prior reasoning (25.0% and 37.9%), and online Restate+Padding pruning deletes ~41–46% of reasoning while holding solved rates roughly flat.
## 4. [[wiki/04-validation-by-intervention|Validation by Intervention]]
**In one sentence:** Pruning LLM-as-a-Judge-identified waste spans harms task success far less than removing reasoning entirely, validating the waste definition, and the framework then finds ~18% of output tokens are waste with detours dominating and no waste-vs-success trade-off.
- Pruning LLMaJ-identified waste has much less impact on task success than removing reasoning entirely, holding across SWE-bench Verified and MCP-Atlas.
- Intervention experiments support the minimalism-based definition of token waste and LLMaJ's ability to find removable content with limited impact on behavior and performance.
- Across collected trajectories, roughly 18% of output tokens are identified as waste.
- For more than 45% of tasks, one agent's wasted output alone exceeds the entire output of another agent that successfully solves the same task.
- Failed trajectories generally have higher waste ratios in visible responses and tool calls than successful ones, except Kimi-K3 reasoning where successful trajectories have higher waste — so waste is not simply a consequence of failure.
- No clear trade-off emerges between waste ratio and success rate: in several benchmarks models with less waste still achieve higher success rates.
- Detours generally dominate waste across almost all models, attributed to trying several paths in unfamiliar tools/environments.
- Waste varies much more across benchmarks than across models, with MCP-Atlas generally exhibiting the highest waste.
## 5. [[wiki/05-waste-across-models-and-tasks|Waste Across Models and Tasks — Figure 6 and Longer-Run Dynamics]]
**In one sentence:** Waste varies more across benchmarks than across models, longer contexts or longer runs do not consistently mean more waste, and extra reasoning tokens do not simply become waste.
- Figure 6 comparison finds waste ratios vary much more across benchmarks than across models, so waste depends more on task, tools and environment than on choice of LLM.
- MCP-Atlas shows higher waste because its tasks are open-ended with many unfamiliar tools and environments, forcing agents to first determine which tools and sources are needed, causing more frequent detours.
- Longer contexts do not necessarily lead to more waste: across benchmarks larger-context trajectories can waste more, less, or roughly the same share, so the relationship depends strongly on the task.
- Detours and repeated fetches themselves inflate context by adding content, so a larger context is often a consequence of waste and should not be read as its cause.
- Measured by number of turns (Figure 8), there is no consistent pattern in how waste changes over a trajectory — waste ratio can either decrease or increase as the run evolves.
- Kimi-K3 tested on the same tasks at four reasoning efforts (None, Low, High, Max) confirms more reasoning does not always raise success rate; it was chosen because it is the only evaluated model exposing complete reasoning traces.
- At Max effort the model generates 6.6× more reasoning tokens per trajectory than at Low, but on average 66% of this reasoning is still judged non-wasteful, with no consistent monotonic trend between effort and overall waste ratio (Figure 10).
- The wasted share of reasoning is highest early in the trajectory and lower toward the end across most benchmarks and effort levels (Figure 11), so simply cutting reasoning short may not reduce waste best.
## 6. [[wiki/06-trajectory-length-and-waste-dynamics|Reasoning Effort: Waste Divergence, Composition, and When Extra Reasoning Pays Off]]
**In one sentence:** Raising reasoning effort makes chain-of-thought longer and more wasteful while responses and tool calls show no consistent waste trend, shifts waste composition toward restated content, and stops paying off at Max, where extra tokens mostly go to unchanged outcomes.
- Chain-of-thought token usage grows with reasoning effort while its waste ratio also rises, but responses and tool calls show no consistent waste-ratio direction — "two streams diverge."
- Overall waste shows no consistent trend with effort because it combines two sources (reasoning vs. responses/tool calls) that respond differently and contribute differently across tasks.
- Higher effort is linked to fewer detours but more restated content in chain of thought; waste in responses and tool calls shows no consistent pattern across tasks.
- None to Low slightly improves performance while using 1.48 million fewer tokens.
- Low to High uses 0.99 million more tokens and raises success rate from 69.7% to 78.4%.
- High to Max uses another 0.80 million tokens with no measurable performance improvement.
- From High to Max, 81% of additional tokens go to tasks with unchanged outcomes and only 12% to failures Max fixes; among tasks solved by both, Max costs 1.62 times as much while waste ratio moves only from 23.7% to 24.9%.
## 7. [[wiki/07-harness-design-and-setup|An Agent Harness Is the Software]]
**In one sentence:** With the same model (Kimi-K3) and reasoning effort, swapping the harness markedly changes token usage, action patterns, and workflow structure, but less waste does not consistently mean better performance, and some waste comes from harness bugs while other waste comes from the model and task.
- An agent harness is the software layer that orchestrates an LLM to use tools, interact with the environment, and manage the agent's execution loop; prior sections used each benchmark's native harness.
- Controlled setup in the chunk: Kimi-K3 at the same reasoning effort across five harnesses on MCP-Atlas and SWE-bench Verified.
- Changing only the harness markedly alters token usage, action patterns, and workflow structure, but waste differences are not consistently related to broad harness properties such as tool count or supported action space.
- Direct harness-caused waste: several harnesses launch SWE-bench Verified tasks in the wrong Python environment, causing import errors and repeated retries across many trajectories.
- Model/task-caused waste persisting across harnesses: Kimi-K3 tends to write out what it thinks is the project's original fix from memory and later abandons it, at nearly the same rate in every harness.
- Less waste does not consistently mean better performance: some harnesses produce noticeably less waste while achieving similar task performance to more wasteful ones (Figure 15).
- Same model and effort can produce more than four times as much reasoning in one harness as in another, and the harness changes both how much the agent writes and what it spends turns doing (Figures 16–17).
- Visible-action shares shift with harness: RECOVER share differs by about 20 percentage points across harnesses on SWE-bench Verified, RETRIEVE share by more than 10 points on MCP-Atlas; Kimi Code CLI produces the highest RECOVER share on SWE-bench (chunk cuts off mid-sentence after this claim).
## 8. [[wiki/08-harness-comparison-results|Harness comparison results]]
**In one sentence:** Different harnesses waste tokens in different ways — Hermes mostly via detours and Mini-SWE mostly via strict waste — with much avoidable waste traced to harness-environment connection bugs, while detailed action mix is task-dependent and repetition/runaway behavior is more stable across tasks.
- Detailed action mix (Figure 17) is highly task-dependent, whereas broader properties such as repetition and runaway behavior appear more stable across tasks.
- On MCP-Atlas, roughly 10% of OpenHands trajectories account for 73% of all OpenHands turns, while on SWE-bench Verified long trajectories account for about 40% of its turns.
- On SWE-bench Verified, Hermes has the highest overall waste ratio but much of it comes from detours, while Mini-SWE has a lower overall waste ratio but one of the highest strict-waste ratios.
- OpenCode, Kimi Code CLI, and OpenClaw launch the shell in the incorrect Python environment on SWE-bench Verified, causing import failures and repeated retries across many trajectories.
- Kimi Code CLI exposes a timeout value that its own runtime rejects (schema allows up to 86400 s, runtime refuses >300 s), forcing the model to repeat the call with a shorter timeout.
- Harnesses that expose more tools are not necessarily more wasteful: OpenClaw exposes many more tools than the other harnesses yet exhibits only moderate waste.
- A recurring Kimi-K3 detour of writing out what it believes to be the project's original fix and later abandoning it appears at nearly the same rate across harnesses on SWE-bench Verified but is almost absent on MCP-Atlas, so it is a model-task effect rather than a harness effect.
## 9. [[wiki/09-reasoning-effort-performance-tradeoff|Network-Disabled Runs, Related Work and Conclusion]]
**In one sentence:** Removing network access makes agents produce much more output that the waste judge rates as locally reasonable, and the paper places its removable-waste framework against prior work on cost, redundancy, reasoning and harnesses before concluding that about 18% of output tokens are removable waste.
- When network access is removed on SWE-bench Verified, agents keep retrying installations or probing alternative ways to reach unavailable resources, producing substantially more output with lower measured waste ratios.
- The lower waste ratio happens because the waste judge sees many retries as locally reasonable rather than removable, even though continuing once a required capability is unavailable is unlikely to improve the outcome.
- The paper draws a harness-design principle from this: detect environmental constraints, communicate them clearly to the model, and terminate execution when further progress is unlikely or impossible.
- Prior work on agent cost measures aggregate consumption (token consumption, monetary cost, latency, interaction steps, resource budgets), while this framework asks how much computation is unnecessary and removable — a long trajectory can contain little waste and a shorter one substantial redundancy.
- Prior redundancy work acts at the level of complete steps, inter-agent communication or tool sequences, while this work identifies removable spans within reasoning, visible responses and tool interactions and splits directly avoidable waste from exploratory detours.
- Prior reasoning-efficiency work shows longer reasoning is not always better (diminishing returns, overthinking, length as a poor proxy for meaningful reasoning); this work separates reasoning length from reasoning waste, since reasoning can stop improving outcomes without becoming entirely removable.
- Across collected trajectories roughly 18% of output tokens are waste, for more than 45% of tasks one agent's wasted output alone exceeds another successful agent's entire output on the same task, and online pruning removing 41-46% of reasoning still largely preserves performance on SWE-bench Verified and MCP-Atlas.
## 10. [[wiki/10-limitations-and-related-work|Limitations and Related Work]]
**In one sentence:** The study's token-waste findings are limited by an ambiguous removable-content metric, reasoning analysis restricted to Kimi-K3 with observable traces, and a finite set of models, benchmarks, and fast-changing harnesses that may not generalize.
- Token waste is defined as content that can be removed without eliminating useful work, measured systematically with an LLM-as-a-Judge plus intervention-based validation.
- Ambiguous cases remain, especially detours that are unnecessary in hindsight but were reasonable when attempted.
- The metric focuses on removable content and can miss other trajectory-level inefficiency, such as repeatedly pursuing locally reasonable actions after environmental constraints made the task effectively infeasible.
- Complete reasoning traces are not exposed by all providers, so the controlled reasoning-effort analysis focuses on Kimi-K3, whose full reasoning channel is observable.
- For models exposing only summaries or no reasoning text, waste is measured only on observable trajectory content, so conclusions about internal reasoning may not generalize to all models.
- Experiments cover a finite set of frontier models, benchmarks, and agent harnesses across task domains and execution systems, but not the full diversity of architectures, tools, environments, or interaction patterns.
- Harness implementations evolve rapidly, so specific implementation-level waste patterns found in the study may change over time.
## 11. [[wiki/11-reasoning-effort-behavior-effects|How Increasing Reasoning Effort Changes Agent Behavior]]
**In one sentence:** More reasoning effort changes not just how much an agent thinks but the shape and content of its trajectory — either deeper reasoning between the same actions or longer trajectories with more actions, distributed across different action types in a task-dependent way.
- On τ2-bench, the number of turns remains nearly unchanged as reasoning effort increases, while output tokens grow, so extra compute goes to more reasoning within roughly the same action sequence.
- On SWE-bench Verified, the average number of turns increases with reasoning effort, producing longer trajectories.
- The paper states two distinct uses of a larger reasoning budget: the agent can reason more deeply between roughly the same actions, or it can take more actions and extend the trajectory.
- Behavior is classified per turn into eight action categories for both reasoning and visible execution: Frame, Plan, Retrieve, Interpret, Derive, Mutate, Verify, and Recover.
- As reasoning effort increases, the agent spends less reasoning on "Derive" (reaching a conclusion from information already available) but more on environment interaction such as Retrieve, Interpret, Verify, and Recover.
- Switching reasoning from None to Low drops the visible ratio of Interpret consistently across all five task sets, suggesting the reasoning channel becomes an important place where agents interpret tool results.
- The distribution of extra reasoning is task-dependent: the largest increase is in Verify on SWE-bench Verified, in Retrieve on the τ2-bench task sets, and in Interpret on MCP Atlas and Claw-Eval, while Derive either falls or stays nearly unchanged across all five task sets.
## 12. [[wiki/12-reasoning-effort-wastefulness-and-takeaways|Reasoning Effort, Wastefulness and Takeaways]]
**In one sentence:** Higher reasoning effort makes internal chain-of-thought more wasteful within the same action categories while making visible responses and tool calls cleaner, so overall waste does not move monotonically and token efficiency needs separate controls for reasoning versus visible execution.
- The relative mix of visible actions changes comparatively little with reasoning effort, whereas the waste within those same actions can still change largely.
- Within reasoning (chain-of-thought) tokens, waste ratio generally increases within the same action categories as reasoning effort increases.
- Within visible responses and tool calls, the same actions generally become cleaner and less wasteful as reasoning effort increases.
- Because reasoning gets more wasteful while visible execution gets cleaner, overall waste does not move monotonically with reasoning effort.
- The paper concludes "use fewer tokens" is too coarse as an optimization objective and suggests separate token-efficiency controls for reasoning and visible execution, potentially adapted to different workflow stages.
- More reasoning changes more than token count: it changes what the agent does, how the workflow is structured, and where waste appears within that workflow.
- Figure 24 compares low effort / high effort / max effort across tau2-airline, tau2-retail, mcp_atlas, claw_eval, and swe_verified, split by action categories (frame, plan, retrieve, interpret, derive, mutate, verify, recover) for chain-of-thought versus replies and tool calls.
## The argument in five moves
1. Cost is not waste: the paper separates the total bill from removable tokens and builds a trace–identify–verify framework with a proxy tracker and LLM-as-a-Judge to find waste at span level.
2. Waste has a taxonomy and a removability test: strict waste (Restate, Duplicate-Fetch, Padding) versus hindsight Detours, validated by deleting marked spans and by online pruning 41–46% of reasoning with little performance loss.
3. Waste is prevalent but reducible: ~18% of output tokens are waste with detours dominating, yet less waste does not mean lower success, and one agent's waste often exceeds another successful agent's whole output on the same task.
4. Waste depends on task and execution, not just model or length: benchmarks differ more than models, longer contexts or runs do not consistently waste more, and more reasoning effort lengthens thought without monotonically raising overall waste because reasoning and visible execution diverge.
5. Harness and reasoning controls are the levers, with limits: harnesses reshape volume, actions, and waste sources (environment bugs versus model-task detours), network loss exposes non-removable futile work, and the metric remains bounded by judge ambiguity, Kimi-K3-only full traces, and fast-changing harnesses — so optimize reasoning and visible execution separately rather than just using fewer tokens.
