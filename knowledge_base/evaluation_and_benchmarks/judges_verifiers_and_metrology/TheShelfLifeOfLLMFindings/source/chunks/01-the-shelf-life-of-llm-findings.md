# **The Shelf Life of LLM Findings**

## **The Shelf Life of LLM Findings**

**Owen Queen** **James Zou**


Stanford University


**Abstract**


Published findings about large language models (LLMs) shape research, deployment decisions, and public perception about LLM capabilities. Empirical LLM research has often focused
on characterizing specific failure modes to track capabilities, risks, and biases, but these studies
rarely follow up on such claims as new model generations are released. In this work, we present
a longitudinal re-evaluation of 50 findings across 20 models from eight developers, released
between July 2024 and September 2026. We implement paper-specific tests, check reproduction
against original results, and measure how much of each reference effect remains across model
releases. We standardize the re-evaluation of empirical claims about LLMs across a variety of
claim types, allowing us to map their persistence over successive model releases. Of the 50
findings, 22 (44%) have expired, 17 (34%) have weakened, eight (16%) persist, and three (6%)
have strengthened. All nine reasoning findings have expired or weakened, whereas persistent
and strengthened findings predominantly concern preferences and judgment, including sycophancy, evaluator self-preference, and nonuniform sampling. Among the 22 expired findings, we
estimate that the time from publication to expiration is about 14.7 months. This work provides
a framework for revisiting empirical LLM findings and updating expectations about which
behaviors carry over to newer models. Through this retrospective study, we call attention to
the fragility of empirical findings about LLMs, motivating new ways to dynamically test LLM
failure modes.


[Code](https://github.com/zou-group/llm-claims-shelf-life) [Blog Post](https://zou-group.github.io/llm-claims-shelf-life/)





### **1 Introduction**


How long does a published finding about LLMs remain true? In 2023, researchers asked ChatGPT
to write short literature reviews and found that 55% of its references were fabricated [1]. On the
same prompts, our automated checker flagged 59% of GPT-3.5 Turbo references as fabricated,
compared with approximately 1% for Claude Sonnet 5.5 and 0% for GPT-6.1 Sol (Figure 1g). The
original claim no longer holds in modern models.


Empirical findings influence which failure modes researchers investigate, which safeguards developers prioritize, and how the community judges model reliability. These observations concern
particular models, prompts, and evaluation settings, yet descriptions such as “LLMs cannot reverse
learned relations” [2] or “LLM judges prefer their own answers” [3] often outlive the systems on
which they were established. As models change, some limitations may disappear while other
behaviors remain stable or become stronger. We cannot assume claims made on yesterday’s LLMs
hold on today’s models.


In this work, we seek to establish a “shelf life” for empirical findings about LLMs. We revisit 50
findings (Figure 1) spanning reasoning, factuality, social bias, sycophancy, safety, and model-based
evaluation. We implement each experimental setup in a shared pipeline, check reproduction on
original models or labeled substitutes where possible, and evaluate a panel of 20 open- and closedweight models. To compare results across claims, we normalize each paper’s metric to a common
scale. We then estimate how these effects change with model release date, classify findings as


1

**a** **Find papers** **b** **Reproduce** **c** **Shorten test** **d** **Evaluate panel** **e** **Measure lifespan**



![](../images/source-p2-1.png)



![](../images/source-p2-2.png)



Paper vs. rerun

|aper|Col2|Col3|
|---|---|---|
|A<br>B<br>erun|A<br>B<br>erun|A<br>B<br>erun|



A B


Check the contrast













**f** **g** **Fabricated references**



|GPT-3.5 Turbo<br>Qwen3.7-Flash|Col2|Col3|
|---|---|---|
|Claude Sonnet 5.5 (1.4%)<br>GPT-6.1 Sol (0%)|Claude Sonnet 5.5 (1.4%)<br>GPT-6.1 Sol (0%)|Claude Sonnet 5.5 (1.4%)<br>GPT-6.1 Sol (0%)|
||||


2024 2025 2026
Model release date



![](../images/source-p2-3.png)







![](../images/source-p2-4.png)





100%


80%


60%


40%


20%


0%



**Expired (22)** Effect largely faded


**Weakened (17)** Smaller effect


**Persists (8)** Effect still holds


**Strengthened (3)** Larger effect



![](../images/source-p2-5.png)



**Figure** **1:** We find published claims (a), reproduce the reported effects (b), and recommend the smallest
paired test that meets detection and precision targets (c). We evaluate 50 findings across 20 models (d) and
estimate when each effect falls below the expiration threshold (e). By September 2026, 39 of the 50 findings
had expired or weakened (f). On the same 42 literature-review prompts, our checker flagged 59% of GPT-3.5
Turbo references as fabricated and 0% of GPT-6.1 Sol references (g). The cards show the first two references
each model gave for one prompt; struck-through references match no published record, and ticks mark real
publications. The curve shows the fitted fabrication rate by model release date, and the dashed line marks the
original study’s 55% rate.


expired, weakened, persistent, or strengthened, and estimate how long after publication expired
findings cross the expiration threshold.


We present three central contributions: 1) a cross-generation retrospective study of 50 published
findings over 1,000 model–claim combinations, with paper-specific implementations and reproduction checks driven by agentic AI; 2) a framework for measuring effect retention and estimating
when findings expire, with model-level uncertainty and sensitivity analyses; and 3) evidence that
78% of tested findings have expired or weakened, including all nine reasoning findings, while
preferences such as evaluator self-preference and nonuniform sampling strengthen. These results
show which published observations need updating and which continue to describe recent models.
Further, this analysis establishes that empirical LLM claims cannot be assumed to hold on newer
generations of models, prompting re-testing of common LLM assumptions.





### **2 Related Work**


**Benchmarking LLMs.** Benchmarks measure what models can do across academic subjects [4, 5],
on specialized tasks in science and computing [6–8], and in behavioral tests such as whether a


2

model agrees with a user’s stated opinion [9]. Benchmarks compare models on a common task,
while we revisit each paper’s task to measure how much of its reported effect survives in later
releases.


**LLM performance over time.** Longitudinal evaluations track how model performance and the
tests used to measure it change over time. Previous work has found that older benchmarks are
more likely to saturate [10], and updates to a deployed service can change how often it returns
executable code [11]. Where these studies track a benchmark or service, we follow individual
published findings across releases to estimate when each expires, providing more granular data on
specific capabilities over time.


**Reproducing AI research.** Reproduction studies ask whether published results hold when researchers repeat or audit an experiment. Agents have rerun experiments from ICML papers and
checked NeurIPS papers against their released code [12, 13]. Other studies have tested whether
replacing the model preserves findings in knowledge engineering or code generation [14, 15]. We
extend these checks across domains by tracing 50 findings on the same panel of 20 models and
estimating how long each effect lasts; however, we focus not only on reproducing claims but also
on running these claims on newer models not originally used by authors.
