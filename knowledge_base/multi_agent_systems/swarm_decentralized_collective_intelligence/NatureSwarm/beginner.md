> [[index|Wiki]] | [[summary|Summary]]

# NatureSwarm: Nature-Inspired Coordination for Large-Scale LLM Multi-Agent Systems — Beginner

## What is this about?

This paper studies how many AI programs should work together on one job.
An agent is one AI program that can receive information and choose an action.
Each agent uses a large language model (LLM).
An LLM is an AI program that reads text and writes text in response.
A prompt is the text given to an LLM for one decision.
A token is a unit used to count the length of text.
One common design uses a central coordinator, one agent that reads reports from all other agents and chooses an action for each other agent.
NatureSwarm uses the opposite design: no agent chooses actions for all agents, and each agent chooses only its own next action.
The paper compared 12 designs on the same tasks, changing only who made each decision and what information each agent read.
The tests used simulations, computer-made test worlds, not real rescues or real disease events.
The three test worlds were animal group decisions, drone rescue, and disease spread.
Teams grew to as many as 1,024 agents.

## Why does it matter?

A central coordinator worked best for small teams with reliable links.
In small animal decision tests, the coordinator scored highest.
In drone rescue with eight drones, the coordinator and NatureSwarm were about equal.
The coordinator became weaker as the team grew.
With 128 drones, smaller model coordinators rescued 41.3% of victims.
NatureSwarm rescued 81.6% with two Gemini models at the same team size.
The coordinator had to read every report in one prompt.
It then had to write orders for every idle drone in one reply.
That reply often sent extra drones to a site that already had enough drones.
It also often sent a drone to another district, one separate area of the test world where its task should be finished.
Agents also waited idle while the coordinator wrote its reply.
If the base, the station connecting the coordinator to drones, failed, agents received no orders.
The paper defines span of control in plain terms here.
Span of control is the team size where a central coordinator stops doing as well as agents that decide for themselves.
The span was about 9.4 drones for Gemini 2.5 Flash-Lite.
The span was about 19.9 drones for Gemini 3.1 Flash-Lite.
A stronger model, Gemini 4 Argon, kept its lead longer.
That lead disappeared when the test world kept moving while replies were written.
Sharing all reports on one message board did not solve the problem.
A message board is a shared list that every agent can read.
Board agents often followed sites posted by other agents.
They searched less area than NatureSwarm agents.
At 256 counties, counties being local areas in the disease test, a board averted 15.5% of variant infections.
NatureSwarm averted 87.6% at the same size.

## How does it work (in plain steps)?

1. Authors chose rules for each task before the main tests.
2. They chose those rules from practice runs on test worlds.
3. Each agent kept a local record of information it had received.
4. The record listed searched areas and sites already visited.
5. The record listed victim sites seen by each agent.
6. The record listed who saw each site and when it was seen.
7. The record listed sites found empty.
8. The record listed what nearby teammates were doing.
9. Agents passed records only to nearby agents within radio range, the distance over which radios can exchange messages.
10. Each agent merged nearby records and kept the newest entry.
11. Reports from other agents stopped being offered after 10 time steps, rounds of the simulation clock.
12. An agent trusted its own sightings over reports from other agents.
13. A drone waiting alone at a trapped victim, which needs two drones, called for a second drone.
14. In disease tests, a county with a finding called its two strongest commuting partners, counties linked by travel to work.
15. Those counties pooled their evidence before choosing where to test.
16. A response threshold is a preset level at which an agent takes a task.
17. A county without a finding raised an alert, a warning action that reduces onward spread, after recent cases passed its level.
18. The level fell when alert budget remained unused and rose when alerts used the shared budget too fast.
19. A team could start with a coordinator and then leave that design permanently.
20. Agents left if nine drones waited idle, if half of a reply could not be used, or after six time steps without base contact.
21. Practice teams should measure a coordinator at sizes 8, 16, and 32 to estimate span of control.

## Where can this be used?

Small teams with reliable links can keep a central coordinator.
That design was simplest and scored best in the small tests.
Large drone teams can use NatureSwarm above the measured span.
This applies when links fail or replies take time.
Radio loss means radios reach a shorter distance than usual.
A silent base means the base stops sending and receiving reports.
County disease alerts can use local calls and budget-paced alerts.
The gains were shown only in simulations.
Real disease decisions would need human oversight and real-world validation.
Hospital transfers can use local records between nearby hospitals.
A centre is any design where one place makes all decisions.
The hospital test also showed the centre scoring worse as networks grew.
Neighbour exchange means agents pass information only to nearby agents.
Text tasks can use neighbour exchange instead of one reply for every case.
Separate groups can each use a smaller coordinator.
This works best when work stays inside known groups.
A planner tool is a program that suggests assignments from complete records.
It can help a coordinator when links are reliable.
The planner tool still failed when links were cut.
Local decisions are safer when work crosses group boundaries.
Local decisions are also safer when reports may be false.
Agents should then trust evidence they saw themselves.

## Conclusions & takeaways

No single design won in every condition.
A central coordinator is a good choice below its span of control.
Reliable links and a waiting test world help the coordinator.
Above the span, agents should choose their own actions from local records.
Local records should show where work is already finished.
Reports from other agents should fade after a short time.
Sharing every report without that record is not enough.
Agents should keep sharing local when reports may be false.
Teams spending a shared budget should pace alerts by remaining budget.
A switch can leave a slow coordinator based on observable signals.
Stronger models can move the span to a larger team size.
A stronger model does not remove waiting time or link failure.
The evidence came from simulations with listed options.
Temperature, a setting that changes how varied model replies are, was set once per design.
Each design used one prompt at that setting.
Scaling tests used three smaller models and one frontier model.
The span law was fitted after most runs had finished.
Its five registered tests had mixed results.
The safest practical advice is to measure first.
Measure the exact model and task before choosing a design.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Agent | One AI program that receives information and chooses an action. |
| Large language model (LLM) | An AI program that reads text and writes text in response. |
| Prompt | The text given to an LLM for one decision. |
| Token | A unit used to count the length of text. |
| Central coordinator | One agent that reads all reports and chooses actions for others. |
| Span of control | The team size where a coordinator stops doing as well as local choices. |
| Simulation | A computer-made test world used instead of a real event. |
| District | One separate area inside a test world. |
| Time step | One round of the simulation clock. |
| Response threshold | A preset level at which an agent takes a task. |
| Message board | A shared list of posts that every agent can read. |
| Radio range | The distance over which radios can exchange messages. |
