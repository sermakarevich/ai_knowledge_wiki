> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Extensive Evaluations on State-of-the-Art Schema Linking
**In one sentence:** Extensive evaluations on state-of-the-art Text-to-SQL benchmarks show the proposed bidirectional table-first plus column-first retrieval framework improves schema recall while minimizing irrelevant context, outperforming full-schema baselines and approaching oracle performance without post-hoc query refinement.
## Key points
- Evaluations on state-of-the-art Text-to-SQL benchmarks show the method "consistently improves schema recall while minimizing irrelevant context."
- SQL generation using the retrieved schema "outperforms full-schema baselines and approaches oracle performance without requiring post-hoc query refinement."
- The framework integrates "table-first and column-first strategies to improve schema linking recall while reducing false positives."
- Augmentation via "question decomposition, keyword extraction, and condition parsing" is used to improve contextual grounding and retrieval precision.
- Treating schema linking "as a standalone task leads to significant gains in SQL generation accuracy and efficiency, even in zero-shot settings without downstream query refinement."
- Extensive experiments on "challenging datasets such as BIRD" show retrieved schema outperforms full-schema baselines and "closely approximates oracle-level performance with reduced computational overhead."
- Figure 2 illustrates refinement via "both table-first and column-first strategies, resulting in more accurate schema retrieval."
---
## Evaluation claims
**Covers:** Covers evaluation setup and claims on BIRD/Spider benchmarks for schema recall.

Verbatim claims from the chunk:

> "Our extensive evaluations on state-of-the-art Text-to-SQL benchmarks demonstrate that our method consistently improves schema recall while minimizing irrelevant context."

> "Moreover, SQL generation using our retrieved schema outperforms full-schema baselines and approaches oracle performance without requiring post-hoc query refinement."

## Contributions
**Covers:** Contributions (1)–(4) as listed in the chunk.

> "Our contributions can be summarized as follows: (1) We propose a novel bidirectional schema retrieval framework that integrates table-first and column-first strategies to improve schema linking recall while reducing false positives. (2) We enhance schema linking using augmentation techniques such as question decomposition, keyword extraction, and condition parsing to improve contextual grounding and retrieval precision. (3) We demonstrate that treating schema linking as a standalone task leads to significant gains in SQL generation accuracy and efficiency, even in zero-shot settings without downstream query refinement. (4) We conduct extensive experiments on challenging datasets such as BIRD, showing that our retrieved schema outperforms full-schema baselines and closely approximates oracle-level performance with reduced computational overhead."

## Related work — Text-to-SQL pipelines
**Covers:** Related Work section, Text-to-SQL Pipelines paragraph.

- Earlier Text-to-SQL models adopted modular pipelines, separating "schema linking, parsing, and SQL generation."
- "IRNet used intermediate representations (SemQL) to bridge NL queries and SQL forms (Liu et al., 2024c)."
- "Lei et al. (Lei et al., 2020) highlighted the crucial role of schema linking by providing a labeled corpus and showing that performance heavily depends on accurate linking."
- Several works enhanced traditional pipelines "through query decomposition and reasoning (Dong et al., 2023; Pourreza and Rafiei, 2024a; Talaei et al., 2024)."
- "DIN-SQL (Pourreza and Rafiei, 2024a) introduced self-correction and step-by-step reasoning with decomposed in-context learning."
- "CHASE-SQL (Pourreza et al., 2024) further extended this idea by combining multi-path reasoning and candidate reranking."
- Verbatim synthesis sentence: "These works laid the groundwork for understanding the interplay between schema linking and accurate SQL generation."

## Related work — Schema linking in Text-to-SQL
**Covers:** Related Work section, Schema Linking in Text-to-SQL paragraph.

- "Early models such as RAT-SQL incorporated schema linking into the encoder using relation-aware self-attention to model interactions between questions and schema components (Wang et al., 2020)."
- "SLSQL (Lei et al., 2020) demonstrated that schema linking alone, when done effectively using contextualized encoders, can yield strong results without complex decoding pipelines."
- Limitation noted: "traditional methods often relied on exact string matching, which is" [sentence truncated in chunk].

## Figure 2: Bidirectional schema linking illustration
**Covers:** Figure 2 diagram and caption.

Caption verbatim:

> "Figure 2: Illustration of our proposed Bidirectional Schema Linking Approach. The diagram provides a detailed overview of how our method effectively refines schema linking by leveraging both table-first and column-first strategies, resulting in more accurate schema retrieval and enhanced performance in Text-to-SQL tasks."

Diagram details present in the chunk:

- Example input: `question_id: 271`, question: "Does bond id TR001_1_8 have both element of chlorine and carbon?", `difficulty: simple`, `db_id: toxicology`.
- Question Augmentation — Decomposition `subquestions = ["What elements does bond id TR001_1_8 have?", "Does the list of elements for bond id TR001_1_8 include chlorine?", "Does the list of elements for bond id TR001_1_8 include carbon?"]`.
- Question Augmentation — Keywords and Keyphrase Extraction: `keywords = ["bondid", "TR001_1_8", "chlorine", "carbon", "element","cl","c"]`.
- DB Schema Extraction: `atom = [ "atom_id", "molecule_id", "element" ]`, `bond = [ "bond_id", "molecule_id", "bond_type" ]`, `connected = [ "atom_id", "atom_id2", "bond_id" ]`, `molecule = [ "molecule_id", "label" ]`.
- Table First Schema Linking path: Table Retrieval then Column Selection, e.g. `{'Atom': ['atom_id', 'element'], 'Bond': ['bond_id'], 'Connected': ['bond_id', 'atom_id','atom_id2']}`.
- Column First Schema Linking path: Column Retrieval then Table Selection, e.g. `{'Atom': ['atom_id', 'molecule_id', 'element'], 'Bond': ['bond_id', 'molecule_id']}`.
- Merge stages labeled Table Union and Column Aggregation yielding Final Retrieved Schema: `{'Atom': ['molecule_id', 'element', 'atom_id'], 'Bond': ['bond_id', 'molecule_id'], 'Connected': ['bond_id', 'atom_id2', 'atom_id']}`.
