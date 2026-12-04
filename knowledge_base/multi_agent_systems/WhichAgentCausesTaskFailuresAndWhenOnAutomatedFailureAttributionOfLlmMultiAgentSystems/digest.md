> [[index|Wiki]] | [[summary|Summary]]

# Which Agent Causes Task Failures and When? On Automated Failure Attribution of LLM Multi-Agent Systems — Digest

## 1. [[wiki/01-which-agent-causes-task-failures-and|Which Agent Causes Task Failures and When? — Problem Framing]]

**In one sentence:** The paper proposes automated failure attribution for LLM multi-agent systems — identifying the responsible agent and step — introduces the Who&When dataset of 127 systems with fine-grained annotations, and finds even the best method reaches only 53.5% agent accuracy and 14.2% step accuracy.

## Key points
- Failure attribution means identifying the agent and step responsible for task failures, providing crucial clues for system debugging.
- The authors formulate automated failure attribution for LLM multi-agent systems as a new research area, noting it remains underexplored and labor-intensive.
- They introduce the Who&When dataset with extensive failure logs from 127 LLM multi-agent systems plus fine-grained annotations linking failures to specific agents and decisive error steps.
- They develop and evaluate three automated failure attribution methods, summarizing their corresponding pros and cons.
- The best method achieves 53.5% accuracy at identifying failure-responsible agents but only 14.2% at pinpointing failure steps, with some methods performing below random.
- SOTA reasoning models such as OpenAI o1 and DeepSeek R1 fail to achieve practical usability on this task.
- LLM-powered multi-agent systems are built from interactive agents collaborating toward shared goals, with applications including coding, scientific discovery, and complex real-world challenges.
- Current practice refines systems iteratively — evaluate on benchmarks, manually attribute failures, refine — but manual attribution demands substantial labor, domain expertise, and grows harder as systems add components.

## 2. [[wiki/02-to-facilitate-failure-attribution-in-multi-agent|To Facilitate Failure Attribution in Multi-Agent Systems]]

**In one sentence:** The authors argue that benchmarks alone leave failure attribution manual, so they propose automated failure attribution in LLM multi-agent systems and introduce the Who&When benchmark of failure logs from 127 systems with agent/step/reason annotations plus a formal decisive-error formulation.

## Key points
- Fine-grained benchmarks (e.g., DevAI (Zhuge et al., 2024) vs SWE-Bench (Jimenez et al., 2023)) add metrics but failure attribution from benchmark results "remains a manual process" without addressing underlying challenges.
- The unanswered question is "which components of the agentic system require improvement?", motivating tight integration of evaluation and failure attribution.
- Inspired by the LLM-as-a-judge paradigm (Gu et al., 2024; Zheng et al., 2023), the paper proposes automated failure attribution: automatically identifying failure-responsible components without human intervention.
- The Who&When benchmark comprises failure logs from 127 LLMs-powered multi-agent systems, mixing algorithmically generated and hand-crafted systems over realistic scenarios.
- Each failure log is annotated with the failure-responsible agent, the exact failure step, and plain-language reasons; the task is to predict the agent and the decisive error step.
- Automated attribution methods evaluated on Who&When vary by model, historical context length, and presence/absence of query labels; the best method reached "only 8.77% accuracy in identifying decisive error steps within the hand-crafted agentic system."
- The formalism adopts a turn-based protocol (Hong et al., 2023; Li et al., 2023a; Wu et al., 2023) with system `M = N, S, A, P, phi` and trajectory `tau = s0, a0, s1, a1, ..., sT`.

## 3. [[wiki/03-i-t-arg|Failure Attribution Target (i*, t*) and the Who&When Dataset]]

**In one sentence:** The paper defines automated failure attribution as predicting the failure-responsible agent and decisive error step `(i*, t*)` and introduces the Who&When dataset of 127 LLM multi-agent systems with 184 annotated failure tasks to benchmark that prediction.

