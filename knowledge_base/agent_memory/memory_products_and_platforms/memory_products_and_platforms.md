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

<!-- no overview entry yet -->
- [[Honcho/summary]]
- [[ChatGPTMemoryDreaming/summary]]
- [[MemoryArchitectureGitHubCopilot/summary]]
