> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# LLMOps in Production: 287 More Case Studies of What Actually Works

**In one sentence:** This Y–Z slice of the roundup shows production LLMOps wins coming from cost-optimized retrieval and pre-computation, human-in-the-loop automation, and continuous evaluation — from YouTube's bilingual recommender to Zalando's 20-minute evaluation loop and Zoro UK's DSPy attribute normalization.

## Key points
- YouTube built a "bilingual LLM" with Semantic IDs plus continuous pre-training for generative retrieval, requiring >95% cost reduction via offline inference to serve transformers at scale.
- Zalando's Multimodal LLM-as-a-Judge reaches human-comparable accuracy on query-product relevance using text plus visual data, processing 20,000 pairs in 20 minutes for continuous search monitoring.
- Zalando migrated 15 B2B apps from two legacy UI libraries with a GPT-4o Python tool at >90% accuracy and <$40 per repository, with human visual verification for hallucinations and design-system gaps.
- Zalando's Content Creation Copilot enriches ~50,000 attributes weekly at 75% accuracy via custom prompts plus a translation layer to internal codes, keeping copywriters as final authority.
- Zalando's multi-stage postmortem pipeline (Claude Sonnet 4, human-in-the-loop) cut datastore incident analysis from days to hours for 3x productivity and drove validation that prevented 25% of subsequent incidents.
- Zapier and Zectonal operationalize agents differently: Zapier uses a data flywheel with unit, trajectory, and A/B tests prioritizing user satisfaction; Zectonal ships a Rust single-binary function-calling monitor with Agent Provenance across OpenAI, Anthropic, and Ollama.
- Zillow, Zoom, Zoro UK, and ZenCity favor pre-computation and tiering: StreetEasy pre-generates FAQ answers and agent bios with Fair Housing guardrails, Zoom federates proprietary SLMs with frontier LLMs via AWS Bedrock/OpenSearch, Zoro UK routes Mistral 8B → GPT-4 with Python fallback across 3.5M products and 75,000 attribute types, and ZenCity pre-computes ML outputs for LLM agents serving millions of points daily.

---

## YouTube: bilingual LLM for recommendations

**Covers:** chunk lines 3–3

- Adapted Google's Gemini LLM for video recommendations by creating "Semantic IDs" to tokenize videos.
- Continuously pre-trained the model to understand both natural language and "this new video language."
- Uses generative retrieval to personalize recommendations, with significant quality improvements especially for cold-start scenarios and fresh content.
- Production at YouTube scale required over 95% cost reductions through optimizations like offline inference to overcome prohibitive serving costs of transformer models.

## Zalando: four production deployments

**Covers:** chunk lines 5–11

| Deployment | Mechanism | Numbers |
|---|---|---|
| Multimodal LLM-as-a-Judge for product retrieval evaluation | Auto-generates context-specific guidelines; assesses query-product relevance with textual and visual data; replaces human annotation | 20,000 query-product pairs in 20 minutes; human-comparable accuracy |
| Partner Tech UI migration tool (GPT-4o, Python) | Iterative prompt engineering and example-driven learning; migrates 15 B2B apps from two legacy UI libraries | >90% migration accuracy at <$40 per repository; human oversight for visual verification, design-system differences, hallucinations |
| Content Creation Copilot (OpenAI GPT models) | Custom prompt engineering plus translation layer mapping LLM output to internal attribute codes; human-in-the-loop | ~50,000 attributes enriched weekly at 75% accuracy |
| Datastore postmortem pipeline (incl. Claude Sonnet 4) | Multi-stage summarize → classify → theme-identification with human-in-the-loop; surfaces misconfigurations and capacity issues | Days → hours; 3x productivity; automated change validation prevented 25% of subsequent datastore incidents |

## Zapier: AI Agents platform evaluation

**Covers:** chunk lines 13–13

- Platform for non-technical users; production challenge is non-determinism of AI and user behavior.
- "Data flywheel" for continuous improvement: comprehensive instrumentation plus explicit and implicit feedback collection.
- Hierarchical evaluation framework: unit tests, trajectory evaluations, and A/B tests, prioritizing real user satisfaction over laboratory metrics.

## Zectonal: Rust agentic data-quality framework

**Covers:** chunk lines 15–15

- Rust-based, single-binary multimodal data-quality monitoring; replaces traditional rules with LLM function tool calling to detect defects and anomalies.
- Supports OpenAI, Anthropic, Ollama; cloud or on-premise operation.
- Includes "Agent Provenance" for audit trails of agent decisions, addressing enterprise security, performance, and transparency.

## ZenCity: government feedback synthesis

**Covers:** chunk lines 17–17

- Synthesizes social media, surveys, and 311 requests for non-technical officials.
- Multi-layered architecture: custom ML for sentiment/topic modeling, pre-computed data for LLM efficiency, LLM-driven agents with MCP servers for on-demand queries and automated personalized briefs (e.g., budget planning).
- Processes millions of data points daily with cited insights and multi-tenancy security.

## Zillow: StreetEasy features and user memory

**Covers:** chunk lines 19–21

- StreetEasy "Instant Answers": pre-generated property FAQ responses using BERTopic for topic modeling and chain-of-thought prompting for accuracy and cost-efficiency.
- StreetEasy "Easy as PIE": personalized agent bio summaries from agent history and user preferences for agent-buyer matching.
- Both prioritize data quality, ethical AI with Fair Housing guardrails, and scalable pre-computation.
- Separate AI-driven user memory system for real-estate discovery: dual-pipeline (batch for stable long-term preferences + real-time streaming for transient signals) with preference profiles, recency weighting, affordability models, and embeddings for search, recommendations, and notifications.

## Zoom AI Companion 3.0

**Covers:** chunk lines 23–23

- Agentic system for meeting intelligence and productivity automation; turns conversations into planned and executed outcomes.
- Federated AI architecture: proprietary SLMs for prompt enrichment and cost/latency optimization plus third-party frontier LLMs via AWS Bedrock, on AWS microservices with OpenSearch for RAG.
- Multi-agent workflows for cross-meeting analysis and intelligent scheduling.

## Zoro UK: DSPy attribute normalization

**Covers:** chunk lines 25–25

- 3.5 million products; 300+ suppliers; 75,000 attribute types; inconsistent attributes intractable manually.
- Two-tier production system: Mistral 8B classifies attributes for sorting type, routing complex semantic sorting to GPT-4, with Python fallback for simple cases.
- DSPy automated prompt optimization and provided LLM agnosticism; improved discoverability via logically ordered attributes.

## Roundup footer (no new case facts)

**Covers:** chunk lines 27–83

- Chunk tail contains only tags (`llmops-database LLMOps genai agents evaluation`), author line (Alex Strick van Linschoten), prev/next navigation, related-post dates (July 17, 2025; December 19, 2025), and newsletter/orchestration boilerplate — no additional case-study claims.
