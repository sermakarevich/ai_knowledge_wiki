> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Inter-Agent Patterns and Causal Factors
**In one sentence:** Hidden confounders and inverted performance causality mislead correlation-based attribution, so the framework uses a two-stage pipeline — SBSLocator with Performance Causal Inversion, Shapley quantification and counterfactual bottleneck scoring to answer "Who", and CPIdentifier with CDC-MAS deconfounding and counterfactual validation to answer "When" — evaluated on Who&When and TRAIL.
## Key points
- Unobserved confounders leave hidden causal traces in execution trajectories and cause correlation-based methods to produce many false associations, motivating a two-stage causal inference pipeline (Figure 2).
- Performance Causal Inversion (PCI) reverses observed data dependencies to build the performance causal graph, because if upstream A sends bad data causing downstream B to fail, A's performance state is the root cause of B's manifestation.
- Each agent's performance is modeled as `Xj := fj(PAj, Nj) · exp(α · φ̂j)` (1), where Shapley value `φ̂j` amplifies system importance, approximated by Monte Carlo sampling to reduce exact exponential complexity to polynomial level.
- Bottleneck score `BSj = φ̂j × (Yjcf − Yoriginal) × I` (2) integrates system importance and counterfactual improvement potential, identifying only agents with both high importance and large self-correction gain above success threshold `θsuccess`.
- CPIdentifier models step importance as `F = Ftech ⊕ Finteract ⊕ Ftemporal ⊕ Fsemantic` (3) and learns a global confounder proxy `CMAS = Transformer([Ftask ; Fconfig ; Fdynamic])` (4) to condition skeleton discovery and orient edges.
- CDC-MAS proceeds in four stages — (I) Feature Engineering → (II) Temporal Skeleton Discovery → (III) Confounding-Aware Edge Orientation → (IV) Causal Effect Ranking — ranking steps by ACE over causal paths with local linear-regression effects and cosine-similarity context weights (5), with asymptotic consistency under causal Markov, faithfulness, and contextual sufficiency (Theorem 1).
- Final step ranking integrates causal effect, intervention gain, and uncertainty as `FinalScorek = ω1·ACEk + ω2·∆k + ω3·Confidencek` (7) where `∆k` is the do-intervention improvement (6) and confidence comes from bootstrap resampling.
- Evaluation uses Who&When (184 failures from 127 LLM-based MAS; Algo-Generated 5–10 steps vs Hand-Crafted 5–130 steps) and TRAIL (118 GAIA-based traces, 8.28 spans average), with GPT-4o Random/All-at-Once/Step-by-Step/Binary-Search baselines, Agent-Level and Step-Level Accuracy, t-test p < 0.05, and mean ± std over 5 runs with 80/10/10 split for Who&When.
---
## Hidden confounders and two-stage pipeline
Unobserved factors "are not directly observed or recorded, they leave hidden causal traces in the execution trajectory" and "cause traditional statistical correlation-based analysis methods to produce a large number of false associations, thereby misleading the accuracy of failure attribution."
"As shown in Figure 2, our framework addresses these challenges through a two-stage causal inference pipeline."

## SBSLocator: agent-level attribution by Performance Causal Inversion
To address the "Who" problem, "we designed the SBSLocator module, which identifies the bottleneck agent causing system failure through a novel causal principle, combined with game-theoretic quantification methods and counterfactual reasoning."

### Theoretical foundation: information flow vs performance causality
"the direction of information flow is opposite to the direction of performance causality. Its root lies in the dependency propagation mechanism among agents."
> "Consider a typical scenario: upstream agent A (e.g., data collection agent) transmits information to downstream agent B (e.g., data analysis agent). From the data flow perspective, information flows from A to B; however, from the performance causality perspective, if A provides erroneous or incomplete data, leading to B's subsequent analysis failure, then B's performance manifestation is actually causally determined by A's performance deficiency."

"Based on this insight, we propose the Performance Causal Inversion (PCI) principle: to construct an accurate performance causal graph, the data dependencies observed from the execution logs must be reversed in direction."

**Definition 1 (Data Dependency Graph and Performance Causal Graph):** Given execution trajectory `T`, first construct `Gdata = (V, Edata)` where node set `V = {vi = (ai, si, ci)}` represents agent-step-context triples and `Edata = {(vi, vj) | output(vi) ⊆ input(vj)}` represents information transmission relations. Then via causal inversion obtain `Gcausal = (V, Ecausal)` where `Ecausal = {(vj, vi) | (vi, vj) ∈ Edata}`.
"This transformation ensures that each edge in the causal graph points from the performance cause to the performance effect, establishing a correct structural foundation for subsequent causal inference."
Limitation: "Although the PCI principle is intuitive and powerful, its application relies on key assumptions such as the acyclicity of the performance graph, and has limitations in scenarios with complex feedback loops or collaborative failures. For detailed discussion of the theoretical boundaries and potential failure modes of this principle, refer to Appendix A."

