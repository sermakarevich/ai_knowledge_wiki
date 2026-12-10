---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Automatic Failure Attribution and Critical Step Prediction Method for Multi-Agent Systems Based on Causal Inference

### Q1. What bibliographic facts are preserved in the title chunk, and what is missing from it?
> [!tip]- Answer
> The chunk preserves the full paper title, seven authors (Guoqing Ma, Jia Zhu, Hanghui Guo, Weijie Shi, Jiawei Shen, Jingjiang Liu, Yidan Liang), and three affiliations spanning Zhejiang Normal University and HKUST. It contains the heading "Abstract" but no abstract body, problem statement, method, or evaluation content. See [[wiki/01-automatic-failure-attribution-and-critical-step|Automatic Failure Attribution and Critical Step]].

### Q2. Why do LLM-powered multi-agent systems fail at 40–60% rates, and what maintenance cost does this impose?
> [!tip]- Answer
> Failures are systemic and emergent, arising from inter-agent interactions, coordination breakdowns, and error propagation rather than simple programming errors. These failures impose debugging and optimization costs of up to 70% of total maintenance effort, and MAS often fail to surpass single-agent baselines. See [[wiki/02-llm-multi-agent-failure-context|LLM Multi-Agent Failure Context]].

### Q3. How is the Who/When attribution problem formalized over the execution trajectory and its confounders?
> [!tip]- Answer
> The trajectory is formalized as T = ⟨(ai, si, ti, ci)⟩ⁿᵢ₌₁, where each step records the agent, decision action, execution time, and context state. Observable confounders are task complexity τ and the config vector θ (reasoning, temperature, timeout), while latent confounders U include external API fluctuations and emergent collaboration shifts. See [[wiki/02-llm-multi-agent-failure-context|LLM Multi-Agent Failure Context]].

### Q4. How does SBSLocator construct its causal graph and localize the bottleneck agent?
> [!tip]- Answer
> SBSLocator builds G = (V, E) with nodes V = {vi (ai, si, ci)} and edges E = {(vi, vj) | output(vi) ⊆ input(vj)}, then runs Shapley Value-Enhanced Bottleneck Localization with a Monte Carlo estimator φ̂. A third counterfactual-simulation step outputs agent Shapley values, causal paths, and counterfactual analysis results. See [[wiki/03-sbslocator-cpidentifier-causal-graph|SBSLocator CPIdentifier Step 1: Causal Graph]].

### Q5. What features and algorithm does CPIdentifier use to output critical steps?
> [!tip]- Answer
> CPIdentifier first extracts four feature groups: agent config, sequential, semantic consistency, and interaction complexity features from dialogue history, agent configs, and task descriptions. It then runs the CDC-MAS algorithm, which handles confounding in non-stationary data and produces ACE scores, causal paths, and the critical step report. See [[wiki/03-sbslocator-cpidentifier-causal-graph|SBSLocator CPIdentifier Step 1: Causal Graph]].

### Q6. What are Performance Causal Inversion and the Shapley-enhanced bottleneck score?
> [!tip]- Answer
> Performance Causal Inversion reverses observed data dependencies (Ecausal = {(vj, vi) | (vi, vj) ∈ Edata}) because upstream bad data causally determines downstream failure, correcting the symptom-as-cause error. Each agent is then modeled as Xj := fj(PAj, Nj) · exp(α · φ̂j), and the bottleneck score BSj = φ̂j × (Yjcf − Yoriginal) × I selects agents with both high Shapley importance and large counterfactual gain above θsuccess. See [[wiki/04-inter-agent-patterns-and-causal-factors|Inter-Agent Patterns and Causal Factors]].

### Q7. How does CDC-MAS rank critical steps, and what guarantee backs it?
> [!tip]- Answer
> CDC-MAS runs four stages — feature engineering with a Transformer confounder proxy CMAS, temporal skeleton discovery conditioned on CMAS, confounding-aware edge orientation, and causal effect ranking by ACE over causal paths with local-regression effects and cosine-similarity context weights. Candidates are re-ranked by FinalScorek = ω1·ACEk + ω2·∆k + ω3·Confidencek, where ∆k is the do-intervention gain and confidence comes from bootstrapping. See [[wiki/04-inter-agent-patterns-and-causal-factors|Inter-Agent Patterns and Causal Factors]].

### Q8. What quantitative gains does the full framework achieve on Who&When, TRAIL, closed-loop repair, and ablations?
> [!tip]- Answer
> On Who&When it reaches Step Acc. 36.2/18.2 (Algo/Hand), beating the best baseline 7.02% on Hand-Crafted by over 159% (p < 0.05), and on TRAIL it reaches 44.6% GAIA and 14.3% SWE Bench versus 24.8% and 10.5% baseline averages. Closed-loop Causal Repair lifts success from 15.4% to 37.8% versus 18.3% for random repair, and ablation shows context conditioning (−13.9 pts) and Shapley (−11.7 pts) are the largest step-accuracy contributors. See [[wiki/05-evaluation-loc-acc-score|Loc_acc Score — Evaluation of Performance]].

### Q9. Should a team maintaining long-trajectory multi-agent systems adopt this causal attribution framework over LLM-as-Judge debugging?
> [!tip]- Answer
> Yes for diagnosis of cascading, long-trajectory failures, because inversion plus deconfounding traces upstream pathogens instead of downstream symptoms and converts diagnoses into +22.4-point repair gains, far above blind repair. Adoption should still be conditional on validating cost and robustness, since Shapley estimation, CMAS conditioning, and counterfactual simulation add compute and the PCI acyclicity assumption breaks under tight feedback loops. See [[wiki/05-evaluation-loc-acc-score|Loc_acc Score — Evaluation of Performance]].
