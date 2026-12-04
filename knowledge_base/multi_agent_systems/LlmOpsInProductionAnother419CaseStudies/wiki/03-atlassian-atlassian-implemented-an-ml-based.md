> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Atlassian — ML-Based Comment Ranker for LLM Code Reviews
**In one sentence:** Atlassian implemented an ML-based comment ranker using a fine-tuned ModernBERT model trained on code-resolution interaction data to filter noisy LLM code-review comments, raising code resolution rates from ~33% to 40–45% for over 10,000 monthly active users.
## Key points
- Atlassian built an ML-based comment ranker to improve the quality of LLM-generated code review comments by filtering out noisy or unhelpful suggestions.
- The ranker uses a fine-tuned ModernBERT model trained on proprietary user interaction data.
- Ground truth for training is "code resolution," defined as actual code changes made in response to a comment.
- Code resolution rates increased from approximately 33% to 40–45% after deploying the ranker.
- The 40–45% resolution rate nears human performance for code review comments.
- The system operates robustly across various underlying LLMs rather than depending on a single model.
- The deployment serves over 10,000 monthly active users.
---
## ML-based comment ranker
**Covers:** Covers Atlassian case study and its ML-based production implementation.

| Item | Detail from chunk |
|---|---|
| Problem | Noisy or unhelpful LLM-generated code review comments |
| Solution | ML-based comment ranker filtering suggestions before display |
| Model | Fine-tuned ModernBERT |
| Training data | Proprietary user interaction data |
| Ground truth | "Code resolution" (actual code changes in response to a comment) |
| Before | ~33% code resolution rate |
| After | 40–45% code resolution rate |
| Parity | Nearing human performance |
| Portability | Robust across various underlying LLMs |
| Scale | Over 10,000 monthly active users |
