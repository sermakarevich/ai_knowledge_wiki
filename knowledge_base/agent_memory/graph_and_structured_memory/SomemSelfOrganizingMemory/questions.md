---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Can LLM Agents Organize Their Own Memory?

### Q1. What central question does the paper ask, and what is SOMEM?

> [!tip]- Answer
> The paper asks whether LLM agents can organize their own persistent memory using ordinary documents, since fixed weights cannot retain deployment-time preferences, progress, and environment changes. SOMEM stores memory in linked Markdown documents where the agent decides what to summarize, how to group related information, and when to revise topics. Every summary stays linked to original interactions as evidence, the runtime validates updates and derives temporal, relational, and recent views, and the agent follows links at query time. Gains are 2.66 pp on LoCoMo, 3.10 pp on BEAM-100K, and 2.00 pp on LongMemEval-S. See [[wiki/01-paper-framing-and-question|Can LLM Agents Organize Their Own Memory?]].

### Q2. How are Writer/Reader and runtime responsibilities split, and what gate does every edit pass?

> [!tip]- Answer
> The LLM decides semantic organization as Writer and Reader while the runtime enforces invariants, producing accepted persistent memory from immutable evidence plus rebuilt access views. Every revision follows propose → validate → install: accept means atomic install, re-link, and rebuild views, and periodic plus final reorganizations reuse the same path. The checklist is Source unchanged, Topic paragraph contract, source refs resolve, valid time values, links hit block IDs, paths stay in workspace, and Core refs plus capacity. Memory tools are bounded as ℱ = {memory_search, bash} used within visibility and budget. See [[wiki/02-runtime-validation-accept-gate|Runtime validation checks whether to accept]].

### Q3. What are St, Tt, and Ct, and how is a memory unit annotated?

> [!tip]- Answer
> St holds archived Source records that stay immutable at write time, Tt is the agent-maintained Topic document collection, and Core Ct ∈ Tt is a size-bounded file promoted with long-term preferences and placed in every query context. Each paragraph is a unit ui = (bi, ci, Ei, Li) with stable id bi, text ci, evidence set Ei, and links Li, where each annotation (sij, τij, Rij) ties span sij to event time τij and Source refs Rij. Markdown renders a footnote marker after the statement, a definition with time plus source links, and a trailing paragraph identifier, preserving year, month, or day precision. See [[wiki/03-archived-source-state|Archived Source State (St) and Memory Formalism]].

### Q4. How are Graph, Timeline, and Recent derived, and how does the Reader answer a question?

> [!tip]- Answer
> Derived views are Gt = Graph(Tt), Lt = Timeline(Tt), and Rt = RecentK(Tt), built by code so the model need not write each representation separately. Graph parses references bj ∈ Li into an outgoing/backlink Relations index, Timeline groups statements by τij into timeline/YYYY.md, YYYY/MM.md, and YYYY/MM/DD.md files, and RecentK selects the K most recently created units. Retrieval is read-only F = {Search, List, Read} with BM25 or dense search plus path/date filters and file listing with line ranges, and the answer is y = Agent(q; Mt, F) over Mt = (St, Tt, Ct, Gt, Lt, Rt) with Core, Recent, inventory, and question date as initial context. See [[wiki/03-archived-source-state|Archived Source State (St) and Memory Formalism]].

### Q5. Which datasets and question counts define the main comparisons, ablations, and Reader-effort analyses?

> [!tip]- Answer
> LoCoMo covers 4 QA types with 1,540 full questions and a 100-question Reader-effort subset, LongMemEval-S covers 6 types with 500 questions and no subset, and BEAM-100K covers 10 capabilities with 400 full questions and a 200-question subset. Main method comparisons use the complete evaluation sets, component ablations use the full LoCoMo set, and Reader-effort analyses use fixed stratified subsets selected independently of outputs and shared across conditions within each analysis. BEAM-100K capabilities are IE, MR, TR, KU, CR, EO, IF, PF, SUM, and ABS. See [[wiki/04-dataset-statistics-table|Dataset statistics and evaluation setup (Table 1)]].

