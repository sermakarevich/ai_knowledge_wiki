[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Which Agent Causes Task Failures and When? — Problem Framing
**In one sentence:** The paper proposes automated failure attribution for LLM multi-agent systems — identifying the responsible agent and step — introduces the Who&When dataset of 127 systems with fine-grained annotations, and finds even the best method reaches only 53.5% agent accuracy and 14.2% step accuracy.
## Key points
- Failure attribution means identifying the agent and step responsible for task failures, providing crucial clues for system debugging.
- The authors formulate automated failure attribution for LLM multi-agent systems as a new research area, noting it remains underexplored and labor-intensive.
- They introduce the Who&When dataset with extensive failure logs from 127 LLM multi-agent systems plus fine-grained annotations linking failures to specific agents and decisive error steps.
- They develop and evaluate three automated failure attribution methods, summarizing their corresponding pros and cons.
- The best method achieves 53.5% accuracy at identifying failure-responsible agents but only 14.2% at pinpointing failure steps, with some methods performing below random.
- SOTA reasoning models such as OpenAI o1 and DeepSeek R1 fail to achieve practical usability on this task.
- LLM-powered multi-agent systems are built from interactive agents collaborating toward shared goals, with applications including coding, scientific discovery, and complex real-world challenges.
- Current practice refines systems iteratively — evaluate on benchmarks, manually attribute failures, refine — but manual attribution demands substantial labor, domain expertise, and grows harder as systems add components.
---
## Abstract: automated failure attribution
**Covers:** Title, authors, arXiv:2505.00212v3 [cs.MA] 2 Jun 2025, Abstract

Failure attribution in LLM multi-agent systems — "identifying the agent and step responsible for task failures" — "provides crucial clues for systems debugging but remains underexplored and labor-intensive." The paper proposes and formulates "a new research area: automated failure attribution for LLM multi-agent systems."

To support this, it introduces "the Who&When dataset, comprising extensive failure logs from 127 LLM multi-agent systems with fine-grained annotations linking failures to specific agents and decisive error steps." Using Who&When, the authors "develop and evaluate three automated failure attribution methods, summarizing their corresponding pros and cons."

> "The best method achieves 53.5% accuracy in identifying failure-responsible agents but only 14.2% in pinpointing failure steps, with some methods performing below random. Even SOTA reasoning models, such as OpenAI o1 and DeepSeek R1, fail to achieve practical usability."

The authors conclude: "These results highlight the task's complexity and the need for further research in this area." Code and dataset are stated as available in the public repository. Bibliographic details in chunk: ICML 2025 (42nd International Conference on Machine Learning, Vancouver, Canada, PMLR 267); correspondence to Shaokun Zhang <shaokun.zhang@psu.edu>; equal-contribution authors Shaokun Zhang and Ming Yin.

## Introduction: why manual attribution does not scale
**Covers:** Section 1 Introduction (opening)

LLMs reframed as agents are composed into "agentic multi-agent systems — composed of interactive, LLM-powered agents collaborating to achieve shared goals," which "has garnered significant attention." These systems "have demonstrated remarkable potential across various domains, including coding ..., scientific discovery ..., and addressing complex real-world challenges."

Once constructed, "these systems are typically refined through an iterative process when they fail in specific scenarios: evaluation against established benchmarks, followed by manual failure attribution and system refinement. This cycle repeats until the desired outcomes are achieved."

Failure attribution — "identifying the components of the system that directly lead to task failures — is a crucial step that serves as the foundation for guiding improvements." Per Figure 1 caption in the chunk, this process "has received limited attention in existing research" and "is typically performed manually, demanding substantial labor and specialized expertise," while "in this study, we explore the potential for automating this process."

Manual attribution requires "analyzing complex historical logs and navigating the technical intricacies of the system," and "mapping benchmark evaluation results to failure components is heavily dependent on domain expertise." "As systems grow in complexity, this challenge becomes increasingly difficult due to the growing number of components that must be considered when conducting failure attribution."
