> [[index|Wiki]] | [[summary|Summary]]

# Effective context engineering for AI agents \ Anthropic — Digest

## 1. [[wiki/01-context-engineering-fundamentals|Context Engineering Fundamentals]]

**In one sentence:** Because context is a finite resource that degrades model focus as it grows (context rot), building capable agents means curating the smallest possible set of high-signal tokens across system prompts, tools and examples, rather than just writing better prompts.

**Key points**
- Context engineering is the natural progression of prompt engineering: it covers curating and maintaining the optimal set of tokens during LLM inference, including everything outside the prompt (system instructions, tools, MCP, external data, message history).
- Prompt engineering is a discrete task of writing instructions; context engineering is iterative, and the curation happens each time we decide what to pass to the model, because an agent in a loop keeps generating new data.
- Context rot: as the number of tokens in the window grows, the model's ability to accurately recall information from it decreases; this shows up in all models, though some degrade more gently.
- The cause is architectural: transformers let every token attend to every other token, giving n² pairwise relationships for n tokens, and models see fewer long sequences in training, so they have fewer specialized parameters for context-wide dependencies.
- The result is a performance gradient, not a hard cliff: models stay capable at long contexts but with reduced precision for retrieval and long-range reasoning. Context has diminishing marginal returns and an "attention budget".
- The guiding principle: find the smallest possible set of high-signal tokens that maximizes the likelihood of the desired outcome.
- System prompts should sit at the "right altitude", between brittle hardcoded if-else logic and vague guidance that falsely assumes shared context; minimal does not mean short.
- Tools should be self-contained, non-overlapping and token-efficient; examples should be a few diverse, canonical ones, not a laundry list of edge cases.

## 2. [[wiki/02-context-retrieval-and-agentic-search|Context retrieval and agentic search]]

**In one sentence:** Agents ("LLMs autonomously using tools in a loop") should load context just-in-time through lightweight references, often mixed with some up-front retrieval, and for tasks longer than the context window they rely on compaction, structured note-taking, or sub-agents, all guided by finding "the smallest set of high-signal tokens".

**Key points**
- Just-in-time retrieval keeps lightweight identifiers (file paths, stored queries, web links) and loads data at runtime with tools, instead of pre-processing everything up front with embedding-based retrieval.
- Claude Code analyzes large databases this way: it writes targeted queries, stores results, and uses Bash commands like `head` and `tail`, never loading full data objects into context.
- Reference metadata (folder hierarchy, naming, timestamps) and progressive disclosure let agents build understanding layer by layer, keeping only what is necessary in working memory. The cost is that runtime exploration is slower than pre-computed retrieval and needs good tools and heuristics.
- A hybrid strategy is often best: Claude Code drops CLAUDE.md files into context up front, while glob and grep retrieve files just-in-time. It suits less dynamic content such as legal or finance work.
- Compaction summarizes a conversation near the context limit and restarts with the summary; in Claude Code the agent continues with the compressed context plus the five most recently accessed files. Tune the prompt by maximizing recall first, then improving precision; tool result clearing is the safest lightest-touch form.
- Structured note-taking (agentic memory) writes notes outside the context window and pulls them back later; Claude playing Pokémon kept tallies across thousands of steps. A memory tool launched in public beta with Sonnet 4.5.
- Sub-agents explore with tens of thousands of tokens but return only a distilled summary (often 1,000-2,000 tokens), isolating search context from the lead agent. This showed a substantial improvement over single-agent systems on complex research tasks.
- Choose by task: compaction for extensive back-and-forth, note-taking for iterative development with clear milestones, multi-agent for complex research with parallel exploration.

## The argument in five moves

1. Context is a finite resource: as tokens pile up, attention thins (context rot), so more context is not better context.
2. The goal therefore shifts from writing better prompts to curating the smallest set of high-signal tokens at every step of an agent's loop.
3. That curation shapes each part of the context: system prompts at the right altitude, lean non-overlapping tools, and a few canonical examples.
4. Instead of loading everything up front, agents keep lightweight references and fetch data just-in-time, often combined with some up-front retrieval.
5. When work outgrows the window, compaction, structured note-taking, or sub-agents keep the agent coherent over long horizons.
6. The conclusion: smarter models need less prescriptive engineering, but context stays precious, so do the simplest thing that works.
