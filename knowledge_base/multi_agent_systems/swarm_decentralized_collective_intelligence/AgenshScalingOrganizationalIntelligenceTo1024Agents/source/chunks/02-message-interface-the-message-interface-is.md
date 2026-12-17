# **Message** **interface.** The message interface is

**Message** **interface.** The message interface is intended to let workers coordinate their ongoing
work through communication, address ownership overlaps, and resolve dependency conflicts. In the
Agensh message interface, a shared task channel carries team announcements, while direct messages
support urgent one-to-one messages. Lower-priority shared-task-channel messages are delivered at
the beginning of each loop iteration, while higher-priority direct messages are delivered at the end of
each infrastructure tool call. The message interface also retains the conversation history and delivers
messages asynchronously. These functions allow workers to resolve overlapping claims, negotiate
dependencies, and request assistance in a timely manner while their peers continue to work.

**Shared** **context.** The shared context is intended to retain findings that workers can reuse and
claims of work across the organization. The idea is adopted from DeLM [14]. In Agensh, workers
publish concise, typed shared context entries: `OBSERVED` behavior, confirmed `FACT` s, unsuccessful
approaches recorded as `FAIL`, active `CLAIM` s, and `PATCH_SUMMARY` entries describing completed

4

**Agensh:** **Scaling Organizational Intelligence to 1,024 Agents**

Figure 5: Scaling from 1 to 128 agents on the five hardest ProgramBench tasks [1, 17, 18, 19, 20]
under 6h budget. Mean final test-pass rate rises from 19.31% for 1 agent to 28.78% for 128 agents.

changes. The service retains an append-only database with recent memory. To support longer task
horizons, we introduce a context grep tool that lets workers search the full recorded history beyond
recent memory. New entries on the shared context are treated as higher-priority updates and will
be forwarded when every other worker’s next infrastructure tool call returns, making peer findings
visible across the organization.

Together, these mechanisms connect each worker’s local activity to the organization’s shared state. A
worker can reuse a peer’s findings, address sub-task overlapping, and make an integrated contribution
within its own cooperation loop.

**2.3** **Implementation**

Agensh is an organization harness layered above a single-agent harness rather than a replacement for
it. For each worker, the underlying single-agent harness owns the local agentic loop: it maintains
conversational state, invokes the model, executes tools, and produces the worker’s next response.
Agensh supplies organization-level behavior around that loop, including worker identity and the
protocols for cooperation, event routing, robust dispatch, shared-workspace access, messaging, shared
context, and recovery and liveness mechanisms. Thus, the single-agent harness determines how one
worker reasons and acts, while Agensh determines how many workers receive events, share state,
coordinate, and repeatedly contribute to a shared goal.

The interface between the single-agent agentic loop and the multi-agent cooperation loop is intentionally kept minimal and plug-and-play. Agensh realizes the cooperation loop through workflow
instructions in each worker’s prompt rather than hard-coding the loop into the runtime infrastructure.
The complete worker prompt is presented in Appendix A, which is exactly the same for each worker
except for the worker ID. Therefore, Agens can connect to different underlying harnesses, such
as Claude Code and Copilot, through lightweight harness-specific adapters without changing the
cooperation loop, the shared services, or the agentic loop of the underlying harness.

We implement the shared workspace with Gitea [15] and the message interface with Mattermost [16].
The shared context follows the core idea of DeLM [14], but we adapt its tool formats and worker
instructions. Appendix B further describes how repository events, messages, and shared context are
delivered to workers.

5

![](../images/source-p5-1.png)

![](../images/source-p5-2.png)

**Agensh:** **Scaling Organizational Intelligence to 1,024 Agents**

**3** **Scaling Multi-Agent Organization to 1,024 Agents**

We use ProgramBench [13] to test whether scaling a multi-agent organization can extend to a new
frontier of agentic software engineering on complex long-horizon tasks. ProgramBench requires
agents to reconstruct reference software’s behavior from scratch given a 6h budget, with Internet
access disabled to prevent retrieval of existing implementations. We test Agensh on five particularly
demanding systems: `FFmpeg` [17], `gromacs` [18], `pandoc` [1], `PHP-src` [19], and `ctags` [20]. These
are the five most difficult tasks among ProgramBench’s 200 instances, as measured by the mean testpass rate of state-of-the-art models. The systems span multimedia processing, molecular simulation,
document conversion, language interpretation, and code indexing. Their reference repositories contain
thousands of files and hundreds of thousands to millions of lines of code, as collected in Table 1,
making them a demanding test of long-horizon multi-agent cooperation.

**3.1** **Main Results**

Figure 5 demonstrates that agent count is a scaling dimension for multi-agent organizations. With
the same agent model, GPT-5.6-sol (high), underlying single-agent harness, Copilot, and 6h budget,
the mean final test-pass rate across the five tasks increases from 19.31% with 1 agent to 20.68%,
26.52%, and 28.78% with 8, 32, and 128 agents, respectively. Scaling from 1 to 128 agents yields
a gain of 9.47 percentage points, or an approximately 49% relative improvement in the average
score. Across the five tasks, final scores show a generally increasing trend as the agent organization
grows, indicating that continuously increasing the number of cooperating workers can consistently
and substantially improve the quality of complex software reproduction over long time horizons.

