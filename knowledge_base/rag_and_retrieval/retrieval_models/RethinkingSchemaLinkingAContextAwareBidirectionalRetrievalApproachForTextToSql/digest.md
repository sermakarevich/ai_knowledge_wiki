> [[index|Wiki]] | [[summary|Summary]]

# Rethinking Schema Linking: A Context-Aware Bidirectional Retrieval Approach for Text-to-SQL — Digest

## 1. [[wiki/01-rethinking-schema-linking-bidirectional|Rethinking Schema Linking: A Context-Aware Bidirectional Retrieval Approach]]

**In one sentence:** The paper reframes schema linking as a standalone retrieval problem and proposes a context-aware bidirectional framework — table-first→column selection plus column-first→table selection, augmented by question decomposition, keyword/keyphrase extraction, and value identification — that improves schema recall, reduces false positives, and narrows the full-vs-perfect-schema performance gap by 50% without query refinement.

- Schema linking is defined as aligning natural-language questions with database schema elements and is framed as a critical yet underexplored, standalone component of Text-to-SQL.
- Using the full schema introduces irrelevant context, increases token overhead, and leads to hallucinations that reduce execution accuracy, establishing a practical lower bound on performance.
- Using a perfect schema containing only necessary tables and columns yields significantly higher accuracy and serves as an upper bound; the paper asks whether it can be closely approximated by efficient high-recall, low-false-positive retrieval without downstream SQL correction.
- The proposed framework combines two complementary strategies: table-first retrieval followed by column selection, and column-first retrieval followed by table selection.
- Retrieval is augmented with question decomposition, keyword extraction, keyphrase extraction, and value identification — techniques previously used for SQL generation, here hypothesized to guide more accurate and compact schema representations.
- Evaluations on BIRD and Spider show significantly improved schema recall with reduced false positives, with SQL generation on retrieved schema outperforming full-schema baselines and approaching oracle performance.
- Unlike CHESS, which achieves strong results but depends on multiple LLM calls for schema retrieval and is computationally expensive, the method narrows the full-vs-perfect gap by 50% without requiring query refinement.

## 2. [[wiki/02-evaluations-state-of-the-art-schema|Extensive Evaluations on State-of-the-Art Schema Linking]]

**In one sentence:** Extensive evaluations on state-of-the-art Text-to-SQL benchmarks show the proposed bidirectional table-first plus column-first retrieval framework improves schema recall while minimizing irrelevant context, outperforming full-schema baselines and approaching oracle performance without post-hoc query refinement.

- Evaluations on state-of-the-art Text-to-SQL benchmarks show the method "consistently improves schema recall while minimizing irrelevant context."
- SQL generation using the retrieved schema "outperforms full-schema baselines and approaches oracle performance without requiring post-hoc query refinement."
- The framework integrates "table-first and column-first strategies to improve schema linking recall while reducing false positives."
- Augmentation via "question decomposition, keyword extraction, and condition parsing" is used to improve contextual grounding and retrieval precision.
- Treating schema linking "as a standalone task leads to significant gains in SQL generation accuracy and efficiency, even in zero-shot settings without downstream query refinement."
- Extensive experiments on "challenging datasets such as BIRD" show retrieved schema outperforms full-schema baselines and "closely approximates oracle-level performance with reduced computational overhead."
- Figure 2 illustrates refinement via "both table-first and column-first strategies, resulting in more accurate schema retrieval."

## 3. [[wiki/03-paraphrasing-linguistic-variation-related-work|Paraphrasing Brittleness, Related Work, and Bidirectional Linking Method]]

**In one sentence:** The chunk argues exact-match linking is brittle against paraphrasing so semantic-enhanced, LLM-era pruning/augmentation methods arose, yet many remain tightly coupled or costly, motivating a two-stage Question Augmentation plus table-first/column-first bidirectional linking with union-based schema merging.

