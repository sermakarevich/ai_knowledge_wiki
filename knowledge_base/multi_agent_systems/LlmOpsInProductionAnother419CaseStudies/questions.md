---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: LLMOps in Production: Another 419 Case Studies of What Actually Works - ZenML Blog

### Q1. How large is the ZenML LLMOps Database at this update, and what did this installment add?

> [!tip]- Answer
> The database grew from 300 entries to 1,182 production case studies over 17 months of curation, distilled from 7.3 million tokens of source material into 4 million tokens of summaries. This installment added 419 new entries, published as short scannable abstracts of problems faced and solutions engineered, with a dedicated State of LLMOps synthesis promised separately. See [[wiki/01-llmops-in-production-another-419-case-studies-of|LLMOps in Production: Another 419 Case Studies of What Actually Works]].

### Q2. How did Amazon Health Services, Rufus, and Prime Video each solve their distinct production scaling problems?

> [!tip]- Answer
> Amazon Health Services built a three-part healthcare search system with an ML/LLM query-understanding pipeline, an LLM-enhanced product knowledge base for semantic search, and a hybrid human-LLM relevance loop for RAG. Rufus scaled conversational-shopping inference with a multi-node Trainium/vLLM/ECS design reaching tens of thousands of chips, while Prime Video cut manual artwork review by 88% with multimodal LLMs and runs real-time streaming quality management on Strands plus Bedrock multi-agent systems. See [[wiki/02-amazon-amazon-health-services-developed|Amazon - Amazon Health Services developed]].

### Q3. What did Atlassian build to fix noisy LLM code-review comments, and what was the measured result?

> [!tip]- Answer
> Atlassian built an ML comment ranker using a fine-tuned ModernBERT model trained on code-resolution interaction data, where ground truth is actual code changes made in response to a comment. Resolution rates rose from about 33% to 40–45%, near human performance, across 10,000-plus monthly active users and robust to the underlying LLM. See [[wiki/03-atlassian-atlassian-implemented-an-ml-based|Atlassian — ML-Based Comment Ranker for LLM Code Reviews]].

### Q4. What production GenAI outcomes did Bundesliga report on AWS?

> [!tip]- Answer
> Bundesliga automated match reports, localized video with 75% time savings and 3.5x cost reduction, and built the MatchMade AI fan companion with dynamic text-to-SQL routing plus a multilingual live ticker within 7 seconds. Editors saved 90% of their time, chatbot costs fell 35% on Amazon Nova, and multimodal tagging of 9-plus petabytes of archival footage lifted app usage. See [[wiki/04-bundesliga-bundesliga-deployed-gen-ai|Bundesliga - Bundesliga Deployed Gen AI]].

### Q5. What three GenAI programs did Commonwealth Bank of Australia run, and what did each achieve?

> [!tip]- Answer
> CBA built Lumos, a multi-agent Bedrock platform with confidence scoring and human-in-the-loop validation that lifted legacy modernization velocity 2–3x to 20–30 apps per quarter. It migrated 61,000 data pipelines (10 petabytes) to the governed CommBank.data mesh with 100% data accuracy via 229,000 output tests, and shipped a GenAI Well-Architected analyzer mapping CloudFormation, Terraform, and diagrams to best practices. See [[wiki/05-commonwealth-bank-of-australia-commonwealth|Commonwealth Bank of Australia - Commonwealth]].

### Q6. What is "tool surface pollution" and how does Databook's "tool masking" fix it?

> [!tip]- Answer
> Tool surface pollution is exposing enterprise agents to full APIs via MCP, causing irrelevant data, higher costs, and lower reliability through choice entropy. Tool masking inserts a configuration layer that filters and reshapes tool schemas per agent, including prompt-engineering the tools themselves, yielding more reliable, cheaper, and faster agents. See [[wiki/06-databook-databook-tackled-tool-surface|Databook — Tackling Tool Surface Pollution with Tool Masking]].

### Q7. How did DoorDash change its personalization representations, and how does it serve them at scale?

> [!tip]- Answer
> DoorDash moved from opaque numerical embeddings to LLM-generated natural language profiles for consumers, merchants, and items, enabling transparent, editable recommendations and richer downstream model inputs. It follows "code for facts, LLM for narrative," using fine-tuned LLMs for attribute extraction, RAG for categorization, agents for ambiguous data, and cascading plus distillation across 100M-plus SKUs including cold starts. See [[wiki/07-doordash-doordash-transitioned-from-opaque|DoorDash — From Opaque Embeddings to LLM-Generated Natural Language Profiles]].

