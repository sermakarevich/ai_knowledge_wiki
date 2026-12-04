# Rethinking Schema Linking: A Context-Aware Bidirectional Retrieval Approach for Text-to-SQL
Source: https://arxiv.org/abs/2510.14296
Kind: pdf
Fetched: 2026-10-17T08:27:30.185826+00:00
Tool: pdftotext
Research-Target: /Users/sergii/.ai/knowledge/research_topics/rag_and_retrieval/research/2026-10-17
Topic: rag_and_retrieval

                                             Rethinking Schema Linking: A Context-Aware Bidirectional Retrieval
                                                                Approach for Text-to-SQL

                                                 Md Mahadi Hasan Nahid♣ * Davood Rafiei♣ Weiwei Zhang♢ Yong Zhang♢
                                                                      ♣
                                                                        University of Alberta, Canada
                                                              ♢
                                                                Huawei Technologies Canada Co., Ltd., Canada
                                             ♣
                                               {mnahid, drafiei}@ualberta.ca ♢ {weiwei.zhang2, yong.zhang3}@huawei.com



                                                                Abstract                                   to the NL2SQL pipeline but is often treated as a
                                                                                                           secondary concern.
                                             Schema linking—the process of aligning nat-




arXiv:2510.14296v2 [cs.CL] 26 Jan 2026
                                                                                                              Using the full schema during SQL generation
                                             ural language questions with database schema
                                                                                                           introduces irrelevant context, increases token over-
                                             elements—is a critical yet underexplored com-
                                             ponent of Text-to-SQL systems. While recent
                                                                                                           head, and often leads to hallucinations—factors
                                             methods have focused primarily on improving                   that collectively reduce execution accuracy and es-
                                             SQL generation, they often neglect the retrieval              tablish a practical lower bound on performance (see
                                             of relevant schema elements, which can lead                   Figure 1) (Liu et al., 2024b; Laban et al., 2024). In
                                             to hallucinations and execution failures. In                  contrast, using a perfect schema—one that includes
                                             this work, we propose a context-aware bidirec-                only the necessary tables and columns—yields sig-
                                             tional schema retrieval framework that treats                 nificantly higher accuracy and serves as an upper
                                             schema linking as a standalone problem. Our
                                                                                                           bound. While some existing approaches attempt
                                             approach combines two complementary strate-
                                             gies: table-first retrieval followed by column                to close this gap through query refinement or post-
                                             selection, and column-first retrieval followed                generation filtering, few tackle schema linking di-
                                             by table selection. It is further augmented with              rectly or strive for high-recall retrieval that is both
                                             techniques such as question decomposition,                    accurate and efficient (Pourreza and Rafiei, 2024a;
                                             keyword extraction, and keyphrase extraction.                 Talaei et al., 2024; Lee et al., 2025). For exam-
                                             Through comprehensive evaluations on chal-                    ple, CHESS (Talaei et al., 2024) achieves strong
                                             lenging benchmarks such as BIRD and Spider,
                                                                                                           results but depends on multiple LLM calls for
                                             we demonstrate that our method significantly
                                             improves schema recall while reducing false
                                                                                                           schema retrieval, making it computationally ex-
                                             positives. Moreover, SQL generation using our                 pensive (Chung et al., 2025). The question studied
                                             retrieved schema consistently outperforms full-               in this paper is if the perfect schema can be closely
                                             schema baselines and closely approaches oracle                approximated by efficiently retrieving a relevant
                                             performance, all without requiring query refine-              subset of the schema that achieves high recall and
                                             ment. Notably, our method narrows the per-                    low false positive rate—without relying on down-
                                             formance gap between full and perfect schema                  stream SQL correction or refinement.
                                             settings by 50%. Our findings highlight schema
                                                                                                              To this end, we treat schema linking as an in-
                                             linking as a powerful lever for enhancing Text-
                                             to-SQL accuracy and efficiency.                               dependent and central problem in the NL2SQL
                                                                                                           pipeline. Our approach introduces a bidirectional
                                         1    Introduction                                                 schema retrieval framework that integrates two
                                                                                                           complementary strategies: table-first retrieval fol-
                                         Text-to-SQL (NL2SQL) systems translate natural                    lowed by column selection, and column-first re-
                                         language questions into executable SQL queries,                   trieval followed by table selection. To further en-
                                         enabling non-expert users to interact with rela-                  hance precision and recall, we incorporate aug-
                                         tional databases. Despite progress driven by large                mentation techniques such as question decomposi-
                                         language models (LLMs), a critical bottleneck re-                 tion, keyword extraction, and value identification—
                                         mains: accurately identifying which parts of the                  tools previously shown to improve SQL generation
                                         database schema are relevant to a given question.                 (Pourreza and Rafiei, 2024a; Talaei et al., 2024; Lee
                                         This step, known as schema linking, is foundational               et al., 2025). We hypothesize that these same tech-
                                            * This work was conducted during an internship at Huawei       niques can also guide LLMs toward retrieving more
                                         Technologies Canada Co., Ltd., Burnaby, Canada.                   accurate and compact schema representations.

                                                                                                       1
                Question
                                 Schema             SQL             SQL Correction /      Final SQL
                                 Linking          Generation            Fixing              Query
              Database

                                               (a) Text-to-SQL Pipeline



                            FULL
                                           Text-to-SQL Pipeline     EX Accuracy
                           Schema
                                                                                           Performance
           DB                                                                                  Gap
                           PERFECT
                                           Text-to-SQL Pipeline     EX Accuracy
                            Schema

                   (b) Text-to-SQL Performance Gap: FULL Schema vs. PERFECT Schema

Figure 1: Overview of the Text-to-SQL pipeline highlighting the performance gap between using a perfect schema
and the gold schema. The figure demonstrates how schema linking plays a crucial role in narrowing this performance
gap by retrieving a schema close to the perfect schema, which significantly improves the SQL query generation
process.


   Our extensive evaluations on state-of-the-art            schema linking, parsing, and SQL generation. For
Text-to-SQL benchmarks demonstrate that our                 example, IRNet used intermediate representations
method consistently improves schema recall while            (SemQL) to bridge NL queries and SQL forms
minimizing irrelevant context. Moreover, SQL gen-           (Liu et al., 2024c). Lei et al. (Lei et al., 2020)
eration using our retrieved schema outperforms              highlighted the crucial role of schema linking by
full-schema baselines and approaches oracle per-            providing a labeled corpus and showing that per-
formance without requiring post-hoc query refine-           formance heavily depends on accurate linking.
ment.                                                          Several works enhanced traditional pipelines
   Our contributions can be summarized as follows:          through query decomposition and reasoning (Dong
(1) We propose a novel bidirectional schema re-             et al., 2023; Pourreza and Rafiei, 2024a; Talaei
trieval framework that integrates table-first and           et al., 2024). DIN-SQL (Pourreza and Rafiei,
column-first strategies to improve schema linking           2024a) introduced self-correction and step-by-step
recall while reducing false positives. (2) We en-           reasoning with decomposed in-context learning.
hance schema linking using augmentation tech-               CHASE-SQL (Pourreza et al., 2024) further ex-
niques such as question decomposition, keyword              tended this idea by combining multi-path reason-
extraction, and condition parsing to improve con-           ing and candidate reranking. These works laid
textual grounding and retrieval precision. (3) We           the groundwork for understanding the interplay
demonstrate that treating schema linking as a stan-         between schema linking and accurate SQL genera-
dalone task leads to significant gains in SQL gen-          tion.
eration accuracy and efficiency, even in zero-shot
settings without downstream query refinement. (4)           Schema Linking in Text-to-SQL. Early models
We conduct extensive experiments on challeng-               such as RAT-SQL incorporated schema linking into
ing datasets such as BIRD, showing that our re-             the encoder using relation-aware self-attention to
trieved schema outperforms full-schema baselines            model interactions between questions and schema
and closely approximates oracle-level performance           components (Wang et al., 2020). SLSQL (Lei
with reduced computational overhead.                        et al., 2020) demonstrated that schema linking
                                                            alone, when done effectively using contextualized
2   Related Work
                                                            encoders, can yield strong results without complex
Text-to-SQL Pipelines. Earlier Text-to-SQL                  decoding pipelines. However, traditional methods
models adopted modular pipelines, separating                often relied on exact string matching, which is brit-

                                                        2
                                                                                                                                          Table First Schema Linking




                                                                                                                                Table Retrival
                                                              Question Augmentation
                                                                                                                                                 {
                                                                                                                                                          'Atom': ['atom_id', 'element'],
                                                                                                                                                          'Bond': ['bond_id'],
                                               Question                                                                                                  'Connected': ['bond_id',
                                                              subquestions = [                                                    Column                    'atom_id','atom_id2']
              Question                       Decomposition
                                                                "What elements does bond id TR001_1_8 have?",                    Selection       }
                                                                "Does the list of elements for bond id TR001_1_8
   question_id: 271                                               include chlorine?", "Does the list of elements for
                                                                  bond id TR001_1_8 include carbon?"
                                                                                                                                                                                                              Final Retrieved Schema
   question: Does bond id TR001_1_8
                                             Keywords and     ]
   have both element of chlorine and
   carbon?                                    Keyphrase
                                                              keywords = ["bondid", "TR001_1_8", "chlorine",
   difficulty: simple                          Extraction
                                                                             "carbon", "element","cl","c"]


                                                                                                                                                                                            Table Union
                                                                                                                                                                                                          {
                                                                                                                                                                                                               'Atom': ['molecule_id', 'element', 'atom_id'],
                                                                                                                                                                                                               'Bond': ['bond_id', 'molecule_id'],
                                                                                                                                                                                                               'Connected': ['bond_id', 'atom_id2', 'atom_id']
                                                                                                                                                                                                          }
                                                                                                                                                                                              Column
                               DB                              atom = [ "atom_id", "molecule_id", "element" ]                                                                               Aggregation
                                                  Schema       bond = [ "bond_id", "molecule_id", "bond_type" ]             Column Retrival
                                                 Extraction                                                                                          {
                                                               connected = [ "atom_id", "atom_id2", "bond_id" ]                                           'Atom': ['atom_id',
                         db_id: toxicology                                                                                                                    'molecule_id', 'element'],
                                                               molecule = [ "molecule_id", "label" ]
                                                                                                                                                           'Bond': ['bond_id',
                                                                                                                                                                'molecule_id']
                                                                                                                                                     }
                                                                                                                               Table Selection




                                                                                                                                         Column First Schema Linking



Figure 2: Illustration of our proposed Bidirectional Schema Linking Approach. The diagram provides a detailed
overview of how our method effectively refines schema linking by leveraging both table-first and column-first
strategies, resulting in more accurate schema retrieval and enhanced performance in Text-to-SQL tasks.


tle against paraphrasing and linguistic variation.                                                                         SQL, which critiques multiple sampled SQL out-
To address this, semantic-enhanced approaches                                                                              puts using execution feedback and metadata to se-
such as ISESL-SQL (Huang et al., 2022) construct                                                                           lect the best candidate, enabling small open-source
schema-linking graphs capturing deeper relation-                                                                           models to rival larger closed ones.
ships between question tokens and schema ele-                                                                              Augmentation and Robust Linking. Other
ments.                                                                                                                     strategies focus on context augmentation. RSL-
   The emergence of large language models                                                                                  SQL (Cao et al., 2024) improves linking robustness
(LLMs) has reignited debate on the necessity of                                                                            by combining bidirectional attention and partial
explicit schema linking. Maamari et al. (Maamari                                                                           query execution, enabling the model to validate
et al., 2024) argue that well-reasoned LLMs may                                                                            schema selections. Solid-SQL (Liu et al., 2025)
implicitly perform schema linking, especially when                                                                         employs structured similarity-based in-context re-
the full schema fits within the model’s context win-                                                                       trieval to provide stronger schema grounding dur-
dow. While promising, this often leads to increased                                                                        ing inference. TA-SQL (Qu et al., 2024) leverages
computational costs and a greater risk of including                                                                        Task Alignment to reduce hallucinations in schema
irrelevant schema elements, which in turn degrade                                                                          selection and text-to-SQL generation, encouraging
query generation accuracy (Li et al., 2024; Maa-                                                                           LLMs to draw on similar tasks and thereby improv-
mari et al., 2024; Cao et al., 2024).                                                                                      ing robustness and reliability.
   To mitigate these issues, several recent works                                                                             Despite these advancements, many of these
propose schema pruning techniques. SQL-to-                                                                                 methods either tightly couple schema linking with
Schema (Yang et al., 2024) and RSL-SQL (Cao                                                                                SQL generation or require extensive LLM calls,
et al., 2024) generates SQL over the full schema,                                                                          as in CHESS (Talaei et al., 2024), which reduces
then backtraces required tables and columns to                                                                             interpretability and scalability (Chung et al., 2025;
construct a reduced schema context. Similarly,                                                                             Dong et al., 2023).
E-SQL (Caferoğlu and Özgür Ulusoy, 2025) en-
                                                                                                                           3          Methodology
