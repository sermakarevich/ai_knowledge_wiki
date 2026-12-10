[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Binary Linking Classifiers and Schema-Linking Examples
**In one sentence:** The chunk contrasts scalable classifier/multi-phase linking, LLM reasoning and multi-agent prompting approaches, Spider/BIRD benchmarks and surveys, and three bidirectional retrieval examples showing when table-first, column-first, or their union recovers the gold schema.
## Key points
- Binary linking classifiers allow the approach to scale to large databases, and Wang and Liu (2025) introduce LinkAlign, a multi-phase schema linking approach for multi-database settings using multi-round retrieval with context-aware ranking plus column-level semantics and query decomposition, improving linking on BIRD.
- Reasoning-focused work includes Zhai et al. (2025) ExCoT combining Chain-of-Thought with off-policy and on-policy direct preference optimization using only execution feedback, Dai et al. (2025) READ-SQL decomposing queries into clauses/sub-SQLs with a READER module for training-data construction and post-hoc self-correction, and Stoisser et al. (2025) two-phase RL that mimics SQL queries then fine-tunes for execution correctness.
- E-SQL (Caferoğlu and Özgür Ulusoy, 2025) enriches questions with schema context for direct alignment while RSL-SQL (Cao et al., 2024) uses partial query execution to validate links, but Maamari et al. (2024) question whether explicit linking is still needed — countered by practical Spider/BIRD evaluations where omitting linking causes drops from hallucinations or misinterpretation in complex schemas (Li et al., 2024).
- LLM-era prompting shifted toward in-context and retrieval-based prompting: MCS-SQL (Lee et al., 2025) uses multiple prompts and multiple-choice ranking, Solid-SQL (Liu et al., 2024a) combines schema-aware prompting with retrieval, CHESS (Talaei et al., 2024) incrementally refines prompts at the cost of many LLM calls, and MAC-SQL (Wang et al., 2024) uses collaborating agents reasoning jointly over query elements.
- Spider (Yu et al., 2018) spans 200 databases across domains with unseen test schemas requiring generalization beyond memorization, while BIRD (Li et al., 2023) has over 12,000 examples with 95 large databases, noisy text fields, and long context windows emphasizing schema selection, ambiguity resolution, and execution grounding.
- Example 1 (Q-1297, thrombosis_prediction, moderate): gold schema is Examination [ID, KCT], Patient [ID], Laboratory [ID, T-CHO]; table-first and bidirectional retrieve all three tables while column-first misses Patient [ID], showing table-first high-level understanding compensating for missing low-level column clues.
- Example 2 (Q-271, toxicology, simple): table-first yields Atom [atom_id, element], Bond [bond_id], Connected [bond_id, atom_id, atom_id2] and column-first yields Atom [atom_id, molecule_id, element], Bond [bond_id, molecule_id], whose union (bidirectional) adds molecule_id columns alongside the Connected table to match gold Connected [bond_id, atom_id2, atom_id] plus Atom [element, atom_id].
- Example 3 (Q-291, toxicology, simple): gold Molecule [molecule_id, label] for counting carcinogenic compounds; table-first returns only Molecule [label] while column-first and bidirectional recover Molecule [molecule_id, label], showing fine-grained column relevance capturing the implicit identifier column needed for SQL construction.
---
## Scalability and multi-phase linking
**Covers:** pp. 18 fragment — binary classifiers / LinkAlign

| Claim | Detail as stated |
|---|---|
| Binary linking classifiers | "binary linking classifiers allow it to scale to large databases" |
| LinkAlign (Wang and Liu, 2025) | "a multi-phase schema linking approach for multi-database settings" |
| LinkAlign mechanism | "uses multi-round retrieval with context-aware ranking and enhances retrieved schemas using column-level semantics and query decomposition" |
| LinkAlign result | "significantly improving linking performance in real-world applications like BIRD" |

## Reasoning and robustness in Text-to-SQL
**Covers:** pp. 18–19 — ExCoT, READ-SQL, table-reasoning RL, E-SQL/RSL-SQL, linking-necessity debate

- Zhai et al. (2025) propose ExCoT, "a framework that combines Chain-of-Thought (CoT) reasoning with off-policy and on-policy direct preference optimization (DPO)"; "Rather than relying on ground truth SQL queries, ExCoT uses only execution feedback to fine-tune models, enabling performance improvements in weak supervision setups."
- "Dai et al. (2025) present READ-SQL, a reasoning path decomposer that breaks SQL queries into clauses and sub-SQLs. The READER module is used for both training data construction and post-hoc self-correction, improving confidence estimation and clause-level accuracy."
- "Stoisser et al. (2025) introduce a reinforcement learning approach for training LLMs to reason over tables via SQL supervision. Their two-phase method first trains models to mimic SQL queries and then fine-tunes them to maximize execution correctness, showing that SQL generation can serve as a proxy for teaching tabular reasoning."
- "Approaches like E-SQL (Caferoğlu and Özgür Ulusoy, 2025) enrich questions with schema context to enable direct alignment, while RSL-SQL (Cao et al., 2024) utilizes partial query execution to validate links and improve robustness."
- Debate: "Maamari et al. (Maamari et al., 2024) question whether schema linking is still needed when using well-reasoned LLMs, suggesting that modern models can infer the correct schema context from raw text." Counter-evidence: "practical evaluations (e.g., on Spider or BIRD) show that omitting schema linking can lead to performance drops due to hallucinations or misinterpretation in complex schemas (Li et al., 2024)."
- Positioning: "Our work is complementary: we treat schema linking as a standalone problem and evaluate its downstream impact on SQL generation under zero-shot settings."

## Retrieval-based prompting lineage
**Covers:** p. 18 — MCS-SQL, Solid-SQL, CHESS, MAC-SQL and this work's framing

- "The advent of LLMs shifted the paradigm toward in-context and retrieval-based prompting (Lee et al., 2025; Liu et al., 2025; Nahid and Rafiei, 2025)."
- "MCS-SQL (Lee et al., 2025) shows that using multiple prompts and multiple-choice ranking significantly improves accuracy by broadening the SQL generation search space."
- "Solid-SQL (Liu et al., 2024a) combines schema-aware prompting with retrieval strategies to improve robustness."
- "CHESS (Talaei et al., 2024) represents a multi-agent approach that incrementally refines prompts, demonstrating improved linking and execution performance but at the cost of many LLM calls."
- "MAC-SQL (Wang et al., 2024) follows a similar path with a collaborative framework involving multiple agents that reason jointly over query elements."
- "Our method in this work builds on these insights but introduces a more structured bidirectional schema linking framework that balances precision and recall."

## Benchmarks: BIRD and Spider
**Covers:** p. 19 — benchmark descriptions

| Benchmark | Exact numbers / properties as stated |
|---|---|
| Spider (Yu et al., 2018) | "a large-scale Text-to-SQL dataset that spans 200 databases across various domains"; "particularly challenging due to its use of unseen schemas in the test set, requiring models to generalize beyond memorization" |
| BIRD (Li et al., 2023) | "a benchmark tailored for large-scale, real-world database Text-to-SQL generation"; "includes over 12,000 examples with 95 large databases, noisy text fields, and long context windows"; "emphasizes schema selection, ambiguity resolution, and execution grounding, providing a comprehensive challenge for modern LLMs" |

## Surveys and applications
**Covers:** pp. 19–20 — surveys and structured-data applications

- "Zhu et al. (2024); Deng et al. (2022) provide an extensive review of LLM-enhanced Text-to-SQL systems, categorizing them into prompt-based, fine-tuned, pre-trained, and agent-based models."
- "Recent comprehensive survey by Hong et al. (2025) provides an in-depth overview of the rapidly evolving landscape of LLM-based text-to-SQL systems," covering "next-generation database interfaces," "advances in model architectures, training strategies, prompt engineering, and real-world applications."
- Applications claim: "Text-to-SQL systems, in particular, not only streamline querying of relational databases but also enable a wide range of structured data reasoning applications," including "table-based question answering, compositional reasoning, and data interpretation across diverse domains (Abhyankar et al., 2025; Nahid and Rafiei, 2024b; Zhang et al., 2023; Nahid and Rafiei, 2024a; Deng et al., 2022)."

## Appendix F — Schema Linking Examples
**Covers:** pp. 20–22, Figures 3–5 — three illustrative outputs with question augmentation, gold schema, and both retrieval directions

Intro verbatim: "We present three illustrative outputs from our schema linking framework to demonstrate how the method identifies relevant tables and columns for a given question (see Figure 3, 4 and 5)."

### Example 1: Effective Schema Retrieval Using Table-First Approach (Figure 3)
- Question-ID: 1297; DB-ID: thrombosis_prediction; Difficulty: moderate.
- Gold-Schema: `{'Examination': ['ID', 'KCT'], 'Patient': ['ID'], 'Laboratory': ['ID', 'T-CHO']}`.
- Original Question: "For the patients whose total cholesterol is higher than normal, how many of them have a negative measure of degree of coagulation?"
- Sub-questions: ["What is the normal range for total cholesterol?", "Which patients have total cholesterol higher than the normal range?", "What is the measure of degree of coagulation for each of those patients?", "How many of those patients have a negative measure of degree of coagulation?"]
- keywords and key-phrases: `['patients', 'total cholesterol', 'higher than normal', 'negative measure', 'degree of coagulation', 'T-CHO', '>= 250', 'KCT', '-']`.
- Tables First Schema: `{'Laboratory': ['ID', 'T-CHO'], 'Examination': ['ID', 'KCT'], 'Patient': ['ID']}`.
- Column First Schema: `{'Laboratory': ['ID', 'T-CHO'], 'Examination': ['ID', 'KCT']}`.
- Bidirectional Schema: `{'Laboratory': ['ID', 'T-CHO'], 'Examination': ['ID', 'KCT'], 'Patient': ['ID']}`.
- Caption verbatim: "In this example, the table-first strategy successfully retrieves the Patient table based on high-level query understanding, while the column-first direction overlooks it due to missing low-level column clues. The bidirectional approach resolves this by unifying both perspectives."

### Example 2: Both directions contributed (Figure 4)
- Question-ID: 271; DB-ID: toxicology; Difficulty: simple.
- Gold-Schema: `{'connected': ['bond_id', 'atom_id2', 'atom_id'], 'atom': ['element', 'atom_id']}`.
- Original Question: "Does bond id TR001_1_8 have both element of chlorine and carbon?"
- Sub-questions: ["What elements does bond id TR001_1_8 have?", "Does the list of elements for bond id TR001_1_8 include chlorine?", "Does the list of elements for bond id TR001_1_8 include carbon?"]
- keywords and key-phrases: `["bond id", "TR001_1_8", "chlorine", "carbon", "element", "cl", "c"]`.
- Tables First Schema: `{'Atom': ['atom_id', 'element'], 'Bond': ['bond_id'], 'Connected': ['bond_id', 'atom_id', 'atom_id2']}`.
- Column First Schema: `{'Atom': ['atom_id', 'molecule_id', 'element'], 'Bond': ['bond_id', 'molecule_id']}`.
- Bidirectional Schema: `{'Atom': ['molecule_id', 'element', 'atom_id'], 'Bond': ['bond_id', 'molecule_id'], 'Connected': ['bond_id', 'atom_id', 'atom_id2']}`.
- Caption verbatim: "Example illustrating how both table-first and column-first strategies contribute to accurate schema retrieval. For Question-ID 271 from the toxicology database, elements from both strategies complement each other to form the correct bidirectional schema, closely matching the gold schema and enabling precise SQL generation."

### Example 3: Column-First Advantage in Recovering Implicit Identifier Columns (Figure 5)
- Question-ID: 291; DB-ID: toxicology; Difficulty: simple.
- Gold-Schema: `{'molecule': ['molecule_id', 'label']}`.
- Original Question: "How many chemical compounds in the database are identified as carcinogenic."
- Sub-questions: ["What are the chemical compounds in the database?", "Which of those compounds are identified as carcinogenic?", "How many compounds are identified as carcinogenic?"]
- keywords and key-phrases: `["chemical compounds", "database", "carcinogenic", "label", "+", "molecules", "carcinogenic"]`.
- Tables First Schema: `{'Molecule': ['label']}`.
- Column First Schema: `{'Molecule': ['molecule_id', 'label']}`.
- Bidirectional Schema: `{'Molecule': ['label','molecule_id']}`.
- Caption verbatim: "In this example, the column-first strategy successfully includes the identifier column molecule_id, which the table-first strategy misses. This highlights how focusing on fine-grained column relevance can capture crucial schema elements for accurate SQL construction."