## System importance with Shapley values
"Merely identifying causal relationships is insufficient; we also need to quantify each agent's marginal contribution to the entire system. To this end, we introduce Shapley values from game theory, treating each agent as a participant in a 'cooperative game' and evaluating its true system importance by calculating its marginal contributions in different coalition combinations."

**Definition 2 (Shapley-Enhanced Functional Causal Model):** For each node `j`:
```
Xj := fj(PAj, Nj) · exp(α · φ̂j)   (1)
```
where `fj(PAj, Nj)` is base performance depending on input quality from parent nodes (`PAj`) and own processing capability (`Nj`), and `exp(α · φ̂j)` is system importance amplification factor "where the higher the Shapley value φ̂j of the agent, the more significant its performance fluctuations on the system."
"Due to the exponential complexity of exact Shapley value computation, we employ Monte Carlo sampling for approximation, reducing the complexity to polynomial level."

## Bottleneck identification by counterfactual reasoning
"We pose a key question for each suspect agent: 'If this agent performs normally, would the entire task succeed?'"

**Definition 3 (Integrated Bottleneck Score):**
```
BSj = φ̂j × (Yjcf − Yoriginal) × I   (2)
```
where `φ̂j` is Shapley value, `Yoriginal` is actual task outcome in failed trajectory, `Yjcf` is counterfactual outcome simulating task result when agent `j` performs normally, `θsuccess` is predefined success threshold, and `I[·]` is indicator function.
"The design philosophy of this score is: only agents that have both high system importance and can significantly improve the task outcome through self-correction are identified as true bottlenecks."

## CPIdentifier: critical-step prediction by causal deconfounding
"After identifying the bottleneck agent, the CPIdentifier module focuses on precisely locating the key error step in that agent['s] execution trajectory. This process is achieved through a multi-stage causal discovery algorithm CDC-MAS, specifically designed to handle the non-stationarity and confounding biases prevalent in MAS interaction data."

### Multi-dimensional feature space
"We model the importance of steps as a function of four dimensions:"
```
F = Ftech ⊕ Finteract ⊕ Ftemporal ⊕ Fsemantic   (3)
```
| Feature | Meaning in chunk |
|---|---|
| `Ftech` (Technical Complexity) | Quantifies intrinsic computational difficulty of the step |
| `Finteract` (Interaction Complexity) | Captures agent collaboration effects |
| `Ftemporal` (Temporal Dynamics) | Reflects execution rhythm |
| `Fsemantic` (Semantic Consistency) | Evaluates semantic quality of output content |

"These features provide rich, context-aware inputs for subsequent causal discovery."

### CDC-MAS phased discovery
"The CDC-MAS algorithm is the core of our technical contribution" with "clear four-stage process. For its pseudocode, please refer to Appendix B."
"High-Level Overview and Process: The algorithm's process can be summarized as: (I) Feature Engineering → (II) Temporal Skeleton Discovery → (III) Confounding-Aware Edge Orientation → (IV) Causal Effect Ranking. Each stage builds on the output of the previous one, progressively refining to the final key step ranking."

| Stage | Objective | Method stated in chunk |
|---|---|---|
| I: Context-Aware Feature Preparation | Prepare clean, information-rich feature data and explicitly encode confounding factors affecting entire trajectory | Extract multi-dimensional features and construct learnable context vector `CMAS` via Transformer encoder: `CMAS = Transformer([Ftask ; Fconfig ; Fdynamic])` (4) |
| II: Temporal Causal Structure Discovery | Build initial graph skeleton containing all potential temporal dependencies, while handling non-stationarity by conditioning on `CMAS` | Series of conditional independence tests conditioned on `CMAS` |
| III: Confounding-Aware Edge Orientation | Orient undirected edges left from previous stage using `CMAS` as proxy, thereby distinguishing causal relations from spurious associations | "Utilize the context vector CMAS as a proxy for confounding information to orient undirected edges, distinguishing causal relations from spurious associations." |
| IV: Causal Path Analysis and Key Step Ranking | On final causal graph, quantify average causal effect (ACE) of each step on task failure and rank accordingly | For each step `i`, calculate ACE over all causal paths starting from this step on final outcome (5) |

ACE definition (5):
```
ACEi = Σ_{path ∈ Pi} Σ_{e ∈ path} LocalEffect(e) / Context Weight(e, CMAS)   [from Gcausal]
```
"To ensure reproducibility, we clearly define: LocalEffect(e) is estimated by the coefficient in a local linear regression model; Context Weight(e, CMAS) is a context modulation function based on cosine similarity."
"This score measures the comprehensive impact of all causal paths starting from this step on the final outcome."

