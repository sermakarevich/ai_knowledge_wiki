# Production Systems

Part of [[../rag_and_retrieval|rag_and_retrieval]] — RAG in production: pipelines, filesystems-as-RAG, catalogs, cost frontiers, and post-RAG paradigms.

## Papers

- [[AAFLOWScalableAgenticWorkflows/summary]] — Distributed runtime models RAG pipelines as five composable operators over a zero-copy Arrow/Cylon data plane, hitting 4.64x ingestion and 1.88x end-to-end speedup over Dask/LangChain baselines.
- [[AnalyticalSearch/summary]] — Proposes "analytical search" beyond RAG: multi-document synthesis with verifiable, evidence-governed conclusions.
- [[ChromaFsVirtualFilesystem/summary]] — Mintlify replaced RAG with a virtual filesystem over Chroma; 460x faster init, near-zero cost.
- [[Corpus2Skill/summary]] — Compiles a corpus into a hierarchical filesystem of SKILL.md files; +19% Token F1 over agentic RAG.
- [[EfficiencyFrontier/summary]] — Decision framework for full context vs. retrieval vs. memory compression by cost-quality trade-off and reuse count; the right choice flips by situation and can cut cost 25–50% at equal quality.
- [[GoogleCloudKnowledgeCatalog/summary]] — Google's Knowledge Catalog: metadata aggregation + Gemini enrichment + sub-second hybrid search.
- [[HaystackIntro/summary]] — Haystack documentation intro: components snapped into pipelines (read, search, generate) plus tool-calling agents.
- [[MoshiRag/summary]] — Async front-end/back-end RAG grounds full-duplex Moshi speech model without interrupting audio.
- [[OpenKnowledgeFormat/summary]] — Vendor-neutral open spec for organizational knowledge as markdown+YAML frontmatter files; one required field (type), lives in git, readable by humans and agents without translation.
