> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Motivating Example: Topic Coverage on UK Student Loan Document
**In one sentence:** A UK student-loan / debt-strategy document (Topic1: UK Student Loan, Topic2: Debt & Investment Strategy, Topic3: Asset Disposal) shows Doc2Query and Doc2Query−− generate redundant student-loan-only queries while Doc2Query++ generates topic-covering queries plus Dual-Index Fusion to make expansion help dense retrieval.
## Key points
- The example document has three topics — Topic1: UK Student Loan, Topic2: Debt & Investment Strategy, Topic3: Asset Disposal — anchored by verbatim rules such as inflation-bound loans, repayment only over £15k salary, and no repayment if job is lost.
- Doc2Query generates 3 narrow queries (e.g., "can you pay out student loan with a job?", "can you borrow from student loan?", "do you have to pay student loan back?") that repeat the dominant student-loan theme.
- Doc2Query−− generates 3 similarly narrow queries (e.g., "can i pay my student loan if i lose my job?", "do student loan have to be paid back if you lose your job?") with filtering but still no coverage of debt/investment facets.
- Doc2Query++ generates 3 broader queries covering underrepresented facets: income-based repayment for earners over £15,000/year, dividend payments vs debt repayment with fluctuating income, and when to sell underperforming (>10% loss) shares to pay debts.
- The chunk states Doc2Query++ uses diverse, relevant keywords to minimize lexical overlap and explicitly cover underrepresented facets such as "Debt & Investment Strategy".
- For dense retrieval, the chunk states naive appending harms precision, so Doc2Query++ uses Dual-Index Fusion: separate indices for original-document embeddings and generated-query embeddings, fused at inference with tunable weighting.
- The chunk claims extensive BEIR-subset experiments show Doc2Query++ outperforms baselines in MAP, nDCG@10 and Recall@100 in both sparse and dense settings.
---
## Example document
**Covers:** Document with Topic1: UK Student Loan, Topic2: Debt & Investment Strategy, Topic3: Asset Disposal

> "I’m surprised no one has picked up on this, but the student loan is an exception to the rule. It’s inflation bound, you only have to pay it back as a percentage of your salary if you earn over £15k. . . you don’t have to pay it if you lose your job, and it doesn’t affect your ability to get credit."
> "My advice. . . is: if you have any shares that have lost more than 10 % since you bought them. . . sell them and pay off your debts with those. The rest is down to you – are they making more than 10% a year? If they are, don’t sell them. If your dividends are covering your payments, carry on as you are."

## Generated queries comparison (Table 1)
**Covers:** Table 1: Comparison of generated queries across different methods for the same input document, with per-method topic-coverage

| Method | Generated queries (verbatim from chunk) |
|---|---|
| Doc2Query | 𝑞1 "can you pay out student loan with a job?" ; 𝑞2 "can you borrow from student loan?" ; 𝑞3 "do you have to pay student loan back?" |
| Doc2Query−− | 𝑞1 "can i pay my student loan if i lose my job?" ; 𝑞2 "do student loan have to be paid back if you lose your job?" ; 𝑞3 "can you pay a student loan back?" |
| Doc2Query++ (Ours) | 𝑞1 "How do income-based repayment plans affect student loan burdens for individuals earning over £15,000 a year?" ; 𝑞2 "How do dividend payments impact debt repayment strategies for investors with fluctuating income streams?" ; 𝑞3 "What are the key factors to consider when deciding whether to sell underperforming shares to pay off debts?" |

Claim from chunk about the table:

> "As shown in Table 1, this yields queries that cover underrepresented facets (e.g., "Debt & Investment Strategy"), unlike prior methods that focus narrowly on dominant themes."

> "diverse, relevant keywords to minimize lexical overlap."

## Contributions stated in chunk
**Covers:** Key contributions list + Dual-Index Fusion and BEIR claim

- Topic-aware document expansion: incorporate explicit topic coverage into neural DE, ensuring generated queries comprehensively represent each document's semantic structure.
- Unsupervised topic modeling for cross-domain applicability: leveraging BERTopic to uncover latent structures without pre-defined taxonomies.
- Hybrid keyword selection with LLM prompting: combine topic-level and document-level signals to guide query generation, balancing lexical specificity and novelty.
- Dense retrieval integration: address degraded dense-retrieval performance from direct-concatenation noise via Dual-Index Fusion — maintain separate indices for original document embeddings and generated query embeddings, aggregating signals at inference time with tunable weighting.

Verbatim mechanism statements:

> "we extend DE to dense retrieval—where naive appending harms precision—via a Dual-Index Fusion strategy: we maintain separate indices for original document embeddings and generated query embeddings, aggregating signals at inference time with tunable weighting."

> "This isolates noise while harnessing expansion benefits, transforming DE from detrimental to advantageous in dense settings."

> "our Dual-Index Fusion isolates and fuses query/text embeddings, boosting both precision and recall."

Performance claim:

> "Extensive experiments on BEIR subsets of various domains show Doc2Query++ outperforms baselines in MAP, nDCG@10 and Recall@100 in both sparse and dense settings, validating its efficacy across diverse domains."

## Related-works context included in chunk
**Covers:** Section 2 Related Works excerpt (2.1–2.2)

- Document expansion forms expanded document 𝑑𝑖′ = 𝑑𝑖 ∪ 𝑄𝑖 from synthetic queries 𝑄𝑖 = {𝑞𝑖1, . . . , 𝑞𝑖𝑚}, indexing expanded corpus 𝐷′ = {𝑑1′, . . . , 𝑑𝑛′}.
- Early methods used inbound anchor text/URLs [13, 19, 52], historical search queries [40, 46], and statistical language models [18, 47].
- Doc2Query [38] used seq2seq transformer with modest gains over BM25; DocT5Query with T5 gave substantially greater improvements [37]; ChatGPT vs T5 outcome remains unclear [51].
- Doc2Query−− [21] adds relevance-model filtering to retain only queries above threshold, but still lacks focus on generated-query nature.
- Three stated challenges: (1) uncontrolled generation gives redundant concepts, uncovered sections, high lexical overlap; (2) dense-retrieval DE underexplored, direct concatenation impairs performance [51]; (3) in-domain-trained approaches struggle out-of-domain [34].
