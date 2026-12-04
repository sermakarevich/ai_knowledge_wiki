---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Which Agent Causes Task Failures and When? On Automated Failure Attribution of LLM Multi-Agent Systems

### Q1. What new research area does the paper propose, and what headline accuracies show its difficulty?
> [!tip]- Answer
> The paper proposes automated failure attribution for LLM multi-agent systems: identifying the failure-responsible agent and decisive error step to guide debugging. Its Who&When dataset covers failure logs from 127 systems, and even the best method reaches only 53.5% agent-level and 14.2% step-level accuracy, with some methods below random. See [[wiki/01-which-agent-causes-task-failures-and|Which Agent Causes Task Failures and When? — Problem Framing]].

### Q2. Why do finer-grained benchmarks still leave failure attribution manual, and what shift do the authors propose?
> [!tip]- Answer
> Finer-grained benchmarks such as DevAI add delivery-requirement metrics beyond SWE-Bench resolution rates, but mapping scores to faulty components remains manual and expertise-heavy. The authors propose tightly integrating evaluation with attribution via LLM-as-a-judge, automatically identifying responsible components without human intervention. See [[wiki/02-to-facilitate-failure-attribution-in-multi-agent|To Facilitate Failure Attribution in Multi-Agent Systems]].

### Q3. How is a decisive error defined counterfactually, and what does (i*, t*) select?
> [!tip]- Answer
> A mistake (i, t) is decisive when the trajectory fails (Z(τ)=1) but replacing action a_t with a correct action flips it to success (Z(τ^(i,t))=0), giving indicator Δ_{i,t}(τ)=1. The attribution target (i*, t*) = arg min t over (i,t) in C(τ) selects the earliest decisive agent–step pair as the principal cause. See [[wiki/03-i-t-arg|Failure Attribution Target (i*, t*) and the Who&When Dataset]].

### Q4. How was the Who&When dataset built, and what are its two system sources?
> [!tip]- Answer
> Who&When holds 184 annotated failure tasks, each with the responsible agent, decisive step, and natural-language reason. Algorithm-generated systems use CaptainAgent from AG2 on GAIA and AssistantBench validation sets with GPT-4o, keeping only failed optimized configurations, while the hand-crafted source is the five-agent Magnetic-One system run on AssistantBench plus a 30-instance GAIA subset. See [[wiki/03-i-t-arg|Failure Attribution Target (i*, t*) and the Who&When Dataset]].

### Q5. What did human annotation cost, and why was it ambiguous?
> [!tip]- Answer
> Three experts spent 30.9, 30.2, and 23.2 hours annotating under Appendix F guidelines, checking evidence such as browser histories for each agent action. Ambiguity was high because several agents often err at once and annotators must pick the most severe failure-causing mistake, leaving 15–30% uncertain annotations plus pre-discussion disagreement resolved by discussion and voting. See [[wiki/04-after-obtaining-the-failure-logs-of|Failure Logs, Human Annotation Cost, and Automated Attribution Setup]].

### Q6. What are the three automated attribution methods and the two ground-truth settings?
> [!tip]- Answer
> All-at-once judges the full log at once, step-by-step judges incrementally and stops at the first flagged error, and binary search iteratively halves the log by asking which half holds the error. They are tested with ground truth (development-set debugging) and without it (log-only self-reflection), with GPT-4o as the primary judge plus Llama, Qwen, GPT, o1, and R1 variants. See [[wiki/04-after-obtaining-the-failure-logs-of|Failure Logs, Human Annotation Cost, and Automated Attribution Setup]].

### Q7. Why does all-at-once win at agent level but lose at step level?
> [!tip]- Answer
> All-at-once sees the whole conversation, so it best weighs multi-agent behavior for who failed (Finding 1), while step-by-step decides with incomplete prefixes and scores lower on agents. At exact step level the order reverses because full-context retrieval suffers the needle-in-the-haystack problem, whereas incremental judging stays focused and binary search falls between the two (Finding 2). See [[wiki/05-all-at-once-step-by-step-binary-search-fine-grai|All-at-Once vs Step-by-Step vs Binary Search]].

