[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Background and Setting
**In one sentence:** s3 trains N copies of one shared policy with the same team reward and free messaging so organization emerges from learning rather than hand-designed roles, using an asynchronous harness where agents act on their own task copies and coordinate only through messages.
## Key points
- A team is N copies of one model with no leader, no role, and no turn order; all agents work at the same time, each on its own copy of the task.
- Agents coordinate only through what they tell each other: an agent can message any teammate or all of them whenever it chooses, and reads messages others sent it.
- Training uses group-relative reinforcement learning on the shared policy: independent team attempts are sampled per problem, team rewards are normalized, and every token an agent generates gets its team's advantage, so task actions and communication are trained together.
- Each agent has a limit of L generated tokens in total, counting reasoning, tool calls, and messages; the whole team receives one reward.
- The benchmark is best-of-N from solo policies with matched rollout budgets and per-agent token allowances, because best-of-N improves with N and a swarm can look better simply by running more agents without cooperating.
- Contributions claimed in the chunk are: first demonstration that cooperative MARL trains asynchronous LM swarms whose emergent coordination beats best-of-N without prescribed roles; careful matched-budget ablations; generalization to more agents at inference; and an account of how shared vs individual rewards shape organization.
- Related-work positioning: prompted systems use designer-specified roles/workflows, workflow-search methods keep weights fixed, multi-agent RL uses debate/assigned roles/synchronous interaction, and Avalon-M1 builds in a CEO and does not establish a coordination gain over best-of-N with matched budget.
---
## Motivation: learned organization over designed harnesses
**Covers:** chunk pp. 1–2 (motivation/contributions framing)

- Fixed or prompted harnesses can miss the specializations a task calls for, likened to centrally planned economies missing what the people doing the work knew.
- The chunk invokes the bitter lesson of AI: learned behavior repeatedly overtakes hand-designed behavior, e.g. reasoning models improved most by learning to reason through RL on checkable outcomes rather than following human-written strategies.
- Claim: the same holds for multi-agent organization, so organization should emerge from training rather than imposed ideas of how agents should interact.
- If a central coordinator is best, the team should learn to create one; if a task rewards specialization, agents should learn to divide the work.
- Because each agent works on its own copy of the task, agents can coordinate only through what they tell each other, so learning to organize means learning what to share, with whom, and when sharing is not worth its cost.

> "Rather than imposing our own ideas of how agents should interact, we let the organization emerge from training."

## Related work positioning
**Covers:** Section 2 (related work)

- Prompted multi-agent systems benefit from specialized roles, discussion, and coordinated workflows, but interaction patterns are specified by designers.
- More recent work searches over or evolves agent workflows and harnesses while keeping model weights fixed.
- Multi-agent RL has trained collaboration within debate, assigned roles, or synchronous interactions.
- Closest setting: Avalon-M1 jointly trains agents with a collective reward but builds in a CEO that hires specialists and organizes work; it does not establish a coordination gain over best-of-N sampling from a solo policy trained with matched budget.
- Claim: to the authors' knowledge, this is the first demonstration of this gain in asynchronous swarms without prescribed roles or communication structures.

## Setting and asynchronous harness
**Covers:** Section 3.1 (setting and harness)

- A problem x is attempted by a team of N agents; all agents share one policy πθ, but each agent i has its own history, private observations, and copy of the task tools.
- Communication tools: `message(to, text)` sends text to one teammate or all; `read_messages()` returns unread messages; agents choose whether to read what teammates wrote.
- No limit on number of tool calls or messages within the token allowance, and no separate reward or penalty for messaging.
- Teammates are addressed by public names sampled without replacement from agent_1 to agent_64 per episode, shown in shuffled order, so agents cannot learn conventions tied to a particular teammate name.
- Async execution: each agent generates text, calls tools, and resumes when its own tool result returns, so one agent can keep exploring or share a discovery while another waits on a tool instead of the swarm moving at the pace of its slowest member.
- Message delivery: when a message arrives, the harness inserts a notification into the recipient's history as a tool output listing unread counts by sender; if the recipient is generating text, insertion happens after the current inference request finishes, while an idle recipient is woken immediately; `read_messages()` supplies contents.
- An agent that ends a response without a tool call becomes idle and spends no tokens until another message arrives.
- Infrastructure scaling constraint: as the swarm grows, agents compete for the same inference server with fixed concurrent-sequence slots, a token budget per batch, and limited KV-cache memory; long generations occupy sequence slots while long histories consume KV-cache, so a few monopolizing agents make teammates wait and one agent may finish most of its allowance first.

## Controls and baselines (Table 1)
**Covers:** Table 1 (controls and baselines)

| Condition | Description |
|---|---|
| Solo (SFT+RL) | Train a single agent with individual reward; evaluate independent copies as best-of-N |
| s3 − communication | Team reward with messaging tools disabled |
| s3 : individual reward | Messaging enabled; each agent is rewarded for its own success |
| s3 : online SFT | Train on successful communicating teams sampled from the current policy |
| SFT only / initial | Fine-tuned checkpoint or base model, without RL |
| s3 − SFT | Team reward and messaging, trained from the base model |
| Solo RL (no SFT) | Single-agent RL from the base model, evaluated as best-of-N |

- Table notes in chunk: swarm controls are ablations of s3; individual-reward swarms still communicate and learn together, whereas solo agents train independently; SFT denotes supervised fine-tuning; the SFT ablation applies to decentralized exploration while information aggregation starts from the base model.
- Team learners train with four agents and solo learners with one; within each task, matched learners use the same problems, number of agent trajectories per update, per-agent token allowance, and optimizer; rewards include the token cost in Equation 1.