### Q8. Why did Exa.ai build its own search stack for AI agents instead of reusing human search?

> [!tip]- Answer
> Exa.ai replaced human keyword search with semantic understanding returning raw data for agent consumption rather than snippets. It owns its GPU cluster, built a proprietary web index, and trained custom models for full-stack latency, privacy, and research optimization, exposed via a tiered API plus an agentic multi-criteria research tool. See [[wiki/08-exa-ai-exa-ai-developed-a-search|Exa.ai — Search Engine Specifically for AI Agents]].

### Q9. What LLMOps numbers stand out in the Google DeepMind through iFood slice?

> [!tip]- Answer
> DeepMind's Anti-gravity agent platform hit post-launch capacity constraints, while Boti reached 98.9% top-1 retrieval accuracy over 3 million monthly conversations and Harman cut 30,000 SAP ABAP docs from 15 months to 2 months at over 70% cost reduction. Harvey integrated Deep Research in 12 hours, serves billions of daily prompt tokens with sub-2-second latency on 15M embeddings and over 95% citation accuracy, and iFood's Ailo cut P95 latency from 30s to 10s. See [[wiki/09-google-deepmind-google-deepmind-launched|Google DeepMind - Google DeepMind launched]].

### Q10. How did iHeart Media automate incident triage, and what companion patterns appear in the same slice?

> [!tip]- Answer
> iHeart cut triage on billions of monthly AWS requests to 30–60 seconds with a Bedrock Agent Core plus Strands coordinator delegating to sub-agents with isolated context windows. Companions include 92%-accurate multimodal oil-and-gas RAG, Instacart's hybrid pre-computed plus real-time grocery search, Jefferies' 80% routine-task time cut, and Intercom reaching projected $100M ARR on outcome pricing via Fin. See [[wiki/10-iheart-media-iheart-media-managing|iHeart Media - iHeart Media, managing]].

### Q11. What are the reduce/offload/isolate context techniques, and which production wins do they support in the L-range slice?

> [!tip]- Answer
> Reduce, offload, and isolate manage tokens and degradation: Manus offloads tool outputs to a VM filesystem with file retrieval, layered action space, and reversible compaction before summarization, plus KV-cache optimization and logit masking instead of fine-tuning. LinkedIn pairs this with workload-matched orchestration, hitting 4x throughput and 66% lower P90 latency via speculative decoding, 90% Lexbe recall after reranker work, and 60-plus GPU savings on vLLM at thousands of QPS. See [[wiki/11-langchain-manis-anthropic|Langchain / Manis / Anthropic - L-range production cases (Lexbe to Manus AI)]].

### Q12. How did Matillion mature evaluation for Maya, its agentic data-pipeline generator?

> [!tip]- Answer
> Maya generates DPL pipelines from natural language on Spring AI with models like Claude Sonnet 3.5, and its evaluation grew from informal checks to constrained tests plus LLM-as-judge with human validation. Langfuse-based automated testing and observability enabled confident model upgrades, contained PII leakage in traces, and carried Maya into enterprise deployment inside Matillion's standard engineering workflow. See [[wiki/12-matillion-matillion-developed-maya-an|Matillion — Maya, AI-Powered Agentic Data-Pipeline Generation]].

### Q13. How did Navismart AI architect agents for high-stakes immigration automation?

> [!tip]- Answer
> Navismart started with the stringent US immigration framework rather than a low-risk workflow, using modular microservices of specialized agents communicating over REST on Kubernetes for scaling and fault isolation. It combines Google OCR intake, stateful session management across multi-step cases, end-to-end encryption, human-in-the-loop controls, and LangGraph-based monitoring of agent behavior. See [[wiki/13-navismart-ai-navismart-ai-developed|Navismart AI - Navismart AI developed]].

### Q14. Why did Prosus replace Otomoto's chat agent with a dynamic UI, and what changed?

> [!tip]- Answer
> The initial open-ended chat dealer agent suffered low engagement from chat fatigue despite working over complex platform data. The team shipped context-aware action buttons with interactive responses, token-efficient CSV aggregation tools, and streaming for perceived latency, and guided button interactions produced more follow-ups and significantly higher engagement. See [[wiki/14-otomoto-prosus-developed-an-ai|Otomoto - Prosus developed an AI]].