- Semantic-enhanced approaches such as ISESL-SQL (Huang et al., 2022) construct schema-linking graphs capturing deeper relationships between question tokens and schema elements.
- Maamari et al. (2024) argue well-reasoned LLMs may implicitly perform schema linking when the full schema fits the context window, but this increases computational cost and risk of including irrelevant schema elements that degrade query accuracy (Li et al., 2024; Maamari et al., 2024; Cao et al., 2024).
- Schema-pruning methods SQL-to-Schema (Yang et al., 2024) and RSL-SQL (Cao et al., 2024) generate SQL over the full schema then backtrace required tables and columns to build a reduced schema context.
- Tightly coupled or two-stage alternatives include Kothyari et al. (2023) retrieval with hallucinated schema elements plus candidate reranking, DTS-SQL (Pourreza and Rafiei, 2024b) separating linking and generation through two-stage fine-tuning, and MSc-SQL (Gorti et al., 2025) critiquing multiple sampled SQL outputs with execution feedback and metadata so small open-source models can rival larger closed ones.
- Robust-linking variants include RSL-SQL combining bidirectional attention with partial query execution to validate schema selections, Solid-SQL (Liu et al., 2025) using structured similarity-based in-context retrieval, and TA-SQL (Qu et al., 2024) using Task Alignment to reduce hallucinations by drawing on similar tasks.
- Many prior methods either tightly couple schema linking with SQL generation or require extensive LLM calls, as in CHESS (Talaei et al., 2024), which reduces interpretability and scalability (Chung et al., 2025; Dong et al., 2023).
- The proposed methodology has two primary stages — Question Augmentation and Bidirectional Schema Linking (Figure 2) — where both table-first and column-first pathways are guided by the same enriched query and each follows a two-stage LLM refinement that reduces reliance on over-specified or hallucinated context.
- Schema merging performs a union over tables from both directions and aggregates corresponding columns, stated as designed to "maximize recall without compromising precision."

## 4. [[wiki/04-schema-merging-minimizing-inclusion|Schema Merging and Experimental Setup: Minimizing Inclusion of Irrelevant Fields]]

**In one sentence:** Hybrid merging produces a compact, semantically rich, query-grounded schema subset validated through two independent reasoning paths, evaluated with Recall/FPR and execution accuracy on BIRD and Spider under Full, Perfect, and Retrieved schema settings.

- Hybrid merging excludes irrelevant fields while minimizing inclusion of them, yielding a context-aware, task-specific schema view that is both compact and semantically rich.
- The merged schema balances exhaustive full-schema coverage against gold/oracle minimalism, described as an effective middle ground that significantly improves SQL generation quality.
- Only schema elements grounded in query semantics and validated through two independent reasoning paths are preserved, enhancing robustness and interpretability.
- Operating on the tailored schema subset aligned with user intent reduces computational overhead during SQL generation.
- Schema retrieval is evaluated with Recall and False Positive Rate (FPR), using the sqlglot library to extract referenced tables and columns from ground-truth SQL as gold elements.
- SQL generation is assessed under three settings — Full Schema (entire database schema, no filtering), Perfect Schema (only gold elements, oracle upper bound), and Retrieved Schema (bidirectional framework subset) — reporting Execution Accuracy (EX) with only a single response per LLM call.
- Datasets are BIRD development set (1,534 text-to-SQL pairs across 11 databases; full dataset 95 real-world databases from 37 domains, testing execution correctness and implicit reasoning) and Spider development set (1,034 examples spanning 20 complex databases; full dataset 10K questions across 200 databases, emphasizing compositional generalization).
- Implementation uses four LLMs — GPT-4o-mini (G), DeepSeek-Chat (D), Qwen-2.5-7B-Instruct (Q), and Gemini-2.0-Flash (M) — with schema linking and SQL generation in two stages using structured instructions and augmented query context, code at https://github.com/mahadi-nahid/BiSchemaLink.

## 5. [[wiki/05-schema-linking-recall-fpr-results|Schema-Linking Recall vs False-Positive Rate Results]]

**In one sentence:** The bidirectional schema-linking framework achieves competitive recall (92.91% with Gemini-2.0-flash, 91.56% with DeepSeek) while drastically reducing false-positive rate (25.75% and 19.04% respectively), and its retrieved schema consistently outperforms the full-schema baseline on zero-shot execution accuracy.

