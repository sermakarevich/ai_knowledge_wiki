> [[index|Wiki]] | [[summary|Summary]]
# LLMOps in Production: Another 419 Case Studies of What Actually Works - ZenML Blog — Digest

## 1. [[wiki/01-llmops-in-production-another-419-case-studies-of|LLMOps in Production: Another 419 Case Studies of What Actually Works]]

**In one sentence:** Seventeen months after starting from 300 entries, the ZenML LLMOps Database now holds 1,182 production case studies, with this chunk introducing the latest 419 additions and summarizing the first batch from 11X to Amazon Finance.

## Key points

- The ZenML LLMOps Database grew from 300 entries to 1,182 production case studies over 17 months of continuous curation.
- The corpus represents 7.3 million tokens of source material read and analyzed and 4 million tokens of summaries generated.
- This update adds 419 new entries, ranging from multi-agent architectures in manufacturing to HIPAA-compliant RAG systems in healthcare.
- The summaries are short, scannable abstracts of problems faced and specific solutions engineered, intended as architectural inspiration and a window into industry state.
- A dedicated "State of LLMOps" analysis synthesizing recent months' patterns was in progress and to be published later that week.
- Early cases in this batch show production wins via advanced RAG (e.g., 50,000 emails/day, 70% of calls handled) and multi-agent systems (e.g., 10x cost savings, 95% time savings).
- Regulated-industry cases emphasize human-in-the-loop and auditability, e.g., AbbVie's 26 automated document types saving 20,000 annual hours and Amazon's compliance system with 96% accuracy and 100% recall.

## 2. [[wiki/02-amazon-amazon-health-services-developed|Amazon - Amazon Health Services developed]]

**In one sentence:** Amazon Health Services built an AWS-based LLMOps healthcare-search system combining an ML/LLM query-understanding pipeline, an LLM-enhanced product knowledge base for semantic search, and a hybrid human-LLM relevance-optimization loop for RAG, alongside companion Amazon-scale patterns in the same chunk for Rufus multi-node inference and Prime Video agentic quality operations plus Amplitude-to-AstraZeneca production cases.

## Key points

- Amazon Health Services on AWS overcomes traditional e-commerce search limits for complex healthcare queries with three parts: query understanding pipeline using ML and LLMs, LLM-enhanced product knowledge base for semantic search, and hybrid human-LLM relevance optimization for RAG, processing daily health searches at scale.
- Amazon Rufus scaled conversational shopping-assistant inference beyond single-node capacity with a multi-node solution using AWS Trainium, vLLM, and ECS, with leader/follower design, hybrid context/data parallelism, network-topology-aware placement, and Neuron Distributed Inference with EFA for high-bandwidth communication.
- Rufus deployment reached tens of thousands of Trainium chips, supporting high-traffic events and larger, more capable models for millions of customers.
- Amazon Prime Video artwork moderation uses multimodal LLMs and Strands agents to detect safe-zone violations and mature content in partner submissions, reducing manual review by 88% and evaluation time from days to minutes.
- Amazon Prime Video streaming quality management uses a multi-agent AI system built with Strands and Amazon Bedrock to autonomously detect, diagnose, and mitigate quality issues in real time for a global audience.
- Anterior's Adaptive Domain Intelligence Engine for medical-necessity reviews reached 99% accuracy in care-request approvals versus a 95% baseline by systematizing failure-mode categorization, domain-knowledge injection, and iterative refinement.
- Anthology's Amazon Connect AI-first contact center across 8 million annual interactions cut wait times by 50%, lifted response accuracy by 14 points, cut agent attrition by 10%, and cut peak-period unplanned outages from 12 to 2.
- Articul8 and AstraZeneca show measured production ROI: Articul8 cut automotive incident-dissemination time from 90 to 30 seconds, while AstraZeneca's multi-agent Clinical Development Assistant integrating 16 data products for 1000+ R&D users plus AZ Brain with 500+ models cut workflow time-to-market from months to weeks and increased prescription generation by 2x.

## 3. [[wiki/03-atlassian-atlassian-implemented-an-ml-based|Atlassian — ML-Based Comment Ranker for LLM Code Reviews]]

**In one sentence:** Atlassian implemented an ML-based comment ranker using a fine-tuned ModernBERT model trained on code-resolution interaction data to filter noisy LLM code-review comments, raising code resolution rates from ~33% to 40–45% for over 10,000 monthly active users.

## Key points

