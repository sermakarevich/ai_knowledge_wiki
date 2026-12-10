> [[index|Wiki]] | [[summary|Summary]]

# Automatic Failure Attribution and Critical Step Prediction Method for Multi-Agent Systems Based on Causal Inference — Digest

## 1. [[wiki/01-automatic-failure-attribution-and-critical-step|Automatic Failure Attribution and Critical Step]]
**In one sentence:** This chunk contains only the paper title, author list, affiliations, and the word "Abstract" with no abstract body, problem statement, or method details, so the failure-attribution and critical-step argument cannot be recovered from it.

- The chunk body preserves the full paper title "Automatic Failure Attribution and Critical Step Prediction Method for Multi-Agent Systems Based on Causal Inference".
- The chunk names seven authors: Guoqing Ma, Jia Zhu, Hanghui Guo, Weijie Shi, Jiawei Shen, Jingjiang Liu, and Yidan Liang.
- The chunk lists three affiliations: School of Computer Science and Technology at Zhejiang Normal University, Zhejiang Key Laboratory of Intelligent Education Technology and Application, and Department of Computer Science and Engineering at HKUST.
- The chunk contains the heading "Abstract" but no abstract text, claims, numbers, or mechanisms after it.
- The chunk provides no problem statement, failure-attribution definition, critical-step definition, method, or evaluation content.
- No tables, exact numbers, verbatim argumentative quotes, or causal-inference details are present in this chunk.
- Because the chunk is effectively empty of argumentative content, no further claims can be faithfully summarized from it.

## 2. [[wiki/02-llm-multi-agent-failure-context|LLM Multi-Agent Failure Context]]
**In one sentence:** LLM-powered multi-agent systems automate complex workflows but fail at 40–60% rates because systemic interaction failures cannot be attributed by correlation-based or LLM-as-Judge methods, motivating a causal Who/When attribution problem.

- LLM-powered MAS automate complex workflows — from collaborative coding to scientific discovery — via task decomposition, inter-agent negotiation, and dynamic tool utilization.
- MAS exhibit failure rates as high as 40–60%, and debugging plus optimization costs account for up to 70% of total maintenance efforts.
- In many standard benchmarks MAS performance fails to surpass single-agent baselines, pointing to fundamental reliability and scalability gaps.
- Failures are systemic and emergent — complex inter-agent interactions, coordination breakdowns, and error propagation — not simple programming errors.
- The core bottleneck is the absence of automated failure attribution: identifying which agent (Who) and which decision step (When) led to failure.
- A failed web-search example shows the trap: methods blame the final agent reporting "no results found" when the root cause may be an upstream agent's overly restrictive query.
- Statistical correlation-based diagnostics misidentify downstream "symptoms" as upstream "root causes", and LLM-as-Judge methods reach only 17.1% step accuracy on Who&When and 18.3% joint accuracy on TRAIL.
- Problem formalization defines trajectory T = ⟨(ai, si, ti, ci)⟩ⁿᵢ₌₁ with observable confounders (task complexity τ, config vector θ) and latent confounders U such as external API fluctuations.

## 3. [[wiki/03-sbslocator-cpidentifier-causal-graph|SBSLocator CPIdentifier Step 1: Causal Graph]]
**In one sentence:** This chunk presents Figure 2's two-stage failure-attribution pipeline in which SBSLocator constructs a causal graph G = (V, E) and runs Shapley-enhanced bottleneck localization plus counterfactual simulation, while CPIdentifier extracts multi-dimensional features and runs the CDC-MAS algorithm to output critical steps and a diagnostic report.

- The pipeline has two named modules: the SBSLocator module for agent attribution and the CPIdentifier module for identifying critical steps.
- SBSLocator Step 1 is causal graph construction defined by the edge set `E = {(vi, vj) | output(vi) ⊆ input(vj)}`.
- The graph nodes are defined as `V = {vi (ai, si, ci)}` with the graph written as `G = (V, E)`.
- SBSLocator Step 2 is Shapley Value-Enhanced Bottleneck Localization using the Monte-Carlo estimate fragment `\hat{\phi}_j^{(m)} = \frac{1}{m} \sum_{k=1}^{m} [v(\pi_{\leq j}^{(k)}) − v(\pi_{< j}^{(k)})]`.
- SBSLocator Step 3 is counterfactual simulation analysis, whose outputs feed agent Shapley values, causal paths, and counterfactual analysis results.
- CPIdentifier Step 1 is Multi-Dimensional Feature Extraction over four listed features: agent config, sequential, semantic consistency, and interaction complexity features.
- CPIdentifier Step 2 is the CDC-MAS Algorithm, which handles confounding factors in non-stationary data and produces ACE, causal paths, and the critical step report.
- The figure's numeric labels include 0.28 (shaply), 0.35, 0.12, 0.72, and node labels C, B, alongside execution-trace inputs (multi-agent dialogue history, agent config, task info/descriptions, and agent-config fields such as reasoning depth, temperature, max response length, and retry attempts).

## 4. [[wiki/04-inter-agent-patterns-and-causal-factors|Inter-Agent Patterns and Causal Factors]]
**In one sentence:** Hidden confounders and inverted performance causality mislead correlation-based attribution, so the framework uses a two-stage pipeline — SBSLocator with Performance Causal Inversion, Shapley quantification and counterfactual bottleneck scoring to answer "Who", and CPIdentifier with CDC-MAS deconfounding and counterfactual validation to answer "When" — evaluated on Who&When and TRAIL.

