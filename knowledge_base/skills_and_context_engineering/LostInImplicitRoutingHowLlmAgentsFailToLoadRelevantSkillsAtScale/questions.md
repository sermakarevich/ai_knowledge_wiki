---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Lost in Implicit Routing: How LLM Agents Fail to Load Relevant Skills at Scale

### Q1. What is the implicit-routing problem, and how large is the collapse it causes?
> [!tip]- Answer
> Reusable skills force the agent to route over skill names and descriptions at execution time, so skill choice competes with doing the task. Holding tasks and golden skills fixed while adding 1,000 irrelevant skills drops loaded-skill recall from 73.6% to 27.4% and raises the zero-load rate from 9.3% to 51.6%. Explicit preselection from the same library retains 73.9% recall, showing the skills are recognizable but lost during execution. See [[wiki/01-overview-abstract-and-implicit-routing-problem|Overview: Abstract and the Implicit-Routing Problem]].

### Q2. How does the skill-keep protocol isolate routing failure from task difficulty?
> [!tip]- Answer
> Each task keeps its golden skills fixed while only the number of added irrelevant skills varies, so the installed library is Ss = G ∪ Ds with Ds sampled independently of the task. Under implicit routing, loaded-skill recall falls from 73.6% to 27.4% and zero-loads rise from 9.3% to 51.6% as distractors grow from 0 to 1,000. The same models reach 73.9% selected-skill recall when asked only to choose skills, proving the failure is routing-under-execution rather than unrecognizable skills. See [[wiki/02-task-setup-and-skill-keep-protocol|Task Setup and Skill-Keep Protocol: Controlled Test for Skill Routing]].

### Q3. What pipeline turns a task into a compact preselected skill set before execution?
> [!tip]- Answer
> The setup fixes the instruction, files, verifier, and golden skills and varies only distractor count, with distractors sampled under fixed seed 42 across scales 0 to 10,000. The pipeline runs multi-query generation, per-query retrieval, and quota aggregation, then LLM, RAG, or hybrid preselection capped at five skills before final selection and agent execution. Main runs average three trials per task-condition across three open-weight executors for over 15,000 trajectories and 10 billion tokens. See [[wiki/03-multi-query-generation-and-retrieval-method|Multi-Query Generation and Retrieval Method]].

### Q4. Why is Figure 3 read as under-loading rather than substitution?
> [!tip]- Answer
> From 0 to 1,000 added skills, average skills loaded fall from 1.72 to 0.66, zero-load rate rises from 9.2% to 50.8%, and loaded-skill recall falls from 73.5% to 27.6%. Precision on loaded skills stays high (88.6%, 87.2%, and 76.4% across models), and by construction no distractor duplicates a golden skill. The implicit-vs-explicit gap is stark at 1,000 distractors — for example GLM-5 loads 20.9% but selects 82.5% — so agents load nothing rather than the wrong thing. See [[wiki/04-implicit-routing-scaling-by-execution|Implicit-Routing Scaling by Execution (Figure 3)]].

### Q5. Which preselection method wins at each scale, and what does it cost in tokens?
> [!tip]- Answer
> LLM preselection recall runs 98.4 / 91.5 / 88.7 / 73.9 across 0–1k distractors, RAG runs 98.6 / 95.9 / 90.0 / 74.1 / 62.0, and hybrid runs 98.2 / 91.4 / 87.9 / 81.9 / 72.2 out to 10k. RAG leads at 10–100 skills partly because it always returns five, but its precision is far lower (47.6% and 43.9% vs 99.8% and 84.5% for hybrid). At 1,000 skills implicit routing costs 1,952k agent-input tokens versus 547k total with LLM preselection, while at 10,000 skills hybrid costs 547k against 469k for RAG but generalizes better. See [[wiki/05-naive-baseline-token-cost-results|Naive Baseline, Token Cost and Preselection Recall]].

### Q6. What do the masking experiments reveal about why agents stop loading skills?
> [!tip]- Answer
> On the 10-task subset with 1,000 distractors, implicit recall is only 18.6% with 62.2% zero-loads, but masking all distractor metadata with length-matched placeholders restores 63.9% recall and 23.6% zero-loads. Masking descriptions alone reaches 63.3%, close to full masking, while masking only names (43.7%), only locations (47.5%), or names plus locations (51.7%) helps less. Preselection still trades coverage for stability and adds latency, with mean golden skills exposed falling and LLM routing delay rising from 8s to 19s. See [[wiki/06-accuracy-table-and-no-extra-cost|Accuracy Tables, Hybrid Pool Recall, and Why Agents Are Lost in Implicit Routing]].

