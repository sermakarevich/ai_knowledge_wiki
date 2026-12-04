[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References, Model Citations and Experimental Setup Start
**In one sentence:** This chunk is a bibliography span from the GPT-5.2 entry through Qwen3-embedding/Rank-R1 entries plus the paper's Table of Contents and the start of Appendix A on benchmarks, including the BrowseComp-Plus closed-corpus setup.
## Key points
- The bibliography cites OpenAI model releases as dated web references: GPT-5.2 (2025c), o3 and o4-mini (2025d), GPT-5.4 (2026), and GPT-5.4 nano model docs (2026).
- The span lists retrieval/RAG-related references including RePLUG (NAACL-HLT'24, pp. 8371–8384), In-context retrieval-augmented LMs (TACL 11:1316–1331), and BRIGHT (ICLR'25).
- The span lists multi-hop/QA benchmarks as references: MuSiQue (TACL 10:539–554), HotpotQA (EMNLP'18, pp. 2369–2380), and BEIR (NeurIPS'21 Datasets and Benchmarks).
- The Table of Contents places appendices at pages 18–49: Experimental Details (18), Further Discussion (21), Instruction Templates (22–23), and Case Study D.1–D.9 (24–49).
- For benchmarks, the text states that BRIGHT subsets (Biology, Earth Science, Economics, Robotics) and Bamboogle use full test sets, while all other datasets use a random sample of 50 examples per dataset for efficiency.
- BrowseComp-Plus is described as a closed-corpus benchmark for controlled evaluation of deep research agents with a fixed curated corpus, human-verified supporting documents, and mined hard negatives, derived from a BrowseComp (Wei et al., 2025) subset requiring multi-document synthesis.
- For embedding baselines the paper uses the officially released corpus with a BM25/Qwen3-Embedding-8B FAISS index as an offline engine with no live web access, while DCI accesses the same corpus via terminal tools without any index.
---
## Bibliographic references cited
**Covers:** chunk lines 1–109, reference entries from GPT-5.2 through Rank-R1

| Cited work | Venue / identifier as given in chunk |
| --- | --- |
| OpenAI. Introducing GPT-5.2 | https://openai.com/zh-Hans-CN/index/introducing-gpt-5-2/, 2025c |
| OpenAI. Introducing o3 and o4-mini | https://openai.com/index/introducing-o3-and-o4-mini/, 2025d |
| OpenAI. Introducing GPT-5.4 | https://openai.com/index/introducing-gpt-5-4/, 2026 |
| OpenAI. GPT-5.4 nano model | https://developers.openai.com/api/docs/models/gpt-5-4-nano, 2026 |
| Penedo et al. FineWeb datasets | NeurIPS'24, pp. 30811–30849 |
| Press et al. Compositionality gap | Findings of EMNLP'23, pp. 5687–5711 |
| Ram et al. In-context retrieval-augmented LMs | TACL 11:1316–1331 |
| Robertson et al. Okapi at TREC | TREC'94 |
| Shi et al. RePLUG | NAACL-HLT'24, pp. 8371–8384 |
| Singh et al. Agentic RAG survey | arXiv:2501.09136, 2025 |
| Song et al. R1-Searcher | arXiv:2503.05592, 2025 |
| Steinberger et al. OpenClaw | https://github.com/openclaw/openclaw, 2025 |
| Su et al. BRIGHT | ICLR'25 |
| Subramanian et al. Keyword search is all you need | arXiv:2602.23368, 2025 |
| Sun et al. ZeroSearch | arXiv:2505.04588, 2025 |
| Sun et al. Is ChatGPT good at search? | EMNLP'23, pp. 14918–14937 |
| Sutawika et al. CodeScout | arXiv:2603.17829, 2026 |
| MiroMind Team et al. MiroThinker | arXiv:2511.11793, 2025a |
| Tongyi DeepResearch Team et al. | arXiv:2510.24701, 2025b |
| Thakur et al. BEIR | NeurIPS'21 Datasets and Benchmarks |
| Trivedi et al. MuSiQue | TACL 10:539–554 |
| Voorhees and Tice. QA test collection | SIGIR'00, pp. 200–207 |
| Wachsmuth et al. Counterargument retrieval | ACL'18, pp. 241–251 |
| Wadden et al. Fact or fiction | EMNLP'20, pp. 7534–7550 |
| Wang et al. Text embeddings (E5) | arXiv:2212.03533, 2022 |
| Wang et al. OpenHands | ICLR'25 |
| Wei et al. BrowseComp | arXiv:2504.12516, 2025 |
| Weller et al. Rank1 | COLM'25 |
| Xia et al. Demystifying SWE agents | ACM Proc. Softw. Eng. 2(FSE):801–824, 2025 |
| Yang et al. SWE-agent | NeurIPS'24, pp. 50528–50652 |
| Yang et al. HotpotQA | EMNLP'18, pp. 2369–2380 |
| Yu et al. DAPO | arXiv:2503.14476, 2025 |
| Z.AI. GLM-4.7 | https://z.ai/blog/glm-4.7, 2025 |
| Zechner et al. Pi | https://shittycodingagent.ai, 2026 |
| Zhai. IR for AGI | SIGIR'25, pp. 3876–3886 |
| Zhang et al. Agentic IR | arXiv:2410.09713, 2024 |
| Zhang et al. Qwen3 embedding | arXiv:2506.05176, 2025 |
| Zhuang et al. Rank-R1 | arXiv:2503.06034, 2025 |

## Table of Contents in chunk
**Covers:** chunk lines 110–136

| Appendix | Pages as listed |
| --- | --- |
| A Experimental Details (A.1 Benchmarks, A.2 Baselines, A.3 Metrics) | 18–20 |
| B Further Discussion (B.1 DCI-Agent-Lite Search Patterns) | 21 |
| C Instruction Templates (C.1 QA, C.2 IR, C.3 LLM as Judge) | 22–23 |
| D Case Study (D.1 demo through D.9 failure cases) | 24–49 |

## Appendix A.1 benchmark sampling and BrowseComp-Plus setup
**Covers:** chunk lines 139–158

> "BRIGHT (Biology, Earth Science, Economics, and Robotics), as well as Bamboogle, we evaluate on the full test sets. For all other datasets, we evaluate a random sample of 50 examples per dataset for efficiency."

> "BrowseComp-Plus (Chen et al., 2025b) is a closed-corpus benchmark designed for controlled evaluation of deep research agents. It employs a fixed, carefully curated corpus with human-verified supporting documents and mined hard negatives, enabling fair and transparent experimentation."

> "The benchmark consists of complex, deep research questions, derived from a subset of BrowseComp (Wei et al., 2025) queries, which require retrieving and synthesizing evidence from multiple documents within the corpus, making it well-suited for assessing deep retrieval and multi-hop reasoning capabilities."

> "For embedding-based retrieval baselines, we use the officially released corpus together with a BM25/Qwen3-Embedding-8B FAISS index to construct an offline search engine, removing dependence on live web access. For DCI, the agent accesses the same corpus via terminal tools without any index."

**Covers:** bibliography span starting at GPT-5.2 entry through Rank-R1, paper Table of Contents (Appendix pp. 18–49), and Appendix A.1 benchmark/BrowseComp-Plus setup; Knowledge-Intensive QA heading begins but body is cut off in this chunk.
