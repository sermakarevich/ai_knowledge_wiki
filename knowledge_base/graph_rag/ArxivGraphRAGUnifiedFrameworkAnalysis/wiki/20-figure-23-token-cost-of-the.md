> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Figure 23: Token Cost of the Graph Building on Abstract QA Datasets

**In one sentence:** This chunk centers on Figure 23 (token cost of graph building on abstract QA datasets, split into prompt vs completion tokens) plus adjacent Figure 24, Exp.3 on LLM backbones, Exp.4 per-metric findings, and Appendix A.3 evaluation metrics.

## Key points

- Figure 23 reports "Token cost of the graph building on abstract QA datasets," broken into "Prompt token" and "Completion token" across the datasets "Mix," "MultihopSum," "Agriculture," "CS," and "Legal."
- Figure 24 reports "Token cost of index construction in abstract QA" and is explicitly "compared to the entity frequency-based retrieval strategy used in GGraphRAG."
- Exp.3 evaluates "all methods that support abstract QA on the MultihopSum dataset, using different LLM backbones," with Llama-3-8B results in Figure 26 and other models in Figures 29–31.
- Across backbones, abstract QA performance "remains relatively stable — especially when compared to the fluctuations seen in specific QA tasks," yet "all methods still lag behind GGraphRAG."
- The new method CheapRAG is compared "with five strong baselines under different LLM backbones," and "under the GPT-4o-mini backbone, CheapRAG achieves near-universal wins across all evaluated cases."
- Abstract QA uses 125 questions generated as "𝑁 = 5 user roles," each with "𝑁 associated tasks," and "for each (user, task) pair, 𝑁 abstract questions — yielding 5 × 5 × 5 = 125 questions per dataset."
- Abstract QA judging is an "LLM-based multi-dimensional comparison" on "comprehensiveness, diversity, empowerment, and overall quality," using "GPT-4o, to rank each baseline in comparison to our method."

---

## Figure 23: token cost of graph building

**Covers:** Figure 23 caption and axis/dataset labels

> "Figure 23: Token cost of the graph building on abstract QA datasets."

| Element in chunk | Exact text |
|---|---|
| Cost split | "Prompt token", "Completion token" |
| Datasets on axis | "Mix", "MultihopSum", "Agriculture", "CS", "Legal" |
| Y-axis ticks visible | "106", "105", "104" |

## Figure 24: token cost of index construction

**Covers:** Figure 24 caption and comparison note

> "Figure 24: Token cost of index construction in abstract QA."
> "compared to the entity frequency-based retrieval strategy used in GGraphRAG."

## Exp.3. Effect of LLM backbone

**Covers:** Exp.3 paragraph on MultihopSum abstract QA across backbones

Verbatim claims:

> "Exp.3. Effect of LLM backbone. We evaluate all methods that support abstract QA on the MultihopSum dataset, using different LLM backbones."
> "Results for Llama-3-8B are shown in Figure 26, while Figures 29 to 31 present results for the other models."
> "We observe that, across different backbones, the performance of each method on abstract QA tasks remains relatively stable — especially when compared to the fluctuations seen in specific QA tasks."
> "We note that all methods still lag behind GGraphRAG, further highlighting that community-level information is particularly beneficial for abstract QA tasks."
> "Moreover, we compare our newly proposed method, CheapRAG, with five strong baselines under different LLM backbones."
> "As shown in Figure 32, CheapRAG exhibits remarkable performance improvements as the model capacity increases."
> "Notably, under the GPT-4o-mini backbone, CheapRAG achieves near-universal wins across all evaluated cases, clearly demonstrating its strong generalization ability and effectiveness."

Adjacent win-rate tables in the chunk (Figures 25–27, MultihopSum, chunk sizes 600 / 1200 / 2400) use methods abbreviated VR, RA, GS, LR, FG across "(a) Comprehensiveness (b) Diversity (c) Empowerment (d) Overall"; example rows preserved verbatim from the extraction include Figure 25(a) "VR 50 27 32 78 56" and Figure 26(a) "GS 78 53 50 79 96" / "FG 5 6 4 8 50".

## Exp.4. More analysis (per-metric insights)

**Covers:** Exp.4 summary of per-metric results

> "Exp.4. More analysis. We have further analyzed the per-metric results across different methods, and summarize the key insights as follows:"

- "Comprehensiveness: GGraphRAG consistently achieves the highest scores, highlighting the strength of community-level retrieval in capturing global context."
- "By grouping semantically related content, communities help reduce fragmented evidence and support more holistic answers."
- "Diversity: Both RAPTOR and GGraphRAG perform strongly by aggregating information across multiple clusters or communities."
- "Empowerment: GGraphRAG and LightRAG jointly lead on this metric. Their retrieval strategies incorporate structured elements — entities, relations, and keywords — that provide concrete grounding for the model to generate actionable, role-relevant responses."
- "Overall: GGraphRAG consistently ranks first, with RAPTOR typically second."
- Advantage stated as "leveraging high-level summarized information — such as community reports and cluster-level chunks."
- Fragment in chunk: "generally proving more effective. Additionally, the results support the effectiveness of the Map-Reduce mechanism in filtering out irrelevant information during retrieval."

## A.3 Evaluation metrics

**Covers:** Appendix A.3, specific-QA and abstract-QA metrics

> "A.3 Evaluation metrics"
> "This section outlines the metrics used for evaluation."

| Metric group | Exact definition in chunk |
|---|---|
| Specific QA | "We use accuracy as the evaluation metric, based on whether the gold answers appear in the model's generated outputs, rather than requiring an exact match, following the approach in [4, 60, 76]." |
| Specific QA rationale | "This choice is motivated by the uncontrollable nature of LLM outputs, which often makes it difficult to achieve exact matches with standard answers." / "we prefer recall over precision as it better reflects the accuracy of the generated responses" |
| Abstract QA questions | "We adopt 125 questions following the prior works, such as GraphRAG [16], LightRAG [25], and FastGraphRAG [20]." |
| Abstract QA generation | "We use an LLM to generate abstract questions, as shown in Figure 34." |
| Ground-truth problem | "Defining ground truth for abstract questions, especially those involving complex high-level semantics, presents significant challenges." |
| Abstract QA judging | "we adopt an LLM-based multi-dimensional comparison method, inspired by [16, 25], which evaluates comprehensiveness, diversity, empowerment, and overall quality" / "We use a robust LLM, specifically GPT-4o, to rank each baseline in comparison to our method." |
| GPT-4o reasons | "(1) at the time when conducted our experiments, GPT-4o was one of the most advanced LLM, demonstrating strong zero-shot capabilities and superior performance in long-context understanding compared to other models, and (2) it provides the highest fluency, coherence, and factual consistency" |

Four metric definitions quoted verbatim:

- "Comprehensiveness. How much detail does the answer provide to cover all aspects and details of the question?"
- "Diversity. How varied and rich is the answer in providing different perspectives and insights on the question?"
- "Empowerment. How well does the answer help the reader understand and make informed judgments about the topic?"
- "Overall. Select an overall winner based on these categories."

**Covers:** Figure 23 token-cost comparison of methods (with adjacent Figure 24, Exp.3–Exp.4, Figures 25–27 tables, and Appendix A.3 metrics as extracted in this chunk).
