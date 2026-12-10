[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Rethinking Schema Linking: A Context-Aware Bidirectional Retrieval Approach
**In one sentence:** The paper reframes schema linking as a standalone retrieval problem and proposes a context-aware bidirectional framework — table-first→column selection plus column-first→table selection, augmented by question decomposition, keyword/keyphrase extraction, and value identification — that improves schema recall, reduces false positives, and narrows the full-vs-perfect-schema performance gap by 50% without query refinement.
## Key points
- Schema linking is defined as aligning natural-language questions with database schema elements and is framed as a critical yet underexplored, standalone component of Text-to-SQL.
- Using the full schema introduces irrelevant context, increases token overhead, and leads to hallucinations that reduce execution accuracy, establishing a practical lower bound on performance.
- Using a perfect schema containing only necessary tables and columns yields significantly higher accuracy and serves as an upper bound; the paper asks whether it can be closely approximated by efficient high-recall, low-false-positive retrieval without downstream SQL correction.
- The proposed framework combines two complementary strategies: table-first retrieval followed by column selection, and column-first retrieval followed by table selection.
- Retrieval is augmented with question decomposition, keyword extraction, keyphrase extraction, and value identification — techniques previously used for SQL generation, here hypothesized to guide more accurate and compact schema representations.
- Evaluations on BIRD and Spider show significantly improved schema recall with reduced false positives, with SQL generation on retrieved schema outperforming full-schema baselines and approaching oracle performance.
- Unlike CHESS, which achieves strong results but depends on multiple LLM calls for schema retrieval and is computationally expensive, the method narrows the full-vs-perfect gap by 50% without requiring query refinement.
---
## Abstract
- Authors: Md Mahadi Hasan Nahid, Davood Rafiei (University of Alberta); Weiwei Zhang, Yong Zhang (Huawei Technologies Canada); arXiv:2510.14296v2 [cs.CL] 26 Jan 2026.
- Claim as stated: "we propose a context-aware bidirectional schema retrieval framework that treats schema linking as a standalone problem."
- Two strategies quoted: "table-first retrieval followed by column selection, and column-first retrieval followed by table selection."
- Augmentations quoted: "question decomposition, keyword extraction, and keyphrase extraction" (introduction adds "value identification").
- Reported outcomes: "significantly improves schema recall while reducing false positives"; "SQL generation using our retrieved schema consistently outperforms full-schema baselines and closely approaches oracle performance, all without requiring query refinement"; "narrows the performance gap between full and perfect schema settings by 50%."

## 1 Introduction — problem and framing
- Text-to-SQL translates natural-language questions into executable SQL so non-experts can query relational databases; despite LLM progress, the bottleneck remains identifying which schema parts are relevant to a question.
- Verbatim: "Schema linking—the process of aligning natural language questions with database schema elements—is a critical yet underexplored component of Text-to-SQL systems."
- Recent methods focus on SQL generation and neglect retrieval of relevant schema elements, which "can lead to hallucinations and execution failures."
- Full schema: "introduces irrelevant context, increases token overhead, and often leads to hallucinations—factors that collectively reduce execution accuracy" (citing Liu et al., 2024b; Laban et al., 2024).
- Existing gap-closing attempts via query refinement or post-generation filtering rarely tackle schema linking directly or aim for high-recall, accurate, efficient retrieval (citing Pourreza and Rafiei, 2024a; Talaei et al., 2024; Lee et al., 2025).
- CHESS (Talaei et al., 2024) noted as strong but "depends on multiple LLM calls for schema retrieval, making it computationally expensive (Chung et al., 2025)."
- Research question: "if the perfect schema can be closely approximated by efficiently retrieving a relevant subset of the schema that achieves high recall and low false positive rate—without relying on downstream SQL correction or refinement."
- Approach hypothesis: "these same techniques can also guide LLMs toward retrieving more accurate and compact schema representations."

## Figure 1 — pipeline and performance gap
- Figure 1(a): Text-to-SQL pipeline stages: Question + Database → Schema Linking → SQL Generation → SQL Correction/Fixing → Final SQL Query.
- Figure 1(b): Compares FULL Schema → Text-to-SQL Pipeline → EX Accuracy vs PERFECT Schema → Text-to-SQL Pipeline → EX Accuracy, with the difference labeled Performance Gap.
- Caption (verbatim): "Overview of the Text-to-SQL pipeline highlighting the performance gap between using a perfect schema and the gold schema. The figure demonstrates how schema linking plays a crucial role in narrowing this performance gap by retrieving a schema close to the perfect schema, which significantly improves the SQL query generation process."

**Covers:** Title, authors, Abstract, and Section 1 Introduction start through Figure 1 (chunk 01-rethinking-schema-linking-a-context-aware-bidire).