## Key points
- Failure attribution is formalized as `(i*, t*) = arg min t` over `(i,t) in C(tau)`, selecting the pair with the highest decisive error indicator at the earliest time step.
- The research problem is the automatic identification of that `(i*, t*)` in LLMs-powered multi-agent systems.
- The Who&When dataset comprises failure logs from 127 LLM multi-agent systems, covering both algorithm-generated and human-crafted systems.
- Each failure log is annotated with the failure-responsible agent (who), the decisive error step (when) directly responsible for the failure, plus a natural-language explanation, totaling 184 distinct failure annotation tasks.
- Algorithm-generated systems are built with the CaptainAgent algorithm (Song et al., 2024) from the AG2 library for data instances from the GAIA and AssistantBench validation sets, with all agents and CaptainAgent based on GPT-4o `2024-08-01-preview`.
- Only the final (optimized) multi-agent configurations plus execution history are kept, and only systems that fail their queries are retained to capture mistakes leading to real-world task failure.
- The hand-crafted system is Magnetic-One (Fourney et al., 2024): five agents specializing in distinct capabilities such as web-browser operation and local-file navigation, evaluated on AssistantBench validation plus a random 30-instance GAIA subset, with the rest of GAIA excluded because its long-context logs are too complex to annotate.

## 4. [[wiki/04-after-obtaining-the-failure-logs-of|Failure Logs, Human Annotation Cost, and Automated Attribution Setup]]

**In one sentence:** After collecting failure logs, three experts annotate the decisive error agent and step at high time cost with 15–30% uncertainty, motivating three LLM attribution methods (all-at-once, step-by-step, binary search) tested with and without ground truth where all-at-once leads on agent-level accuracy.

## Key points
- Three human experts in AI agents (anonymized as 0dmfogp3, 8n3d0wmg, and 204nd84n) perform multiple rounds of annotation using a standardized guideline in Appendix F.
- Round I distributes the failure logs from all agentic systems for each query equally among the three experts, each annotating the single erroneous agent primarily responsible, the specific error step, and a third element per guideline.
- Annotation is very time-consuming: the three annotators spent 30.9, 30.2, and 23.2 human hours respectively (Figure 2(a)), requiring parsing complex logs, following each agent's logic, and checking evidence such as browser history and visited websites.
- Attribution is often ambiguous because several agents make mistakes and annotators must select the most severe one that directly causes failure; uncertain-annotation percentages range from 15% to 30% across annotators (Figure 2(b)), with residual disagreement before discussion (Figure 2(c)).
- To reduce human effort, the authors propose automated failure attribution with LLMs via three methods: (1) all-at-once, (2) step-by-step, and (3) binary search, usable independently or in combination.
- Experiments use two scenarios — With Ground Truth (development-set debugging) and Without Ground Truth (log-only self-reflection) — and report average accuracy across both unless otherwise specified.
- Primary model is GPT-4o, plus open-source Llama and Qwen series, closed-source GPT series, and reasoning models OpenAI o1 and DeepSeek R1 (results in Appendix 4.8).
- On the Who&When dataset with GPT-4o (Table 1), all-at-once leads agent-level accuracy: 19.13% and 20.69% higher than step-by-step with ground truth, and 25.1% and 20.69% higher without ground truth, while binary search falls between the other two.

## 5. [[wiki/05-all-at-once-step-by-step-binary-search-fine-grai|All-at-Once vs Step-by-Step vs Binary Search: Fine-Grained Predictions]]

**In one sentence:** All-at-once attribution is most accurate at agent level because it uses the full log, while step-by-step is best at step level because incremental context avoids the long-context retrieval problem, with binary search in between and ground-truth answers helping all methods.

## Key points
- The chunk compares three failure-attribution methods — All-at-Once, Step-by-Step, and Binary Search — on agent-level accuracy and step-level accuracy across models including GPT-4-turbo, GPT-4o-mini, Qwen-2.5-72b, Qwen-2.5-7b, Llama-3.1-8b, and Llama-3.1-70b.
- All-at-once predicts the failure-responsible agent more accurately because it has access to the entire conversation log at final judgment, while step-by-step can decide with incomplete information and therefore performs lower at agent level.
- All failure attribution methods outperform the random baseline, which the chunk presents as evidence the approaches are nontrivial and that involving LLMs for failure attribution is necessary.
- At step level, all-at-once performs worst with average performance falling below the random method, step-by-step achieves the highest performance in 3 out of 4 cases, and binary search falls between the two.
- The step-level ordering is attributed to the "'space-in-the-needle' problem, where LLMs often struggle to retrieve specific information from long contexts (Nelson et al., 2024)": full-history context hinders pinpointing the exact failure step, while incremental processing allows more focused decision-making.
- Failure-attribution accuracy is higher for all three methods when ground truth is available than without it, in all cases and all metrics; user-query answers are not definitive "golden labels" but provide a useful reference signal, e.g. flagging when an agent leads the system in a completely wrong direction with no possibility of reaching the correct final answer.
- Figure 4 evaluates the three methods on all failure logs from hand-crafted systems in Who&When across failure-log Length Levels 1–5 for (a) Agent-Level Accuracy and (b) Step-Level Accuracy; Figure 5 plots distances between human-annotated decisive error steps and predicted steps for algorithm-generated and hand-crafted logs.

