> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Threats to Validity and Limitations
**In one sentence:** The study's memory-use metrics are diagnostic proxies scored by a same-provider judge, its results depend on a fixed write/query/retrieval protocol with a 0.6 completion threshold, cover only one MemoryArena domain with 40 tasks and near-floor full-task success, and do not establish causal memory effects or production readiness.
## Key points
- Answer overlap, non-contradiction, and marked usage are automatically derived proxies treated as diagnostic indicators, not human-validated measures of memory quality.
- For Mem0, the diagnostic indicators are calculated only when retrieval succeeds, with failures reported separately.
- Task outcomes depend on a fixed completion threshold of 0.6, so a different cutoff could change progress_score and strict success.
- Responses are scored by GPT-4o-mini, from the same provider as GPT-5.5 and the internal processing LLM for all memory systems, risking provider-associated or style-preference bias.
- The harness caps retrieval at three records per subtask, so observed retrieval volume reflects both system behavior and the fixed limit, including two server-supplied skill descriptions in Acontext's volume before any benchmark interaction is written.
- After each subtask the harness writes one record containing the current question and final answer, so the comparison evaluates systems under a shared forced-write protocol rather than each system's native memory-management strategy.
- The evaluation covers one MemoryArena domain, four conditions, three LLMs, 40 tasks, and three repeated executions per condition, with memory reset before each task, so it does not examine cross-task transfer or persistent memory.
- Near-floor Pass@k values create a floor effect for strict completion, so evidence for partial-progress improvement is stronger than evidence for differences in reliable task completion.
---
## Construct validity
**Covers:** Section 6, Construct validity

- Answer overlap, non-contradiction, and marked usage are "automatically derived proxies rather than independently human-validated assessments," treated "as diagnostic indicators rather than measures of memory quality."
- For Mem0, "these indicators are calculated only when retrieval succeeds, and failures are reported separately."
- Low answer overlap "indicates weak token-level alignment with the generated answer rather than low relevance to the question."
- Non-contradiction "indicates absence of detected conflict with the task fact ledger rather than perfect memory quality."
- Marked usage "indicates records classified as used through used_memory_ids or an overlap-based or LLM-based fallback rather than proof that retrieved content was relevant, necessary, or sufficient."
- Task outcomes "depend on the fixed completion threshold of 0.6, and a different cutoff could change progress_score and strict success."
- Judge threat: "Responses are scored by GPT-4o-mini, which comes from the same provider as GPT-5.5 and serves as the internal processing LLM for all memory systems. This may introduce provider-associated or style-preference bias."
- "Using the same judge standardizes scoring across configurations but does not eliminate differential bias across LLMs."
- "Future work should repeat scoring with independent judges or human assessment to determine whether the rankings remain stable."

## Internal validity
**Covers:** Section 6, Internal validity

- Results "may be influenced by choices in the evaluation pipeline, including the prompt template, memory-write policy, retrieval configuration, scoring rubric, and system-specific formatting."
- "The harness caps retrieval at three records per subtask, so systems that repeatedly reach the cap may be truncated by the evaluation setup."
- "Observed retrieval volume therefore reflects both memory-system behavior and the fixed retrieval limit, and Acontext's volume includes two server-supplied skill descriptions returned before any benchmark interaction is written."
- "The retrieval query is also fixed: the raw current subtask question is submitted as the query."
- "Query rewriting, constraint-directed retrieval, or explicit memory queries could change retrieval quality and downstream usage."
- Write policy: "After each subtask, the harness writes one record containing the current question and final answer. This protocol does not store full reasoning traces, rejected alternatives, tool traces, or all constraints considered during generation."
- "The comparison should therefore be interpreted as an evaluation of the memory systems under a shared forced-write protocol rather than a complete assessment of each system's native memory-management strategy."
- "All Hindsight and GPT-5.5 observations invoked the adapter's local fallback at least once, and several Hindsight findings are sensitive to excluding this condition."
- "The event logs do not preserve execution identifiers, so RQ2 averages pooled observations rather than reconstructing execution-specific trajectories, and incomplete event traces were replaced with traces generated under the same protocol."
- No full fact lineage: "the study does not trace the complete lineage of individual facts from writing through retrieval to downstream application. The RQ2 and RQ4 findings therefore identify patterns consistent with within-task reuse, but do not establish that a particular retrieved memory caused an observed performance improvement."

