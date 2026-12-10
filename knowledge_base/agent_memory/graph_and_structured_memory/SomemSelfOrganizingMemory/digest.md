> [[index|Wiki]] | [[summary|Summary]]

# Can LLM Agents Organize Their Own Memory? — Digest

## 1. [[wiki/01-paper-framing-and-question|Can LLM Agents Organize Their Own Memory?]]

**In one sentence:** The paper asks whether LLM agents can organize their own persistent memory using ordinary linked documents, and introduces self-organized memory (SOMEM), where the agent decides what to summarize, how to group related information, and when to revise topics, with every summary linked to original interactions as evidence.

## Key points
- In most LLM agents weights are fixed after deployment, so new information (preferences, task progress, environment changes) must be retained in external memory.
- Existing approaches often rely on predefined records and fixed organizational rules, which cannot readily accommodate evolving tasks and interactions.
- SOMEM stores memory in linked documents: the agent decides what to summarize, how to group related information, and when to revise existing topics.
- Every summary the agent produces stays linked to the original interactions as evidence, and the runtime validates updates and automatically derives temporal, relational, and recent-memory views.
- At query time the agent chooses what to search and read, following document links and inspecting original evidence as needed.
- On LoCoMo, BEAM-100K, and LongMemEval-S, SOMEM outperforms the strongest baseline by 2.66, 3.10, and 2.00 percentage points, respectively.
- The constructed memory can be reused across models, and additional reasoning effort can further improve answer quality.
- Code is available at: https://github.com/Qi202/SoMem.

## 2. [[wiki/02-runtime-validation-accept-gate|Runtime validation checks whether to accept]]

**In one sentence:** In SOMEM the LLM decides semantic organization as Writer/Reader while the runtime validates each proposed edit and only then installs it as persistent memory, rebuilding the access views from accepted content.

## Key points
- Role split: "LLM decides (Writer, Reader)" while "runtime enforces invariants" leading to "accepted persistent memory" from "immutable evidence" plus "rebuilt access views".
- Memory tools are bounded and in-context: the chunk names the tool set as "ℱ = {memory_search, bash}" used "within visibility and budget" to "search content · read files · inspect Source".
- Every revision goes through the same gate: "propose → validate → install path", where "accept → atomic install, re-link, rebuild views", and "Periodic and final reorganization reuse the same propose → validate → install path".
- The visible validation checklist is: "Source unchanged", "Topic paragraph contract", "source refs resolve", "valid time values", "links hit block IDs", "paths stay in workspace", "Core refs + capacity".
- Contributions claimed: formulate self-organized memory as editable semantic content with links to supporting evidence; develop a reorganization procedure that validates edits and reconstructs access views; demonstrate effectiveness on LoCoMo, BEAM-100K, and LongMemEval-S with a shared GPT-6 Luna Reader, across multiple backbones, with memory reusable across models.
- Memory formalism started in chunk: "St = Append(St−1, xt), (1)" and "(Tt, Ct) = Organize(St, Tt−1, Ct−1)", where new interaction records are archived as Source and the agent revises Topic documents from which a small Core is promoted.
- Access views are deterministic derivatives: "Deterministic code derives Graph, Timeline, and Recent views from Topic", listed as "Timeline ℒt", "Recent ℛt", "Graph 𝒢t".

## 3. [[wiki/03-archived-source-state|Archived Source State (St) and Memory Formalism]]

**In one sentence:** SOMEM keeps immutable archived Source records in St plus agent-maintained Topic documents (Tt) and Core (Ct), formalizes each paragraph as an addressable memory unit with evidence annotations, and derives Graph, Timeline, and Recent views plus read-only retrieval operations for answering.