## 6. [[wiki/06-than-agent-level-accuracy-furthermore-the-step-b|Consistency Across LLMs, Context Length, Tolerance, and Hybrid Combination]]

**In one sentence:** Agent-level ranking (all-at-once > binary search > step-by-step) and step-level ranking (step-by-step > binary search > all-at-once) hold consistently across LLMs, but all methods decline with longer context with step-level accuracy more sensitive, tolerance shifts advantage toward all-at-once, and an all-at-once + step-by-step hybrid tops both metrics at the highest token cost.

## Key points
- Agent-level accuracy ranking is all-at-once, followed by binary search, then step-by-step, while step-level accuracy ranking is reversed: step-by-step, followed by binary search, then all-at-once.
- The rankings observed in Table 1 hold consistently across GPT-4o plus other LLMs including Llama series, Qwen series, and GPT series, tested only on hand-crafted agentic systems from Who&When with fewer failure logs due to computational and token costs.
- Failure logs from hand-crafted systems were split into five context-length levels (Level 1: 5–17 steps; Level 2: 19–29; Level 3: 31–49; Level 4: 51–91; Level 5: 93–130 steps), with algorithm-generated systems excluded for max step count of 10.
- All three methods decline in both agent-level and step-level performance as context length increases, step-level accuracy is more sensitive, and at maximum context all three converge to near 0% (Figure 4).
- Distance analysis (Figure 5) shows the step-by-step method outperforms the other two in accurately predicting the decisive error steps versus human-annotated decisive error steps.
- Under tolerance, step-by-step is best at tolerance 0 or 1, but as tolerance grows all-at-once gains advantage: at ±5 all-at-once reaches 43.10% versus 33.62% step-by-step and 36.21% binary search.
- A hybrid combining all-at-once and step-by-step achieves 57.02% agent-level and 12.28% step-level accuracy, the highest in both metrics, but at 149,177 tokens versus 17,106 (all-at-once), 34,659 (binary search), and 87,720 (step-by-step).

## 7. [[wiki/07-of-step-by-step-diminish-compared-to-all-at-once|Step-by-Step Gains Diminish vs All-at-Once: Tolerance, Statistics, Hybrid, and Reasoning Models]]

**In one sentence:** Allowing tolerance lets broader-context methods match step-level accuracy, dataset-level aggregation still recovers the true top failure agents, a hybrid all-at-once-then-step-by-step pipeline improves step accuracy at higher cost, and stronger reasoning models alone do not reliably help whereas prompt-integrated reasoning does.

## Key points
- Compared to all-at-once, the advantages of step-by-step diminish, but step-by-step retains better alignment with accurate predictions when high precision is required.
- Finding 5 states that allowing tolerance in failure attribution enables broader context processing methods to achieve competitive step-level accuracy.
- At dataset level (§4.6, Figure 6 on hand-crafted Who&When logs), all three methods predict the same most-error-prone agent as ground truth (agent 3), and top-two predicted failure-responsible agents match ground truth in most cases (2 out of 3).
- The hybrid method prompts all-at-once to predict the failure-responsible agent then runs step-by-step only on that agent's action steps, outperforming all methods in step-level accuracy (Table 3) by excluding other agents' steps and reducing prediction difficulty.
- The hybrid's drawback is sequential execution of two algorithms, incurring higher computational/token costs than a single-algorithm judgment.
- With strong reasoning models (Table 4, hand-crafted Who&When systems): All-at-Once GPT-4o 54.31 agent / 4.39 step, o1 41.38 / 10.34, DeepSeek R1 56.90 / 3.45; Step-by-Step GPT-4o 33.62 / 7.90, o1 36.21 / 13.79, R1 32.76 / 6.90.
- Stronger base models do not necessarily outperform standard models: DeepSeek R1 underperforms GPT-4o in three out of four cases and OpenAI o1 fails to consistently surpass GPT-4o, while integrating reasoning mechanisms into the prompt yields significant improvements across all metrics/cases (Figure 7).

## 8. [[wiki/08-impact-statement-gu-j-jiang-x|Impact Statement and First Reference Block (Gu, Jiang, …)]]

