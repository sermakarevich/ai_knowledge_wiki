[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Reasoning Effort, Wastefulness and Takeaways

**In one sentence:** Higher reasoning effort makes internal chain-of-thought more wasteful within the same action categories while making visible responses and tool calls cleaner, so overall waste does not move monotonically and token efficiency needs separate controls for reasoning versus visible execution.

## Key points

- The relative mix of visible actions changes comparatively little with reasoning effort, whereas the waste within those same actions can still change largely.
- Within reasoning (chain-of-thought) tokens, waste ratio generally increases within the same action categories as reasoning effort increases.
- Within visible responses and tool calls, the same actions generally become cleaner and less wasteful as reasoning effort increases.
- Because reasoning gets more wasteful while visible execution gets cleaner, overall waste does not move monotonically with reasoning effort.
- The paper concludes "use fewer tokens" is too coarse as an optimization objective and suggests separate token-efficiency controls for reasoning and visible execution, potentially adapted to different workflow stages.
- More reasoning changes more than token count: it changes what the agent does, how the workflow is structured, and where waste appears within that workflow.
- Figure 24 compares low effort / high effort / max effort across tau2-airline, tau2-retail, mcp_atlas, claw_eval, and swe_verified, split by action categories (frame, plan, retrieve, interpret, derive, mutate, verify, recover) for chain-of-thought versus replies and tool calls.

---

## Reasoning effort changes waste within the same actions

> "Reasoning effort also impacts how wasteful the same action becomes. As shown in Figure 24, this effect differs sharply between internal reasoning and visible execution. The relative mix of visible actions changes comparatively little, whereas the waste within those actions can still change largely."

> "Within the reasoning tokens, waste ratio generally increases within the same action categories as reasoning effort increases. Visible responses and tool calls show the opposite pattern. In the visible content, the same actions generally become cleaner and less wasteful."

> "Thus, higher reasoning effort can increase waste in internal reasoning while reducing it in visible execution. This pattern explains why overall waste does not move monotonically with reasoning effort."

**Covers:** reasoning-effort effect on within-action wastefulness

## Optimization takeaway: separate controls for reasoning and visible execution

> "Moreover, this distinction also suggests that "use fewer tokens" is too coarse as an optimization objective. Reasoning and visible execution may require separate token-efficiency controls, potentially adapted to different stages of the workflow."

> "Overall, more reasoning changes more than the number of tokens an agent generates. Higher reasoning effort changes what the agent does, how the workflow is structured, and where waste appears within that workflow."

**Covers:** conclusions and optimization takeaways

## Figure 24: waste ratio within each action category by effort setting

Figure 24 shows waste ratio within each action category across reasoning-effort settings, separately for chain-of-thought (top) and visible responses and tool calls (bottom).

- Effort levels: low effort, high effort, max effort.
- Benchmarks: tau2-airline, tau2-retail, mcp_atlas, claw_eval, swe_verified.
- Action categories: frame, plan, retrieve, interpret, derive, mutate, verify, recover.
- X-axis: waste ratio of the action, marked 0%, 40%, 80%.

**Covers:** Figure 24

## Appendix B (as captured in this chunk): LLMaJ Efficiency Judge system prompt

This chunk also contains Appendix B text describing the token-waste judge. Per the chunk:

> "Token-waste identification uses an LLM-as-a-Judge to audit each complete agent trajectory. The judge receives every turn in order, including the preceding user or tool input and the agent's reasoning, visible response, and tool calls when available."

Key judge rules captured verbatim in the chunk include:

- Streams audited: `reasoning` (private thinking), `visible` (user-seen text), `action` (tool calls with arguments); received user/tool text is input and is not audited.
- Quote every removable stretch word for word (up to 40 quotes per stream; if capped, quote the longest stretches); an unfound quote is recorded as a fabrication.
- Waste kinds: `restated`, `duplicate-fetch`, `padding`, `detour`, `unread` (unread tokens are noted as too few to be significant and ignored in this work).
- Each stream entry carries `opening` (first 25 characters copied exactly), `spans` with `quote` / `kind` / `why`, plus `kept` (one sentence on what the remainder does) and `depended on by` (round numbers using the remainder).
- Selected rules: reading the request back is `restated` even when compressed; applying a rule is not repeating it; a repeat with nothing but tool output in between is `duplicate-fetch`, while a user-requested double-check is `detour`; proximity is not necessity; a stream cannot outrank what it serves (reasoning setting up a `detour` step is at most `detour`); judge against the task, not whether the run succeeded.

**Covers:** Appendix B, LLMaJ Efficiency Judge system prompt (pp. 27–29 as captured in chunk)

**Covers:** reasoning-effort impact on wastefulness plus conclusions and optimization takeaways (Figure 24; Appendix B judge prompt text co-captured in this chunk file)