hances the original question with schema elements,
helping align user intent with the database structure.                                                                     Our approach consists of two primary stages: Ques-
Kothyari et al. (2023) introduces a retrieval-based                                                                        tion Augmentation and Bidirectional Schema Link-
method using hallucinated schema elements and                                                                              ing. A visual representation of the overview of our
candidate reranking, tightly coupled with SQL gen-                                                                         proposed schema linking approach is provided in
eration. The recent DTS-SQL (Pourreza and Rafiei,                                                                          Figure 2.
2024b) framework shows that separating schema
linking and SQL generation through a two-stage                                                                             3.1               Question Augmentation
fine-tuning process enhances the performance of                                                                            The initial stage involves enriching the natural lan-
smaller models, underscoring the critical role of                                                                          guage query through a process we refer to as Ques-
schema linking. Gorti et al. (2025) propose MSc-                                                                           tion Augmentation. In this stage, the original query

                                                                                                                       3
and hints are provided to an LLM under a set                 (2) Column Selection. Using the filtered schema
of carefully designed instructions. The model is             from the previous step, the LLM identifies relevant
tasked with extracting keys elements that are essen-         columns from the retained tables. This refinement
tial for accurate SQL generation. These elements             phase ensures that only those attributes necessary
include keywords and key phrases that help iden-             for SELECT, WHERE, and GROUP BY clauses
tify relevant tables and columns, as well as filter-         are retained. It reduces schema noise while pre-
ing cues that inform the construction of WHERE               serving recall.
clauses. The model also performs query decom-
                                                             3.2.2 Column-First Retrieval
position, breaking down complex questions into
simpler subcomponents to reduce ambiguity and                The reverse pathway begins at the attribute level
improve alignment with the database schema.                  and uses that context to derive table-level ground-
   This augmented information encapsulates the               ing:
key components required for effective schema link-           (1) Column Filtering. The LLM is prompted to
ing, and appending it to the original query allows           isolate columns from the schema that directly align
the LLM to more accurately contextualize and in-             with the key phrases and decomposed subquestions
terpret the underlying database schema.                      from the augmentation phase. This step is par-
3.2   Bidirectional Schema Linking                           ticularly effective when user queries are attribute-
                                                             centric (e.g., asking for "average enrollment" or
While schema linking is often treated as a one-shot          "admission rate").
filtering step, we introduce a bidirectional strategy
that decomposes the retrieval process into two com-          (2) Table Selection. Given the set of selected
plementary perspectives: table-first and column-             columns, the LLM determines the tables that con-
first schema linking. Natural language questions             tain these columns. This ensures the contextual
convey cues that sometimes align more clearly with           linkage between columns and their parent tables
tables (representing entities) and at other times with       is respected, even in normalized or multi-table
columns (representing attributes). This dual-path            databases.
design enables the model to identify schema ele-
                                                             3.3   Schema Merging
ments from both high-level (table) and fine-grained
(column) perspectives. Importantly, both proce-              The final stage of our framework combines the
dures are guided by the same enriched query in-              outputs from both the table-first and column-first
formation generated during the Question Augmen-              schema linking pathways. Each direction captures
tation phase. This ensures consistency between               complementary aspects of schema relevance—one
schema retrieval and subsequent SQL generation,              from a structural perspective, the other from a fine-
as the augmented elements keywords, conditions,              grained attribute perspective. To synthesize these
and subquestions can be reused throughout the                strengths, we apply a schema merging operation,
pipeline. Each pathway follows a two-stage re-               which performs a union over the tables selected in
finement process using LLM calls, which reduces              both directions and aggregates the corresponding
reliance on over-specified or hallucinated context.          relevant columns.
Below, we describe both directions in detail.                   Rather than choosing a single path or arbitrar-
                                                             ily prioritizing one over the other, this merging
3.2.1 Table-First Retrieval                                  strategy is designed to maximize recall without
This approach begins by identifying relevant ta-             compromising precision. Specifically:
bles and subsequently narrowing down to specific
columns:                                                        • Table Union: We merge the set of relevant
                                                                  tables identified by both pathways. If a table
(1) Table Filtering. The LLM receives the full                    appears in either direction, it is included in the
schema, distinct sample column values, original                   final schema, reflecting its potential utility in
query, and its augmented version. With carefully                  the SQL query.
crafted instructions, it selects the subset of tables
that are semantically aligned with the question’s               • Column Aggregation: For each selected
intent and constraints. This early pruning helps                  table, we unify the columns retrieved by
remove irrelevant relations, which can otherwise                  both the table-first and column-first direc-
confuse SQL generation models.                                    tions. This ensures no essential column is

                                                         4
      excluded while minimizing inclusion of irrel-        4.2    Evaluation Strategy
      evant fields.                                        We evaluate schema retrieval performance using
                                                           standard metrics: Recall, and False Positive Rate
   This hybrid merging yields a context-aware,             (FPR) (Maamari et al., 2024; Cao et al., 2024; Qu
task-specific schema view that is both compact             et al., 2024). To obtain the gold schema elements
and semantically rich. It strikes a balance be-            for evaluation, we utilize the sqlglot library (Mao,
tween the exhaustive coverage of full-schema ap-           2021) to extract the referenced tables and columns
proaches and the minimalism of gold or oracle              from the ground-truth SQL queries.
schemas—offering an effective middle ground that              For SQL generation, we assess performance un-
significantly improves SQL generation quality.             der three different schema settings. In the Full
   Moreover, by preserving only the schema el-             Schema setting, the model is provided with the en-
ements grounded in query semantics and vali-               tire database schema, representing a baseline with
dated through two independent reasoning paths,             no filtering. The Perfect Schema setting uses only
the merged schema enhances robustness and inter-           the gold schema elements parsed from the reference
pretability. It also leads to reduced computational        SQL, representing an oracle upper bound. Finally,
overhead during SQL generation, as the model op-           in the Retrieved Schema setting, the model gener-
erates on a tailored schema subset aligned with the        ates SQL queries based on the subset of schema
user intent.                                               elements selected by our proposed bidirectional
                                                           schema linking framework. We report SQL Execu-
4     Experimental Setup                                   tion Accuracy (EX) as the percentage of generated
                                                           SQL queries that produce results matching the ref-
4.1    Datasets and Baselines
                                                           erence answers. For both the schema linking and
Datasets. We evaluate our schema linking frame-            SQL generation tasks, we consider only a single
work on two challenging Text-to-SQL benchmarks             response for each LLM call.
with different schema complexity. BIRD (Li et al.,
2023) includes 95 real-world databases from 37 do-         4.3    Implementation Details
mains, designed to test execution correctness and          We     use   four     LLMs    for    evaluation:
implicit reasoning. In this paper, we use the devel-       GPT-4o-mini(G) (OpenAI et al., 2024),
opment set for evaluation, which comprises 1,534           DeepSeek-Chat(D) (DeepSeek-AI et al., 2025),
text-to-SQL pairs across 11 databases. Spider (Yu          Qwen-2.5-7B-Instruct(Q) (Hui et al., 2024),
et al., 2018) contains 10K questions across 200            and Gemini-2.0-Flash(M) (Team et al., 2024).
databases, emphasizing compositional generaliza-           Prompting strategies are adapted from prior
tion. The development set contains 1,034 examples          work (Talaei et al., 2024; Maamari et al., 2024).
spanning 20 complex databases across multiple do-          Schema linking and SQL generation are performed
mains.                                                     in two stages using structured instructions and
                                                           augmented query context. Further implementation
Baselines. We compare our method against a set
                                                           details and prompt templates are available in
of strong baselines that reflect the current state
                                                           Appendix C and G. The implementation of
of the art in schema-aware and LLM-based Text-
                                                           our framework is publicly available at https:
to-SQL systems. These include decomposed in-
                                                           //github.com/mahadi-nahid/BiSchemaLink.
context learning (DIN-SQL (Pourreza and Rafiei,
2024a), C3SQL (Dong et al., 2023)), robust schema          5     Results and Discussion
linking (RSL-SQL (Cao et al., 2024), TA-SQL (Qu
et al., 2024), Solid-SQL (Liu et al., 2025)), direct       In this section, we present a comprehensive evalua-
linking with question enrichment (E-SQL (Cafer-            tion of our proposed bidirectional schema linking
oğlu and Özgür Ulusoy, 2025)), and multi-agent            framework. Our experiments are designed to as-
or multi-path models such as CHESS (Talaei et al.,         sess the effectiveness of schema retrieval and its
2024), MAC-SQL (Wang et al., 2024) and MCS-                downstream impact on SQL generation.
SQL (Lee et al., 2025). Together, these baselines
represent diverse and competitive strategies for ad-       5.1    Schema Linking Performance
dressing the challenges of schema linking and SQL          Table 1 presents the schema linking performance
generation.                                                of various approaches on the BIRD development

                                                       5
 Method                                Rec. (↑) FPR (↓)             In contrast, our bidirectional schema linking
 Full Schema                            100.00     94.62         framework demonstrates that it is possible to
 DIN-SQL(Pourreza and Rafiei, 2024a)     63.58     11.11         achieve competitive recall, for instance 92.91%
 HySCSL                                  90.36     82.08         with Gemini (M) and 91.56% with DeepSeek (D)
 SCSL                                    88.77     67.23         while drastically reducing false positive rates to
 HyTCSL                                  83.00     19.84
 TCSL                                    77.44     9.79          19.04% and 25.75%, respectively. This reduction
 TA-SQL (Qu et al., 2024)                71.90     9.76          is not only statistically but also practically bene-
 RSL-SQL (Cao et al., 2024)              93.28     68.23         ficial. A lower FPR directly translates to fewer
 CHESS (Talaei et al., 2024)             97.12     30.57
                                                                 irrelevant columns and tables in the prompt, lead-
 Ours (G)                                90.60     25.29
 Ours (M)                                92.91     25.75
                                                                 ing to improved interpretability, lower token usage,
 Ours (D)                                91.56     19.04         and more accurate SQL generation.
 Ours (Q)                                85.45     33.69            We present additional results on the Spider
Table 1: Schema Linking performance on the BIRD-                 datasets and detailed error analysis in Appendix A
Dev set. We report Recall (Rec.), and False Positive             and Appendix B, further demonstrating the effec-
Rate (FPR) for various schema linking methods. Our               tiveness of our approach across diverse schema
approach achieves a strong balance between recall and            structures.
precision, significantly reducing the false positive rate.
Results for other baselines are taken from (Maamari              5.2   Impact on Text-to-SQL Performance
et al., 2024; Cao et al., 2024; Qu et al., 2024; Talaei
et al., 2024). G=GPT-4o-mini, M=Gemini-2.0-flash,                Table 2 reports zero-shot execution accuracy across
D=DeepSeek, Q=Qwen-2.5-7B-Instruct.                              different schema access settings—Full Schema,
                                                                 Perfect Schema, and our Retrieved Schema—on
                                                                 the BIRD development set, categorized by SQL
set, with a focus on two critical metrics: Recall
                                                                 hardness levels (Simple, Moderate, and Challeng-
(Rec.) and False Positive Rate (FPR). In Text-to-
                                                                 ing). Across all evaluated LLMs, our retrieved
SQL systems, achieving high recall ensures that all
                                                                 schema consistently outperforms the full schema
relevant schema elements are available for query
                                                                 baseline. For instance, with GPT-4o-mini and
generation, while a low FPR is essential to prevent
                                                                 Gemini-2.0-flash, our method achieves total ex-
spurious tokens that can mislead large language
                                                                 ecution accuracies of 51.11% and 57.86%, respec-
models (LLMs). Our proposed method consistently
                                                                 tively, effectively reducing the performance gap
achieves an optimal balance between these two ob-
                                                                 between the full schema baseline and the oracle
jectives across all LLM variants compared to Table-
                                                                 (perfect schema) by approximately 50%. No-
then-Column Schema Linking (TCSL), Single Col-
                                                                 tably, these substantial improvements of 5.41%
umn Schema Linking (SCSL), Hybrid TCSL and
                                                                 and 5.77% over the full schema are achieved with-
Hybrid SCSL (Talaei et al., 2024; Maamari et al.,
                                                                 out employing any SQL query fixing or correction
2024).
                                                                 strategies. Similarly, DeepSeek and Qwen exhibit
   A key observation from the results is the recur-              gains of 3.00% and 3.03%, respectively. These
