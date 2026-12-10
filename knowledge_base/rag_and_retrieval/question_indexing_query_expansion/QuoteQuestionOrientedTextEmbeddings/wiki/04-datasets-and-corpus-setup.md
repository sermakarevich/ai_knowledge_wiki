> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Benchmark Datasets and Corpus Setup
**In one sentence:** QuOTE evaluates on Natural Questions (real Google queries over Wikipedia), SQuAD (exact-span extractive QA), and MultiHop-RAG (multi-evidence queries), while rejecting ELI5, HotpotQA, Frames, and TriviaQA for corpus or alignment reasons, and measures paragraph-level C@k, title-level T@k, and Full@k.
## Key points
- Natural Questions (NQ) is selected (✓): real Google Search queries mapped to Wikipedia with both short and long answers, demanding chunking of lengthy documents, at large scale and diverse.
- ELI5 is rejected (✗): 272k long-form questions from the "Explain Like I'm Five" subreddit requiring paragraph-length answers, with no well-defined short-answer ground-truth chunks and official data no longer accessible due to Reddit API changes.
- HotpotQA is rejected (✗): 113k Wikipedia-based multi-hop QA pairs with sentence-level supporting "facts," but context is disjointed sentence lists complicating chunk-based retrieval, with MultiHop-RAG preferred as the document-centric alternative.
- Frames is rejected (✗): 824 multi-hop questions requiring 2–15 Wikipedia articles with no provided corpus (web scraping needed), judged too specialized, small, and complex to integrate.
- TriviaQA is rejected (✗): 650k question-answer-evidence triples focused on "trivia-style" queries, but not all questions have explicit matching documents and multi-hop is already covered via MultiHop-RAG, requiring extensive chunking/ground-truth alignment.
- SQuAD pairs each question with an exact answer span in its article, making it ideal for QuOTE's extractive evaluation of precise article-plus-span isolation.
- MultiHop-RAG associates multiple ground-truth documents with each query (unlike NQ/SQuAD's single paragraph/article), requiring cross-referencing two or more articles per query.
- Evaluation uses Context Accuracy (C@k) for paragraph retrieval, Title Accuracy (T@k) for article-title retrieval, and Full Match Accuracy (Full@k) requiring all evidence pieces within top-k for MultiHop-RAG.
---
## Dataset selection
**Covers:** Benchmark datasets (NQ, SQuAD, MultiHop-RAG) and corpus chunking setup

| Dataset | Description in chunk | Selected | Reason given |
|---|---|---|---|
| Natural Questions (NQ) [17] | Real Google Search queries mapped to Wikipedia, featuring both short and long answers. Demands chunking of lengthy documents. | ✓ | Reflects real user queries. Large scale and diverse. Useful for evaluating open-domain QA in a practical setting. |
| ELI5 [6] | A long-form QA dataset (272k questions from the "Explain Like I'm Five" subreddit). Open-ended questions requiring paragraph-length answers. | ✗ | Official data no longer accessible due to Reddit API changes. No well-defined short-answer ground truth chunks; original passages are difficult to re-obtain. |
| HotpotQA [38] | 113k Wikipedia-based QA pairs designed for multi-hop reasoning. Includes supporting sentence-level "facts." | ✗ | Context is provided in disjointed sentence lists, complicating chunk-based retrieval. MultiHop-RAG's more document-centric structure provides a natural benchmark. |
| Frames [29] | 824 multi-hop questions requiring 2–15 Wikipedia articles. Complex domain with no provided corpus (web scraping needed). | ✗ | Highly specialized queries with small question count (824), and no pre-fetched Wikipedia corpus. Overly complex to integrate. |
| TriviaQA [14] | 650k question-answer-evidence triples from various sources, often requiring multi-document reasoning. Focuses on "trivia-style" queries. | ✗ | Not all questions have explicit matching documents. Already have coverage of multi-hop via MultiHop-RAG. Would require extensive chunking / ground-truth alignment. |

## SQuAD
The Stanford Question Answering Dataset (SQuAD) [23] is described as:

> "widely recognized as a benchmark for reading comprehension and extractive QA. Each question is associated with an exact answer span in the corresponding article, ideal for our extractive evaluation purposes."

The stated aim is "capturing whether QuOTE can precisely isolate the article along with the correct answer span."

## MultiHop-RAG
MultiHop-RAG [33] is described as "specifically designed to test multi-hop question answering." Unlike SQuAD and NQ, "which pair each question with a single relevant paragraph or article, MultiHop-RAG associates multiple ground-truth documents with each query."

Verbatim example query from the chunk:

> "Which company is being scrutinized by multiple news outlets for anticompetitive practices and is also suspected of foul play by individuals in other reports?"

The chunk states this "will require cross-referencing two or more articles to gather the necessary evidence."

## Evaluation metrics
For Natural Questions (NQ) and SQuAD, "each query typically has a single correct Wikipedia article and a specific paragraph in that article."

- Context Accuracy (C@k): "The fraction of queries for which the correct paragraph-level context is retrieved within the top-k results. If a system retrieves the exact paragraph containing the short answer at any rank ≤ k, we consider it a successful retrieval."
- Title Accuracy (T@k): "The fraction of queries for which the correct article-level title is found among the top-k results. This is a coarser (i.e., easier) measure compared to paragraph-level context accuracy but still offers insight into whether the system can identify the right document (for instance, the correct Wikipedia page)."
- Full Match Accuracy (Full@k), used because "MultiHop-RAG queries can reference multiple relevant documents": "All evidence pieces required by the query must be found within the top-k retrieved results. If even one piece of critical evidence is missing, the query is marked as a failure under this measure."

**Covers:** Benchmark datasets (NQ, SQuAD, MultiHop-RAG) and corpus chunking setup
