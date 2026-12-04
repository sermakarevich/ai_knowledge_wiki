[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Skai — Celeste, Natural-Language Analytics Assistant for Advertising Data
**In one sentence:** Skai built Celeste, a generative AI assistant on Amazon Bedrock Agents and Anthropic Claude 3.5 Sonnet V2, that enables natural-language analytics over complex advertising data with strict data isolation while cutting latency from 136s to 44s and report/case-study times by 50–75%.
## Key points
- Celeste is a generative AI assistant for natural-language analytics over complex advertising data.
- Built on Amazon Bedrock Agents with Anthropic Claude 3.5 Sonnet V2 as the underlying LLM.
- Custom Tool API layer enforces strict data isolation and privacy between queries and data sources.
- LLMOps optimization reduced end-to-end latency from 136s to 44s (about a 68% reduction).
- Token-limit pressure handled with dynamic session chunking combined with RAG.
- Report generation time reduced by 50% versus the prior process.
- Case study creation time reduced by 75%, transforming weeks-long processes into minutes.
---
## Architecture
**Covers:** Covers Skai case study on Celeste, its developed agent.

- Assistant: Celeste, generative AI assistant for advertising analytics.
- Platform: Amazon Bedrock Agents.
- Model: Anthropic Claude 3.5 Sonnet V2.
- Access layer: custom Tool API layer ensuring strict data isolation and privacy.
- Function: natural language querying and analysis of complex advertising data.

## LLMOps challenges and fixes
**Covers:** Covers Skai case study on Celeste, its developed agent.

| Challenge | Mechanism / fix | Outcome |
|---|---|---|
| High latency (136s) | LLMOps latency-reduction work (per chunk) | Latency reduced to 44s |
| Token limits / long sessions | Dynamic session chunking + RAG | Sessions kept within limits while preserving context |

## Results
**Covers:** Covers Skai case study on Celeste, its developed agent.

| Metric | Value (from chunk) |
|---|---|
| Latency | 136s → 44s |
| Report generation time | −50% |
| Case study creation time | −75% |
| Qualitative shift | Weeks-long processes transformed into minutes; significantly improved data analysis efficiency |
