---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: Rethinking Schema Linking: A Context-Aware Bidirectional Retrieval Approach for Text-to-SQL

### Q1. How does the paper reframe schema linking, and what does its bidirectional framework combine?
> [!tip]- Answer
> > The paper isolates schema linking as a standalone retrieval bottleneck where the full schema is a lower bound (irrelevant context, token overhead, hallucinations) and the perfect schema is an upper bound. It proposes table-first retrieval followed by column selection plus column-first retrieval followed by table selection, augmented by question decomposition, keyword/keyphrase extraction, and value identification. The claimed result is higher recall with fewer false positives, narrowing the full-vs-perfect gap by 50% without query refinement. See [[wiki/01-rethinking-schema-linking-bidirectional|Rethinking Schema Linking: A Context-Aware Bidirectional Retrieval Approach]].

### Q2. What do the extensive state-of-the-art evaluations claim about the retrieved schema?
> [!tip]- Answer
> > The evaluations claim the table-first plus column-first framework consistently improves schema recall while minimizing irrelevant context on benchmarks such as BIRD. SQL generation on the retrieved schema reportedly outperforms full-schema baselines and approaches oracle performance without post-hoc query refinement. Figure 2 is cited as showing refinement through both retrieval directions yielding more accurate schema retrieval. See [[wiki/02-evaluations-state-of-the-art-schema|Extensive Evaluations on State-of-the-Art Schema Linking]].

### Q3. Why is exact-match linking considered brittle, and what two-stage methodology is proposed in response?
> [!tip]- Answer
> > Exact-match linking breaks under paraphrasing and linguistic variation, motivating semantic-enhanced graphs (ISESL-SQL), pruning methods (SQL-to-Schema, RSL-SQL), and LLM-era alternatives, though many tightly couple linking with generation or need many LLM calls as in CHESS. The paper responds with Question Augmentation plus Bidirectional Schema Linking, where table-first and column-first pathways share the same enriched query and each applies two-stage LLM refinement. The two directions are merged by union to maximize recall without compromising precision. See [[wiki/03-paraphrasing-linguistic-variation-related-work|Paraphrasing Brittleness, Related Work, and Bidirectional Linking Method]].

### Q4. How is schema merging described, and how is the setup evaluated?
> [!tip]- Answer
> > Hybrid merging keeps only elements grounded in query semantics and validated through two independent reasoning paths, producing a compact, semantically rich middle ground between exhaustive full-schema coverage and oracle minimalism. Retrieval is measured with Recall and False Positive Rate against gold elements extracted from ground-truth SQL with sqlglot. SQL generation is compared under Full, Perfect, and Retrieved settings with single-response Execution Accuracy on BIRD dev (1,534 pairs) and Spider dev (1,034 examples) across GPT-4o-mini, DeepSeek-Chat, Qwen-2.5-7B, and Gemini-2.0-Flash. See [[wiki/04-schema-merging-minimizing-inclusion|Schema Merging and Experimental Setup: Minimizing Inclusion of Irrelevant Fields]].

### Q5. What recall vs. false-positive-rate results are reported on BIRD-Dev?
> [!tip]- Answer
> > On BIRD-Dev the variants reach 90.60% recall at 25.29% FPR (GPT-4o-mini), 92.91% at 25.75% (Gemini-2.0-flash), 91.56% at 19.04% (DeepSeek), and 85.45% at 33.69% (Qwen-2.5-7B). This contrasts with high-recall but high-FPR baselines such as CHESS (97.12% recall, 30.57% FPR) and RSL-SQL (93.28% recall, 68.23% FPR), whose over-inclusion inflates prompts and hallucination risk. Retrieved schema beats full schema on zero-shot execution accuracy by 3–6 points and closes roughly 50% of the full-vs-oracle gap without query fixing. See [[wiki/05-schema-linking-recall-fpr-results|Schema-Linking Recall vs False-Positive Rate Results]].

### Q6. How does the single-response approach compare with strong baselines and as a drop-in module?
> [!tip]- Answer
> > On BIRD dev, zero-shot execution accuracy is 51.1% (GPT-4o-mini), 57.8% (Gemini-2.0-flash), 56.8% (DeepSeek-chat), and 40.1% (Qwen-2.5-7B), described as on par with E-SQL (56.6%) and Solid-SQL (58.9%). The key distinction is a single LLM response with no query fixing, refinement, or self-consistency, unlike starred Table 3 baselines with correction pipelines. As a drop-in replacement keeping all other components fixed, the retrieved schema lifts DIN-SQL from 50.6% to 55.4% and MCS-SQL from 52.8% to 54.7%. See [[wiki/06-comparison-with-other-models|Comparison with Other Models (Table 3)]].

### Q7. (Evaluation) Would you recommend deploying this framework over a costly multi-call alternative for real-world Text-to-SQL?
> [!tip]- Answer
> > Recommend it when scalability and latency matter, since it uses just 6 LLM calls, 10.5k tokens, and 2.6 seconds per BIRD sample versus over 300k tokens and ~47 seconds for the costly contrasted method. Prefer the heavier alternative only if top recall justifies the cost, noting the authors still concede multiple LLM calls cost more than single-pass retrieval. Adopt this framework as a balanced efficiency–performance compromise for deployable schema linking. See [[wiki/07-inference-cost-comparison|Table 7: Comparison of Inference Cost]].

