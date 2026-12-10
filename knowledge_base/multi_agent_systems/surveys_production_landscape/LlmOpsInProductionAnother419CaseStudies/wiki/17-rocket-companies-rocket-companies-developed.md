[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Rocket Companies – Rocket AI Agent on Amazon Bedrock Agents
**In one sentence:** Rocket Companies built Rocket AI Agent, a 24/7 conversational home-buying assistant on Amazon Bedrock Agents with modular domain-specific agents, Bedrock Knowledge Bases and Guardrails, achieving 3x loan conversion and 85% fewer care transfers, while this chunk also records companion R–S production cases using self-hosted vLLM, fine-tuned diffusion, agent swarms, and layered caching for similar cost/latency wins.
## Key points
- Rocket Companies built Rocket AI Agent on Amazon Bedrock Agents with modular domain-specific agents, Bedrock Knowledge Bases for proprietary data, and Guardrails for responsible AI to provide 24/7 personalized home-buying guidance and self-service.
- Rocket AI Agent achieved a threefold increase in loan conversion rates and an 85% reduction in customer care transfers by streamlining the complex home buying process.
- Roots deployed fine-tuned 7B Mistral Instruct v2 models with vLLM (PagedAttention, continuous batching) reaching 25x speedup over Hugging Face and up to 130 tokens/second on A100 GPUs with 32 concurrent requests, processing 20–30M documents/year for ~$30,000 and outperforming GPT-4 on specialized insurance tasks.
- Rovio built "Beacon Picasso" with fine-tuned diffusion models on AWS SageMaker (training) and EC2/G6e (inference) plus Bedrock LLM interfaces and artist-in-the-loop workflows, cutting production time 80% for specific assets and doubling content capacity.
- Salesforce Hyperforce (1,400+ Kubernetes clusters) built a Bedrock multi-agent self-remediation loop with manager/worker agents, RAG from runbooks and Slack human-in-the-loop approvals, cutting troubleshooting time 30% and saving 150 hours/month from 1,000+ hours of toil.
- Salesforce fixed AI Metadata Service (AIMS) 400ms P90 fetch latency and outage fragility with L1 client-side + L2 service-level caching and configurable TTLs, cutting metadata fetch latency >98%, improving end-to-end P90 27% (15s to 11s), and keeping 65% availability during full backend outages.
- Sixt's Project AIR on Bedrock with Anthropic Claude across 100+ countries raised email classification accuracy from 70% to >90% with 70% cost reduction for classification, going from ideation to production in five months.
---
## Rocket Companies – Rocket AI Agent
**Covers:** Covers Rocket Companies case study and what it developed.

| Item | Detail from chunk |
|---|---|
| System | Rocket AI Agent, conversational assistant built on Amazon Bedrock Agents |
| Purpose | Streamline complex home buying with 24/7 personalized guidance and actionable self-service |
| Architecture | Modular architecture with domain-specific agents; Bedrock Knowledge Bases for proprietary data; Guardrails for responsible AI |
| Outcomes | Threefold increase in loan conversion rates; 85% reduction in customer care transfers |

## Roots – Self-hosted insurance document processing
| Item | Detail from chunk |
|---|---|
| Models | Fine-tuned 7B Mistral Instruct v2, self-hosted via vLLM framework |
| Optimizations | PagedAttention and continuous batching |
| Performance | 25x speed improvement over Hugging Face; up to 130 tokens/second on A100 GPUs with 32 concurrent requests |
| Claim | Outperformed generic models like GPT-4 on specialized tasks |
| Scale/cost | 20–30 million documents annually for approximately $30,000; cost-effective alternative to third-party APIs |

## Rovio – Beacon Picasso game art
| Item | Detail from chunk |
|---|---|
| System | "Beacon Picasso," generative AI with fine-tuned diffusion models on AWS SageMaker for training and EC2/G6e for inference; LLM-augmented interfaces via Amazon Bedrock |
| Data/workflow | Proprietary data and artist-in-the-loop workflows; generates non-brand-essential assets like backgrounds |
| Outcomes | 80% reduction in production time for specific assets; doubled content capacity; artists focus on higher-value work while maintaining brand quality |

## Rox – Revenue operating system with agent swarms
| Item | Detail from chunk |
|---|---|
| Problem | Fragmented sales data (CRM, marketing, finance) unified into governed knowledge graph |
| Stack | Amazon Bedrock with Anthropic's Claude Sonnet 4; specialized AI agent swarms; multi-agent orchestration system "Command" |
| Mechanism | Command decomposes requests into subtasks, sequences external tool invocations, integrates results; interfaces across web, Slack, mobile; multi-layer guardrail system for safety/compliance |
| Workflows | Account research, outreach, opportunity management |

## Salesforce – Hyperforce multi-agent self-remediation
| Item | Detail from chunk |
|---|---|
| Scope | 1,400+ Kubernetes clusters; 1,000+ monthly hours of operational toil; complex root cause analysis |
| Stack | AWS Bedrock; manager agent orchestrating specialized worker agents |
| Mechanism | Gather telemetry, RAG-augmented root cause analysis from runbooks, execute "safe operations" with human-in-the-loop approval via Slack |
| Outcomes | 30% reduction in troubleshooting time; 150 hours saved monthly; future plans to leverage knowledge graphs |

## Salesforce – Ask Astro Agent for Dreamforce
| Item | Detail from chunk |
|---|---|
| Build | "Ask Astro Agent" event assistant built in five days by migrating to Agentforce platform and Data Cloud RAG |
| Capabilities | FAQ answers, schedule management, session recommendations |
| Mechanisms | Vector and hybrid search, Mulesoft for streaming data updates, integrated knowledge articles |

## Salesforce – Bedrock Custom Model Import migration
| Item | Detail from chunk |
|---|---|
| Migration | Custom fine-tuned LLMs (Llama, Qwen, Mistral) from Amazon SageMaker to serverless via Amazon Bedrock Custom Model Import; SageMaker CPU proxy layer for backward compatibility |
| Outcomes | 30% reduction in model deployment time; up to 40% cost savings via pay-per-use; scalable performance with automatic model scaling |

## Salesforce – AIMS multi-layered caching
| Item | Detail from chunk |
|---|---|
| Problem | 400ms P90 latency for metadata retrieval; outages during database failures impacting AI inference |
| Fix | L1 client-side caching for sub-millisecond access + L2 service-level caching for resilience, with configurable TTLs |
| Outcomes | >98% reduction in metadata fetch latency; end-to-end P90 improved 27% (15s to 11s); 65% availability maintained during complete backend outages |

## Salesforce – SageMaker AI inference components for GPU efficiency
| Item | Detail from chunk |
|---|---|
| Problem | Underutilized high-performance instances for large models (incl. CodeGen) and over-provisioning for high-traffic medium models |
| Fix | Amazon SageMaker AI inference components to deploy multiple models on shared endpoints; granular resource allocation, dynamic scaling, intelligent model packing |
| Outcome | Up to eight-fold reduction in infrastructure costs while maintaining high performance and reducing operational complexity |

## Sentry – MCP servers for error monitoring
| Item | Detail from chunk |
|---|---|
| First server | MCP server integrating error monitoring with AI coding assistants; exposes `get_issue_details` and `begin_sentry_issue_fix` (triggering Sentry internal AI agent); 60M monthly requests for 5,000+ organizations; lessons: comprehensive observability, prompt engineering with examples/chaining for tool descriptions, AI-filtered responses to manage context pollution |
| Hosted server | Production-ready on Cloudflare Workers + Durable Objects with OAuth; 16 tool calls to retrieve project info, analyze errors, trigger Seer agent root cause analysis; addresses LLMs' lack of current operational context |

## ServiceNow – Multi-agent customer lifecycle + foundation models
| Item | Detail from chunk |
|---|---|
| Multi-agent system | Unifies sales/customer success from lead qualification to advocacy; LangGraph modular orchestration with supervisor pattern + specialized subagents; LangSmith tracing/debugging and LLM-as-a-judge with custom metrics; testing phase with human-in-the-loop and automated golden dataset creation |
| ServiceNow / SLB on Nvidia DGX Cloud on AWS | ServiceNow: 5–15B parameter LLMs for enterprise automation, frontier-level reasoning on single GPUs with Run AI orchestration; SLB: domain-specific multi-modal foundation models for seismic/petrophysical data, often requiring customer-specific fine-tuning for trust |

## Shopify – Sidekick context engineering and evaluation
| Item | Detail from chunk |
|---|---|
| Sidekick scale | AI assistant for millions of merchants; agentic architecture with 20+ tools |
| Context engineering | Aggressive token management, three-tier memory (explicit preferences, implicit profiles, episodic RAG), just-in-time instruction injection; +5–10% instruction adherence, reduced jailbreak attempts |
| Tool complexity fix | Just-in-Time (JIT) instructions for dynamic localized guidance vs monolithic prompts |
| LLMOps eval | Human-correlated LLM-as-a-Judge on Ground Truth Sets + LLM merchant simulator for pre-production; GRPO fine-tuning with reward-hacking mitigation via procedural validators and LLM judges |

## Shopify – Global Catalogue for product listings
| Item | Detail from chunk |
|---|---|
| Purpose | Standardize billions of fragmented listings via multimodal LLMs into machine-readable format for AI commerce |
| Architecture | Four-layer; 10M+ daily updates; multi-task vision language models with selective field extraction during fine-tuning |
| Scale | 40M daily inferences at 500ms median latency with 40% reduced GPU usage; powers search, recommendations, conversational commerce |

## Sicoob / Holland Casino – Regulated GenAI
| Item | Detail from chunk |
|---|---|
| Sicoob (Brazilian finance) | LLMs on Amazon EKS with GPU instances; Karpenter, KEDA, vLLM; Llama/Mistral for cost-efficient inference in regulated environment |
| Holland Casino (Dutch gaming) | Amazon Bedrock + Agent Core with Anthropic Claude and Strands agents for management insight tools |
| Common | Compliant GenAI via security, governance, responsible AI in strict regulatory frameworks |

## Siteimprove – Bedrock AI accelerator to agentic AI
| Item | Detail from chunk |
|---|---|
| Scale | Tens of millions of monthly requests with enterprise security/cost efficiency |
| Stack | AWS Bedrock-based AI accelerator; Amazon Nova models for 75% cost reduction on certain workloads |
| Pattern | Batch processing, conversational remediation, multi-agent orchestration; staged human-in-the-loop to autonomous operations |

## Sixt – Project AIR customer service
| Item | Detail from chunk |
|---|---|
| System | Project AIR on Amazon Bedrock with Anthropic Claude; email classification, response generation, chatbot across 100+ countries; backend integration for multi-language inquiries |
| Outcomes | >90% classification accuracy (up from 70%); 70% cost reduction for classification; ideation to production in five months, expanding from email to messaging/chatbot |