### Q8. Do the method rankings hold across models and context lengths?
> [!tip]- Answer
> Yes: across GPT, Llama, and Qwen judges on hand-crafted logs, agent accuracy ranks all-at-once > binary search > step-by-step and step accuracy ranks the reverse (Finding 3). Splitting hand-crafted logs into five length levels (5–17 up to 93–130 steps), all methods decline with longer context, step accuracy more steeply, converging near 0% at maximum length (Finding 4). See [[wiki/06-than-agent-level-accuracy-furthermore-the-step-b|Consistency Across LLMs, Context Length, Tolerance, and Hybrid]].

### Q9. How does step tolerance change the ranking, and what does the hybrid cost?
> [!tip]- Answer
> Step-by-step leads at tolerance 0–1, but broader-context methods catch up as tolerance widens: at ±5 all-at-once reaches 43.10% versus 33.62% step-by-step and 36.21% binary search (Finding 5). The all-at-once plus step-by-step hybrid tops both metrics at 57.02% agent and 12.28% step accuracy, but costs 149,177 tokens versus 17,106 for all-at-once alone. See [[wiki/06-than-agent-level-accuracy-furthermore-the-step-b|Consistency Across LLMs, Context Length, Tolerance, and Hybrid]].

### Q10. What statistical-level value remains despite poor instance accuracy, and do stronger reasoning models fix it?
> [!tip]- Answer
> Aggregated over hand-crafted logs, all three methods recover the true most-error-prone agent (agent 3) and mostly match the top two, giving actionable statistical signal (Finding 6). Stronger bases alone do not fix instance accuracy — DeepSeek R1 trails GPT-4o in three of four cases and o1 inconsistently beats it — while adding explicit reasoning to the prompt improves all metrics substantially. See [[wiki/07-of-step-by-step-diminish-compared-to-all-at-once|Tolerance, Statistics, Hybrid, and Reasoning Models]].

### Q11. What positive and negative societal impacts does the paper claim?
> [!tip]- Answer
> Positively, failure attribution plus corresponding fixes can make LLM multi-agent development more efficient across many domains. Negatively, the same capable agents can modify external environments such as executing code on computers, risking unintended consequences. See [[wiki/08-impact-statement-gu-j-jiang-x|Impact Statement and First Reference Block]].

### Q12. What do the appendix algorithms specify, and how much does explicit reasoning help?
> [!tip]- Answer
> Step-by-step scans i=1..n with prefix {l1..li} and returns the first flagged step and its agent, while binary search halves [low,high] on upper/lower-half judgments until one step remains. Removing the explicit give-reasons instruction drops agent accuracy by 7.4% for all-at-once and step accuracy by 4.4% for step-by-step on algorithm-generated systems, so binary search is kept as reason-free classification. See [[wiki/09-xie-t-zhang-d-chen-j|Continued References and Appendix: Algorithms, Reasoning Ablation]].

### Q13. What are the input-token costs of the three methods, and which prompt formats produce those judgments?
> [!tip]- Answer
> All-at-once costs C + n·Tl in one pass (cheapest), step-by-step costs i*·C + Tl·i*(i*+1)/2 stopping at error step i*, and binary search costs ⌈log2 n⌉·C plus halving segment terms over ⌈log2 n⌉ rounds. The G.1 all-at-once template demands Agent Name / Step Number / Reason with fixed step-counting rules, G.2 binary search forces exactly upper half or lower half, and G.3 step-by-step forces Yes/No plus reason without over-criticizing, each with and without ground-truth variants. See [[wiki/10-60-7-40-6-20-5|Appendix Scale, Cost, Hyperparameters, Annotation, and Prompts]].

### Q14. Should a team debugging long multi-agent logs adopt the hybrid all-at-once plus step-by-step pipeline with explicit-reasoning prompts?
> [!tip]- Answer
> Yes, when statistical debugging and approximate localization suffice: use all-at-once to pick the responsible agent, then run the G.3 Yes/No-plus-reason step judge only on that agent's steps, since this hybrid tops both agent and step accuracy and tolerance plus aggregation further rescue practical value. Adopt it only with eyes open on cost and limits, because it uses far more tokens than any single method, converges near zero on the longest logs, and stronger base models alone do not substitute for the reasoning instruction. See [[wiki/11-you-are-an-ai-assistant-tasked|Appendix Prompt Templates: You Are an AI Assistant Tasked]].