- On BIRD-Dev, Ours (G) reaches 90.60% recall at 25.29% FPR, Ours (M) 92.91% at 25.75%, Ours (D) 91.56% at 19.04%, and Ours (Q) 85.45% at 33.69%.
- Prior work shows a recurring recall–FPR trade-off: CHESS has the highest recall (97.12%) but 30.57% FPR, while RSL-SQL has 93.28% recall but 68.23% FPR.
- High-recall baselines with high FPR over-include irrelevant schema components, inflating prompt size, introducing unnecessary context, and degrading SQL accuracy by increasing hallucination likelihood.
- A lower FPR means fewer irrelevant columns and tables in the prompt, leading to improved interpretability, lower token usage, and more accurate SQL generation.
- Retrieved schema consistently outperforms full schema on zero-shot execution accuracy: GPT-4o-mini 51.11% (+5.41%), Gemini-2.0-flash 57.86% (+5.77%), DeepSeek 56.80% (+3.00%), Qwen-2.5-7B 40.16% (+3.03%).
- The gains close approximately 50% of the gap between the full-schema baseline and the oracle (perfect schema) for GPT-4o-mini and Gemini-2.0-flash, without any SQL query fixing or correction strategies.
- Qwen-2.5-7B-Instruct performs relatively lower because as a smaller model it has limited generalization and reasoning capacity, weaker schema-linking capabilities, and greater sensitivity to prompt design.

## 6. [[wiki/06-comparison-with-other-models|Comparison with Other Models (Table 3)]]

**In one sentence:** Our single-response bidirectional schema-linking approach matches strong zero-shot baselines on BIRD execution accuracy without any query fixing, refinement, or self-consistency, and its retrieved schema works as a drop-in module that improves DIN-SQL and MCS-SQL.

- On the BIRD development set, zero-shot execution accuracy (EX) for our variants is 51.1% with GPT-4o-mini (G), 57.8% with Gemini-2.0-flash (M), 56.8% with DeepSeek-chat (D), and 40.1% with Qwen-2.5-7B (Q).
- This is described as on par with strong baselines such as E-SQL (56.6% with GPT-4o-mini) and Solid-SQL (58.9% with GPT-4o-mini).
- The critical difference claimed is that our framework does not incorporate any SQL query fixing, refinement, or self-consistency techniques during SQL generation.
- Most existing methods are said to depend on post-generation correction pipelines to boost execution accuracy, with starred (*) baselines in Table 3 employing query refinement, fixing, or self-consistency.
- In contrast, our approach evaluates a single response from the LLM without multi-response selection, self-correction, or query-fixing strategies.
- Plug-in experiments replace each model's default schema-linking component with our retrieved schema while keeping all other components unchanged.
- As a drop-in module, our schema improves DIN-SQL from 50.6% to 55.4% and MCS-SQL from 52.8% to 54.7% execution accuracy on BIRD.

## 7. [[wiki/07-inference-cost-comparison|Table 7: Comparison of Inference Cost]]

**In one sentence:** On BIRD the authors' framework uses just 6 LLM calls, 10.5k tokens per sample, and 2.6 seconds latency versus a competing method's 300k+ tokens per query and ~47 seconds latency, presenting this as a practical efficiency–performance trade-off supporting scalability and deployability.

- Table 7 compares inference cost on the BIRD dataset along three dimensions: number of LLM calls, tokens, and latency.
- The authors report their framework uses just 6 LLM calls per sample.
- The authors report their framework uses 10.5k tokens per sample.
- The authors report their framework has a latency of 2.6 seconds.
- The contrasted costly approach uses "over 300k tokens per query" with "latency close to 47 seconds".
- The authors frame their result as "a balanced trade-off" / "a practical compromise between efficiency and performance".
- The authors state this analysis "strengthens the case for the scalability and deployability of our system in real-world applications".
- The chunk's Limitations note concedes the framework still "requires multiple LLM calls, which can increase latency and computational costs compared to single-pass retrieval methods", while reducing token usage versus full-schema settings.

## 8. [[wiki/08-references-text-to-sql-translation|References — Text-to-SQL Translation Proceedings Segment]]

**In one sentence:** This chunk is a bibliography segment listing text-to-SQL, schema-linking, LLM, and long-context references cited on pages 10–11, with full venue, page, and preprint details but no argumentative claims.

