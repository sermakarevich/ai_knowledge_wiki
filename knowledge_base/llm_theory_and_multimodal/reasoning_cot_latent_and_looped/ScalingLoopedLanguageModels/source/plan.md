# Plan — Scaling Looped Language Models: Regularization and Efficiency in Depth

Source: https://arxiv.org/pdf/2612.13385 (kind: pdf)
Research dir: /Users/sergii_makarevych/ai/knowledge/research/ScalingLoopedLanguageModels

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-scaling-looped-language-models-regularization-an | 01-overview-scaling-looped-models.md | Abstract and intro: 700B MoE loop, three claims (parameter-efficient, self-regularizing, token-efficient), MiMiMo expert-tied loop |
| 02-2-setup | 02-setup-base-model-and-evaluation.md | HySparse2 700B base, three loops vs vanilla vs depth upcycling, SFT on agentic trajectories, benchmarks and validation/held-out setup |
| 03-3-what-to-repeat-and-what-to-share | 03-what-to-repeat-and-what-to-share.md | Block-vs-layer repetition, sharing only experts, lowest losses and benchmark parity with upcycling at 1/50th added params |
| 04-4-looping-is-self-regularizing | 04-looping-is-self-regularizing.md | Higher train but lower validation loss on repeated data, gain growing with repetition, loop overtaking upcycling under heavier training |
| 05-6-related-work | 05-related-work-and-token-efficiency.md | Related work on looped models, sharing orders, upcycling/growth, regularization; plus token-efficiency results if chunked here (Sec. 5 has no separate chunk) |
| 06-references | 06-references.md | Reference list, not a standalone wiki page — cite-only |
| 07-a-model-loops-and-training | 07-appendix-model-loops-and-training.md | Appendix A: base-model details, expert-tied loop construction, compared models, SFT training config |
| 08-e-full-results | 08-appendix-full-results.md | Appendix E: full tables and benchmark numbers backing Sections 3–5 |

Notes:
- Section 5 (Looping Is Token-Efficient) has no separate chunk slug/title in chunks.json; wiki workers should locate it inside the nearest chunk body (likely 04 or 05) and keep token-efficiency coverage in page 04 or 05 accordingly.
- Chunk bodies copied untouched to source/chunks/; images to source/images/ and wiki/images/; source.pdf (566K < 2MB) copied to source/source.pdf.
