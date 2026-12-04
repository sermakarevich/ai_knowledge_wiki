> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: Effective context engineering for AI agents \ Anthropic

*Based only on the digest and wiki pages, not the original article.*

## Claims vs. evidence

| Claim | Evidence given | Strength |
|---|---|---|
| Context rot: recall falls as the window fills | Needle-in-a-haystack benchmarks (mentioned, no numbers) | Medium. Widely reported, but no figures, models or thresholds are shown |
| Cause is n² attention plus short training sequences | Architectural explanation only | Weak to medium. Plausible, but stated as fact with no experiment |
| It is a gradient, not a cliff | Assertion | Weak. No curve is shown |
| Just-in-time retrieval beats up-front embedding retrieval | Claude Code's own design (glob, grep, `head`, `tail`) | Weak. This is one product's choice, with no head-to-head comparison |
| Sub-agents give "substantial improvement" on research tasks | Pointer to another Anthropic post | Medium. The numbers live elsewhere, so this page can't verify them |
| Compaction, notes and sub-agents keep long tasks coherent | Claude playing Pokémon, Claude Code's to-do list | Anecdotal. No success rates, no failure cases |
| Smaller, curated context is better | Principle only | Plausible, but never measured as "tokens saved versus quality lost" |

- Almost every claim rests on authority and anecdote, not measurement.
- The article gives no ablations, no cost numbers, and no latency numbers for runtime exploration. It does admit that exploration is "slower".
- The "1,000-2,000 token" sub-agent summary size is given as typical, with no source.

## Genuinely new vs. repackaged

**Repackaged**
- "Smallest set of high-signal tokens" restates old advice about concise prompts and RAG chunk selection.
- Few-shot examples, clear instructions and tool descriptions are standard prompt-engineering guidance.
- Summarizing a conversation near the limit is a long-standing chat-memory pattern.
- Scratchpads and notes outside the window are ReAct/Reflexion-era ideas.

**Useful synthesis (new in framing)**
- It names the discipline "context engineering" and ties tools, MCP, history and external data into one budget.
- It frames context as an *attention budget* with diminishing returns, which gives teams a shared vocabulary.
- The decision table (compaction vs. notes vs. sub-agents, keyed to task shape) is practical.
- It states a design choice openly: load references, not data, and let the agent explore.
- Tool result clearing is called the safest, lightest form of compaction. That is a concrete, low-risk tip.

## Weaknesses and blind spots

- **Vendor view.** Examples are all Claude Code, Claude Developer Platform and Sonnet 4.5 features, including the memory tool. The article is partly product positioning.
- **Anti-RAG tilt without proof.** Just-in-time search suits code, where grep works well and files have good names and timestamps. For messy enterprise text, tables and logs, embeddings or hybrid search may win. The article admits a hybrid is often best but gives no rule for when.
- **No measurement guidance.** It tells you to "tune on traces" but never says how to score recall or precision of a compaction, or how to run evals.
- **Cost and latency under-treated.** Exploration means many tool calls, so more round trips, more tokens in aggregate, and a worse cache hit rate. Sub-agents multiply the token bill.
- **Security and trust ignored.** Notes, memory files and fetched content can be poisoned (prompt injection). Persistent memory widens that surface. None of this is discussed.
- **Compaction risk is only named.** "Over-aggressive compaction loses subtle context" is the whole warning. There is no method for detecting silent loss.
- **Heuristics that can mislead.** Timestamps as a proxy for relevance and file size as a proxy for complexity are weak signals, and old policy documents can be the authoritative ones.
- **"Right altitude" is vague.** It is hard to turn into a testable rule.
- **Shelf life.** "Do the simplest thing that works" and "less prescriptive as models improve" mean the advice will age as windows grow and rot eases.

## Applicability

Works best for: coding agents, long multi-step research, and anything where state outlives one window. Works less well for: single-shot classification, high-throughput batch jobs, or sources with no stable names or structure to navigate.

**Relevance to my work**
- *AI/ML engineering*
  - Treat context as a budget and log token counts per step in every agent.
  - Add context-rot checks to evals: run the same task at short and long context and compare.
  - Keep tool sets small and non-overlapping. Apply the "can a human pick the tool?" test during design review.
  - Start with a minimal prompt on the strongest model, then add instructions only for observed failures.
- *Agentic systems* (af workflows, beads queues, this knowledge base)
  - Our fresh-context-per-job pattern in `af` already matches the sub-agent idea: return a distilled result, not the whole trace.
  - Our KB uses an index, folders, digests and wikis, which is the progressive disclosure the article describes. `ai show` and `ai search` are just-in-time retrieval.
  - Use tool result clearing before full compaction in long runs.
  - Long jobs should write a NOTES file and re-read it on restart, rather than rely on history.
- *Elisity data platform* (Athena data lake, network and device data)
  - Don't dump query results into the prompt. Have the agent write a targeted query, store the result, and read only `head`, counts or aggregates. This fits large Athena tables well.
  - Pass schemas and table names as lightweight references, and let the agent discover columns on demand.
  - A hybrid fits here: put stable facts (schema glossary, policy concepts) up front, and fetch live data at runtime.
  - Watch for poisoned inputs: device names, hostnames and log text are attacker-influenced strings that would enter context.

## What this changes

- Stop asking "how do I write a better prompt?" and ask "what is in the window at step N, and is it needed?".
- Default to references plus tools over pre-loading large data, but keep a small up-front core.
- Pick the long-horizon method by task shape, and write the choice down.
- Add a basic context-hygiene check to agent reviews: tool overlap, result sizes, and whether notes exist.
- Don't change: we still need evals to prove any of this helps in our setting, because the article doesn't.

## Verdict

A sound, readable synthesis with a useful shared vocabulary and a handy decision table, but thin on evidence, silent on cost, evals and security, and written from one vendor's product viewpoint. Most of it confirms practices we already use, and the new value is mainly the checklist and the terms. Apply it as a design guide and verify with our own measurements.

**trial**