**Theorem 1 (Theoretical Guarantee):** "Under the assumptions of causal Markov property, faithfulness, and contextual sufficiency, CDC-MAS can asymptotically consistently recover the true causal structure (Proof and related analysis can be found in Appendix B)."

## Counterfactual validation and robustness
"To verify the reliability of the initial ranking, CPIdentifier introduces counterfactual interventions to further optimize the predictions."
Counterfactual Step Intervention: "For each candidate step sk, we simulate an 'optimal' intervention and calculate its expected improvement on the final outcome ∆k:"
```
∆k = E[Y | do(Xk = xoptimal_k)] − E[Y | Xk = xobserved_k]   (6)
```
Final ranking:
```
FinalScorek = ω1·ACEk + ω2·∆k + ω3·Confidencek   (7)
```
"where Confidencek is the prediction confidence estimated via bootstrap resampling. This final ranking is not only causally consistent but also has practical improvement potential, providing reliable guidance with confidence levels for subsequent MAS optimization."

## Experiments: setup in this chunk
"This section evaluates the proposed framework's fault attribution performance on multi-agent system (MAS) failure trajectories through quantitative and qualitative analysis. We particularly emphasize the contributions of our core methodological innovations, such as performance causal inversion, Shapley value quantification, and counterfactual reasoning, in handling cascading failures and confounding factors. We validate the framework's accuracy, actionability, and component contributions via benchmark comparisons, optimization experiments, and ablation studies."

### Datasets
"To ensure a comprehensive and diverse evaluation, we selected two complementary benchmark datasets that cover varying task complexities, trajectory lengths, and interaction types:"

| Dataset | Size / length | Task / annotation per chunk |
|---|---|---|
| Who&When (Zhang et al. 2025b) | 184 failure instances from 127 LLM-based MAS; Algo-Generated systems (5–10 steps) short-chain failures; Hand-Crafted systems (5–130 steps) long-range dependencies and complex interactions | Open-world question answering and code debugging; provides human-annotated ground truth for responsible agent and critical error step; "making it ideal for validating our framework's ability to attribute 'Who' (agent-level) and 'When' (step-level) in cascading failures. We pay special attention to the challenging Hand-Crafted subset to test the framework's performance in realistic scenarios." |
| TRAIL (Deshpande et al. 2025) | 118 traces from GAIA-based open-world information retrieval tasks; average trajectory length 8.28 spans | "emphasizes error localization in dynamic, multi-modal, and interactive workflows. It further validates the framework's step-level precision in environments with unstructured data and real-time decisions." |

"This selection of datasets ensures a progressive evaluation from simple to complex scenarios and allows us to analyze the framework's sensitivity to trajectory length and interaction depth. For Who&When, we adopt an 80/10/10 split for training, validation, and testing."

### Baselines
"We compare our framework against several baselines, including a random baseline and state-of-the-art 'LLM-as-Judge' methods, all implemented using GPT-4o to highlight the advantages of our causal paradigm:"

| Baseline | Description in chunk |
|---|---|
| Random | "Randomly selects an agent or step as the source of failure, serving as a lower-bound baseline to quantify the effectiveness of non-causal approaches." |
| All-at-Once | "Analyzes the entire trajectory at once to make an attribution, representing a global correlation-based method." |
| Step-by-Step | "Sequentially examines each step, simulating a gradual diagnostic process." |
| Binary Search | "Uses binary search to efficiently locate the error, optimizing search efficiency but still relying on surface-level correlations." |

"These baselines highlight the limitations of traditional correlation-based analysis, such as ignoring confounding factors and causal chains. All methods were run on identical hardware and with the same parameter settings to ensure a fair comparison."

### Metrics
"We adopt the standard metrics from the Who&When benchmark and extend our evaluation to include statistical significance testing (t-test, p < 0.05):"
- Agent-Level Accuracy: "The proportion of instances where the failure-responsible agent is correctly identified. This evaluates the precision of 'Who' attribution."
- Step-Level Accuracy: "The proportion of instances where the decisive error step is correctly located. This evaluates the precision of 'When' attribution."
"All reported results are the mean ± standard deviation of 5 independent runs to enhance reliability."

### Main Results header present but truncated in chunk
Chunk ends at "Main Results: Attribution Accuracy" plus fragment "Model Performance Comparison / 0.9 / GAIA Average (0.284) / SWE Bench Average (0.105) / TRAIL (GAIA) / TRAIL (SWE Bench) / 0.7 / 0.6" with no further numbers; no result claims are added beyond noting this truncation.

**Covers:** SBSLocator PCI principle through CPIdentifier CDC-MAS and counterfactual ranking to Experiments setup (datasets, GPT-4o baselines, metrics); chunk starts "patterns among agents. Although these factors" and breaks off at "Main Results: Attribution Accuracy" figure fragment.
