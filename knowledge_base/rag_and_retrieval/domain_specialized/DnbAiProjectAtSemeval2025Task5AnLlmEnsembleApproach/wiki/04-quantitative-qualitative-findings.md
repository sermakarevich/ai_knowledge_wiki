[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Quantitative and Qualitative Findings
**In one sentence:** The ensemble ranks 4th on averaged recall but 1st in qualitative expert ranking, with short output lists favouring precision-oriented metrics and errors concentrated on generic or abstract terms not directly inferable from title and abstract.
## Key points
- Ranked 4th by averaged recall (Ravg) on all-subjects data against highest-ranking other teams (Table 2).
- Unlike supervised MLC, the system does not estimate a probability per vocabulary term but positively suggests a term set per document, so list length cannot be made arbitrary.
- Average submitted list length of 18 makes high-k recall@k less adequate; precision@5, recall@5 and F1@5 are reported as more insightful, with Figure 4 showing early recall drop-off but competitive results at low k.
- Language gap: F1@5 of 0.332 on German vs 0.307 on English documents, attributed to German instruction and German-presented vocabulary.
- Qualitative ranking (Table 3, top five teams) places the system 1st overall, with a 2.8% F1@5 margin over the second-best team in case 2 that excludes technically correct but irrelevant keywords.
- By subject category (Table 8): rated particularly high in architecture, computer science and economics; worst in history, traffic engineering and mathematics.
- Error analysis finds prediction succeeds best for specific terms present in or paraphrased from title plus abstract, while generic gold terms are often missed or falsely assigned (e.g. gold "law" vs found "international law, European law"; gold "agricultural policy" vs found "agriculture").
- Articles perform worst with many gold terms not directly inferable from text alone, where title-plus-abstract prompting struggles with complex/abstract text-to-term relations and supervised learning might have an advantage.
---
## 5.1 Quantitative Findings
**Covers:** Section 5.1, Table 2 and Figure 4 references

Table 2 shows quantitative results on the all-subjects data versus the highest-ranking other teams sorted by averaged recall (Ravg), with this system in fourth position.

> "our approach, in contrast to supervised MLC algorithms, does not estimate a probability for each subject term in the entire vocab, but rather positively suggests a set of subject terms for each document."

List-length behaviour:

> "Modifying the hyperparameters affecting the number of output tokens can slightly increase the number of different keywords, but our approach doesn't produce result lists of arbitrary length."

Because the average submitted list length is 18, recall@k with high k is described as less adequate for estimating performance; the table therefore also includes precision@5 (P5), recall@5 (R5) and F1@5 (F15) as more insightful, and Figure 4 in the Appendix is cited as showing the system drops off early in recall while showing competitive results for lower values of k.

Detailed results (Appendix 7):

| Slice | Metric |
|---|---|
| German documents | F1@5 = 0.332 |
| English documents | F1@5 = 0.307 |

The gap is attributed to use of a German instruction and German-presented vocabulary; the chunk suggests using an English instruction and translating the vocabulary to English for few-shot examples and mapping stage might decrease the gap. Record-type-wise, Articles are noted as the type the system performs worst on.

## 5.2 Qualitative Findings
**Covers:** Section 5.2, Table 3 and Table 8 references

Table 3 shows overall results for the top five teams in the qualitative ranking, with this system in the top position. In particular:

> "the evaluation scenario (case 2) that eliminates those keywords that are technically correct but irrelevant puts a margin of 2.8% between our system and the second best team w.r.t. F1@5."

Qualitative results being better than quantitative ones is described as unsurprising because the approach does not involve fine-tuning to the gold-standard:

> "Subject terms may be helpful and specific in describing the text content, but at the same time not follow the formal rules applied by TIB's subject specialists when annotating the gold-standard."

Table 8 in the Appendix shows F1@5 by subject category:

| Best categories | Worst categories |
|---|---|
| architecture, computer science and economics | history, traffic engineering and mathematics |

## 5.3 Error Analysis
**Covers:** Section 5.3 (start, manual inspection on dev-test subset)

Guiding questions for manual inspection comparing system suggestions to gold-standard and title plus abstract content:

- "Are there groups of gold-standard subject terms we completely miss?"
- "Are there gold-standard subject terms that are difficult to infer from the given text content?"

Findings:

> "our system benefits from two factors: specificity of a term and its presence in the concatenated content of title and abstract."

Specific terms directly present in the text or paraphrased in it have the best chance of correct prediction. Generic terms are often not found or falsely assigned, e.g. gold-standard "law" vs found "international law, European law", and gold-standard "agricultural policy" vs found "agriculture". The most frequent subjects assigned to the dev-test set include general terms such as history, politics and culture.

For Article text type especially, many gold-standard terms are suspected to be difficult to directly infer from the given text alone (see Appendix A.8 example where related words like "economic development/growth" and "agriculture" appear but exact concepts are neither in the text nor predicted):

> "Our system relying only on the prompt examples and the concatenation of title and abstract struggles with these types of more complex/abstract relationships between text and subject terms."

This is where supervised learning approaches might have an advantage, as they can learn these relationships from the training data.

**Covers:** Sections 5.1–5.3 (chunk 04-5-1-quantitative-findings-5-2-qualitative-findin)
