# Context Compression and Memory

Part of [[../skills_and_context_engineering|skills_and_context_engineering]] — Fitting the world in context: windows, rot, compression, retrieval, and curation under load.

## Papers

- [[EffectiveContextEngineeringForAiAgents/summary]] — Context is a finite attention budget; curate minimal high-signal tokens via lean tools, just-in-time retrieval, compaction, note-taking and sub-agents.
- [[ContextWindows/summary]] — Context window is the model's working memory; newer Claude models hold 1M tokens, but accuracy degrades as it fills, so compaction and context editing matter.
- [[ContextRot/summary]] — Chroma tested 18 LLMs: performance degrades non-uniformly as input grows, even on trivial tasks, so what you put in the prompt matters.
- [[LostInTheMiddle/summary]] — Language models use long inputs worst in the middle: accuracy is U-shaped, so where you place the key passage matters.
- [[ContextualRetrieval/summary]] — Prepending Claude-written context to each chunk before embedding and BM25, plus reranking, cuts failed retrievals by 67%.
- [[WalkingDownTheMemoryMaze/summary]] — MemWalker summarizes long text into a tree, then lets the model walk it like a maze, reading only what it needs.
- [[LlmWiki/summary]] — Karpathy: have an LLM build and maintain a persistent, interlinked markdown wiki instead of re-retrieving raw chunks for every question.
- [[ClaudeCodeMemory/summary]] — Claude Code remembers via human-written CLAUDE.md files and Claude-written auto memory, both loaded as advice, not enforced rules.
- [[CuratingAlwaysLoadedContextForLlmAgentsACapacitatedAssortmentModelWithCensoredFeedback/summary]] — Always-loaded instruction files should stay small: more instructions dilute compliance while costing tokens, and censored feedback needs careful trial-and-keep curation.
- [[Caveman/summary]] — Injects compressed-communication style rules into Claude Code and 30+ agents via hooks; claims ~65% output-token reduction with no extra API call.

- [[ContextCompressionInteractionCosts/summary]] — Proves completion-only eval hides costs, showing sliding-window compression leaves success flat while sharply raising retrieval calls.
- [[DesigningProactiveThoughtPartnersForWriting/summary]] — Deploys customizable proactive writing partners with writers, finding most suggestions ignored to preserve flow while opened ones aid ideation and self-monitoring.