**In one sentence:** The paper's impact statement claims failure-attribution work can significantly improve efficient LLM multi-agent development across domains while warning that code-executing agents risk unintended consequences, followed by the start of an alphabetical reference list from Achiam et al. through Zheng et al.

## Key points
- The positive societal claim is that the work contributes to efficient development of LLM-powered multi-agent systems across a wide range of domains.
- The stated improvement mechanism is incorporating failure attribution plus corresponding improvement to significantly enhance LLM multi-agent systems.
- The negative societal claim is that the work introduces potential risks alongside those benefits.
- The concrete risk mechanism named is granting systems the ability to modify external environments, such as executing code on computers, which could lead to unintended consequences.
- The chunk's reference block begins with Achiam et al., "Gpt-4 technical report," arXiv:2303.08774, 2023.
- The block continues through multi-agent, evaluation, and reasoning works including Chan et al. ChatEval, Hong et al. MetaGPT, Wu et al. AutoGen, and Wei et al. chain-of-thought prompting.
- The visible reference span ends with Zheng et al., judging LLM-as-a-judge with MT-bench and Chatbot Arena, and the page is marked page 10 with "Title Suppressed Due to Excessive Size."

## 9. [[wiki/09-xie-t-zhang-d-chen-j|Continued References and Appendix: Algorithms, Reasoning Ablation, Who&When Details]]

**In one sentence:** This chunk continues the reference list (Xie/OSWorld, Yao/ReAct, Zhang/reward-models survey, Zhuge/Agent-as-a-judge) and then gives Appendix A–C details: formal notations and pseudocode for Step-by-Step and Binary Search attribution, a reasoning-prompt ablation showing 7.4% and 4.4% drops, and Who&When benchmark counts and ranges totalling 184 failure-annotation tasks.

## Key points
- Continued references list four entries present in the chunk: Xie et al. OSWorld (arXiv:2404.07972, 2024), Yao et al. ReAct (ICLR, 2022), Zhang et al. reward-models survey (arXiv:2504.12328, 2025), and Zhuge et al. Agent-as-a-judge (arXiv:2410.10934, 2024).
- Appendix A.1 defines notations: Q is the query, L = {l1, l2, ..., ln} is the failure log with n entries where li is the action at step i, and A*, s* denote the responsible agent and decisive error step.
- Appendix A.2 Step-by-Step (Algorithm 1) iterates i = 1..n, provides Q and {l1, ..., li} to the LLM, and on the first step the LLM flags as error sets s* ← i, identifies A* in li, and returns A*, s*.
- Appendix A.3 Binary Search (Algorithm 2) initializes low ← 1, high ← n, repeatedly sets mid, extracts segment L' = {l_low, ..., l_mid}, asks the LLM whether the error is in L', and narrows to high ← mid or low ← mid+1, finally setting s* ← low and identifying A* in l_s*.
- Appendix B reasoning-prompt ablation removes the explicit requirement to give reasons in all-at-once and step-by-step (binary search excluded because it is kept as a simple classification task), and reports a significant drop in both metrics.
- Quantified ablation drops stated in text: in algorithm-generated systems, agent-level accuracy decreased by 7.4% for all-at-once, and step-level performance drops 4.4% for step-by-step, supporting the claim that explicit reasoning boosts attribution performance.
- Appendix C Who&When comprises 184 failure-annotation tasks from hand-crafted and algorithm-generated systems, with Table 5 totals: Algorithm-Generated GAIA 98 / AssistantBench 28 and Hand-Crafted GAIA 30 / AssistantBench 28, plus agent-count and log-length ranges.

## 10. [[wiki/10-60-7-40-6-20-5|Appendix Scale, Cost, Hyperparameters, Annotation, and Prompts]]

**In one sentence:** This appendix chunk characterizes Who&When failure-log scale, derives input-token costs for all-at-once, step-by-step, and binary-search attribution, and fixes the data-construction hyperparameters, annotation guidelines, and prompt templates used for attribution.

