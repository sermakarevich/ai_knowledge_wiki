[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Google DeepMind - Google DeepMind launched
**In one sentence:** This chunk covers Google DeepMind's Anti-gravity agent platform and Gemini 2.5 Flash interleaved image generation alongside G–I production cases (Boti, Gradient Labs, H2O.ai, Handmade.com, Harman, Harvey, HoneyBook, HubSpot, Huron, iFood) with concrete LLMOps numbers on latency, accuracy, cost, and scale.
## Key points
- Google DeepMind launched Anti-gravity, an agent-first development platform on Gemini 3 Pro with multi-surface orchestration (AI editor, agent-controlled browser, central agent manager) and "artifacts" for output organization and asynchronous human feedback, which hit capacity constraints post-launch.
- Google DeepMind integrated native image generation into Gemini 2.5 Flash with "interleaved generation" maintaining full multimodal context, enabling pixel-perfect editing and consistent characters in ~13 seconds, evaluated via human preference plus proxy metrics like text rendering quality and real user failures added to benchmarks.
- Buenos Aires' Boti assistant (LangGraph + Amazon Bedrock) uses custom guardrails and reasoning retrieval with comparative summaries and LLM disambiguation to reach 98.9% top-1 retrieval accuracy across 3 million monthly conversations.
- H2O.ai (Kubernetes + AWS EBS) cut storage from 2 petabytes at 25% utilization to under 1 petabyte at 80% utilization via Datafi autonomous scaling with Terraform/GitOps, while Harman cut 30,000 SAP ABAP object docs from 15 months to 2 months (6–7x, >70% cost reduction) with Bedrock + Q Developer + Claude.
- Gradient Labs (Cloud Run + Temporal) traced crashes to an oversized Temporal workflow cache, and fixing it broke crash-triggered auto-scaling causing higher agent latency; iFood's Ailo cut P95 latency from 30s to 10s via context management, tool renaming, and domain tools.
- Harvey shows legal LLMOps at scale: Deep Research API integrated in 12 hours via Workflow Engine, billions of prompt tokens daily with weighted endpoint selection + Redis rate limiting, sub-2-second latency on 15 million embeddings with 91% preference over ChatGPT, and >95% citation-verification accuracy.
- HoneyBook (+36% trial-to-paid), HubSpot (remote stateless MCP server in Java Dropwizard in under four weeks for 250,000+ businesses), Handmade.com (60,000+ items, 1M embeddings, sub-one-hour listings), and Huron (10,000 notes weekly at 90% accuracy) demonstrate RAG, MCP, and Bedrock production patterns.
---
## Google DeepMind — Anti-gravity agent-first platform
**Covers:** Google DeepMind launched Anti-gravity

- Agent-first AI development platform leveraging Gemini 3 Pro for complex, long-running software tasks.
- Multi-surface orchestration across AI editor, agent-controlled browser, and central agent manager.
- Introduced "artifacts" as dynamic primitives for agent output organization and asynchronous human feedback.
- Developed through tight research-product feedback loop.
- Faced immediate capacity constraints post-launch despite advanced LLMOps design.

## Google DeepMind — Native image generation in Gemini 2.5 Flash
**Covers:** Gemini 2.5 Flash interleaved generation

- Native image generation directly in Gemini 2.5 Flash enabling "interleaved generation" where model maintains full multimodal context across turns for iterative refinement.
- Allows pixel-perfect editing and consistent character rendering across poses.
- Images generated in approximately 13 seconds.
- Production challenges addressed via multi-faceted evaluation combining human preference with proxy metrics like text rendering quality.
- Systematically incorporating real user failure cases into benchmarks.

## Government of the City of Buenos Aires / B — Boti assistant
**Covers:** Boti WhatsApp assistant

| Mechanism | Detail |
|---|---|
| Stack | LangGraph and Amazon Bedrock |
| Guardrails | Custom input guardrails |
| Retrieval | Reasoning retrieval generating comparative summaries + LLM-based disambiguation for similar procedures |
| Accuracy | 98.9% top-1 retrieval accuracy |
| Scale | 3 million conversations monthly |
| Localization | Culturally localized responses for government procedures |

## Gradient Labs — Temporal cache and Cloud Run scaling
**Covers:** Cloud Run + Temporal incident

- Deployed on Google Cloud Run with Temporal workflows.
- High memory usage and container crashes traced to oversized Temporal workflow cache; resolved by tuning cache parameters.
- Fix inadvertently caused auto-scaling issues: Cloud Run scaling previously triggered by crashes now under-provisioned resources, leading to increased agent latency.

## Groq / NVIDIA / AMD / Lambda — Infrastructure panel
**Covers:** Panel on agent infrastructure

- Requirements: extremely low latency, high token generation, diverse infrastructure spanning edge to cloud.
- Shift from training-centric to inference-centric hardware.
- Advocacy for specialized efficient architectures, smaller distilled models, full-stack engineering, and task-specific evaluation.

## H2O.ai — Storage overprovisioning fix
**Covers:** Kubernetes + AWS EBS storage

| Before | After |
|---|---|
| 2 petabytes at 25% utilization, high cost/inefficiency | Under 1 petabyte at 80% utilization, improved performance |
| Solution: Datafi autonomous storage management, dynamically scales EBS volumes without downtime, integrates with Terraform and GitOps workflows |  |

## HackAPrompt / LearnPrompting — LLM security foundations
**Covers:** Sandra Fulof / LearnPrompting / HackAPrompt

- LearnPrompting provided systematic prompt-engineering education; HackAPrompt created first AI red teaming competition platform.
- Collected 600,000 attack prompts that became industry standard dataset.
- Revealed ineffectiveness of traditional prompt-based defenses against prompt injection, probabilistic nature of LLM security, need for continuous red teaming and model-specific optimization.

## Handmade.com — Product description automation
**Covers:** 60,000+ items pipeline

| Item | Detail |
|---|---|
| Problem | 60,000+ unique items, 10 hours manual effort weekly |
| Stack | Amazon Bedrock with Anthropic Claude 3.7 Sonnet (multimodal), Amazon Titan Text Embeddings V2, Amazon OpenSearch Service |
| Pattern | RAG with 1 million existing product embeddings + persona-based prompt engineering |
| Outcome | Reduced manual processing, improved quality, sub-one-hour listing times |

## Harman International / Axfood — SAP documentation
**Covers:** 30,000 SAP ABAP objects

| Item | Detail |
|---|---|
| Stack | AWS Bedrock and Amazon Q Developer with Anthropic Claude models |
| Task | 30,000 poorly documented custom SAP ABAP objects during S/4HANA migration |
| Method | Iterative prompt engineering to structured multi-tier docs for business/functional/technical stakeholders |
| Outcome | Timeline from 15 months to 2 months, 6–7x speed improvement, over 70% cost reduction |

## Harvey — Deep Research API in 12 hours
**Covers:** Workflow Engine integration

- Integrated OpenAI's Deep Research API within 12 hours of release.
- Enabled by AI-native architecture with modular Workflow Engine for orchestrating agent behavior and composing AI building blocks.
- Uses AI-assisted development, transparency features like "thinking states" and robust citation systems.

## Harvey — Centralized orchestration at billions of tokens daily
**Covers:** Model orchestration infrastructure

- Processing billions of prompt tokens daily across multiple models.
- Centralized Python library for model orchestration with intelligent endpoint selection (weighted algorithms), Redis-backed distributed rate limiting, proxy service for secure developer access.
- Comprehensive observability and parallel deployments for availability, performance, cost tracking.

## Harvey — Enterprise RAG across 45 countries
**Covers:** LanceDB Enterprise legal RAG

| Item | Detail |
|---|---|
| Scope | Sensitive legal documents across 45 countries, privacy/compliance priority |
| Store | LanceDB Enterprise, decentralized isolation in customer-controlled buckets |
| Scale | Sub-2-second latency for 15 million embeddings |
| Outcome | Tax AI Assistant outperforming ChatGPT by 91% preference, with domain-expert collaboration |

## Harvey — Three-pillar evaluation
**Covers:** Legal AI evaluation strategy

- Combines direct expert-led reviews with automated pipelines for continuous monitoring and rapid iteration.
- Knowledge Source Identification system achieving over 95% accuracy in citation verification using custom embeddings and LLM matching.
- Dedicated data service for secure, versioned evaluation data.

## Harvey — Word Add-In and multimodal lakehouse
**Covers:** Document-wide editing + large-scale RAG

- Word Add-In for AI-powered document-wide editing of 100+ page legal documents via single query; reversible mapping from OOXML to natural language; orchestrator-subagent architecture decomposing tasks into bounded chunks to overcome long-context limits.
- Large-scale RAG with LanceDB for small uploads to tens of millions of documents; AI-native multimodal lakehouse with LanceDB format for storage and GPU indexing of billions of vectors; strict evaluation/security/privacy standards.

## HoneyBook — Onboarding agent
**Covers:** SMB CRM onboarding

- Replaced static questionnaire with personalized conversational experience.
- Uses RAG with dynamic retrieval modes, action-execution tools for tailored contracts/invoices, explicit-goal conversation management on Temporal infrastructure with custom tool strategies.
- Result: 36% increase in trial-to-paid subscription conversion rates.

## HubSpot — MCP servers for CRM
**Covers:** Two MCP entries (stateless server + ChatGPT integration)

- Remote, stateless Model Context Protocol (MCP) server as Java Dropwizard microservice for ChatGPT-style agents to access CRM data for millions of users; extended Java MCP SDK for HTTP streaming; integrated existing REST APIs; OAuth 2.0 auth and permission mapping; delivered in under four weeks; read-only; natural-language CRM analytics.
- First production-ready CRM integration for ChatGPT: in-house remote MCP server (Java/Dropwizard) democratizing access for over 250,000 businesses; OAuth user-level permissions; distributed service discovery for automatic tool registration; custom query DSL for reliable CRM search; custom Streamable HTTP support for stateless infrastructure.

## Huron Consulting Group — Healthcare feedback analysis
**Covers:** Bedrock + Nova for patient experience

| Item | Detail |
|---|---|
| Stack | Amazon Bedrock and Nova LLM in AWS architecture |
| Task | Sentiment analysis on patient rounding notes + insights from business operations text |
| Scale | Over 10,000 notes weekly with 90% accuracy |
| Outcome | Real-time intervention for dissatisfaction, scalable revenue-opportunity identification |

## iFood — Ailo food ordering agent
**Covers:** Ailo multi-agent-like system

- AI-powered ordering agent for millions of users in Brazil across app and WhatsApp; combats decision paralysis via hyperpersonalized recommendations and autonomous actions (applying coupons, managing carts).
- Multi-agent-like architecture with domain-specific tools and sophisticated context management.
- Reduced P95 latency from 30s to 10s; addressed prompt bloat by improving tool naming; multi-layered evaluation including natural language scenario testing.

**Covers:** Google DeepMind case study on its launched production effort (chunk 09-google-deepmind-google-deepmind-launched, G–I range through iFood).