### Q6. How are LoCoMo/LongMemEval-S and BEAM-100K scored, and what is the shared-Reader setup?

> [!tip]- Answer
> LoCoMo and LongMemEval-S use GPT-4o-mini at temperature 0 as judge on complete unmodified answers, reporting LJ accuracy by type and overall as proportion correct. BEAM-100K scores each rubric criterion 0, 0.5, or 1, averages criteria within a question then over questions for the nugget score, plus pass rate for scores ≥ 0.5. In primary comparisons GPT-6 Luna serves as both Writer and Reader for every method with no Reader reasoning effort, Full Context answers from complete history, and extra SOMEM backbone rows are excluded from ranking. See [[wiki/04-dataset-statistics-table|Dataset statistics and evaluation setup (Table 1)]].

### Q7. Who leads the LongMemEval-S KU/MS/SSA/SSP/SSU/TR table, and what does the dagger row mean?

> [!tip]- Answer
> SOMEM leads Overall at 76.50, while SOMEM† reaches 90.20 but uses DeepSeek V4 Flash and is excluded from ranking since all other rows use GPT-6 Luna. By column, Full Context leads KU at 92.31 and SSA tied at 96.43, LightMem leads MS at 75.56 and SSP at 86.67, and SOMEM leads SSU at 98.57 (100.00 with †) plus TR at 73.31. LightMem is strong overall at 74.50 but collapses on SSA at 25.00, showing the breakdown matters more than one overall rank. See [[wiki/05-method-metrics-comparison|Method comparison across KU / MS / SSA / SSP / SSU metrics]].

### Q8. What do LoCoMo ablations and Writer–Reader reuse show?

> [!tip]- Answer
> On all 1,540 LoCoMo questions Full scores 88.96%, and removing Source hurts most to 80.32% with SH 83.35, MH 82.98, OD 52.08, and TR 78.50, while removing Topic falls to 86.04% and removing Core, Recent, Timeline, or Graph stays near 87.66–88.96%. Frozen Writer memory is reusable: other Readers use the same documents and evidence references without rebuilding, so Writer and Reader can be chosen separately. Reader choice shifts the profile, with DeepSeek V4 Flash higher on multi-hop than GPT-5.6 Luna and Gemini 3 Flash while Qwen 3.8 Flash is consistently highest on open-domain. See [[wiki/05-method-metrics-comparison|Method comparison across KU / MS / SSA / SSP / SSU metrics]].

### Q9. How is Reader-effort scaling measured, and what is the efficiency finding?

> [!tip]- Answer
> Figure 3 fixes 100 LoCoMo and 200 BEAM-100K questions and varies requested effort None, Low, Medium, High, xHigh, and Max while reusing memory and questions within each sweep. The x-axis is mean cumulative Reader input plus output tokens per question including cached and repeated input, with LoCoMo as LJ accuracy and BEAM as mean nugget ×100. More effort generally helps with more sustained gains on BEAM's longer histories, but gains saturate and can reverse at the top setting. Higher effort need not cost more: GPT-6 Luna High→xHigh on BEAM-100K improves quality while reducing searches, reads, calls, and total tokens. See [[wiki/06-score-results-figure|Reader scaling figure, related work, conclusion and limitations]].

### Q10. What are the stated conclusion and limitations?

> [!tip]- Answer
> The conclusion claims SOMEM shows agents can organize persistent memory with ordinary Markdown, that LoCoMo analyses clarify roles of evidence and Topic documents, and that frozen memory reuses across Readers with further gains from reasoning effort at sometimes lower token cost. Limits state comparisons and ablations mainly cover QA over histories, use fixed subsets and single runs with ablations within sampling uncertainty, rely on uncalibrated LLM judges, and use non-equivalent effort labels across providers. The runtime checks references and structure but cannot guarantee semantic correctness or completeness, and construction, maintenance, and multi-round reading add overhead plus deployment needs for access control and isolation. See [[wiki/06-score-results-figure|Reader scaling figure, related work, conclusion and limitations]].

