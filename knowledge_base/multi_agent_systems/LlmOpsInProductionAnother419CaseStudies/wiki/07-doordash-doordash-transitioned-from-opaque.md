> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# DoorDash — From Opaque Embeddings to LLM-Generated Natural Language Profiles
**In one sentence:** DoorDash transitioned from opaque numerical embeddings to LLM-generated natural language profiles and integrated fine-tuned LLMs, RAG, and agents with cascading/distillation to scale personalization and catalog management for 100M+ SKUs including cold-start scenarios.
## Key points
- Transitioned from opaque numerical embeddings to LLM-generated natural language profiles for consumers, merchants, and food items to enhance personalization and explainability.
- Synthesizes structured data like order history and reviews via engineered prompts into human-readable descriptions.
- Human-readable profiles enable transparent recommendations, editable preferences, and richer input for downstream ML models.
- Production deployment follows a "code for facts, LLM for narrative" principle, requiring robust data preparation, prompt engineering, and continuous evaluation to manage consistency, cost, and latency at scale.
- Addressed scaling personalization and product catalog management for 100M+ SKUs across diverse retail verticals, particularly for cold-start scenarios.
- Employed fine-tuned LLMs for attribute extraction, RAG systems for categorization and hierarchical personalization, and LLM agents for ambiguous data.
- Optimized inference with model cascading and distillation, automating product knowledge graph construction and enabling contextual personalization without historical data.
---
## Natural language profiles for consumers, merchants, and items
**Covers:** Covers DoorDash case study on transitioning from opaque to production-ready LLMOps.

| Aspect | Detail from chunk |
|---|---|
| Before | Opaque numerical embeddings |
| After | LLM-generated natural language profiles for consumers, merchants, and food items |
| Goal | Enhance personalization and explainability |
| Input | Structured data like order history and reviews via engineered prompts |
| Output | Human-readable descriptions |
| Uses | Transparent recommendations, editable preferences, richer input for downstream ML models |
| Production principle | "code for facts, LLM for narrative" |
| Production requirements | Robust data preparation, prompt engineering, and continuous evaluation to manage consistency, cost, and latency at scale |

## Scaling personalization and catalog management for 100M+ SKUs
**Covers:** Covers DoorDash case study on transitioning from opaque to production-ready LLMOps.

| Aspect | Detail from chunk |
|---|---|
| Scale | 100M+ SKUs across diverse retail verticals |
| Key challenge | Cold-start scenarios and scaling personalization and product catalog management |
| Techniques | Fine-tuned LLMs for attribute extraction; RAG systems for categorization and hierarchical personalization; LLM agents for ambiguous data |
| Inference optimization | Model cascading and distillation |
| Outcomes | Automated product knowledge graph construction; enabled contextual personalization without historical data; improved efficiency and accuracy |
| Future | Laying the groundwork for future agentic shopping experiences |
