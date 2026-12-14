[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Table 7: Examples of Passages Returned
**In one sentence:** Table 7 presents side-by-side BM25 and DPR retrieved passages with answer and question-word markup, while the available chunk fragment also describes a joint retriever/reader training setup that matches the regular pipeline at 39.8 exact match on NQ dev.
## Key points
- Table 7 is described as "Examples of passages returned from BM25 and DPR."
- Correct answers in the table are written in blue and content words in the question are written in bold.
- The chunk body does not include the actual question or passage texts, only the table caption and formatting note.
- A joint-training fragment in the chunk selects the top 5 positive and top 30 negative passages from the top 100 passages retrieved for the same question.
- In that fragment, the question encoder is initialized from a DPR model previously trained on the NQ dataset and the reader is initialized from a BERT-base model.
- The joint-training scheme is reported not to improve end-to-end QA over the usual retriever/reader training pipeline, resulting in the same 39.8 exact match score on NQ dev.
---
## Table 7: BM25 and DPR passage examples
**Covers:** qualitative examples of passages returned by the retriever

Table 7 compares passages returned by BM25 and DPR for the same questions. The chunk states the presentation convention verbatim:

> "Correct answers are written in **blue** and the content words in the question are written in bold."

No passage texts, questions, or retrieval ranks are present in the chunk body, so they are not reproduced here.

The same chunk fragment also contains the following joint-training details:

> "from the top 5 positive and top 30 negative passages (from the set of top 100 passages retrieved from the same question). The question encoder's initial state is taken from a DPR model previously trained on the NQ dataset. The reader's initial state is a BERT-base model."

On end-to-end results, the chunk reports verbatim:

> "our joint-training scheme does not provide better results compared to the usual retriever/reader training pipeline, resulting in the same 39.8 exact match score on NQ dev as in our regular reader model training."