### Q11. Which prior systems does the reference list enumerate?

> [!tip]- Answer
> It lists production and structured memories including Mem0, Zep temporal knowledge graph, ByteRover, TiMem, Infini Memory topic documents, Mnemis, Memory OS, MemOS, MIRIX, E-mem, A-Mem, LightMem, What deserves memory, MemGPT, Mem-machine, and DeltaMem. It cites benchmarks LongMemEval, very long-term conversational memory evaluation, and Beyond a million tokens, plus retrieval and tooling foundations IR-CoT, ReAct, BM25, Generative agents, GUI-Lens, LLM-as-Code, AIOS semantic file system, MemoryBank, the Memory survey, and LangMem software. The chunk is pages 9–10 bibliographic detail with no new argument of its own. See [[wiki/07-related-work-and-references|Related Work and References]].

### Q12. What checks, organization rhythm, query tools, and turn limits define implementation?

> [!tip]- Answer
> Every edit is staged and installed only after Source immutability, Topic paragraph structure, source-reference and link resolution, temporal value, and allowed-path checks, with Core adding reference and capacity checks; accepted edits are normalized, moved links repaired, and Graph, Timeline, Recent, and inventory rebuilt. New interactions archive as Source before Writer integration, periodic passes revisit changed Topic files with an optional full final pass, and an optional post-write probe triggers repair. Queries supply Core, Recent, inventory, and question date with no fixed order over bm25_search, embedding_search, list/read with offsets, or shell ls/find/rg/grep/cat, capped at 20 QA turns for LoCoMo and 50 for BEAM-100K and LongMemEval-S. See [[wiki/08-implementation-details|Implementation Details]].

### Q13. What judge prompt, paired-ablation result, and cost figures should you recall?

> [!tip]- Answer
> Figure 5 asks for CORRECT/WRONG with JSON key label after a one-sentence explanation, grading generously so same-topic long answers and same-date format variants count CORRECT and never emitting both labels. Paired Table 9 on 1,540 LoCoMo questions shows w/o Source −8.64 pp with 28 W→R versus 161 R→W and w/o Topic −2.92 pp, while Core, Recent, Timeline, and Graph sit near zero. SOMEM reaches 94.00% on the shared-Reader subset and 61.50% BEAM-100K pass rate, at full-LoCoMo cost $229.73 total with $118.85 one-time construction, ~$0.07 per query, 66.3% cached input, and 5.2–7.4 calls plus ~20 s per question. See [[wiki/09-annotation-labeling-prompt|Annotation Labeling Prompt (LLM-as-a-Judge on LoCoMo)]].

### Q14. Evaluation: your team can afford only one more measurement before deciding whether to deploy SOMEM — which cost-versus-quality tradeoff should you probe, and what would you recommend?

> [!tip]- Answer
> Probe per-question Reader scaling against total cost, since input tokens dominate output by ~100× yet extra reasoning can improve quality while lowering searches and total tokens in some BEAM settings. Compare GPT-6 Luna, GPT-6.1 Sol, Qwen 3.8 Flash, and GLM-5.3 Flash on Score versus Input/Output/Total K/Q from Table 15, then weigh full-LoCoMo totals like SoMem $229.73 versus Mem0 $6.75 and LightMem $6.46 from Figure 6 with Table 16 calls and latency. Recommend SOMEM only if your workload resembles long-history QA where reuse and efficient access offset construction, otherwise pick a cheaper baseline and re-test on your own histories. See [[wiki/10-reader-effort-score-metric|Reader Effort Score Input (K/Q) Output]].