- Atlassian built an ML-based comment ranker to improve the quality of LLM-generated code review comments by filtering out noisy or unhelpful suggestions.
- The ranker uses a fine-tuned ModernBERT model trained on proprietary user interaction data.
- Ground truth for training is "code resolution," defined as actual code changes made in response to a comment.
- Code resolution rates increased from approximately 33% to 40–45% after deploying the ranker.
- The 40–45% resolution rate nears human performance for code review comments.
- The system operates robustly across various underlying LLMs rather than depending on a single model.
- The deployment serves over 10,000 monthly active users.

## 4. [[wiki/04-bundesliga-bundesliga-deployed-gen-ai|Bundesliga - Bundesliga Deployed Gen AI]]

**In one sentence:** Bundesliga deployed production-scale Gen AI on AWS to scale content production and fan engagement for over 1 billion global fans, automating reports, localization, archival tagging, and an AI fan companion with large measured time and cost savings.

## Key points

- Deployed Gen AI solutions on AWS to scale content production and enhance fan engagement for over 1 billion global fans.
- Automated match reports and short-form stories, plus mobile story creation from existing articles.
- Localized video content with 75% time savings and 3.5x cost reduction.
- Built AI-powered fan companion (MatchMade) using dynamic routing for text-to-SQL queries and proactive nudging.
- Used Amazon Nova for cost optimization, with 35% cost reduction in chatbot services.
- Achieved 90% time savings for editors and served over 100,000 users in production.
- Built on data infrastructure processing real-time match data, with AI live ticker generating multilingual, styled commentary within 7 seconds.
- Built Intelligent Metadata Generation using multimodal AI to tag 9+ petabytes of archival footage, increasing app usage, content consumption, and processing efficiency.

## 5. [[wiki/05-commonwealth-bank-of-australia-commonwealth|Commonwealth Bank of Australia - Commonwealth]]

**In one sentence:** Commonwealth Bank of Australia (CBA/CommBank) used GenAI and multi-agent platforms on AWS to accelerate legacy app modernization (Lumos), migrate 61,000 data pipelines to a governed data mesh (CommBank.data), and automate AWS Well-Architected Reviews.

## Key points

- CBA built "Lumos," a multi-agent AI platform to migrate and modernize legacy Windows 2012 applications to cloud-native architectures, addressing poor documentation and slow manual processes.
- Lumos uses AWS Bedrock, OpenSearch, and agent orchestration frameworks, automating application analysis, code transformation, AI-driven UI test generation, and deployment integrated with CBA's existing DevOps platform.
- Lumos uses a hybrid AI/deterministic approach for code transformation and enforces quality, security, and compliance through confidence scoring and human-in-the-loop validation.
- Lumos increased modernization velocity by 2-3x, enabling 20-30 applications per quarter.
- CBA migrated 61,000 on-premise data pipelines (10 petabytes) to an AWS-based data mesh to modernize infrastructure for AI/ML workloads.
- The data migration used AI and generative AI systems that automated legacy code transformation, performed error checking, and ensured 100% data accuracy through 229,000 output tests.
- The resulting CommBank.data platform provides federated architecture with self-service data access for 40 business units under strict governance.
- CommBank partnered with AWS to build the GenAI-powered "Well-Architected Infrastructure Analyzer" on AWS Bedrock, which analyzes CloudFormation, Terraform, architectural diagrams, and organizational documentation to map resources against Well-Architected best practices and generate reports and recommendations.

## 6. [[wiki/06-databook-databook-tackled-tool-surface|Databook — Tackling Tool Surface Pollution with Tool Masking]]

**In one sentence:** Databook tackled "tool surface pollution" in enterprise agentic AI by introducing "tool masking," an intermediate configuration layer that filters and reshapes tool schemas for specific agents to make them more reliable, cost-effective, and faster.

## Key points

- Databook addressed "tool surface pollution" in enterprise agentic AI systems where LLMs were exposed to full APIs via MCP.
- The problem manifested as excessive irrelevant data, increased costs, and reduced reliability due to "choice entropy."
- The solution, "tool masking," introduces an intermediate configuration layer between agents and tools.
- Tool masking filters and reshapes tool input/output schemas rather than exposing full APIs directly.
- Tool interfaces are customized for specific agents, and the tools themselves can be prompt-engineered.
- The reported result is more reliable, cost-effective, and faster agents with enhanced self-correction and agile adaptation.
- The approach is presented as crucial for production-scale enterprise workflows.

## 7. [[wiki/07-doordash-doordash-transitioned-from-opaque|DoorDash — From Opaque Embeddings to LLM-Generated Natural Language Profiles]]

**In one sentence:** DoorDash transitioned from opaque numerical embeddings to LLM-generated natural language profiles and integrated fine-tuned LLMs, RAG, and agents with cascading/distillation to scale personalization and catalog management for 100M+ SKUs including cold-start scenarios.

