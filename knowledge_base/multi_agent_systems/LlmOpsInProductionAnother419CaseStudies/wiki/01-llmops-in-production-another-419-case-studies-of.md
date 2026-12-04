[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# LLMOps in Production: Another 419 Case Studies of What Actually Works
**In one sentence:** Seventeen months after starting from 300 entries, the ZenML LLMOps Database now holds 1,182 production case studies, with this chunk introducing the latest 419 additions and summarizing the first batch from 11X to Amazon Finance.
## Key points
- The ZenML LLMOps Database grew from 300 entries to 1,182 production case studies over 17 months of continuous curation.
- The corpus represents 7.3 million tokens of source material read and analyzed and 4 million tokens of summaries generated.
- This update adds 419 new entries, ranging from multi-agent architectures in manufacturing to HIPAA-compliant RAG systems in healthcare.
- The summaries are short, scannable abstracts of problems faced and specific solutions engineered, intended as architectural inspiration and a window into industry state.
- A dedicated "State of LLMOps" analysis synthesizing recent months' patterns was in progress and to be published later that week.
- Early cases in this batch show production wins via advanced RAG (e.g., 50,000 emails/day, 70% of calls handled) and multi-agent systems (e.g., 10x cost savings, 95% time savings).
- Regulated-industry cases emphasize human-in-the-loop and auditability, e.g., AbbVie's 26 automated document types saving 20,000 annual hours and Amazon's compliance system with 96% accuracy and 100% recall.
---
## Database scale and method
**Covers:** Intro / Overview: the 419-study update to the 1,182-case database

> "Seventeen months ago, we began a project to document how companies were actually putting Large Language Models and GenAI workflows into production. We weren’t interested in hype or Twitter demos; we wanted to find the engineering reality behind the buzz. What started as a collection of 300 entries has now grown into the largest curated repository of its kind."

| Metric | Value |
|---|---|
| Total production case studies | 1,182 |
| New entries in this update | 419 |
| Starting collection size | 300 entries |
| Curation duration | 17 months of continuous curation |
| Source material analyzed | 7.3 million tokens |
| Summaries generated | 4 million tokens |
| Metadata | December 15, 2025 · 18 mins · LLMOps |
| Author | Alex Strick van Linschoten |

Previous updates were shared "back in January and later in the spring" to show variety of approaches in the wild.

> "While we are currently working on a dedicated “State of LLMOps” analysis to bring you up to date with the recent months’ developments — a deep dive into the patterns and insights from recent months that we will publish later this week — sometimes the raw data is just as valuable as the synthesis."

> "Below, we are publishing the latest batch of high-level summaries. These are short, scannable abstracts of the problems companies faced and the specific solutions they engineered."

Scope note from chunk: "covering everything from multi-agent architectures in manufacturing to HIPAA-compliant RAG systems in healthcare."

## First batch of new summaries (11X to Amazon Finance)
**Covers:** "Here are the latest additions to the database:" — 11X through Amazon Finance entries

| Company / Org | Problem / Goal | Solution / Stack | Reported outcome |
|---|---|---|---|
| 11X | Automate personalized sales email outreach at massive scale | Alice, an AI Sales Development Representative; advanced RAG knowledge base replacing manual system; parsing vendors Llama Parse, Firecrawl, CloudGlue for multi-modal ingestion; strategic waterfall chunking; Pinecone for vector storage; deep research agents for context retrieval | 50,000 emails/day; highly contextual personalized emails significantly outperforming human SDR volume |
| A large energy supplier | High call volumes and long handling times for technical help desk supporting field technicians; Infosys Topaz implementation | LLMOps on Amazon Bedrock (Claude Sonnet) + AWS services; RAG with OpenSearch Serverless to process call transcripts and provide AI assistant | AI assistant handling 70% of calls; 60% reduction in average handling time; 30% increase in customer satisfaction |
| A large public healthcare company that creates software for radiologists | Operators spent 12-15 minutes per call navigating varied rules for complex medical procedure code selection during scheduling | PromptQL domain-specific LLM platform; non-technical admins express business logic in natural language converted into deterministic, executable code; manages thousands of clinic-specific rules | Significantly reduces call times and training costs; projected $50-100 million business impact |
| AArete | Unscalable manual and rules-based extraction of structured metadata from complex healthcare and financial services contracts | Doxy AI on AWS Bedrock using Anthropic Claude models | 99% accuracy; up to 500,000 documents per week; 97% reduction in manual effort; $330 million in client savings via contract analysis and claims overpayment identification |
| AbbVie | Massive documentation burden for highly regulated clinical and regulatory documents in pharma R&D | Gaia platform on AWS serverless; modular architecture with document orchestrator, enterprise prompt library, real-time integration with over 90 data sources, multi-model LLM access via AWS Bedrock; human-in-the-loop workflows | Automated 26 document types, saving 20,000 annual hours; plans to scale to 350+ types by 2030, targeting over 115,000 hours in savings |
| Abrigo | Automate banking tasks such as credit memo generation and fraud alert summarization | GenAI for intelligent workflows; approach prioritizing high-friction business problems, rapid experimentation, pragmatic data readiness over technology-first | AI made mandatory consideration in investment diligence; ongoing challenges in talent, data security, organizational change management |
| Abundly.ai | Deploy autonomous AI agents that initiate actions, use tools, interact across channels | Production-grade platform with runtime environment, retrieval-based context management, dynamic UI generation, robust guardrails; emphasis on "context engineering"; agents as digital colleagues with defined autonomy and oversight | 95% time savings in investment screening and improved decision quality |
| Accenture | Scalability challenges in media video content analysis and highlight generation | Spotlight platform on Amazon Nova foundation models and Amazon Bedrock Agents; multi-agent LLM system; serverless AWS architecture; human-in-the-loop validation | Workflows from hours or days to minutes; 10x cost savings; supports sports editing, social content creation, real-time retail personalization |
| Agoda | Company-wide GenAI transformation | Hackathon engaging 200+ developers and prototyping 40+ ideas, scaled to over 200 production applications; centralized GenAI Proxy with intelligent routing, governance, cost attribution; internal GenAI-agnostic Chat Assistant Platform; "Inside-Out" strategy | 73% employee adoption; AskGoda automates 50% of tech support tickets |
| AI21 Labs | Context identification challenge; moved from task-specific fine-tuned models with pre/post-processing | RAG-as-a-Service with semantic chunking and configurable retrieval; Maestro multi-agent orchestration platform that decomposes complex queries into subtasks, orchestrates agents/tools, provides full traceability | Platform for advanced reasoning and enterprise requirements (no numeric outcome stated in chunk) |
| Airtable (Omni) | LLM limitations like hallucinations and context window issues with large schemas and ambiguous queries for complex database research Q&A | Omni AI Q&A assistant; agentic framework with multi-step reasoning, contextual schema exploration, planning/replanning, hybrid search, token-efficient citation system; evaluation via curated test suites + production feedback | Reliability and continuous iteration (no numeric outcome stated in chunk) |
| Airtable (framework) | Need advanced AI features like Omni and Field Agents beyond simple LLM capabilities | Custom asynchronous event-driven agentic framework; state machine with context manager, tool dispatcher, LLM-backed decision engine for dynamic decision-making, tool execution, self-correction; trimming + LLM-based summarization for context window limits; multi-layered context management, structured error handling | Addresses LLMOps context/error-handling challenges (no numeric outcome stated in chunk) |
| Alan | Automate complex customer service for 1 million members | Multi-agent architecture with specialized agents using ReAct loop for tool calling; shift from deterministic workflows to flexible playbooks; custom orchestration + internal tooling letting domain experts configure/debug/maintain without engineering bottlenecks | 30-35% automation with human-comparable quality; 60% of reimbursements processed in under 5 minutes |
| Amazon (Alexa) | Evolve scripted voice assistant to generative conversational system for over 600 million devices | Alexa Plus; multi-model architecture, extensive prompt engineering, prompt caching, speculative execution, API refactoring | Balances accuracy, sub-2-second latency, determinism vs. creativity at massive scale |
| Amazon (Rufus) | Scale conversational shopping assistant to 250 million users | Started with custom in-house LLM on AWS silicon for shopping queries; transitioned to multi-model architecture with Amazon Bedrock foundation models (e.g., Amazon Nova, Claude Sonnet) + custom model; intelligent query routing, context management, agentic tool use; web grounding, prompt caching | Balances specialization with agility for massive-scale production LLM system |
| Amazon (compliance screening) | Automate global compliance screening for ~2 billion daily transactions | Multi-agent system on Amazon Bedrock AgentCore Runtime; three-tier system with fuzzy matching, vector embeddings, traditional ML, specialized LLM agents following strict SOPs with various tools | 96% accuracy with 100% recall; automates decision-making for over 60% of cases; full auditability; escalates complex scenarios to humans |
| Amazon Finance | Streamline financial data discovery / BI for analysts with vast disparate datasets | RAG with Amazon Bedrock + Anthropic Claude 3 Sonnet + Amazon Kendra Enterprise Edition | 83% precision and 88% faithfulness in knowledge search; 85% reduction in information discovery time |

**Covers:** Chunk 01-llmops-in-production-another-419-case-studies-of.md, lines 1-69 (intro + 11X through Amazon Finance); plan.md entry: Overview: the 419-study update to the 1,182-case ZenML LLMOps database and what actually works in production.
