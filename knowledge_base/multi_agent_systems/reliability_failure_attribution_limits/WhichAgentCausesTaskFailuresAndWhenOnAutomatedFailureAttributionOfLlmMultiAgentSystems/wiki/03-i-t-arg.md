> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Failure Attribution Target (i*, t*) and the Who&When Dataset
**In one sentence:** The paper defines automated failure attribution as predicting the failure-responsible agent and decisive error step `(i*, t*)` and introduces the Who&When dataset of 127 LLM multi-agent systems with 184 annotated failure tasks to benchmark that prediction.
## Key points
- Failure attribution is formalized as `(i*, t*) = arg min t` over `(i,t) in C(tau)`, selecting the pair with the highest decisive error indicator at the earliest time step.
- The research problem is the automatic identification of that `(i*, t*)` in LLMs-powered multi-agent systems.
- The Who&When dataset comprises failure logs from 127 LLM multi-agent systems, covering both algorithm-generated and human-crafted systems.
- Each failure log is annotated with the failure-responsible agent (who), the decisive error step (when) directly responsible for the failure, plus a natural-language explanation, totaling 184 distinct failure annotation tasks.
- Algorithm-generated systems are built with the CaptainAgent algorithm (Song et al., 2024) from the AG2 library for data instances from the GAIA and AssistantBench validation sets, with all agents and CaptainAgent based on GPT-4o `2024-08-01-preview`.
- Only the final (optimized) multi-agent configurations plus execution history are kept, and only systems that fail their queries are retained to capture mistakes leading to real-world task failure.
- The hand-crafted system is Magnetic-One (Fourney et al., 2024): five agents specializing in distinct capabilities such as web-browser operation and local-file navigation, evaluated on AssistantBench validation plus a random 30-instance GAIA subset, with the rest of GAIA excluded because its long-context logs are too complex to annotate.
---
## Formal definition of (i*, t*)
The chunk states:

> `(i*, t*) = arg min t, (i,t) in C(tau)`
> `which selects the pair (i*, t*) yielding the highest decisive error indicator with earliest time step. In this study, the research problem focuses on the automatic identification of the (i*, t*) in LLMs-powered multiple agent systems.`

## 3. The Who&When Dataset — overview
Quoted claims:

> `To advance research in this area, we introduce a dataset called Who&When. This dataset comprises extensive failure logs from 127 LLM multi-agent systems including both algorithm-generated and human-crafted systems.`
> `These logs are carefully annotated with labels that identify the failure-reponsible agents and the decisive error steps in agent cooperation directly responsible for problem-solving failures.`
> `Additionally, each annotation is supplemented with natural language explanations, culminating in 184 distinct failure annotation tasks.`
> `The dataset is specifically designed to detect the failure-reponsible agents (who) and the corresponding steps (when) within each failure log.`

## Algorithm-Generated Agentic Systems
- Method: `we first employ the CaptainAgent algorithm (Song et al., 2024) from the AG2 library` to automatically generate agentic systems `for each data instance sourced from the validation sets of the GAIA (Mialon et al., 2023) and AssistantBench (Yoran et al., 2024) benchmarks`.
- Construction: `it constructs a team of agents tailored to a given task, assigning appropriate agent names, prompts, and necessary tools` and `iteratively optimizes the agents' configuration until the task is successfully completed`.
- Selection: `we select only the final multi-agent configurations, along with the corresponding execution history, as these represent the optimized solutions for each query`.
- Model: `All agents within the constructed systems, as well as the CaptainAgent algorithm itself, are based on the GPT-4o on 2024-08-01-preview version.`
- Filtering: `we retain only those agentic systems that fail to successfully address the queries associated with each data instance from these benchmarks`, because the objective is to capture `mistakes made by agents that lead to failures in solving real-world problems within agentic systems`.

## Hand-Crafted Agentic Systems
- System: `a meticulously hand-crafted, mature multi-agent system, Magnetic-One (Fourney et al., 2024), to ensure the representation of realistic and highly refined agentic systems`.
- Description: `a generalist agentic system designed to handle a broad range of tasks` comprising `five carefully crafted agents, each specializing in distinct capabilities, such as operating a web browser or navigating local files`.
- Evaluation: `We evaluate Magnetic-One using the validation set from the AssistantBench (Yoran et al., 2024) benchmark, aggregating its failure logs for subsequent annotation.`
- GAIA sample: `We also test Magnetic-One on a randomly sampled subset of 30 instances from the GAIA (Mialon et al., 2023), incorporating the corresponding execution failure logs into the dataset.`
- Exclusion: `We exclude the rest of the GAIA dataset due to the complexity of annotating the long context logs produced by Magentic-One.`

## Annotation procedure and Figure 2
- Figure 2 caption (verbatim): `Statistical analysis of the annotation process: (1) Total labor cost for annotations in human hours. (2) The proportion of uncertain annotations to total annotations during the second round. (3) Initial disagreement rates between annotators (note that we make sure to reach a consensus through a careful discussion and voting process afterwards). These results highlight the challenges involved in performing manual failure attribution.`
- Annotation content: each annotation includes `reasoning behind the mistake in natural language`, and `each expert is required to categorize their annotations into two groups: those they are undoubtedly confident are correct and those they have any uncertainty about`.
- Round II: `people are instructed to make an agreement on all the uncertain annotations`, via `a collaborative discussion to reach a consensus`; `We do not simply follow the principle of majority rule; instead, we aim to ensure that everyone is persuaded and that a consensus is ultimately reached.`
- Round III: `a cross-validation procedure is employed. Each expert is asked to go through another expert's annotations to assess the consistency of the annotation standards. If any discrepancies or issues with the annotations are identified, the experts engage in further discussion and, if necessary, re-annotate the data according to the established guidelines until a consensus is reached.`
- Rationale: `Incorporating the viewpoints of multiple annotators and ensuring consensus among them, we aim to accurately reach the actual ground truth, as suggested by previous studies (Clemen, 1989; Zhuge et al., 2024).`
- The chunk ends at the headers `3.2. Decisive Error Annotation` and `3.3. Analysis` with no further body in this chunk.

**Covers:** Formal `(i*, t*)` definition through Section 3 Who&When dataset construction (CaptainAgent / Magnetic-One systems, Figure 2 annotation statistics, Rounds II–III), up to headers 3.2–3.3