- The chunk contains only bibliographic entries on pages 10–11, not methods, results, or discussion.
- It cites Hong et al. 2025, "Next-generation database interfaces: A survey of llm-based text-to-SQL," Preprint, arXiv:2406.08426.
- It cites Huang et al. 2022 on semantic-enhanced parsing via iteratively learning a schema-linking graph, KDD, pages 3786–3794.
- It cites Hui et al. 2024, "Qwen2.5-coder technical report," Preprint, arXiv:2409.12186, and OpenAI et al. 2024, "Gpt-4o system card," Preprint, arXiv:2410.21276.
- It cites schema-linking-focused works: Kothyari et al. 2023 CRUSH4SQL (EMNLP, pages 14054–14066), Lei et al. 2020 on re-examining schema linking (EMNLP, pages 6943–6954), Liu et al. Solid-SQL (arXiv:2412.12522 and COLING, pages 9793–9803), Maamari et al. 2024 on "The death of schema linking?", and Wang and Liu 2025 LinkAlign, arXiv:2503.18596.
- It cites long-context and table-reasoning works: Liu et al. 2024b "Lost in the middle" (TACL, 12:157–173), Laban et al. 2024 "Summary of a haystack" (EMNLP, pages 9885–9903), Nahid and Rafiei 2024a NormTab (EMNLP Findings, pages 3569–3585) and 2024b TabSQLify (NAACL, pages 5725–5737), plus Lee et al. 2025 MCS-SQL (COLING, pages 337–353).
- It cites large-scale benchmark and survey works: Li et al. 2023/2024 "Can llm already serve as a database interface? a big bench for large-scale database grounded text-to-sqls" (Advances in Neural Information Processing Systems, 36) and Liu et al. 2024c "A survey of nl2sql with large language models," Preprint, arXiv:2408.05109.

## 9. [[wiki/09-references-pourreza-li-sun|References — Pourreza / Li / Sun Segment and Spider Appendix Results]]

**In one sentence:** This chunk is a bibliography segment naming Pourreza, Li, Sun and related Text-to-SQL works together with Appendix A reporting bidirectional schema-linking recall, retention, and zero-shot execution accuracy on Spider dev.

- The chunk lists CHASE-SQL as "Multi-path reasoning and preference optimized candidate selection in text-to-sql" by Pourreza et al. 2024, preprint arXiv:2410.01943.
- The chunk lists DIN-SQL (NeurIPS 36, 2024a) and DTS-SQL (EMNLP 2024 Findings, pages 8212–8220, 2024b) by Pourreza and collaborators as decomposed text-to-SQL approaches.
- On Spider dev, Bidirectional recall (SLR) ranges from 86.19% to 92.55% across models, with false-positive rates from 22.04% to 34.58% depending on variant (Table 8).
- Removing either Table-First or Column-First changes retrieval dynamics: Table-First improves coverage while Column-First fine-tunes precision via attribute-level cues, though the impact is described as modest on Spider which is less complex than BIRD.
- Schema reduction on Spider retains about 50–55% of tables and 71–81% of columns for Bidirectional variants, versus 54.57% tables and 79.93% columns for Perfect Schema (Table 9); e.g. DeepSeek Bidirectional retains 50.35% tables and 71.88% columns.
- Retrieved-schema zero-shot execution accuracy on Spider dev beats Full Schema overall for all tested LLMs: GPT-4o-mini 65.7 vs 64.5 (+1.2), Gemini-2.0-flash 70.6 vs 67.7 (+2.9), DeepSeek 67.6 vs 66.3 (+1.3), achieved without post-generation query correction (Table 10).
- Limited Spider gains are attributed to Spider queries focusing on well-defined, simpler database contexts, reducing the benefit of schema filtering; the study also notes distinct sample column values significantly boosted linking versus sample rows/values.

## 10. [[wiki/10-zero-shot-execution-accuracy|Zero-Shot Execution Accuracy Breakdown (Table 10 and Surrounding Appendix Tables)]]

**In one sentence:** This chunk's Table 10 caption promises a Spider-Dev zero-shot execution-accuracy breakdown by hardness (Easy/Medium/Hard/Extra Hard) for full vs. oracle vs. retrieved schema with a delta-over-Full-Schema column, but its body rows are missing/garbled and the readable text instead gives Table 11 zero-shot baselines, Table 12 value-sampling results, Table 13 bidirectional table-retrieval ablations, Table 14 error distribution, implementation details, and Table 15 augmentation quality.