### Q7. Why does asking the agent to plan first still lose to isolated preselection?
> [!tip]- Answer
> On the same 10-task subset, plan-first planned recall is 39.9% versus 70.6% for isolated LLM preselection, with all-gold coverage of 20.5% versus 54.4%. Both settings see nearly the same context and differ mainly in the system prompt: preselection asks only for selection, while plan-first asks the agent to solve the task and choose skills first. Figure 5 traces confirm instruction interference, such as GLM-5 planning three skills but opening only one, and MiniMax M2.5 writing a D3 plan that never mentions or loads the skill. See [[wiki/07-recall-setting-all-gold-and-figure-5|Recall Setting, All-Gold Coverage, and Figure 5: Plan-First vs Preselection]].

### Q8. What limits prevent these routing results from being read as a complete verdict?
> [!tip]- Answer
> Proprietary-model validation covers only a 37-task subset rather than every setting, and field-level masking uses fewer repetitions so near-equal numbers do not prove equivalence. Description roles are a behavioral interpretation rather than a measurement of internal processing, and embedding-similarity screening finds only plausible rather than interchangeable alternatives. Latency reflects API serving conditions without online embedding cost, and fixed preselection can drop skills needed later. See [[wiki/08-limitations-and-first-references|Limitations and First References]].

### Q9. What do the Zhang/Zhao and Peng/Chen/Wang reference segments document besides citations?
> [!tip]- Answer
> The Zhang/Bai/Du/Gan/Gao/Huang/Izacard/Kamradt/Karpas/Karpukhin/Lewis/Li/Ling/Liu/MiniMax/Patil/Qin/Schick/Shinn/Wang/Zhao segment anchors models and foundations such as Kimi K2.5, SkillsBench, ToolScope, and GLM-5. The Peng/Chen/Wang segment adds SkillRL, Anthropic agent skills, ExpeL, SkillWeaver, and ReAct, and documents the SkillsBench setup of 82 adopted tasks after five exclusions. Golden-skill counts skew low (26 with one, 20 with two, down to one with seven), and a single implicit run averages over 15 minutes and half a million input tokens before distractors. See [[wiki/09-references-continued-zhang-zhao|References Continued — Zhang, Zhao and Related Citations]]. See [[wiki/10-references-continued-peng-chen-wang|References Continued (Peng, Chen, Wang) and SkillsBench Dataset Details]].

### Q10. Why do the appendix tables treat recall and zero-load as first-class metrics alongside Pass@3?
> [!tip]- Answer
> By execution model, GLM-5 Pass@3 goes 57.3 / 59.8 / 56.1 / 42.7 while its loaded recall goes 79.6 / 71.8 / 55.0 / 20.9 and zero-loads rise 7.8 / 9.4 / 26.0 / 64.9, with similar splits for Kimi K2.5 and MiniMax M2.5. Routing metrics therefore deteriorate earlier and more sharply than task success, which can mask failure — for example GLM-5 holds Pass@3 near baseline at 100 distractors while recall has already fallen. By strategy, hybrid preselection holds 67.1% recall at 1k and 55.2% at 10k with zero-loads near 9–11%, far steadier than naive exposure. See [[wiki/11-task-model-appendix-table|Task Model Appendix Table]].

### Q11. Do stronger proprietary models escape implicit-routing pressure on the 37-task subset?
> [!tip]- Answer
> No; they show the same qualitative pressure with more stable task success but steeply falling skill use. Claude Opus 4.6 holds Pass@3 at 64.9 / 62.2 / 59.5 / 62.2 across 0–1k distractors, while Gemini 3.1 Pro falls 59.5 to 51.4 and GPT-5.4 falls 54.1 to 43.2. Loaded-skill recall still collapses from 81.3 to 30.9, 77.4 to 43.0, and 76.2 to 49.3 respectively, so stronger final performance does not imply healthy routing. See [[wiki/12-budget-limited-proprietary-model-results|Budget-Limited Proprietary Model Results]].

### Q12. How does collapse vary with golden-skill count, and what aggregation helps most?
> [!tip]- Answer
> At 1,000 distractors, naive Pass@3 and loaded recall fall to 38.5% and 38.0% for single-golden tasks, 37.0% and 26.8% for 2–3 goldens, and 41.7% and 14.8% for 4+ goldens, while hybrid retains far more in each band. Quota aggregation, which takes a fixed number of top unseen skills per query, gives stronger all-gold coverage at 10,000 distractors than max-score or mean-score merging. Non-golden loads stay rare (2.32% of runs) and above-threshold alternatives rarer still (0.95%), confirming under-loading rather than substitution. See [[wiki/13-model-scale-appendix-table|Model-scale appendix tables at 0/10/100/1k (and 10k)]].

### Q13. Why doesn't higher preselection coverage guarantee higher task success?
> [!tip]- Answer
> Hybrid candidate quality at budget 100 falls as distractors grow, and every method exposes fewer golden skills as scale increases, capping what execution can use. RAG can retain more golden skills than LLM preselection yet reach lower Pass@3 (46.5% vs 51.6% at 1,000 distractors), so which consequential skills survive matters more than aggregate counts. Fixed preselection also trades interference for missed coverage plus delay, with median routing latency rising 8s to 19s for LLM and 33s to 41s for hybrid methods. See [[wiki/14-aggregate-recall-all-any-model|Aggregate Recall (All/Any) by Model and Preselection Trade-offs]].

