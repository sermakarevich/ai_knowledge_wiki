> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Ragas — Evaluation-Driven Development for LLM Applications
**In one sentence:** This chunk details Ragas' evaluation-driven development methodology for moving from subjective "vibe checks" to data-driven LLM improvement via dataset curation, human annotation, LLM-as-judge scaling, error analysis and structured experimentation, alongside production cases from Railway, Ramp, Ref, Relevance AI, Rest, Rio Tinto, Ripple, Rippling, Riskspan, Robinhood Markets and Rocket Companies covering self-healing infrastructure, MCP/SQL querying, agentic analytics, RAG classification, expense automation, sales agents, sleep coaching, hybrid RAG, multi-agent troubleshooting and LLMOps platforms.
## Key points
- Ragas prescribes evaluation-driven development — dataset curation, human annotation, scaling with LLM-as-judge systems, error analysis and structured experimentation — to replace slow subjective human review and "vibe checks" with continuous feedback loops that improve performance and user satisfaction.
- Railway built autonomous infrastructure monitoring and self-healing that gathers metrics and logs via durable workflows for LLM diagnostic plans, which an OpenCode agent turns into pull requests with code fixes to automate remediation rather than just alerting.
- Ramp pivoted MCP spend-querying from direct API exposure to a local in-memory SQLite database plus ETL pipeline where Claude generates SQL, enabling querying of tens of thousands of transactions with significantly reduced token usage; Ramp Research on dbt/Looker/Snowflake via Slack processed over 1,800 questions from 300 users in six weeks for 10–20x data-question volume.
- Ramp standardized industry classification with in-house RAG constrained to valid NAICS codes using embeddings retrieval plus two-prompt/two-stage LLM selection, achieving up to 60% retrieval improvement and 5–15% fuzzy-accuracy gain with auditability; its multimodal RAG transaction-correction agent handles nearly 100% of requests in under 10 seconds with 99% classification improvement, cutting cost from hundreds of dollars to cents per request.
- Ramp's expense-approval agents build trust via explainable reasoning with verifiable citations, categorical "Needs Review" uncertainty handling (Approve/Reject/Needs Review) instead of confidence scores, user-configurable autonomy and collaborative context management, now autonomously handling over 65% of expense approvals.
- Relevance AI uses DSPy-powered self-improving sales-email agents with human-approved outputs feeding training data, achieving 80% human-quality emails and 50% reduction in development time at 1–2 second latency via caching/parallelism evaluated with semanticF1; Riskspan cut private-credit deal analysis from 3–4 weeks to 3–5 days at under $50 per deal (90x cost cut, 10x scalability) with Claude plus RAG-generated waterfall-model code.
- Rio Tinto's hybrid RAG on Amazon Bedrock (vector search plus knowledge graphs) retrieved significantly more relevant documents with higher context quality and entity recall than vector-only RAG; Ripple's AWS multi-agent platform on Bedrock plus Neptune Analytics graph-based RAG and CloudWatch shrinks XRP Ledger log investigations from 2–3 days over petabytes to minutes, while Robinhood's hierarchical tuning (prompt, trajectory, LoRA) cut CX AI latency over 50% from 3–6s to under 1s at quality parity.
---
## Ragas — evaluation-driven development
**Covers:** chunk lines 3–3

- Problem: AI engineers lack objective evaluation frameworks and rely on slow, subjective human review.
- Solution: evaluation-driven development encompassing dataset curation, human annotation, scaling with LLM-as-judge systems, error analysis, and structured experimentation.
- Outcome mechanism: move from subjective "vibe checks" to data-driven improvements, enhancing performance and user satisfaction through continuous feedback loops.

## Railway — autonomous monitoring and self-healing
**Covers:** chunk lines 5–5

- Detects production issues like memory leaks or slow queries.
- Leverages durable workflows to gather observability data (metrics, logs), which LLMs analyze to generate diagnostic plans.
- An OpenCode agent uses plans to automatically create pull requests with proposed fixes, aiming to automate incident remediation rather than just alerting.

## Ramp — MCP spend querying, agentic analytics, RAG classification and expense agents
**Covers:** chunk lines 7–23