- Table 10 is defined only by its caption in the chunk: Spider-Dev zero-shot execution accuracy split by Easy, Medium, Hard, Extra Hard, comparing full schema vs. perfect (oracle) schema vs. retrieved schema, with a "∆ (↑↓)" column for total-accuracy improvement over Full Schema — no Table 10 numeric rows are legible.
- Table 11 reports Spider-dev zero-shot EX (%): GPT-4 baseline (Pourreza and Rafiei, 2024a, GPT-4) 64.9, ChatGPT (GPT-3.5-turbo) 60.1, Ours(G) (GPT-4o-mini) 65.7, Ours(M) (Gemini-2.0-flash) 70.6, Ours(D) (DeepSeek-chat) 67.6.
- Table 12 shows distinct sample column values achieve the best schema-linking recall on BIRD at SLR 90.60% with FPR 25.29%, versus sample column values 86.67% / 22.89% and sample rows 82.34% / 30.12%.
- The chunk argues sample rows hurt because "the linear representation of rows makes it difficult for the large language model (LLM) to correctly identify column values," while plain sample column values "may also include redundant values," and distinct values "help reduce redundancy and improve schema linking accuracy."
- Table 13 shows the full bidirectional strategy achieves the highest recall on both datasets across all models (e.g., Bidirectional (G) 97.56 BIRD / 95.29 Spider; (M) 97.22 / 95.87; (D) 96.82 / 99.66; (Q) 94.88 / 91.67), with ablating table-first or column-first causing drops, particularly on BIRD (e.g., Qwen w/o Table First falls to 88.15 BIRD).
- Table 14 error distribution on BIRD retrieval failures is: Missed Explicit Column 37%, Name Mismatch 33%, Partial Match Missed 23%, Missed Implicit Table Context 3%, Missed Implicit Column Context 2%, Ambiguous Numerical Reference 2%.
- Implementation uses four LLMs — gpt-4o-mini, DeepSeek-chat, Qwen-2.5-7B-Instruct, gemini-2.0-flash — via APIs at temperature 0.3 "to ensure output consistency and minimize randomness," and manual evaluation of 100 BIRD augmentation examples finds ~82% useful subquestions and 81% schema-aligned keywords (14% redundant/vague, 4% unhelpful; 14% generic keywords, 5% hallucinated).

## 11. [[wiki/11-prompt-design-method|Deliberately Minimal Prompt Design, Formulation, and Bidirectional Rationale]]

**In one sentence:** The authors keep prompts deliberately minimal and zero-shot to isolate the schema-linking contribution, sanitize sensitive tokens, and formalize linking as table-first plus column-first retrieval merged into S*.

- Prompt design is deliberately kept minimal to isolate the true impact of the schema-linking strategy independent of prompt-engineering optimizations.
- All prompts use zero-shot formats with schema metadata and question context passed in compact structured JSON to maximize effectiveness within model context-length limits.
- While using Gemini 2.0-flash, prompts containing sensitive tokens such as URLs or website links in sample column values often triggered refusals on safety/content-policy grounds.
- The fix is a sanitization strategy that automatically removes such tokens from sample values before prompting, preserving semantic intent and smooth generation.
- Formulation defines schema as `S = {(t, c) | t in T, c in Att(t)}` with objective to identify minimal relevant subset `S*` for question Q, via table subset `T*` and column subset `C*`.
- Final retrieved schema is defined as `{(t, c) | t in T*, c in Att(t)} union C*`, computed by Algorithm 1 in four steps: question augmentation, table-first filter, column-first filter, then merge.
- Table-First is justified as a high-precision early filter for broad entity references (e.g., "books" -> Books table) yielding token efficiency, disambiguation, and computational savings.
- Column-First is justified for attribute-driven queries (e.g., "highest average rating") to recover implicit tables, resolve generic/overlapping table names like "data_log" vs "event_log", and improve recall, with decoupling giving error isolation and interpretability.

## 12. [[wiki/12-intermediate-outputs-inspection|Union-Based Schema Merging With Inspectable Intermediate Outputs]]

**In one sentence:** The chunk argues that merging Table-First and Column-First candidates by union maximizes recall while staying compact, and that the modular, inspectable design generalizes across diverse schemas.