## Key points

- Transitioned from opaque numerical embeddings to LLM-generated natural language profiles for consumers, merchants, and food items to enhance personalization and explainability.
- Synthesizes structured data like order history and reviews via engineered prompts into human-readable descriptions.
- Human-readable profiles enable transparent recommendations, editable preferences, and richer input for downstream ML models.
- Production deployment follows a "code for facts, LLM for narrative" principle, requiring robust data preparation, prompt engineering, and continuous evaluation to manage consistency, cost, and latency at scale.
- Addressed scaling personalization and product catalog management for 100M+ SKUs across diverse retail verticals, particularly for cold-start scenarios.
- Employed fine-tuned LLMs for attribute extraction, RAG systems for categorization and hierarchical personalization, and LLM agents for ambiguous data.
- Optimized inference with model cascading and distillation, automating product knowledge graph construction and enabling contextual personalization without historical data.

## 8. [[wiki/08-exa-ai-exa-ai-developed-a-search|Exa.ai — Search Engine Specifically for AI Agents]]

**In one sentence:** Exa.ai developed a search engine specifically for AI agents that replaces human-centric keyword search with semantic understanding and raw data retrieval by owning its GPU cluster, building a proprietary web index, and training custom models for full-stack optimization.

## Key points

- Exa.ai built a search engine specifically for AI agents rather than for human keyword queries.
- The engine moves beyond human-centric keyword search to semantic understanding of content.
- It returns raw data retrieval suited to AI application needs rather than human-oriented result snippets.
- Exa.ai owns its GPU cluster as part of a full-stack approach to control performance and privacy.
- It built a proprietary web index instead of relying on a third-party human-search index.
- It trained custom models, enabling full-stack optimization for latency, privacy, and research flexibility.
- It offers a tiered API for various AI application needs plus an agentic tool for complex, multi-criteria web research.

## 9. [[wiki/09-google-deepmind-google-deepmind-launched|Google DeepMind - Google DeepMind launched]]

**In one sentence:** This chunk covers Google DeepMind's Anti-gravity agent platform and Gemini 2.5 Flash interleaved image generation alongside G–I production cases (Boti, Gradient Labs, H2O.ai, Handmade.com, Harman, Harvey, HoneyBook, HubSpot, Huron, iFood) with concrete LLMOps numbers on latency, accuracy, cost, and scale.

## Key points

- Google DeepMind launched Anti-gravity, an agent-first development platform on Gemini 3 Pro with multi-surface orchestration (AI editor, agent-controlled browser, central agent manager) and "artifacts" for output organization and asynchronous human feedback, which hit capacity constraints post-launch.
- Google DeepMind integrated native image generation into Gemini 2.5 Flash with "interleaved generation" maintaining full multimodal context, enabling pixel-perfect editing and consistent characters in ~13 seconds, evaluated via human preference plus proxy metrics like text rendering quality and real user failures added to benchmarks.
- Buenos Aires' Boti assistant (LangGraph + Amazon Bedrock) uses custom guardrails and reasoning retrieval with comparative summaries and LLM disambiguation to reach 98.9% top-1 retrieval accuracy across 3 million monthly conversations.
- H2O.ai (Kubernetes + AWS EBS) cut storage from 2 petabytes at 25% utilization to under 1 petabyte at 80% utilization via Datafi autonomous scaling with Terraform/GitOps, while Harman cut 30,000 SAP ABAP object docs from 15 months to 2 months (6–7x, >70% cost reduction) with Bedrock + Q Developer + Claude.
- Gradient Labs (Cloud Run + Temporal) traced crashes to an oversized Temporal workflow cache, and fixing it broke crash-triggered auto-scaling causing higher agent latency; iFood's Ailo cut P95 latency from 30s to 10s via context management, tool renaming, and domain tools.
- Harvey shows legal LLMOps at scale: Deep Research API integrated in 12 hours via Workflow Engine, billions of prompt tokens daily with weighted endpoint selection + Redis rate limiting, sub-2-second latency on 15 million embeddings with 91% preference over ChatGPT, and >95% citation-verification accuracy.
- HoneyBook (+36% trial-to-paid), HubSpot (remote stateless MCP server in Java Dropwizard in under four weeks for 250,000+ businesses), Handmade.com (60,000+ items, 1M embeddings, sub-one-hour listings), and Huron (10,000 notes weekly at 90% accuracy) demonstrate RAG, MCP, and Bedrock production patterns.

## 10. [[wiki/10-iheart-media-iheart-media-managing|iHeart Media - iHeart Media, managing]]