- Unobserved confounders leave hidden causal traces in execution trajectories and cause correlation-based methods to produce many false associations, motivating a two-stage causal inference pipeline (Figure 2).
- Performance Causal Inversion (PCI) reverses observed data dependencies to build the performance causal graph, because if upstream A sends bad data causing downstream B to fail, A's performance state is the root cause of B's manifestation.
- Each agent's performance is modeled as `Xj := fj(PAj, Nj) · exp(α · φ̂j)` (1), where Shapley value `φ̂j` amplifies system importance, approximated by Monte Carlo sampling to reduce exact exponential complexity to polynomial level.
- Bottleneck score `BSj = φ̂j × (Yjcf − Yoriginal) × I` (2) integrates system importance and counterfactual improvement potential, identifying only agents with both high importance and large self-correction gain above success threshold `θsuccess`.
- CPIdentifier models step importance as `F = Ftech ⊕ Finteract ⊕ Ftemporal ⊕ Fsemantic` (3) and learns a global confounder proxy `CMAS = Transformer([Ftask ; Fconfig ; Fdynamic])` (4) to condition skeleton discovery and orient edges.
- CDC-MAS proceeds in four stages — (I) Feature Engineering → (II) Temporal Skeleton Discovery → (III) Confounding-Aware Edge Orientation → (IV) Causal Effect Ranking — ranking steps by ACE over causal paths with local linear-regression effects and cosine-similarity context weights (5), with asymptotic consistency under causal Markov, faithfulness, and contextual sufficiency (Theorem 1).
- Final step ranking integrates causal effect, intervention gain, and uncertainty as `FinalScorek = ω1·ACEk + ω2·∆k + ω3·Confidencek` (7) where `∆k` is the do-intervention improvement (6) and confidence comes from bootstrap resampling.
- Evaluation uses Who&When (184 failures from 127 LLM-based MAS; Algo-Generated 5–10 steps vs Hand-Crafted 5–130 steps) and TRAIL (118 GAIA-based traces, 8.28 spans average), with GPT-4o Random/All-at-Once/Step-by-Step/Binary-Search baselines, Agent-Level and Step-Level Accuracy, t-test p < 0.05, and mean ± std over 5 runs with 80/10/10 split for Who&When.

## 5. [[wiki/05-evaluation-loc-acc-score|Loc_acc Score — Evaluation of Performance]]
**In one sentence:** The full causal framework outperforms All-at-Once, Step-by-Step and Binary Search baselines on Who&When and TRAIL step-level attribution, and its causal diagnoses lift closed-loop repair success from 15.4% to 37.8%, with ablations confirming every component is necessary.

- On Who&When, Ours reaches Agent Acc. 48.5 / 56.8 and Step Acc. 36.2 / 18.2 (Algo/Hand), outperforming all baselines across all metrics and subsets.
- On the challenging Hand-Crafted long-trajectory subset, Step-Level Accuracy is 18.2% versus the best baseline 7.02% from Step-by-Step, a relative improvement of over 159%, significant at p < 0.05.
- Baselines misattribute failure to downstream "symptoms" (e.g. the final agent that produced an error), while performance causal inversion traces it back to the upstream "pathogen."
- On TRAIL, step-level accuracy is 44.6% on GAIA and 14.3% on SWE Bench, versus average baseline performances of 24.8% and 10.5% respectively.
- Closed-loop Causal Repair on 50 failed Who&When trajectories (diagnose with root-cause report, repair with GPT-4o optimizer, validate by re-execution) raises overall success from 15.4% to 37.8% (+22.4 percentage points), far above Random Repair at 18.3%.
- Ablation on Who&When Algo-Generated shows the largest Step Acc. drop from removing Context Conditioning (-13.9 pts to 22.3), then Shapley Value (-11.7 pts to 24.5), Causal Inversion (-8.1 pts to 28.1), and Counterfactual Reasoning (-5.8 pts to 30.4).
- Removing Causal Inversion drops Agent Acc. by 7.8 pts (48.5 to 40.7), confirming its role in reversing data-flow dependencies to avoid misjudging downstream symptoms as root causes.

## The argument in five moves

1. Start from deployment reality: LLM multi-agent systems fail at 40–60% rates with systemic emergent failures, and the bottleneck is automated Who/When attribution.
2. Show why existing diagnostics fail: correlation methods confuse downstream symptoms for upstream root causes and LLM-as-Judge reaches only ~17–18% accuracy, requiring a causal formulation over trajectories with observable and latent confounders.
3. Build the two-stage pipeline: SBSLocator constructs the data-dependency graph and CPIdentifier extracts multi-dimensional features to feed CDC-MAS for critical-step reporting.
4. Formalize the causal machinery: invert data flow into performance causality, quantify importance with Shapley-enhanced models and bottleneck scores, then deconfound with CMAS-conditioned CDC-MAS discovery plus ACE and counterfactual intervention ranking.
5. Prove it works: outperform baselines on Who&When and TRAIL especially on long trajectories, trace symptoms back to upstream pathogens, lift closed-loop repair from 15.4% to 37.8%, and show via ablation that inversion, Shapley, context conditioning, and counterfactual reasoning are each necessary.
