[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Implementation Details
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
---
## Validated memory updates
Free-form editing by an LLM can silently break structure that later queries rely on, for example by dropping an evidence reference or pointing a link to a missing paragraph. SOMEM therefore stages every edit and installs it only after the runtime checks Source immutability, Topic paragraph structure, the resolution of source references and links, temporal values, and allowed paths; Core additionally passes reference and capacity checks.

Accepted edits are normalized, relative links affected by moves are repaired, and Graph, Timeline, Recent, and the file inventory are rebuilt, while a rejected edit leaves the previous state unchanged. The chunk states: "These checks preserve document structure and resolvable evidence links during reorganization; factual interpretation remains the responsibility of the model."

**Covers:** Appendix A, validated memory updates
## Incremental organization
New interactions are archived as Source before the Writer integrates their information into existing Topic and Core content. Periodic organization revisits Topic files changed since the preceding pass, allowing the agent to revise grouping and document structure as related information accumulates; an optional final pass covers the complete Topic tree. Both integration and reorganization use the validation procedure above, so the runtime reconstructs access views from the accepted content. An optional post-write probe asks a factual question about a new interaction and triggers targeted repair when the memory cannot answer it.

**Covers:** Appendix A, incremental organization
## Query interface
At query time, the agent receives Core, Recent, the file inventory, and the question date when available, and can list and read files, run exact-text, BM25, or embedding search, and inspect Source records directly. No fixed order of operations is imposed, so the agent can enter through a Topic document, a Timeline date, or a search hit, and then follow links and source references as needed.

The split search interface exposes `bm25_search` and `embedding_search`, together with `list_memory_files` and `read_memory_file`; `read_memory_file` accepts line offsets and limits. A combined search interface exposes lexical and dense modes through `memory_search`. All main experiments use the split interface. The read-only shell interface supports file listing (`ls`, `find`), literal search (`rg`, `grep`), and reading (`cat`, `sed`).

**Covers:** Appendix A, query interface
## Evaluation details
LoCoMo: in Table 2, all memory methods in the primary block use GPT-6 Luna for construction and answering, and all configurations are evaluated on the 1,540 category 1–4 questions with the same GPT-4o-mini judge; SOMEM uses agent-controlled search with at most 20 QA turns. The primary SOMEM result and its component ablations use GPT-6 Luna as Reader on the same frozen memory. Additional backbone configurations use the named model for both Writer and Reader with their own construction and query settings.

BEAM-100K: the seven memory methods in Table 3 use GPT-6 Luna for construction and answering on the same 400 questions over 20 conversations. A-Mem retrieves the top 10 linked notes, and Mem0 and LightMem retrieve the top 20 memories with all-MiniLM-L6-v2 embeddings; MemoryOS, Nemori, and E-mem use their released retrieval pipelines; SOMEM uses agent-controlled search with at most 50 QA turns.

LongMemEval-S: all methods in Table 4 are evaluated on the complete 500-question set. The primary block uses GPT-6 Luna for construction and answering, while the additional SOMEM row uses DeepSeek V4 Flash for both stages; SOMEM uses agent-controlled search with at most 50 QA turns.

**Covers:** Appendix B, LoCoMo / BEAM-100K / LongMemEval-S settings
## Evaluation protocols
All primary evaluations score complete saved answers with GPT-4o-mini at temperature 0. LoCoMo uses the judging prompt in Figure 5 (Fang et al., 2026), with CORRECT/WRONG JSON labels over category 1–4 questions. Overall accuracy is micro-averaged over questions. LongMemEval-S uses question-type-specific judging prompts: multi-session and single-session-assistant questions use a generic exact-match template, while the remaining types and abstention cases use task-specific templates. The judge uses top-p = 0.95 and returns a yes/no correctness decision. BEAM uses rubric-nugget scoring for all capabilities, including event ordering. Each rubric criterion is judged against the question and complete answer. Scores are mapped to 0, 0.5, or 1 using thresholds of 0.25 and 0.75, averaged within each question, and then averaged equally over questions. Pass rates use a question-level threshold of 0.5. The judge response limit is 300 tokens. Failed requests and invalid LoCoMo labels are unresolved evaluations, not incorrect answers.

**Covers:** Appendix B, evaluation protocols
## Figure 4 example and ablation context
Figure 4 shows a memory update and evidence inspection: a venue change is recorded as a revision of the existing Topic paragraph citing both the original plan and the relocation notice in Source. The panels are: (a) Immutable Source with March 5 [p1] reading group on March 18 at Riverside Library and March 12 [p2] move to Community Center because the library is under repair; (b) Revised Topic unit reading-group event [m1] with Date: March 18, Venue: Community Center, Reason: library repairs, Evidence: [p1, p2]; (c) Evidence inspection for the question "When, where, and why?" via "Inspect [m1], then [p1, p2]" yielding "March 18, Community Center, because of library repairs."

Controlled ablation settings in Table 7: Questions are all 1,540 LoCoMo category 1–4 questions; Memory is frozen memory shared across conditions; Reader is GPT-6 Luna with no reasoning effort; query turn limit is 20; search interface is split BM25 and embedding search; variable is query-time component access; judge is GPT-4o-mini at temperature 0. The frozen memory, questions, retrieval prompt, search settings, and scoring protocol are shared across conditions.

Mean final-answer input and Reader calls in Table 8 over all 1,540 questions:

| Condition | Input (K) | Calls |
|---|---|---|
| Full | 18.57 | 4.85 |
| w/o Topic | 4.67 | 4.31 |
| w/o Core | 17.33 | 4.81 |
| w/o Source | 17.01 | 3.91 |
| w/o Recent | 8.28 | 4.77 |
| w/o Timeline | 18.00 | 4.92 |
| w/o Graph | 18.56 | 4.80 |

Input is the token count of the final answer-producing request, including instructions, tool definitions, and accumulated dialogue; K denotes 1,000 tokens. Calls is the number of Reader requests over the entire question. The chunk notes that removing Recent reduces final input length while leaving average call counts close to Full, and that the w/o Graph condition removes explicit association links and the Relations index while retaining factual content and Source references.

**Covers:** Figure 4; Tables 7–8 and surrounding ablation text