**In one sentence:** iHeart Media automated incident triage on a platform with billions of monthly AWS requests with a Bedrock Agent Core + Strands coordinator/sub-agent system cutting triage to 30–60 seconds, alongside companion production cases spanning multi-agent SRE, RAG, batch LLM platforms, and agent evaluation.

## Key points

- iHeart Media manages billions of monthly requests on AWS and cut incident triage to 30–60 seconds with a coordinator agent delegating to specialized sub-agents with isolated context windows, built on AWS Bedrock Agent Core and Strands AI.
- Infosys and AWS built multimodal RAG for oil-and-gas docs with parent-child chunking, hybrid search, and multi-vector retrieval, reaching 92% retrieval accuracy, sub-2-second responses, and 40–50% lower manual processing costs.
- Instacart's hybrid LLM-augmented grocery search used pre-computed results for common queries plus real-time inference for long-tail queries, yielding 18 percentage point precision and 70 percentage point recall gains on tail queries.
- Jefferies Equities' AI Trade Assistant on Amazon Bedrock (Titan embeddings, Strands agents, SQL on GridGain) cut time on routine analytical tasks by 80% in beta with high adoption.
- Jellyfish's analysis of 20M PRs across 1,000 companies found AI tool adoption rose from 22% to 90% median, correlating with ~2x PR throughput and 24% lower cycle time, but autonomous agents were under 2% production usage.
- Intel Xeon 6 + SGLang CPU-only MoE deployment (e.g., DeepSeek R1 671B) achieved 6–14x faster time-to-first-token and 2–4x faster time-per-output-token versus llama.cpp using AMX, multi-NUMA parallelism, and BF16/INT8/FP8.
- Intercom rebuilt around Fin in six weeks after GPT-3.5 with outcome pricing at 99 cents per resolved ticket, reaching 300% year-over-year growth and projected $100M ARR; Jimdo Companion reported 50% more first customer contacts and 40% more overall activity.

## 11. [[wiki/11-langchain-manis-anthropic|Langchain / Manis / Anthropic - L-range production cases (Lexbe to Manus AI)]]

**In one sentence:** This Lexbe-to-Manus slice shows production LLMOps converging on orchestrating rapidly improving foundation models via context engineering (reduce, offload, isolate), workload-matched orchestration (RAG, workflows vs. agents, multi-agent supervision), and continuous tracing, user feedback, and evolving eval sets to hit concrete recall, latency, throughput, and cost targets.

## Key points

- LLMOps has shifted from model training to orchestrating rapidly improving foundation models, requiring continuous rearchitecture per the "Bitter Lesson" and systems built for rapid change.
- Context engineering uses reduce, offload, and isolate techniques to manage token usage and cost and prevent context degradation; Manus offloads tool outputs to a VM sandbox filesystem with file-based retrieval, layered action space, and reversible compaction before irreversible structured summarization for KV-cache efficiency.
- Manus AI favors context engineering on frontier models over fine-tuning, using KV-cache optimization, logit masking for tool management, the file system as externalized persistent context, and task recitation to prevent goal drift.
- Workflows suit predictable tasks while agents suit open-ended problems; examples include Linear's intent classification plus deterministic code with LLM reserved for generation, and LinkedIn's supervisor pattern with four specialized agents plus memory isolation, tool safety validation, and complexity-based routing.
- Evaluation for non-deterministic LLMs relies on robust tracing, user feedback, and continuously evolving evaluation sets rather than static benchmarks.
- Measured production wins include Lexbe Pilot 90% recall over 100k-1M+ documents after eight months including reranker work, LinkedIn n-gram speculative decoding at 4x throughput and 66% lower P90 latency on 1,000+ token outputs, Hiring Assistant 48% lower application review time and 69% higher InMail acceptance, and MAG 99% absence-reporting consistency with 90% lower recording time for 9,000 staff.
- High-throughput serving and cost control are explicit: LinkedIn vLLM across thousands of hosts for 50+ apps at thousands of QPS and sub-600ms p95 delivered ~10% TPS gains and 60+ GPU savings on specific workloads; Brew XL distilled 150B to production 3B via pruning, mixed-precision quantization, and attention sparsification; LiftOff found self-hosting DeepSeek-R1 1.5B-16B at $414/month for one g5g.2xlarge not cost-effective vs $20/user/month SaaS.

## 12. [[wiki/12-matillion-matillion-developed-maya-an|Matillion — Maya, AI-Powered Agentic Data-Pipeline Generation]]

