[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Evaluation Metrics and Prompt Templates for Question Generation
**In one sentence:** QuOTE evaluates retrieval with full vs. partial match accuracy and tests whether basic versus complex LLM prompts for question generation improve paragraph-level retrieval.
## Key points
- Partial Match Accuracy (Part@k) is defined as the percentage of required evidence found in the top-k results, so retrieving 2 of 3 needed documents scores 66.7% partial match.
- Partial retrieval can be useful for partial downstream reasoning but might not yield the fully correct answer when one or more documents are missing.
- The two-level evaluation (full vs. partial) is designed to capture the difficulty of multi-hop retrieval where multiple documents must be combined to arrive at a final answer.
- Section 5 frames evaluation around seven questions (Sections 5.1–5.7): whether QuOTE-generated questions improve RAG, sensitivity to embedding model, how many questions are needed, comparison to HyDE, deduplication overhead, cheaper generator models, and contexts of selective superiority.
- The Basic Prompt instructs the model to "Generate enough questions to properly capture all the important parts of the text" with short, direct questions and no advanced reasoning cues.
- The Complex Prompt adds detailed or multi-hop reasoning instructions — explicitly requesting multi-hop questions referencing multiple pieces of information for MultiHop-RAG, and short factual queries without directly referencing the text for SQuAD/NQ.
- As Table 3 shows, the Complex Prompt achieves the highest Top-1 Context Accuracy overall, while Title Accuracy remains near-perfect across all methods beyond Top-1, indicating differences are most pronounced at paragraph selection level.
- The chunk concludes that more advanced prompting yields modest but meaningful improvements in precisely identifying relevant questions for specific passages.
---
## Partial Match Accuracy (Part@k)
Because missing one or more documents can still lead to a partially correct answer, Part@k measures the percentage of required evidence found in the top-k results. Example given:

> "For instance, a system might retrieve 2 of the 3 needed documents (66.7% partial match), which can be useful for partial downstream reasoning but might not yield the fully correct answer."

This two-level evaluation (full vs. partial) captures the difficulty of multi-hop retrieval where multiple documents must be combined to arrive at a final answer.

**Covers:** definition of Part@k and full-vs-partial evaluation rationale

## Evaluation questions (Section 5)
The chunk lists the comprehensive evaluation questions:

> (1) (Section 5.1) Is QuOTE able to automatically generate questions that improve the performance of retrieval-augmented generation?
> (2) (Section 5.2) How sensitive is QuOTE performance to the choice of embedding model?
> (3) (Section 5.3) How many questions must be generated for QuOTE to be effective?
> (4) (Section 5.4) How does QuOTE compare to HyDE, the state-of-the-art approach to query enrichment?
> (5) (Section 5.5) How negligible or significant is QuOTE's deduplication overhead?
> (6) (Section 5.6) Because QuoTE uses an LLM for question generation as well as for answer generation, can we employ a cheaper model for question generation and does this significantly affect performance?
> (7) (Section 5.7) Can we characterize the properties of contexts for which QuOTE has selective superiority?

**Covers:** Section 5 evaluation questions (1)–(7)

## Effect of different prompts to generate questions (Section 5.1)
A central consideration for QuOTE-style indexing is how the prompt itself influences the quality of generated questions. Two main templates are compared:

- **Basic Prompt:** Instructs the model to "Generate enough questions to properly capture all the important parts of the text". The questions are short, direct, and do not include advanced reasoning cues.
- **Complex Prompt:** Adds instructions for more detailed or multi-hop reasoning. In MultiHop-RAG, for example, the complex prompt explicitly requests multi-hop questions referencing multiple pieces of information. In SQuAD or NQ, it encourages short factual queries without referencing the text directly, thereby aiming for more robust coverage of the chunk's content.

Performance of both prompts is compared with a naive RAG implementation. Verbatim finding:

> "As Table 3 shows, the Complex Prompt achieves the highest Top-1 Context Accuracy overall."

> "Title Accuracy metrics remain near-perfect across all methods beyond Top-1, indicating that differences among prompts are most pronounced at the paragraph selection level."

> "These observations suggest that more advanced prompting yields modest but meaningful improvements in precisely identifying relevant questions for specific passages."

**Covers:** Section 5.1 Basic vs. Complex prompt comparison and finding

## Prompt templates (Table 2)
Table 2 gives prompt templates for Natural Questions (NQ), SQuAD, and MultiHop-RAG (verbatim prompt texts as present in chunk):

| Dataset + Prompt | Prompt Text (Single String) |
|---|---|
| NQ and SQuAD (Basic) | "Generate numerous questions to properly capture all the important parts of the text. Separate each question-answer pair by a new line only; do not use bullets. Format each question-answer pair on a single line as 'Question? Answer' without any additional separators or spaces around the question mark. Text:{chunk_text}" |
| NQ and SQuAD (Complex) | "Read the following text and generate numerous factual question-answer pairs designed to resemble authentic user search queries and natural language variations. Each question should accurately and semantically capture important aspects of the text, with varying lengths and complexities that mirror real-world search patterns. Include both shorter, keyword-focused questions such as 'who founded Tesla Motors' and longer, natural style questions like 'when did Elon Musk first start Tesla company'. Incorporate 'how' and 'why' questions to reflect genuine user curiosity. Avoid using phrases like 'according to the text' and abstain from pronouns by specifying names or entities. Ensure questions are not overly formal or artificial, maintaining a natural query style. Immediately follow each question with its precise answer on the same line, formatted as 'Question? Answer', without any additional formatting or commentary. Each pair should be on its own line. Text:{chunk_text}" |
| MultiHop-RAG (Basic) | "Generate enough multi-hop questions along with their answers to properly capture all the important parts of the text. These questions should require integrating multiple pieces of information to answer. Separate each question-answer pair by a new line only; do not use bullets. Format each question-answer pair on a single line as 'Question? Answer' without any additional separators or spaces around the question mark. Text:{chunk_text}" |
| MultiHop-RAG (Complex) | "Read the following text and generate complex, multi-hop questions that require integrating multiple pieces of information from the text to answer. The questions should involve reasoning and synthesis, referring to different parts or aspects of the text. Do not use phrases like 'according to the text', 'mentioned in the text', or 'in the text'. All questions should be one sentence long. Never use pronouns in questions; instead, use the actual names or entities. Format each question on a single new line as Question? Answer without any additional separators or spaces around the question mark. Text:{chunk_text}" |

**Covers:** Table 2 prompt templates

## Retrieval results layout (Table 3)
Table 3 is described as:

> "Table 3: Key retrieval results across Natural Questions (NQ), SQuAD, and MultiHop-RAG for Naive, Basic, and Complex prompting strategies. For NQ and SQuAD, we report Top-1 (C@1) and Top-5 (C@5) Context Accuracy, along with Top-1 (T@1) and Top-5 (T@5) Title Accuracy. For MultiHop-RAG, we present Full Match at k = 5 and k = 20 (Full@5, Full@20), and Partial Match (Part@5, Part@20). Bolded entries denote the best performance for each metric."

Note: the chunk body provided contains only this Table 3 caption/header description; the numeric rows of Table 3 are not present in the chunk and are therefore not reproduced here.

**Covers:** Table 3 caption and reported metric set

**Covers:** Evaluation metrics and prompt templates for question generation (Section 5 stem, Section 5.1, Table 2 prompt texts, Table 3 metric layout; Table 3 numeric rows absent from chunk)
