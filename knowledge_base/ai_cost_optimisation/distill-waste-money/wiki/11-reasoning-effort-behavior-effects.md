[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# How Increasing Reasoning Effort Changes Agent Behavior
**In one sentence:** More reasoning effort changes not just how much an agent thinks but the shape and content of its trajectory — either deeper reasoning between the same actions or longer trajectories with more actions, distributed across different action types in a task-dependent way.
## Key points
- On τ2-bench, the number of turns remains nearly unchanged as reasoning effort increases, while output tokens grow, so extra compute goes to more reasoning within roughly the same action sequence.
- On SWE-bench Verified, the average number of turns increases with reasoning effort, producing longer trajectories.
- The paper states two distinct uses of a larger reasoning budget: the agent can reason more deeply between roughly the same actions, or it can take more actions and extend the trajectory.
- Behavior is classified per turn into eight action categories for both reasoning and visible execution: Frame, Plan, Retrieve, Interpret, Derive, Mutate, Verify, and Recover.
- As reasoning effort increases, the agent spends less reasoning on "Derive" (reaching a conclusion from information already available) but more on environment interaction such as Retrieve, Interpret, Verify, and Recover.
- Switching reasoning from None to Low drops the visible ratio of Interpret consistently across all five task sets, suggesting the reasoning channel becomes an important place where agents interpret tool results.
- The distribution of extra reasoning is task-dependent: the largest increase is in Verify on SWE-bench Verified, in Retrieve on the τ2-bench task sets, and in Interpret on MCP Atlas and Claw-Eval, while Derive either falls or stays nearly unchanged across all five task sets.
---
## How reasoning effort changes trajectory shape
**Covers:** how increasing reasoning effort changes agent behavior and waste composition.

> "Increasing reasoning effort can change the shape of an agent trajectory in different ways."

- τ2-bench: turns nearly unchanged as reasoning effort increases, output tokens grow; additional computation primarily comes from more reasoning within roughly the same sequence of actions.
- SWE-bench Verified: average number of turns increases with reasoning effort, resulting in longer trajectories.
- Figure 22 shows average number of turns (top) and output tokens (bottom) per trajectory across reasoning-effort settings (none / low / high / max) for five task sets: tau2-airline, tau2-retail, mcp_atlas, claw_eval, swe_verified.
- Interpretation given verbatim:

> "These results reveal two distinct ways in which an agent uses a larger reasoning budget. The agent can reason more deeply between roughly the same actions, or it can take more actions and extend the trajectory."

> "This distinction is important because an increase in reasoning tokens does not necessarily mean that the model is simply thinking longer about the same steps. Higher reasoning effort can instead change the structure of the execution itself, potentially creating new places for both useful work and waste to occur."

## How reasoning effort changes the agent's actions (A.2)
**Covers:** A.2 How Does Reasoning Effort Change the Agent's Actions?

> "Changes in trajectory length tell us how an agent uses additional computation, but not what that computation is used for."

Method: separately classify the model's reasoning and its visible execution for each turn into eight action categories:

| Category | Definition in chunk |
|---|---|
| Frame | Understand what the task is and what constraints apply, such as policy, permission or format requirements. |
| Plan | Deciding the overall approach or sequence of steps for the task. Choosing only the next action does not count as planning. |
| Retrieve | Looking up or reading information from the environment without changing anything. |
| Interpret | Making sense of information returned by a tool before deciding what to do next. |
| Derive | Reaching a conclusion from information already available, such as through arithmetic, counting or inference, without looking anything up. |
| Mutate | Creating the deliverable itself, such as writing code, making an edit, or composing the final response. Drafting the content counts even before it is applied or sent. |
| Verify | Checking whether a result matches expectations, before any problem has been identified. Running a test is a verify. Responding to a failed test is Recover. |
| Recover | Responding when something has gone wrong, such as diagnosing the failure, backing out of an approach or switching to a different one. |

Findings from Figure 23 (distribution of action categories in chain-of-thought, top, and visible responses and tool calls, bottom, across reasoning-effort settings):

- "Figure 23 demonstrates that increasing reasoning effort changes what the agent uses the additional reasoning for. For instance, as reasoning effort increases, the agent can spend less reasoning on "Derive" (i.e., reaching a conclusion from the information already available) but more on interacting with the environment (e.g., Retrieve, Interpret, Verify, Recover)."
- None-to-Low shift: "a large change in the agent's visible actions between None and Low. When reasoning is switched from None to Low, the visible ratio of Interpret drops consistently across all five task sets. With reasoning disabled, Interpret reaches its highest ratio in the visible actions. In contrast, once reasoning is enabled, much less interpretation remains in the visible stream."
- Interpretation: "This suggests that the reasoning channel becomes an important place where agents interpret tool results."
- Higher effort does not simply increase reasoning within a single action; the extra budget is distributed across categories and is highly task-dependent: "on SWE-bench Verified the largest increase is in Verify, on the τ2-bench task sets it is Retrieve, and on MCP Atlas and Claw-Eval it is Interpret. One outlier is Derive, whose ratio either falls or stays nearly unchanged across all five task sets."
- The chunk ends with the next heading "A.3 Does the Action Become More Wasteful?" with no body in this chunk.