**In one sentence:** Matillion built Maya, an agentic system on Spring AI and multiple LLMs (e.g., Claude Sonnet 3.5) that generates DPL-based data pipelines from natural-language prompts, and matured its evaluation from informal checks to structured LLMOps with constrained tests, LLM-as-judge with human validation, and Langfuse-based automated testing/observability to enable confident model upgrades, address PII leakage in traces, and ship an enterprise deployment integrated into its traditional software-engineering workflow.

## Key points

- Maya is an AI-powered agentic system built on Spring AI and multiple LLMs, including Claude Sonnet 3.5, that generates DPL-based data pipelines from natural-language prompts.
- Evaluation evolved from informal methods to structured LLMOps with simple constrained tests.
- Evaluation stack added LLM-as-judge with human validation plus automated testing with Langfuse for observability.
- Langfuse-backed observability and automated testing enabled confident model upgrades.
- The same rigorous approach addressed PII leakage in traces.
- The result was successful enterprise deployment of Maya while integrating MLOps practices into Matillion's traditional software-engineering workflow.

## 13. [[wiki/13-navismart-ai-navismart-ai-developed|Navismart AI - Navismart AI developed]]

**In one sentence:** Navismart AI developed a multi-agent AI system with modular microservices, Kubernetes orchestration, and human-in-the-loop controls to automate complex, high-stakes immigration processes starting with the stringent US regulatory framework.

## Key points

- Automates complex, high-stakes immigration processes, starting with the stringent US regulatory framework rather than a low-risk workflow.
- Uses a modular microservices architecture with specialized agents that communicate via REST APIs.
- Deployed on Kubernetes for scalable orchestration and fault isolation across specialized agents.
- Integrates Google OCR for document intake within the immigration workflow.
- Maintains stateful session management to carry complex, multi-step immigration cases across interactions.
- Applies end-to-end encryption plus human-in-the-loop capabilities for high-stakes regulatory handling.
- Uses a custom orchestration framework with LangGraph for monitoring agent behavior.

## 14. [[wiki/14-otomoto-prosus-developed-an-ai|Otomoto - Prosus developed an AI]]

**In one sentence:** Prosus built an AI agent to help Otomoto car dealers optimize listings from complex platform data, and replaced a low-engagement pure-chat agent with a dynamic UI of context-aware action buttons, interactive responses, token-efficient CSV aggregation tools, and streaming, which significantly boosted engagement.

## Key points

- Prosus developed the AI agent for Otomoto car dealers to optimize listings derived from complex platform data.
- The initial implementation was a chat-based agent that suffered from low engagement attributed to "chat fatigue."
- The team replaced open-ended chat with a dynamic UI featuring context-aware action buttons and interactive responses.
- It added purpose-built data aggregation tools using CSV for token efficiency when working over platform data.
- It used streaming to reduce perceived latency of agent responses.
- The change was iterative, and the resulting guided button interactions produced more follow-up questions than open-ended chat.
- The reported outcome was significantly boosted user engagement versus the initial chat-only agent.

## 15. [[wiki/15-portia-ai-rift-ai-portia|Portia AI / Rift.ai - Portia]]

**In one sentence:** Portia AI and Rift.ai make AI agents production-ready with structured task-based guardrails, RAG-based conditional example prompting, small precisely-managed context windows with dynamic tool retrieval, and human-in-the-loop approvals with explicit access controls.

## Key points

- Portia AI and Rift.ai address production challenges for AI agents by implementing robust guardrails rather than unconstrained agent loops.
- They use structured task-based workflows as a guardrail mechanism to constrain agent behavior in production.
- They use RAG-based conditional example prompting as a guardrail mechanism to guide agent behavior.
- Both companies prioritize context engineering, finding that smaller, precisely managed context windows outperform large context windows for precision.
- They use dynamic tool-based retrieval to supply context on demand instead of loading large context windows.
- Security is managed through human-in-the-loop approvals for agent actions.
- Security is managed through explicit access controls on what agents can do.
- Both recognize a need for agent-specific identity and authorization standards.

## 16. [[wiki/16-ragas-this-case-study-details|Ragas — Evaluation-Driven Development for LLM Applications]]

**In one sentence:** This chunk details Ragas' evaluation-driven development methodology for moving from subjective "vibe checks" to data-driven LLM improvement via dataset curation, human annotation, LLM-as-judge scaling, error analysis and structured experimentation, alongside production cases from Railway, Ramp, Ref, Relevance AI, Rest, Rio Tinto, Ripple, Rippling, Riskspan, Robinhood Markets and Rocket Companies covering self-healing infrastructure, MCP/SQL querying, agentic analytics, RAG classification, expense automation, sales agents, sleep coaching, hybrid RAG, multi-agent troubleshooting and LLMOps platforms.

## Key points

