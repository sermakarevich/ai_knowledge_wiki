# Shopping Queries Dataset: A Large-Scale ESCI Benchmark for Improving Product Search

**Paper:** [Shopping Queries Dataset: A Large-Scale ESCI Benchmark for Improving Product Search](https://arxiv.org/abs/2206.06588)

## Human Readable TL;DR

Online stores need to show shoppers the products they actually want, even when a search request is vague or tricky. This paper releases a very large collection of real shopping searches in English, Spanish, and Japanese, where people have carefully marked how well each shown product fits the request. The collection focuses on difficult searches that current systems get wrong, so researchers can test and improve their methods. The authors also set up three standard tests for ranking and labeling products and show how simple starting methods perform.

## TL;DR

The Shopping Queries Dataset provides around 130,652 unique queries with 2,621,738 manually labeled query-product judgements in English, Japanese, and Spanish, built from real customer searches and the public Amazon catalog with product titles, descriptions, bullet points, brand, and color. Each result carries a four-way ESCI label — Exact, Substitute, Complement, or Irrelevant — collected with at least three annotations per pair and majority-vote aggregation, stratified by query into 70% train, 15% public test, and 15% private test splits. The benchmark defines three KDD Cup'22 tasks: ranking up to 40 results per query in E > S > C > I order evaluated with nDCG with gains 1.0, 0.1, 0.01, 0.0, four-way ESCI classification evaluated with micro-averaged F1, and binary substitute identification evaluated with F1. Baselines pair a fine-tuned MS MARCO Cross-Encoder for English plus multilingual MPNet models for Spanish and Japanese against Terrier BM25 for ranking, and a frozen multilingual BERT MLP classifier for Tasks 2 and 3, with neural rankers substantially beating BM25 but leaving large headroom, especially on classification.

---

## Problem & Motivation

Improving search-result relevance can significantly improve customer experience and engagement with search, but correctly classifying items for a shopping query remains challenging because result information is noisy, query intent is hard to understand, and the range of available items is very diverse. The accuracy requirement is especially strict for mobile and voice search, where even a small number of irrelevant items can significantly hurt the user experience. The authors reject binary relevance as inadequate for shopping, noting for example that for the query iPhone, an iPhone charger is neither simply relevant nor irrelevant since many users issuing that query intend to buy a charger and expect the engine to understand that need.

Existing frequent queries are already handled near-perfectly by state-of-the-art search, so a randomly sampled evaluation set would offer little research value. The paper therefore samples interesting and challenging queries that produced mistakes in production baseline models, using behavioral click-distribution signals, negations such as energy bar without nuts, linguistically complex parse patterns such as gluten free english biscuits, price-distribution signals, filtering of near-perfect results, and short queries from the NLQEC collection. The resulting public dataset and KDD Cup'22 benchmark are intended to foster research on search quality and semantic matching of queries and products, with baseline code released through the amazon-research esci-code repository.

## Main Original Ideas

1. **Four-way ESCI relevance scheme for shopping.** The paper defines Exact as satisfying all query specifications such as material and size in plastic water bottle 24oz, Substitute as failing some aspects but serving as a functional replacement such as fleece for a sweater query, Complement as usable together with an exact item such as track pants for a running shoes query, and Irrelevant as failing a central aspect such as socks for a telescope query or wheat-flour bread for a gluten-free bread query.

2. **Large-scale multilingual dataset with breadth and depth.** The full collection covers English, Japanese, and Spanish with about 20 results per query on average, combining the breadth of many queries with per-query depth, where every example carries query text and identifiers plus product title, description, bullet points, brand, color, locale, and gold ESCI label linked to the Amazon catalog.

3. **Challenging query sampling plus audited human annotation.** Each query-result pair received a minimum of three human annotations from annotators viewing the product detail page as on www.amazon.com, with majority vote as gold label, and an audit of 100 randomly sampled cases per language found 91% agreement rising to over 96% for binary Exact versus Not-Exact, with most disagreements reflecting lenient Substitute versus Irrelevant distinctions and only about 15% extreme Exact versus Irrelevant mistakes.

4. **Three-task benchmark with two dataset versions and graded metrics.** The large version with 130,652 queries and 2,621,738 judgements supports multiclass classification and substitute identification, while a smaller harder subset with 48,300 queries and about 1.12 million judgements filters out easier queries for ranking, using nDCG for ordered E > S > C > I ranking with at least one non-Irrelevant result guaranteed per query, micro-F1 for imbalanced four-way classification, and F1 for binary substitute detection.

## Key Findings

The large version is substantially more Exact-heavy and easier than the small ranking version, with 65.20% Exact, 21.91% Substitute, 2.89% Complement, and 10.00% Irrelevant versus 43.72% Exact, 34.33% Substitute, 5.13% Complement, and 16.82% Irrelevant on the small version, alongside average depths of 20.1 and 23.2 respectively and English dominating query share at 74.5% large and 61.8% small. For Task 1 ranking, the neural combination of fine-tuned Cross-Encoder on English and MPNet on Spanish and Japanese reaches 0.852 nDCG on the public test against 0.563 for default Terrier BM25 indexing titles, with the neural scores tightly grouped at 0.857 English, 0.849 Spanish, and 0.840 Japanese while BM25 collapses to 0.136 on Japanese for lack of language-specific preprocessing. For classification, the frozen multilingual BERT MLP that concatenates max-pooled query and title representations through a 128-neuron layer with 10% dropout reaches 0.656 micro-F1 on Task 2 and 0.780 on Task 3 overall, but clearly favors English at 0.685 versus 0.580 Spanish and 0.595 Japanese on Task 2 and 0.795 versus 0.757 Spanish and 0.737 Japanese on Task 3. The authors conclude that all three tasks, especially the two classification tasks, leave large room for improvement over these baselines.

## Suggestions & Future Directions

The paper presents the dataset and initial baselines as a starting point and explicitly hopes the release will spur machine learning and data mining research into scalable high-performing product search models. It flags investigation of the substantial English advantage on classification as future work, notes that the Terrier BM25 comparison used default configuration without Japanese-specific handling, and frames the remaining gap above the Cross-Encoder, MPNet, and frozen BERT MLP baselines as the central opportunity for better multilingual semantic matching, ranking, and substitute modeling.

## Authors & Institutions

The wiki materials used for this summary do not name individual authors or affiliations beyond associating the work with the Amazon KDD Cup'22 challenge, the Amazon product catalog, and the amazon-research esci-code repository, so no author list can be stated from those sources alone.
