> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Appendix Methods Continued: Algorithm, Controls, and Design Choices

**In one sentence:** This chunk gives the related-work contrast (frozen-model teams, fixed-structure search, and centralized controllers vs s3's shared-weight decentralized RL), states Algorithm 1 for team-relative RL, defines the Appendix C controls (individual reward, solo learner, no-communication, online SFT), and states the Appendix D–E design choices and why coordination gets harder with team size.

## Key points

- s3's credit rule is team-relative: independent team episodes on the same problem form the baseline instead of estimating each agent's contribution, and all agents communicate in natural language through tools under a shared reward.
- Unlike designed multi-agent systems (fixed debate rounds, roles, layers, or orchestrator-spawned subagents) and structure-search methods (prompts, edges, topologies, workflows, code, supernets), s3 trains how agents behave inside one structure with shared weights.
- Unlike prior multi-agent RL for LLMs (debate, generator/verifier/refiner, meta-thinking, simulated-human collaboration, zero-sum self-play, MAGRPO's per-turn synchronous groups), s3 agents share weights, act asynchronously, choose when and to whom to speak, and are compared as whole episodes.
- Algorithm 1 samples N distinct names from agent_1..agent_64, runs teams asynchronously until success/idle/finished or allowances spent, assigns one normalized advantage Ag to every generated token of every team member with received context masked, averages token losses within each team then over teams, and allows rollouts to lag by up to four updates.
- Controls isolate the signal: individual reward (si in {0,1} with GN = 32 normalization), a solo learner with matched budget (16 problems, 512 trajectories, same per-agent allowance), a no-communication team ablation, and online SFT on successful teams with no advantage, importance ratio, trust region, or KL term.
- The team objective uses one normalization per team, equal weight per team, the same credit for every action (messages, reads, moves, private reasoning), and trains only self-sampled tokens with received tool results, notifications, and teammate messages masked.
- Coordination difficulty grows with N: N(N−1) message deliveries, inboxes with 2^N−1 states, fixed per-agent allowance with growing contexts, and noisier shared-reward signal as one agent's share shrinks; none of these affect independent search.

---

## Related-work positioning vs s3

**Covers:** chunk pp. 10–11, related-work tail before Appendix C

- Ad hoc teamwork / generalization: "training across many environments yields cooperative norms that transfer to new partners and problems" is the analogue; s3 asks the analogous question across team sizes.
- Designed multi-agent systems fix interaction (debate rounds, software-company/conversation roles, sample-aggregation layers, orchestrator spawning/merging); Park et al. agents "claim distinct approaches and share reproducible findings at test time"; all use frozen models.
- Parallel reasoning without training: shared-cache attention to partial outputs, token-level thread interleaving, and independent sampling with voting/verification improving with sample count.
- Searching over structures keeps weights fixed and learns which designed structure to use (agent-graph prompts/edges, graph-network topologies, tree-searched workflows, code-written designs, supernet-sampled architectures), "not how agents should behave inside one."
- Self-improvement via prompts/harnesses (reflection, prompt evolution, self-modifying agents); quoted mechanism: "Putting collaborative skill in the weights instead leaves the context for the task itself, which matters because performance degrades as context grows."
- Training a central controller only: RL orchestrator choosing next agent or dispatching fixed subagents, planner inside a fixed pipeline, or one model forking/joining its own threads; "The organization is still centralized by design."
- Training team weights: Lee et al. alternate workflow search with SFT on model-judged successful trajectories; Subramaniam et al. fine-tune separate copies on debate outputs; s3's information-aggregation control instead "uses verified success as its online fine-tuning signal, with matched collection and update opportunities (Section 5)."
- MAGRPO contrast: "MAGRPO also shares a group-relative advantage across cooperating agents, but agents act in synchronous turns, each has its own parameters, and the group is formed per turn from joint actions."
- s3 contrast (verbatim): "Our agents share weights, act asynchronously, decide for themselves when and to whom to speak, and are compared as whole episodes, so one policy can be deployed at team sizes it never saw."

## Avalon-M1 concurrent-work contrast

**Covers:** chunk p. 11, Avalon-M1 paragraph

- Avalon-M1 trains a 120B mixture-of-experts model (12B active) with one collective advantage; a CEO agent designs the organization and hires up to eight specialists with roles it writes, and can hire and fire them; s3 imposes "no structure at all, during training or deployment."
- Framing contrast: "Avalon studies how to run an organization; we study how organization emerges from identical agents."
- Information access: Avalon agents exchange messages and shared files and can read any teammate's full trace; s3 agents "share information only through messages they choose to send."
- Objective: Avalon sums rewards over all agent trajectories and penalizes hiring fewer agents than budget; s3 uses "the team's best outcome and weight teams equally, so the objective does not favor more agents unless they contribute."
- Training/eval contrast: Avalon starts RL from a model fine-tuned on GLM-5.2 traces without separating fine-tuning vs RL contributions; notes no same-environment single-agent model and that "at matched tokens a single agent with extended thinking recovers about three fifths of its gain"; s3 compares "against a solo learner trained with the same RL budget and report fine-tuning-only, RL-only, and ablated controls," trains at fixed team size and tests other sizes, and works "with small open models."

## Algorithm 1 — s3 team-relative RL for decentralized LLM teams

**Covers:** chunk pp. 11–12, Algorithm 1 box and Appendix C header

| Step | Statement in chunk |
|---|---|
| Inputs | Policy πθ; problems D; team size N; attempts per problem G; problems per update M; allowance L; cost λ |
| Per update / problem / attempt | For each update, for each of M problems x ∼ D (episodes run concurrently, subject to in-flight limit), for g = 1…G |
| Team setup | Sample N distinct names from agent_1..agent_64; shuffle each agent's partner list; open fresh message board; give each agent its observation and tools |
| Run | Run agents asynchronously until success, all agents idle or finished, or allowances spent; compute Rg (Equation 1) |
| Advantage | Ag ← (Rg − R̄)/(σR + ϵ) (Equation 2) |
| Assignment | Assign Ag to every generated token of every member of team g; mask all received context |
| Update | Average token losses within each team, then over teams (Equation 3); update θ; send weights to inference server; rollouts may lag by up to four updates |

Appendix C collection rules:

- All G attempts at a problem share a dispatch policy version; every member of a team receives the same reward.
- Complete groups form the M·G teams collected for an update; groups with infrastructure failures are discarded and recollected rather than scored as zero.
- Epsilon: "We use ϵ = 10−8."
- "Groups in which all teams receive the same reward have zero advantage; they still count toward the collection budget."

## Controls — individual reward, solo learner, no-communication, online SFT

**Covers:** chunk pp. 11–12, Appendix C controls

- s3 individual-reward control: "Each agent's reward is its own outcome: si ∈ {0, 1} times the same token-cost factor" (sentence truncated in chunk).
- Equation 1 note: in information aggregation, si is whether agent i's own final list is correct; in decentralized exploration, whether agent i reached the exit itself; because the episode ends when anyone exits, at most one agent per team is rewarded; advantages normalized over all GN = 32 agents attempting the problem; collection, team batching, and equal team weighting unchanged, "so only the credit signal differs."
- Solo learner: one agent per episode, no messaging tools, same per-agent allowance as a team member; per problem GN = 32 episodes with advantages normalized over them; loss averages tokens within each episode, then over episodes; per update "it therefore sees the same 16 problems, 512 agent trajectories, and per-agent token allowance as the team learner (Table 5)."
- s3 − communication: "The team learner with messaging tools and messaging text removed from the prompt. Agents still form a team, receive the team reward, and share one advantage."
- s3 online SFT: information-aggregation control training on generated tokens of successful teams sampled from current policy, with loss LSFT (Equation 9): average over batch B of success indicator times per-team mean log πθ(at | ct).
- Online SFT properties: "related to REINFORCE with a binary success weight and no baseline"; failed teams have zero loss weight and count toward collection budget; "uses no group-relative advantage, importance ratio, trust region, or KL term"; nothing replayed or refilled; an update with no successful team skips the optimizer step but still counts toward the collection budget.

## Design choices in the team objective (Appendix D)

**Covers:** chunk p. 12, Appendix D

- One normalization per team: treating members as independent samples "would count one outcome N times and compare teammates with each other, although they share the same reward."
- Equal weight per team: loss averages tokens within a team then averages teams, "so teams that generate more tokens, because they talk more or think longer, do not dominate the update."
- Same credit for every action: "Messages, reads, moves, and private reasoning all receive the team's advantage"; no per-agent contribution estimates via difference rewards or counterfactual baselines; verbatim: "Comparing independent teams on the same problem serves as the baseline instead."
- Training targets: only tokens an agent sampled are trained; tool results, notifications, and received teammate messages are masked from the loss, "so an agent is never trained to reproduce what another agent wrote"; exact sampled tokens and sampling log probabilities kept across tool calls and interruptions, "so the importance ratio in Equation 3 compares the trained policy with the exact distribution that produced each token."

## Why coordination becomes harder with team size (Appendix E)

**Covers:** chunk p. 12, Appendix E

- Beyond Equation 4's independent-transfers treatment, three effects grow with N.
- Each agent receives N − 1 messages; all-agent broadcasts produce N(N−1) deliveries, so contexts grow while each agent's allowance is fixed.
- An agent's inbox can be in 2^N−1 states depending on which teammates reported, so policy must apply an N-dependent rule "such as waiting until it has heard from N − 1 distinct senders, rather than memorize what to do in each state."
- With shared reward, one agent's actions are a smaller share of the outcome as N grows, "so its training signal becomes noisier."
- "None of these affect independent search, where each agent's behavior can ignore team size."

## Harness tools header (Appendix F, truncated in chunk)

**Covers:** chunk p. 12, Appendix F opening

- Chunk ends at the opening of Appendix F ("Harness: tools, asynchrony, and episode phases") with only the Table 2 header present: "Tools available to each agent. Descriptions are shown to the model as tool schemas" plus the "Tool / Description given to the model" column headers; no tool rows are present in this chunk, so no tool claims are recorded here.

**Covers:** pp. 10–12 region of the paper as captured in chunk 10-10-s3-simple-scaling (related-work tail, Algorithm 1, Appendix C–E, Appendix F header only; Table 2 body not present).
