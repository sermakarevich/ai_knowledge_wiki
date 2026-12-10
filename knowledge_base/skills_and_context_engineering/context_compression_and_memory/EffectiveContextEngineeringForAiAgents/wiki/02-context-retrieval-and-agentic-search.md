> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Context retrieval and agentic search

**In one sentence:** Agents ("LLMs autonomously using tools in a loop") should load context just-in-time through lightweight references, often mixed with some up-front retrieval, and for tasks longer than the context window they rely on compaction, structured note-taking, or sub-agents, all guided by finding "the smallest set of high-signal tokens".

## Key points
- Just-in-time retrieval keeps lightweight identifiers (file paths, stored queries, web links) and loads data at runtime with tools, instead of pre-processing everything up front with embedding-based retrieval.
- Claude Code analyzes large databases this way: it writes targeted queries, stores results, and uses Bash commands like `head` and `tail`, never loading full data objects into context.
- Reference metadata (folder hierarchy, naming, timestamps) and progressive disclosure let agents build understanding layer by layer, keeping only what is necessary in working memory. The cost is that runtime exploration is slower than pre-computed retrieval and needs good tools and heuristics.
- A hybrid strategy is often best: Claude Code drops CLAUDE.md files into context up front, while glob and grep retrieve files just-in-time. It suits less dynamic content such as legal or finance work.
- Compaction summarizes a conversation near the context limit and restarts with the summary; in Claude Code the agent continues with the compressed context plus the five most recently accessed files. Tune the prompt by maximizing recall first, then improving precision; tool result clearing is the safest lightest-touch form.
- Structured note-taking (agentic memory) writes notes outside the context window and pulls them back later; Claude playing Pokémon kept tallies across thousands of steps. A memory tool launched in public beta with Sonnet 4.5.
- Sub-agents explore with tens of thousands of tokens but return only a distilled summary (often 1,000-2,000 tokens), isolating search context from the lead agent. This showed a substantial improvement over single-agent systems on complex research tasks.
- Choose by task: compaction for extensive back-and-forth, note-taking for iterative development with clear milestones, multi-agent for complex research with parallel exploration.

---

## Context retrieval and agentic search
- Agent definition: "LLMs autonomously using tools in a loop". More capable models allow more autonomy (navigating nuanced problem spaces, recovering from errors).
- Shift: many AI-native apps use embedding-based pre-inference retrieval; teams are now augmenting it with "just in time" strategies.
- Mirrors human cognition: people use external organization and indexing (file systems, inboxes, bookmarks) rather than memorizing corpuses.
- Metadata example: `test_utils.py` in a tests folder implies a different purpose than the same name in `src/core_logic/`. Folder hierarchies, naming conventions and timestamps signal how and when to use information.
- Progressive disclosure: file sizes suggest complexity, naming hints at purpose, timestamps proxy relevance. Note-taking adds persistence. The self-managed window avoids "drowning in exhaustive but potentially irrelevant information".
- Trade-off: slower than pre-computed retrieval; without guidance an agent can misuse tools, chase dead-ends, or miss key information.
- Hybrid: retrieve some data up front for speed, explore at discretion; the right autonomy level depends on the task. Claude Code's glob/grep bypass "stale indexing and complex syntax trees".
- Advice: as models improve, less human curation; "do the simplest thing that works" remains the best advice.

## Context engineering for long-horizon tasks
Long-horizon tasks (tens of minutes to multiple hours, e.g. large codebase migrations, comprehensive research) exceed the context window. Larger windows are not a cure: context windows of all sizes will suffer context pollution and relevance concerns. Three techniques:

| Technique | What it does | Best for |
|---|---|---|
| Compaction | Summarize near-full conversation, restart with summary | Extensive back-and-forth |
| Structured note-taking | Persist notes outside the window, reload later | Iterative development with clear milestones |
| Sub-agent architectures | Focused sub-agents with clean windows return 1,000-2,000 token summaries | Complex research/analysis with parallel exploration |

### Compaction
- Claude Code passes message history to the model to compress; it preserves architectural decisions, unresolved bugs and implementation details, and discards redundant tool outputs or messages.
- "The art of compaction lies in the selection of what to keep versus what to discard"; over-aggressive compaction can lose subtle but critical context.
- Recommendation: tune the prompt on complex agent traces; maximize recall, then improve precision.
- Tool result clearing is "one of the safest lightest touch forms of compaction", launched on the Claude Developer Platform.

### Structured note-taking
- Examples: Claude Code's to-do list, a custom NOTES.md file.
- Pokémon example: "for the last 1,234 steps I've been training my Pokémon in Route 1, Pikachu has gained 8 levels toward the target of 10." Without prompting, it built maps, tracked achievements, and kept combat strategy notes; after context resets it reads its notes and continues.
- Memory tool: public beta on the Claude Developer Platform with the Sonnet 4.5 launch, file-based, for knowledge bases, project state across sessions, and referencing earlier work.

### Sub-agent architectures
- Main agent coordinates a high-level plan; sub-agents do deep technical work or search. Detailed search context stays isolated. Pattern from "How we built our multi-agent research system".
- "Even as models continue to improve, the challenge of maintaining coherence across extended interactions will remain central to building more effective agents."

## Conclusion
- Context engineering is "a fundamental shift"; the challenge is curating what enters the model's limited attention budget at each step. Guiding principle: "find the smallest set of high-signal tokens that maximize the likelihood of your desired outcome."
- Smarter models need less prescriptive engineering, but context remains "a precious, finite resource". Pointer: memory and context management cookbook on the Claude Developer Platform.

**Covers:** "Context retrieval and agentic search", "Context engineering for long-horizon tasks" (compaction, structured note-taking, sub-agent architectures), and "Conclusion"