ring trade-off in prior work between recall and FPR.             results provide strong empirical evidence that fil-
For instance, CHESS (Talaei et al., 2024) achieves               tering out irrelevant tables and columns via our
the highest recall (97.12%) but at the cost of an                bidirectional schema linking mechanism reduces
elevated false positive rate (30.57%). Moreover,                 prompt noise and enhances the model’s ability to
CHESS requires an average of 78 LLM calls and                    generate correct SQL queries.
processes approximately 339,965 tokens per re-                      In our experiments, Qwen exhibited relatively
quest on the BIRD dev set (Chung et al., 2025),                  lower performance compared to other models. As
posing significant challenges for inference effi-                a smaller model, it may have limited generalization
ciency and scalability. Similarly, RSL-SQL (Cao                  and reasoning capacity on complex benchmarks.
et al., 2024) reports strong recall (93.28%) yet suf-            Additionally, Qwen’s schema linking capabilities
fers from a high FPR (68.23%), indicating over-                  were not as strong as those of the other models,
inclusion of irrelevant schema components. Such                  further contributing to its lower results. Smaller
excessive linking inflates the prompt size, intro-               models such as Qwen-2.5-7B-Instruct tend to
duces unnecessary context, and ultimately degrades               be more sensitive to prompt design and often re-
SQL generation accuracy by increasing the likeli-                quire more careful engineering to achieve optimal
hood of query hallucinations.                                    results.

                                                             6
      LLM                    Method                  Simple      Moderate     Challenging     Total   ∆ (↑↓)
                             Full Schema              54.27        34.56         26.90        45.70     —
      GPT-4o-mini(G)         Perfect Schema           67.46        42.55         35.17        56.84   +11.14
                             Retrieved Schema         58.70        36.72         33.79        51.11   +5.41 ↑
                             Full Schema              59.03        42.67         37.93        52.09     —
      Gemini-2.0-flash(M)    Perfect Schema           68.65        49.57         45.52        60.69    +8.60
                             Retrieved Schema         63.46        44.92         43.45        57.86   +5.77 ↑
                             Full Schema              61.43        38.61         41.18        53.80     —
      DeepSeek(D)            Perfect Schema           71.46        52.59         51.03        63.82   +10.02
                             Retrieved Schema         62.35        45.17         49.41        56.80   +3.00 ↑
                             Full Schema              43.14        27.59         25.52        37.13     —
      Qwen-2.5-7B(Q)         Perfect Schema           56.86        35.78         35.17        48.44   +11.31
                             Retrieved Schema         47.35        29.96         26.90        40.16   +3.03 ↑

Table 2: Zero-shot execution accuracy on the BIRD-Dev set across different SQL hardness levels: Simple, Moderate,
and Challenging. We compare performance using the full schema, perfect (oracle) schema, and our retrieved schema.
The "∆ (↑↓)" column reports improvement in total execution accuracy over the Full Schema baseline.


Comparison with other Models. Table 3                          Method                    Model          EX (%↑)
presents a comparison of zero-shot SQL execution               GPT-4                      GPT-4            46.2
accuracy on the BIRD development set between                   C3SQL *                   GPT-3.5           50.2
our approach and several baseline methods. Our                 DIN-SQL *                  GPT-4            50.6
approach achieves performance on par with strong               DAIL-SQL *                 GPT-4            54.8
                                                               o1-mini                   o1-mini           52.4
baselines such as E-SQL and Solid-SQL. However,                o3-mini                   o3-mini           53.7
it is important to highlight a critical difference:
                                                               Solid-SQL *          GPT-4o-mini            58.9
unlike these methods, our framework does not in-               E-SQL *              GPT-4o-mini            56.6
corporate any SQL query fixing, refinement, or                 RSL-SQL                 GPT-4o              48.7
self-consistency techniques during SQL generation.             RSL-SQL                DeepSeek             42.9
In contrast, most existing methods depend on post-             MAC-SQL *            GPT-4o-mini            50.6
                                                               MCS-SQL *               GPT-4               50.7
generation correction pipelines to boost execution
                                                               TA-SQL *             GPT-4-turbo            52.4
accuracy (Talaei et al., 2024; Pourreza and Rafiei,
                                                               Ours (G)             GPT-4o-mini            51.1
2024a; Gao et al., 2024; Lee et al., 2025; Caferoğlu
                                                               Ours (M)          Gemini-2.0-flash          57.8
and Özgür Ulusoy, 2025; Wang et al., 2024).                    Ours (D)            DeepSeek-chat           56.8
                                                               Ours (Q)             Qwen-2.5-7B            40.1
Plug-in with other Models. To further assess
the utility and portability of our retrieved schema,        Table 3: Zero-shot execution accuracy on the BIRD
we conducted plug-in experiments on the BIRD                development set compared to various baselines. No-
dataset using two representative Text-to-SQL mod-           tably, some baselines employ query refinement, fixing,
els: DIN-SQL (Pourreza and Rafiei, 2024a) and               or self-consistency techniques in their zero-shot experi-
                                                            ments (*). In contrast, our approach evaluates a single
MCS-SQL (Lee et al., 2025). The results is summa-
                                                            response from the LLM without utilizing multi-response
rized in Table 4. In these experiments, we replaced         selection, self-correction, or query fixing strategies.
each model’s default schema linking component
with our retrieved schema, keeping all other compo-
                                                            ing framework, we conduct an ablation study across
nents unchanged. The results demonstrate notable
                                                            four LLMs (GPT-4o-mini, Gemini, DeepSeek, and
improvements in execution accuracy. DIN-SQL
                                                            Qwen), focusing on Schema Linking Recall (SLR)
improved from 50.6% to 55.4%, while MCS-SQL
                                                            and False Positive Rate (FPR), the two most critical
improved from 52.8% to 54.7%. These gains con-
                                                            factors for effective and efficient Text-to-SQL gen-
firm the effectiveness of our method as a drop-in
                                                            eration. As shown in Table 5, the full bidirectional
schema retrieval module, enhancing downstream
                                                            approach consistently delivers the best trade-off
performance across different architectures.
                                                            across models, achieving the highest recall (92.91%
                                                            for Gemini and 91.56% for DeepSeek), while main-
5.3   Ablation Study
                                                            taining relatively low FPRs (25.75% and 19.04%,
To better understand the contributions of individual        respectively). This demonstrates the robustness and
components within our bidirectional schema link-            generalizability of our framework across diverse

                                                        7
      Model       Acc (%)     W/ Our Schema (%)                  Method                  Tab (%↓)      Col (%↓)
      DIN-SQL       50.6               55.4                      Perfect Schema            67.60         89.39
      MCS-SQL       52.8               54.7
                                                                 Bidirectional (G)         63.45         84.29
Table 4: Plug-in results on the BIRD dataset: Execution          w/o Table First (G)       64.45         85.99
                                                                 w/o Column First (G)      65.66         86.62
accuracy with and without our retrieved schema.
                                                                 Bidirectional (M)         63.41         83.49
LLM backbones.                                                   w/o Table First (M)       64.45         85.99
                                                                 w/o Column First (M)      65.66         86.62
       Method                 Rec. (↑) FPR (↓)                   Bidirectional (D)         63.70         86.57
                                                                 w/o Table First (D)       64.34         86.99
       Bidirectional (G)       90.60      25.29                  w/o Column First (D)      65.57         88.38
       w/o Augmentation (G)    87.70      28.80
       w/o Table First (G)     88.15      23.33                  Bidirectional (Q)         60.08         81.51
       w/o Column First (G)    81.65      18.81                  w/o Table First (Q)       64.44         79.82
                                                                 w/o Column First (Q)      66.36         87.63
       Bidirectional (M)       92.91      25.75
       w/o Augmentation (M)    89.76      22.39               Table 6: Schema reduction performance for different
       w/o Table First (M)     91.13      19.94               method variants. We report the percentage of tables
       w/o Column First (M)    87.90      17.93
                                                              and columns retained after applying schema linking us-
       Bidirectional (D)       91.56      19.04               ing each approach. Lower percentages indicate greater
       w/o Augmentation (D)    88.03      20.37               reduction, contributing to more efficient and focused
       w/o Table First (D)     88.06      14.16
       w/o Column First (D)    89.49      18.49               Text-to-SQL generation.
       Bidirectional (Q)       85.45      33.69
       w/o Augmentation (Q)    83.78      31.46               ports the reduction rates for different variants of
       w/o Table First (Q)     79.54      26.38               our method, including the full bidirectional ap-
       w/o Column First (Q)    66.97      22.31               proach, table-first, and column-first approach. The
Table 5: Ablation study evaluating different schema           results demonstrate that our bidirectional schema
linking strategies in terms of Schema Linking Recall          linking strategy is effective at significantly narrow-
(SLR) and False Positive Rate (FPR). The Bidirectional        ing down the schema context by selecting only the
approach, which combines both Table-First and Column-         most relevant tables and columns. This targeted
First outputs, achieves the best overall performance.
                                                              reduction not only simplifies the reasoning space
                                                              for the language model but also improves execu-
   We observe that removing either the Table-First            tion efficiency, especially for databases with large
or Column-First module leads to noticeable recall             schemas. These findings highlight the practical ad-
degradation. For instance, with GPT-4o-mini, elim-            vantage of incorporating schema pruning into the
inating the Column-First step drops recall from               Text-to-SQL pipeline.
90.60% to 81.65% a substantial decrease of nearly                Illustrative examples are presented in Ap-
9 percentage points while slightly reducing FPR               pendix F, detailed error cases are discussed in
(from 25.29% to 18.81%). This suggests that al-               Appendix H, and a comprehensive error analysis
though a simpler schema linking module might                  is provided in Appendix B. The appendices sys-
appear more precise, it risks missing important               tematically categorize common failure modes and
schema elements, ultimately harming SQL gener-                include representative examples from our experi-
ation coverage. Conversely, removing the Table-               ments.
First step results in a smaller drop in recall (from
92.91% to 91.13% for Gemini), but again leads
                                                              5.5   Token-LLM-calls-latency Analysis
to a reduction in FPR. These findings reveal that
the Table-First and Column-First modules offer                we conducted a detailed empirical analysis com-
complementary strengths: the former enhances                  paring LLM inference costs across several com-
schema-level connectivity, while the latter fine-             petitive baselines using the BIRD dataset. Specif-
tunes column-level relevance.                                 ically, we measured the number of LLM calls, to-
                                                              tal input tokens per sample, and inference latency
