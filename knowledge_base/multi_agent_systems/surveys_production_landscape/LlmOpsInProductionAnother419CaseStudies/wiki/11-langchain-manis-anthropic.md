[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Langchain / Manis / Anthropic - L-range production cases (Lexbe to Manus AI)
**In one sentence:** This Lexbe-to-Manus slice shows production LLMOps converging on orchestrating rapidly improving foundation models via context engineering (reduce, offload, isolate), workload-matched orchestration (RAG, workflows vs. agents, multi-agent supervision), and continuous tracing, user feedback, and evolving eval sets to hit concrete recall, latency, throughput, and cost targets.
## Key points
- LLMOps has shifted from model training to orchestrating rapidly improving foundation models, requiring continuous rearchitecture per the "Bitter Lesson" and systems built for rapid change.
- Context engineering uses reduce, offload, and isolate techniques to manage token usage and cost and prevent context degradation; Manus offloads tool outputs to a VM sandbox filesystem with file-based retrieval, layered action space, and reversible compaction before irreversible structured summarization for KV-cache efficiency.
- Manus AI favors context engineering on frontier models over fine-tuning, using KV-cache optimization, logit masking for tool management, the file system as externalized persistent context, and task recitation to prevent goal drift.
- Workflows suit predictable tasks while agents suit open-ended problems; examples include Linear's intent classification plus deterministic code with LLM reserved for generation, and LinkedIn's supervisor pattern with four specialized agents plus memory isolation, tool safety validation, and complexity-based routing.
- Evaluation for non-deterministic LLMs relies on robust tracing, user feedback, and continuously evolving evaluation sets rather than static benchmarks.
- Measured production wins include Lexbe Pilot 90% recall over 100k-1M+ documents after eight months including reranker work, LinkedIn n-gram speculative decoding at 4x throughput and 66% lower P90 latency on 1,000+ token outputs, Hiring Assistant 48% lower application review time and 69% higher InMail acceptance, and MAG 99% absence-reporting consistency with 90% lower recording time for 9,000 staff.
- High-throughput serving and cost control are explicit: LinkedIn vLLM across thousands of hosts for 50+ apps at thousands of QPS and sub-600ms p95 delivered ~10% TPS gains and 60+ GPU savings on specific workloads; Brew XL distilled 150B to production 3B via pruning, mixed-precision quantization, and attention sparsification; LiftOff found self-hosting DeepSeek-R1 1.5B-16B at $414/month for one g5g.2xlarge not cost-effective vs $20/user/month SaaS.
---
## Langchain / Manis / Anthropic - framing
**Covers:** Chunk header / framing paragraph

| Mechanism | Detail from chunk |
|---|---|
| Shift | From model training to orchestrating rapidly improving foundation models |
| Driver | "Bitter Lesson" necessitating continuous system rearchitecture |
| Context engineering | Techniques named reduce, offload, isolate to manage token usage, cost, prevent context degradation |
| Architecture choice | Workflows for predictable tasks; agents for open-ended problems |
| Evaluation | Robust tracing, user feedback, continuously evolving evaluation sets rather than static benchmarks |
| Requirement | Systems built for rapid change |

## Lexbe - Lexbe Pilot for legal document Q&A
**Covers:** Lexbe entry

| Item | Detail from chunk |
|---|---|
| Product | Lexbe Pilot, AI-powered Q&A assistant for legal document review |
| Problem | Analyze massive collections (100k-1M+) where traditional search is insufficient |
| Architecture | RAG-based LLMOps on Amazon Bedrock; Titan Text v2 for embeddings; OpenSearch for indexing; Sonnet 3.5 for generation; deployed via AWS Fargate |
| Optimization | Eight-month iterative optimization process, including reranker technology |
| Outcome | 90% recall rate; deep automated inference and comprehensive report generation across multilingual documents |

## LexMed - legal/medical analysis and hearing audits
**Covers:** LexMed entry

- Automates legal document analysis and hearing transcription for Social Security disability law using LLMs and RAG.
- Analyzes thousands of pages of medical records to map clinical findings to regulatory requirements using "mega prompts".
- Audits administrative hearings by transcribing and using function calling to cross-reference vocational expert testimony against job databases, identifying procedural errors and outdated job suggestions.

## LiftOff LLC - self-hosting DeepSeek-R1 evaluation
**Covers:** LiftOff LLC entry

| Item | Detail from chunk |
|---|---|
| Setup | Self-hosted DeepSeek-R1 models (1.5B-16B) on AWS EC2 GPU instances using Docker, Ollama, and OpenWeb UI |
| Goal | Evaluate replacing commercial AI services |
| Findings | Technically deployable; larger models faced significant memory, stability, and performance issues with longer contexts, requiring extensive tuning and quantization |
| Economics | $414/month for a single g5g.2xlarge instance vs $20/user/month for SaaS; self-hosting not cost-effective for startup scale; commercial LLMs a superior value proposition |

## Linear - Slack-integrated agent with deterministic guardrails
**Covers:** Linear entry

- Slack-integrated LLM agent for issue creation and data querying; addressed LLM accuracy and context management within platform constraints.
- Implemented early intent classification to route requests to specialized subsystems and provided localized conversation context.
- Programmatically handled complex business logic and formatting, reserving the LLM for generative tasks like summarization.
- Claimed effect: improved issue creation accuracy, response times, and overall reliability by leveraging LLM strengths while mitigating weaknesses with deterministic code.

## LinkedIn - inference, multi-agent, platform, serving, and foundation-model cases
**Covers:** Six LinkedIn entries

| Case | Architecture / mechanism | Numbers from chunk |
|---|---|---|
| Hiring Assistant latency | n-gram speculative decoding in vLLM serving stack; drafts and verifies multiple tokens in parallel; leverages structured/repetitive outputs | 1,000+ token outputs; 4x higher throughput; 66% reduction in P90 end-to-end latency; no degradation in output quality |
| Hiring Assistant multi-agent | Supervisor pattern with four specialized agents for recruiting workflow; memory isolation for multi-user contexts; tool discovery and safety validation for destructive actions; complexity-based request routing for GPU usage | Operational/scaling focus; no separate metric in this entry |
| Hiring Assistant product | Orchestrates workflows, maintains conversational memory, reasons over diverse sources including external ATS; transparency mechanisms and human-in-the-loop; curated rollout and continuous learning from user signals | 48% reduction in application review time; 69% increase in InMail acceptance rates |
| GenAI agent platform | Extended GenAI platform; gRPC for agent definitions; central skill registry; messaging system for multi-agent orchestration; LangGraph; OpenTelemetry and LangSmith observability; experiential memory; security measures | Supports complex long-running tasks with human oversight; autonomous and semi-autonomous workflows |
| vLLM at scale | vLLM across thousands of hosts for 50+ GenAI apps (e.g., Hiring Assistant, AI Job Search); five-phase evolution; PagedAttention; `--num-scheduler-steps` and `ENABLE_PREFIX_CACHING`; re-architected for OpenAI-compatible API | Thousands of QPS; sub-600ms p95 latency; ~10% TPS improvements; over 60 GPU savings for specific workloads |
| Brew XL recommendations | 150B parameter foundation model "Brew XL" unifying fragmented recommenders; "promptification" converting user data into LLM-processable prompts; multi-stage pruning, mixed precision quantization, attention sparsification to production models (e.g., 3B) | High QPS and sub-second latency; zero-shot generalization for new tasks; improved cold-start user performance |

## Loblaws - Alfred agentic orchestration layer
**Covers:** Loblaws entry

- Alfred, a production-ready agentic orchestration layer for e-commerce and retail platforms.
- Template-based architecture using LangGraph, FastAPI, and GCP, integrating 50+ internal APIs via Model Context Protocol (MCP).
- Enables rapid deployment of conversational commerce applications with built-in security, privacy, observability, and cost management; addresses moving agent prototypes to enterprise production.

## Loka / Domo - domain agentic systems
**Covers:** Loka / Domo entry

- Loka's Advanced Drug Discovery Assistant (ADA) integrates specialized models (e.g., AlphaFold, ESM) with external databases (KEGG, STRING DB) to automate workflows like protein folding and molecular docking.
- Domo implements agentic systems for real-time business intelligence (e.g., call center optimization, financial analysis) with multi-source data integration and human-in-the-loop oversight.

## London Stock Exchange Group / LSEG - surveillance and curation
**Covers:** Two LSEG entries

| Case | Detail from chunk |
|---|---|
| Surveillance Guide | Amazon Bedrock + Anthropic Claude Sonnet 3.5 to automate analysis of 250,000 RNS articles for price sensitivity; two-stage classification architecture with prompt engineering for explainability and conservative decision-making; 100% precision on non-sensitive news and 100% recall on price-sensitive content on evaluation dataset; reduced analyst workload, enhanced regulatory compliance |
| Risk Intelligence / WorldCheck | Generative AI on AWS Bedrock to accelerate content curation for WorldCheck financial crime platform processing thousands of global sources; phased LLMOps maturity model from prompt-only summarization/entity extraction to RAG and multi-agent orchestration with human-in-the-loop validation; reduced curation time from hours to minutes |

## Lucid Motors - finance agents in 10 weeks
**Covers:** Lucid Motors entry

- Rapidly deployed agentic AI across finance using AWS Bedrock and PWC's Agent OS to prepare for growth.
- In 10 weeks developed 14 proof-of-concept use cases integrating SAP, Redshift, and Salesforce for real-time predictive analytics (demand forecasting, investor insights, operational efficiency).

## Luna - Jira analytics lessons
**Covers:** Luna entry

- AI-powered Jira analytics using GPT-4 and Claude 3.7 to extract insights, track progress, and predict delays.
- Lessons: prioritize data quality over prompt engineering; pre-process temporal context due to LLM "time blindness"; temperature 0.2-0.3 for balanced analytical judgment.
- Improvements: chain-of-thought reasoning, constraining output scope, explicitly prompting reasoning models, counteracting the "yes-man" bias for critical analysis.

## Manchester Airports Group - absence reporting agents
**Covers:** MAG entry

- Agentic AI using Amazon Bedrock Agent Core Runtime to automate unplanned absence reporting and shift management for 9,000 airport staff.
- Multi-agent solution with text and speech interfaces; authenticates users, classifies absence types, updates HR/rostering systems; replaced manual processes and third-party helplines.
- Outcomes: 99% consistency in absence reporting; 90% reduction in recording time; significant cost savings.

## Manus / Manus AI - context engineering for long-running agents
**Covers:** Two Manus entries

| Entry | Mechanisms from chunk |
|---|---|
| Manus | Full virtual machine sandbox to offload tool outputs and other context to file system; file-based retrieval; layered action space for tool management; staged reduction prioritizing reversible compaction before irreversible structured summarization; manages token limits and optimizes KV cache efficiency while maintaining performance |
| Manus AI | Production agent leveraging context engineering on frontier models instead of fine-tuning; KV-cache optimization for cost efficiency; tools via logit masking to preserve cache; file system as externalized persistent context; task recitation to maintain focus and prevent goal drift |

**Covers:** 11-langchain-manis-anthropic chunk (Lexbe through Manus AI); plan page 11-langchain-manis-anthropic.md covers LangChain / Manus / Anthropic entries and their production patterns.
