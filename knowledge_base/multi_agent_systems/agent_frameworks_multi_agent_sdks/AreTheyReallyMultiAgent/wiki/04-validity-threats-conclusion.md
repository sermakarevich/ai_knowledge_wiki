> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Validity Threats and Conclusion
**In one sentence:** The authors qualify their classification of 443 LangGraph systems with construct, internal, and external threats, then conclude that most systems are workflows or single-agent applications whose claims overstate agent counts, co-package agents in one container, hide agents beyond the outer graph, and pair multi-agent designs with frequently unisolated model-generated code.
## Key points
- Construct validity rests on a control-based definition of an agent, so alternative definitions based on prompted roles or LLM calls could yield different architectures.
- Topology is the least reliable architecture label (main-block κ = .68), particularly at the boundary between a coordinating agent and a dispatching step.
- For RQ2, agentic claims that do not specify multiplicity are mapped to the one-agent level, and any use of "agent" as a singular noun naming the system is recorded as a single-agent claim, neither of which necessarily reflects a deliberate statement about multiplicity.
- Internal threats include single-annotator coding of each remaining repository after pilot plus 10% main-block overlap, reporting agreement before reconciliation, possible shared bias from consulting LLMs during coding, and residual high-confidence errors despite double-coding README claims in pilot and validation sets plus a blind re-check of 30 repositories and joint review of low-confidence labels.
- Several deployment and capability indicators come from static extraction and may miss runtime behaviour, so the estimate of unisolated model-code execution is a lower bound while remotely deployed agents is an upper bound; temporal trends use repository creation dates and some repositories may be copies of the same project.
- External scope is limited to public Python-based LangGraph repositories with at least six stars and deployment artifacts, with median age 2.7 months, capturing shipped configurations rather than observed production deployments, so findings may not generalize to private, less popular, or other agent-framework systems.
- The conclusion over 443 systems is that most are workflows or single-agent applications, architectural claims frequently overstate agent counts, multiple agents are typically packaged within the same application container, agents are often hidden beyond the outer graph, and multi-agent architectures are associated with greater use of frequently unisolated model-generated code.
---
## Construct threats
**Covers:** Construct threats in chunk 04-construct-our-classification-relies-on-a

**Construct.** The classification relies on a control-based definition of an agent; alternative definitions based on prompted roles or LLM calls could yield different architectures. Topology is the least reliable label (main-block κ = .68), particularly at the boundary between a coordinating agent and a dispatching step. For RQ2, agentic claims that do not specify multiplicity are mapped to the one-agent level, "although these claims do not explicitly state an agent count"; likewise, "the codebook records any use of 'agent' as a singular noun naming the system as a single-agent claim, which need not be a deliberate statement about multiplicity."

## Internal threats
**Covers:** Internal threats in chunk 04-construct-our-classification-relies-on-a

**Internal.** Architecture labels were independently coded in the pilot and the 10% main-block overlap; one annotator coded each remaining repository and most divergence cases, with agreement reported before reconciliation. Annotators may have consulted LLMs during coding, potentially introducing shared biases. Both annotators independently coded README claims in the pilot and validation sets, followed by a blind re-check of 30 repositories and joint review of low-confidence labels, while high-confidence errors may remain undetected. Several deployment and capability indicators come from static extraction and may miss runtime behaviour. The estimate of unisolated model-code execution is a lower bound, while remotely deployed agents is an upper bound. Temporal trends use repository creation dates, and some repositories may be copies of the same project.

## External threats
**Covers:** External threats in chunk 04-construct-our-classification-relies-on-a

**External.** The corpus is limited to public Python-based LangGraph repositories with at least six stars and deployment artifacts. The systems are relatively young (median age 2.7 months), and the analysis captures shipped configurations rather than observed production deployments. "Findings may therefore not generalize to private, less popular, or other agent-framework systems."

## Conclusion
**Covers:** Section 7 Conclusion in chunk 04-construct-our-classification-relies-on-a

The authors report: "We empirically studied 443 open-source LangGraph systems to understand how agents are implemented, described, and deployed." Their stated findings are that "most systems are workflows or single-agent applications, architectural claims frequently overstate the number of agents, and multiple agents are typically packaged within the same application container," and that "agents are often hidden beyond the outer graph, while multi-agent architectures are associated with greater use of model-generated code, frequently without isolation."

Stated implications: "These results provide an empirical foundation for researchers to develop more representative agent benchmarks and datasets, practitioners to evaluate agent architectures beyond repository claims, and tool developers to improve architecture analysis and deployment support." The broader point is that "our study highlights the importance of examining source-level execution control and deployment configurations to understand how agentic systems are built and shipped in practice."

## References listed in this chunk
**Covers:** References in chunk 04-construct-our-classification-relies-on-a

The chunk lists references including Anthropic (2024) Building Effective Agents; Asgari et al. (2025); Cemri et al. (2025) Why Do Multi-Agent LLM Systems Fail? (NeurIPS Datasets and Benchmarks Track); Galster et al. (2026); Gorla et al. (2014); Guo et al. (2024); Hong et al. (2024) MetaGPT (ICLR); LangChain (2024) LangGraph; LangChain (2026a) RemoteGraph; LangChain (2026b) Workflows and Agents; Liesenfeld and Dingemanse (2024); LinuxFoundation (2026) Agent2Agent (A2A) Protocol Specification; Mastouri, Ksontini, and Barrak (2026) replication package, Zenodo https://doi.org/10.5281/zenodo.24770819; Mei et al. (2025) AIOS (COLM); Microsoft (2026); Nickerson, Varshney, and Muntermann (2013); Pan et al. (2026); Prana et al. (2019); Rombaut (2026); Sumers et al. (2024); Sun (2026); Wu et al. (2024) AutoGen (COLM); Xi et al. (2025).
