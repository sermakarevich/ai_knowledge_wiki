[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# iHeart Media - iHeart Media, managing
**In one sentence:** iHeart Media automated incident triage on a platform with billions of monthly AWS requests with a Bedrock Agent Core + Strands coordinator/sub-agent system cutting triage to 30–60 seconds, alongside companion production cases spanning multi-agent SRE, RAG, batch LLM platforms, and agent evaluation.
## Key points
- iHeart Media manages billions of monthly requests on AWS and cut incident triage to 30–60 seconds with a coordinator agent delegating to specialized sub-agents with isolated context windows, built on AWS Bedrock Agent Core and Strands AI.
- Infosys and AWS built multimodal RAG for oil-and-gas docs with parent-child chunking, hybrid search, and multi-vector retrieval, reaching 92% retrieval accuracy, sub-2-second responses, and 40–50% lower manual processing costs.
- Instacart's hybrid LLM-augmented grocery search used pre-computed results for common queries plus real-time inference for long-tail queries, yielding 18 percentage point precision and 70 percentage point recall gains on tail queries.
- Jefferies Equities' AI Trade Assistant on Amazon Bedrock (Titan embeddings, Strands agents, SQL on GridGain) cut time on routine analytical tasks by 80% in beta with high adoption.
- Jellyfish's analysis of 20M PRs across 1,000 companies found AI tool adoption rose from 22% to 90% median, correlating with ~2x PR throughput and 24% lower cycle time, but autonomous agents were under 2% production usage.
- Intel Xeon 6 + SGLang CPU-only MoE deployment (e.g., DeepSeek R1 671B) achieved 6–14x faster time-to-first-token and 2–4x faster time-per-output-token versus llama.cpp using AMX, multi-NUMA parallelism, and BF16/INT8/FP8.
- Intercom rebuilt around Fin in six weeks after GPT-3.5 with outcome pricing at 99 cents per resolved ticket, reaching 300% year-over-year growth and projected $100M ARR; Jimdo Companion reported 50% more first customer contacts and 40% more overall activity.
---
## iHeart Media — multi-agent incident response
**Covers:** iHeart Media case study on managing LLMs at production scale.

| Item | Detail from chunk |
|---|---|
| Scale | Vast digital media platform with billions of monthly requests on AWS |
| Problem | Slow manual triage, engineer burnout, tribal knowledge dependencies |
| Stack | AWS Bedrock Agent Core and Strands AI |
| Architecture | Coordinator agent delegates to specialized sub-agents; sub-agents use isolated context windows to deep-dive and return concise summaries |
| Outcomes | Incident triage time to 30–60 seconds; automated root cause analysis and safe remediation; systematically preserved institutional knowledge |

## Incident.io — AI SRE investigation
- Multi-agent system mimicking human reasoning; parallel searches across code changes, logs, and historical incidents.
- Generates findings, formulates hypotheses, asks clarifying questions via sub-agents.
- Presents actionable insights and recommendations in Slack within minutes; reduces response time and cognitive load.

## Indegene — social intelligence for life sciences
- Four-layer LLMOps architecture on Amazon Bedrock (fine-tuning, RAG, intelligent routing, guardrails) plus taxonomy-based query generator using medical terminology databases.
- Transforms unstructured social discussion into brand monitoring, adverse event detection, and competitive intelligence with regulatory compliance and improved time-to-insight.

## Infosys + AWS — multimodal RAG for oil and gas
| Item | Detail from chunk |
|---|---|
| Inputs | Text, images, charts, diagrams in complex technical documentation |
| Stack | Amazon Bedrock, OpenSearch Serverless |
| Techniques | Parent-child hierarchy chunking, hybrid search, multi-vector retrieval |
| Results | 92% retrieval accuracy; sub-2-second response times; 40–50% reduction in manual processing costs |

## INRIX for Caltrans — transportation safety
- 50 petabyte data lake plus Amazon Bedrock (Claude for RAG-based recommendations, Nova Canvas for AI-generated visualizations).
- Identifies high-risk locations for vulnerable road users and generates/visualizes safety countermeasures; design cycles from weeks to days.

## Instacart Maple — centralized batch LLM platform
- Handles millions of LLM prompts for catalog enrichment and search ranking; overcomes real-time API cost/limits.
- S3/Parquet storage, Temporal for fault tolerance, AI Gateway for multi-provider abstraction; manages batching, retries, provider-specific encoding for cost savings and scalable operations.

## Instacart grocery search — hybrid LLM augmentation
- Augmented query-to-category classifiers and query rewrite systems with LLM query understanding plus domain knowledge and user behavior data.
- Dual-serving: pre-computed results for common queries, real-time inference for long-tail ones.
- Results: 18 percentage point precision and 70 percentage point recall improvement for tail queries; fewer zero-result queries; more discovery engagement.

## Intel / Lmsys — CPU-only MoE deployment
- DeepSeek R1 (671B parameters) on Intel Xeon 6 as cost-effective GPU alternative; optimized SGLang with native CPU backend, Intel AMX, attention/MoE/multi-NUMA optimizations; BF16, INT8, FP8.
- Results: 6–14x faster time-to-first-token and 2–4x faster time-per-output-token compared to llama.cpp.

## Intercom Fin — pivot to AI-first agent business
- Built Fin in six weeks after GPT-3.5 launch; $100M investment; outcome-based pricing at 99 cents per resolved ticket; fixed unit economics from negative to profitable.
- Results: Fin's 300% year-over-year growth and projected $100M ARR.

## Intercom Finn Voice — voice support agent in 100 days
- Extends text-based Finn agent; STT-LM-TTS architecture with RAG, real-time APIs, existing telephony; addresses latency and response length; LLMOps for workflow integration, evaluation, internal tooling; cost savings and 24/7 availability.

## Intuit Assist on GenOS for TurboTax
- Serves 44 million annual tax returns; multi-model strategy (Claude for core explanations, GPT for Q&A); integrates proprietary tax engines via traditional and Graph RAG; guardrails separate explanations from calculations; multi-phase evaluation with human tax experts and LLM-as-judge for accuracy/compliance.

## Jefferies Equities — AI Trade Assistant
- On Amazon Bedrock with Titan embeddings and Strands agents; integrates into BI platform; generates SQL against GridGain in-memory database with deterministic Python-library visualizations for millions of fragmented trading records.
- Beta: 80% reduction in time on routine analytical tasks and high user adoption.

## Jellyfish — 20M PR analysis
| Item | Detail from chunk |
|---|---|
| Sample | 20 million pull requests from 1,000 companies |
| Adoption | Median AI coding tool adoption 22% to 90% |
| Correlated gains | ~2x PR throughput; 24% cycle time reduction without quality degradation |
| Architecture variance | Centralized systems 4x improvements; highly distributed architectures minimal impact from cross-repo context limits; autonomous agents under 2% production usage |

## JetBlue — DSPy for LLM pipelines
- For feedback classification and RAG chatbots; with Databricks Model Serving and Vector Search; automated prompt and in-context-example optimization against metrics.
- Result: 2x faster RAG chatbot deployment versus prior LangChain implementations; improved reliability/efficiency.

## Jimdo Companion — solopreneur business assistant
- LangChain.js and LangGraph.js orchestration, LangSmith observability; dashboard querying 10+ data sources plus tone-adaptive conversational assistant.
- Results: 50% increase in first customer contacts and 40% more overall customer activity.

## Komodo Health — healthcare analytics assistant
- Hybrid architecture where agentic supervisor routes to deterministic workflows or specialized sub-agents over proprietary medical events database; final outputs originate from database APIs to prevent hallucinations; balances flexibility with control and cost-efficiency.

## LangChain — five evaluation patterns for Deep Agents
- For stateful, multi-step production agents: bespoke test logic with custom assertions; single-step decision validation; full end-to-end turn testing; multi-turn conditional conversations; reproducible environments with API mocking; via LangSmith integrations for trajectory, output, and state-artifact assessment.

## LangChain docs chatbot — multi-agent rebuild
- Replaced vector-embedding retrieval (fragmented context, reindexing issues) with fast CreateAgent for simple queries and Deep Agent with specialized subgraphs for complex investigations; direct API access to docs/KB/codebase for iterative human-like search.
- Results: sub-15-second responses with precise citations; eliminated reindexing overhead; improved internal adoption for troubleshooting.

## LangChain LangSmith — LLMOps tooling
- Automated Insights discovering patterns/anomalies from millions of production traces; thread-based evaluations for multi-turn sessions; aims to move from informal testing to methodical production operations.