### Q8. What does the text-to-SQL translation references segment contain?
> [!tip]- Answer
> > This chunk is purely bibliographic (pages 10–11) with no methods, results, or discussion. It lists works including Hong et al. 2025 on LLM-based Text-to-SQL survey, Huang et al. 2022 on schema-linking graphs, Kothyari et al. 2023 CRUSH4SQL, Lei et al. 2020 on re-examining linking, Solid-SQL, Maamari et al. 2024, LinkAlign, and long-context and benchmark works such as Liu et al. "Lost in the middle" and Li et al. BIRD. Use it only to resolve citations, not to support empirical claims. See [[wiki/08-references-text-to-sql-translation|References — Text-to-SQL Translation Proceedings Segment]].

### Q9. What do the Pourreza/Li/Sun references plus Spider appendix results report?
> [!tip]- Answer
> > Beyond listing CHASE-SQL, DIN-SQL, and DTS-SQL references, the chunk reports Spider-dev bidirectional recall of 86.19–92.55% with 22.04–34.58% FPR across model variants. Ablating either direction shifts dynamics modestly on Spider: table-first aids coverage while column-first sharpens precision via attribute cues. Bidirectional retrieval retains roughly 50–55% of tables and 71–81% of columns, and retrieved-schema zero-shot accuracy beats full schema for all tested LLMs (e.g., Gemini 70.6 vs 67.7) without post-generation correction. See [[wiki/09-references-pourreza-li-sun|References — Pourreza / Li / Sun Segment and Spider Appendix Results]].

### Q10. What do the Table 10–15 appendix results show about values, ablations, and errors?
> [!tip]- Answer
> > Table 10's caption promises a Spider hardness breakdown (Easy/Medium/Hard/Extra Hard, full vs. oracle vs. retrieved) but its rows are garbled, so the readable signal comes from surrounding tables. Distinct sample column values give the best BIRD linking recall (90.60% at 25.29% FPR) because row linearization confuses LLMs and plain column values add redundancy. Full bidirectional tops ablations on both datasets, and BIRD retrieval failures concentrate in Missed Explicit Column (37%), Name Mismatch (33%), and Partial Match Missed (23%). See [[wiki/10-zero-shot-execution-accuracy|Zero-Shot Execution Accuracy Breakdown (Table 10 and Surrounding Appendix Tables)]].

### Q11. How are prompts and the linking objective formalized?
> [!tip]- Answer
> > Prompts are deliberately minimal and zero-shot with compact structured JSON to isolate the linking contribution from prompt-engineering effects. A sanitization step strips sensitive tokens such as URLs from sample column values after Gemini-2.0-flash refusals, preserving semantic intent. Linking is formalized as finding minimal subset S* from S = {(t, c)} via table subset T* and column subset C*, computed as {(t, c) | t in T*, c in Att(t)} union C* through augmentation, table-first filter, column-first filter, then merge. See [[wiki/11-prompt-design-method|Deliberately Minimal Prompt Design, Formulation, and Bidirectional Rationale]].

### Q12. Why merge the two retrieval directions by union?
> [!tip]- Answer
> > Union is chosen for recall maximization because each direction can recover elements the other misses, especially with implicit joins or indirect references. Table-first may drop columns whose table context is unclear, while column-first may miss tables whose columns lack distinctive values. Since each direction already filters narrowly, their union stays far smaller than the full schema while approximating the perfect schema at negligible extra cost with inspectable intermediates. See [[wiki/12-intermediate-outputs-inspection|Union-Based Schema Merging With Inspectable Intermediate Outputs]].

### Q13. When does each retrieval direction win, per the classifier survey and worked examples?
> [!tip]- Answer
> > The chunk surveys scalable LinkAlign multi-phase retrieval, reasoning methods (ExCoT, READ-SQL, two-phase RL), and prompting families (MCS-SQL, Solid-SQL, CHESS, MAC-SQL) alongside Spider/BIRD benchmark roles. Three examples show the complementarity: Q-1297 table-first recovers the Patient table that column-first misses, Q-271 union combines table-first structure with column-first molecule_id columns to match gold, and Q-291 column-first recovers the implicit Molecule.molecule_id identifier that table-first drops. Use these cases to recall why both paths are needed. See [[wiki/13-binary-linking-classifiers|Binary Linking Classifiers and Schema-Linking Examples]].

### Q14. What prompt templates does the appendix publish for reproducibility?
> [!tip]- Answer
> > Section G publishes templates for question decomposition (single-aspect subquestions), keyword/keyphrase/entity extraction into {"keywords": [...]}, table retrieval biased to high recall, column retrieval for filtering/joining/computing, and SQLite generation as {"SQL": "..."}. Both retrieval prompts take schema dict plus augmented question, subquestions, keywords, and hints, and require a "chain of thought reasoning" field with table-to-column JSON and no markdown fences. Follow these templates to reproduce the structured-input, JSON-output pipeline. See [[wiki/14-prompt-templates-appendix|Prompt Templates Appendix (Section G)]].

### Q15. Which gold-schema elements does bidirectional retrieval still miss in the failure cases?
> [!tip]- Answer
> > In frpm it returns County Name, Enrollment, and CDSCode but misses School Name and Free Meal Count (K-12) needed for the Alameda free-meals query despite clear semantic alignment. In QID 141 (financial) it retrieves trans/account/client fields but misses district.A3 critical for mapping district names, blamed on casing and contextual mismatch. In QID 711 (student_club) it returns member.zip/position/link_to_major but misses attendance.link_to_member needed for the member–attendance join, which is never explicit in the question. See [[wiki/15-gold-schema-example|Gold Schema Failure Examples: frpm, financial, and student_club]].