## External validity
**Covers:** Section 6, External validity

- Scope: "The evaluation covers one MemoryArena domain, four conditions, three LLMs, 40 tasks, and three repeated executions per condition."
- "The findings may not generalize to other domains, longer interaction horizons, alternative execution pipelines, alternative memory systems, or updated model versions."
- "Because memory is reset before each task and repeated execution, the study does not examine cross-task transfer, accumulated reusable skills, open-ended multi-session memory, persistent organizational memory, or privacy-sensitive settings."
- "This is particularly relevant for Acontext, whose skill-learning design may benefit from reuse across broader histories than those evaluated here."
- "The stateless baseline receives neither external memory nor previous conversation history, and we do not compare against a long-context baseline containing prior interaction history."
- "The study therefore does not determine whether external memory provides benefits over retaining the full interaction history in context."
- Tasks "provide interdependent sequences in which later steps depend on earlier choices, constraints, and intermediate information," relevant to "AI-supported software evolution and engineering workflows."
- Future work "should evaluate the same systems on software-specific artifacts such as requirements, issue reports, code changes, architecture decisions, and technical documentation."
- "Real software evolution workflows may also involve longer memory horizons, richer artifacts such as issue states, code review comments, tool outputs, and design rationale, and decisions that are revised or contradicted over time."

## Conclusion validity
**Covers:** Section 6, Conclusion validity

- "We apply Holm correction within the specified comparison families and report effect sizes alongside statistical significance."
- Effects are not uniform: "the memory-system and LLM interaction is statistically significant and driven primarily by GPT-5.5, while Acontext exhibits only weak and analysis-dependent gains over stateless."
- "The task-blocked repeated-measures ANOVA summarizes the overall effects of memory system and LLM, but it averages repeated executions within each cell."
- "Because a mixed-effects model was not fitted, the interaction should be interpreted as evidence of configuration-dependent variation rather than a precise estimate of all variance sources."
- "The execution identifiers are not passed as sampling seeds to the LLM APIs, so variation across repeated executions also reflects uncontrolled sampling behavior."
- For RQ2, "the primary analysis contains three LLM observations for each task; the task-level sensitivity analysis reduces this dependence and preserves the principal subtask-1 and subtask-3 findings."
- "The near-floor Pass@k values indicate a floor effect for strict completion, limiting our ability to distinguish whether memory has little effect on completion or whether the benchmark setting is too difficult for reliable full-task success under all configurations."
- "Accordingly, the evidence for partial-progress improvement is stronger than the evidence for differences in reliable task completion."

## Reproducibility and deployment boundary
**Covers:** Section 6, Reproducibility and deployment boundary; Section 7 Conclusion (as present in chunk)

- "The study relies on hosted LLMs and evolving memory-system implementations, and exact replication may therefore be affected by changes in these services."
- "The harness is custom and is not the official MemoryArena runner."
- "The experiment code, including the custom harness and analysis scripts, is publicly available in an anonymous replication repository [18]."
- "The study dataset, including task selections, execution logs, retrieval logs, and scoring outputs, is archived separately [19]."
- "The study does not evaluate operational concerns such as cost, latency, privacy, memory poisoning, stale memories, user trust, or human acceptance."
- "The results therefore characterize memory systems within a MemoryArena-based evaluation and do not establish readiness for unsupervised use in high-impact settings."
- Conclusion figures in chunk: "40 MemoryArena-based tasks, three LLMs, and three repeated executions, yielding 1,440 task-level observations"; "Mem0 and Hindsight improved partial progress, whereas Acontext's smaller gain was not robust under task-level analysis and full-task success remained near the floor"; "greater retrieval volume did not consistently correspond to higher answer overlap, marked usage, or progress."
