[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References
**In one sentence:** This chunk is the paper's bibliography tail plus the start of the appendices, listing cited model/API sources and cost/data details for the HELMET/RULER harnesses.
## Key points
- OpenAI GPT-5.6 Sol model docs at `https://developers.openai.com/api/docs/models/gpt-5.6-sol` were accessed October 13, 2026.
- OpenAI 2026 API Pricing Standard processing rates were accessed September 17, 2026, and development uses GPT-5.6 Sol Standard short-context rates of $4/$0.40/$20 per million ordinary-input/cache-read/output tokens for requests with at most 272K input tokens.
- Llama 3.1 8B Instruct is priced at USD 0.02/0.04 per million input/output tokens via DeepInfra rates quoted on OpenRouter (OpenRouter, 2026a) on October 4, 2026.
- Qwen2.5 Coder 3B is priced at USD 0.10/0.10 per million input/output tokens via the OpenRouter quotation (OpenRouter, 2026b) supplied by the manuscript author on October 4, 2026.
- Training rental estimate uses an H100 rate of $3.85 per GPU-hour (Nebius, 2026): NExt-Long's reported 64 GPUs for 15 hours costs an estimated $3,696.00, with a PolicyLong estimate of $1,858.82 by scaling approximate training FLOPs.
- The appendix reports 2,242 development and 59,826 test/evaluation records (62,068 total), broken down as HELMET 2,080/27,035 and RULER 112/32,388 plus LongBench-v2 50/403.
- Cited works in this chunk include Patel et al. 2025 LOTUS (VLDB 18(11):4171–4184), Qwen et al. 2024 Qwen2.5 technical report (arXiv:2412.15115), Xia et al. 2026 RRSI (arXiv:2609.24972), Yen et al. 2025 HELMET (ICLR), and Zhang et al. 2024 AFlow (arXiv:2410.10762).
---
## Cited references
**Covers:** bibliography entries present in the chunk

- "OpenAI. GPT-5.6 Sol. https://developers.openai.com/api/docs/models/gpt-5.6-sol. Accessed October 13, 2026."
- "OpenAI. 2026. API Pricing. https://developers.openai.com/api/docs/pricing. Standard processing rates. Accessed September 17, 2026."
- "OpenRouter. 2026a. Meta: Llama 3.1 8B Instruct. https://openrouter.ai/meta-llama/llama-3.1-8b-instruct. DeepInfra input/output rates: USD 0.02/0.04 per million tokens. Price quotation provided October 4, 2026."
- "OpenRouter. 2026b. Qwen2.5 Coder 3B. Input/output rates: USD 0.10/0.10 per million tokens. Price quotation supplied by the manuscript author on October 4, 2026."
- "Liana Patel, Siddharth Jha, Melissa Pan, Harshit Gupta, Parth Asawa, Carlos Guestrin, and Matei Zaharia. 2025. Semantic operators and their optimization: Enabling LLM-based data processing with accuracy guarantees in LOTUS. Proceedings of the VLDB Endowment, 18(11):4171–4184."
- "Qwen, An Yang, Baosong Yang, Beichen Zhang, Binyuan Hui, Bo Zheng, Bowen Yu, Chengyuan Li, Dayiheng Liu, Fei Huang, Haoran Wei, Huan Lin, Jian Yang, Jianhong Tu, Jianwei Zhang, Jianxin Yang, Jiaxi Yang, Jingren Zhou, Junyang Lin, and 24 others. 2024. Qwen2.5 technical report. arXiv preprint arXiv:2412.15115."
- "Peng Xia, Rujun Han, Zifeng Wang, Yanfei Chen, Yufan Zhuang, Yoonho Lee, Chengsong Huang, Han Yu, Zhongying CuiZhu, Yifei Ming, Huaxiu Yao, Burak Gokturk, Tomas Pfister, and Chen-Yu Lee. 2026. Rrsi: Regularized recursive self-improvement of agent harnesses. Preprint, arXiv:2609.24972."
- "Howard Yen, Tianyu Gao, Minmin Hou, Ke Ding, Daniel Fleischer, Peter Izsak, Moshe Wasserblat, and Danqi Chen. 2025. HELMET: How To Evaluate Long-Context Language Models Effectively And Thoroughly. In International Conference on Learning Representations (ICLR)."
- "Jiayi Zhang, Jinyu Xiang, Zhaoyang Yu, Fengwei Teng, Xionghui Chen, Jiaqi Chen, Mingchen Zhuge, Xin Cheng, Sirui Hong, Jinlin Wang, Bingnan Zheng, Bang Liu, Yuyu Luo, and Chenglin Wu. 2024. AFlow: Automating agentic workflow generation. Preprint, arXiv:2410.10762."

## Appendix A — Harnessed capabilities and primitives
**Covers:** Appendix A capability-decomposition list present in the chunk

Verbatim framing: "The following list summarizes the capability decompositions described for our HELMET and RULER harnesses. Capabilities are grouped by the transformation required to solve a task. Primitive names describe transformations, not particular code or prompt implementations. Multiple task families can share a decomposition."

| Capability in chunk | Supports (per chunk) |
|---|---|
| Matching and retrieval — "Keyword matching and lookup of matching records or values" | HELMET Recall and RULER needle retrieval |
| Relation and state tracking — "Relation following across records and state tracking through updates" | RULER variable tracking |
| Frequency-based selection — "Counting occurrences and ordering by frequency" | RULER common/frequent word extraction |
| Passage reranking — "Relevance judgement and ordering candidates" | HELMET Reranking |
| Example-based classification — "Rule inference from examples and classification into allowed labels" | HELMET ICL |
| Evidence-based answering — "Evidence selection of relevant passages and evidence integration into an answer" | HELMET RAG and LongQA, and RULER QA |

## Appendix A.1 — Primitive specifications and interfaces
**Covers:** Appendix A.1 Spec/Input/Output definitions present in the chunk

Verbatim framing: "For each primitive, Spec states the intended transformation, while Input and Output define its interface. These are abstract requirements, not implementation-specific data formats or guarantees of model accuracy."

- Keyword matching. Spec: "Locate occurrences satisfying the supplied lexical matching rules." Input: "Keywords, text records, and matching rules." Output: "Matching spans and their record identities."
- Lookup. Spec: "Retrieve records or values satisfying a search condition." Input: "Search condition and records." Output: "Matching records or values."
- Relation following. Spec: "Follow the specified relations from a starting entity across records to recover the requested entity or value." Input: "Starting entity, relations to follow, and records." Output: "Related entity or value."
- State tracking. Spec: "Apply events according to the supplied update rules and event order to determine the state at a requested time." Input: "Initial state, events, update rules, and requested time." Output: "State at the requested time."
- Counting. Spec: "Aggregate occurrences according to the supplied counting rules." Input: "Records and counting rules." Output: "A count or per-item counts."
- Ordering. Spec: "Arrange candidates according to the supplied scores, preferences, or ordering rules while preserving candidate identities." Input: "Candidates and ordering rules, including any required scores or comparison outputs." Output: "Ordered candidate IDs."
- Relevance judgement. Spec: "Assess how well a passage addresses the query, or compare the relevance of candidate passages." Input: "Query and passage(s)." Output: "Relevance score or passage preference."
- Rule inference. Spec: "Infer a mapping compatible with the supplied input–output examples and any candidate-rule constraints." Input: "Input–output examples and candidate rules, when supplied." Output: "Inferred mapping or compatible rule(s)."
- Classification. Spec: "Assign an input to an allowed label using the supplied examples or inferred mapping." Input: "Input to classify, allowed labels, and examples or mapping." Output: "Predicted label."
- Evidence selection. Spec: "Identify passages or spans relevant to answering the question while retaining their source identities." Input: "Question, candidate passages, and source IDs." Output: "Selected evidence with source IDs."
- Evidence integration. Spec: "Combine information from the supplied evidence to answer the question, preserving the relationships needed for the answer." Input: "Question, selected passages or evidence, and source IDs." Output: "Answer."

## Appendix B — Cost estimation details
**Covers:** Appendix B API-price and training-rental estimates present in the chunk

- Development API prices: "we apply GPT-5.6 Sol Standard short-context rates of $4/$0.40/$20 per million ordinary-input/cache-read/output tokens for requests with at most 272K input tokens (OpenAI, 2026)."
- Small-model prices: "price Llama3-8B at $0.02/$0.04 per million input/output tokens using DeepInfra's Llama 3.1 8B Instruct quotation on OpenRouter (OpenRouter, 2026a), and Qwen2.5-3B at $0.10/$0.10 using the Qwen2.5 Coder 3B quotation on OpenRouter (OpenRouter, 2026b)."
- Training rental: "At an H100 rental rate of $3.85 per GPU-hour (Nebius, 2026), NExt-Long's reported 64 GPUs for 15 hours (Gao et al., 2025b) cost an estimated $3,696.00."
- Scaling estimate: "Scaling by approximate training FLOPs F « 6T pP ` Lsdq, where T is the token budget, P the parameter count, L the layer count, s the sequence length, and d the hidden width, and assuming equal effective throughput per GPU gives a PolicyLong estimate of $1,858.82."

## Appendix C — Development and evaluation data
**Covers:** Appendix C Tables 5–7 values present in the chunk

Verbatim framing: "Table 5 breaks down the 2,242 development and 59,826 test/evaluation records reported in Section 4.1 by benchmark."

Table 5: Development and test/evaluation records by benchmark.

| Benchmark | Development | Test/evaluation | Total |
|---|---|---|---|
| HELMET | 2,080 | 27,035 | 29,115 |
| RULER | 112 | 32,388 | 32,500 |
| LongBench-v2 | 50 | 403 | 453 |
| Total | 2,242 | 59,826 | 62,068 |

Table 6: Full HELMET/RULER split by category, aggregated over five input lengths.

| Category | Development | Test | Total |
|---|---|---|---|
| Recall | 70 | 1,930 | 2,000 |
| RAG | 945 | 9,555 | 10,500 |
| ICL | 75 | 12,425 | 12,500 |
| Re-rank | 210 | 405 | 615 |
| LongQA | 450 | 1,050 | 1,500 |
| Citation | 30 | 970 | 1,000 |
| Summarization | 300 | 700 | 1,000 |
| HELMET subtotal | 2,080 | 27,035 | 29,115 |
| RULER | 112 | 32,388 | 32,500 |
| Total | 2,192 | 59,423 | 61,615 |

Table 7: Full HELMET/RULER split by benchmark input length.

| Input length | Development | Test | Total |
|---|---|---|---|
| 8K (8,192) | 458 | 11,865 | 12,323 |
| 16K (16,384) | 431 | 11,892 | 12,323 |
| 32K (32,768) | 438 | 11,885 | 12,323 |
| 64K (65,536) | 433 | 11,890 | 12,323 |
| 128K (131,072) | 432 | 11,891 | 12,323 |
| Total | 2,192 | 59,423 | 61,615 |

Note: the chunk states "Both partitions cover 34 subtasks at five benchmark input lengths, or 170 task–length cells each. These lengths describe benchmark inputs, not the context budget of an individual LLM call."
