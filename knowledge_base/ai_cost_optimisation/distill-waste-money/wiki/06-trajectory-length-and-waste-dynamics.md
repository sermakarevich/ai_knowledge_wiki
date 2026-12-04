[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Reasoning Effort: Waste Divergence, Composition, and When Extra Reasoning Pays Off
**In one sentence:** Raising reasoning effort makes chain-of-thought longer and more wasteful while responses and tool calls show no consistent waste trend, shifts waste composition toward restated content, and stops paying off at Max, where extra tokens mostly go to unchanged outcomes.
## Key points
- Chain-of-thought token usage grows with reasoning effort while its waste ratio also rises, but responses and tool calls show no consistent waste-ratio direction — "two streams diverge."
- Overall waste shows no consistent trend with effort because it combines two sources (reasoning vs. responses/tool calls) that respond differently and contribute differently across tasks.
- Higher effort is linked to fewer detours but more restated content in chain of thought; waste in responses and tool calls shows no consistent pattern across tasks.
- None to Low slightly improves performance while using 1.48 million fewer tokens.
- Low to High uses 0.99 million more tokens and raises success rate from 69.7% to 78.4%.
- High to Max uses another 0.80 million tokens with no measurable performance improvement.
- From High to Max, 81% of additional tokens go to tasks with unchanged outcomes and only 12% to failures Max fixes; among tasks solved by both, Max costs 1.62 times as much while waste ratio moves only from 23.7% to 24.9%.
---
## Reasoning tokens vs. responses and tool calls (Figure 12)
**Covers:** Figure 12: Token usage (top) and waste ratio (bottom) for reasoning versus visible responses and tool calls across reasoning-effort settings (none / low / high / max).

- The chain of thought grows longer and more wasteful with higher effort, whereas "the waste ratio of the responses and tool calls moves in no consistent direction."
- "The divergence between reasoning tokens and responses helps explain why the overall waste ratio shows no consistent trend, as shown in Figure 10."
- Reason given: "the total waste combines two sources that respond differently to reasoning effort, and their relative contributions vary across tasks."
- Stated implication: "These results suggest that improving reasoning efficiency may be more effective than simply minimizing reasoning token count."
- Verbatim: "More compact reasoning could preserve the benefits of reasoning while keeping the agent's responses and tool calls concise and less wasteful."

## Waste composition across reasoning effort (Figure 13)
**Covers:** Figure 13: Waste composition across reasoning-effort settings, split into chain of thought and replies plus tool calls, by benchmark (tau2-airline, tau2-retail, mcp_atlas, claw_eval, swe_verified) and waste type (restated, duplicate-fetch, padding, detour).

- "Lastly, Figure 13 shows that the composition of waste also changes with reasoning effort."
- "In general, higher effort is associated with fewer detours but more restated content in the chain of thought."
- "In contrast, waste in responses and tool calls shows no consistent pattern across tasks."
- Note: exact per-bar percentages in the Figure 13 rendering are garbled in this chunk, so no per-segment numbers are quoted here.

## How Often Does Extra Reasoning Change the Outcome? (Figure 14)
**Covers:** Section 6.3 with Figure 14: change in output tokens between adjacent reasoning-effort levels, paired task by task and grouped by task-outcome changes (failed → solved, solved → failed, outcome unchanged); none → low, low → high, high → max.

| Step | Extra / saved tokens | Success-rate effect |
|---|---|---|
| None → Low | 1.48 million fewer tokens | Slightly improves performance |
| Low → High | Additional 0.99 million tokens | 69.7% → 78.4%, "a clear improvement" |
| High → Max | Another 0.80 million tokens | "without measurable performance improvement" |

- Figure 14 pairs tasks across adjacent effort levels: "None → Low reduces token usage, while higher effort levels increase it."
- Low → High: "69% of the additional tokens are spent on tasks whose outcomes remain unchanged, while 27% are associated with failures that become successful."
- High → Max: "81% of the additional tokens are spent on tasks with unchanged outcomes, while only 12% are associated with failures that Max fixes."
- Among tasks solved by both High and Max, "Max costs 1.62 times as much, while the overall waste ratio changes only slightly from 23.7% to 24.9%."
- Interpretation given: "at high reasoning effort, the agent spends much more computation on longer paths through the same tasks, even when those paths do not change the outcome, while the share of wasted content changes little."

**Covers:** Chunk 06-100-100-100-100-100-waste.md (Figures 12–14 and Section 6.3); planned Covers for this page in plan.md was context-length vs waste / run position (Figs. 7–8), which is not in this chunk.
