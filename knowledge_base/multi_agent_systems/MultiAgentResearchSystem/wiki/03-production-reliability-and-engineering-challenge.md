> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Production reliability and engineering challenges
**In one sentence:** Prototype agent code becomes a reliable production system only through durable resumable execution with retry logic and checkpoints, full production tracing plus privacy-preserving observability, rainbow deployments, and engineering for compounding errors, statefulness, and synchronous-execution bottlenecks.
## Key points
- In agentic systems minor changes cascade into large behavioral changes, so writing code for complex agents that must maintain state in a long-running process is remarkably difficult, unlike traditional software where a bug might just break a feature or cause an outage.
- Agents are stateful over long runs with many tool calls so errors compound and restarts are expensive and frustrating, requiring durable execution that resumes from where the agent was plus deterministic safeguards (retry logic, regular checkpoints) combined with model adaptability (telling the agent a tool is failing and letting it adapt).
- Agents make dynamic, non-deterministic decisions even with identical prompts, so debugging reports like agents "not finding obvious information" required adding full production tracing to diagnose bad queries, poor sources, or tool failures systematically.
- Beyond standard observability, the team monitors agent decision patterns and interaction structures without monitoring individual conversation contents to maintain user privacy, which helped diagnose root causes and fix common failures.
- Agent systems are highly stateful webs of prompts, tools, and execution logic running almost continuously, so updates use rainbow deployments that gradually shift traffic from old to new versions while both run simultaneously instead of updating every agent at once.
- Lead agents currently execute subagents synchronously and wait for each set to complete, which simplifies coordination but blocks information flow (lead cannot steer subagents, subagents cannot coordinate, one slow search blocks everything); async execution would add parallelism at the cost of result-coordination, state-consistency, and error-propagation complexity.
- The last mile is most of the journey because one failing step can push agents onto entirely different trajectories with unpredictable outcomes, yet multi-agent systems proved valuable for open-ended research with careful engineering, testing, prompt/tool design, operational practices, and research–product–engineering collaboration.
---
**Covers:** Production reliability and engineering challenges: lessons learned shipping the system at scale
## Minor changes, large behavioral changes
**Covers:** Production reliability and engineering challenges (intro)
> "In traditional software, a bug might break a feature, degrade performance, or cause outages. In agentic systems, minor changes cascade into large behavioral changes, which makes it remarkably difficult to write code for complex agents that must maintain state in a long-running process."
## Agents are stateful and errors compound
**Covers:** Agents are stateful and errors compound
- Agents run for long periods maintaining state across many tool calls, so code must durably execute and handle errors along the way; without mitigations, minor system failures can be catastrophic.
- "When errors occur, we can't just restart from the beginning: restarts are expensive and frustrating for users. Instead, we built systems that can resume from where the agent was when the errors occurred."
- Mitigation combines "the adaptability of AI agents built on Claude with deterministic safeguards like retry logic and regular checkpoints"; e.g. "letting the agent know when a tool is failing and letting it adapt works surprisingly well."
## Debugging benefits from new approaches
**Covers:** Debugging benefits from new approaches
- Agents "make dynamic decisions and are non-deterministic between runs, even with identical prompts," making debugging harder.
- Example failure report: agents "not finding obvious information" with unknown cause — bad search queries, poor sources, or tool failures.
- Fix: "Adding full production tracing let us diagnose why agents failed and fix issues systematically."
- "Beyond standard observability, we monitor agent decision patterns and interaction structures — all without monitoring the contents of individual conversations, to maintain user privacy."
- Result: "This high-level observability helped us diagnose root causes, discover unexpected behaviors, and fix common failures."
## Deployment needs careful coordination
**Covers:** Deployment needs careful coordination
- "Agent systems are highly stateful webs of prompts, tools, and execution logic that run almost continuously. This means that whenever we deploy updates, agents might be anywhere in their process."
- Requirement: "we need to prevent our well-meaning code changes from breaking existing agents" and "We can't update every agent to the new version at the same time."
- Mechanism: "we use rainbow deployments to avoid disrupting running agents, by gradually shifting traffic from old to new versions while keeping both running simultaneously."
## Synchronous execution creates bottlenecks
**Covers:** Synchronous execution creates bottlenecks
- "Currently, our lead agents execute subagents synchronously, waiting for each set of subagents to complete before proceeding. This simplifies coordination, but creates bottlenecks in the information flow between agents."
- Consequences: "the lead agent can't steer subagents, subagents can't coordinate, and the entire system can be blocked while waiting for a single subagent to finish searching."
- Alternative: "Asynchronous execution would enable additional parallelism: agents working concurrently and creating new subagents when needed."
- Cost: "this asynchronicity adds challenges in result coordination, state consistency, and error propagation across the subagents."
- Expectation: "As models can handle longer and more complex research tasks, we expect the performance gains will justify the complexity."
## Conclusion
**Covers:** Conclusion
- "When building AI agents, the last mile often becomes most of the journey. Codebases that work on developer machines require significant engineering to become reliable production systems."
- "The compound nature of errors in agentic systems means that minor issues for traditional software can derail agents entirely. One step failing can cause agents to explore entirely different trajectories, leading to unpredictable outcomes."
- "For all the reasons described in this post, the gap between prototype and production is often wider than anticipated."
- Reported value: "Users have said that Claude helped them find business opportunities they hadn't considered, navigate complex healthcare options, resolve thorny technical bugs, and save up to days of work by uncovering research connections they wouldn't have found alone."
- Reliability formula: "Multi-agent research systems can operate reliably at scale with careful engineering, comprehensive testing, detail-oriented prompt and tool design, robust operational practices, and tight collaboration between research, product, and engineering teams who have a strong understanding of current agent capabilities."
- Clio embedding plot of Research-feature use (most common categories): developing software systems across specialized domains (10%), develop and optimize professional and technical content (8%), develop business growth and revenue generation strategies (8%), assist with academic research and educational material development (7%), and research and verify information about people, places, or organizations (5%).
## Appendix: miscellaneous tips for multi-agent systems
**Covers:** Appendix
- End-state evaluation of agents that mutate state over many turns: unlike read-only research, each action changes the environment for later steps, so "evaluate whether it achieved the correct final state" instead of turn-by-turn process, and for complex workflows "break evaluation into discrete checkpoints where specific state changes should have occurred, rather than attempting to validate every intermediate step."
- Long-horizon conversation management: conversations spanning hundreds of turns exceed standard context windows, so agents "summarize completed work phases and store essential information in external memory before proceeding," spawn "fresh subagents with clean contexts while maintaining continuity through careful handoffs" as limits approach, and "retrieve stored context like the research plan from their memory rather than losing previous work."
- Subagent output to a filesystem to minimize the 'game of telephone': "Rather than requiring subagents to communicate everything through the lead agent, implement artifact systems where specialized agents can create outputs that persist independently"; "Subagents call tools to store their work in external systems, then pass lightweight references back to the coordinator," preventing multi-stage information loss and reducing token overhead — best for structured outputs "like code, reports, or data visualizations where the subagent's specialized prompt produces better results than filtering through a general coordinator."
## Acknowledgements
**Covers:** Acknowledgements
- Written by Jeremy Hadfield, Barry Zhang, Kenneth Lien, Florian Scholz, Jeremy Fox, and Daniel Ford; collective effort of several Anthropic teams, with special thanks to the apps engineering team and early users.
