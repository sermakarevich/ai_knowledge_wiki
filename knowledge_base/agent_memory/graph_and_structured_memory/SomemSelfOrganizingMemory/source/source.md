# Can LLM Agents Organize Their Own Memory?
Source: https://arxiv.org/abs/2611.11929
Kind: pdf
Fetched: 2026-11-29T15:33:35.731108+00:00
Tool: pdftotext
Research-Target: SoMem: can LLM agents organize their own memory, CityU HK Tencent

                                                               Can LLM Agents Organize Their Own Memory?

                                                           Zichuan Fu1 * , Junjia Qi1 * , Wenlin Zhang1 , Yimin Deng1 ,
                                                           Shirong Wang1 , Jinyang Li1 , Xian Wu2 , Xiangyu Zhao1†
                                                              1
                                                                City University of Hong Kong, 2 Tencent Jarvis Lab
                                                zc.fu@my.cityu.edu.hk, junjiaqi2-c@my.cityu.edu.hk, wl.z@my.cityu.edu.hk
                                                         shirowang6-c@cityu.edu.hk, jinyali2-c@my.cityu.edu.hk
                                                              kevinxwu@tencent.com, xianzhao@cityu.edu.hk


                                                                    Abstract                          2024; Packer et al., 2023). This allows an agent to
                                                                                                      personalize its responses, continue earlier activities,
                                                In most LLM agents, weights are fixed after
                                                                                                      and use background knowledge acquired through