## Key points
- St holds archived Source records that stay immutable at write time, while Tt is the agent-maintained Topic document collection and Core (Ct ∈ Tt) is a size-bounded Markdown file placed in the initial context of every query.
- Each paragraph is a memory unit `ui = (bi, ci, Ei, Li)` with stable id `bi`, text `ci`, evidence set `Ei`, and links `Li`; each annotation is `(sij, τij, Rij)` tying statement span `sij` to event time `τij` and Source references `Rij`.
- Event times preserve Source precision as year, month, or day, and Markdown rendering uses a footnote marker after the statement, a definition with time plus source links, and a trailing paragraph identifier.
- Organization edits are staged before acceptance: the runtime checks Source immutability, document structure, and resolution of evidence references and links, then installs accepted edits and rebuilds derived views while rejected edits preserve prior state.
- Derived views are `Gt = Graph(Tt)`, `Lt = Timeline(Tt)`, `Rt = RecentK(Tt)`: Graph parses references `bj ∈ Li` into outgoing/backlink Relations index, Timeline groups statements by `τij` into `timeline/YYYY.md`, `timeline/YYYY/MM.md`, `timeline/YYYY/MM/DD.md` files, and RecentK selects the K most recently created units.
- Retrieval is read-only `F = {Search, List, Read}` with BM25 or dense search plus optional path/date-range filters, file listing/reading with line ranges, and per-question memory `Mt = (St, Tt, Ct, Gt, Lt, Rt)` with answer `y = Agent(q; Mt, F)`.
- Evaluation setup compares full memory-method configurations on LoCoMo (SH/MH/OD/TR), LongMemEval-S (KU/MS/SSA/SSP/SSU/TR), and BEAM-100K (ten — cut off in chunk).

## 4. [[wiki/04-dataset-statistics-table|Dataset statistics and evaluation setup (Table 1)]]

**In one sentence:** The paper evaluates on three fixed datasets — LoCoMo (1,540), LongMemEval-S (500), and BEAM-100K (400) — using full sets for main comparisons, the full LoCoMo set for ablations, and fixed stratified subsets for Reader-effort analysis.

## Key points
- LoCoMo covers 4 QA types with 1,540 full questions and a 100-question Reader-effort subset; component ablations use the full LoCoMo set.
- LongMemEval-S covers 6 QA types with 500 questions and no subset (500 / –).
- BEAM-100K covers 10 capabilities with 400 full questions and a 200-question subset.
- Main method comparisons use the complete evaluation sets; Reader-effort analyses use fixed subsets.
- Subsets are stratified by conversation and question type, selected independently of model outputs and scores, and all conditions within one analysis use the same subset.
- LoCoMo and LongMemEval-S use GPT-4o-mini (temperature 0) as judge on complete, unmodified answers, reporting LLM-judge accuracy by type and overall (proportion correct).
- BEAM-100K scores each rubric criterion 0, 0.5, or 1, averages criteria within a question then over questions for the nugget score, plus pass rate for scores ≥ 0.5.

## 5. [[wiki/05-method-metrics-comparison|Method comparison across KU / MS / SSA / SSP / SSU metrics]]

**In one sentence:** The chunk compares methods on KU, MS, SSA, SSP, SSU, TR and Overall scores plus LoCoMo ablations, Writer–Reader reuse, and Reader reasoning-effort scaling, with S O M EM on top and memory reusable across Readers.

## Key points
- S O M EM leads Overall at 76.50, and S O M EM† reaches 90.20, but the † row uses DeepSeek V4 Flash and is excluded from the ranking while all other rows use GPT-6 Luna.
- On the KU/MS/SSA/SSP/SSU breakdown, leaders vary by column: Full Context leads KU (92.31) and SSA (tied 96.43), LightMem leads MS (75.56) and SSP (86.67), and S O M EM leads SSU (98.57, 100.00 with †).
- Removing Source hurts most in the LoCoMo ablation: Overall falls from 88.96 (Full) to 80.32, with SH 83.35, MH 82.98, OD 52.08, TR 78.50.
- Frozen Writer memory is reusable: other Readers can use the same documents and evidence references without rebuilding memory, so Writer and Reader can be chosen separately.
- Reader choice changes the task profile: DeepSeek V4 Flash has higher multi-hop accuracy than GPT-5.6 Luna and Gemini 3 Flash, while Qwen 3.8 Flash consistently has the highest open-domain accuracy.
- More Reader reasoning effort generally helps, with more sustained gains on BEAM's longer histories, but gains saturate and can reverse at the highest setting depending on Reader and task.
- Higher effort does not always cost more tokens: on BEAM-100K, moving GPT-6 Luna from High to xHigh improves quality while reducing searches, document reads, Reader calls, and cumulative token usage.