- MCP server for natural-language querying of business spend data, initially exposing API directly to Claude; pivoted to SQL-based architecture with local in-memory SQLite database and ETL pipeline to handle large datasets, context-window limits and high token usage, allowing Claude to query tens of thousands of transactions by generating SQL.
- Agentic Ramp Research in Slack with programmatic tools over dbt, Looker and Snowflake combining structured metadata with domain documentation: processed over 1,800 questions from 300 users in six weeks, increasing data question volume by 10–20x.
- In-house RAG for NAICS industry classification with embeddings retrieval and LLM final prediction constrained to valid NAICS outputs via sophisticated two-prompt / two-stage approach: up to 60% improvement in retrieval, 5–15% in fuzzy accuracy, plus auditability and consistency for compliance, risk and sales targeting.
- Multimodal RAG transaction-correction agent combining transaction details, receipt images / computer vision, user memos/input with dual-strategy embedding retrieval under strict guardrails / robust guardrails plus "LLM as judge" evaluation: handles nearly 100% of requests in under 10 seconds, achieving 99% classification improvement rate, reducing operational costs from hundreds of dollars to cents per request.
- Expense-management agents prioritizing trust: explainable reasoning with verifiable citations / transparent explanations linked to policy documents, categorical uncertainty via "Needs Review" state / three-tier Approve/Reject/Needs Review instead of confidence scores, user-configurable autonomy via workflow builder / user-controlled autonomy and collaborative context management with user-editable policies, progressive trust-building deployment and robust evaluation; now autonomously handles over 65% of expense approvals.
- FastMCP variant restates the SQLite evolution and notes ongoing challenges with latency and reliability in production LLM systems.

## Ref — commercial MCP documentation search
**Covers:** chunk lines 25–25

- Commercial MCP server providing precise documentation search for AI coding agents via RAG pipeline with Turbopuffer and expensive web-crawling layer for continuous updates.
- Credit-based pricing ($0.009/search, $9/month minimum for 1,000 credits) covering variable search plus fixed indexing costs.
- Scaled to thousands of weekly users and hundreds of paying subscribers.

## Relevance AI — DSPy self-improving sales agents
**Covers:** chunk lines 27–27

- DSPy-powered self-improving agents for outbound sales email generation with human-in-the-loop where human-approved outputs update DSPy training data.
- DSPy optimizers refine prompts dynamically, achieving 80% human-quality emails and 50% reduction in agent development time.
- Caching and parallel processing for 1–2 second response times; evaluated with semanticF1 scores.

## Rest — AI sleep coach for CBTI
**Covers:** chunk lines 29–29

- Delivers Cognitive Behavioral Therapy for Insomnia (CBTI) protocol addressing high costs and long waitlists.
- Uses OpenAI GPT-4 primarily voice-first via Vapi, with RAG, multi-layered memory for personalization, and dynamic agenda generation for an 8-week program.
- Iterative error analysis plus domain-expert feedback; voice became preferred modality.

## Rio Tinto — hybrid RAG knowledge assistant
**Covers:** chunk lines 31–31

- GenAI knowledge assistant for mining technical training on Amazon Bedrock.
- Hybrid RAG integrating vector search with knowledge graphs to overcome vector-only limits.
- Retrieved significantly more relevant documents with higher context quality and entity recall with greater consistency than vector-only.

## Ripple — multi-agent XRP Ledger troubleshooting
**Covers:** chunk lines 33–33

- AI multi-agent platform on AWS automating monitoring/troubleshooting of decentralized XRP Ledger, replacing 2–3 days per incident of C++ experts analyzing petabytes of logs.
- Uses Amazon Bedrock, Neptune Analytics for graph-based RAG on C++ code, and CloudWatch orchestrating specialized agents to correlate code and logs.
- Transforms multi-day investigations into conversational insights in minutes.

## Rippling — enterprise HR/IT/finance agents
**Covers:** chunk lines 35–35

- Deploying production AI agents across HR, IT and finance for payroll troubleshooting, sales briefing and complex workflows.
- Evolved from summarization to flexible deep-agent architectures using LangChain and LangSmith for development, orchestration and tracing.
- Handles nuanced context-dependent queries while maintaining enterprise-grade reliability.

## Riskspan — private-credit deal automation
**Covers:** chunk lines 37–37

- GenAI on AWS with Claude LLM and RAG automating analysis of complex private-credit deals from unstructured documents.
- Dynamically generates executable code for investment waterfall modeling, replacing 3–4 week manual process.
- Reduced processing to 3–5 days, cut per-deal costs 90x to under $50, achieved 10x scalability.

## Robinhood Markets — hierarchical-tuning LLMOps platform
**Covers:** chunk lines 39–39

- LLMOps platform for financial AI agents with hierarchical tuning (prompt, trajectory, LoRA fine-tuning) balancing cost, quality and latency for support and content generation.
- Supported by stratified data creation and multi-layer evaluation.
- CX AI agent achieved over 50% latency reduction (from 3–6s to under 1s) while maintaining quality parity with larger frontier models.

## Rocket Companies — unified data foundation for agentic AI
**Covers:** chunk lines 41–41

- Consolidated 10+ petabytes from 12+ OLTP systems into S3 data lake with Apache Iceberg.
- Supports 210+ production ML models and agentic AI with natural-language to SQL over governed data products.
- Reduced mortgage approval times; 20% increase in refinance pipeline and 3x recapture rate.