- Ragas prescribes evaluation-driven development — dataset curation, human annotation, scaling with LLM-as-judge systems, error analysis and structured experimentation — to replace slow subjective human review and "vibe checks" with continuous feedback loops that improve performance and user satisfaction.
- Railway built autonomous infrastructure monitoring and self-healing that gathers metrics and logs via durable workflows for LLM diagnostic plans, which an OpenCode agent turns into pull requests with code fixes to automate remediation rather than just alerting.
- Ramp pivoted MCP spend-querying from direct API exposure to a local in-memory SQLite database plus ETL pipeline where Claude generates SQL, enabling querying of tens of thousands of transactions with significantly reduced token usage; Ramp Research on dbt/Looker/Snowflake via Slack processed over 1,800 questions from 300 users in six weeks for 10–20x data-question volume.
- Ramp standardized industry classification with in-house RAG constrained to valid NAICS codes using embeddings retrieval plus two-prompt/two-stage LLM selection, achieving up to 60% retrieval improvement and 5–15% fuzzy-accuracy gain with auditability; its multimodal RAG transaction-correction agent handles nearly 100% of requests in under 10 seconds with 99% classification improvement, cutting cost from hundreds of dollars to cents per request.
- Ramp's expense-approval agents build trust via explainable reasoning with verifiable citations, categorical "Needs Review" uncertainty handling (Approve/Reject/Needs Review) instead of confidence scores, user-configurable autonomy and collaborative context management, now autonomously handling over 65% of expense approvals.
- Relevance AI uses DSPy-powered self-improving sales-email agents with human-approved outputs feeding training data, achieving 80% human-quality emails and 50% reduction in development time at 1–2 second latency via caching/parallelism evaluated with semanticF1; Riskspan cut private-credit deal analysis from 3–4 weeks to 3–5 days at under $50 per deal (90x cost cut, 10x scalability) with Claude plus RAG-generated waterfall-model code.
- Rio Tinto's hybrid RAG on Amazon Bedrock (vector search plus knowledge graphs) retrieved significantly more relevant documents with higher context quality and entity recall than vector-only RAG; Ripple's AWS multi-agent platform on Bedrock plus Neptune Analytics graph-based RAG and CloudWatch shrinks XRP Ledger log investigations from 2–3 days over petabytes to minutes, while Robinhood's hierarchical tuning (prompt, trajectory, LoRA) cut CX AI latency over 50% from 3–6s to under 1s at quality parity.

## 17. [[wiki/17-rocket-companies-rocket-companies-developed|Rocket Companies – Rocket AI Agent on Amazon Bedrock Agents]]

**In one sentence:** Rocket Companies built Rocket AI Agent, a 24/7 conversational home-buying assistant on Amazon Bedrock Agents with modular domain-specific agents, Bedrock Knowledge Bases and Guardrails, achieving 3x loan conversion and 85% fewer care transfers, while this chunk also records companion R–S production cases using self-hosted vLLM, fine-tuned diffusion, agent swarms, and layered caching for similar cost/latency wins.

## Key points

- Rocket Companies built Rocket AI Agent on Amazon Bedrock Agents with modular domain-specific agents, Bedrock Knowledge Bases for proprietary data, and Guardrails for responsible AI to provide 24/7 personalized home-buying guidance and self-service.
- Rocket AI Agent achieved a threefold increase in loan conversion rates and an 85% reduction in customer care transfers by streamlining the complex home buying process.
- Roots deployed fine-tuned 7B Mistral Instruct v2 models with vLLM (PagedAttention, continuous batching) reaching 25x speedup over Hugging Face and up to 130 tokens/second on A100 GPUs with 32 concurrent requests, processing 20–30M documents/year for ~$30,000 and outperforming GPT-4 on specialized insurance tasks.
- Rovio built "Beacon Picasso" with fine-tuned diffusion models on AWS SageMaker (training) and EC2/G6e (inference) plus Bedrock LLM interfaces and artist-in-the-loop workflows, cutting production time 80% for specific assets and doubling content capacity.
- Salesforce Hyperforce (1,400+ Kubernetes clusters) built a Bedrock multi-agent self-remediation loop with manager/worker agents, RAG from runbooks and Slack human-in-the-loop approvals, cutting troubleshooting time 30% and saving 150 hours/month from 1,000+ hours of toil.
- Salesforce fixed AI Metadata Service (AIMS) 400ms P90 fetch latency and outage fragility with L1 client-side + L2 service-level caching and configurable TTLs, cutting metadata fetch latency >98%, improving end-to-end P90 27% (15s to 11s), and keeping 65% availability during full backend outages.
- Sixt's Project AIR on Bedrock with Anthropic Claude across 100+ countries raised email classification accuracy from 70% to >90% with 70% cost reduction for classification, going from ideation to production in five months.

