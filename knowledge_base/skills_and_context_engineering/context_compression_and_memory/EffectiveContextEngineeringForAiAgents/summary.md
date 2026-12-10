# Effective context engineering for AI agents \ Anthropic

**Article:** [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) — Anthropic Engineering blog, 2025 /

## Human Readable TL;DR

Think of an AI model's context window as a desk: the more papers you pile on it, the harder it is to find the one that matters, so a good assistant keeps only what is useful in front of them. Context engineering is the craft of deciding what goes on that desk at every step, which is much more than writing a clever prompt. Instead of dumping everything in up front, a smart agent works like a person with a filing cabinet: it keeps labels and file paths nearby and pulls out documents only when needed. For jobs that outgrow the desk, the agent can summarize old work, keep a notebook on the side, or hand sub-tasks to helpers who report back with a short note.

## TL;DR

Anthropic argues that building capable agents is now a context engineering problem: curating the smallest set of high-signal tokens that maximizes the chance of the desired behavior, across system prompts, tools, examples and message history. Context is a finite "attention budget" that degrades with length (context rot), so more tokens are not better. The article recommends right-altitude system prompts, lean non-overlapping tools, a few canonical examples, and just-in-time retrieval through lightweight references, often combined with some up-front data. For long-horizon tasks it offers three techniques: compaction, structured note-taking, and sub-agent architectures, chosen by task type.

---

## Problem & Motivation

Prompt engineering focuses on writing and organizing instructions, especially system prompts, for one-shot tasks such as classification or text generation. Agents are different: they run in a loop over many turns, and each turn produces new data that might matter for the next one. The question therefore changes from "what are the right words?" to "what configuration of context is most likely to produce the behavior we want?" Context here means everything in the sampled tokens: system instructions, tools, Model Context Protocol (MCP) servers, external data and message history.

The motivation is that context is limited and gets worse as it grows. Needle-in-a-haystack style tests revealed context rot: as the token count rises, the model's ability to recall information from the window falls, in all models, though some degrade more gently. The article ties this to the transformer design, where every token attends to every other token (n² pairwise relationships), and to training data that skews toward shorter sequences, so models have fewer specialized parameters for context-wide dependencies. Techniques like position encoding interpolation help with longer sequences but cost some precision about token position. The result is a gradient rather than a hard cliff, which is why context must be treated as a resource with diminishing returns.

## Main Original Ideas

1. **Context engineering as the successor to prompt engineering.** It is the iterative curation of the optimal token set during inference, done every time we decide what to pass to the model, covering far more than the prompt itself.

2. **The attention budget.** Like human working memory, a model has a limited budget, and each new token spends some of it. The guiding principle that follows is to find the smallest possible set of high-signal tokens that maximizes the likelihood of the desired outcome.

3. **The right altitude for system prompts.** Prompts should sit between brittle, hardcoded if-else logic and vague guidance that wrongly assumes shared context. They should use clear, direct language and be organized into sections with XML tags or Markdown headers. Minimal does not mean short. The suggested process is to start minimal on the best available model, then add instructions and examples driven by observed failures.

4. **Tools as a contract, with a human test.** Tools should be self-contained, robust to errors, unambiguous in parameters and token-efficient in what they return. Bloated tool sets with unclear decision points are the common failure. The test is that if a human engineer cannot say which tool applies in a situation, an agent cannot be expected to do better.

5. **Canonical examples over edge-case lists.** A few diverse, representative few-shot examples work better than a laundry list of rules, since examples are the "pictures" worth a thousand words for a model.

6. **Just-in-time retrieval and progressive disclosure.** Agents keep lightweight identifiers such as file paths, stored queries and links, and load data at runtime with tools, rather than pre-processing everything with embedding retrieval. Metadata like folder structure, names and timestamps guides exploration, mirroring how people use file systems and inboxes. Claude Code analyzes large databases this way, writing queries and using `head` and `tail` without loading whole objects.

7. **Hybrid retrieval.** Claude Code loads CLAUDE.md files up front for speed and uses glob and grep for just-in-time exploration, avoiding stale indexes and complex syntax trees. This suits less dynamic content, with the autonomy level set by the task.

8. **Three long-horizon techniques.** Compaction summarizes a near-full conversation and restarts with it. Structured note-taking persists notes outside the window and reloads them later. Sub-agent architectures give focused helpers clean windows and take back only distilled summaries.

## Key Findings

Context rot is general across models and shows up as reduced precision in retrieval and long-range reasoning rather than a sudden failure. Larger windows do not remove the problem, since windows of every size suffer context pollution and relevance concerns.

On retrieval, just-in-time loading keeps working memory focused and lets agents build understanding layer by layer, but it is slower than pre-computed retrieval. Without good tools and heuristics, an agent can misuse tools, chase dead ends or miss key information, which is why a hybrid is often best.

For long tasks, compaction in Claude Code preserves architectural decisions, unresolved bugs and implementation details, discards redundant tool output, and continues with the compressed context plus the five most recently accessed files. Its art lies in choosing what to keep, because over-aggressive compaction can lose subtle but critical context. The advice is to tune the compaction prompt on complex traces, maximizing recall first and then improving precision. Clearing old tool results is one of the safest, lightest-touch forms.

Note-taking is illustrated by Claude playing Pokémon, which kept precise tallies across thousands of steps ("for the last 1,234 steps I've been training my Pokémon in Route 1"), built maps and strategy notes unprompted, and resumed from them after context resets. Sub-agents may use tens of thousands of tokens exploring but return summaries of about 1,000-2,000 tokens, and the article reports a substantial improvement over single-agent systems on complex research tasks. The suggested fit is compaction for extensive back-and-forth, note-taking for iterative development with clear milestones, and multi-agent setups for parallel research.

## Suggestions & Future Directions

The article advises teams to keep context informative yet tight, to begin with minimal prompts and tool sets and grow them from failure modes, and to "do the simplest thing that works". It expects that as models improve they will need less prescriptive engineering and more autonomy, and that prompt formatting will matter less. Even so, it expects context to remain a precious, finite resource, and holds that keeping coherence across long interactions will stay central to building effective agents. It points readers to the memory tool, launched in public beta with Sonnet 4.5, to tool result clearing on the Claude Developer Platform, and to a memory and context management cookbook.

## Authors & Institutions

Published on the Anthropic engineering blog by Anthropic. The distilled wiki pages do not name individual authors or give a precise publication date. The article draws on other Anthropic work, including the multi-agent research system write-up, Claude Code, and the Claude Developer Platform.