- Union-based merging forms the final reduced schema from table and column candidates obtained from both retrieval directions.
- The union design is grounded in recall maximization, since each direction may recover different subsets of relevant schema elements.
- In complex queries with implicit joins or indirect references, one strategy may detect a critical table or column missed by the other, so union combines their strengths.
- Table-First might omit columns whose table context is unclear, while Column-First might miss tables whose columns lack distinctive values.
- Because each direction already applies focused filtering, their union remains significantly smaller than the full schema while approximating the perfect schema.
- Union is straightforward to implement and incurs negligible extra cost compared to re-invoking the LLM, requiring no downstream correction in the chunk's claim.
- The modular framework is claimed to adapt from narrow tables with many columns to wide schemas with few tables, and intermediate outputs can be inspected to diagnose linking failures.

## 13. [[wiki/13-binary-linking-classifiers|Binary Linking Classifiers and Schema-Linking Examples]]

**In one sentence:** The chunk contrasts scalable classifier/multi-phase linking, LLM reasoning and multi-agent prompting approaches, Spider/BIRD benchmarks and surveys, and three bidirectional retrieval examples showing when table-first, column-first, or their union recovers the gold schema.

- Binary linking classifiers allow the approach to scale to large databases, and Wang and Liu (2025) introduce LinkAlign, a multi-phase schema linking approach for multi-database settings using multi-round retrieval with context-aware ranking plus column-level semantics and query decomposition, improving linking on BIRD.
- Reasoning-focused work includes Zhai et al. (2025) ExCoT combining Chain-of-Thought with off-policy and on-policy direct preference optimization using only execution feedback, Dai et al. (2025) READ-SQL decomposing queries into clauses/sub-SQLs with a READER module for training-data construction and post-hoc self-correction, and Stoisser et al. (2025) two-phase RL that mimics SQL queries then fine-tunes for execution correctness.
- E-SQL (Caferoğlu and Özgür Ulusoy, 2025) enriches questions with schema context for direct alignment while RSL-SQL (Cao et al., 2024) uses partial query execution to validate links, but Maamari et al. (2024) question whether explicit linking is still needed — countered by practical Spider/BIRD evaluations where omitting linking causes drops from hallucinations or misinterpretation in complex schemas (Li et al., 2024).
- LLM-era prompting shifted toward in-context and retrieval-based prompting: MCS-SQL (Lee et al., 2025) uses multiple prompts and multiple-choice ranking, Solid-SQL (Liu et al., 2024a) combines schema-aware prompting with retrieval, CHESS (Talaei et al., 2024) incrementally refines prompts at the cost of many LLM calls, and MAC-SQL (Wang et al., 2024) uses collaborating agents reasoning jointly over query elements.
- Spider (Yu et al., 2018) spans 200 databases across domains with unseen test schemas requiring generalization beyond memorization, while BIRD (Li et al., 2023) has over 12,000 examples with 95 large databases, noisy text fields, and long context windows emphasizing schema selection, ambiguity resolution, and execution grounding.
- Example 1 (Q-1297, thrombosis_prediction, moderate): gold schema is Examination [ID, KCT], Patient [ID], Laboratory [ID, T-CHO]; table-first and bidirectional retrieve all three tables while column-first misses Patient [ID], showing table-first high-level understanding compensating for missing low-level column clues.
- Example 2 (Q-271, toxicology, simple): table-first yields Atom [atom_id, element], Bond [bond_id], Connected [bond_id, atom_id, atom_id2] and column-first yields Atom [atom_id, molecule_id, element], Bond [bond_id, molecule_id], whose union (bidirectional) adds molecule_id columns alongside the Connected table to match gold Connected [bond_id, atom_id2, atom_id] plus Atom [element, atom_id].
- Example 3 (Q-291, toxicology, simple): gold Molecule [molecule_id, label] for counting carcinogenic compounds; table-first returns only Molecule [label] while column-first and bidirectional recover Molecule [molecule_id, label], showing fine-grained column relevance capturing the implicit identifier column needed for SQL construction.

## 14. [[wiki/14-prompt-templates-appendix|Prompt Templates Appendix (Section G)]]

**In one sentence:** The appendix publishes the LLM prompt templates for question augmentation (decomposition, keyword extraction), table/column retrieval, and SQL generation, designed with structured inputs, examples, and JSON outputs to ensure consistency, high recall, and reproducibility.