### Q15. What guardrails do Portia AI and Rift.ai use to make agents production-ready?

> [!tip]- Answer
> Both constrain agents with structured task-based workflows and RAG-based conditional example prompting, preferring small precisely managed context windows with dynamic tool retrieval over large windows. Security comes from human-in-the-loop approvals and explicit access controls, with a recognized need for agent-specific identity and authorization standards. See [[wiki/15-portia-ai-rift-ai-portia|Portia AI / Rift.ai - Portia]].

### Q16. What is Ragas' evaluation-driven development loop, and how did Ramp apply adjacent discipline?

> [!tip]- Answer
> Ragas replaces vibe checks with dataset curation, human annotation, LLM-as-judge scaling, error analysis, and structured experimentation in a continuous loop. Ramp shows the same discipline: spend queries moved to local SQLite plus ETL with Claude-generated SQL, NAICS classification constrained to valid codes gained up to 60% retrieval improvement, and expense agents with categorical Approve/Reject/Needs Review now autonomously handle over 65% of approvals. See [[wiki/16-ragas-this-case-study-details|Ragas — Evaluation-Driven Development for LLM Applications]].

### Q17. What did Rocket Companies achieve with its Bedrock agent, and what do the companion R–S cases add?

> [!tip]- Answer
> Rocket AI Agent on Bedrock Agents with modular domain agents, Knowledge Bases, and Guardrails tripled loan conversion and cut care transfers 85% via 24/7 home-buying guidance. Companions reinforce the pattern: Roots hit 25x serving speedup with vLLM on fine-tuned 7B models, Salesforce cut troubleshooting 30% with a Bedrock multi-agent remediation loop, and Sixt raised email classification from 70% to over 90% accuracy at 70% lower cost. See [[wiki/17-rocket-companies-rocket-companies-developed|Rocket Companies – Rocket AI Agent on Amazon Bedrock Agents]].

### Q18. How did Skai's Celeste deliver natural-language analytics with strict data isolation?

> [!tip]- Answer
> Celeste runs on Bedrock Agents with Claude 3.5 Sonnet V2 behind a custom Tool API layer enforcing strict data isolation between queries and sources. Dynamic session chunking plus RAG handled token pressure while end-to-end latency fell from 136s to 44s, report time dropped 50%, and case-study creation time dropped 75%. See [[wiki/18-skai-skai-developed-celeste-a|Skai — Celeste, Natural-Language Analytics Assistant for Advertising Data]].

### Q19. What common pattern links the Swedish Government and Toyota enterprise deployments?

> [!tip]- Answer
> Both pair RAG with strong governance: Swedish offices cut company analysis from 24 to 6 weeks on the Intric platform with human accountability, while the Tax Authority benchmarks open-source against commercial models and favors on-premise deployment for sensitive data. Toyota mirrors this with a Bedrock/SageMaker/OpenSearch RAG platform handling 7,000-plus monthly interactions with stream splitting for compliance and a formal evaluation pipeline before its v2 agentic platform. See [[wiki/19-swedish-government-offices-the-swedish|Swedish Government Offices]] and [[wiki/20-toyota-toyota-in-partnership-with|Toyota — Partnership-Based Production AI and Peer T–U Cases]].

### Q20. A team can only invest in two of these first: evaluation-driven development, context engineering, or human-in-the-loop guardrails — which two, and why?

> [!tip]- Answer
> Choose evaluation-driven development and human-in-the-loop guardrails first, because evals with LLM-as-judge plus human validation are what let Matillion, Ragas adopters, and Zalando's 20-minute judge loop ship and upgrade models confidently, while guardrails with auditability are what unblock regulated and high-stakes use from AbbVie to Navismart to Rocket. Context engineering like tool masking, dynamic retrieval, and small managed windows then compounds those wins by cutting cost and latency, as Vellum, Portia, and the Y–Z pre-computation cases show. See [[wiki/21-vellum-vellum-developed-a-natural|Vellum — Natural Language Agent Builder and V–Y Production Cases]] and [[wiki/22-llmops-in-production-287-more-case-studies-of-wh|LLMOps in Production: 287 More Case Studies of What Actually Works]].