5.4   Schema Reduction and Error Analysis                     using the GPT-4o-mini tokenizer for consistency.
We evaluate the effectiveness of our proposed meth-           As shown in Table 7, our method significantly re-
ods in reducing the database schema size by mea-              duces token consumption and latency compared to
suring the percentage of tables and columns re-               multi-stage methods such as CHESS, SCSL, and
tained after applying schema linking. Table 6 re-             HyTCSL, which require approximately 78 LLM

                                                          8
             Method                                 # LLM Calls       Tokens / Sample    Latency (s)
             CHESS (Talaei et al., 2024)                    78             339k             46.8
             DIN-SQL (Pourreza and Rafiei, 2024a)           1              8.7k              1.2
             SCSL (Maamari et al., 2024)                    78             339k             46.8
             HyTCSL (Maamari et al., 2024)                  78             340k             46.8
             TCSL (Maamari et al., 2024)                    2              8.7k              1.6
             RSL-SQL (Cao et al., 2024)                     2              8.7k              1.6
             TA-SQL(Qu et al., 2024)                        1              6.1k             0.75
             Ours                                           6              10.5k             2.6

            Table 7: Comparison of inference cost (# llm calls, tokens, latency) on the BIRD dataset.


calls and over 300k tokens per query, resulting in          plex query refinement strategies prevalent in recent
latency close to 47 seconds. In contrast, our frame-        work. An interesting direction for future work is to
work achieves a balanced trade-off with just 6 LLM          develop adaptive retrieval strategies that estimate
calls, 10.5k tokens per sample, and a latency of 2.6        query complexity and selectively execute only a
seconds—demonstrating a practical compromise                single retrieval path in simpler scenarios, aiming
between efficiency and performance. We believe              to reduce redundant LLM calls while maintaining
this analysis strengthens the case for the scalabil-        accuracy.
ity and deployability of our system in real-world
applications.                                               6    Conclusion

5.6   Discussion                                            We propose a novel bidirectional schema retrieval
                                                            framework that re-frames schema linking as a stan-
Our bidirectional schema linking approach effec-            dalone task within the Text-to-SQL pipeline. By
tively addresses schema selection challenges in             combining table-first and column-first retrieval
Text-to-SQL by leveraging LLMs through a struc-             strategies with augmentation techniques such as
tured combination of table-first and column-first re-       question decomposition and keyword extraction,
trieval strategies. This dual strategy refines schema       our approach significantly improves schema link-
selection, reducing irrelevant elements while pre-          ing precision and recall while reducing false posi-
serving high recall. Experiments show that it main-         tives. Experiments on the BIRD and Spider dataset
tains competitive accuracy with significantly fewer         demonstrate notable gains in SQL generation ac-
false positives, improving SQL generation by min-           curacy and computational efficiency. By treating
imizing schema-induced distractions—especially              schema linking as an independent task, our work
crucial for large-scale databases.                          provides a generalizable and reusable framework
   A major strength of our method lies in its sim-          for retrieval-based NLP applications. Future work
plicity and generalizability. Unlike methods re-            can explore adaptive retrieval strategies for further
quiring fine-tuning or costly similarity computa-           refinement.
tions (Liu et al., 2024a), our approach is fully
prompt-based and easily adaptable across LLMs.              Acknowledgements
Its multi-stage retrieval efficiently reduces schema
size and LLM calls, enhancing practical deploy-             We sincerely thank the reviewers for their thought-
ment. Notably, it may boost the performance of              ful feedback, insightful suggestions, and encour-
smaller LLMs by simplifying schema context, en-             aging remarks, which helped improve the qual-
abling accurate SQL generation even in constrained          ity of this work. This research was supported in
environments. Our results demonstrate that effec-           part by the Natural Sciences and Engineering Re-
tive schema linking is crucial for improving Text-          search Council of Canada (NSERC). Md Mahadi
to-SQL generation. By leveraging our retrieved              Hasan Nahid was supported by the Alberta Inno-
schema, we significantly enhance the LLM’s SQL              vates Graduate Student Scholarship. This work was
query generation performance—all without relying            conducted during an internship at Huawei Tech-
on multiple selection, self-consistency, or the com-        nologies Canada Co., Ltd., Burnaby, Canada.

                                                        9
Limitations                                                  References
                                                             Nikhil Abhyankar, Vivek Gupta, Dan Roth, and Chan-
Despite the effectiveness of our bidirectional                 dan K. Reddy. 2025. H-STAR: LLM-driven hybrid
schema linking approach in improving schema re-                SQL-text adaptive reasoning on tables. In Proceed-
trieval and SQL generation, certain limitations re-            ings of the 2025 Conference of the Nations of the
                                                               Americas Chapter of the Association for Computa-
main.                                                          tional Linguistics: Human Language Technologies
   First, our method relies on large language mod-             (Volume 1: Long Papers), pages 8841–8863, Al-
els (LLMs) for both schema linking and question                buquerque, New Mexico. Association for Compu-
                                                               tational Linguistics.
augmentation. While LLMs demonstrate strong
reasoning capabilities, their responses are non-             Hasan Alp Caferoğlu and Özgür Ulusoy. 2025. E-sql:
deterministic and may introduce inconsistencies                Direct schema linking via question enrichment in
in schema selection, especially for complex or am-             text-to-sql. Preprint, arXiv:2409.16751.
biguous queries.                                             Zhenbiao Cao, Yuanlei Zheng, Zhihao Fan, Xiaojin
   Second, our retrieval framework requires multi-             Zhang, and Wei Chen. 2024. Rsl-sql: Robust schema
                                                               linking in text-to-sql generation. arXiv preprint
ple LLM calls, which can increase latency and com-
                                                               arXiv:2411.00073.
putational costs compared to single-pass retrieval
methods. Although our approach significantly re-             Yeounoh Chung, Gaurav T. Kakkar, Yu Gan, Brenton
duces token usage compared to full schema set-                 Milne, and Fatma Ozcan. 2025. Is long context all
                                                               you need? leveraging llm’s extended context for
tings, further optimization is needed to minimize              nl2sql. Preprint, arXiv:2501.12372.
inference time.
   Finally, while our bidirectional schema retrieval         Yaxun dai, Haiqin Yang, Mou Hao, and Pingfu Chao.
                                                               2025. READ-SQL: Reasoning path decomposer for
improves schema linking recall while controlling               text-to-SQL.
false positives, it does not guarantee optimal selec-
tion in all cases. Certain database schemas with             DeepSeek-AI, Aixin Liu, Bei Feng, Bing Xue, Bingx-
                                                               uan Wang, Bochao Wu, Chengda Lu, Chenggang
highly similar column names across multiple tables             Zhao, Chengqi Deng, Chenyu Zhang, Chong Ruan,
may still lead to selection errors, affecting SQL              Damai Dai, Daya Guo, Dejian Yang, Deli Chen,
generation accuracy. Addressing these limitations              Dongjie Ji, Erhang Li, Fangyun Lin, Fucong Dai,
in future research could further enhance schema                and 181 others. 2025. Deepseek-v3 technical report.
                                                               Preprint, arXiv:2412.19437.
retrieval efficiency and improve LLM-driven SQL
generation in complex database environments.                 Naihao Deng, Yulong Chen, and Yue Zhang. 2022. Re-
                                                               cent advances in text-to-SQL: A survey of what we
                                                               have and what we expect. In Proceedings of the
Ethical Considerations                                         29th International Conference on Computational Lin-
                                                               guistics, pages 2166–2187, Gyeongju, Republic of
The reliance on large language models (LLMs) for               Korea. International Committee on Computational
                                                               Linguistics.
schema retrieval and SQL generation in our ap-
proach necessitates careful consideration of ethical         Xuemei Dong, Chao Zhang, Yuhang Ge, Yuren Mao,
implications. First, LLMs may inherit biases from              Yunjun Gao, lu Chen, Jinshu Lin, and Dongfang
                                                               Lou. 2023. C3: Zero-shot text-to-sql with chatgpt.
training data, potentially leading to unfair or inac-
                                                               Preprint, arXiv:2307.07306.
curate schema selection. Second, while our study
does not use sensitive data, real-world applications         Yingqi Gao, Yifu Liu, Xiaoxia Li, Xiaorong Shi, Yin
must ensure privacy and security when handling                 Zhu, Yiming Wang, Shiqi Li, Wei Li, Yuntao Hong,
                                                               Zhiling Luo, and 1 others. 2024. Xiyan-sql: A multi-
proprietary database schemas. Third, the compu-                generator ensemble framework for text-to-sql. arXiv
tational cost of multiple LLM calls contributes to             preprint arXiv:2411.08599.
energy consumption, necessitating more efficient
retrieval strategies. Finally, although we evalu-            Michael Glass, Mustafa Eyceoz, Dharmashankar Sub-
                                                               ramanian, Gaetano Rossiello, Long Vu, and Alfio
ate on public datasets, real-world deployments re-             Gliozzo. 2025. Extractive schema linking for text-to-
quire careful consideration of fairness and unin-              sql. arXiv preprint arXiv:2501.17174.
tended information exposure. Addressing these
                                                             Satya Krishna Gorti, Ilan Gofman, Zhaoyan Liu, Ji-
concerns is essential for responsible AI develop-              apeng Wu, Noël Vouitsis, Guangwei Yu, Jesse C.
ment in database-related tasks.                                Cresswell, and Rasa Hosseinzadeh. 2025. MSc-SQL:
                                                               Multi-sample critiquing small language models for


                                                        10
  text-to-SQL translation. In Proceedings of the 2025             Neural Information Processing Systems, volume 36,
  Conference of the Nations of the Americas Chap-                 pages 42330–42357. Curran Associates, Inc.
  ter of the Association for Computational Linguistics:
  Human Language Technologies (Volume 1: Long Pa-               Jinyang Li, Binyuan Hui, Ge Qu, Jiaxi Yang, Binhua Li,
  pers), pages 2145–2160, Albuquerque, New Mexico.                 Bowen Li, Bailin Wang, Bowen Qin, Ruiying Geng,
  Association for Computational Linguistics.                       Nan Huo, and 1 others. 2024. Can llm already serve
                                                                   as a database interface? a big bench for large-scale
Zijin Hong, Zheng Yuan, Qinggang Zhang, Hao Chen,                  database grounded text-to-sqls. Advances in Neural
   Junnan Dong, Feiran Huang, and Xiao Huang. 2025.                Information Processing Systems, 36.
   Next-generation database interfaces: A survey of llm-
   based text-to-sql. Preprint, arXiv:2406.08426.               Geling Liu, Yunzhi Tan, Ruichao Zhong, Yuanzhen Xie,
                                                                  Lingchen Zhao, Qian Wang, Bo Hu, and Zang Li.
Yuliang Huang, Zhiwei Yu, Zhiqiang Zhang, and Zhi                 2024a. Solid-sql: Enhanced schema-linking based
  Jin. 2022. Semantic enhanced text-to-sql parsing                in-context learning for robust text-to-sql. Preprint,
  via iteratively learning schema linking graph. In               arXiv:2412.12522.
  Proceedings of the 28th ACM SIGKDD Conference
  on Knowledge Discovery and Data Mining (KDD),                 Geling Liu, Yunzhi Tan, Ruichao Zhong, Yuanzhen Xie,
  pages 3786–3794.                                                Lingchen Zhao, Qian Wang, Bo Hu, and Zang Li.
                                                                  2025. Solid-SQL: Enhanced schema-linking based
Binyuan Hui, Jian Yang, Zeyu Cui, Jiaxi Yang, Day-                in-context learning for robust text-to-SQL. In Pro-
  iheng Liu, Lei Zhang, Tianyu Liu, Jiajun Zhang,                 ceedings of the 31st International Conference on
  Bowen Yu, Keming Lu, Kai Dang, Yang Fan,                        Computational Linguistics, pages 9793–9803, Abu
  Yichang Zhang, An Yang, Rui Men, Fei Huang,                     Dhabi, UAE. Association for Computational Linguis-
  Bo Zheng, Yibo Miao, Shanghaoran Quan, and 5 oth-               tics.
  ers. 2024. Qwen2.5-coder technical report. Preprint,
  arXiv:2409.12186.                                             Nelson F. Liu, Kevin Lin, John Hewitt, Ashwin Paran-
                                                                  jape, Michele Bevilacqua, Fabio Petroni, and Percy
Mayank Kothyari, Dhruva Dhingra, Sunita Sarawagi,                 Liang. 2024b. Lost in the middle: How language
 and Soumen Chakrabarti. 2023. CRUSH4SQL:                         models use long contexts. Transactions of the Asso-
 Collective retrieval using schema hallucination for              ciation for Computational Linguistics, 12:157–173.
 Text2SQL. In Proceedings of the 2023 Conference
 on Empirical Methods in Natural Language Process-              Xinyu Liu, Shuyu Shen, Boyan Li, Peixian Ma, Runzhi
 ing, pages 14054–14066, Singapore. Association for               Jiang, Yuxin Zhang, Ju Fan, Guoliang Li, Nan Tang,
 Computational Linguistics.                                       and Yuyu Luo. 2024c. A survey of nl2sql with large
                                                                  language models: Where are we, and where are we
Philippe Laban, Alexander Fabbri, Caiming Xiong, and              going? Preprint, arXiv:2408.05109.
  Chien-Sheng Wu. 2024. Summary of a haystack: A
  challenge to long-context LLMs and RAG systems.               Karime Maamari, Fadhil Abubaker, Daniel Jaroslawicz,
  In Proceedings of the 2024 Conference on Empiri-                and Amine Mhedhbi. 2024. The death of schema
  cal Methods in Natural Language Processing, pages               linking? text-to-SQL in the age of well-reasoned
  9885–9903, Miami, Florida, USA. Association for                 language models. In NeurIPS 2024 Third Table Rep-
  Computational Linguistics.                                      resentation Learning Workshop.
Dongjun Lee, Choongwon Park, Jaehyuk Kim, and                   Toby Mao. 2021. Sqlglot: Python sql parser and tran-
  Heesoo Park. 2025. MCS-SQL: Leveraging mul-                     spiler. https://github.com/tobymao/sqlglot.
  tiple prompts and multiple-choice selection for text-           Accessed: 2025-05-09.
  to-SQL generation. In Proceedings of the 31st Inter-
  national Conference on Computational Linguistics,             Md Mahadi Hasan Nahid and Davood Rafiei. 2024a.
  pages 337–353, Abu Dhabi, UAE. Association for                 NormTab: Improving symbolic reasoning in LLMs
  Computational Linguistics.                                     through tabular data normalization. In Findings of the
                                                                 Association for Computational Linguistics: EMNLP
Wenqiang Lei, Weixin Wang, Zhixin Ma, Tian Gan,                  2024, pages 3569–3585, Miami, Florida, USA. Asso-
 Wei Lu, Min-Yen Kan, and Tat-Seng Chua. 2020.                   ciation for Computational Linguistics.
 Re-examining the role of schema linking in text-to-
 SQL. In Proceedings of the 2020 Conference on                  Md Mahadi Hasan Nahid and Davood Rafiei. 2024b.
 Empirical Methods in Natural Language Processing                TabSQLify: Enhancing reasoning capabilities of
 (EMNLP), pages 6943–6954, Online. Association for               LLMs through table decomposition. In Proceedings
 Computational Linguistics.                                      of the 2024 Conference of the North American Chap-
                                                                 ter of the Association for Computational Linguistics:
Jinyang Li, Binyuan Hui, Ge Qu, Jiaxi Yang, Bin-                 Human Language Technologies (Volume 1: Long
   hua Li, Bowen Li, Bailin Wang, Bowen Qin, Ruiy-               Papers), pages 5725–5737, Mexico City, Mexico. As-
   ing Geng, Nan Huo, Xuanhe Zhou, Ma Chenhao,                   sociation for Computational Linguistics.
   Guoliang Li, Kevin Chang, Fei Huang, Reynold
   Cheng, and Yongbin Li. 2023. Can llm already                 Md Mahadi Hasan Nahid and Davood Rafiei. 2025.
   serve as a database interface? a big bench for large-         Prism: Agentic retrieval with llms for multi-hop ques-
   scale database grounded text-to-sqls. In Advances in          tion answering. arXiv preprint arXiv:2510.14278.


                                                           11
OpenAI, :, Aaron Hurst, Adam Lerer, Adam P. Goucher,                multi-agent collaborative framework for text-to-sql.
  Adam Perelman, Aditya Ramesh, Aidan Clark,                        Preprint, arXiv:2312.11242.
  AJ Ostrow, Akila Welihinda, Alan Hayes, Alec
  Radford, Aleksander M ˛adry, Alex Baker-Whitcomb,               Yihan Wang and Peiyu Liu. 2025.         Linkalign:
  Alex Beutel, Alex Borzunov, Alex Carney, Alex                     Scalable schema linking for real-world large-
  Chow, Alex Kirillov, and 401 others. 2024. Gpt-4o                 scale multi-database text-to-sql. arXiv preprint
  system card. Preprint, arXiv:2410.21276.                          arXiv:2503.18596.

Mohammadreza Pourreza, Hailong Li, Ruoxi Sun,                     Sun Yang, Qiong Su, Zhishuai Li, Ziyue Li, Hangyu
 Yeounoh Chung, Shayan Talaei, Gaurav Tarlok                        Mao, Chenxi Liu, and Rui Zhao. 2024. Sql-to-
 Kakkar, Yu Gan, Amin Saberi, Fatma Ozcan, and                      schema enhances schema linking in text-to-sql. In
 Sercan O. Arik. 2024. Chase-sql: Multi-path reason-                Database and Expert Systems Applications, pages
 ing and preference optimized candidate selection in                139–145, Cham. Springer Nature Switzerland.
 text-to-sql. Preprint, arXiv:2410.01943.
                                                                  Tao Yu, Rui Zhang, Kai Yang, Michihiro Yasunaga,
Mohammadreza Pourreza and Davood Rafiei. 2024a.                     Dongxu Wang, Zifan Li, James Ma, Irene Li, Qingn-
 Din-sql: Decomposed in-context learning of text-to-                ing Yao, Shanelle Roman, Zilin Zhang, and Dragomir
 sql with self-correction. Advances in Neural Infor-                Radev. 2018. Spider: A large-scale human-labeled
 mation Processing Systems, 36.                                     dataset for complex and cross-domain semantic pars-
                                                                    ing and text-to-SQL task. In Proceedings of the 2018
Mohammadreza Pourreza and Davood Rafiei. 2024b.                     Conference on Empirical Methods in Natural Lan-
 DTS-SQL: Decomposed text-to-SQL with small                         guage Processing, pages 3911–3921, Brussels, Bel-
 large language models. In Findings of the Associ-                  gium. Association for Computational Linguistics.
 ation for Computational Linguistics: EMNLP 2024,
 pages 8212–8220, Miami, Florida, USA. Association                Zheng Yuan, Hao Chen, Zijin Hong, Qinggang Zhang,
 for Computational Linguistics.                                     Feiran Huang, and Xiao Huang. 2025. Knapsack
                                                                    optimization-based schema linking for llm-based text-
Ge Qu, Jinyang Li, Bowen Li, Bowen Qin, Nan Huo,                    to-sql generation. arXiv preprint arXiv:2502.12911.
  Chenhao Ma, and Reynold Cheng. 2024. Before
  generation, align it! a novel and effective strategy for        Bohan Zhai, Canwen Xu, Yuxiong He, and Zhewei
  mitigating hallucinations in text-to-SQL generation.              Yao. 2025. Excot: Optimizing reasoning for text-
  In Findings of the Association for Computational                  to-sql with execution feedback. arXiv preprint
  Linguistics: ACL 2024, pages 5456–5471, Bangkok,                  arXiv:2503.19988.
  Thailand. Association for Computational Linguistics.
                                                                  Yunjia Zhang, Jordan Henkel, Avrilia Floratou, Joyce
Josefa Lia Stoisser, Marc Boubnovski Martell, and                   Cahoon, Shaleen Deep, and Jignesh M Patel. 2023.
  Julien Fauqueur. 2025. Sparks of tabular reasoning                Reactable: enhancing react for table question answer-
  via text2sql reinforcement learning. arXiv preprint               ing. arXiv preprint arXiv:2310.00815.
  arXiv:2505.00016.
                                                                  Xiaohu Zhu, Qian Li, Lizhen Cui, and Yongkang
Shayan Talaei, Mohammadreza Pourreza, Yu-Chen                       Liu. 2024. Large language model enhanced text-
  Chang, Azalia Mirhoseini, and Amin Saberi. 2024.                  to-sql generation: A survey.   arXiv preprint
  Chess: Contextual harnessing for efficient sql synthe-            arXiv:2410.06011.
  sis. Preprint, arXiv:2405.16755.
Gemini Team, Rohan Anil, Sebastian Borgeaud, Jean-
  Baptiste Alayrac, Jiahui Yu, Radu Soricut, Johan
  Schalkwyk, Andrew M. Dai, Anja Hauth, Katie
  Millican, David Silver, Melvin Johnson, Ioannis
  Antonoglou, Julian Schrittwieser, Amelia Glaese,
  Jilin Chen, Emily Pitler, Timothy Lillicrap, Angeliki
  Lazaridou, and 1331 others. 2024. Gemini: A fam-
  ily of highly capable multimodal models. Preprint,
  arXiv:2312.11805.
Bailin Wang, Richard Shin, Xiaodong Liu, Oleksandr
  Polozov, and Matthew Richardson. 2020. RAT-SQL:
  Relation-aware schema encoding and linking for text-
  to-SQL parsers. In Proceedings of the 58th Annual
  Meeting of the Association for Computational Lin-
  guistics, pages 7567–7578, Online. Association for
  Computational Linguistics.
Bing Wang, Changyu Ren, Jian Yang, Xinnian Liang, Ji-
  aqi Bai, Linzheng Chai, Zhao Yan, Qian-Wen Zhang,
  Di Yin, Xing Sun, and Zhoujun Li. 2024. Mac-sql: A


                                                             12
                              Supplementary Material: Appendices

A    Additional Results                                           Method                  Tab (%↓)     Col (%↓)
                                                                  Perfect Schema            54.57        79.93
Results on Spider We perform our schema link-
                                                                  Bidirectional (G)         51.85        73.48
ing approach on Spider (Yu et al., 2018) dev dataset.             w/o Table First (G)       51.78        74.74
Our bidirectional schema linking approach consis-                 w/o Column First (G)      52.79        78.81
tently achieves high recall and strong F1 scores                  Bidirectional (M)         50.93        73.46
across all evaluated models on the Spider dataset                 w/o Table First (M)       51.51        75.56
                                                                  w/o Column First (M)      55.24        77.40
(Table 8). This demonstrates the method’s effective-
ness in retrieving relevant schema elements while                 Bidirectional (D)         50.35        71.88
                                                                  w/o Table First (D)        50.8        72.63
maintaining a favorable balance between recall and                w/o Column First (D)      53.03        75.70
precision. The results confirm that leveraging both
                                                                  Bidirectional (Q)         50.53        72.78
table-first and column-first retrieval provides robust            w/o Table First (Q)       53.23        81.02
schema linking performance.                                       w/o Column First (Q)      53.22        75.85

                                                              Table 9: Schema reduction performance for different
       Method                  Rec. (↑) FPR (↓)               method variants on Spider. We report the percentage of
       Bidirectional (G)        92.35    33.3                 tables and columns retained after applying schema link-
       w/o Table First (G)      91.05    31.35                ing. Lower percentages indicate more effective schema
       w/o Column First (G)     89.29    25.06                pruning, contributing to efficient SQL generation.
       Bidirectional (M)        92.55    32.36
       w/o Table First (M)      91.61    29.76                method not only retrieves relevant schema compo-
       w/o Column First (M)     89.23    24.1
                                                              nents effectively but also avoids excessive context
       Bidirectional (D)        89.35    24.32                that could overwhelm the LLM.
       w/o Table First (D)      88.95    22.04
       w/o Column First (D)     88.39    17.11                   Table 10 summarizes zero-shot execution accu-
       Bidirectional (Q)        86.19    34.58                racy on the Spider development set across varying
       w/o Table First (Q)      82.26    30.54                SQL hardness levels. Our retrieved schema method
       w/o Column First (Q)     80.33    22.26                consistently outperforms the full schema baseline
Table 8: Schema Linking Recall (SLR) and False Pos-           for all evaluated LLMs, achieving notable gains in
itive Rate (FPR) on Spider Dataset. Lower FPR and             overall accuracy. For example, with GPT-4o-mini,
higher SLR indicate better schema retrieval effective-        our approach increases total execution accuracy by
ness.                                                         1.2 points over the full schema, while Gemini-2.0-
                                                              flash and DeepSeek see improvements of 2.9 and
   In the ablation studies, removing either the table-        1.3 points, respectively. Notably, these improve-
first or column-first component leads to changes in           ments are achieved without any post-generation
retrieval dynamics. The bidirectional design thus             query correction, demonstrating the effectiveness
provides complementary benefits: Table-First im-              and efficiency of our schema retrieval strategy.
proves coverage of relevant entities, while Column-              While the effectiveness of our schema linking
First fine-tunes precision by focusing on attribute-          framework on other complex benchmark, we ob-
level cues. While the results indicate that the im-           serve limited improvements on the Spider dataset.
pact of the Table-First and Column-First strategies           This limited gain can be attributed to the nature
is modest, this may be attributed to the nature of the        of Spider, where many queries already focus on
Spider dataset, which is less complex than BIRD.              well-defined, simpler database contexts, reducing
   Table 9 shows the schema reduction results in              the potential benefits of schema filtering.
terms of table and column retention rates. Com-
pared to the perfect schema, our bidirectional ap-            Effect of Sample Column Values In our study,
proach achieves comparable or even better prun-               we explored the impact of different schema repre-
ing effectiveness. For instance, with DeepSeek,               sentations on Schema Linking performance, specif-
our method retains only 50.35% of the tables and              ically focusing on the use of sample rows, sample
71.88% of the columns, closely aligning with the              column values, and distinct sample column values.
perfect schema’s retention rates of 54.57% (tables)           We found that distinct sample column values sig-
and 79.93% (columns). This indicates that our                 nificantly boosted performance compared to using

                                                         13
    LLM                       Method                      Easy      Medium        Hard       Extra    All ∆ (↑↓)
                              Full Schema                 85.0        70.6        50.0       38.0        64.5
    GPT-4o-mini(G)            Perfect Schema              88.3        70.9        59.2       38.0     66.9 (↑ 2.4)
                              Retrieved Schema            89.3        71.1        54.6       33.7     65.7 (↑ 1.2)
                              Full Schema                 82.0        77.4        55.7       41.2        67.7
    Gemini-2.0-flash(M)       Perfect Schema              89.8        76.0        66.2       44.6     74.6 (↑ 6.9)
                              Retrieved Schema            88.8        74.4        64.4       44.0     70.6 (↑ 2.9)
                              Full Schema                 88.2        72.5        54.0       35.5        66.3
    DeepSeek(D)               Perfect Schema              86.8        75.2        56.3       45.2     69.2 (↑ 2.9)
                              Retrieved Schema            88.7        72.3        55.7       41.6     67.6 (↑ 1.3)

Table 10: Zero-shot execution accuracy on the Spider-Dev set across different SQL hardness levels: Easy, Medium,
Hard and Extra Hard. We compare performance using the full schema, perfect (oracle) schema, and our retrieved
schema. The " ∆ (↑↓)" column reports improvement in total execution accuracy over the Full Schema baseline.


    Method                    Model           EX (%↑)                 Method                  BIRD    Spider
    GPT-4 (Pourreza           GPT-4            64.9                   Bidirectional (G)       97.56    95.29
    and Rafiei, 2024a)                                                w/o Table First (G)     96.62    95.29
                                                                      w/o Column First (G)    96.95    95.20
    ChatGPT               GPT-3.5-turbo        60.1
                                                                      Bidirectional (M)       97.22    95.87
    Ours(G)                 GPT-4o-mini        65.7                   w/o Table First (M)     96.37    95.87
    Ours(M)              Gemini-2.0-flash      70.6                   w/o Column First (M)    96.75    95.87
    Ours(D)                DeepSeek-chat       67.6                   Bidirectional (D)       96.82    99.66
Table 11: Zero-shot execution accuracy on the Spider                  w/o Table First (D)     95.89    99.66
                                                                      w/o Column First (D)    96.47    98.70
development set compared to various baselines.
                                                                      Bidirectional (Q)       94.88    91.67
                                                                      w/o Table First (Q)     88.15    90.72
sample rows or sample column values. This is                          w/o Column First (Q)    90.46    91.67
because when using sample rows, the linear rep-
resentation of rows makes it difficult for the large           Table 13: Table Retrieval Performance on BIRD and
                                                               Spider datasets.
language model (LLM) to correctly identify col-
umn values. On the other hand, while sample col-
                                                               achieves the highest recall on both datasets. Ablat-
umn values can be useful, they may also include
                                                               ing either the table-first or column-first component
redundant values that do not provide additional
                                                               leads to a noticeable drop in performance, partic-
meaningful information for the LLM. Our results
                                                               ularly on the BIRD dataset, highlighting the com-
demonstrate that distinct sample values help reduce
                                                               plementary strengths of combining both retrieval
redundancy and improve schema linking accuracy,
                                                               directions.
leading to a more effective schema retrieval pro-
cess.
                                                               B   Error Analysis
Column Value Selection Method SLR (%↑) FPR (%↓)
                                                               To better understand the limitations of our schema
Sample Rows                           82.34       30.12        retrieval and SQL generation framework, we per-
Sample Column Values                  86.67       22.89        formed a detailed error analysis on cases where
Distinct Sample Column Values         90.60       25.29        the retrieved schema failed to include gold schema
                                                               elements on BIRD dataset. This qualitative anal-
Table 12: Schema linking performance using different
column value sampling strategies on BIRD dataset. SLR          ysis reveals several recurring patterns, which we
denotes schema linking recall, and FPR represents false        categorize into six key error types.
positive rate.                                                    The most prevalent issue, Missed Explicit Col-
                                                               umn, occurs when the question explicitly refers to
                                                               a column, yet the model fails to link it. This typ-
Table Retrieval Performance Table 13 presents                  ically stems from incomplete keyword matching
the table retrieval performance of our bidirectional           or failure to prioritize clearly referenced schema
schema linking approach and its ablations on the               elements. Closely following is Schema Name Mis-
BIRD and Spider datasets. Across all evaluated                 match, where column names are missed due to
models, the full bidirectional strategy consistently           inconsistencies in formatting, abbreviation, or cas-

                                                          14
   Type                               Description                                                                (%)
   Missed Explicit Column             Column name is directly referred to in the question is not linked due to   37
                                      model oversight or prioritization issues.
   Name Mismatch                      The retrieved schema fails to include required columns due to variations   33
                                      in naming, formatting, abbreviations, or mismatched casing.
   Partial Match Missed               Column partially matches tokens in the question but is missed due to       23
                                      insufficient lexical or semantic matching.
   Missed Implicit Table Context      Table needed to answer the question is not explicitly mentioned or          3
                                      hinted at in the question text, leading to linking failure.
   Missed Implicit Column Context     Column is semantically relevant but not explicitly mentioned, requiring     2
                                      inference that the model fails to perform.
   Ambiguous Numerical Reference      Numbers mentioned in the question (e.g., years, percentages, counts)        2
                                      match multiple possible fields in the schema, creating confusion.

Table 14: Distribution of detailed schema linking error categories. Percentages reflect the proportion of total
observed errors attributed to each specific type. These insights highlight common challenges in schema linking and
guide future model improvements.


ing—highlighting the importance of robust name                sults, summarized in Table 15, indicate that approx-
normalization and alias resolution.                           imately 82% of subquestions were logically de-
   Another significant category, Partial Match                composed and semantically accurate, while 81% of
Missed, involves cases where column names par-                the keywords were aligned with schema elements.
tially match question tokens but are still overlooked         Nonetheless, a small fraction of examples exhibited
due to weak semantic generalization. These errors             redundancy, vagueness, or hallucinations, often due
suggest opportunities for improved fuzzy match-               to overly generic keywords or weak subquestion
ing or contextual embedding strategies. Missed                structure. We have incorporated a discussion of
Implicit Table Context and Missed Implicit Col-               these observations in the revised version of the pa-
umn Context reflect situations where the model                per and proposed improvements such as keyword
fails to infer schema elements that are semantically          filtering and fallback strategies. This evaluation
required but not explicitly mentioned. These high-            underscores the robustness of our augmentation
light the model’s limitations in performing multi-            pipeline while highlighting directions for future
hop reasoning or leveraging database-specific pri-            refinement.
ors.
   Finally, Ambiguous Numerical Reference cap-                C    Implementation Details
tures cases where numeric values in the question
(e.g., years, percentages, counts) could correspond           For our implementation, we utilize state-of-the-art
to multiple candidate columns. Without additional             large language models to perform schema linking
disambiguation, the model often retrieves incorrect           and generate intermediate outputs for the Text-
fields or conditions.                                         to-SQL pipeline. Specifically, we experiment
   These error types reflect both lexical and se-             with four large language models: gpt-4o-mini,
mantic challenges in schema linking, and they                 DeepSeek-chat, Qwen-2.5-7B-Instruct and
motivate future work on enhanced disambigua-                  gemini-2.0-flash. These models are selected
tion, context-aware retrieval, and reasoning-aware            for their strong language understanding capabil-
schema grounding. Table 14 summarizes these er-               ities and efficient inference speed, making them
ror categories and their relative frequencies and             well-suited for structured data reasoning tasks.
some examples are discussed in Appendix H.                       We interact with the models via their respective
                                                              APIs and employ a temperature setting of 0.3 dur-
Errors in Question Augmentation. We also con-                 ing inference to ensure output consistency and min-
ducted a manual evaluation on 100 randomly sam-               imize randomness. This controlled decoding set-
pled examples from the BIRD dataset to assess                 ting is crucial for tasks like schema linking, where
the quality of subquestions and extracted keywords            precision and determinism are important.
generated by our enhancement module. The re-                     To rigorously assess the effectiveness of our

                                                         15
       Aspect Evaluated                      Notes                                             % of Samples
       Subquestion usefulness                Logically decomposed and semantically accurate         82%
       Subquestion redundancy or vagueness   Repetition or generic rewording                        14%
       Unhelpful subquestions                No useful decomposition provided                        4%

       Keyword relevance                     Schema-aligned and discriminative                      81%
       Generic or noisy keywords             Common verbs or non-informative terms                  14%
       Hallucinated/irrelevant keywords      Terms not present in schema                             5%

               Table 15: Manual evaluation of subquestion and keyword quality (100 examples).


method, we deliberately kept the prompt design                schema
minimal. This approach allows us to isolate and
highlight the true impact of our schema linking                         S = {(t, c)|t ∈ T, c ∈ Att(t)}
strategy, independent of prompt engineering op-               where Att(t) denotes the set of attributes (columns)
timizations. In contrast, many recent models re-              of table t, our objective is to identify a subset S ∗ ⊆
port higher performance in part due to extensive              S containing the minimal set of relevant tables and
prompt engineering or tuning, which can confound              columns necessary to generate a correct SQL query
the evaluation of the core method itself. By min-             for Q.
imizing prompt interventions, we present a more                  To achieve this, we employ a table-first retrieval
direct measure of our method’s contribution. All              strategy to select a subset of tables T ∗ that are
prompts are carefully designed using zero-shot for-           deemed relevant. In parallel, we use a column-
mats, and depending on the task we ensure that                first retrieval strategy to identify relevant columns
schema metadata and question context are passed               C ∗ ⊆ S. The final retrieved schema S ∗ is then
in a compact and structured format (json) to max-             defined as:
imize effectiveness within model context length
limits. The source code for the implementation                         {(t, c)|t ∈ T ∗ , c ∈ Att(t)} ∪ C ∗ .
discussed in this paper will be released upon paper
acceptance.                                                      The overall steps are summarized in Algo-
                                                              rithm 1.
Handling Sensitive Tokens in LLM Prompts
While using Gemini 2.0-flash, we found that the               Algorithm 1 Bidirectional Schema Linking
model often refused to generate responses when                Require: Natural language question Q, database
prompts included sensitive tokens such as URLs                    schema S = {(t, c) | t ∈ T, c ∈ Att(t)},
or website links—typically citing safety or con-                  LLM model
tent policy concerns. This presented challenges in            Ensure: Retrieved schema S ∗ ⊆ S
schema linking, especially when sample column                  1: Step 1: Question Augmentation
values contained web addresses. To resolve this,               2: AQ ← ExtractAugmentation(Q, S) ▷ Extract
we implemented a sanitization strategy to automat-                keywords, key phrases, subquestions
ically remove such tokens from sample values be-               3: Step 2: Table-first schema linking
fore prompting, ensuring smooth generation and                 4: T ∗ ← TableFirstFilter(Q, AQ, S)
maintaining semantic intent. This experience high-             5: Step 3: Column-first schema linking
lights the importance of robust preprocessing when             6: C ∗ ← ColumnFirstFilter(Q, AQ, S)
applying LLMs to structured data containing sensi-             7: Step 4: Merge schemas
tive or user-generated content, and suggests future            8: S ∗ ← MergeSchemas(T ∗ , C ∗ )
work on making LLMs more resilient to benign but               9: return S ∗
structurally sensitive inputs like URLs, timestamps,
or identifiers.
                                                              D    Design Rationale and Justification
Formulation and Algorithm Let Q denote a nat-
ural language question over a set of table T , and let        To enhance schema linking in large-scale databases,
AQ represent the augmented version of the ques-               we decompose the linking process into three com-
tion, as described in Section 3.1. Given a database           plementary strategies: Table-First, Column-First,

                                                         16
and Union-based Schema Merging. Below, we pro-                   the system to exploit strong lexical and semantic
vide a detailed, critical rationale for each choice.             signals present in column headers for accurate link-
                                                                 ing.
Q1. Why use the Table-First approach for
                                                                     In contrast, many NL questions hinge on
schema linking? The Table-First strategy is mo-
                                                                 attribute-level clues rather than table entities (e.g.,
tivated by the observation that natural language
                                                                 “highest average rating,” “total sales in Q4”).
questions often contain high-level entity or concept
                                                                 Column names often carry richer semantic con-
references that map more directly to table names.
                                                                 tent—numerical aggregations, timestamps, or de-
For instance, in a question like “List the titles of
                                                                 scriptive fields—that can directly pinpoint the in-
books published by HarperCollins,” the keyword
                                                                 tended query targets. By identifying relevant
“books” strongly hints at the Books table. By ini-
                                                                 columns first, we exploit these fine-grained sig-
tially filtering for relevant tables, we reduce the
                                                                 nals to (1) Recover Implicit Tables: columns may
schema space early and limit the search space for
                                                                 indicate relationships or join paths that are not ex-
column-level linking in the next stage. This ap-
                                                                 plicitly mentioned in the question; (2) Resolve Am-
proach is particularly helpful when the schema is
                                                                 biguities: when table names are generic or over-
wide (many columns) but the number of tables is
                                                                 lapping (e.g., “data_log” vs. “event_log”), column
manageable. It ensures contextual precision and
                                                                 headers provide a stronger basis for disambigua-
reduces unnecessary column comparisons, improv-
                                                                 tion; and (3) Improve Recall for Attribute-Driven
ing overall efficiency.
                                                                 Queries: queries focused on specific metrics or
   Natural language queries frequently include
                                                                 filters benefit from attribute-centric retrieval, ensur-
broad entity references that align directly with table
                                                                 ing that important but implicitly referenced tables
names (e.g., “books,” “customers,” “orders”). By
                                                                 are not overlooked. This bottom-up approach bal-
first filtering at the table level, we drastically reduce
                                                                 ances the top-down Table-First strategy, capturing
the candidate schema space before finer-grained
                                                                 cases where column semantics lead the way.
column selection. This early pruning yields several
benefits: (1) Token Efficiency: fewer tables mean
                                                                 Q3. What are the advantages of these ap-
fewer tokens in subsequent prompts, mitigating
                                                                 proaches? Both strategies provide complemen-
context-window constraints of LLMs; (2) Disam-
                                                                 tary strengths. The Table-First approach excels in
biguation: coarse-level entity matching leverages
                                                                 coarse-level disambiguation and reduces the over-
strong lexical signals in table names, reducing the
                                                                 all schema context, making it more suitable for
risk of mis-linking columns from irrelevant tables;
                                                                 queries involving broad entities. The Column-First
and (3) Computational Savings: limiting down-
                                                                 approach, on the other hand, is advantageous for
stream column selection to a small subset of tables
                                                                 queries with detailed attribute-level information,
lowers the number of LLM calls and token pro-
                                                                 allowing finer granularity in linking. Additionally,
cessing overhead. In essence, Table-First acts as
                                                                 these modular strategies allow independent error
a high-precision filter that sets the stage for more
                                                                 analysis and optimization at each stage. By decou-
reliable column retrieval, particularly in schemas
                                                                 pling the linking process, we improve interpretabil-
with hundreds of tables but only a few relevant to
                                                                 ity and robustness, and we make the system more
the query.
                                                                 generalizable across datasets with varying schema
Q2. Why choose the Column-First approach for                     complexities.
schema linking? The Column-First method is                          Together, Table-First and Column-First offer
chosen based on the insight that user questions fre-             complementary strengths. The Table-First strategy
quently refer to fine-grained attributes rather than             excels at high-level pruning and reducing schema
entire entities. For example, in a question like                 complexity, while Column-First shines in capturing
“Which author has the highest average rating?”, the              detailed, attribute-driven requirements. Decompos-
terms “author” and “average rating” point to spe-                ing schema linking into these modular phases af-
cific columns across potentially multiple tables. In             fords several advantages: (1) Error Isolation: faults
such cases, identifying relevant columns first al-               in table filtering do not propagate unchecked to
lows us to backtrack and infer which tables they                 column selection, and vice versa; (2) Targeted Op-
belong to. This is especially beneficial when col-               timization: each phase can be tuned or augmented
umn names carry meaningful semantics and table                   independently (e.g., specialized prompts for col-
names are generic or ambiguous. It also allows                   umn disambiguation); (3) Interpretability: analysts

                                                            17
can inspect intermediate outputs to diagnose link-          E   Extended Related Work
ing failures; and (4) Generalizability: the same
framework adapts to diverse schemas, from narrow            Text-to-SQL Pipelines Earlier Text-to-SQL
tables with many columns to wide schemas with               models adopted modular pipelines, separating
few tables. This modularity renders our method              schema linking, parsing, and SQL generation. For
robust across varying database designs and query            example, IRNet used intermediate representations
patterns.                                                   (SemQL) to bridge NL queries and SQL forms
                                                            (Liu et al., 2024c). Lei et al. (Lei et al., 2020)
                                                            highlighted the crucial role of schema linking by
                                                            providing a labeled corpus and showing that per-
Q4. Why take the Union for schema merging?                  formance heavily depends on accurate linking.
After obtaining table and column candidates from                Several works enhanced traditional pipelines
both directions, we apply a union-based merging             through query decomposition and reasoning. DIN-
strategy to form the final reduced schema. This             SQL (Pourreza and Rafiei, 2024a) introduced self-
design is grounded in the principle of recall maxi-         correction and step-by-step reasoning with decom-
mization—each strategy may recover different sub-           posed in-context learning. CHASE-SQL (Pourreza
sets of relevant schema elements, and merging their         et al., 2024) further extended this idea by combin-
outputs increases the likelihood of retaining all           ing multi-path reasoning and candidate reranking.
necessary components for correct SQL generation.                Schema linking is a fundamental step in the Text-
For instance, in complex queries involving implicit         to-SQL pipeline, enabling alignment between the
joins or indirect references, one strategy may de-          natural language question and relevant database el-
tect a critical table or column missed by the other.        ements. Traditional approaches used string match-
By taking the union, we combine their strengths             ing or hand-crafted rules, but recent methods utilize
while still achieving substantial schema reduction          learned, context-aware linking strategies. Glass
compared to using the full schema. This simple yet          et al. (2025) introduce an extractive schema link-
effective merging ensures that no essential part of         ing mechanism designed for decoder-only LLMs.
the schema is omitted due to the limitations of a           Their method selects the most relevant schema com-
single perspective.                                         ponents using a precision-oriented objective and
                                                            demonstrates strong performance improvements
   Each retrieval direction may uncover relevant
                                                            on the Spider dataset, especially with lightweight
schema elements missed by the other—Table-First
                                                            LLMs.
might omit columns whose table context is un-
                                                                Cao et al. (2024) propose RSL-SQL, a robust
clear, and Column-First might miss tables whose
                                                            schema linking framework that combines bidirec-
columns lack distinctive values. By performing a
                                                            tional linking, context enhancement, and a binary
union of both sets, we (1) Maximize Recall: en-
                                                            selection strategy. This approach improves both
sure that no critical table or column is excluded,
                                                            precision and recall in schema linking, and in-
approximating the perfect schema; (2) Maintain
                                                            cludes a multi-turn self-correction mechanism that
Precision: because each direction already applies
                                                            filters irrelevant elements during inference. RSL-
focused filtering, their union remains significantly
                                                            SQL sets new benchmarks on BIRD and Spider
smaller than the full schema; and (3) Simplify Inte-
                                                            datasets. Yang et al. (2024) develop a SQL-to-
gration: a union operation is straightforward to im-
                                                            schema technique that first produces a preliminary
plement and incurs negligible extra cost compared
                                                            SQL query using the full schema and then extracts
to re-invoking the LLM. This union-based merg-
                                                            only the referenced tables and columns to create
ing thus captures the strengths of both strategies,
                                                            a reduced schema. This method enables faster in-
providing a comprehensive yet compact schema
                                                            ference and better generalization for small models
that drives high-accuracy SQL generation without
                                                            like CodeLlama-7B.
downstream correction.
                                                                Yuan et al. (2025) formulate schema linking as
  Together, these design decisions form a coherent,         a knapsack optimization problem in their KaSLA
LLM-friendly schema linking framework that nar-             framework. Using dynamic programming, KaSLA
rows the performance gap between full and perfect           selects schema items by maximizing a relevance-
schema usage, while balancing recall, precision,            utility score while respecting a context window
and computational efficiency.                               budget. Their hierarchical design and use of

                                                       18
binary linking classifiers allow it to scale to               shot settings.
large databases. Wang and Liu (2025) introduce                   The advent of LLMs shifted the paradigm to-
LinkAlign, a multi-phase schema linking approach              ward in-context and retrieval-based prompting(Lee
for multi-database settings. It uses multi-round re-          et al., 2025; Liu et al., 2025; Nahid and Rafiei,
trieval with context-aware ranking and enhances               2025). MCS-SQL (Lee et al., 2025) shows that
retrieved schemas using column-level semantics                using multiple prompts and multiple-choice rank-
and query decomposition, significantly improving              ing significantly improves accuracy by broadening
linking performance in real-world applications like           the SQL generation search space. Solid-SQL (Liu
BIRD.                                                         et al., 2024a) combines schema-aware prompting
                                                              with retrieval strategies to improve robustness.
Reasoning and Robustness in Text-to-SQL. In                      CHESS (Talaei et al., 2024) represents a multi-
addition to schema linking, several works aim to              agent approach that incrementally refines prompts,
improve the reasoning capabilities of LLMs in Text-           demonstrating improved linking and execution per-
to-SQL generation. Zhai et al. (2025) propose Ex-             formance but at the cost of many LLM calls. MAC-
CoT, a framework that combines Chain-of-Thought               SQL (Wang et al., 2024) follows a similar path
(CoT) reasoning with off-policy and on-policy di-             with a collaborative framework involving multiple
rect preference optimization (DPO). Rather than               agents that reason jointly over query elements. Our
relying on ground truth SQL queries, ExCoT uses               method in this work builds on these insights but
only execution feedback to fine-tune models, en-              introduces a more structured bidirectional schema
abling performance improvements in weak super-                linking framework that balances precision and re-
vision setups.                                                call.
   dai et al. (2025) present READ-SQL, a reason-
ing path decomposer that breaks SQL queries into              Benchmarks: BIRD and Spider. Two key
clauses and sub-SQLs. The READER module is                    benchmarks have driven progress in the field.
used for both training data construction and post-               Yu et al. (2018) introduce Spider, a large-scale
hoc self-correction, improving confidence estima-             Text-to-SQL dataset that spans 200 databases
tion and clause-level accuracy. Stoisser et al. (2025)        across various domains. It is particularly challeng-
introduce a reinforcement learning approach for               ing due to its use of unseen schemas in the test set,
training LLMs to reason over tables via SQL super-            requiring models to generalize beyond memoriza-
vision. Their two-phase method first trains models            tion.
to mimic SQL queries and then fine-tunes them to                 Li et al. (2023) develop BIRD, a benchmark tai-
maximize execution correctness, showing that SQL              lored for large-scale, real-world database Text-to-
generation can serve as a proxy for teaching tabular          SQL generation. The dataset includes over 12,000
reasoning.                                                    examples with 95 large databases, noisy text fields,
   Approaches like E-SQL (Caferoğlu and Özgür                and long context windows. BIRD emphasizes
Ulusoy, 2025) enrich questions with schema con-               schema selection, ambiguity resolution, and execu-
text to enable direct alignment, while RSL-SQL                tion grounding, providing a comprehensive chal-
(Cao et al., 2024) utilizes partial query execution           lenge for modern LLMs.
to validate links and improve robustness.                     Surveys and Analyses. Several recent surveys
   However, recent studies challenge the necessity            have summarized the field’s evolution.
of explicit linking. For instance, Maamari et al.                Zhu et al. (2024); Deng et al. (2022) provide an
(Maamari et al., 2024) question whether schema                extensive review of LLM-enhanced Text-to-SQL
linking is still needed when using well-reasoned              systems, categorizing them into prompt-based, fine-
LLMs, suggesting that modern models can infer                 tuned, pre-trained, and agent-based models. They
the correct schema context from raw text. Despite             also summarize common datasets, evaluation strate-
this, practical evaluations (e.g., on Spider or BIRD)         gies, and prompting frameworks used in the field.
show that omitting schema linking can lead to per-               Recent comprehensive survey by Hong et al.
formance drops due to hallucinations or misinter-             (2025) provides an in-depth overview of the rapidly
pretation in complex schemas (Li et al., 2024).               evolving landscape of LLM-based text-to-SQL sys-
   Our work is complementary: we treat schema                 tems. The authors systematically examine next-
linking as a standalone problem and evaluate its              generation database interfaces, covering advances
downstream impact on SQL generation under zero-               in model architectures, training strategies, prompt

                                                         19
engineering, and real-world applications. This sur-
vey offers valuable context for ongoing research,
highlighting key challenges and future directions in
bridging natural language understanding and struc-
tured data querying.
Applications. The ability of natural language in-
terfaces to interact with structured data is central
to developing robust and interpretable reasoning
systems. Text-to-SQL systems, in particular, not
only streamline querying of relational databases
but also enable a wide range of structured data rea-
soning applications. Recent works have leveraged
text-to-SQL for tasks such as table-based question
answering, compositional reasoning, and data inter-
pretation across diverse domains (Abhyankar et al.,
2025; Nahid and Rafiei, 2024b; Zhang et al., 2023;
Nahid and Rafiei, 2024a; Deng et al., 2022). These
advances highlight the growing versatility and im-
pact of text-to-SQL frameworks in supporting both
practical and research-oriented data analysis sce-
narios.




                                                       20
F    Schema Linking Examples
We present three illustrative outputs from our schema linking framework to demonstrate how the method
identifies relevant tables and columns for a given question (see Figure 3, 4 and 5). The examples showcase
both strengths and challenges of our approach in aligning natural language with database schema. Each
example includes question augmentation, gold schema, and outputs from both retrieval directions.

    Example 1: Effective Schema Retrieval Using Table-First Approach

    Question-ID: 1297
    DB-ID: thrombosis_prediction
    Difficulty: moderate

    Gold-Schema: {’Examination’: [’ID’, ’KCT’], ’Patient’: [’ID’], ’Laboratory’:
    [’ID’, ’T-CHO’]}

    Question Augmentation:

    Original Question: For the patients whose total cholesterol is higher than normal,
    how many of them have a negative measure of degree of coagulation?

    Sub-questions: ["What is the normal range for total cholesterol?", "Which
    patients have total cholesterol higher than the normal range?", "What is the
    measure of degree of coagulation for each of those patients?", "How many of
    those patients have a negative measure of degree of coagulation?"]

    keywords and key-phrases: [’patients’, ’total cholesterol’, ’higher than normal’,
    ’negative measure’, ’degree of coagulation’, ’T-CHO’, ’>= 250’, ’KCT’, ’-’]

    Tables First Schema:
    {’Laboratory’: [’ID’, ’T-CHO’], ’Examination’:                          [’ID’, ’KCT’], ’Patient’:
    [’ID’]}

    Column First Schema:
    {’Laboratory’: [’ID’, ’T-CHO’], ’Examination’: [’ID’, ’KCT’]}

    Bidirectional Schema:
    {’Laboratory’: [’ID’, ’T-CHO’], ’Examination’:                          [’ID’, ’KCT’], ’Patient’:
    [’ID’]}


Figure 3: In this example, the table-first strategy successfully retrieves the Patient table based on high-level query
understanding, while the column-first direction overlooks it due to missing low-level column clues. The bidirectional
approach resolves this by unifying both perspectives.




                                                         21
    Example 2: Both Table First and Column First contributed to extract correct schema

    Question-ID: 271
    DB-ID: toxicology
    Difficulty: simple

    Gold-Schema: {’connected’:                 [’bond_id’,         ’atom_id2’,        ’atom_id’],        ’atom’:
    [’element’, ’atom_id’]}

    Question Augmentation:

    Original Question: Does bond id TR001_1_8 have both element of chlorine and carbon?

    Sub-questions: ["What elements does bond id TR001_1_8 have?", "Does the list of
    elements for bond id TR001_1_8 include chlorine?", "Does the list of elements
    for bond id TR001_1_8 include carbon?"]

    keywords and key-phrases: ["bond id", "TR001_1_8", "chlorine", "carbon", "element",
    "cl", "c"]

   Tables First Schema:

    {
        ’Atom’: [’atom_id’, ’element’],
        ’Bond’: [’bond_id’],
        ’Connected’: [’bond_id’, ’atom_id’, ’atom_id2’]
   }

    Column First Schema:

    {
        ’Atom’: [’atom_id’, ’molecule_id’, ’element’],
        ’Bond’: [’bond_id’, ’molecule_id’]
   }

    Bidirectional Schema:

    {
        ’Atom’: [’molecule_id’, ’element’, ’atom_id’],
        ’Bond’: [’bond_id’, ’molecule_id’],
        ’Connected’: [’bond_id’, ’atom_id’, ’atom_id2’]
   }



Figure 4: Example illustrating how both table-first and column-first strategies contribute to accurate schema retrieval.
For Question-ID 271 from the toxicology database, elements from both strategies complement each other to form
the correct bidirectional schema, closely matching the gold schema and enabling precise SQL generation.




                                                          22
   Example 3: Column-First Advantage in Recovering Implicit Identifier Columns

   Question-ID: 291
   DB-ID: toxicology
   Difficulty: simple

   Gold-Schema: {’molecule’: [’molecule_id’, ’label’]}

   Question Augmentation:

   Original Question: How many chemical compounds in the database are identified as
   carcinogenic.

   Sub-questions: ["What are the chemical compounds in the database?", "Which of
   those compounds are identified as carcinogenic?", "How many compounds are
   identified as carcinogenic?"]

   keywords and key-phrases: ["chemical compounds",                     "database",       "carcinogenic",
   "label", "+", "molecules", "carcinogenic"]

   Tables First Schema: {’Molecule’: [’label’]}

   Column First Schema: {’Molecule’: [’molecule_id’, ’label’]}

   Bidirectional Schema: {’Molecule’: [’label’,’molecule_id’]}


Figure 5: In this example, the column-first strategy successfully includes the identifier column molecule_id, which
the table-first strategy misses. This highlights how focusing on fine-grained column relevance can capture crucial
schema elements for accurate SQL construction.




                                                        23
G    Prompt Templates
In this section, we present the prompt templates used in our schema linking and SQL generation framework.
These templates were carefully designed to guide large language models (LLMs) in performing key tasks
such as question augmentation, table and column retrieval, and final SQL query generation. By providing
clear instructions, structured input formats, and examples, the prompts help ensure consistency, high recall,
and interpretability across different components of our system. We include both the schema retrieval and
SQL generation prompt designs to support reproducibility and future research.




                                                     24
   Column Retrieval Prompt

   You are tasked with identifying the relevant columns from a database schema needed to write an
   SQL query form a natural language question. The schema is provided as a dictionary where keys
   are table names and values are lists of column names (e.g., {"Employees": ["ID", "Name"]}). You
   will receive:
   - The original question
   - A list of subquestions breaking down the original question into simpler parts
   - A list of keywords and keyphrases extracted from the question
   - The schema containing tables and their full column lists
   - An optional hint (if provided)
   Your goal is to select the columns from each table required to construct an SQL query that answers
   the question. To ensure high recall, include any column that might be relevant based on the
   original question, subquestions, or keywords, such as columns for filtering, joining, or computing
   results.
   Output the result as a JSON-formatted dictionary where keys are the table names from the filtered
   schema and values are the selected column names, like {"table1": ["col1"], "table2": ["col2"]}.

   Here are some examples:
   Example 1: [EXAMPLE]
   Example 2: [EXAMPLE]
   Example 3: [EXAMPLE]

   Now, identify the relevant columns for the following:
   Schema: {SCHEMA}
   Question Information: {AUGMENTED_QUESTION}
   Hint: {HINT}

   Please respond with a JSON object structured as follows:
   {
   "chain of thought reasoning": "Your reasoning for selecting the columns, be
   concise and clear.",
   "table name1": ["column1", "column2", ...],
   "table name2": ["column1", "column2", ...],
   ...
   }
   Make sure your response includes the table names as keys, each associated with a list of column
   names that are necessary for writing a SQL query to answer the question. Be cautious about the
   foreign keys.
   For each aspect of the question, provide a clear and concise explanation of your reasoning behind
   selecting the columns. Do not include ““json in your response. Only output a json as your
   response.

Figure 6: Schema Retrieval Prompt Template used for identifying relevant schema elements based on a given natural
language question and database schema.




                                                       25
   Table Retrieval Prompt

   You are tasked with identifying the relevant tables and all their columns from a database schema
   needed to write an SQL query from a natural language question. The schema is provided as a
   dictionary where keys are table names and values are lists of column names. You will receive:
   - The original question
   - A list of subquestions breaking down the original question into simpler parts
   - A list of keywords and keyphrases extracted from the question
   - The schema containing tables and their full column lists
   - An optional hint (if provided)

   Your goal is to select the tables required to construct an SQL query that answers the question
   and include all columns from those tables. To ensure high recall, include any table that might be
   relevant based on the original question, subquestions, keywords, or hint, even if its relevance is
   uncertain.
   Output the result as a JSON-formatted dictionary where keys are the selected table names and
   values are their full column lists, like {"table1": ["col1"], "table2": ["col2"]}.

   Here are some examples:
   Example 1: [EXAMPLE]
   Example 2: [EXAMPLE]
   Example 3: [EXAMPLE]

   Now, identify the relevant columns for the following:
   Schema: {SCHEMA}
   Question Information: {AUGMENTED_QUESTION}
   Hint: {HINT}

   Please respond with a JSON object structured as follows:
   {
   "chain of thought reasoning": "Your reasoning for selecting the columns, be
   concise and clear.",
   "table name1": ["column1", "column2", ...],
   "table name2": ["column1", "column2", ...],
   ...
   }

   Make sure your response includes the table names as keys, each associated with a list of column
   names that are necessary for writing a SQL query to answer the original question. Be cautious
   about the foreign keys.
   For each aspect of the question, provide a clear and concise explanation of your reasoning behind
   selecting the columns. Do not include ““json in your response. Only output a json as your
   response.

Figure 7: Schema Retrieval Prompt Template used for identifying relevant schema elements based on a given natural
language question and database schema.




                                                       26
   SQL Generation Prompt Template

   You are a data science expert. Below, you are presented with a database schema and a question.
   Your task is to read the schema, understand the question, and generate a valid SQLite query to
   answer the original question.


   Before generating the final SQL query, think step by step about how to write the query.


   Database Schema: {SCHEMA}


   This schema offers an in-depth description of the database’s architecture, detailing tables, columns,
   primary keys, foreign keys, and any pertinent information regarding relationships or constraints.
   Special attention should be given to the examples listed beside each column (if any), as they
   directly hint at which columns are relevant to our query.


   Database admin instructions:

       - Only output the information explicitly asked in the question. If the question asks for a specific
         column, include only that column in the SELECT clause.

       - The predicted query should return all of the information asked in the question—nothing more,
         nothing less.

   Question Information: {AUGMENTED_QUESTION}
   Hint: {EVIDENCE}


   The question information, including subquestions and keywords, is designed to guide your focus
   toward the most relevant parts of the schema needed to answer the question effectively.


   Please respond with a JSON object structured as follows:
   { "SQL": "Your SQL query in a single string." }


   Priority should be given to columns that have been explicitly matched with examples relevant to
   the question’s context.


   Take a deep breath and think step by step to find the correct SQLite SQL query for the original
   question.

Figure 8: SQL Generation Prompt Template used for composing executable queries from natural language questions,
schema metadata, and auxiliary hints.




                                                      27
   Question Decomposition Prompt Template

   You are tasked with decomposing a natural language question into smaller subquestions to help
   generate an SQL query from a database.
   Your goal is to break the question into simple, specific subquestions that together fully address the
   original question. Each subquestion should focus on a single aspect or step needed to answer the
   original question, such as identifying data, filtering, or calculating something.


   Here are some examples:

   Example 1:
   Original Question: “What is the total revenue from orders placed in 2023?”
   Subquestions:

     1.“Which orders were placed in 2023?”

     2.“What is the revenue for each of those orders?”

     3.“What is the total of that revenue?”

   Example 2:
   Original Question: “Which employees work in departments located in New York?”
   Subquestions:

     1.“Which departments are located in New York?”

     2.“Which employees work in those departments?”

   Now, decompose the following question into subquestions. Provide the subquestions as a numbered
   list.


   Original Question: {QUESTION}


   Provide the subquestions in a json object without any explanation. Please respond with a JSON
   object structured as follows:

   {
   "Subquestions": list of subquestions.
   }

   Do not include “‘json in your response. Only output a json object as your response.

Figure 9: Question Decomposition Prompt Template used to extract subquestions that help guide SQL generation
from a natural language query.




                                                    28
   Keyword and Keyphrase Extraction Prompt Template

   Objective: Analyze the given question and hint to identify and extract keywords, keyphrases,
   and named entities. These elements are crucial for understanding the core components of the
   inquiry and the guidance provided. The goal is to recognize and isolate significant terms and
   phrases that could be instrumental in formulating searches or queries related to the posed question.


   Instructions:

     1. Read the Question Carefully: Identify the main focus, named entities (e.g., organizations,
        locations), technical terms, and key concepts.

     2. Analyze the Hint: Extract keywords or phrases that provide clarity or direction toward
        answering the question.

     3. List Keyphrases and Entities: Combine findings from both the question and hint into a single
        Python list. Include:
            • Keywords: Essential single words.
            • Keyphrases: Multi-word terms or named entities.
        Ensure all terms maintain the original phrasing or terminology used in the input.

   Task:
   Given the following question and hint, identify and list all relevant keywords, keyphrases, and
   named entities.


   Question: {QUESTION}
   Hint: {EVIDENCE}


   Please provide your findings as a json file, capturing the essence of both the question and hint
   through the identified terms and phrases.

   {
   "keywords": list of keywords, keyphrases and entities.
   }

   Do not include “‘json in your response. Only output a json object as your response.

Figure 10: Keyword and Keyphrase Extraction Prompt Template for identifying essential terms, keyphrases, and
named entities from a question and hint to guide schema retrieval.




                                                    29
H    Representative Error Case

We present some representative failure case where the model failed to retrieve relevant schema components
from BIRD dataset.

    Example: Schema Name Discrepancy (QID: 130)

    DB: financial
    Question: How many of the account holders in South Bohemia still do not own credit cards?
    Gold Schema:
    ’disp’:     [’account_id’, ’client_id’, ’type’], ’client’:                 [’district_id’,
    ’client_id’], ’district’: [’district_id’, ’A3’]
    Retrieved Schema (Bidirectional):
    ’District’: [’district_id’, ’A3’], ’Client’: [’district_id’, ’client_id’],
    ’Disp’: [’account_id’, ’client_id’], ’Account’: [’account_id’, ’district_id’],
    ’Card’: [’disp_id’]
    Gold SQL:
    SELECT COUNT(T3.account_id)
    FROM district AS T1
    JOIN client AS T2 ON T1.district_id = T2.district_id
    JOIN disp AS T3 ON T2.client_id = T3.client_id
    WHERE T1.A3 = 'south Bohemia' AND T3.type != 'OWNER'
    Missing Schema Element(s):
    disp.type
    Discussion: In this example, although the column disp.type is semantically relevant and essential
    for answering the question, the model fails to retrieve it due to such mismatches.


    Example: Missed Explicit Column Mention (QID: 71)

    DB: california_schools
    Question: List the schools in Alameda County that are eligible for free meals.

    Gold Schema:
    frpm.School Name,      frpm.County           Name,     frpm.Free      Meal       Count   (K-12),
    frpm.Enrollment (K-12)

    Retrieved Schema (Bidirectional):
    frpm.County Name, frpm.Enrollment (K-12), frpm.CDSCode

    Gold SQL:
    SELECT School Name
    FROM frpm
    WHERE County Name = 'Alameda' AND
          Free Meal Count (K-12) > 0
    Missing Schema Element(s):
    frpm.School Name, frpm.Free Meal Count (K-12)
    Discussion: Although the column Free Meal Count (K-12) is semantically aligned with the
    phrase “eligible for free meals,” the model failed to retrieve it. This reflects a breakdown in
    recognizing direct relevance from natural language cues.


                                                   30
Example: Schema Name Discrepancy (QID: 141)

DB: financial
Question: Which districts have transactions greater than $10,000 in 1997?

Gold Schema:
trans.date, trans.amount, account.account_id, client.district_id, district.A3

Retrieved Schema (Bidirectional):
trans.date,         trans.amount,             trans.balance,           account.account_id,
client.district_id

Gold SQL:
SELECT DISTINCT T4.A3
FROM trans AS T1
JOIN account AS T2 ON T1.account_id = T2.account_id
JOIN client AS T3 ON T2.account_id = T3.account_id
JOIN district AS T4 ON T3.district_id = T4.district_id
WHERE T1.date LIKE '1997%' AND T1.amount > 10000
Missing Schema Element(s):
district.A3
Discussion: The model fails to retrieve column district.A3 due to casing and contextual
mismatch, despite it being critical to map district names.

Example: Missed Implicit Table Context (QID: 711)

DB: student_club
Question: Which zip codes have the most active members?

Gold Schema:
member.zip, attendance.link_to_member

Retrieved Schema (Bidirectional):
member.zip, member.position, member.link_to_major

Gold SQL:
SELECT zip, COUNT(*)
FROM attendance
JOIN member ON attendance.link_to_member = member.member_id
GROUP BY zip
ORDER BY COUNT(*) DESC
Missing Schema Element(s):
attendance.link_to_member
Discussion: The attendance table is crucial to link membership activity but was not retrieved,
likely because it was not explicitly referenced in the question.




                                             31

