[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Evaluation and Application References ([148]–[174])
**In one sentence:** This chunk is a bibliography batch listing references [148]–[174] on RAG evaluation frameworks, benchmarks, datasets, and domain applications cited by the survey.
## Key points
- RAGEval [148] is a scenario-specific RAG evaluation dataset generation framework, published as an ACL 2025 long paper on pages 8520–8544.
- CRAG [149] is a comprehensive RAG benchmark, published in NeurIPS volume 37 (2024) on pages 10470–10490.
- ARES [153] is an automated evaluation framework for RAG systems, published as a NAACL 2024 long paper on pages 338–354.
- BERGEN [154] is a benchmarking library for RAG, published in EMNLP 2024 Findings on pages 7640–7663.
- FlashRAG [155] is a modular toolkit for efficient RAG research, published in the ACM Web Conference 2025 companion proceedings.
- The batch includes foundational QA/knowledge-intensive datasets: QReCC-style information-seeking QA [150], QuALITY long-input QA [151], SQuAD [158], MS MARCO [161], KILT [162], FEVER [163], and ASQA [164].
- The batch includes newer agentic and diagnostic benchmarks: AgenticRAGTracer hop-aware benchmark (ACL 2026 Findings, pp. 1301–1335) [166], DeepResearch Bench for deep research agents (ICLR 2026, pp. 42414–42448) [167], and Fact-Fetch-Reason unified RAG evaluation (NAACL 2025, pp. 4745–4759) [168].
- The batch includes domain-specific RAG benchmarks for medicine [173] (ACL 2024 Findings, pp. 6233–6251), finance FinGEAR [174] (EMNLP 2025 Findings, pp. 7239–7255), recommendation G-Refer [172], personalization LaMP-QA [171], and conversation ChatQA [170].
---
## Evaluation frameworks and toolkits
**Covers:** Refs [148], [153]–[155]

| Ref | Work | Claim in chunk |
|-----|------|----------------|
| [148] | Kunlun Zhu, Yifan Luo, Dingling Xu et al. "RAGEval: Scenario Specific RAG Evaluation Dataset Generation Framework." ACL 2025 (Vol. 1: Long Papers), pp. 8520–8544. ISBN 979-8-89176-251-0. doi: 10.18653/v1/2025.acl-long.418. | Scenario-specific RAG evaluation dataset generation framework. |
| [153] | Jon Saad-Falcon et al. "ARES: An Automated Evaluation Framework for Retrieval-Augmented Generation Systems." NAACL 2024 (Vol. 1: Long Papers), pp. 338–354. doi: 10.18653/v1/2024.naacl-long.20. | Automated evaluation framework for RAG systems. |
| [154] | David Rau et al. "BERGEN: A benchmarking library for retrieval-augmented generation." EMNLP 2024 Findings, pp. 7640–7663. doi: 10.18653/v1/2024.findings-emnlp.449. | Benchmarking library for RAG. |
| [155] | Jiajie Jin et al. "FlashRAG: A modular toolkit for efficient retrieval-augmented generation research." ACM Web Conference 2025 Companion. doi: 10.1145/3701716.3715313. | Modular toolkit for efficient RAG research. |

## Comprehensive and diagnostic benchmarks
**Covers:** Refs [149], [152], [165]–[169]

| Ref | Work | Claim in chunk |
|-----|------|----------------|
| [149] | Xiao Yang et al. "CRAG - Comprehensive RAG Benchmark." NeurIPS vol. 37 (2024), pp. 10470–10490. doi: 10.52202/079017-0335. | Comprehensive RAG benchmark. |
| [152] | Jiawei Chen et al. "Benchmarking large language models in retrieval-augmented generation." AAAI 2024, 38(16):17754–17762. doi: 10.1609/aaai.v38i16.29728. | Benchmarking LLMs in RAG. |
| [165] | Shengyao Zhuang et al. "Towards retrieving interaction spaces for agentic search," 2026. arXiv:2606.06880. | Agentic search interaction spaces. |
| [166] | Qijie You et al. "AgenticRAGTracer: A Hop-Aware Benchmark for Diagnosing Multi-Step Retrieval Reasoning in Agentic RAG." ACL 2026 Findings, pp. 1301–1335. ISBN 979-8-89176-395-1. doi: 10.18653/v1/2026.findings-acl.66. | Hop-aware benchmark for diagnosing multi-step retrieval reasoning in agentic RAG. |
| [167] | Mingxuan Du et al. "DeepResearch Bench: A Comprehensive Benchmark for Deep Research Agents." ICLR 2026, vol. 2026, pp. 42414–42448. | Comprehensive benchmark for deep research agents. |
| [168] | Satyapriya Krishna et al. "Fact, Fetch, and Reason: A Unified Evaluation of Retrieval-Augmented Generation." NAACL Nations of the Americas 2025 (Vol. 1: Long Papers), pp. 4745–4759. ISBN 979-8-89176-189-6. doi: 10.18653/v1/2025.naacl-long.243. | Unified evaluation of RAG. |
| [169] | Mikhail Baklanov et al. "CounterMem: Counterfactual evaluation of non-parametric memory use in retrieval-augmented generation." EMNLP 2026 Findings, pp. 22332–22348. | Counterfactual evaluation of non-parametric memory use in RAG. |

## QA and knowledge-intensive datasets reused for RAG
**Covers:** Refs [150]–[151], [156]–[164]

| Ref | Work | Claim in chunk |
|-----|------|----------------|
| [150] | Pradeep Dasigi et al. "A dataset of information-seeking questions and answers anchored in research papers." NAACL 2021, pp. 4599–4610. doi: 10.18653/v1/2021.naacl-main.365. | Information-seeking QA anchored in research papers. |
| [151] | Richard Yuanzhe Pang et al. "QuALITY: Question answering with long input texts, yes!" NAACL 2022, pp. 5336–5358. doi: 10.18653/v1/2022.naacl-main.391. | Question answering with long input texts. |
| [156] | Alex Mallen et al. "When Not to Trust Language Models: Investigating Effectiveness of Parametric and Non-Parametric Memories." ACL 2023. | Effectiveness of parametric vs. non-parametric memories. |
| [157] | Jonathan Berant et al. "Semantic Parsing on Freebase from Question-Answer Pairs." EMNLP 2013. | Semantic parsing on Freebase from QA pairs. |
| [158] | Pranav Rajpurkar et al. "SQuAD: 100,000+ Questions for Machine Comprehension of Text." EMNLP 2016. | 100,000+ questions for machine comprehension. |
| [159] | Ofir Press et al. "Measuring and Narrowing the Compositionality Gap in Language Models." EMNLP 2023 Findings. | Compositionality gap in language models. |
| [160] | Mor Geva et al. "Did Aristotle Use a Laptop? A Question Answering Benchmark with Implicit Reasoning Strategies." TACL 2021. doi: 10.1162/tacl_a_00370. | QA benchmark with implicit reasoning strategies. |
| [161] | Tri Nguyen et al. "MS MARCO: A Human Generated MAchine Reading COmprehension Dataset." arXiv:1611.09268, 2016. | Human-generated machine reading comprehension dataset. |
| [162] | Fabio Petroni et al. "KILT: a benchmark for knowledge intensive language tasks." NAACL 2021, pp. 2523–2544. doi: 10.18653/v1/2021.naacl-main.200. | Benchmark for knowledge intensive language tasks. |
| [163] | James Thorne et al. "FEVER: a Large-scale Dataset for Fact Extraction and VERification." NAACL 2018. | Large-scale dataset for fact extraction and verification. |
| [164] | Ivan Stelmakh et al. "ASQA: Factoid Questions Meet Long-Form Answers." EMNLP 2022. | Factoid questions with long-form answers. |

## Conversational, personalized, and domain applications
**Covers:** Refs [170]–[174]

| Ref | Work | Claim in chunk |
|-----|------|----------------|
| [170] | Zihan Liu et al. "ChatQA: Surpassing GPT-4 on conversational QA and RAG." NeurIPS 2024. doi: 10.52202/079017-0493. | Conversational QA and RAG surpassing GPT-4 (per title). |
| [171] | Alireza Salemi and Hamed Zamani. "LaMP-QA: A benchmark for personalized long-form question answering." EMNLP 2025, pp. 1139–1159. doi: 10.18653/v1/2025.emnlp-main.60. | Benchmark for personalized long-form QA. |
| [172] | Yuhan Li et al. "G-Refer: Graph retrieval-augmented large language model for explainable recommendation." ACM Web Conference 2025, pp. 240–251. doi: 10.1145/3696410.3714727. | Graph RAG LLM for explainable recommendation. |
| [173] | Guangzhi Xiong et al. "Benchmarking retrieval-augmented generation for medicine." ACL 2024 Findings, pp. 6233–6251. doi: 10.18653/v1/2024.findings-acl.372. | Benchmarking RAG for medicine. |
| [174] | Ying Li et al. "FinGEAR: Financial mapping-guided enhanced answer retrieval." EMNLP 2025 Findings, pp. 7239–7255. doi: 10.18653/v1/2025.findings-emnlp.382. | Financial mapping-guided enhanced answer retrieval. |

**Covers:** Refs [148]–[174], survey pp. 36–38