## 6. [[wiki/06-score-results-figure|Reader scaling figure, related work, conclusion and limitations]]

**In one sentence:** This chunk reports Figure 3 reader-scaling setup on fixed LoCoMo and BEAM subsets, surveys memory representation and retrieval work positioning SOMEM, claims SOMEM shows LLM agents can organize their own persistent memory, and lists evaluation and overhead limitations.

## Key points
- Figure 3 uses fixed subsets of 100 LoCoMo questions and 200 BEAM-100K questions to study Reader scaling.
- The x-axis is mean cumulative Reader input and output tokens per question, including cached and repeated input.
- LoCoMo reports LJ accuracy while BEAM reports mean nugget score (×100), with colors for models and point labels for requested effort levels None, Low, Medium, High, xHigh and Max.
- The chunk states reasoning may improve answer quality and also reduce token consumption through more efficient memory access, potentially lowering usage costs.
- Related-work memory systems differ in stored content and links: compact records, agent add/update/delete/search tools, prediction-error retention, attributes and associative links, raw episodes with dialogue, separated stages, temporal levels, hierarchical graphs, knowledge graphs, tiered short/mid/long-term, OS-style management, buffered topic documents, and LLM-curated context trees.
- SOMEM is positioned as agent-organized documents with resolvable source references: the model edits semantic content, original interactions remain accessible, code validates edits and derives access views, and semantic organization stays with the model.
- The conclusion claims experiments on three memory benchmarks show effectiveness, LoCoMo component analyses clarify roles of original evidence and organized Topic documents, and the resulting memory can be reused by different Readers with further gains from added reasoning effort.
- Limitations state full-dataset comparisons and ablations mainly cover memory-based QA over conversation histories, use fixed subsets and single runs, rely on LLM judges without systematic human calibration, have ablations within sampling uncertainty, use non-equivalent reasoning-effort labels across providers, and incur construction/maintenance/reading overhead without guaranteed semantic correctness or completeness.

## 7. [[wiki/07-related-work-and-references|Related Work and References]]

**In one sentence:** This chunk is the paper's cited-reference list (pages 9–10), enumerating prior memory systems, benchmarks, and retrieval/reasoning methods with full bibliographic details.

