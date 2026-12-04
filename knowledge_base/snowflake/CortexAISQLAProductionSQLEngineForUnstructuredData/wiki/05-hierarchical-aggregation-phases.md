> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Hierarchical Aggregation Phases and Multimodal Support
**In one sentence:** LLM.Extract, LLM.Combine, and LLM.Summarize accept an optional natural-language task instruction for aggregation, and AISQL adds a FILE type with utility functions to query multimodal inputs such as images, audio, or documents.
## Key points
- LLM.Extract, LLM.Combine, and LLM.Summarize support an additional argument for a user-provided natural language task instruction 𝜚.
- Users pass a task-specific instruction to AI_AGG, e.g. `AI_AGG(review, 'Identify the three most common complaints and provide recommendations to improve customer satisfaction.')` grouped by `product_id` over `user_reviews`.
- To support multimodal input such as images, audio, or documents, AISQL added a new data type termed FILE.
- A FILE value stores a URI plus metadata — e.g. size, mime type, creation date, etc. — of a file that lives in cloud storage and is managed by the user.
- AISQL provides utility functions to manage and process FILEs, including the boolean `FL_IS_IMAGE` function that checks if a file is of a known image file type.
- Multimodal filtering plus inference is expressed in SQL, e.g. `SELECT AI_COMPLETE('claude-3-5-sonnet', 'Identify the kitchen appliance brands from the image', marketing_content.file_ref) FROM marketing_content WHERE FL_IS_IMAGE(marketing_content.file_ref);`.
---
## Task-directed aggregation instruction
**Covers:** tail of aggregation section leading into Section 3.6

The chunk states verbatim:

> "LLM.Extract, LLM.Combine, and LLM.Summarize supports an additional argument for a user-provided natural language task instruction 𝜚."

> "The user can provide a more specific task instruction for the aggregation as follows:"

```sql
SELECT product_id,
       AI_AGG(review, 'Identify the three most common
            complaints and provide recommendations to
            improve customer satisfaction.')
  FROM user_reviews
 GROUP BY product_id;
```

No other mechanism for Extract vs Combine vs Summarize phases is legible in this chunk body.

## Supporting Multimodal Input — FILE type
**Covers:** Section 3.6 Supporting Multimodal Input

Verbatim claim:

> "To support multimodal input such as images, audio, or documents, AISQL added a new data type, termed FILE. A FILE value stores a URI as well as various metadata (e.g. size, mime type, creation date, etc) of a file that lives in cloud storage and is managed by the user."

> "Several utility functions are provided that allow users to manage and process FILEs."

Image-only filtering example given verbatim:

```sql
SELECT AI_COMPLETE('claude-3-5-sonnet',
           'Identify the kitchen appliance brands from the
                image',
           marketing_content.file_ref)
  FROM marketing_content
 WHERE FL_IS_IMAGE(marketing_content.file_ref);
```

Where `FL_IS_IMAGE` is described verbatim as:

> "the boolean FL_IS_IMAGE function that checks if a file is of a known image file type"

and the example is introduced as:

> "processing only the image files that are stored in a Snowflake table can be performed as follows"

## Extraction note — interleaved text in this chunk
**Covers:** fragments of Sections 4–5 and Figures 4–6 also present in the extraction

This chunk extraction interleaves two-column text from workload and engine sections alongside the aggregation/multimodal text. Legible fragments mention a July–September 2025 workload analysis across multiple Snowflake deployments and cloud providers, AI-operator cost dominance, ~40% multi-table queries / 61% single-table queries, and Section 5 engine topics, but the sentences are broken by column interleaving and Figure 4/5 captions, so they are not used as factual claims for this page beyond noting their presence.

**Covers:** Extract/Combine/Summarize task instruction + Section 3.6 Supporting Multimodal Input (FILE type, FL_IS_IMAGE, AI_COMPLETE example)