## 18. [[wiki/18-skai-skai-developed-celeste-a|Skai — Celeste, Natural-Language Analytics Assistant for Advertising Data]]

**In one sentence:** Skai built Celeste, a generative AI assistant on Amazon Bedrock Agents and Anthropic Claude 3.5 Sonnet V2, that enables natural-language analytics over complex advertising data with strict data isolation while cutting latency from 136s to 44s and report/case-study times by 50–75%.

## Key points

- Celeste is a generative AI assistant for natural-language analytics over complex advertising data.
- Built on Amazon Bedrock Agents with Anthropic Claude 3.5 Sonnet V2 as the underlying LLM.
- Custom Tool API layer enforces strict data isolation and privacy between queries and data sources.
- LLMOps optimization reduced end-to-end latency from 136s to 44s (about a 68% reduction).
- Token-limit pressure handled with dynamic session chunking combined with RAG.
- Report generation time reduced by 50% versus the prior process.
- Case study creation time reduced by 75%, transforming weeks-long processes into minutes.

## 19. [[wiki/19-swedish-government-offices-the-swedish|Swedish Government Offices]]

**In one sentence:** The Swedish Government Offices deployed RAG-based AI assistants on the Intric platform to enhance civil servants' work through rapid business-led experimentation, cutting company analysis from 24 to 6 weeks while keeping human accountability, and the Swedish Tax Authority complemented this with systematically benchmarked open-source and commercial LLMs plus on-premise deployment for sensitive data.

## Key points

- Deployed AI assistants across departments aimed at cognitive enhancement for civil servants via a business-led, rapid experimentation approach.
- Used a RAG architecture on the Intric platform with multiple LLMs for the Government Offices deployment.
- Reduced company analysis time from 24 weeks to 6 weeks in the Government Offices case.
- Navigated information governance, cost management, and the need for advanced prompting skills as key challenges.
- Prioritized human accountability and transparent sharing of both successes and failures to scale GenAI in a highly regulated environment.
- The Swedish Tax Authority applied LLMs to NLP tasks including text categorization, OCR, and RAG-based Q&A systems.
- Benchmarked open-source models (Llama 3.1, Mixtral 7B) against commercial ones (GPT-3.5), finding open-source suitable for simpler queries and commercial models needed for complex ones.
- Prioritized on-premise deployment due to sensitive data and regulatory needs, and is building shared AI infrastructure for the public sector.

## 20. [[wiki/20-toyota-toyota-in-partnership-with|Toyota — Partnership-Based Production AI and Peer T–U Cases]]

**In one sentence:** Toyota's partnership-built supply-chain forecaster and enterprise RAG platform, alongside peer T–U production deployments from TP ICAP to US Bank, show what works as RAG plus agentic orchestration with hybrid search, tiered models, and evaluation pipelines tied to measured efficiency and quality gains.

## Key points

- Toyota with IBM and AWS built an AI supply-chain visibility and ETA system using XGBoost and random forest on Amazon SageMaker for time-series forecasting/regression, real-time events via Kafka, batch inference every four hours, plus a generative-AI chatbot for customer/dealer delivery-status queries.
- Toyota Motor North America / Toyota Connected shipped an enterprise generative-AI platform (v1 RAG on Amazon Bedrock, SageMaker, and OpenSearch) handling over 7,000 monthly interactions with stream splitting for security/legal compliance and an evaluation pipeline, with a planned v2 agentic platform on Bedrock AgentCore for inventory checks and simpler ETL.
- TP ICAP's ClientIQ routes queries to RAG over unstructured notes (Bedrock Knowledge Bases with hybrid search and custom chunking) or text-to-SQL over structured Salesforce CRM data with permission-based access and automated evaluation, cutting research time by 75%.
- Contact-center and travel agents show large operational deltas: Traeger Grills rose from 35% CSAT to 92–93% CSAT with 40% less new-hire training via Amazon Connect plus case-note/email generation and conversational IVR, while Trainline's orchestrator with RAG over 700,000 pages reached 300,000 monthly active users after a five-month launch.
- Uber's production GenAI stack pairs architecture with validation: uReview analyzes over 90% of 65,000 weekly diffs with 75% usefulness and 65% addressed; PerfInsights cut false positives from over 80% to the low teens and engineering time by 93%; EAg-RAG lifted acceptable answers 27% relatively and cut incorrect advice 60% relatively; Requirement Adherence cut audits by 80%.
- Security, support, and education cases use tiered/orchestrated agents with guardrails: Trellix on Bedrock uses Nova Micro for classification and Claude Sonnet for analysis with auditable reports, UC Santa Barbara's "Story" uses an 85% confidence threshold with PII scrubbing across 19 departments and nearly 40,000 conversations (30% outside hours), and UCLA's theater system used 24 SageMaker AI endpoints plus Bedrock via Lambda for sub-2-minute round trips for up to 80 concurrent users over 7 performances.
- Foodservice, labeling, and banking assistants converge on semantic-plus-conversational retrieval: Tyson Foodservice combines OpenSearch Serverless with Titan embeddings plus Claude 3.5 Sonnet on Bedrock with LangGraph, Uber AI Solutions routes atomic SOP rules to parallel models with prefix caching via stateless interactions, and US Bank pilots Connect plus Contact Lens plus Q in Connect with Bedrock/Claude RAG for real-time agent recommendations.

