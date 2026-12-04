> [[index|Wiki]] | [[summary|Summary]]
# Lost in Implicit Routing: How LLM Agents Fail to Load Relevant Skills at Scale — Digest
## 1. [[wiki/01-overview-abstract-and-implicit-routing-problem|Overview: Abstract and the Implicit-Routing Problem]]
**In one sentence:** Reusable skills make LLM agents depend on implicit routing over skill metadata at execution time, and holding tasks and golden skills fixed while adding irrelevant skills causes routing collapse — loaded-skill recall falls and zero-loads rise — which explicit preselection largely recovers.
- Reusable skills let agents load task-specific instructions on demand but make execution depend on implicit routing over skill metadata.
- The experiment holds SkillsBench tasks and their golden skills fixed while adding irrelevant skills to test whether the design scales.
- With 1,000 irrelevant skills, loaded-skill recall falls from 73.6% to 27.4% and the zero-load rate rises from 9.3% to 51.6%.
- Explicit selection from the same library retains 73.9% recall, recovering much of the missing skill recall.
- Loading other (plausible alternative) skills is too rare to explain the recall decline; agents increasingly load fewer or no skills at all.
- Masking only the descriptions of irrelevant skills largely restores skill loading, pointing to semantic interference from descriptions.
- Explicitly asking agents to plan skill use still yields lower recall than preselection when metadata is intact, pointing to instruction interference when skill choice competes with task execution.
- Public skill libraries are scaling fast — 2,179 listed skills on January 16, 2026 and 40,285 on February 5 (Ling et al., 2026) — making selection a scaling problem.
## 2. [[wiki/02-task-setup-and-skill-keep-protocol|Task Setup and Skill-Keep Protocol: Controlled Test for Skill Routing]]
**In one sentence:** Keeping golden skills fixed per task while varying only the number of added irrelevant skills from 0 to 1,000 reveals skill routing collapse under implicit routing — loaded-skill recall falls from 73.6% to 27.4% and zero-load rate rises from 9.3% to 51.6% — even though the same models retain 73.9% selected-skill recall when choosing skills without execution.
- For each task the golden skills are kept fixed and only the number of added irrelevant skills is varied, so the installed library is Ss = G ∪ Ds with Ds sampled independently of the task.
- As irrelevant skills grow from 0 to 1,000 under implicit routing, loaded-skill recall drops from 73.6% to 27.4% and the zero-load rate rises from 9.3% to 51.6%, with agents loading fewer skills or none at all.
- Agents occasionally load non-golden alternatives, but too rarely to explain the collapse, which is substitution failure rather than loading fewer or no skills.
- The same models retain 73.9% selected-skill recall when asked only to choose skills from the full library, so relevant skills remain recognizable but are lost when routing becomes a subtask of execution.
- End-to-end Pass@3 falls less sharply, from 51.6% to 38.6%, because strong agents can sometimes solve around missing skills, so task success alone can make a failing skill system look healthy.
- Explicit routing adds a preselection step where a preselector receives the task and metadata and exposes only a compact subset to the executor, which still follows progressive disclosure and must open a skill before using it.
- Diagnosis-only explicit routing tests whether needed skills are recognizable without execution via selected-skill recall, while preselection-plus-execution also narrows the executor's library and is measured by loaded-skill recall and task success.
## 3. [[wiki/03-multi-query-generation-and-retrieval-method|Multi-Query Generation and Retrieval Method]]
**In one sentence:** The chunk describes a controlled skill-scaling setup (Figure 2) where instruction, files, verifier, and golden skills are fixed while distractor count varies, routed through multi-query generation, per-query retrieval, quota aggregation, and LLM/RAG/hybrid preselection capped at five skills before final selection and agent execution.
- The setup keeps the task instruction, files, verifier, and relevant (golden) skills fixed and varies only the number of added irrelevant skills.
- The pipeline lists: 1) Multi-query Generation (LLM), 2) Retrieve by Each Query, 3) Quota Aggregation, then LLM Preselection (Context-Limited), RAG Preselection, and Hybrid Preselection.
- Downstream steps are: 4) LLM Final Selector (Query-Aware), 5) Selected Skill Subset, 6) Agent Execution (Load SKILL.md & resources), 7) Verifier (Evaluate Output).
- The chunk annotates: "Hybrid preselection is the most robust strategy across scales", "Preselection is clearly effective", and "Naive exposure drops sharply at 100 skills".
- Distractors are sampled with fixed seed (42) so they are identical across models and strategies, with scales s in {0, 10, 100, 1000, 10000} and golden skills always installed.
- Every preselector exposes at most five skills: LLM-based selectors choose up to five, and RAG returns the top five by embedding similarity.
- Main experiments use three open-weight executors (GLM-5, Kimi K2.5, MiniMax M2.5) with Qwen text-embedding-v4 for RAG/hybrid, averaging over three runs per task-condition for more than 15,000 trajectories and 10 billion tokens.
## 4. [[wiki/04-implicit-routing-scaling-by-execution|Implicit-Routing Scaling by Execution (Figure 3)]]
**In one sentence:** As added irrelevant skills grow from 0 to 1,000, implicit routing collapses through under-loading rather than substitution — average skills loaded fall 1.72 to 0.66, zero-load rate rises 9.2% to 50.8%, and loaded-skill recall falls 73.5% to 27.6% — even though the same LLMs can still explicitly select the golden skills at high recall.
- Figure 3 plots implicit-routing scaling by execution model with (a) end-to-end Pass@3, (b) loaded-skill recall, and (c) zero-load rate, varying only the number of added irrelevant skills.
- Table 1 (86 tasks, slightly broader set than the main study) shows average skills loaded falling 1.72 / 1.54 / 1.20 / 0.66 across s = 0 / 10 / 100 / 1000.
- Zero-load rate rises 9.2% / 13.0% / 27.9% / 50.8% and loaded-skill recall (Load Rec.) falls 73.5% / 67.8% / 52.9% / 27.6% across the same s = 0 / 10 / 100 / 1000 scale.
- Routing collapse is under-loading, not substitution: at 1,000 irrelevant skills loaded-skill precision is still 88.6%, 87.2%, and 76.4% for the three models, and by construction no distractor duplicates a golden skill.
- Above-threshold loads concentrate at s = 1000 (7.19% and 3.79%, respectively), and the above-threshold cases are near-duplicates such as pdf-reader for pdf or excel for xlsx.
- At 1,000 irrelevant skills the implicit-vs-explicit gap is large: GLM-5 loads 20.9% but selects 82.5%, Kimi K2.5 loads 40.5% but selects 80.7%, and MiniMax M2.5 loads 21.5% but selects 58.4%.
- Narrowing the visible skill set with preselection reduces the scale effect on Pass@3, loaded-skill recall, and zero-load rate; at 100 added skills LLM preselection raises aggregate loaded-skill recall from 53.3% to 73.0% and Pass@3 from 49.4% to 54.9%, while at 10,000 hybrid preselection reaches 55.2% recall and 50.4% Pass@3 versus 48.5% and 41.5% for RAG.
## 5. [[wiki/05-naive-baseline-token-cost-results|Naive Baseline, Token Cost and Preselection Recall]]
**In one sentence:** Explicit preselection (LLM, RAG, hybrid) beats naive implicit routing on recall and token cost at scale, with hybrid preselection giving the best recall-precision trade-off at 1,000–10,000 irrelevant skills.
- Table 3 reports per-model Pass@3 (%) by routing strategy and number of added irrelevant skills, with a w/o column disabling skills entirely and "–" marking omitted infeasible settings.
- Table 4 reports preselected-skill recall (%), where LLM scores 98.4 / 91.5 / 88.7 / 73.9 / – across 0 / 10 / 100 / 1k / 10k added skills.
- RAG recall is 98.6 / 95.9 / 90.0 / 74.1 / 62.0 and Hybrid recall is 98.2 / 91.4 / 87.9 / 81.9 / 72.2 across the same 0 / 10 / 100 / 1k / 10k scale.
- RAG has the highest recall at 10 and 100 added skills partly because it always returns five skills, but its precision is much lower (47.6% and 43.9%, vs. 99.8% and 84.5% for hybrid preselection).
- At large scale hybrid preselection is preferable: it has the highest recall at 1,000 and improves over RAG at 10,000 (62.0 to 72.2) while raising precision from 30.1% to 52.6%.
- At 1,000 irrelevant skills implicit routing consumes 1952k agent-input tokens, whereas LLM preselection spends 36k input tokens on routing and reduces agent input to 497k, for 547k in total.
- RAG is cheapest at 10,000 skills (469k total) because it makes no LLM call, but it also performs worst at that scale; hybrid preselection costs 547k (including 8k for preselection) and generalizes better.
## 6. [[wiki/06-accuracy-table-and-no-extra-cost|Accuracy Tables, Hybrid Pool Recall, and Why Agents Are Lost in Implicit Routing]]
**In one sentence:** Hybrid multi-query pooling modestly improves candidate recall at scale, while masking experiments show implicit-routing collapse comes from meaningful distractor metadata — especially descriptions — rather than context length, and explicit preselection only partly mitigates it at the cost of coverage loss and latency.
- Hybrid pooling raises candidate recall from 88.2% to 91.8% at 10,000 irrelevant skills and all-gold coverage from 78.0% to 86.2%, versus no gain at 0–100 distractors (99.4% vs. 99.4%, +0.0).
- Fixed-quota merging of per-query lists gives higher all-gold coverage at 10,000 (86.2%) than max-score (80.5%) or mean-score (78.2%) merging.
- On the 10-task subset with 1,000 irrelevant skills, original implicit routing reaches only 18.6% loaded-skill recall with 62.2% zero-load rate and 6.7% all-gold, versus 73.5% recall, 5.6% zero-load, and 52.2% all-gold with no extra skills.
- Masking all distractor name/description/location fields with length-matched `<mask>` placeholders largely restores loading (63.9% recall, 23.6% zero-load, 49.4% all-gold), competitive with the strongest preselection row (hybrid: 61.1% recall, 11.1% zero-load, 38.9% all-gold).
- Masking only descriptions raises loaded-skill recall to 63.3%, close to full masking (63.9%), while masking only names (43.7%), only locations (47.5%), or names plus locations (51.7%) helps less.
- Preselection coverage falls as distractors grow from 10 to 1,000: mean golden skills exposed to the executor drop from 2.21 to 1.78 (LLM), 2.38 to 1.85 (RAG), and 2.21 to 1.97 (hybrid), versus 2.52 when all golden skills are visible.
- Coverage alone does not determine success: at 1,000 distractors RAG exposes more golden skills than LLM preselection but reaches lower Pass@3 (46.5% vs. 51.6%), and preselection adds routing latency (LLM median 8s to 19s; hybrid 33s to 41s with two LLM calls).
## 7. [[wiki/07-recall-setting-all-gold-and-figure-5|Recall Setting, All-Gold Coverage, and Figure 5: Plan-First vs Preselection]]
**In one sentence:** Explicitly prompting agents to plan skill use first still recalls far fewer golden skills than isolated LLM preselection (39.9% vs 70.6% recall), and two Figure 5 traces show planned skills going unloaded, supporting instruction interference.
- On the same 10-task subset, Plan-first planned recall is 39.9% versus 70.6% for isolated LLM preselection, measured against each task's golden skills.
- All-gold coverage (runs covering all golden skills) is 20.5% for Plan-first versus 54.4% for LLM preselection.
- Planned recall is lower than final loaded recall because agents sometimes load skills absent from the initial plan; "actually loaded" counts both load_skill calls and direct reads of skill files.
- Both settings see nearly the same context (task instruction plus full metadata) and differ mainly in the system prompt: preselection asks only for skill selection, while Plan-first asks the agent to solve the task and choose skills first.
- Descriptions have two functional roles: during execution they act as conditional sub-instructions ("load this skill when its situation arises"), while in routing-only selection they are semantic-matching inputs rather than instructions to monitor.
- Figure 5 Case 1: GLM-5 explicitly plans to load pid-controller, vehicle-dynamics, and simulation-metrics, but opens only the first, and the run fails.
- Figure 5 Case 2: MiniMax M2.5 writes a step-by-step plan for a D3 visualization that mentions no skill and never loads d3-visualization, and the run fails.
- Masking names or locations alone helps less (43.7% and 47.5%), and masking both together reaches only 51.7%, showing remaining descriptions still suppress golden-skill loading beyond competition among explicit loading targets.
## 8. [[wiki/08-limitations-and-first-references|Limitations and First References]]
**In one sentence:** The authors qualify their routing results as limited by a 37-task proprietary-model check, smaller/weaker masking and similarity controls, behavioral-only interpretation of description roles, serving-dependent latency without online embedding cost, and fixed preselection that can drop later-needed skills.
- Proprietary-model validation covers only a 37-task subset and not every routing setting of the main study, so it is treated only as a consistency check (Appendix E).
- Field-level masking uses a small subset and fewer repetitions than full masking, so numerical proximity between conditions does not establish equivalence.
- Name-plus-location masking hides identifiers in the prompt but does not delete skill files.
- Embedding-similarity screening selects only plausible alternatives, not functionally interchangeable skills.
- The two roles attributed to descriptions are an interpretation of behavioral evidence, not a measurement of internal model processing.
- Routing latency depends on API serving conditions and does not establish end-to-end speedup.
- Because RAG used embeddings computed in advance, the setup does not capture the cost of embedding new tasks online.
- Fixed preselection can omit skills needed later (Appendix J).
## 9. [[wiki/09-references-continued-zhang-zhao|References Continued — Zhang, Zhao and Related Citations]]
**In one sentence:** This chunk is a references-list segment spanning Zhang/Bai/Du/Gan/Gao/Huang/Izacard/Kamradt/Karpas/Karpukhin/Lewis/Li/Ling/Liu/MiniMax/Patil/Qin/Schick/Shinn/Wang/Zhao entries, including Kimi K2.5, SkillsBench, ToolScope, GLM-5 and long-context/tool-use foundations.
- Zhang et al. 2026 cite "Kimi K2.5: Visual agentic intelligence" as Preprint, arXiv:2602.02276.
- Bai et al. 2024 cite "LongBench: A bilingual, multitask benchmark for long context understanding" in Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics.
- Du et al. 2025 cite "Context length alone hurts LLM performance despite perfect retrieval" in Findings of EMNLP 2025, pages 23281–23298, Suzhou, China.
- Gan and Sun 2025 cite "RAG-MCP: Mitigating prompt bloat in LLM tool selection via retrieval-augmented generation" as Preprint, arXiv:2505.03275.
- Li et al. 2026 cite "SkillsBench: Benchmarking how well agent skills work across diverse tasks" as Preprint, arXiv:2602.12670, and Ling, Zhong, and Huang 2026 cite "Agent skills: A data-driven analysis of claude skills for extending large language model functionality" as Preprint, arXiv:2602.08004.
- Liu et al. 2025a cite "ToolScope: Enhancing LLM agent tool use through tool merging and context-aware filtering" as Preprint, arXiv:2510.20036, ACL Main Conference 2026.
- Qin et al. 2024 cite "ToolLLM: Facilitating large language models to master 16000+ real-world APIs" in ICLR, and the trailing Zhao et al. 2026 entry cites "GLM-5: From vibe coding to agentic engineering" as Preprint, arXiv:2602.15763.
## 10. [[wiki/10-references-continued-peng-chen-wang|References Continued (Peng, Chen, Wang) and SkillsBench Dataset Details]]
**In one sentence:** This chunk lists late-alphabet references (SkillRL, Anthropic agent skills, ExpeL, SkillWeaver, ReAct) and documents the SkillsBench setup used in the study — 82 adopted tasks after exclusions, their golden-skill distribution, per-run cost, and execution environment.
- The chunk cites Peng Xia et al. 2026 SkillRL as "Evolving agents via recursive skill-augmented reinforcement learning" (Preprint, arXiv:2602.08234).
- It cites Barry Zhang et al. 2025 "Equipping agents for the real world with agent skills" via the Anthropic engineering URL, accessed 2026-05-24.
- It cites Andrew Zhao et al. 2024 ExpeL ("LLM agents are experiential learners," AAAI) and Boyuan Zheng et al. 2025 SkillWeaver (Preprint, arXiv:2504.07079).
- It cites Shunyu Yao et al. 2023 ReAct ("Synergizing reasoning and acting in language models," ICLR).
- The authors use the official SkillsBench GitHub repository containing 87 tasks and, after excluding the five Appendix B tasks, adopt 82 tasks for the main controlled study.
- Among the 82 adopted tasks, golden-skill counts are skewed low: 26 tasks have 1, 20 have 2, 16 have 3, 11 have 4, 6 have 5, 2 have 6, and 1 has 7 (Table 10).
- A single valid implicit-routing run averages over 15 minutes and roughly half a million input tokens even before adding irrelevant skills, rising to 1.95M input tokens at 1,000 added irrelevant skills (Table 11).
## 11. [[wiki/11-task-model-appendix-table|Task Model Appendix Table]]
**In one sentence:** Appendix tables give the exact values behind Figures 3 and 4, showing implicit-routing Pass@3 falls by the 1,000-skill setting while loaded-skill recall and zero-load rate deteriorate earlier and more sharply, which is why recall and zero-load are treated as first-class metrics.
- Table 14 (implicit-routing Pass@3 by execution model at 0/10/100/1k added skills): GLM-5 goes 57.3 / 59.8 / 56.1 / 42.7, Kimi K2.5 goes 52.4 / 56.8 / 50.6 / 43.9, MiniMax M2.5 goes 45.1 / 46.3 / 41.5 / 29.3.
- Table 15 (implicit-routing loaded-skill recall % by execution model): GLM-5 goes 79.6 / 71.8 / 55.0 / 20.9, Kimi K2.5 goes 78.8 / 74.4 / 63.2 / 40.5, MiniMax M2.5 goes 62.3 / 58.2 / 41.6 / 21.5.
- Table 16 (implicit-routing zero-load rate % by execution model, lower is better): GLM-5 goes 7.8 / 9.4 / 26.0 / 64.9, Kimi K2.5 goes 7.0 / 7.9 / 16.7 / 31.3, MiniMax M2.5 goes 13.1 / 20.7 / 39.3 / 58.4.
- The masking effect: Pass@3 declines for all three execution models by 1,000 skills, but routing metrics deteriorate earlier and more sharply — e.g. GLM-5 keeps Pass@3 near its small-library value at 100 irrelevant skills while recall has already dropped substantially and zero-load rate has increased.
- Table 17 (aggregate Pass@3 % by routing strategy at 0/10/100/1k/10k): Naive 51.6 / 54.3 / 49.4 / 38.6 / –, LLM preselect 54.9 / 52.4 / 54.9 / 51.6 / –, RAG 52.4 / 48.0 / 49.6 / 46.5 / 41.5, Hybrid preselection 52.8 / 53.7 / 50.0 / 52.8 / 50.4, where "–" means omitted infeasible settings.
- Table 18 (loaded-skill recall % by routing strategy): Naive 73.6 / 68.2 / 53.3 / 27.4 / –, LLM preselect 74.0 / 73.6 / 73.0 / 62.0 / –, RAG 74.6 / 70.1 / 69.3 / 58.6 / 48.5, Hybrid preselection 74.0 / 72.9 / 70.5 / 67.1 / 55.2.
- Table 19 (zero-load rate % by routing strategy, lower is better): Naive 9.3 / 12.7 / 27.3 / 51.6 / –, LLM preselect 8.5 / 8.4 / 9.5 / 9.8 / –, RAG 8.1 / 11.7 / 12.3 / 13.2 / 18.0, Hybrid preselection 8.1 / 8.9 / 10.7 / 9.1 / 10.7.
## 12. [[wiki/12-budget-limited-proprietary-model-results|Budget-Limited Proprietary Model Results]]
**In one sentence:** On a smaller 37-task validation subset, stronger proprietary frontier models show the same qualitative implicit-routing pressure as open-weight models — more stable Pass@3 but steeply falling loaded-skill recall as irrelevant skills grow to 1,000.
- The main experiments use open-weight models to keep evaluation cost manageable; this appendix checks whether the same implicit-routing pressure is visible for stronger proprietary frontier models.
- Because proprietary runs are substantially more expensive, only a smaller 37-task subset is evaluated and the result is treated as a qualitative consistency check rather than a second full benchmark.
- Table 20 lists the exact 37-task proprietary-validation subset, including tasks such as 3d-scan-calc, azure-bgp-oscillation-route-leak, citation-check, earthquake-phase-association, econ-detrending-correlation, energy-ac-optimal-power-flow, and fix-erlang-ssh-cve.
- Table 21 reports Pass@3 (%) at 0/10/100/1k added irrelevant skills: Claude Opus 4.6† holds at 64.9 / 62.2 / 59.5 / 62.2, Gemini 3.1 Pro† falls 59.5 to 51.4, and GPT-5.4† falls 54.1 to 43.2, generally more stable than the open-weight comparison rows on the same subset.
- Claude Opus 4.6 "remains near 60 Pass@3 even at 1,000 irrelevant skills," illustrating that final task success degrades less sharply for proprietary models on this subset.
- Table 22 loaded-skill recall (%) — golden skills whose full instructions are accessed during execution — drops steeply: Claude Opus 4.6 81.3 to 30.9, Gemini 3.1 Pro 77.4 to 43.0, and GPT-5.4 76.2 to 49.3 from 0 to 1,000 irrelevant skills.
- The decline is "sometimes slower than in the open-weight main study, especially for Gemini and GPT, but the direction is the same," supporting the conclusion that "stronger final task performance does not imply that implicit routing remains healthy."
## 13. [[wiki/13-model-scale-appendix-table|Model-scale appendix tables at 0/10/100/1k (and 10k)]]
**In one sentence:** Open-weight and proprietary loaded-skill precision, preselected-skill precision, and Pass@3 plus loaded-skill recall broken down by golden-skill count all fall as irrelevant skills scale to 1k–10k, with naive exposure collapsing most while quota-aggregated hybrid and RAG explicit routing retain recall, and non-golden loading stays rare so the failure is under-loading rather than substitution.
- Table 23 runtime loaded-skill precision for open-weight models falls at 1k irrelevant skills, with naive exposure at 88.6% (GLM-5), 87.2% (Kimi K2.5), and 76.4% (MiniMax M2.5), versus RAG at 91.9%, 91.0%, and 90.2%.
- Table 24 proprietary-model precision under implicit routing on the validation subset at 1k is 95.2% for Claude Opus 4.6, 100.0% for Gemini 3.1 Pro, and 82.7% for GPT-5.4, down from 100.0% at 0 for all three.
- Table 25 preselected-skill precision collapses unevenly by method: at 1k it is 63.0% for LLM preselect, 37.1% for RAG, and 72.0% for hybrid preselection, and at 10k it is 30.1% for RAG and 52.6% for hybrid.
- Table 26 shows naive Pass@3 and loaded-skill recall at s=1000 fall to 38.5% and 38.0% for single-golden tasks, 37.0% and 26.8% for 2–3 goldens, and 41.7% and 14.8% for ≥4 goldens, while hybrid retains 55.1%/89.3%, 50.9%/59.0%, and 53.3%/53.0%.
- Quota aggregation takes "a fixed number of top unseen skills from each query," versus max keeping the best score and mean averaging scores, and gives the strongest all-gold coverage at 10,000 irrelevant skills.
- Non-golden loads occur in only 2.32% of evaluations and above-threshold potential alternatives in 0.95%, concentrated at s=1000, with examples such as pdf-reader and pdf, or excel and xlsx.
- The chunk concludes routing collapse "primarily reflects under-loading, not substitution," and therefore emphasizes all-gold coverage, loaded-skill recall, and trace analysis in addition to Pass@3.
## 14. [[wiki/14-aggregate-recall-all-any-model|Aggregate Recall (All/Any) by Model and Preselection Trade-offs]]
**In one sentence:** Hybrid candidate quality, non-golden loading, fixed-coverage trade-offs, and routing latency show that preselection retains fewer golden skills and adds delay as distractors grow, and that aggregate coverage alone does not determine task success.
- At budget 100, hybrid candidate quality (Table 27) falls as distractors grow: e.g. Mean Agg./Rec./All/Any drops from 93.9/89.7/97.7 at s=1000 to 88.7/78.2/95.4 at s=10000.
- Each preselection method retains fewer golden skills as distractors grow, and reduced coverage limits task success because omitted skills are unavailable during execution.
- RAG can retain more golden skills than LLM preselection yet yield lower task success, so aggregate coverage alone does not determine whether the most consequential skills survive selection.
- Non-golden skill loading (Table 28) rises with s: non-golden load rate is 0.00% at s=0, 0.26% at s=10, 1.83% at s=100, and 7.19% at s=1000, with >0.8 alternative rate 3.79% only at s=1000.
- Fixed preselection (Table 30) trades reduced interference for missed golden-skill coverage: average golden exposed falls from 2.52 (all golden, no preselection) to 1.78–1.97 at 1000 distractors.
- Routing-stage median delay increases from 8 to 19 seconds for LLM preselection and from 33 to 41 seconds for Hybrid as distractors grow from 10 to 1,000; Hybrid makes two LLM calls versus one for LLM preselection.
- The latency numbers are not a controlled comparison because the two methods were run at different times and reflect API serving conditions of each period; routing latency for RAG is not reported.
## 15. [[wiki/15-algorithm-skill-conditioned-agent-execution|Algorithm 1 Skill-Conditioned Agent Execution]]
**In one sentence:** Algorithm 1 defines skill-conditioned execution as preselecting skills P ← π(I, Ss), formatting metadata, building context, then looping execution-model tool calls with Execute/Append until no tool call remains before verifying with V(F), with Algorithms 2–3 and Appendix L specifying the hybrid/baseline preselectors and prompt templates that enforce explicit skill loading.
- Algorithm 1 takes task τ = (I, F, V, G), skills Ss, preselector π, and execution model Me, and ensures verifier result r.
- Algorithm 1 steps are: P ← π(I, Ss); M ← FormatMetadata(P); x ← BuildContext(I, M); while HasToolCall(y ← Me(x)) do o ← Execute(y, F), x ← Append(x, y, o); then r ← V(F) and return r.
- Algorithm 2 (Hybrid preselection) takes instruction I, skills Ss, models Mp, Memb, queries n, candidate budget B, final budget k, and ensures selected skills P.
- Algorithm 2 steps are: Q ← Mp.GenerateQueries(I, n); E ← {(u, Memb(m(u))) : u ∈ Ss}; C ← ∅; for each q ∈ Q embed vq ← Memb(q), rank Rq ← RankBySim(vq, E), add C ← C ∪ TopUnseen(Rq, ⌈B/n⌉); then P ← Mp.SelectSkills(I, C, k) and return P.
- Algorithm 3 (Baseline preselectors) takes instruction I, skills Ss, budget k, selector model Mp, embedding model Memb, and ensures exposed skill set P, with Naive returning Ss, LLM preselect formatting metadata then SelectSkills then MatchSkills, and RAG preselect embedding I and metadata then RankBySim then TopK.
- The execution-agent initial prompt skeleton requires JSON with "analysis", "plan", "commands" (array of {"keystrokes", "duration"}) and optional "task_complete", with verbatim keystrokes executed and newline needed for bash commands.
- The SKILL SYSTEM block requires checking "available_skills" before executing commands, loading via `cat <location>`, signalling load with ONLY `{"load_skill": "skill-name"}`, and using loaded skill workflows instead of custom solutions; only skills in the exposed metadata block can be loaded, so preselection determines the visible action space.
## 16. [[wiki/16-json-answer-prompt-template|JSON Answer Prompt Template]]
**In one sentence:** The chunk specifies strict JSON-only skill-selection and query-generation prompt templates, plus field-level and fully masked intervention variants that preserve golden-skill metadata while masking distractor fields.
- The skill-selection prompt requires returning at most `{max_skills}` skill names as a JSON array, or `[]` if none is relevant.
- The prompt mandates `IMPORTANT: Return ONLY the JSON array` with no explanation and no markdown code fences so selections match unambiguously.
- The prompt structure is `## Available Skills {skills_list}`, `## Task Description {task_instruction}`, then `## Your Selection (JSON array of skill names)`.
- The hybrid preselection query-generation prompt asks for `{num_queries}` short, skill-oriented search queries covering distinct capabilities likely needed for the task.
- Query guidelines require concise, concrete, skill-oriented queries preferring capability/library/workflow phrases without restating the whole task, returned as JSON array of strings only.
- The RAG-to-LLM / hybrid final-selection prompt repeats the same strict JSON-array instruction for selecting the most likely useful skills.
- Field-level intervention variants replace only the designated distractor fields (`name`, `description`, `location`, or `name plus location`) with length-proportional `<mask>`-style placeholders while golden-skill metadata stays readable.
- The masked intervention keeps golden-skill metadata readable and replaces every irrelevant skill's name, description, and location with `<mask>` placeholders of approximately the original length.
## 17. [[wiki/17-task-description-prompt-fragment|Task-description prompt fragment (text immediately before the task description)]]
**In one sentence:** This chunk preserves only a garbled fragment of a plan-first command-line agent prompt plus a partial list of skill names, with no complete argument or results.
- The chunk is a truncated prompt fragment whose heading reads "tion immediately before the task description:", indicating text placed immediately before the task description.
- It contains a "Plan-first execution prompt" addressed to an AI assistant tasked with solving command-line tasks in a Linux environment.
- The stated agent goal is to solve the task by providing batches of shell commands given a task description and prior command output.
- It specifies that the response be formatted as JSON with an (incomplete) structure description.
- It lists fragmentary skill identifiers including gravitational-wave-detection, hvac-control, offer-letter-generator, parallel-tfidf-search, pdf-excel-diff, powerlifting-coef-calc, protein-expression-analysis, sales-pivot-analysis, software-dependency-audit, adaptive-cruise-control, azure-bgp-oscillation-route-leak, citation-check, crystallographic-wyckoff-position-anal, dialogue-parser, dynamic-object-aware-egomotion, and earthquake-plate-calculation.
- The fragment includes two isolated numbers, "100" and "80", with no labels or units tying them to any claim.
- No complete finding, mechanism, comparison, or numeric result is present in this chunk alone.
## 18. [[wiki/18-per-task-pass-at-3-econ-detrending|Per-task Pass@3: econ-detrending-correlation chart (Naive exposure)]]
**In one sentence:** Figure 6 shows per-task Pass@3 under Naive exposure collapsing from blue/success at small library sizes to red/failure at hundreds to thousands of added irrelevant skills, with rows sorted by the drop from 0 to 1,000 irrelevant skills so routing collapses appear near the top.
- Figure 6 plots per-task Pass@3 for Naive exposure as added irrelevant skills grow over columns 0, 10, 100, 1k, and 10k, with red meaning all trials fail and blue meaning all trials pass.
- Rows are SkillsBench tasks sorted by the Naive drop from no irrelevant skills to 1,000 irrelevant skills, so collapses under implicit routing appear near the top.
- The chunk's direct form of routing collapse is rows that are blue or light blue at small library sizes turning red at larger library sizes.
- The aggregate result is made concrete by task heterogeneity: some tasks remain stable while many show abrupt failures once the library reaches hundreds or thousands of irrelevant skills.
- The explicit-routing heatmaps are framed as testing whether those same top rows become more stable when the execution agent sees a smaller selected skill set.
- The implicit-routing prompt requires explicitly reasoning about which available skills are relevant before executing commands and loading a skill with ONLY `{"load_skill": "skill-name"}` via `cat <location>`, using best-practice workflows instead of custom solutions.
## 19. [[wiki/19-llm-preselection-per-task-pass-at-3|LLM Preselection: Per-Task Pass@3 Under Skill Scaling]]
**In one sentence:** This chunk is a garbled figure-only extraction titled "LLM preselect: per-task Pass@3 under skill scaling" whose per-task Pass@3 values are not recoverable from the text.
- The chunk's only interpretable claim is its figure title: "LLM preselect: per-task Pass@3 under skill scaling".
- The chunk states the metric encoding as "Pass@3 (red=fail, blue=success)" but preserves no recoverable per-task color/value assignments.
- The chunk lists task labels including mario-coin-counting, threejs-structure-parser, lake-warming-attribution, lean4-proof, spring-boot-jakarta-migration, 3d-scan-calc, and dapt-intrusion-detection.
- The chunk lists further task labels including manufacturing-fjsp-optimization, video-tutorial-indexer, weighted-gdp-calc, civ6-adjacency-optimizer, data-to-d3, energy-ac-optimal-power-flow, and grid-dispatch-operator.
- The chunk lists additional task labels including manufacturing-codebook-normalization, pddl-tpp-planning, pptx-reference-formatting, simpo-code-reproduction, energy-market-pricing, flood-risk-analysis, and gravitational-wave-detection.
- The chunk lists more task labels including hvac-control, offer-letter-generator, parallel-tfidf-search, pdf-excel-diff, powerlifting-coef-calc, protein-expression-analysis, sales-pivot-analysis, and software-dependency-audit.
- The chunk lists remaining task labels including adaptive-cruise-control, azure-bgp-oscillation-route-leak, citation-check, crystallographic-wyckoff-position-anal, dialogue-parser, dynamic-object-aware-egomotion, and earthquake-plate-calculation.
- No numeric Pass@3 scores, scale points, or success/failure conclusions per task can be stated because the chunk preserves only fragmented axis fragments ("100", "80", "60", "40", "20") without task-to-value mapping.
## 20. [[wiki/20-per-task-pass-at-3-anonymizer-and-more|Per-task Pass@3: paper-anonymizer, pedestrian-traffic-counting and more (Figures 7–8)]]
**In one sentence:** Per-task Pass@3 heatmaps (red=fail, blue=success) show explicit LLM preselection keeps many tasks blue/stable as irrelevant skills grow while the full metadata list still fits, whereas embedding RAG stays feasible at 10,000 skills but yields mixed outcomes and hybrid preselection reduces variance via a more diverse candidate pool.
- Pass@3 is encoded as red=fail and blue=success in per-task heatmaps over added irrelevant skills.
- Compared with Naive exposure, many rows in Figure 7 (LLM preselection) remain blue or light blue as the skill library grows.
- Explicit routing stabilizes task success when the full metadata list still fits in context.
- At scale, rows often turn light red or red as irrelevant skills are added (the Naive/implicit contrast to Figure 7).
- Embedding RAG (Figure 8) is feasible at the 10k scale but shows mixed colors across tasks.
- Mixed RAG colors mean semantic retrieval alone misses some task-specific skill combinations.
- Figures 8 and 9 focus on the scalable retrieval-based setting, distinct from the full-metadata-list preselection setting.
- Hybrid preselection reduces some RAG variance by constructing a more diverse candidate pool before final selection.
## 21. [[wiki/21-hybrid-preselection-per-task-pass-at-3|Hybrid preselection: per-task Pass@3 under skill scaling]]
**In one sentence:** For hybrid preselection, Figure 9 plots per-task Pass@3 against added irrelevant skills and states that the method keeps a compact candidate set while recovering more large-scale tasks than single-query RAG, especially when several capabilities must be retrieved together.
- This chunk is Figure 9, titled "Per-task Pass@3 for hybrid preselection."
- The chart's x-axis is "Added irrelevant skills" with ticks at 0, 10, 100, 1k, and 10k.
- The chart's y-encoding is "Pass@3 (red=fail, blue=success)" with scale marks at 0, 20, 40, 60, 80, and 100.
- The chunk states the method "keeps a compact candidate set" while recovering large-scale tasks.
- The chunk claims hybrid preselection recovers "more large-scale tasks than single-query RAG."
- The stated advantage is largest "especially when several capabilities must be retrieved together."
- Per-task rows shown include mario-coin-counting, threejs-structure-parser, lake-warming-attribution, lean4-proof, spring-boot-jakarta-migration, and 3d-scan-calc among many others.
- The figure appears on page 22 of the source.
## The argument in five moves
1. Progressive disclosure makes skill choice implicit execution-time routing over names/descriptions, tested by holding SkillsBench tasks and golden skills fixed while scaling irrelevant skills from 0 to 10,000.
2. As distractors grow, agents under-load rather than substitute — loaded-skill recall collapses (73.6% to 27.4%), zero-loads surge (9.3% to 51.6%), and Pass@3 masks the failure — while the same models still select golden skills at high recall (73.9%+) when routing is the sole objective.
3. Masking and plan-first interventions diagnose two interferences: meaningful distractor descriptions semantically suppress loading (masking descriptions alone restores recall), and competing with task execution degrades selection (plan-first 39.9% vs isolated preselection 70.6%).
4. Explicit preselection narrows the executor's visible set and stabilizes skill use with lower token cost, with scale-dependent winners — LLM preselection around 100 skills, hybrid multi-query plus LLM selection at 1,000–10,000 — but trades coverage loss and routing latency.
5. Therefore growing skill libraries require explicit routing and skill-use metrics (recall, zero-load, all-gold) rather than task success alone, with proprietary-model checks, per-task heatmaps, and appendix tables confirming the same qualitative collapse holds across models, golden-skill counts, and scales.
