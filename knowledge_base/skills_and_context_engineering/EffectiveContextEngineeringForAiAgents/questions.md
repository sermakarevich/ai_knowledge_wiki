---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Effective context engineering for AI agents \ Anthropic

### Q1. How does context engineering differ from prompt engineering?
> [!tip]- Answer
> Prompt engineering is a discrete task of writing and organizing instructions, mostly system prompts. Context engineering is iterative: it curates the whole set of tokens (instructions, tools, MCP, external data, message history) each time we decide what to pass to the model. It matters most for agents running many turns. See [[wiki/01-context-engineering-fundamentals|Context Engineering Fundamentals]].

### Q2. What is context rot, and why does it happen?
> [!tip]- Answer
> As the token count grows, the model's ability to accurately recall information from the window drops. Transformers give n² pairwise relationships for n tokens, which get stretched thin, and training data skews toward short sequences. The effect is a gradient, not a hard cliff. See [[wiki/01-context-engineering-fundamentals|Context Engineering Fundamentals]].

### Q3. What does "right altitude" mean for a system prompt, and what are the two failure modes?
> [!tip]- Answer
> The prompt should sit between brittle hardcoded if-else logic (fragile, costly to maintain) and vague high-level guidance (no concrete signals, falsely assumes shared context). Minimal does not mean short. See [[wiki/01-context-engineering-fundamentals|Context Engineering Fundamentals]].

### Q4. What guidance does the article give for tools and examples?
> [!tip]- Answer
> Tools should be self-contained, non-overlapping, token-efficient, with unambiguous parameters. The test: if a human engineer can't say which tool applies, the agent can't either. Examples should be a few diverse, canonical ones, not a laundry list of edge cases. See [[wiki/01-context-engineering-fundamentals|Context Engineering Fundamentals]].

### Q5. What is just-in-time retrieval, and what are its trade-offs and the hybrid alternative?
> [!tip]- Answer
> The agent keeps lightweight references (file paths, stored queries, links) and loads data at runtime with tools, instead of pre-loading everything via embedding retrieval. It is slower than pre-computed retrieval and needs good tools and heuristics. A hybrid, like Claude Code loading CLAUDE.md up front while glob and grep fetch files on demand, is often best. See [[wiki/02-context-retrieval-and-agentic-search|Context retrieval and agentic search]].

### Q6. Name the three long-horizon techniques and the task each suits best.
> [!tip]- Answer
> Compaction suits extensive back-and-forth; structured note-taking suits iterative development with clear milestones; sub-agent architectures suit complex research with parallel exploration. Sub-agents return distilled summaries of about 1,000-2,000 tokens. See [[wiki/02-context-retrieval-and-agentic-search|Context retrieval and agentic search]].

### Q7. How should compaction be tuned, and what is its lightest-touch form?
> [!tip]- Answer
> Tune the compaction prompt on complex agent traces, maximizing recall first and then improving precision, because over-aggressive compaction can lose subtle but critical context. Tool result clearing is one of the safest, lightest-touch forms. See [[wiki/02-context-retrieval-and-agentic-search|Context retrieval and agentic search]].

### Q8. Evaluation: Your agent must migrate a large codebase over several hours and its answers are degrading late in the run. Which technique would you try first, and why?
> [!tip]- Answer
> Start with the simplest: tool result clearing and compaction, tuned for recall, since the likely cause is context rot from stale tool outputs. If the work has clear milestones, add structured note-taking (e.g. NOTES.md) so state survives resets. Use sub-agents only when parallel exploration is needed, following "do the simplest thing that works". See [[wiki/02-context-retrieval-and-agentic-search|Context retrieval and agentic search]].
