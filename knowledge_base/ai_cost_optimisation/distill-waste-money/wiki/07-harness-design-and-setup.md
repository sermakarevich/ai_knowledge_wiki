[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# An Agent Harness Is the Software
**In one sentence:** With the same model (Kimi-K3) and reasoning effort, swapping the harness markedly changes token usage, action patterns, and workflow structure, but less waste does not consistently mean better performance, and some waste comes from harness bugs while other waste comes from the model and task.
## Key points
- An agent harness is the software layer that orchestrates an LLM to use tools, interact with the environment, and manage the agent's execution loop; prior sections used each benchmark's native harness.
- Controlled setup in the chunk: Kimi-K3 at the same reasoning effort across five harnesses on MCP-Atlas and SWE-bench Verified.
- Changing only the harness markedly alters token usage, action patterns, and workflow structure, but waste differences are not consistently related to broad harness properties such as tool count or supported action space.
- Direct harness-caused waste: several harnesses launch SWE-bench Verified tasks in the wrong Python environment, causing import errors and repeated retries across many trajectories.
- Model/task-caused waste persisting across harnesses: Kimi-K3 tends to write out what it thinks is the project's original fix from memory and later abandons it, at nearly the same rate in every harness.
- Less waste does not consistently mean better performance: some harnesses produce noticeably less waste while achieving similar task performance to more wasteful ones (Figure 15).
- Same model and effort can produce more than four times as much reasoning in one harness as in another, and the harness changes both how much the agent writes and what it spends turns doing (Figures 16–17).
- Visible-action shares shift with harness: RECOVER share differs by about 20 percentage points across harnesses on SWE-bench Verified, RETRIEVE share by more than 10 points on MCP-Atlas; Kimi Code CLI produces the highest RECOVER share on SWE-bench (chunk cuts off mid-sentence after this claim).
---
## What a harness is and how it was tested
**Covers:** harness definition and five-harness comparison setup (OpenCode, OpenClaw, OpenHands, Hermes, Kimi CLI)

> "An agent harness is the software layer that orchestrates an LLM to use tools, interact with the environment, and manage the agent's execution loop."

- Earlier experiments "primarily use the native harnesses provided by each benchmark"; here the comparison holds "the same LLM and the same reasoning effort" fixed and varies the harness.
- Setup stated in text: "We run Kimi-K3 at the same reasoning effort across five harnesses on MCP-Atlas and SWE-bench Verified."
- Harness labels visible in the chunk's figures: opencode, kimicli, openclaw, hermes, openhands, mini-swe (Figure 16 lists all six on the SWE-bench Verified axis and five — without mini-swe — on the MCP-Atlas axis).
- Finding: "changing the harness markedly alters token usage, action patterns, and workflow structure. However, differences in waste are not consistently related to broad harness properties, such as tool count or the supported action space."

| Waste source | Mechanism in chunk | Attribution |
|---|---|---|
| Wrong Python environment on SWE-bench Verified | Tasks launched in wrong env → import errors → repeated retries across many trajectories | "directly attributed to the flawed harness design" |
| Writing the remembered original fix, then abandoning it | Kimi-K3 writes out what it thinks is the project's original fix from memory and later abandons it, at nearly the same rate across all harnesses | "more likely to come from the model and task, rather than from the harness design" |

## Does less waste mean better performance?
**Covers:** Section 7.1 with Figure 15 (success rate vs token-waste ratio)

> "Across both SWE-bench Verified and MCP-Atlas, harnesses with less waste do not consistently achieve better performance (Figure 15)."

- "Some harnesses produce noticeably less waste while achieving similar task performance to more wasteful ones. Thus, differences in token waste do not directly explain differences in task performance across harnesses."
- "In fact, what changes more clearly is how the agent executes the task."
- Figure 15 caption (verbatim): "Success rate versus token-waste ratio across agent harnesses with the same Kimi-K3 model and reasoning effort. Lower waste does not consistently correspond to higher task performance."
- Axis values legible in the chunk text: success-rate ticks 87% / 84% / 81% / 78% and 70% / 65% / 60%; waste-ratio ticks 27% / 30% / 33% and 30% / 35% / 40%. (Per-harness point-to-value mapping is not legible in the chunk.)

## How harnesses change reasoning volume and actions
**Covers:** Figures 16–17 (median tokens per trajectory; action distributions)

> "Kimi-K3 can produce more than four times as much reasoning in one harness as in another, even on the same tasks and at the same reasoning effort."

- Figure 16 caption (verbatim): "Median token usage per trajectory across agent harnesses, separated into chain-of-thought and visible responses and tool calls."
- Figure 16 y-axis: tokens per trajectory (0k–6k); SWE-bench Verified bars span roughly 1.5k–2.9k and MCP-Atlas bars roughly up to 5.5k, but the extracted per-bar numbers are interleaved in the chunk (e.g. 6k, 5.5k, 4k, 3.3k, 2.9k, 2.1k, 2.1k, 2.0k, 1.9k, 1.9k, 1.7k, 1.5k, 1.3k, 1.2k, 0.6k, 0.5k, 0.6k, 0.5k, 0.4k, 0.3k, 0.4k, 0.4k, 0.3k) and cannot be reliably mapped to individual harnesses, so only the "more than four times" claim is stated as a finding.
- "Harnesses also induce different action distributions as shown in Figure 17."
- "in visible execution, the share of RECOVER differs by about 20 percentage points across harnesses on SWE-bench Verified, while the share of RETRIEVE differs by more than 10 percentage points on MCP-Atlas."
- "Thus, the harness changes how much the agent writes as well as what the agent spends its turns doing."
- "However, detailed action patterns do not transfer consistently between tasks. For example, Kimi Code CLI produces the highest RECOVER share among the harnesses on SWE-bench" — the chunk file ends mid-sentence at this point (line 137), so the rest of the comparison is missing.
- Action categories named in the Figure 17 legend: frame, plan, retrieve, interpret, derive, mutate, verify, recover (split into chain-of-thought and replies-and-tool-calls panels for SWE-bench Verified and MCP-Atlas); per-segment percentages are interleaved in extraction and not reliably mappable, so they are not tabulated here.

**Covers:** harness definition and five-harness comparison setup (OpenCode, OpenClaw, OpenHands, Hermes, Kimi CLI); Section 7.1 with Figures 15–17. Note: chunk file ends mid-sentence at line 137 ("Kimi Code CLI produces the highest RECOVER share among the harnesses on SWE-bench"), so Figure 17 detail beyond that point is absent from the source.