### Q14. How does Algorithm 1 formalize skill-conditioned execution with a preselector?
> [!tip]- Answer
> Algorithm 1 takes task τ = (I, F, V, G), skill set Ss, preselector π, and execution model Me, then computes P ← π(I, Ss), formats metadata, builds context, and loops tool calls through Execute and Append until none remain before verifying with V(F). Algorithm 2 specifies hybrid preselection via query generation, embedding, per-query ranking with TopUnseen quota fills, and final LLM selection, while Algorithm 3 covers naive, LLM, and RAG baselines. The execution prompt enforces explicit loading via `cat <location>` and a lone `{"load_skill": "skill-name"}` signal, so preselection defines the visible action space. See [[wiki/15-algorithm-skill-conditioned-agent-execution|Algorithm 1 Skill-Conditioned Agent Execution]].

### Q15. What strict output format do the selection and query prompts enforce?
> [!tip]- Answer
> The skill-selection prompt requires at most `{max_skills}` names as a JSON array, or `[]` when nothing is relevant, with `IMPORTANT: Return ONLY the JSON array` and no fences or explanation. The hybrid query prompt asks for `{num_queries}` short skill-oriented queries naming capabilities, libraries, or workflows without restating the whole task, again as JSON strings only. Field-level interventions keep golden metadata readable while replacing designated distractor name, description, or location fields with length-proportional mask placeholders. See [[wiki/16-json-answer-prompt-template|JSON Answer Prompt Template]].

### Q16. What can be learned from the task-description prompt fragment chunk?
> [!tip]- Answer
> Nothing substantive about routing, because the chunk preserves only a garbled fragment of a plan-first command-line prompt plus a partial skill-name list. Its heading signals text placed immediately before the task description, and it lists identifiers such as citation-check and azure-bgp-oscillation-route-leak without results. The two isolated numbers 100 and 80 carry no labeled claim, so this page is a prompt artifact rather than evidence. See [[wiki/17-task-description-prompt-fragment|Task-description prompt fragment (text immediately before the task description)]].

### Q17. What does the per-task Figure 6 heatmap add beyond aggregate Naive collapse?
> [!tip]- Answer
> Figure 6 plots per-task Pass@3 under Naive exposure over 0, 10, 100, 1k, and 10k added skills with red for total failure and blue for total success. Rows are SkillsBench tasks sorted by the drop from 0 to 1,000 distractors, so collapses appear near the top as blue rows turn red at hundreds to thousands of skills. The heterogeneity matters because some tasks stay stable while many fail abruptly, motivating explicit-routing heatmaps that test whether a smaller visible set stabilizes the same top rows. See [[wiki/18-per-task-pass-at-3-econ-detrending|Per-task Pass@3: econ-detrending-correlation chart (Naive exposure)]].

### Q18. What does the LLM-preselection per-task figure chunk actually preserve?
> [!tip]- Answer
> Only its title claim, "LLM preselect: per-task Pass@3 under skill scaling," with the red=fail and blue=success encoding and fragmented axis marks (100, 80, 60, 40, 20). It lists many task labels such as mario-coin-counting, lake-warming-attribution, and energy-ac-optimal-power-flow but no recoverable task-to-value mapping. No per-task score, scale comparison, or success conclusion can therefore be stated from this chunk alone. See [[wiki/19-llm-preselection-per-task-pass-at-3|LLM Preselection: Per-Task Pass@3 Under Skill Scaling]].

### Q19. How do Figures 7–8 contrast LLM preselection with embedding RAG per task?
> [!tip]- Answer
> Under LLM preselection many per-task rows stay blue or light blue as the library grows while the full metadata list still fits, stabilizing success relative to Naive exposure where rows turn light red or red. Embedding RAG remains feasible at the 10k scale but shows mixed colors across tasks, meaning semantic retrieval alone misses some task-specific combinations. Hybrid preselection then reduces some of that RAG variance by building a more diverse candidate pool before final selection. See [[wiki/20-per-task-pass-at-3-anonymizer-and-more|Per-task Pass@3: paper-anonymizer, pedestrian-traffic-counting and more (Figures 7–8)]].

### Q20. Evaluation: for a production library growing toward thousands of skills, which routing design should you recommend?
> [!tip]- Answer
> Recommend explicit routing with hybrid multi-query retrieval plus LLM final selection capped at a compact set, because Figure 9 shows it recovers more large-scale tasks than single-query RAG, especially when several capabilities must be retrieved together. Track loaded-skill recall, zero-load rate, and all-gold coverage rather than Pass@3 alone, since task success can stay blue while routing silently collapses. Accept added routing latency and coverage checks as the price of keeping execution stable as distractors scale to 1k–10k. See [[wiki/21-hybrid-preselection-per-task-pass-at-3|Hybrid preselection: per-task Pass@3 under skill scaling]].
