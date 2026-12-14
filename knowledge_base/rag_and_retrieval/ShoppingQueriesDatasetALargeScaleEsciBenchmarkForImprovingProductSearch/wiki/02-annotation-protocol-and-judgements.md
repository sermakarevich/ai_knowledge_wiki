[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Annotation Protocol and Judgements
**In one sentence:** Human annotators labelled query–product pairs with ESCI judgements from Amazon detail pages with 91% agreement (over 96% for Exact vs Not-Exact), and those judgements power a featurized dataset in two size versions with stratified splits supporting ranking, multiclass classification, and substitute-identification tasks evaluated with nDCG and F1.
## Key points
- Annotators assigned ESCI labels while seeing the product detail page as it appears on www.amazon.com, and audit of 100 randomly sampled cases per language found 91% overall agreement with careful re-inspection.
- About 50% of discrepancies were Irrelevant cases that re-judges considered valid Substitutes, indicating annotator bias to be less strict when applying the Substitute definition, while only about 15% were extreme confusions such as Exact vs Irrelevant attributable to annotation mistakes.
- Collapsing Substitute, Complement, and Irrelevant into Not-Exact raises agreement to _>_ 96% for the binary Exact vs Not-Exact distinction, which the chunk attributes to difficulty when queries are ambiguous or when deciding whether a mismatch is fundamental for Substitute vs Irrelevant.
- Each example contains a query–result pair, the gold E/S/C/I label, and ordered fields: example_id, query, query_id, product_id, product_title, product_description, product_bullet_point, product_brand, product_color, product_locale (US, Spain, or Japan), and esci_label.
- Data are stratified by queries into training, public test, and private test at 70%, 15%, and 15%, with two versions: a larger version with 130,652 unique queries and 2,621,738 judgements for Tasks 2 and 3, and a smaller subset with 48,300 unique queries and 1,118,117 rows for Task 1 that filters out simpler queries in terms of NDCG.
- Labels are imbalanced with E most frequent and C least; the larger version is easier than the smaller version with higher Exact proportion (65.2% vs 43.7%) and fewer results per query (20.1 vs 23.2), while English dominates query share (61.8% small and 74.5% large vs Spanish 16.6%/11.6% and Japanese 21.5%/13.9%).
- Task 1 ranks up to 40 products per query with at least one non-Irrelevant result in E > S > C > I order using nDCG with gains 1.0, 0.1, 0.01, 0.0, while Task 2 is 4-way ESCI classification evaluated by micro-averaged F1 (65.20% Exact, 21.91% Substitute, 2.89% Complement, 10.00% Irrelevant) and Task 3 is binary Substitute vs non-Substitute evaluated by F1.
- Baselines are an MS MARCO Cross-Encoder on query plus product titles fine-tuned on the US training set plus multilingual MPNet models for JP/ES and Terrier v5.5 with BM25 for ranking, and a frozen multilingual BERT MLP that concatenates max-pooled query and title representations through a 128-neuron fully connected layer with 10% dropout for classification.
---
## Annotation accuracy and label noise
**Covers:** End of Section 2.2, annotation procedure and audit

The chunk opens mid-sentence that a pool of annotators labelled the data using:

> "The information that the annotators could see to assign the output labels was the detail page of the product, as it appears on www.amazon.com website."

Because human annotation is involved, the chunk states:

> "the resulting labels are not perfect and can be noisy."

Accuracy estimate:

- Randomly sampled 100 cases per language and carefully inspected assigned labels.
- Overall agreement is 91%.
- Majority of discrepancies (≈50% of them) are Irrelevant cases that the judges considered valid Substitutes.
- Observed bias: annotators were less strict when applying the definition of Substitute.
- Only ≈15% of discrepancies correspond to extreme cases, for example confusions between Exact and Irrelevant, attributed to annotation mistakes.

The chunk notes fine distinction between E/S/C/I labels can be difficult:

> "when the query is ambiguous or not well specified, or when it comes to determine whether some aspect of the product not matching the query is fundamental or not for the customer (i.e., distinguishing between Substitute and Irrelevant)."

Binary simplification:

- Group Substitute, Complement, and Irrelevant together as Not-Exact.
- Agreement between re-judgement and manual annotators increases to _>_ 96% for Exact vs Not-Exact.

## Product description fields
**Covers:** Section 2.3, Product Description

Every example contains a query–result pair, the gold E/S/C/I label, and fields usable as features to train classification or ranking models. Fields in order:

| Field | Meaning in chunk |
|---|---|
| example_id | example identifier |
| query | text string representing the customer query |
| query_id | unique identifier of the query |
| product_id | product identifier referencing a specific product in the amazon.com site |
| product_title | title of the product as it appears in the amazon.com site |
| product_description | product description field as it appears in the amazon.com site |
| product_bullet_point | bullet point descriptions of the product as it appears in the amazon.com site |
| product_brand | string representing the brand of the product |
| product_color | string representing the color of the product, if applicable |
| product_locale | locale from which the product is selected (either US, Spain, or Japan) |
| esci_label | output label to be predicted (E, S, C, or I) |

## Splits and statistics
**Covers:** Section 2.4, Splits and Statistics

Stratification and intended use:

- Stratified by queries into three splits: _training_, _public_ test, and _private_ test, at 70%, 15%, and 15%, respectively.
- Three tasks correspond to the Amazon KDD Cup ’22.
- Training split is for training classification and ranking systems; public test is to tune models; private test is held-out to evaluate only results.
- Private-test details are omitted because the competition was ongoing at the time of writing.

Two dataset versions:

| Version | Unique queries | Judgements / rows | Intended tasks |
|---|---|---|---|
| Larger, superset | 130,652 | 2,621,738 judgements, each a (query–result) judgement | Tasks 2 and 3: multiclass product classification and product substitute identification |
| Smaller, subset of larger | 48,300 | 1,118,117 rows | Task 1: query-product ranking; simpler queries in terms of NDCG are filtered out |

Reported summaries:

- Tables 1 and 2 give number of unique queries, number of judgements, and average judgements per query (average depth) across three locales/languages; Table 3 shows ESCI distribution for only training and public test.
- Class labels are imbalanced, with label E most frequent and label C least.
- Language shares: English 61.8% small and 74.5% large; Spanish 16.6% and 11.6%; Japanese 21.5% and 13.9%.
- Average results per query in English are slightly smaller than in Spanish and Japanese, which are comparable.
- Larger version is an “easier” dataset: Exact proportion 65.2% vs 43.7% and results per query 20.1 vs 23.2.

## Tasks and evaluation metrics
**Covers:** Section 3, Tasks and Evaluation Metrics

The chunk lists three potential tasks:

1. Query-Product Ranking
2. Multiclass Product Classification
3. Product Substitute Identification

### Task 1: Query-Product Ranking
**Covers:** Section 3.1

- Input: user-specified query and list of matched products with no specific order.
- Maximum 40 products per query; at least one is guaranteed non-Irrelevant (Exact, Substitute, or Complement).
- Products described by Section 2 features.
- Goal: sort products per query in decreasing relevance: Exact matches first, then Substitutes, followed by Complements, and Irrelevants at the end.
- Metric: Normalized Discounted Cumulative Gain (nDCG); highly relevant documents lower in results are penalized as graded relevance is reduced logarithmically with position.
- Four relevance degrees with gains: Exact 1.0, Substitute 0.1, Complement 0.01, Irrelevant 0.0.
- Corner case where all results are Irrelevant would leave nDCG undefined, but is impossible because all queries have at least one non-Irrelevant result.

### Task 2: Multiclass Product Classification
**Covers:** Section 3.2

- Input: query and retrieved result list plus all product features from Section 2, as a list of query–product pairs.
- Output: Exact, Substitute, Complement, or Irrelevant label per pair.
- Metric: micro-averaged F1 across classes, chosen because classes are unbalanced.
- Chunk’s stated distribution: 65.20% Exacts, 21.91% Substitutes, 2.89% Complements, and 10.00% Irrelevants.

### Task 3: Product Substitute Identification
**Covers:** Section 3.3

- Same notion of “substitute” as Task 2.
- Binary classification per query–product pair: “Substitute” or “non-Substitute”.
- Goal is to identify positive substitute cases; metric is F1.

## Baseline models
**Covers:** Section 4.1, Baseline Models

Task 1 ranking baselines:

- MS MARCO Cross-Encoder information retrieval model encoding query and product titles, fine-tuned on the US part of the training set with default hyper-parameter configuration.
- CrossEncoder settings: maximum length 512, activation function identity, number of labels 1 (binary task).
- Training settings: MSE loss, evaluation steps 5000, warm-up steps 5000, learning rate 7e-6, training epochs 1, number of development queries 400.
- For JP and ES locales: two fine-tuned semantic search models, one per locale, based on multilingual MPNet mapping queries and product titles, using cosine similarity loss, one training epoch, 100 evaluation steps, and 200 development queries.
- For all locales during training: exact labels mapped to 1.0 and other labels (Substitute, Complement, Irrelevant) to 0.0 as a binary task.
- Additional engine: open search engine Terrie v5.5 indexing the entire product catalog on product title and ranking with conventional BM25 for all three locales together.

Tasks 2 and 3 classification baseline:

- Multilayer Perceptron classifier whose input concatenates representations from frozen BERT multilingual base for query and product title.
- Steps: (1) calculate BERT representation of query; (2) calculate BERT representation for product title; (3) concatenate both; (4) apply fully connected layer of 128 neurons with 10% dropout during training [_trained weights_]; (5) apply classification layer [_trained weights_].
- Uses max-pooling of BERT representations instead of [CLS] representation.
- Training: 4 epochs and Adam optimizer with epsilon 1e-8, learning rate 5e-5, and weight decay 0.01.

## Results pointer
**Covers:** Section 4.2 opening sentence

The chunk states that Table 4 shows baseline results on the public test set for the three tasks, broken down by English, Spanish, and Japanese corresponding to US, ES, and JP locales, but the table itself is not contained in this chunk.