## Key points
- The chunk lists production-oriented agent-memory systems, including Mem0 (Chhikara et al., 2025, arXiv:2504.19413) and Zep temporal knowledge-graph memory (Rasmussen et al., 2025, arXiv:2501.13956).
- It cites hierarchical and temporal consolidation approaches: ByteRover (Nguyen et al., 2026, arXiv:2604.01599), TiMem (Li et al., 2026, arXiv:2601.02845), Infini memory with topic documents (Ji et al., 2026, arXiv:2606.10677), and Mnemis dual-route retrieval on hierarchical graphs (Tang et al., 2026, ACL pages 23914–23928).
- It cites memory-OS and multi-agent designs: Memory OS of AI agent (Kang et al., 2025, EMNLP pages 25961–25970), MemOS (Li et al., 2025, arXiv:2507.03724), MIRIX (Wang and Chen, 2025, arXiv:2507.07957), E-mem multi-agent episodic reconstruction (Wang, Lin, et al., 2026a, ICML vol. 306), and A-Mem (Xu et al., 2025, NeurIPS vol. 38).
- It cites memory-management and distillation work: LightMem (Fang et al., 2026, 14th ICLR), "What deserves memory" adaptive distillation (Ma, Nan, and Wu, 2026, 64th ACL pages 34789–34812), MemGPT as OS (Packer et al., 2023, arXiv:2310.08560), Mem-machine (Wang et al., 2026b, arXiv:2604.04853), and DeltaMem RL management (Zhang et al., 2026, arXiv:2604.01560).
- It cites evaluation and long-context benchmarks: LongMemEval (Wu et al., 2025, 13th ICLR), very long-term conversational memory evaluation (Maharana et al., 2024, 62nd ACL), and "Beyond a million tokens" (Tavakoli et al., 2025, arXiv:2510.27246).
- It cites retrieval/reasoning and tooling foundations: IRST with chain-of-thought (Trivedi et al., 2023, 61st ACL pages 10014–10037), ReAct (Yao et al., 2023, ICLR), BM25 relevance framework (Robertson and Zaragoza, 2009, Foundations and Trends in Information Retrieval 3(4):333–389), Generative agents (Park et al., 2023, 36th UIST), GUI-Lens (Fu et al., 2026, arXiv:2608.03270), LLM-as-Code (Qi et al., 2026, arXiv:2606.15874), semantic file system for AIOS (Shi et al., 2025, 13th ICLR), MemoryBank (Zhong et al., 2024, AAAI), Memory survey (Du, 2026, arXiv:2603.07670), and LangMem open-source software (LangChain Team, 2025, https://github.com/langchain-ai/langmem).

## 8. [[wiki/08-implementation-details|Implementation Details]]

**In one sentence:** SOMEM stages every memory edit through runtime validation (source immutability, paragraph structure, reference/link resolution, temporal values, allowed paths, plus reference and capacity checks for Core), rebuilds access views only from accepted edits, and evaluates with fixed model/judge/QA-turn settings per benchmark.

## Key points
- Every edit is staged and installed only after runtime checks for Source immutability, Topic paragraph structure, resolution of source references and links, temporal values, and allowed paths; Core additionally passes reference and capacity checks.
- Accepted edits are normalized, relative links affected by moves are repaired, and Graph, Timeline, Recent, and the file inventory are rebuilt, while a rejected edit leaves the previous state unchanged.
- New interactions are archived as Source before the Writer integrates them into Topic and Core; periodic organization revisits Topic files changed since the preceding pass, with an optional final pass over the complete Topic tree.
- An optional post-write probe asks a factual question about a new interaction and triggers targeted repair when the memory cannot answer it.
- At query time the agent receives Core, Recent, the file inventory, and the question date when available, with no fixed order of operations imposed for list/read/search and link-following.
- LoCoMo primary evaluation uses GPT-6 Luna for construction and answering on 1,540 category 1–4 questions with the same GPT-4o-mini judge, and SOMEM uses agent-controlled search with at most 20 QA turns.
- BEAM-100K uses GPT-6 Luna on the same 400 questions over 20 conversations with at most 50 QA turns; A-Mem retrieves top 10 linked notes, Mem0 and LightMem retrieve top 20 memories with all-MiniLM-L6-v2 embeddings.
- LongMemEval-S evaluates all methods on the complete 500-question set with at most 50 QA turns; the primary block uses GPT-6 Luna while one additional SOMEM row uses DeepSeek V4 Flash for both stages.

## 9. [[wiki/09-annotation-labeling-prompt|Annotation Labeling Prompt (LLM-as-a-Judge on LoCoMo)]]

**In one sentence:** The chunk gives the Figure 5 LLM-as-a-Judge prompt that labels generated answers CORRECT/WRONG against a gold answer, plus Tables 9–13 and resource notes quantifying ablations, memory-access methods, BEAM pass rates, and construction/query cost.

## Key points
- The judge task supplies (1) a user-to-user question, (2) a concise gold answer, and (3) a generated answer, and asks for a CORRECT/WRONG label returned as JSON with key "label".
- Grading is explicitly generous: a long generated answer counts as CORRECT if it touches the same topic as the gold answer, e.g. gold "A shell necklace" for the Hawaii question.
- Time questions are graded generously too: relative references ("last Tuesday", "next month") or format variants ("May 7th" vs "7 May") count as CORRECT when they refer to the same date or period.
- The judge must first give a one-sentence reasoning explanation, then finish with CORRECT or WRONG, and must not include both words or it breaks the evaluation script.
- Paired ablation on all 1,540 LoCoMo questions (Table 9) shows removing Source costs −8.64 pp (28 W→R vs 161 R→W, 95% CI [−11.67, −6.11]) and removing Topic costs −2.92 pp, while removing Core, Recent, Timeline, or Graph is near zero.
- On the LoCoMo analysis subset with a shared GPT-5.6 Luna Reader (Table 10), SOMEM reaches 94.00% overall (SH 98.18, MH 77.78, OD 83.33, TR 100.00), ahead of Full Context 89.00%, E-mem† 81.00%, LightMem† 75.00%, BM25 64.00%, and Dense 52.00%.
- On BEAM-100K (Table 12) SOMEM has the highest overall pass rate at 61.50% with the highest or tied-highest rates on TR (77.50%), IF (80.00%), PF (95.00%), and SUM (60.00%); on BEAM-1M (Table 13) it reaches 69.29% pass / 63.24 nugget under GPT-4o-mini judge and 84.14% / 73.86 under GPT-6 Sol judge.
- Resource notes: full-LoCoMo SOMEM reaches 88.96% LJ accuracy at $229.73 total ($118.85 one-time construction, ~$0.07 per-question querying, 66.3% cached input tokens, $96.33 if cached input is charged at 10%), with 5.2–7.4 model calls and about 20 seconds per question in separate Reader runs.

## 10. [[wiki/10-reader-effort-score-metric|Reader Effort Score Input (K/Q) Output]]

**In one sentence:** The chunk reports per-question reader-effort scaling details (mean nugget score with mean input/output/total tokens in thousands per question), LoCoMo accuracy-versus-cost results for memory methods with GPT-6 Luna, and per-question query cost (accuracy, calls, latency) for two readers.

## Key points
- Table 15 reports BEAM-100K scaling details per reader and effort level, where Score is mean nugget score (×100) and Input/Output/Total tokens are means per question in thousands.
- On the Table 15 BEAM-100K slice, GPT-6.1 Sol xHigh reaches the highest listed score of 95.00 at 98.204 input / 0.424 output / 98.628 total K/Q, while GPT-6 Luna scores stay at 91.00–93.00 across None–xHigh effort.
- Input tokens dominate output tokens by roughly two orders of magnitude: e.g. GPT-6 Luna xHigh uses 95.935 input vs 0.470 output K/Q, and Qwen 3.8 Flash xHigh uses 84.926 input vs 0.699 output K/Q in Table 15.
- The second scaling table lists per-question scores of 56.82–70.83 with much larger Qwen 3.8 Flash input usage (157.804–207.606 K/Q) versus GLM-5.3 Flash (20.188–46.652 K/Q).
- Figure 6 compares memory methods on the full LoCoMo benchmark with GPT-6 Luna as LJ accuracy (%) versus total reference cost in dollars on a log scale, plus input/output cost contributions priced at $1/$6 per million tokens.
- Figure 6 lists total reference costs of A-Mem $35.19, Mem0 $6.75, LightMem $6.46, and SoMem $229.73.
- Table 16 reports full LoCoMo query cost for two readers: GPT-5.6 Luna at 92.34% accuracy, 5.21 calls/Q, 21.59 s latency; DeepSeek V4 Flash at 93.18% accuracy, 7.40 calls/Q, 18.79 s latency.

## The argument in five moves

1. Fixed model weights cannot retain deployment-time information (preferences, progress, environment changes), and predefined-record memories with fixed rules cannot evolve, so the paper asks whether agents can organize their own memory using ordinary linked documents.
2. SOMEM answers with editable Markdown: immutable Source archive St plus agent-maintained Topic Tt and bounded Core Ct, where each paragraph is an addressable unit with event-time and Source-reference annotations and the Writer decides what to summarize, group, and revise.
3. Every edit passes through a runtime propose-validates-install gate (source immutability, paragraph contract, resolvable refs/links, valid times, workspace paths, Core capacity) that installs atomically and rebuilds deterministic Graph, Timeline, and Recent views; at query time the Reader searches/lists/reads and follows links back to Source evidence.
4. On full LoCoMo (1,540), LongMemEval-S (500), and BEAM-100K (400) with shared GPT-6 Luna Writer/Reader and GPT-4o-mini judging, SOMEM leads overall (76.50 LongMemEval-S; 88.96 LoCoMo full; 61.50% BEAM pass rate), ablations show Source removal hurts most (−8.64 pp) and Topic matters (−2.92 pp), frozen memory reuses across Readers, and extra Reader effort generally helps with occasional saturation.
5. Reader scaling, cost accounting, related-work positioning, and stated limits close the arc: reasoning can improve quality and sometimes lower tokens, SOMEM leaves semantics to the model while code enforces consistency, and the authors limit claims to QA over histories with single runs, LLM-judge bias, non-equivalent effort labels, and construction/maintenance overhead.