- The templates cover question augmentation, table and column retrieval, and final SQL query generation, with both schema-retrieval and SQL-generation designs included for reproducibility.
- Column Retrieval Prompt takes schema dict, original question, subquestions, keywords/keyphrases, and optional hint, and instructs high-recall selection of columns for filtering, joining, or computing results.
- Table Retrieval Prompt takes the same augmented inputs and instructs selection of any possibly relevant table with all its columns, even when relevance is uncertain, to ensure high recall.
- Both retrieval prompts require a JSON object with a "chain of thought reasoning" field plus table-name keys mapped to column lists, caution about foreign keys, and no markdown "json tag, only JSON output.
- SQL Generation Prompt frames the model as a data science expert generating a valid SQLite query, with schema (tables, columns, primary/foreign keys, column examples), augmented question info, hint/evidence, and output format `{ "SQL": "..." }`.
- Question Decomposition Prompt breaks a question into single-aspect subquestions (identifying data, filtering, calculating), illustrated by a 2023-revenue example (3 subquestions) and a New York departments/employees example (2 subquestions), output as `{"Subquestions": [...]}`.
- Keyword and Keyphrase Extraction Prompt extracts keywords, keyphrases, and named entities from question plus hint into `{"keywords": [...]}`, preserving original phrasing, for use in guiding schema retrieval.

## 15. [[wiki/15-gold-schema-example|Gold Schema Failure Examples: frpm, financial, and student_club]]

**In one sentence:** Three bidirectional-retrieval failure cases show the model missing critical gold-schema elements — frpm `School Name` and `Free Meal Count (K-12)`, financial `district.A3`, and student_club `attendance.link_to_member` — despite their necessity for the gold SQL.

- In the frpm case, gold schema requires `frpm.School Name`, `frpm.County Name`, `frpm.Free Meal Count (K-12)`, and `frpm.Enrollment (K-12)`, but bidirectional retrieval returns only `frpm.County Name`, `frpm.Enrollment (K-12)`, and `frpm.CDSCode`.
- The frpm gold SQL is `SELECT School Name FROM frpm WHERE County Name = 'Alameda' AND Free Meal Count (K-12) > 0`, and the missing elements are `frpm.School Name` and `frpm.Free Meal Count (K-12)`.
- The frpm discussion attributes the miss to a breakdown in recognizing direct relevance, noting that `Free Meal Count (K-12)` is semantically aligned with the phrase "eligible for free meals" yet was not retrieved.
- In QID 141 (DB: financial), the question asks which districts have transactions greater than $10,000 in 1997, with gold schema `trans.date, trans.amount, account.account_id, client.district_id, district.A3`.
- In QID 141, bidirectional retrieval returns `trans.date, trans.amount, trans.balance, account.account_id, client.district_id` and misses `district.A3`, which the discussion says is critical to map district names, blaming casing and contextual mismatch.
- In QID 711 (DB: student_club), the question asks which zip codes have the most active members, with gold schema `member.zip, attendance.link_to_member` and gold SQL grouping `zip` with `COUNT(*)` from a `member`-`attendance` join ordered by `COUNT(*) DESC`.
- In QID 711, bidirectional retrieval returns `member.zip, member.position, member.link_to_major` and misses `attendance.link_to_member`, which the discussion calls crucial to link membership activity but not explicitly referenced in the question.

## The argument in five moves

1. Schema linking is isolated as a standalone retrieval bottleneck where full schemas cause hallucinations and token overhead while perfect schemas bound the achievable gain.
2. Question augmentation plus complementary table-first and column-first two-stage retrieval, merged by union, is proposed to maximize recall without sacrificing precision.
3. BIRD and Spider evaluations show competitive recall with sharply lower false-positive rates, closing roughly half the full-vs-perfect execution-accuracy gap in zero-shot single-response generation without correction.
4. The retrieved schema matches strong baselines without fixing or self-consistency, works as a drop-in improvement for other models, and costs far less than multi-call alternatives while ablations, value-sampling, and prompt-design choices explain the gains.
5. Worked examples, error distributions, and gold-schema failure cases delimit the limits — explicit-column misses, name mismatches, and implicit-context gaps — motivating adaptive single-path retrieval and more robust matching.
