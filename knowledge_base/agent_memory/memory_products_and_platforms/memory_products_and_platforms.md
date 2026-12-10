# Memory Products and Platforms

Part of [[../agent_memory|agent_memory]] — Memory you can use: hosted products, platform memory, and how production assistants remember.

## Papers

- [[Mem0ScalableLongTermMemory/summary]] — Mem0 extracts and updates facts from conversations, matching full-context answers closely while cutting latency 92% and using about 7k memory tokens.
- [[Hindsight/summary]] — Client-server agent memory with retain/recall/reflect over Postgres+pgvector, storing learned facts and mental models; claims LongMemEval SOTA.
- [[MemU/summary]] — Shared Markdown skill wiki letting coding agents retain workflows across sessions via scheduled log-mining and retrieve-before-answer injection.
- [[TencentDBAgentMemory/summary]] — Shared Memory Hub + proxy turning conversations, docs, and code into versioned, permissioned team assets with zero-code agent integration.
- [[CodexMemories/summary]] — OpenAI Codex opt-in local memory persists preferences and project conventions in `~/.codex/memories/`.
- [[Agentmemory/summary]] — Local-first shared memory server for coding agents via MCP, hooks, and REST with keyless BM25 recall.
- [[AgentMemoryElasticsearch/summary]] — Persistent agent memory on Elasticsearch split into episodic/semantic/procedural indices; hybrid retrieval (BM25+dense, RRF) + rerank with time-decay scoring, server-side DLS tenant isolation; R@10 0.89, 0 leaks.

- [[Honcho/summary]] — Builds reasoning-first agent memory with small logic models across deriver, dreamer, and dialectic stages, reporting 90.4 percent LongMemEval-S and 89.9 percent LoCoMo.
- [[ChatGPTMemoryDreaming/summary]] — Reverse-engineers production assistant memory as system-prompt profile injection plus background consolidation, reporting factual recall rising from 41.5 to 82.8 percent.
- [[MemoryArchitectureGitHubCopilot/summary]] — Stores coding-assistant knowledge as subject-fact-citation-reason objects anchored to file lines with just-in-time re-verification, lifting developer PR merge rate from 83 to 90 percent.
