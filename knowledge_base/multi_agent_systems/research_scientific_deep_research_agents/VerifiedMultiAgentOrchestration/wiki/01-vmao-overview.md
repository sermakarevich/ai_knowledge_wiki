[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# VMAO Overview: Verified Multi-Agent Orchestration
**In one sentence:** Verified Multi-Agent Orchestration (VMAO) coordinates specialized LLM agents through a Plan-Execute-Verify-Replan loop over a DAG of sub-questions with LLM-based completeness verification and configurable stop conditions, improving answer completeness from 3.1 to 4.2 and source quality from 2.6 to 4.1 (1–5 scale) on 25 expert-curated market research queries.
## Key points
- VMAO decomposes a complex query into a directed acyclic graph (DAG) of sub-questions with assigned agent types and dependencies for dependency-aware parallel execution with automatic context propagation.
- VMAO executes sub-questions through domain-specific agents in parallel where dependencies permit, addressing heterogeneous sources and diverse analytical expertise (financial, operational, competitive).
- VMAO verifies collective result completeness via LLM-based evaluation at the orchestration level, decoupled from individual agent implementations.
- When gaps are identified, VMAO adaptively replans by generating new sub-questions or marking incomplete ones for retry until stop conditions are met.
- Stop conditions balance answer quality against resource usage using completeness thresholds, confidence scores, and resource constraints.
- On 25 expert-curated market research queries, VMAO improves answer completeness from 3.1 to 4.2 and source quality from 2.6 to 4.1 (1–5 scale) compared to single-agent and static multi-agent baselines.
- Prior frameworks (debate-style, role-playing, AutoGen, MetaGPT) lack structured decomposition, completeness verification, or adaptive refinement; single-LLM methods (Chain-of-Thought, Tree-of-Thoughts, Self-Consistency, Self-Refine, Reflexion) operate at individual response level, not orchestration-level verification.
---
## Paper framing
**Covers:** Header + Abstract (arXiv:2603.11445v2 [cs.AI] 15 Mar 2026)

Published as a conference paper at ICLR 2026 Workshop on MALGAI.

Authors: Xing Zhang, Yanwei Cui, Guanghui Wang, Wei Qiu, Ziyuan Li, Fangwei Han, Yajing Huang, Hengzhi Qiu, Bing Zhu, Peiyang He (corresponding author: peiyan@amazon.com); affiliations: AWS Generative AI Innovation Center and HSBC.

> "We present Verified Multi-Agent Orchestration (VMAO), a framework that coordinates specialized LLM-based agents through a verification-driven iterative loop."

Abstract claims three key contributions:

| # | Contribution |
|---|---|
| 1 | Dependency-aware parallel execution over a DAG of sub-questions with automatic context propagation |
| 2 | Verification-driven adaptive replanning that uses an LLM-based verifier as an orchestration-level coordination signal |
| 3 | Configurable stop conditions that balance answer quality against resource usage |

Reported result (Abstract and Introduction):

| Metric (1–5 scale) | Baseline | VMAO |
|---|---|---|
| Answer completeness | 3.1 | 4.2 |
| Source quality | 2.6 | 4.1 |

Evaluation scope stated in chunk: 25 expert-curated market research queries, compared to a single-agent baseline (Abstract) / single-agent and static multi-agent baselines (Introduction).

## Introduction: coordination problem
**Covers:** Section 1 Introduction

Central coordination questions posed:

> "given a complex query that requires information from heterogeneous sources and diverse analytical expertise, how should agents be organized and assigned to sub-tasks? How can we ensure result quality without constant human oversight? When should the system stop iterating and synthesize a final answer?"

Market-research motivation: analysts gather data from internal databases, public filings, news sources, and competitor reports, then synthesize findings into actionable insights; information is scattered, analysis requires diverse expertise, and synthesis demands cross-referencing while resolving contradictions.

Prior gaps stated:

| Approach | Stated limitation |
|---|---|
| Debate-style (Du et al., 2023) | Improves reasoning quality but lacks structured task decomposition |
| Role-playing (Li et al., 2023) | Enables collaboration but provides no mechanism for verifying completeness |
| AutoGen (Wu et al., 2024) and MetaGPT (Hong et al., 2024) | Offer flexible interaction patterns, yet lack principled quality verification and adaptive refinement |

VMAO introduces three contributions (Introduction restatement):

1. DAG-Based Query Decomposition and Execution: sub-questions organized as DAG, enabling dependency-aware parallel execution with automatic context propagation from upstream results.
2. Verification-Driven Replanning: LLM-based verifier evaluates completeness at orchestration level, triggering adaptive replanning when gaps are identified.
3. Configurable Stop Conditions: termination based on completeness thresholds, confidence scores, and resource constraints.

## Related work
**Covers:** Section 2 Related Work

Multi-Agent Coordination and Tool Use: surveys (Wang et al., 2024; Xi et al., 2023); AutoGen uses conversational patterns, CAMEL employs role-playing, MetaGPT enforces software engineering workflows, HuggingGPT orchestrates specialized models via central controller; single-agent tool use: ReAct thought-action-observation paradigm, Toolformer self-supervised tool learning, ToolLLM scales to 16,000+ APIs; claim: these lines address coordination and tool use separately, but production systems require both.

Planning, Decomposition, and Verification: Chain-of-Thought, Tree-of-Thoughts, and Least-to-Most prompting decompose reasoning but within a single LLM; Self-Consistency aggregates multiple reasoning paths, Self-Refine iterates on single outputs, Reflexion uses verbal reinforcement — all at individual response level.

> "Missing from prior work is verification at the orchestration level: evaluating whether collective results from multiple agents adequately address the original query, and triggering targeted replanning when gaps are detected."

Agentic Search and Deep Research: Perplexity iteratively refines queries to synthesize web sources; deep research features in frontier models (OpenAI, 2025) perform extended multi-step investigation; stated as closed-source, making coordination mechanisms difficult to study or reproduce.

Our Approach summary: decompose into DAG assigned to domain-specific agents, execute in parallel with dependency-aware scheduling, verify collective completeness via LLM-based evaluation, adaptively replan to address gaps; evaluated on market research tasks.

## Framework architecture overview
**Covers:** Section 3 Framework Architecture, 3.1 Overview + Figure 1

> "VMAO operates through five phases: Plan, Execute, Verify, Replan, and Synthesize (Figure 1a)."

| Phase | Stated function |
|---|---|
| Plan | Decompose query into sub-questions with assigned agent types and dependencies |
| Execute | Run through specialized agents in parallel where dependencies permit |
| Verify | Evaluate completeness and identify gaps |
| Replan | Generate new sub-questions or mark incomplete ones for retry if deficiencies exist |
| Synthesize | Merge results into final answer with proper source attribution once stop conditions met |

Figure 1 description in chunk:

- (a) Plan-Execute-Verify-Replan Architecture: PLAN Query Decomp. → EXECUTE DAG Parallel → VERIFY LLM Complete. → (incomplete → REPLAN Gap Filling; stop conditions met → SYNTHESIZE Merge & Cite); iterative refinement loop.
- (b) Agent Taxonomy by Functional Tier: Tier 1 DATA (RAG, Web; Financial, Competitor), Tier 2 ANALYSIS (Analysis, Reasoning; Raw Data), Tier 3 OUTPUT (Document; Visualization); information flow from data gathering through analysis to output generation.

Chunk ends at line 141 with "Table 1: Sub-question structure generated by the QueryPlanner" (table body not included in chunk).

**Covers:** Header through Section 3.1 Overview, Figure 1, up to Table 1 header (chunk lines 1–141)