## Key points
- Figure 8 plots number of agents against total failure-log length for (a) Algorithm-Generated and (b) Hand-Crafted Who&When instances, noting that task overlap makes some points appear sparse.
- Cost analysis counts only input tokens, treating output tokens such as agent name and error-step number as small and ignoring one-time instruction mirror-token differences, with C for query plus instructions and L = {l1, ..., ln} at average Tl tokens per entry.
- All-at-once costs `Cost = C + n · Tl` (Eq. 6) in a single inference step and is therefore the lowest-cost method.
- Step-by-step processes {l1, ..., li} incrementally until decisive error step i* is found, costing `i* · C + Tl · i*(i*+1)/2` (Eq. 7), with worst case i* = n when no error is detected or the error is in the final step.
- Binary search halves the log each iteration with per-step cost `C + n·Tl/2^{i-1}`, runs for `⌈log2(n)⌉` iterations until one step remains, and costs `⌈log2(n)⌉ · C + Σ n·Tl/2^{i-1}` (Eq. 8).
- Cost choice depends on log size n, per-entry tokens Tl, and decisive-error position i*: all-at-once is cheapest, while step-by-step and binary-search costs depend strongly on error-location distribution and log length.
- Data construction uses default CaptainAgent and Magentic-One settings from AG2 and Autogen, with max 10 iterations for CaptainAgent versus 30 rounds for Magentic-One, excluding agent thought processes from the round count, which lengthens failure logs; all other LLM inference uses official defaults.
- Annotation uses consistent Figure 10 guidelines defining failure-responsible agents and decisive error steps, requires annotators to document uncertainties for group discussion and voting, and Figure 9 exemplifies each annotation with a natural-language failure-reason explanation.

## 11. [[wiki/11-you-are-an-ai-assistant-tasked|Appendix Prompt Templates: You Are an AI Assistant Tasked]]

**In one sentence:** This chunk gives the verbatim appendix prompt templates used for failure attribution — a segment-level upper-half vs lower-half localizer and two G.3 step-by-step per-step correctness judges (without and with ground truth).

## Key points
- The segment-level prompt frames the judge as analyzing a segment of a multi-agent conversation where multiple agents collaborate to resolve a user query through collective dialogue.
- The segment-level prompt's goal is to identify the location of the most critical mistake by determining the single step where the error occurs that leads to failure in resolving the user's query.
- The segment-level prompt supplies three placeholders: `{problem}`, `{ground truth}` (labeled "The Answer for the problem is"), and `{range description}: {sliced log}` (labeled "Review the following conversation range").
- The segment-level prompt defines the decision as "upper half" versus "lower half" using the supplied "lower half range" and "upper half range" definitions, and constrains output to exactly either 'upper half' or 'lower half' with nothing else.
- Section G.3 ("Prompts of Step-by-Step") provides two per-step judge prompts that evaluate the correctness of each step in an ongoing multi-agent conversation aimed at solving a real-world problem.
- Both G.3 prompts supply `{problem}` and the conversation history up to the current step as `{failure log}`, and ask whether the most recent agent's action contains an error that could hinder the problem-solving process.
- The two G.3 variants differ only in ground-truth access: the first omits the answer, while the second adds `The Answer for the problem is: {ground truth}`.
- Both G.3 prompts require the same guarded response format — `1. Yes/No. 2. Reason for the judgment` — with the instruction to avoid being overly critical in evaluation.

## The argument in five moves

1. Manual failure attribution does not scale: multi-agent LLM systems are refined by evaluate-then-debug cycles, but mapping failures to responsible components demands heavy expert labor over complex logs, and finer-grained benchmarks alone leave that mapping manual.
2. The paper formalizes automated failure attribution as predicting the decisive-error pair `(i*, t*)` — the earliest agent-time mistake whose counterfactual fix flips failure to success — and builds the Who&When benchmark of 127 CaptainAgent-generated and hand-crafted Magnetic-One systems with 184 agent/step/reason-annotated failure logs from GAIA and AssistantBench.
3. Human annotation itself is costly and uncertain (23–31 hours per annotator, 15–30% uncertain, residual disagreement), so three LLM judges are proposed — all-at-once over the full log, step-by-step incremental judging, and binary-search halving — tested with and without ground-truth answers.
4. No method works well in absolute terms, and context is the central trade-off: all-at-once wins agent-level accuracy via broad context while falling below random at exact step level, step-by-step wins exact step level via incremental focus, binary search sits between, all degrade toward zero on long hand-crafted logs, tolerance favors broader context, and rankings persist across LLMs with explicit reasoning prompts helping far more than stronger reasoning models alone.
5. Practical value is therefore statistical and compositional rather than instance-exact: dataset-level aggregation still recovers the true most-error-prone agents, and an all-at-once-for-who plus step-by-step-for-when hybrid tops both metrics at much higher token cost, leaving automated attribution a hard, open problem needing further research despite its code-execution risks and cross-domain promise.