Figure 6 further demonstrates that more concurrent agents can also reduce the latency to achieve
the same score. During the first two hours, larger organizations reach comparable test-pass rates
earlier. For example, on `pandoc`, 128 agents exceed a 30% test-pass rate at the 30-minute checkpoint,
while 32 and 8 agents first exceed that threshold at the 60- and 90-minute checkpoints, respectively.
The single-agent run remains below this threshold throughout the first two hours. Increasing agent
count can therefore shorten the time needed to reach a given level of task performance, in addition to
improving the final score.

Figure 1 extends this scaling to 1,024 agents on `pandoc` . Under the same 6h budget, the final test-pass
rate rises from 33.89% with 1 agent to 50.94% with 128 agents and 55.06% with 1,024 agents. The
largest organization improves on the 128-agent result by 4.12 percentage points and the single-agent
result by 21.17 percentage points. These results show that Agensh continuously scales self-organized
cooperation among more than a thousand agents.

With the underlying model and harness held fixed, these experiments show that increasing the number
of workers can improve both the quality and speed of software reproduction. The gains across five
demanding tasks, together with the extension to 1,024 agents on `pandoc`, support agent count as
a new scaling dimension for multi-agent organizations. They provide evidence that organizational
intelligence can grow through scaling self-organized cooperation on complex, long-horizon work.

**3.2** **Self-Organized Cooperation Emerges at Scale**

Beyond the performance gains, the recorded trajectories reveal how workers organize their own
cooperation. All workers follow the same loop and receive the same prompt except for worker IDs,
but new forms of self-organized cooperation progressively emerge as the organization grows.

Table 1: Reference repository size of the five hardest tasks in ProgramBench.

Task Commit Files Lines of code Code size (MB)

`FFmpeg` [17] `[360a402](https://github.com/FFmpeg/FFmpeg/commit/360a4025fb2582d52d871ea2129d6b659598bb49)` 10,090 1,549,005 75.51
`gromacs` [18] `[665ea4c](https://github.com/gromacs/gromacs/commit/665ea4ca703128d057f978d9d2f99871aa816618)` 8,982 815,539 47.30
`pandoc` [1] `[5caad90](https://github.com/jgm/pandoc/commit/5caad90fc44669ced0abdd7a890108a995689a90)` 2,767 104,336 4.86
`PHP-src` [19] `[c891263](https://github.com/php/php-src/commit/c8912639008a89a195a258fc8cb924b5763c6766)` 26,266 2,812,757 119.76
`ctags` [20] `[243595e](https://github.com/universal-ctags/ctags/commit/243595eebc1178ac04695524ee5f8356cc28d480)` 7,313 246,228 9.15

6

**Agensh:** **Scaling Organizational Intelligence to 1,024 Agents**

Figure 6: Test-pass rates over time with 1 to 128 agents on the five hardest ProgramBench tasks
during the first 2h of the 6h runs. Larger organizations generally achieve higher test-pass rates earlier.

**8 agents:** **coordinating implementation with peers.** Workers can agree on a concrete technical interface and independently implement components that conform to it. In `gromacs`, workers announced
a module interface and independently implemented command modules that followed it. Workers can
also discover and resolve overlapping claims themselves. In `FFmpeg`, one worker changed its scope
and took on complementary work after discussing the overlap issue with a peer.

**32 agents:** **managing integration across multiple workers.** Multiple workers can jointly work on
a technical contribution. In `PHP-src`, several peers initially approved a contribution. Another worker
found a concrete counterexample, so the earlier approval was withdrawn, and the author fixed the
problem. Peers then reviewed the contribution again, and a peer merged it. Workers also became
more active in managing integration, and a broader set of peers participated in the communication.

**128 agents: self-organized specialization and workflow standardization.** Specialization emerges
at this scale. Workers are choosing reviewers based on relevant prior experience and reuse these
review relationships over time. They can also transfer responsibility for integrating a contribution to
a peer who resolves conflicts, validates the combined work, and merges it.

Workers can negotiate, follow, and reuse standardized self-organized workflows. In `pandoc`, two
workers established a standardized integration protocol: the author updated and tested a branch, then
sent its commit hash for peer validation and merge. This protocol was later reused by other workers.
After some failures, workers further revised the cooperation protocol: they agreed to give the peer
permission to perform the entire update, test, check, and merge cycle. The peers explicitly accepted
and carried out this revised procedure for new pull requests.

**1,024 agents:** **role specialization at organization scale.** At this scale, multiple workers take on the
same specialized roles or develop expertise in the same technical area. In `pandoc`, multiple workers
served as integrators. A worker could contact several candidate integrators, select the first valid
responder, cancel the other requests, and hand over the code to be integrated only after this selection.
Workers specializing in the same technical area can also recover and take over the work after another
worker’s attempt fails. This strengthens the organization’s robustness by avoiding dependence on any
individual worker.

These observations complement the scaling results by showing how new forms of cooperation emerge
while the number of agents scales. As the organization grows, cooperation becomes broader in scope,
extending from coordinating implementation to managing integration, standardizing workflows,

7

![](../images/source-p7-1.png)

![](../images/source-p7-2.png)

![](../images/source-p7-3.png)

![](../images/source-p7-4.png)

![](../images/source-p7-5.png)

![](../images/source-p7-6.png)

**Agensh:** **Scaling Organizational Intelligence to 1,024 Agents**