## 21. [[wiki/21-vellum-vellum-developed-a-natural|Vellum — Natural Language Agent Builder and V–Y Production Cases]]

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

## 22. [[wiki/22-llmops-in-production-287-more-case-studies-of-wh|LLMOps in Production: 287 More Case Studies of What Actually Works]]

**In one sentence:** This Y–Z slice of the roundup shows production LLMOps wins coming from cost-optimized retrieval and pre-computation, human-in-the-loop automation, and continuous evaluation — from YouTube's bilingual recommender to Zalando's 20-minute evaluation loop and Zoro UK's DSPy attribute normalization.

## Key points

- YouTube built a "bilingual LLM" with Semantic IDs plus continuous pre-training for generative retrieval, requiring >95% cost reduction via offline inference to serve transformers at scale.
- Zalando's Multimodal LLM-as-a-Judge reaches human-comparable accuracy on query-product relevance using text plus visual data, processing 20,000 pairs in 20 minutes for continuous search monitoring.
- Zalando migrated 15 B2B apps from two legacy UI libraries with a GPT-4o Python tool at >90% accuracy and <$40 per repository, with human visual verification for hallucinations and design-system gaps.
- Zalando's Content Creation Copilot enriches ~50,000 attributes weekly at 75% accuracy via custom prompts plus a translation layer to internal codes, keeping copywriters as final authority.
- Zalando's multi-stage postmortem pipeline (Claude Sonnet 4, human-in-the-loop) cut datastore incident analysis from days to hours for 3x productivity and drove validation that prevented 25% of subsequent incidents.
- Zapier and Zectonal operationalize agents differently: Zapier uses a data flywheel with unit, trajectory, and A/B tests prioritizing user satisfaction; Zectonal ships a Rust single-binary function-calling monitor with Agent Provenance across OpenAI, Anthropic, and Ollama.
- Zillow, Zoom, Zoro UK, and ZenCity favor pre-computation and tiering: StreetEasy pre-generates FAQ answers and agent bios with Fair Housing guardrails, Zoom federates proprietary SLMs with frontier LLMs via AWS Bedrock/OpenSearch, Zoro UK routes Mistral 8B → GPT-4 with Python fallback across 3.5M products and 75,000 attribute types, and ZenCity pre-computes ML outputs for LLM agents serving millions of points daily.

## The argument in five moves

1. The ZenML LLMOps Database grew from 300 to 1,182 curated production cases over 17 months, and this 419-entry update publishes short scannable abstracts of problems faced and solutions engineered as architectural inspiration rather than hype.
2. Across Amazon-to-AstraZeneca, Atlassian, Bundesliga, CBA, DoorDash, and Exa.ai slices, production wins come from workload-matched retrieval and orchestration — advanced RAG with hybrid search and semantic chunking, multi-agent and agentic frameworks, and full-stack or platform ownership for latency, cost, and scale.
3. Regulated and high-stakes deployments from AbbVie and Amazon compliance to Navismart immigration and Swedish government offices converge on human-in-the-loop validation, auditability, confidence scoring, explicit access controls, and on-premise or isolated data handling.
4. Reliability and cost control come from LLMOps discipline rather than bigger prompts alone: evaluation-driven development with constrained tests and LLM-as-judge plus human validation, context engineering with reduce/offload/isolate and small managed windows with tool masking and dynamic retrieval, and continuous tracing, feedback, and evolving eval sets.
5. Measured outcomes recur across the corpus — 50,000 emails/day, 70% of calls handled, 10x cost savings, 95% time savings, 99% accuracy, 96% accuracy with 100% recall, 3x conversion, and latency cuts from 136s to 44s or days to minutes — showing RAG plus agentic orchestration with tiered models and guardrails is what actually ships.
