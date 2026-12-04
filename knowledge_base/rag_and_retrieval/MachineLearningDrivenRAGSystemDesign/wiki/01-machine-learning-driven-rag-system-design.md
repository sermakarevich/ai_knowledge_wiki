[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Machine Learning-Driven RAG System Design
**In one sentence:** The paper treats RAG configuration tuning as a surrogate prediction problem, showing ML models can predict performance from config parameters, transfer across chemistry domains, and optimize much faster than brute-force evaluation.
## Key points
- RAG performance depends on many interacting choices (chunk size, retriever type, reranking), whose non-linear interactions make brute-force tuning costly because each config needs full pipeline execution.
- The authors evaluate 648 configurations per domain across three chemistry QA domains and publicly release the config-plus-metrics datasets.
- Surrogate models predicting evaluation metrics from configuration parameters reach R2 ≥ 0.84 across all metrics and domains.
- SHAP-IQ-based analysis of the surrogates finds consistent parameter interaction patterns across domains despite different corpus characteristics.
- Two metrics — Golden DOI Recall and Scientific Fact Recall — transfer to unseen domains without target-domain training data; with 10% target-domain data, transfer succeeds across all six metrics for selected domain pairs.
- Optimizing over an expanded space of 61,152 candidates, surrogates recover top configs in seconds rather than days, with gains up to +0.09 in key retrieval and generation metrics.
- Counter-intuitive findings: reranking can hurt, hybrid search is not always beneficial, and LLM choice is not the dominant factor.
---
## Paper identity and abstract
**Covers:** Title block, authors, arXiv ID, Abstract

Title: Machine Learning-Driven RAG System Design. Authors: Anastasia Orlova, Nina Gubina, Aleksei Dmitrenko, Arsen Sarkisyan, Nikita Vetoshkin, Anastasiia Gorbunova, Ivan Dubrovsky, Julia Razlivina, Bogdan Neterebskii, Andrei Dmitrenko; affiliations: Center for AI in Chemistry (ITMO), NSS Lab AI Institute (ITMO), D ONE AG Zurich. arXiv:2611.36150v2 [cs.AI] 2 Dec 2026. Presented at 40th Conference on Neural Information Processing Systems (NeurIPS 2026).

Verbatim core claim from Abstract:

> "we propose to treat RAG optimization as a prediction problem, using surrogate models to approximate the functional dependencies between configuration parameters and performance metrics."

| Fact | Value (from chunk) |
|---|---|
| Configs evaluated per domain | 648 |
| Chemistry QA domains | 3 |
| Surrogate accuracy | R2 ≥ 0.84 across all metrics and domains |
| Expanded search space for optimization | 61,152 candidates |
| Gain from surrogate-optimized configs | up to +0.09 in key retrieval and generation metrics |
| Zero-shot transfer | 2 transfer-robust metrics without target data |
| Few-shot transfer | full transfer across all six metrics with 10% target-domain data for selected pairs |
| Code/dataset | https://github.com/ai-chem/RAG-system-design |

## Introduction
**Covers:** Section 1 (Introduction)

A typical RAG system has a retrieval component fetching passages plus a generative model conditioning on passages and query. Tuning is hard because choices interact in complex, non-linear ways, and optimal configs vary across domains due to content structure, terminology, and query distributions.

Chemistry is used as testbed: documents are long, dense with domain terminology and illustrations; small retrieval errors cause large answer-accuracy drops; chemistry spans subfields with distinct data and language patterns.

Research question (verbatim paraphrase kept close to source): "Can RAG performance be modeled with a surrogate that generalizes across different domains and supports efficient optimization?"

Four contributions as listed in the chunk:

1. ML models predict RAG metrics from config parameters with R2 ≥ 0.84 across domains/metrics; datasets released.
2. Feature importance shows consistent importance/interaction patterns across domains, plus findings contradicting assumptions: "reranking can hurt performance, hybrid search is not always beneficial, and LLM choice is not the dominant factor."
3. Golden DOI Recall and Scientific Fact Recall are robust under transfer; 10% target-domain data enables transfer across all metrics for selected pairs.
4. Surrogate-guided optimization, validated in real experiments, improves overall quality even when optimizing only two target metrics: "gains of up to +0.08 in Cosine Similarity, +0.09 in ROUGE-L Recall, and +0.06 in Golden DOI MRR across non-target metrics."

## Related Work (partial)
**Covers:** Section 2 opening, "RAG for scientific QA"

RAG is the dominant paradigm for scientific QA where factual precision, multi-step reasoning, and domain knowledge matter. Chemistry QA covers molecular properties, reaction conditions, and experimental protocols with dedicated evaluation frameworks. Prior works focus on dataset construction and end-to-end evaluation with fixed or heuristically tuned configs, leaving cross-domain generalization of configs unstudied. The paper claims to fill this gap by showing surrogates trained on one chemical domain can guide optimization in another.