arXiv:2611.11929v1 [cs.AI] 9 Nov 2026
                                                deployment, so new information must be re-
                                                tained in external memory. Existing approaches        experience (Zhong et al., 2024; Park et al., 2023).
                                                often rely on predefined records and fixed or-        As conversations extend across sessions, such con-
                                                ganizational rules, which can not readily ac-         text can include facts and events that are absent
                                                commodate evolving tasks and interactions.            from the current request but necessary for inter-
                                                This raises the question: can LLM agents or-          preting it (Maharana et al., 2024; Wu et al., 2025).
                                                ganize their own memory using ordinary doc-           This persistent context makes information from
                                                uments? We introduce self-organized memory
                                                                                                      earlier interactions available alongside the model’s
                                                (S O M EM), a framework that stores memory
                                                in linked documents. The agent decides what           pretrained knowledge.
                                                to summarize, how to group related informa-              Designing agent memory requires deciding what
                                                tion, and when to revise existing topics, and         to save, how to organize and update it, and how
                                                every summary it produces stays linked to the         to access it for a task (Du, 2026). These decisions
                                                original interactions as evidence. The runtime        are connected: the information retained during con-
                                                validates updates and automatically derives           struction determines the evidence available during
                                                temporal, relational, and recent-memory views         retrieval and reading (Wu et al., 2025). Complete
                                                from the organized content. At query time, the
                                                                                                      histories preserve detail but require the agent to
                                                agent chooses what to search and read, fol-
                                                lowing document links and inspecting origi-           locate relevant exchanges; compact records reduce
                                                nal evidence as needed. On LoCoMo, BEAM-              the amount of text to inspect but may omit quali-
                                                100K, and LongMemEval-S, S O M EM outper-             fications or context needed later (Wu et al., 2025;
                                                forms the strongest baseline by 2.66, 3.10, and       Fang et al., 2026). New interactions can also revise
                                                2.00 percentage points, respectively. The con-        an earlier fact, connect separate events, or change
                                                structed memory can be reused across mod-             the period during which a statement holds (Wu
                                                els, and additional reasoning effort can fur-
                                                                                                      et al., 2025; Li et al., 2026). A memory system
                                                ther improve answer quality. These findings
                                                demonstrate the feasibility of agents organiz-        must therefore support both concise access to accu-
                                                ing and using their own persistent memory             mulated information and recovery of the evidence
                                                through ordinary documents. Code is available         needed to interpret changes.
                                                at: https://github.com/Qi202/SoMem.                      Existing methods address these requirements
                                                                                                      through different representations and operations.
                                        1       Introduction                                          MemoryBank and Mem0 extract and update com-
                                                                                                      pact records, while Mem0 also offers an entity–
                                        During deployment, LLM agents encounter new                   relation graph (Zhong et al., 2024; Chhikara et al.,
                                        information, including user preferences, task                 2025). A-Mem generates attributed notes and
                                        progress, and changes in the environment. This                revises their associations as new memories ar-
                                        information is not incorporated into their fixed              rive; LightMem and TiMem consolidate informa-
                                        model parameters. External memory preserves in-               tion through processing stages or temporal hier-
                                        formation across interactions and supplies relevant           archies (Xu et al., 2025; Fang et al., 2026; Li
                                        records as context for later requests (Zhong et al.,          et al., 2026). Model-controlled memory operations
                                            * Equal contribution.                                     are also established in MemGPT and the vector-
                                            †
                                                Corresponding author.                                 backed semantic file interface of LSFS (Packer

                                                                                                  1
         1         Write                         LLM proposes, runtime accepts          2    Persistent memory state                                  after session t     3   Read                               agent-controlled access


                   New session xt                          archived verbatim →                            𝓜t = (𝒮t, 𝒯t, 𝒞t, 𝒢t, ℒt, ℛt)                                    Question q
                   “Let’s hold the Mar 18 meeting at the Community                                                                                                         “When and where is the meeting, and why did it move?”
                   Center instead — the library is under repair.”                               Source 𝒮t           immutable evidence, archived by program
                                                                                                                                                                           Preloaded context                 other files read on demand
                                                                                            [ρ1] Mar 5: plan the Mar 18 meeting at Riverside Library
                                                                                            [ρ2] Mar 12: move it to the Community Center (repairs)                            Core 𝒞t           Recent ℛt         Inventory (paths)
                   LLM Writer                          decides what to change
                                                                                            Writer may read and cite Source, never edit it.
                   reads the workspace, proposes Topic / Core edits:
                   create · update · merge · move · promote to Core
                                                                                                Topic 𝒯t               editable semantic memory (Markdown)                 LLM Reader                       decides what to read next

                   Staged edit                            isolated until accepted            topics/community/reading-group.md                                             y = Agent(q; 𝓜t, ℱ)


 reject → repair
                   topics/community/reading-group.md                                         The reading group meets on Mar 18 at the Community                            retrieval and answering share one trajectory
                   − Mar 18 at Riverside Library [ρ1]         ρ                              Center; the venue moved because the library is
                   + Mar 18 at Community Center [ 1,
                                                 ρ1,ρ2]      ρ ρ                             under repair. [ρ1, ρ2]                            ^m1                                  tool call       ↻ repeat retrieved evidence


                   Runtime validation                checks whether to accept                                                                                              Memory tools ℱ                   within visibility and budget
                                                                                                 Core𝒞t𝒞t
                                                                                                Core                             bounded,
                                                                                                                                   bounded,
                                                                                                                                          always
                                                                                                                                            always
                                                                                                                                                 in in
                                                                                                                                                     context
                                                                                                                                                       context             ℱ = {memory_search, bash}
                   ✓ Source unchanged            ✓ Topic paragraph contract
                                                                                            User
                                                                                             Userorganizes
                                                                                                   organizes
                                                                                                           aacommunity
                                                                                                               community
                                                                                                                       reading
                                                                                                                         readingroup.
                                                                                                                                 group.
                                                                                                                                      [ρ0]
                                                                                                                                        [ρ0]                               search content · read files · inspect Source
                   ✓ source refs resolve         ✓ valid time values
                   ✓ links hit block IDs         ✓ paths stay in workspace
                   ✓ Core refs + capacity                                                   Derived views                  rebuilt from Topic after each install           Answer     Mar 18 · Community Center
                   accept → atomic install, re-link, rebuild views                             Timeline ℒt             Recent ℛt                Graph 𝒢t                              moved because the library is under repair
                                                                                              Mar 18 → ^m1           by creation order        links, backlinks                        found via Topic ^m1, confirmed in Source [ρ2]
                   ↻ Periodic and final reorganization reuse the same
                   propose → validate → install path.


                           LLM decides (Writer, Reader)                    runtime enforces invariants                    accepted persistent memory                    immutable evidence               rebuilt access views



Figure 1: Overview of S O M EM, illustrated with a meeting-venue update. The agent revises Topic documents from
Source records, and the runtime derives access views from the revised documents. At query time, the agent searches
and reads the organized memory and its Source evidence to answer the question. The tools shown are the combined
search and read-only shell interface; the main experiments use the equivalent split interface (Appendix A).


et al., 2023; Shi et al., 2025). Building on such                                                                                        Our contributions are as follows:
model-controlled operations, we study how ed-
itable semantic organization, preserved original                                                                                 • We formulate self-organized memory as editable
evidence, and automatically derived access views                                                                                   semantic content that retains links to its support-
can maintain consistency as memory changes. The                                                                                    ing evidence. Let the model decide how that con-
agent revises the semantic content, while the run-                                                                                 tent is grouped, while the runtime maintains the
time validates evidence references and reconstructs                                                                                access structures that serve retrieval.
the access views from accepted edits. The central                                                                                • We develop a reorganization procedure that val-
question is therefore how an agent can revise its                                                                                  idates edits and reconstructs access views, cou-
memory organization while preserving evidence                                                                                      pled with sequential inspection of the evidence
and consistent access.                                                                                                             needed to answer a question.
   We propose self-organized memory (S O M EM),                                                                                  • We demonstrate the effectiveness of S O M EM
in which the model controls semantic organization                                                                                  through comparisons with baselines on LoCoMo,
and the runtime maintains evidence and access con-                                                                                 BEAM-100K, and LongMemEval-S, using a
sistency. First, the agent chooses how to group and                                                                                shared GPT-6 Luna Reader. We also show that
revise information in Topic documents, which ref-                                                                                  S O M EM works across multiple backbones and
erence immutable Source records and from which a                                                                                   that the constructed memory can be reused across
small Core is promoted for persistent context. Sec-                                                                                models.
ond, the runtime applies the same validation checks
to every revision. Once a revision is accepted, it                                                                               2        Method
rebuilds the access views from the updated content
and metadata. This allows semantic grouping to                                                                                   S O M EM lets an agent organize persistent memory
change without requiring the model to maintain                                                                                   through editable Markdown documents (Figure 1).
separate versions for each access structure. Third,                                                                              The agent uses Source records to construct and
the agent selects further searches and reads from                                                                                revise Topic documents, from which a small Core
its observations, returning to original records when                                                                             is promoted for persistent context. Deterministic
organized content is insufficient. The same agent                                                                                code derives Graph, Timeline, and Recent views
can write and read memory, and other models can                                                                                  from Topic. The agent retrieves evidence using
reuse the resulting workspace through the same                                                                                   search and document access tools. Implementation
interface.                                                                                                                       details are provided in the Appendix A.


                                                                                                                           2
2.1   Self-Organizing Memory Documents                      (a) Editable Topic document

Information about the same person, activity, or task         topics/work.md
can accumulate across many interactions, and later           # Work history
observations may change how earlier information              ## Employment
should be grouped. Predefined memory schemas                  Joined A in May.[^e1] Moved to B in August
constrain how this grouping can change (Xu et al.,            to work on [Orion](project.md#^7c91e2ab).[^e2]
                                                              ^4a8b10cd paragraph identifier
2025), while storing information as isolated records
can leave related evidence scattered across separate         [^e1]: Time: 2026-05; Sources: D1:1
items (Ji et al., 2026). We therefore let the agent          [^e2]: Time: 2026-08; Sources: D2:1

organize memory in editable, linked documents               (b) Source evidence                (c) Related Topic
whose subjects and internal structure can evolve
                                                             D1:1 | observed 2026-05-20          topics/project.md
with the content.                                            “I joined A in May.”                # Orion
   At update t, the system archives new interac-                                                 A project at B.[^e3]
                                                             D2:1 | observed 2026-08-12          ^7c91e2ab
tion records xt as Source records, preserving their          “I moved from A to B in August      [^e3]: Time: 2026-08;
original content for later reference. The agent uses         to work on Orion.”                  Sources: D2:1
Source and existing memory to update Topic and
                                                            Figure 2: An example Topic document. Each statement
Core:
                                                            is annotated with its event time and supporting Source
            St = Append(St−1 , xt ),                        records, and paragraph references link related Topic
                                                  (1)       documents across the workspace.
      (Tt , Ct ) = Organize(St , Tt−1 , Ct−1 ).

Here, St contains the archived Source records, and          its evidence annotations are represented as:
Tt is the Topic document collection. Core, denoted
by Ct ∈ Tt , is a size-bounded Markdown file                               ui = (bi , ci , Ei , Li ),
                                                                                                                         (2)
within this collection. The agent promotes long-                          Ei = {(sij , τij , Rij )}nj=1
                                                                                                     i
                                                                                                        .
term preferences, standing requirements, and fre-
quently needed background from Topic documents              Here, bi is a stable paragraph identifier, ci is the
into Core. Core is placed in the initial context            paragraph text, and Li contains the identifiers of
of every query. The agent reads relevant Source             referenced memory units. Each of the ni annota-
records and existing documents to decide what to            tions associates a statement span sij in ci with an
retain and where it belongs. It can create or re-           event time τij and supporting references Rij to
vise paragraphs and documents, adjust headings,             Source records in St . In Markdown, a footnote
split broad topics, and regroup related information.        marker follows the corresponding statement; its
Edits are staged before acceptance. The runtime             definition records the time and source links, and a
checks Source immutability, document structure,             trailing paragraph identifier makes the unit address-
and the resolution of evidence references and links,        able from other documents. Event times preserve
then installs accepted edits and rebuilds the derived       the temporal precision of the supporting Source
views; rejected edits preserve the prior memory             records: year, month, or day.
state. Periodic organization revisits changed Topic
files, while an optional final pass reorganizes the         2.2   Automatic Memory View Derivation
complete Topic collection.                                  Questions may access memory by relation, time, or
   Figure 2 illustrates this structure with two em-         recency (Wu et al., 2025), which a single topical
ployment events in a single Topic paragraph. Each           organization does not directly support. Maintain-
event has its own time annotation and Source ref-           ing a separate representation for each access pat-
erences. A link within the paragraph points to a            tern, however, requires propagating every revision
specific paragraph in the related project document.         across them and increases update overhead (Fang
The agent determines each Markdown document’s               et al., 2026). In S O M EM, the runtime derives access
topic and internal structure. Within each document,         views from the Topic documents maintained by the
it uses headings to define subtopics and groups             agent, using paragraph references, event times, and
related information into paragraphs. It also links
specific paragraphs across documents through ref-
erences. A paragraph is a memory unit; unit i and

                                                        3
the creation order of memory units:                          Content search. The agent retrieves Topic and
                                                             Source passages with BM25 (Robertson and
                Gt = Graph(Tt ),                             Zaragoza, 2009) lexical matching or dense seman-
                Lt = Timeline(Tt ),               (3)        tic search, choosing the mode for each query. Op-
               Rt = RecentK (Tt ).                           tional path and date-range filters restrict the search
                                                             to relevant documents or periods. Each result pro-
Here, Gt , Lt , and Rt denote Graph, Timeline, and           vides a passage and its location, allowing the agent
Recent, respectively. These operations construct the         to inspect the surrounding context.
views without requiring the model to write each
representation separately.                                   Document and view access. File-listing and
                                                             reading operations let the agent locate documents
Graph. Each Topic memory unit is a node iden-                and inspect their contents, including selected line
tified by bi ; a reference bj ∈ Li defines a directed        ranges. The agent can inspect Topic sections, read
edge from unit i to unit j. The system parses these          Timeline files for relevant dates, or consult Graph
references into a Relations index that records out-          links and backlinks to locate related paragraphs.
going links and backlinks for each node. The agent           Source references in Topic and Timeline allow it to
can therefore access both the memories cited by a            check statements against the original interactions.
paragraph and those that cite it. Graph thus uses the        These operations can be combined according to the
existing Topic structure without a separate relation         question, without a prescribed retrieval sequence.
extraction step.                                                Given a question q, the agent receives Core, Re-
Timeline. For each evidence annotation, the sys-             cent, and a file inventory as its initial memory con-
tem groups its statement sij into a Markdown file            text. The question date is also provided when avail-
according to the event time τij , retaining its Source       able. It uses these tools to retrieve relevant memory
references Rij . File paths preserve the original            and generate an answer supported by the evidence:
temporal precision: years, months, and days corre-                     Mt = (St , Tt , Ct , Gt , Lt , Rt ),
spond to timeline/YYYY.md, timeline/YYYY/MM.                                                                   (4)
                                                                          y = Agent(q; Mt , F).
md, and timeline/YYYY/MM/DD.md, respectively.
Each file begins with a level-one heading specify-           Here, Mt comprises the documents and views con-
ing the corresponding time, followed by individual           structed above, F denotes the available read-only
event entries. Each entry contains the event state-          access operations, and y is the generated answer.
ment, a reference to its original Topic paragraph,           The documents and views remain available for fur-
and references to the supporting Source messages.            ther inspection through the same tool interface.
Recent. The system records the creation order                3     Experiments
of each memory unit. RecentK uses this order to
select the K most recently created memory units              We compare memory methods in their full
from Topic. The resulting view retains each unit’s           configurations on LoCoMo, BEAM-100K, and
paragraph content, Topic location, and source refer-         LongMemEval-S, then examine component abla-
ences. Recent updates automatically with memory              tions, cross-model memory reuse, and Reader ef-
writes and is included in the initial context of each        fort.
query.                                                       3.1    Experimental Setup
2.3   Multi-View Memory Retrieval                            Datasets. We evaluate S O M EM on three long-
Relevant evidence depends on the question: a topic           term memory benchmarks: LoCoMo (Maharana
match may miss temporal constraints, while a com-            et al., 2024), LongMemEval-S (Wu et al., 2025),
pact fact may omit needed context (Wu et al., 2025).         and BEAM-100K (Tavakoli et al., 2025). Lo-
Such evidence is often identified only after related         CoMo tests single-hop (SH), multi-hop (MH),
memory has been read, so a single retrieval before           open-domain (OD), and temporal (TR) reasoning
answering may be insufficient. S O M EM provides             over multi-session histories; LongMemEval-S cov-
read-only operations for content search, file listing,       ers knowledge update (KU), multi-session reason-
and document reading:                                        ing (MS), single-session assistant (SSA), prefer-
                                                             ence (SSP), and user (SSU) information, and tem-
           F = {Search, List, Read}.                         poral reasoning (TR); BEAM-100K covers ten

                                                         4
Table 1: Statistics of the evaluation datasets, including       Table 2: LoCoMo LJ accuracy (%) on all 1,540 category
full evaluation sets and Reader-effort subsets. Compo-          1–4 questions.
nent ablations use the full LoCoMo set.
                                                                Method          SH       MH       OD       TR      Overall
Dataset                Task scope           Full / subset       Full Context   94.17    80.85    45.83    72.59     84.22
LoCoMo                 4 QA types             1,540 / 100       A-Mem          62.78    55.67    41.67    62.31     60.06
LongMemEval-S          6 QA types                 500 / –       Mem0           83.83    76.95    53.12    82.24     80.32
BEAM-100K              10 capabilities          400 / 200       MemoryOS       60.05    56.03    43.75    50.16     56.23
                                                                Nemori         79.79    67.73    43.75    66.36     72.53
                                                                LightMem       82.88    70.21    52.08    79.75     77.99
memory capabilities: information extraction (IE),               E-mem          92.75    85.11    58.33    78.82     86.30
                                                                S O M EM       94.53    83.33    59.38    88.16     88.96
multi-session reasoning (MR), temporal reasoning                S O M EM†      95.96    93.26    65.62    91.90     92.73
(TR), knowledge update (KU), contradiction resolu-              S O M EM‡      95.36    91.49    72.92    90.97     92.34
tion (CR), event ordering (EO), instruction follow-             S O M EM§      94.89    91.13    63.54    89.72     91.17
ing (IF), preference following (PF), summarization              Writer and Reader: † DeepSeek V4 Flash; ‡ GPT-5.6 Luna;
(SUM), and abstention (ABS). Table 1 summarizes                 §
                                                                  Gemini 3 Flash. These rows are excluded from the ranking;
the evaluation and analysis-subset sizes. The main              all other rows use GPT-6 Luna.
method comparisons use the complete evaluation
sets; component ablations use the full LoCoMo set,              directly from the complete original history, with-
and Reader-effort analyses use fixed subsets. Sub-              out truncation or retrieval tools. We additionally
sets are stratified by conversation and question type           report S O M EM with other backbones, each serving
and selected independently of model outputs and                 as both Writer and Reader; these rows are excluded
scores. Within each analysis, all conditions use the            from the ranking. Bold and underline mark the best
same subsets.                                                   and second-best distinct values among methods
                                                                with the shared Reader, including ties. The cross-
Evaluation Metrics. We use GPT-4o-mini as
                                                                model and Reader-effort analyses further use GPT-
the judge with temperature 0 to evaluate com-
                                                                5.6 Luna, Gemini 3 Flash, DeepSeek V4 Flash,
plete, unmodified answers. For LoCoMo and
                                                                Qwen 3.8 Flash, GPT-6.1 Sol, and GLM-5.3 Flash.
LongMemEval-S, the judge assesses correctness
                                                                Additional implementation details and evaluation
based on the question, reference answer, and task-
                                                                protocols are provided in Appendices A and B.
specific requirements. We report LLM-judge (LJ)
accuracy by question type and overall. Overall ac-              3.2   Main Results
curacy is the proportion of correctly answered ques-            Across the benchmarks (Tables 2–4), S O M EM
tions across the evaluation set. For BEAM-100K,                 achieves the highest overall scores among the meth-
each rubric criterion receives a score of 0, 0.5, or            ods evaluated with the shared GPT-6 Luna Reader.
1; we average criteria within each question and                 The comparisons include direct full-context answer-
then average over questions to obtain the overall               ing. In Table 2, its advantages in single-hop recall
nugget score. We also report the pass rate, counting            and temporal reasoning highlight the effectiveness
questions with a score of at least 0.5 as passes. Eval-         of locating specific facts and retaining their con-
uation protocols and configurations are provided in             text. Topic organization makes related information
Appendix B.                                                     accessible, while links to Source allow the agent to
Implementation Details. We compare S O M EM                     retrieve the precise details needed to answer these
with representative memory methods: A-Mem (Xu                   questions. Results with additional backbones also
et al., 2025), Mem0 (Chhikara et al., 2025), Memo-              demonstrate the applicability of this representation
ryOS (Kang et al., 2025), Nemori (Ma et al., 2026),             across models.
LightMem (Fang et al., 2026), and E-mem (Wang                      Table 3 shows strengths in temporal reasoning,
et al., 2026a). In the primary comparisons, GPT-                event ordering, and instruction following over long
6 Luna serves as both the memory-construction                   histories. These tasks require connecting events or
model (Writer) and the question-answering model                 requirements scattered across interactions and inter-
(Reader) for every memory method, while each                    preting them in context. Organizing related content
method retains its own memory organization and                  by topic and linking it to time-stamped original
retrieval pipeline; no Reader uses reasoning effort.            evidence supports this process: relevant statements
Full Context uses the same Reader and answers                   can be located together and checked against the


                                                            5
Table 3: BEAM-100K results (%) on 400 questions. Capability columns report mean nugget scores; the final
columns report overall nugget score and pass rate.

Method          IE     MR      TR      KU      CR       EO         IF      PF     SUM      ABS     Nugget    Pass
Full Context   82.86   50.25   41.25   50.00   25.63    36.95     56.25   84.38   49.14   32.50     50.92    55.25
A-Mem          76.82   54.30   41.25   46.25   23.44    39.78     66.88   86.25   40.11   30.00     50.51    55.75
Mem0           62.29   50.50   28.75   58.75   30.00    43.99     68.12   86.88   35.70   25.00     49.00    53.25
MemoryOS       60.94   60.49   34.38   39.38   26.88    32.93     63.75   82.08   36.24   42.50     47.96    50.75
Nemori         63.96   48.59   24.38   46.25   24.06    41.41     73.75   85.00   44.72   27.50     47.96    51.50
LightMem       62.29   52.88   31.87   42.50   30.31    29.72     61.25   77.50   18.37   28.75     43.54    47.00
E-mem          59.58   45.36   30.00   31.25   51.56    41.96     54.37   76.25   25.77   17.50     43.36    49.00
S O M EM       73.70   51.53   53.75   48.75   36.56    46.84     73.75   85.62   45.94   23.75     54.02    61.50



history in which they occurred. This provides a             ground, and that the Reader receives at the start of
coherent basis for relating distant events and re-          every query, much like a system prompt. LoCoMo
covering instructions whose meaning depends on              contains no question type dedicated to preferences
earlier exchanges.                                          or standing instructions, so removing Core leaves
   In Table 4, S O M EM is particularly effective at        overall accuracy unchanged; its role is to carry per-
recalling specific information from both user and           sistent constraints rather than to supply factual evi-
assistant interactions. Preserving both sides of the        dence. Removing Recent lowers single-hop accu-
original dialogue keeps details omitted from topic          racy from 94.53 to 92.51 while raising temporal
summaries available for later inspection and helps          accuracy from 88.16 to 89.10. Recent preloads en-
answer questions that require precise historical con-       tries selected by memory creation order, provid-
tent. The observed strengths highlight the value            ing readily available factual cues for direct recall.
of retaining detailed evidence alongside organized          Removing this preload substantially shortens the
summaries for long-term conversational recall.              input to the final answer-producing call while leav-
                                                            ing the average call count similar (Table 8). The
3.3   Ablation Study                                        Reader can therefore continue to inspect Topic and
Table 5 compares Full with component removals               Source with a more compact input, consistent with
on all LoCoMo evaluation questions. We freeze               the different evidence-selection demands of tempo-
memory and fix the Reader (GPT-6 Luna without               ral questions. Removing Timeline or Graph each
reasoning effort) and query settings, changing only         lowers temporal accuracy to 86.92, consistent with
query-time access; w/o Topic restricts the Reader           time-ordered entries and cross-document links both
to Source records. Additional settings, context mea-        helping to relate events. Together, these results indi-
surements, and paired results are provided in Ap-           cate that Topic and Source are the main contributors
pendix C.1.                                                 to overall accuracy. The derived views provide ac-
   Removing either Topic or Source reduces over-            cess paths for specific question types, while Core
all accuracy, with paired confidence intervals ex-          carries persistent constraints that LoCoMo rarely
cluding zero in both cases (Table 9), supporting            tests. The effects of the derived views and Core
the complementary roles of organized content and            on overall accuracy remain within sampling uncer-
original evidence. Topic groups dispersed facts into        tainty.
thematic entry points, and Source preserves the
original details and context needed to verify them.         3.4   Impact of Backbone Models
Removing Source produces the larger decline, indi-          We evaluate Writer–Reader combinations on Lo-
cating that organized content complements rather            CoMo, using GPT-5.6 Luna, Gemini 3 Flash, and
than replaces the original records.                         DeepSeek V4 Flash as Writers and these models
   The remaining components mainly shift accu-              together with Qwen 3.8 Flash as Readers. We com-
racy across question types: removing Core or any            pare memories built by different Writers with a
single derived view changes overall accuracy by             fixed Reader and different Readers on the same
at most 1.30 points, and the paired intervals in-           memory.
clude zero (Table 9). Core is a small, bounded                 As shown in Table 6, memory built by GPT-
subset of Topic that holds long-term preferences,           5.6 Luna achieves higher overall accuracy with
standing requirements, and frequently needed back-          most Readers, and its accuracy averaged across

                                                        6
                             Table 4: LongMemEval-S LJ accuracy (%) on all 500 questions.

Method                  KU            MS              SSA                SSP         SSU            TR          Overall
Full Context            92.31        51.13            96.43              53.33      90.00          42.11         65.80
A-Mem                   75.64        49.62            96.43              30.00       92.86         45.86         62.80
Mem0                    91.03        60.90            76.79              73.33       91.43         62.41         72.80
MemoryOS                73.08        36.09            87.50              66.67       72.86         30.08         53.00
Nemori                  79.49        51.88            82.14              33.33       92.86         60.15         66.40
LightMem                91.67        75.56           25.00               86.67       92.86         71.80         74.50
E-mem                   87.18        46.62            94.64              26.67       85.71         56.39         65.20
S O M EM                77.56        58.65            99.11              73.33       98.57         73.31         76.50
S O M EM†               91.03        83.46           100.00              76.67      100.00         90.23         90.20
Writer and Reader: † DeepSeek V4 Flash. This row is excluded from the ranking; all other rows use GPT-6 Luna.


Table 5: LoCoMo component ablations on all 1,540                   3.5    Scaling
questions (LJ accuracy, %). Bold marks the Full refer-
ence, not the best score.                                          We vary the Reader’s requested reasoning effort
                                                                   while reusing constructed memory and fixed ques-
Condition        SH        MH      OD        TR      Overall       tion sets within each sweep. We measure actual
Full            94.53     83.33    59.38     88.16    88.96        usage as the mean cumulative input and output to-
                                                                   kens across Reader calls per question, excluding
w/o Topic       92.51     76.95    57.29     85.67    86.04
w/o Core        93.10     86.52    58.33     89.41    88.96        memory construction and evaluation.
w/o Source      83.35     82.98    52.08     78.50    80.32           Increasing reasoning effort generally improves
w/o Recent      92.51     81.91    57.29     89.10    87.66
w/o Timeline    93.22     85.46    53.12     86.92    87.99
                                                                   answer quality, with more sustained gains on
w/o Graph       92.87     84.04    61.46     86.92    88.05        BEAM’s longer histories (Figure 3). These tasks
                                                                   require locating clues, following up on original
                                                                   records, and integrating evidence distributed across
Readers is highest for every task category. The                    the history, leaving more scope for additional rea-
usefulness of the constructed memory therefore                     soning to support evidence acquisition and synthe-
extends beyond the model that produced it: other                   sis. By allowing the Reader to continue searching
Readers can use the same documents and evidence                    and reading as needed, S O M EM provides a way
references without rebuilding memory.                              to use additional inference resources over existing
   Reader choice also changes the task profile of                  memory.
the same memory. DeepSeek V4 Flash achieves                           The gains nevertheless exhibit saturation and
higher multi-hop accuracy than GPT-5.6 Luna and                    occasional reversals. On LoCoMo, some Readers
Gemini 3 Flash across the evaluated memories,                      continue to improve at higher effort levels, whereas
whereas Qwen 3.8 Flash consistently achieves the                   others plateau or decline at the highest tested set-
highest open-domain accuracy. Multi-hop ques-                      ting. Additional computation therefore does not
tions require combining recorded facts, while open-                necessarily translate into more effective evidence
domain questions require inferences from conver-                   use: once the available information is sufficient,
sational context; these distinct requirements make                 further reasoning may offer limited benefit. The
the task breakdown more informative than a single                  appropriate budget depends on both the Reader and
overall Reader ranking. Qwen 3.8 Flash’s lower                     the task, rather than always favoring the highest
single-hop accuracy also explains why its open-                    effort level.
domain advantage does not consistently yield the                      Higher reasoning effort need not increase total
highest overall score: single-hop questions account                token usage either. On BEAM-100K, increasing
for a much larger share of LoCoMo.                                 GPT-6 Luna’s requested reasoning effort from High
   These results support choosing Writers and                      to xHigh improves answer quality while reducing
Readers separately according to task requirements.                 searches, document reads, Reader calls, and cu-
A constructed workspace can serve Readers with                     mulative token usage. This pattern is consistent
different task profiles, allowing the answering                    with more targeted query and reading decisions re-
model to change while the stored memory is reused.                 ducing repeated lookups and the repeated input of
                                                                   accumulated context across calls. Thus, stronger


                                                               7
Table 6: LoCoMo accuracy (%) for Writer–Reader combinations on all 1,540 questions. Each Writer’s frozen
memory is reused by all Readers. Bold marks the best Reader for each Writer and task, including ties.

Writer                                         Reader                                                      SH                             MH                         OD                   TR                  Overall
                                               GPT-5.6 Luna                                            95.36                              91.49                      72.92               90.97                    92.34
GPT-5.6                                        Gemini 3 Flash                                          96.67                              91.49                      67.71               91.28                    92.79
Luna                                           DeepSeek V4 Flash                                       96.79                              92.91                      69.79               90.97                    93.18
                                               Qwen 3.8 Flash                                          95.01                              93.97                      73.96               93.77                    93.25
                                               GPT-5.6 Luna                                            96.08                              91.13                      64.58               90.03                    91.95
Gemini 3                                       Gemini 3 Flash                                          94.89                              91.13                      63.54               89.72                    91.17
Flash                                          DeepSeek V4 Flash                                       96.79                              94.68                      60.42               91.90                    93.12
                                               Qwen 3.8 Flash                                          94.65                              90.07                      66.67               90.65                    91.23
                                               GPT-5.6 Luna                                            95.24                              91.49                      69.79               90.65                    92.01
DeepSeek V4                                    Gemini 3 Flash                                          96.91                              91.84                      68.75               90.34                    92.86
Flash                                          DeepSeek V4 Flash                                       95.96                              93.26                      65.62               91.90                    92.73
                                               Qwen 3.8 Flash                                          92.39                              89.01                      70.83               90.97                    90.13


                           (a) LoCoMo · 100 questions                                                                                         (b) BEAM-100K · 200 questions
                      96
                                                                                                                                                               Max                                                N
                                                                                                                                                                                XH                                 XH
                                                                                                                                                                                                   M
                                                                                                       XH                                70            H
                      95
                                                                                                                                                                     H
                                                                                                                                                               M                                              L
                                                            H       Max         M            XH
                      94                                                                                                                 65        L       L




    LJ accuracy (%)                                                                                                     Mean score (%)
                                                                L                   H                                                                                           XH
                      93
                                                       L                                NH                                               60                                          H
                                                             L       M                                                                                                   M           N
                      92                                                                                                                                       L


                                                                          L M                         XH                                 55
                      91


                      90                                                                                                                 50
                           0        20            40            60            80                       100                                    0       25       50      75      100     125       150    175   200
                                         Total Reader tokens / question (thousands)                                                                            Total Reader tokens / question (thousands)


                                                                           Qwen3.8 Flash               GLM-5.3 Flash                     GPT-6 Luna            GPT-6.1 Sol

                                                                             N: None         L: Low    M: Medium   H: High                XH: xHigh    Max: Max




Figure 3: Reader scaling on fixed LoCoMo (100 questions) and BEAM-100K (200) subsets. The x-axis is mean
cumulative Reader input and output tokens per question, including cached and repeated input. LoCoMo reports LJ
accuracy; BEAM reports mean nugget score (×100). Colors denote models and point labels denote requested effort.


reasoning may not only improve answer quality but                                                                      ciative links to notes. MemMachine (Wang et al.,
also reduce token consumption through more effi-                                                                       2026b) instead stores raw conversational episodes
cient memory access, potentially lowering usage                                                                        with limited LLM-based extraction and retrieves
costs.                                                                                                                 them together with their surrounding dialogue.
                                                                                                                       LightMem (Fang et al., 2026) separates memory-
4                 Related Work                                                                                         processing stages to reduce online cost. TiMem (Li
4.1                    Memory Representation and Organization                                                          et al., 2026) consolidates information across tempo-
                                                                                                                       ral levels, and Mnemis (Tang et al., 2026) combines
Long-term memory systems differ in what they
                                                                                                                       similarity retrieval with top-down selection over hi-
store from an interaction and how they connect it
                                                                                                                       erarchical graphs. Zep (Rasmussen et al., 2025)
to earlier information. MemoryBank (Zhong et al.,
                                                                                                                       maintains a temporal knowledge graph. Memo-
2024) and Mem0 (Chhikara et al., 2025) retain
                                                                                                                       ryOS (Kang et al., 2025) moves memory through
compact records, and LangMem (LangChain Team,
                                                                                                                       short-, mid-, and long-term tiers, and MemOS (Li
2025) provides tools with which an agent adds,
                                                                                                                       et al., 2025) manages memory as an operating-
updates, deletes, and searches memories, comple-
                                                                                                                       system resource. Infini Memory (Ji et al., 2026)
mented by background extraction and consolida-
                                                                                                                       maintains topic documents through buffered writ-
tion. Nemori (Ma et al., 2026) decides what to re-
                                                                                                                       ing and consolidation; ByteRover (Nguyen et al.,
tain by how poorly an experience is predicted, and
                                                                                                                       2026) uses an LLM-curated context tree with ex-
A-Mem (Xu et al., 2025) adds attributes and asso-


                                                                                                                   8
plicit relations and provenance. S O M EM focuses           resulting memory can be reused by different Read-
on the consistency of revision: the model edits se-         ers and supports further improvements through ad-
mantic content, original interactions remain acces-         ditional reasoning effort, with lower token con-
sible, and the runtime reconstructs access views            sumption in some settings. These findings show
after accepting a semantic edit.                            that LLM agents can both read external memory
                                                            and shape how it is organized and evolves, pro-
4.2    Retrieval and Agent-Controlled Access                viding a reusable knowledge base for subsequent
Lexical and embedding retrieval select evidence             tasks.
according to its similarity to a query. Iterative ap-
proaches interleave retrieval with reasoning: IR-           6   Limitations
CoT (Trivedi et al., 2023) retrieves with each rea-         Full-dataset comparisons on three benchmarks and
soning step, ReAct (Yao et al., 2023) alternates rea-       component ablations on LoCoMo primarily evalu-
soning traces with tool actions, and Self-RAG (Asai         ate memory-based question answering over con-
et al., 2024) decides when to retrieve and critiques        versation histories; they do not fully cover sus-
the retrieved passages. Progressive observation also        tained personalization or task execution during
appears beyond text: GUI-Lens (Fu et al., 2026)             long-term interaction. Reasoning-effort analyses
lets a general-purpose VLM choose the region and            use fixed subsets, and their trends warrant valida-
scale of each successive view for GUI grounding.            tion on larger question sets and across repeated
For agent memory, E-mem (Wang et al., 2026a)                runs. Evaluation relies on LLM judges without sys-
reconstructs evidence within selected episodic con-         tematic human calibration and may be affected by
texts before answering, and MIRIX (Wang and                 judge biases.
Chen, 2025) assigns six memory types to dedicated              Component ablations restrict access to frozen
manager agents coordinated by a meta manager.               memories rather than testing how memory would
MemGPT (Packer et al., 2023) exposes memory op-             be reconstructed or reorganized after removing a
erations to the LLM, LSFS (Shi et al., 2025) studies        component; each condition is a single run, and
model-operated file access, and DeltaMem (Zhang             the overall effects of Core and individual derived
et al., 2026) trains a single agent with reinforce-         views on LoCoMo fall within sampling uncertainty.
ment learning to manage persona memory end to               Reasoning-effort settings also differ in implementa-
end. These methods establish that memory use can            tion across models and providers, so their labels do
include further operations after the first retrieval        not represent equivalent compute budgets; cross-
result. LLM-as-Code (Qi et al., 2026) argues that           model comparisons reflect performance under the
deterministic control flow belongs in program code,         respective configurations.
with the LLM invoked only for reasoning or gener-              Memory construction, maintenance, and multi-
ation; S O M EM applies a similar division to mem-          round reading incur additional overhead, whose
ory, leaving semantic organization to the model             trade-off with answer quality depends on the model,
while code validates edits and derives access views.        task, and access strategy. The runtime checks ev-
S O M EM combines continuing access with agent-             idence references and structural consistency but
organized documents and resolvable source refer-            cannot guarantee the semantic correctness or com-
ences.                                                      pleteness of memory content. Detecting and cor-
5     Conclusion                                            recting omissions or errors during continued up-
                                                            dates therefore remains an important direction for
Through S O M EM, we demonstrate the feasibility of         further study. Practical deployment additionally re-
LLM agents organizing their own persistent mem-             quires access controls, retention policies, and iso-
ory. The agent uses ordinary Markdown documents             lated tool execution for the stored conversations.
to decide how information is summarized, grouped,
and revised, while the runtime preserves source ev-
idence and maintains consistent access structures.          References
Experiments on three memory benchmarks demon-               Akari Asai, Zeqiu Wu, Yizhong Wang, Avirup Sil, and
strate the effectiveness of this approach, and Lo-            Hannaneh Hajishirzi. 2024. Self-RAG: Learning to
CoMo component analyses clarify the roles of orig-            retrieve, generate, and critique through self-reflection.
                                                              In International Conference on Learning Representa-
inal evidence and organized Topic documents. The              tions.


                                                        9
Prateek Chhikara, Dev Khant, Saket Aryan, Taranjeet           Andy Nguyen, Danh Doan, Hoang Pham, Bao Ha,
  Singh, and Deshraj Yadav. 2025. Mem0: Building                Dat Pham, Linh Nguyen, Hieu Nguyen, Thien
  production-ready AI agents with scalable long-term            Nguyen, Cuong Do, Phat Nguyen, and Toan Nguyen.
  memory. arXiv preprint arXiv:2504.19413.                      2026. ByteRover: Agent-native memory through
                                                                LLM-curated hierarchical context. arXiv preprint
Pengfei Du. 2026. Memory for autonomous LLM                     arXiv:2604.01599.
  agents: Mechanisms, evaluation, and emerging fron-
  tiers. arXiv preprint arXiv:2603.07670.                     Charles Packer, Sarah Wooders, Kevin Lin, Vivian Fang,
                                                                Shishir G. Patil, Ion Stoica, and Joseph E. Gonzalez.
Jizhan Fang, Xinle Deng, Haoming Xu, Ziyan Jiang,               2023. MemGPT: Towards LLMs as operating sys-
   Yuqi Tang, Ziwen Xu, Shumin Deng, Yunzhi Yao,                tems. arXiv preprint arXiv:2310.08560.
   Mengru Wang, Shuofei Qiao, Huajun Chen, and
   Ningyu Zhang. 2026. LightMem: Lightweight and              Joon Sung Park, Joseph C. O’Brien, Carrie J. Cai,
   efficient memory-augmented generation. In Proceed-           Meredith Ringel Morris, Percy Liang, and Michael S.
   ings of the 14th International Conference on Learn-          Bernstein. 2023. Generative agents: Interactive simu-
   ing Representations.                                         lacra of human behavior. In Proceedings of the 36th
                                                                Annual ACM Symposium on User Interface Software
Zichuan Fu, Shirong Wang, Wenlin Zhang, Guojing                 and Technology (UIST).
  Li, Yimin Deng, Jingtong Gao, Junjia Qi, Hanyu
  Yan, Yefeng Zheng, Xiaopeng Li, Wanyu Wang, Xian            Junjia Qi, Zichuan Fu, Jingtong Gao, Wenlin Zhang,
  Wu, and Xiangyu Zhao. 2026. GUI-Lens: Enabling                Hanyu Yan, Xian Wu, and Xiangyu Zhao. 2026.
  precise GUI grounding for off-the-shelf VLMs via              LLM-as-Code: Agentic programming for agent har-
  coarse-to-fine cropping. Preprint, arXiv:2608.03270.          ness. arXiv preprint arXiv:2606.15874.
Suozhao Ji, Baodong Wu, Zehao Wang, Lei Xia, Qing-            Preston Rasmussen, Pavlo Paliychuk, Travis Beauvais,
  ping Li, Ruisong Wang, Wenbo Ding, Zhenhua                    Jack Ryan, and Daniel Chalef. 2025. Zep: A tempo-
  Zhu, Boxun Li, Guohao Dai, and Yu Wang. 2026.                 ral knowledge graph architecture for agent memory.
  Infini memory: Maintainable topic documents for               arXiv preprint arXiv:2501.13956.
  long-term LLM agent memory. arXiv preprint
  arXiv:2606.10677.                                           Stephen Robertson and Hugo Zaragoza. 2009. The
                                                                 probabilistic relevance framework: BM25 and be-
Jiazheng Kang, Mingming Ji, Zhe Zhao, and Ting Bai.             yond. Foundations and Trends in Information Re-
   2025. Memory OS of AI agent. In Proceedings of the            trieval, 3(4):333–389.
   2025 Conference on Empirical Methods in Natural
   Language Processing, pages 25961–25970.                    Zeru Shi, Kai Mei, Mingyu Jin, Yongye Su, Chaoji
                                                                Zuo, Wenyue Hua, Wujiang Xu, Yujie Ren, Zirui
LangChain Team. 2025. LangMem: Composable long-                 Liu, Mengnan Du, Dong Deng, and Yongfeng Zhang.
  term memory for LangChain agents. https://github.             2025. From commands to prompts: LLM-based se-
  com/langchain-ai/langmem. Open-source software.               mantic file system for AIOS. In Proceedings of the
                                                                13th International Conference on Learning Represen-
Kai Li, Xuanqing Yu, Ziyi Ni, Yi Zeng, Yao Xu, Zhe-             tations (ICLR).
  qing Zhang, Xin Li, Jitao Sang, Xiaogang Duan,
  Xuelei Wang, Chengbao Liu, and Jie Tan. 2026.               Zihao Tang, Xin Yu, Ziyu Xiao, Zengxuan Wen, Zelin
  TiMem: Temporal-hierarchical memory consolida-                Li, Jiaxi Zhou, Hualei Wang, Haohua Wang, Haizhen
  tion for long-horizon conversational agents. arXiv            Huang, Weiwei Deng, Feng Sun, and Qi Zhang. 2026.
  preprint arXiv:2601.02845.                                    Mnemis: Dual-route retrieval on hierarchical graphs
                                                                for long-term LLM memory. In Proceedings of the
Zhiyu Li, Chenyang Xi, Chunyu Li, Ding Chen, Boyu               64th Annual Meeting of the Association for Compu-
  Chen, Shichao Song, Simin Niu, Hanyu Wang, Jiawei             tational Linguistics (Volume 1: Long Papers), pages
  Yang, Chen Tang, et al. 2025. MemOS: A memory                 23914–23928.
  OS for AI system. arXiv preprint arXiv:2507.03724.
                                                              Mohammad Tavakoli, Alireza Salemi, Carrie Ye, Mo-
Wenquan Ma, Jiayan Nan, and WenLong Wu. 2026.                  hamed Abdalla, Hamed Zamani, and J. Ross Mitchell.
 What deserves memory: Adaptive memory distilla-               2025. Beyond a million tokens: Benchmarking
 tion for LLM agents. In Proceedings of the 64th An-           and enhancing long-term memory in LLMs. arXiv
 nual Meeting of the Association for Computational             preprint arXiv:2510.27246.
 Linguistics (Volume 1: Long Papers), pages 34789–
 34812. Association for Computational Linguistics.            Harsh Trivedi, Niranjan Balasubramanian, Tushar Khot,
                                                                and Ashish Sabharwal. 2023. Interleaving retrieval
Adyasha Maharana, Dong-Ho Lee, Sergey Tulyakov,                 with chain-of-thought reasoning for knowledge-
  Mohit Bansal, Francesco Barbieri, and Yuwei Fang.             intensive multi-step questions. In Proceedings of the
  2024. Evaluating very long-term conversational                61st Annual Meeting of the Association for Compu-
  memory of LLM agents. In Proceedings of the 62nd              tational Linguistics (Volume 1: Long Papers), pages
  Annual Meeting of the Association for Computational           10014–10037.
  Linguistics (ACL).


                                                         10
Kaixiang Wang, Yidan Lin, et al. 2026a. E-mem: Multi-
  agent based episodic context reconstruction for LLM
  agent memory. In Proceedings of the 43rd Interna-
  tional Conference on Machine Learning, volume 306
  of Proceedings of Machine Learning Research.
Shu Wang, Edwin Yu, Oscar Love, Tom Zhang, Tom
  Wong, Steve Scargall, and Charles Fan. 2026b. Mem-
  machine: A ground-truth-preserving memory sys-
  tem for personalized AI agents. arXiv preprint
  arXiv:2604.04853.
Yu Wang and Xi Chen. 2025. MIRIX: Multi-agent mem-
  ory system for LLM-based agents. arXiv preprint
  arXiv:2507.07957.
Di Wu, Hongwei Wang, Wenhao Yu, Yuwei Zhang, Kai-
  Wei Chang, and Dong Yu. 2025. LongMemEval:
  Benchmarking chat assistants on long-term inter-
  active memory. In Proceedings of the 13th Inter-
  national Conference on Learning Representations
  (ICLR).
Wujiang Xu, Zujie Liang, Kai Mei, Hang Gao, Juntao
 Tan, and Yongfeng Zhang. 2025. A-Mem: Agentic
 memory for LLM agents. In Advances in Neural
 Information Processing Systems, volume 38.
Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak
  Shafran, Karthik Narasimhan, and Yuan Cao. 2023.
  ReAct: Synergizing reasoning and acting in language
  models. In International Conference on Learning
  Representations.
Qi Zhang, Shen Huang, Chu Liu, Shouqing Yang,
  Junbo Zhao, Haobo Wang, and Pengjun Xie.
  2026. DeltaMem: Towards agentic memory man-
  agement via reinforcement learning. arXiv preprint
  arXiv:2604.01560.

Wanjun Zhong, Lianghong Guo, Qiqi Gao, He Ye, and
 Yanlin Wang. 2024. MemoryBank: Enhancing large
  language models with long-term memory. In Pro-
  ceedings of the AAAI Conference on Artificial Intelli-
  gence.




                                                           11
A   Implementation Details                                   plement the search, listing, and reading operations
                                                             described in Section 2.3. Figure 4 illustrates one
Validated memory updates. Free-form editing
                                                             update and the corresponding evidence inspection.
by an LLM can silently break the structure that
later queries rely on, for example by dropping an            B   Evaluation Details
evidence reference or pointing a link to a miss-
ing paragraph. S O M EM therefore stages every edit          LoCoMo. In Table 2, all memory methods in the
and installs it only after the runtime checks Source         primary block use GPT-6 Luna for construction
immutability, Topic paragraph structure, the res-            and answering, and all configurations are evaluated
olution of source references and links, temporal             on the 1,540 category 1–4 questions with the same
values, and allowed paths; Core additionally passes          GPT-4o-mini judge; S O M EM uses agent-controlled
reference and capacity checks. Accepted edits are            search with at most 20 QA turns. The primary
normalized, relative links affected by moves are             S O M EM result and its component ablations use
repaired, and Graph, Timeline, Recent, and the file          GPT-6 Luna as Reader on the same frozen memory.
inventory are rebuilt, while a rejected edit leaves          Additional backbone configurations use the named
the previous state unchanged. These checks pre-              model for both Writer and Reader with their own
serve document structure and resolvable evidence             construction and query settings.
links during reorganization; factual interpretation          BEAM-100K. The seven memory methods in Ta-
remains the responsibility of the model.                     ble 3 use GPT-6 Luna for construction and answer-
Incremental organization. New interactions are               ing on the same 400 questions over 20 conversa-
archived as Source before the Writer integrates              tions. A-Mem retrieves the top 10 linked notes, and
their information into existing Topic and Core               Mem0 and LightMem retrieve the top 20 memories
content. Periodic organization revisits Topic files          with all-MiniLM-L6-v2 embeddings; MemoryOS,
changed since the preceding pass, allowing the               Nemori, and E-mem use their released retrieval
agent to revise grouping and document structure              pipelines; S O M EM uses agent-controlled search
as related information accumulates; an optional              with at most 50 QA turns.
final pass covers the complete Topic tree. Both              LongMemEval-S. All methods in Table 4 are
integration and reorganization use the validation            evaluated on the complete 500-question set. The
procedure above, so the runtime reconstructs ac-             primary block uses GPT-6 Luna for construction
cess views from the accepted content. An optional            and answering, while the additional S O M EM row
post-write probe asks a factual question about a             uses DeepSeek V4 Flash for both stages; S O M EM
new interaction and triggers targeted repair when            uses agent-controlled search with at most 50 QA
the memory cannot answer it.                                 turns.
Query interface. At query time, the agent                    Evaluation protocols. All primary evaluations
receives Core, Recent, the file inventory, and the           score complete saved answers with GPT-4o-mini at
question date when available, and can list and read          temperature 0. LoCoMo uses the judging prompt
files, run exact-text, BM25, or embedding search,            in Figure 5 (Fang et al., 2026), with COR-
and inspect Source records directly. No fixed order          RECT/WRONG JSON labels over category 1–4
of operations is imposed, so the agent can enter             questions. Overall accuracy is micro-averaged over
through a Topic document, a Timeline date, or                questions. LongMemEval-S uses question-type-
a search hit, and then follow links and source               specific judging prompts: multi-session and single-
references as needed. The split search interface ex-         session-assistant questions use a generic exact-
poses bm25_search and embedding_search,                      match template, while the remaining types and
together     with      list_memory_files         and         abstention cases use task-specific templates. The
read_memory_file; the latter accepts line                    judge uses top-p = 0.95 and returns a yes/no cor-
offsets and limits. A combined search inter-                 rectness decision. BEAM uses rubric-nugget scor-
face exposes lexical and dense modes through                 ing for all capabilities, including event ordering.
memory_search. All main experiments use the                  Each rubric criterion is judged against the ques-
split interface. The read-only shell interface               tion and complete answer. Scores are mapped to
supports file listing (ls, find), literal search (rg,        0, 0.5, or 1 using thresholds of 0.25 and 0.75, av-
grep), and reading (cat, sed). These interfaces im-          eraged within each question, and then averaged

                                                        12
    (a) Immutable Source                   (b) Revised Topic unit                       (c) Evidence inspection
    March 5 [p1 ]                          Reading-group event [m1 ]                    Question
    Reading group on March 18              Date: March 18                               When, where, and why?
    at Riverside Library.                  Venue: Community Center
    March 12 [p2 ]                         Reason: library repairs
    Move to Community Center               Evidence: [p1 , p2 ]
    because the library is under re-       Core retains concise group con-              Inspect [m1 ], then [p1 , p2 ]
    pair.                                  text.                                        March 18, Community Center,
    March 18 remains unchanged.                                                         because of library repairs.




Figure 4: An example of a memory update and evidence inspection. A venue change is recorded as a revision of the
existing Topic paragraph that cites both the original plan and the relocation notice in Source.


Table 7: Controlled settings for the LoCoMo compo-                Table 8: Mean final-answer input and Reader calls for
nent ablations. The frozen memory, questions, retrieval           the LoCoMo component ablations on all 1,540 ques-
prompt, search settings, and scoring protocol are shared          tions.
across conditions.
                                                                  Condition                     Input (K)                  Calls
Setting                Value                                      Full                              18.57                   4.85
Questions              All 1,540 LoCoMo category 1–4 ques-        w/o Topic                          4.67                   4.31
                       tions                                      w/o Core                          17.33                   4.81
Memory                 Frozen memory shared across condi-         w/o Source                        17.01                   3.91
                       tions                                      w/o Recent                         8.28                   4.77
Reader                 GPT-6 Luna, no reasoning effort            w/o Timeline                      18.00                   4.92
Query turn limit       20                                         w/o Graph                         18.56                   4.80
Search interface       Split BM25 and embedding search            Input is the token count of the final answer-producing request,
Variable               Query-time component access                including instructions, tool definitions, and accumulated dia-
Judge                  GPT-4o-mini, temperature 0                 logue; K denotes 1,000 tokens. Calls is the number of Reader
                                                                  requests over the entire question. Input measures final-request
                                                                  length, not cumulative usage.
equally over questions. Pass rates use a question-
level threshold of 0.5. The judge response limit is
                                                                  number of Reader calls per question. Removing
300 tokens. Failed requests and invalid LoCoMo
                                                                  Recent reduces final input length while leaving
labels are unresolved evaluations, not incorrect an-
                                                                  average call counts close to Full, supporting the
swers.
                                                                  compact-input interpretation in the main text.
C      Supplementary Results                                      Paired question-level changes. Table 9 com-
C.1       LoCoMo Component Ablation Details                       pares each condition with its matched Full con-
                                                                  trol using the original saved answers and scores on
Table 5 reports all four question categories for
                                                                  identical questions. The paired counts distinguish
the component ablations on the complete 1,540-
                                                                  net changes from opposing question-level changes:
question LoCoMo evaluation set. The Full config-
                                                                  equal overall accuracy can conceal different sets
uration uses the same answers and scores as the
                                                                  of correct answers. We compute paired percentile
primary S O M EM row in Table 2. The w/o Graph
                                                                  bootstrap intervals by resampling conversations to
condition removes explicit association links and
                                                                  preserve dependence among questions from the
the Relations index while retaining factual content
                                                                  same history. These intervals quantify sampling
and Source references.
                                                                  uncertainty conditional on the saved runs.
Controlled settings. Table 7 records the frozen
                                                                  C.2    Memory Access Comparison
memory source and query settings. All conditions
reuse the same memory without reconstruction and                  Settings and paired outcomes. This comparison
change only query-time component access.                          uses 100 questions stratified over ten LoCoMo con-
                                                                  versations and four question types, with a shared
Context and access. Table 8 reports the input                     GPT-5.6 Luna Reader. Full Context supplies the
to the final answer-producing request and the total               original conversation; BM25 and Dense retrieve

                                                             13
  LoCoMo Answer Judging

  Your task is to label an answer to a question as ‘CORRECT’ or ‘WRONG’. You will be given the following data:
     (1) a question (posed by one user to another user),
     (2) a ‘gold’ (ground truth) answer,
     (3) a generated answer
  which you will score as CORRECT/WRONG.
  The point of the question is to ask about something one user should know about the other user based on their prior
  conversations. The gold answer will usually be a concise and short answer that includes the referenced topic, for example:
     Question: Do you remember what I got the last time I went to Hawaii?
     Gold answer: A shell necklace
  The generated answer might be much longer, but you should be generous with your grading - as long as it touches on the
  same topic as the gold answer, it should be counted as CORRECT.
  For time related questions, the gold answer will be a specific date, month, year, etc. The generated answer might be much
  longer or use relative time references (like “last Tuesday” or “next month”), but you should be generous with your grading -
  as long as it refers to the same date or time period as the gold answer, it should be counted as CORRECT. Even if the
  format differs (e.g., “May 7th” vs “7 May”), consider it CORRECT if it’s the same date.
  Now it’s time for the real question:
  Question: {question}
  Gold answer: {gold_answer}
  Generated answer: {generated_answer}
  First, provide a short (one sentence) explanation of your reasoning, then finish with CORRECT or WRONG. Do NOT
  include both CORRECT and WRONG in your response, or it will break the evaluation script.
  Just return the label CORRECT or WRONG in a json format with the key as “label”.


Figure 5: Prompt used for LLM-as-a-Judge evaluation on LoCoMo. The placeholders are filled with the question,
the gold answer, and the generated answer of each evaluated item.


Table 9: Paired accuracy changes relative to Full on all               Table 10: Comparison of memory access methods on
1,540 LoCoMo questions. Positive differences favor the                 LoCoMo with a shared GPT-5.6 Luna Reader. We report
ablated condition.                                                     LJ accuracy (%) on the analysis subset. † denotes our
                                                                       local adaptation, and the best results are highlighted in
Condition       ∆ (pp) W→R R→W                  95% CI (pp)            bold.
w/o Topic       −2.92         65      110 [−4.96, −0.88]
w/o Core        +0.00         52       52 [−1.16, +1.09]               Method           SH     MH         OD        TR      Overall
w/o Source      −8.64         28      161 [−11.67, −6.11]              Full Context    90.91   83.33     83.33      90.48    89.00
w/o Recent      −1.30         44       64 [−2.98, +0.30]               BM25            76.36   50.00     16.67      57.14    64.00
w/o Timeline    −0.97         48       63 [−2.54, +0.52]               Dense           54.55   33.33     50.00      61.90    52.00
w/o Graph       −0.91         50       64 [−2.65, +0.85]
                                                                       E-mem†          85.45   72.22     50.00      85.71    81.00
W→R and R→W count wrong-to-right and right-to-wrong                    LightMem†       80.00   61.11     50.00      80.95    75.00
changes. Intervals use 10,000 paired percentile bootstrap sam-
ples (seed 20261031), resampling the ten conversations. They           S O M EM        98.18   77.78     83.33     100.00    94.00
describe sampling uncertainty for the saved runs, not repeated-
run variability; no multiple-comparison correction is applied.
                                                                       C.3    Additional BEAM Results
Source evidence once; E-mem reconstructs routed                        Pass rates by capability. Table 12 complements
episodic evidence; and LightMem retrieves ex-                          the nugget scores in Table 3 with per-capability
tracted facts. The masking conditions restrict ac-                     pass rates for all methods; S O M EM has the highest
cess to the same frozen S O M EM memory. Table 10                      overall pass rate and the highest or tied-highest pass
compares answer accuracy, and Table 11 reports                         rate on temporal reasoning, instruction following,
paired outcomes on identical questions. The paired                     preference following, and summarization.
results show that organized, iterative access recov-                   Table 13: Results of S O M EM on BEAM-1M with GPT-
ers answers missed by one-shot lexical and dense                       6.1 Sol as the Reader under two judge models. We report
retrieval. Removing Source also loses answers that                     pass rate and mean nugget score (%).
organized summaries alone do not recover, sup-
porting the use of original records alongside Topic                                   Judge            Pass      Nugget
documents.                                                                            GPT-4o-mini      69.29     63.24
                                                                                      GPT-6 Sol        84.14     73.86



                                                                  14
Table 11: Question-level paired comparison on the LoCoMo analysis subset between S O M EM and each access
method (top) or masking condition (bottom). We report the number of questions in each outcome and the comparator-
minus-S O M EM accuracy difference in percentage points with its 95% bootstrap confidence interval.

Comparator             Both correct        Only comparator     Only S O M EM        Both wrong      Difference         95% CI
Full Context                     88                     1                   6                  5            −5         [−10, 0]
BM25                             64                     0                  30                  6           −30      [−40, −20]
Dense                            52                     0                  42                  6           −42      [−54, −32]
E-mem (adapted)                  81                     0                  13                  6           −13       [−19, −8]
LightMem (adapted)               74                     1                  20                  5           −19       [−31, −9]
w/o Core                         92                     1                   2                  5            −1         [−4, 2]
w/o Source                       80                     2                  14                  4           −12       [−18, −5]

                       Table 12: Pass rate (%) on BEAM-100K across memory capabilities.

Method          IE       MR           TR        KU      CR          EO         IF       PF         SUM      ABS        Overall
Full Context   87.50     52.50    62.50        50.00   20.00       37.50    65.00      92.50       52.50    32.50       55.25
A-Mem          85.00     62.50    65.00        52.50   12.50       42.50    72.50      95.00       40.00    30.00       55.75
Mem0           72.50     55.00    47.50        62.50   22.50       50.00    75.00      95.00       27.50    25.00       53.25
MemoryOS       65.00     65.00    50.00        42.50   17.50       30.00    72.50      90.00       32.50    42.50       50.75
Nemori         67.50     57.50    37.50        47.50   15.00       45.00    80.00      92.50       45.00    27.50       51.50
LightMem       65.00     57.50    47.50        45.00   27.50       25.00    72.50      85.00       15.00    30.00       47.00
E-mem          60.00     50.00    42.50        32.50   67.50       52.50    62.50      90.00       15.00    17.50       49.00
S O M EM       80.00     57.50    77.50        52.50   40.00       47.50    80.00      95.00       60.00    25.00       61.50



Longer histories on BEAM-1M. On BEAM-                             D.2    Construction and Query Resources
1M, whose histories are roughly ten times longer                  The following resource measurements supplement
than BEAM-100K, S O M EM with GPT-6.1 Sol                         the Reader-only scaling analysis. Construction is
reaches a 69.29% pass rate under the GPT-4o-mini                  counted once, whereas query resources accumulate
judge and 84.14% under the GPT-6 Sol judge (Ta-                   over answered questions.
ble 13). This experiment supplements the main
benchmark with longer histories. Its Reader config-               Cost is concentrated in reusable input context.
uration differs from the primary BEAM-100K com-                   On the full LoCoMo benchmark, S O M EM reaches
parison, so it documents performance at this scale                88.96% LJ accuracy at a total reference cost of
rather than isolating the effect of history length.               $229.73, compared with $6.75 for Mem0 (80.32%),
                                                                  $6.46 for LightMem (77.99%), and $35.19 for A-
D     Scaling and Resource Usage                                  Mem (60.06%) (Figure 6). Of this cost, $118.85
                                                                  is one-time construction, and querying costs about
D.1    Reader Scaling Details
                                                                  $0.07 per question. Input context dominates the
Tables 14 and 15 give the numerical values plot-                  usage, and 66.3% of input tokens are cache hits
ted in Figure 3, on the same 100 LoCoMo and                       across the recorded calls; charging cached input at
200 BEAM-100K questions. Input and output are                     10% of the input price lowers the total to $96.33.
summed over the Reader calls contributing to each                 The cross-model reuse experiment in Section 3.4
adopted answer and then averaged over questions.                  shows how a construction cost can be shared across
Input includes cached, cache-creation, and repeated               subsequent queries and Readers. In separate Reader
context; reported reasoning tokens are included in                runs, querying averages 5.2–7.4 model calls and
output once. Construction, judging, abandoned at-                 about 20 seconds per question (Table 16).
tempts, and separate auxiliary session requests are
excluded. These are token-usage measurements,
not monetary charges or the length of the final
prompt.
   Within each sweep, memory and questions are
reused. Effort labels denote the requested reasoning
settings.


                                                             15
Table 14: LoCoMo scaling details corresponding to Figure 3. Score is LJ accuracy (×100). Input, output, and total
tokens are means per question in thousands.

Reader                                 Effort             Score         Input (K/Q)                  Output (K/Q)               Total (K/Q)
GPT-6 Luna                             None                93.00               76.609                         0.210                 76.819
GPT-6 Luna                             Low                 91.00               64.998                         0.184                 65.182
GPT-6 Luna                             Medium              91.00               68.924                         0.195                 69.118
GPT-6 Luna                             High                93.00               79.253                         0.247                 79.500
GPT-6 Luna                             xHigh               91.00               95.935                         0.470                 96.405
GPT-6.1 Sol                            Low                 93.00               55.897                         0.155                 56.052
GPT-6.1 Sol                            Medium              92.00               62.888                         0.170                 63.058
GPT-6.1 Sol                            High                93.00               75.701                         0.217                 75.918
GPT-6.1 Sol                            xHigh               95.00               98.204                         0.424                 98.628
Qwen 3.8 Flash                         Low                 92.00               54.760                         0.384                 55.144
Qwen 3.8 Flash                         Medium              94.00               71.242                         0.539                 71.781
Qwen 3.8 Flash                         xHigh               94.00               84.926                         0.699                 85.626
GLM-5.3 Flash                          Low                 93.00               48.503                         0.236                 48.739
GLM-5.3 Flash                          High                94.00               50.010                         0.303                 50.313
GLM-5.3 Flash                          Max                 94.00               60.480                         0.623                 61.103

Table 15: BEAM-100K scaling details corresponding to Figure 3. Score is mean nugget score (×100). Input, output,
and total tokens are means per question in thousands.

Reader                                 Effort             Score         Input (K/Q)                  Output (K/Q)               Total (K/Q)
GPT-6 Luna                             None                57.85              115.989                         0.557                116.547
GPT-6 Luna                             Low                 56.82               47.621                         0.468                 48.089
GPT-6 Luna                             Medium              57.60               75.804                         1.015                 76.820
GPT-6 Luna                             High                59.07              110.884                         1.675                112.558
GPT-6 Luna                             xHigh               61.79              102.774                         1.637                104.411
GPT-6.1 Sol                            Low                 63.98               38.223                         0.490                 38.713
GPT-6.1 Sol                            Medium              66.35               44.427                         0.572                 45.000
GPT-6.1 Sol                            High                67.25               63.551                         0.818                 64.369
GPT-6.1 Sol                            xHigh               70.42              101.481                         1.849                103.330
Qwen 3.8 Flash                         None                70.83              202.039                         2.307                204.346
Qwen 3.8 Flash                         Low                 66.68              194.662                         2.845                197.507
Qwen 3.8 Flash                         Medium              69.60              157.804                         2.429                160.233
Qwen 3.8 Flash                         xHigh               70.35              207.606                         2.684                210.290
GLM-5.3 Flash                          Low                 63.93               20.188                         0.527                 20.715
GLM-5.3 Flash                          High                68.82               25.975                         0.791                 26.766
GLM-5.3 Flash                          Max                 70.43               46.652                         1.999                 48.651


                        (a) Effectiveness and cost                                  (b) Input / output cost
                                                     SoMem                                                        Input          Output
                   90                                                       A-Mem           $35.19

                              Mem0


 LJ accuracy (%)
                   80                                                       Mem0        $6.75

                             LightMem
                   70                                                  LightMem         $6.46

                                                A-Mem
                   60                                                       SoMem                                                $229.73


                         5     10              50 100            300                0           50     100      150     200      250
                             Total reference cost ($, log scale)                                     Total reference cost ($)

Figure 6: Accuracy and cost of memory methods on the full LoCoMo benchmark with GPT-6 Luna. (a) LJ accuracy
versus total cost on a logarithmic axis. (b) Cost contributions of input and output tokens, priced at $1/$6 per million.


                                                                       16
Table 16: Query cost of two Readers on the full Lo-
CoMo benchmark: LJ accuracy, model calls per ques-
tion (Calls/Q), and mean end-to-end latency per ques-
tion.

Reader              Acc. (%)    Calls/Q   Latency (s)
GPT-5.6 Luna           92.34       5.21        21.59
DeepSeek V4 Flash      93.18       7.40        18.79




                                                        17

