[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Limitations: English Text-Based Evaluation
**In one sentence:** The paper's evaluation is limited to English, text-based question answering with a fixed registry of eight operations and a compact workflow library, so multilingual, multimodal, conversational, and different-tool extensions remain unverified.
## Key points
- The evaluation focuses exclusively on English, text-based question answering.
- Multilingual queries remain outside the evaluated scope.
- Multimodal evidence remains outside the evaluated scope.
- Extended conversational tasks remain outside the evaluated scope.
- The current implementation uses a fixed registry of eight operations.
- The current implementation uses a compact workflow library.
- Extending REMEDY-RAG to tools with different interfaces or execution semantics may require adapting the workflow representation and evidence-state features.
- Evaluating such extensions would clarify whether evidence-conditioned workflow reuse applies beyond the current QA setting.
---
## Scope and limitations
**Covers:** Limitations / evaluated-scope discussion

The chunk states the evaluated setting and what it excludes:

> "Our evaluation focuses on English, text-based question answering. Multilingual queries, multimodal evidence, and extended conversational tasks remain outside the evaluated scope."

On implementation scope and extension cost, it states:

> "In addition, the current implementation uses a fixed registry of eight operations and a compact workflow library."

> "Extending REMEDY-RAG to tools with different interfaces or execution semantics may require adapting the workflow representation and evidence-state features."

> "Evaluating these extensions would clarify the applicability of evidence-conditioned workflow reuse beyond the current QA setting."
