[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Vellum — Natural Language Agent Builder and V–Y Production Cases
**In one sentence:** Vellum's natural-language agent builder plus V-to-Y production cases show LLMOps working through high-level tool abstractions, pragmatic testing, execution monitoring, and domain-specific architectures that cut time, automate workflows, and scale to production.
## Key points
- Vellum built an LLM that creates other LLM-based agents from conversational descriptions, using high-level tool abstractions to minimize errors, combined qualitative plus rigorous testing, and comprehensive execution monitoring for iterative improvement.
- Veradigm integrated AWS HealthScribe and HealthLake into Practice Fusion EHR processing 60 million annual visits, saving ~2 hours daily on documentation with 65% no-training adoption toward zero-edit notes.
- Vercel deployed three internal agents — lead processing with Salesforce/Slack, anti-abuse cutting moderation time by 59%, and natural-language SQL analyst — by targeting "boring, repetitive" tasks via Vercel AI SDK with human-in-the-loop.
- Volkswagen Group Services with AWS cut marketing content time from weeks to minutes using LLMs for prompt enhancement plus fine-tuned diffusion (DreamBooth, LoRA) on proprietary imagery including CAD digital twins, with vision-language models checking component accuracy and brand compliance.
- Western Union converted 53,000 COBOL lines to Java in 1.5 hours and halved timelines while Unum did a 3-month COBOL-to-cloud migration (vs. 7 years) and eliminated 7,000 annual manual hours, via composable agentic transformation on AWS Transform with Accenture and Pega.
- Wakam pivoted from in-house RAG to a commercial agent platform with dual-layer permissions, empowering employees to build 136 agents to reach 70% adoption and 50% reduction in legal contract analysis time within two months.
- Wipro PARI automated PLC ladder-text generation from requirements via Amazon Bedrock with Anthropic Claude, cutting generation from 3–4 days to ~10 minutes per query with 85% average validation completion and 5,000 work-hours saved under IEC 61131-3 compliance.
- Yahoo! Finance on AWS Bedrock Agent Core built a supervisor-subagent financial research/QA system over SEC filings and market data with RAG, tool calling, async execution and Bedrock Guardrails, at 2–5 cents per query and 5–50 seconds latency with hybrid human/AI evaluation.
---
## Vellum — natural language agent builder
**Covers:** Vellum paragraph in chunk 21

Vellum developed a natural language agent builder, an LLM that creates other LLM-based agents from conversational descriptions, democratizing agent development beyond traditional coding or visual interfaces. Key LLMOps practices include designing high-level tool abstractions to minimize agent errors, employing a pragmatic testing strategy combining qualitative and rigorous methods, and leveraging comprehensive execution monitoring to iteratively improve agent performance. The system also enhances user experience by parsing agent-generated structured text into interactive UI elements and offers flexible deployment options like SDK code, API endpoints, or one-click applications.

## Veradigm — HealthScribe + HealthLake in EHR
**Covers:** Veradigm paragraph in chunk 21

Veradigm integrated AWS HealthScribe and HealthLake into its Practice Fusion EHR to combat clinician burnout by automating clinical documentation. HealthScribe generates structured notes from patient-clinician conversations, enhanced by patient context from the FHIR-compliant HealthLake, processing 60 million annual visits. This integration saves clinicians approximately two hours daily on documentation, achieves a 65% no-training adoption rate, and improves patient focus, with a goal of zero-edit note generation.

## Vercel — three internal workflow agents
**Covers:** Vercel paragraph in chunk 21

Vercel successfully deployed three production AI agents for internal workflow automation by systematically identifying "boring, repetitive" tasks employees disliked. These agents include a lead processing agent that automated sales qualification, an anti-abuse agent reducing content moderation time by 59%, and a data analyst agent for natural language SQL querying, all integrated with existing systems like Salesforce and Slack. Their core methodology involved asking employees "What do you hate most about your job?" to pinpoint low-cognitive-load tasks suitable for current LLMs, leveraging a specialized, human-in-the-loop architecture built with the Vercel AI SDK.

## Volkswagen Group — marketing content and compliance platform
**Covers:** Volkswagen Group paragraph in chunk 21

Volkswagen Group Services developed an AI platform with AWS to automate automotive marketing content generation and compliance, addressing slow manual processes, pre-production vehicle confidentiality, and global regulatory bottlenecks. The solution employs LLMs for prompt enhancement, fine-tuned diffusion models (DreamBooth, LoRA) on proprietary vehicle imagery (including CAD digital twins) for brand-accurate image generation, and multi-stage evaluation using vision-language models for automated component accuracy and brand guideline compliance. This significantly reduced content production time from weeks to minutes, ensured automated compliance, and provided a reusable platform for various organizational use cases.

## Vxceed — personalized CPG sales pitches on Bedrock
**Covers:** Vxceed paragraph in chunk 21

Vxceed developed an LLM-powered multi-agent system on AWS Bedrock (Anthropic Claude 3.5 Sonnet) to generate personalized sales pitches for CPG loyalty programs, addressing low retailer adoption in emerging markets. This production-scale solution, leveraging RAG, serverless architecture, and guardrails, achieved 95% response accuracy and 90% query automation, leading to a 5-15% increase in program enrollment and significant reductions in processing and support times.

## Wakam — 136 employee-built agents
**Covers:** Wakam paragraph in chunk 21

Wakam, an insurance company, initially struggled with in-house RAG chatbot development due to maintenance burden and low adoption for addressing knowledge silos. They successfully pivoted to a commercial AI agent platform, integrating diverse enterprise data sources and implementing a dual-layer permission system for secure data access. This strategy, coupled with extensive change management and empowering employees to build 136 agents, led to 70% adoption and a 50% reduction in legal contract analysis time within two months.

## Wayve — end-to-end foundation model for driving
**Covers:** Wayve paragraph in chunk 21

Wayve utilizes end-to-end foundation models for autonomous driving, replacing traditional modular systems with a single neural network that maps sensor inputs directly to driving actions. This architecture, trained on massive diverse data, enabled rapid global scaling to 500 cities within a year and supports multi-modal outputs like driving, simulation, and natural language explanations. The production model is highly compressed to operate within a 75-watt power budget in vehicles, demonstrating zero-shot transfer capabilities to new geographies.

## Weaviate / Glowe — Korean skincare agent
**Covers:** Weaviate paragraph in chunk 21

Glowe developed a domain-specific agentic AI for personalized Korean skincare recommendations, addressing the limitations of generic systems in understanding ingredient interactions and user outcomes. It employs a dual embedding strategy using Weaviate's named vectors, separating product metadata from TF-IDF weighted effect embeddings derived from 94,500 user reviews processed by Gemma 3 12B. This system leverages Weaviate for vector search and Gemini 2.5 Flash for routine generation, all accessible via an Elysia-powered agentic chat interface for nuanced, context-aware guidance.

## Wesco — composable GenAI platform
**Covers:** Wesco paragraph in chunk 21

Wesco, a B2B supply chain company, deployed enterprise-scale GenAI and agentic AI by building a composable platform with robust LLMOps, including prompt engineering, fine-tuning with LoRA, and multi-agent architectures for use cases like fraud detection. This involved comprehensive observability using tools like LangFuse and a strong governance framework, resulting in 50+ deployed applications that enhance productivity and optimize supply chain operations.

## Western Union / Unum — COBOL modernization
**Covers:** Western Union / Unum paragraph in chunk 21

Western Union and Unum Insurance utilized an agentic AI framework, built on AWS Transform and partner solutions (Accenture, Pega), to modernize their legacy COBOL mainframe systems into cloud-native applications. This composable architecture orchestrated specialized AI agents to automate end-to-end transformation, processing millions of lines of code and extracting business rules. Key results included Western Union converting 53,000 COBOL lines to Java in 1.5 hours and halving project timelines, while Unum achieved a 3-month COBOL-to-cloud migration (vs. 7 years) and eliminated 7,000 annual manual hours in claims management.

## WEX — Chat GTS for IT support
**Covers:** WEX paragraph in chunk 21

WEX developed "Chat GTS," a production agentic AI system, to automate over 40,000 annual IT support requests for its Global Technology Services team. Leveraging AWS Bedrock, Agent Core Runtime, and Step Functions, the system employs specialized agents following SOA principles to handle tasks like network troubleshooting and autonomous, event-driven EBS volume management via SSM documents and MCP tools. This platform moved from pilot to production in under three months, now serving over 2,000 internal users by combining chat-initiated interactions with autonomous incident response workflows.

## WhyHow.ai — legal case intelligence
**Covers:** WhyHow.ai paragraph in chunk 21

WhyHow.ai developed a legal tech system to rapidly identify class action and mass tort cases, claiming to do so in minutes compared to traditional months. Their architecture integrates knowledge graphs to structure scraped web data, multi-agent systems for automated workflows with extensive guardrails, and RAG for generating personalized legal reports from relevant subgraphs. This hybrid approach uses traditional ML for precise filtering and LLMs for system integration, providing law firms with early, targeted case intelligence.

## Windsurf — context management for code
**Covers:** Windsurf paragraph in chunk 21

Windsurf tackles the challenge of generating contextually relevant code by integrating with large codebases, adhering to organizational standards, and aligning with personal developer preferences. Their solution employs a sophisticated context management system that combines dynamic user behavioral heuristics (e.g., cursor position, file access) with static codebase state (e.g., code, documentation, rules). This system optimizes for context relevance and selection rather than volume, leveraging GPU optimization for efficient, real-time context discovery and processing at scale.

## Wipro PARI — PLC code generation
**Covers:** Wipro PARI paragraph in chunk 21

Wipro PARI implemented an LLMOps solution using Amazon Bedrock with Anthropic Claude models to automate the generation of Programmable Logic Controller (PLC) ladder text code from complex industrial process requirements. This system employs a multi-stage pipeline with advanced prompt engineering, iterative generation, and a hybrid rectification/validation framework to ensure compliance with IEC 61131-3 standards and handle complex logic. The solution reduced code generation time from 3-4 days to approximately 10 minutes per query, achieving an 85% average validation completion and saving 5,000 work-hours by assisting industrial engineers.

## Wobby — analytics agents with semantic layer
**Covers:** Wobby paragraph in chunk 21

Wobby developed production analytics agents (Quick, Deep, Steward) that integrate with a custom-built semantic layer to provide business teams with data warehouse insights via Slack/Teams. This multi-agent system encodes business logic in the semantic layer, allowing analytics agents to query logical concepts, while a Steward agent maintains it. Their pragmatic approach prioritizes prompt-based logic, comprehensive testing over early evals, and latency optimization for real-world adoption.

## Woowa Brothers — QueryAnswerBird
**Covers:** Woowa Brothers paragraph in chunk 21

Woowa Brothers developed QueryAnswerBird (QAB), an LLM-powered AI data analyst utilizing GPT-4, RAG, and LangChain to enhance employee data literacy by converting natural language into SQL queries. Its multi-chain RAG architecture, featuring a Router Supervisor, integrates unstructured data pipelines with vector stores for company-specific knowledge, enabling query generation, interpretation, and data discovery. The system was built with robust LLMOps practices, including over 500 A/B tests, custom evaluation, and monitoring, delivering high-quality SQL responses via Slack within 30-60 seconds.

## Writer — from vector search to graph RAG
**Covers:** Writer paragraph in chunk 21

Writer evolved their enterprise RAG system from vector search, which struggled with accuracy due to chunking and disambiguation in concentrated, specialized data, to a sophisticated graph-based approach. This involved using specialized models for graph conversion, storing graph data as JSON in a Lucene-based search engine for scalability, and implementing fusion-in-decoder techniques to leverage textual relationships for enhanced context. The resulting hybrid system demonstrated superior accuracy and faster response times compared to seven vector search systems in benchmarking, effectively addressing hallucination and performance issues for enterprise knowledge.

## Xelix — AP help desk
**Covers:** Xelix paragraph in chunk 21

Xelix developed an AI-powered help desk to automate responses for accounts payable teams overwhelmed by vendor inquiries. The system employs a multi-stage pipeline that classifies incoming emails, performs hierarchical vendor identification, and uses machine learning to match extracted invoice details against ERP data. A context-augmented LLM then synthesizes this validated information into pre-generated responses, complete with confidence scores, enabling AP professionals to efficiently review and send accurate replies.

## Xomnia — GenAI governance framework
**Covers:** Xomnia paragraph in chunk 21

Xomnia's GenAI governance framework for production LLM systems addresses access control, unstructured data quality, and LLMOps monitoring. For access control, they implement self-service prototyping with Open WebUI, integrate LLMs into workflows via extensions, and use API gateways for centralized policy enforcement like PII reduction. Data quality involves detecting contradictions and redundancies in knowledge bases using similarity search and LLM-based classification, while LLMOps monitoring utilizes tracing platforms like LangFuse and dynamic golden datasets for continuous testing.

## Yahoo! Finance — multi-agent financial research
**Covers:** Yahoo! Finance paragraph in chunk 21

Yahoo! Finance, in collaboration with AWS, developed a multi-agent financial research and question answering system to democratize access to financial insights for retail investors. This system employs a supervisor-subagent architecture, where specialized agents utilize RAG and tool calling to process vast, heterogeneous financial data, including SEC filings and market data. Built on AWS Bedrock Agent Core, it features asynchronous execution, Bedrock Guardrails for safety, and a hybrid human/AI evaluation strategy, achieving production scale with query costs of 2-5 cents and latencies of 5-50 seconds.

**Covers:** Chunk 21-vellum-vellum-developed-a-natural (Vellum through Yahoo! Finance paragraphs)
