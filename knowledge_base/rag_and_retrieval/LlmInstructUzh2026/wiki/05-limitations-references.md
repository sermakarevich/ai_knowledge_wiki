[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Limitations and References
**In one sentence:** The authors acknowledge three main limitations — an immature threshold-sensitive relation stage, non-factorial subset-based diagnostics, and an English-translation-defaulted path — followed by the paper's reference list.
## Key points
- The work states three main limitations in Section 5.2.
- The relation stage is described as less mature than the tag stage.
- The relation stage remains sensitive to candidate generation and confidence thresholds.
- Component diagnostics are not a full factorial ablation.
- Several toggles were evaluated on a stratified subset under a faster decoding setting.
- Diagnostics should therefore be interpreted as relative component evidence rather than absolute final-system scores.
- The default path prioritizes English translations when available, so future French-only cross-lingual analysis would be valuable.
---
## 5.2 Limitations
**Covers:** Section 5.2, Limitations

> "There are three main limitations in this work. First, the relation stage is less mature than the tag stage and remains sensitive to candidate generation and confidence thresholds. Second, our component diagnostics are not a full factorial ablation. Several toggles are evaluated on a stratified subset under a faster decoding setting, so they should be interpreted as relative component evidence rather than absolute final-system scores. Third, the default path prioritizes English translations when available, so additional cross-lingual analysis on French-only cases would be valuable in future work."

| # | Limitation | Detail from chunk |
| --- | --- | --- |
| 1 | Relation stage maturity | Less mature than tag stage; sensitive to candidate generation and confidence thresholds |
| 2 | Diagnostic scope | Not a full factorial ablation; several toggles evaluated on a stratified subset under faster decoding; relative evidence, not absolute final-system scores |
| 3 | Language default | Default path prioritizes English translations when available; French-only cross-lingual analysis left to future work |

## References (excerpt in chunk)
**Covers:** References fragment included in chunk body

The chunk tail contains only reference entries (no conclusion or ethics text present in this chunk), including:

- Saibo Geng, Martin Josifoski, Maxime Peyrard, and Robert West. 2023. Grammar-constrained decoding for structured NLP tasks without finetuning. In Proceedings of EMNLP 2023, pages 10932–10952, Singapore.
- Deniz Gorur, Antonio Rago, and Francesca Toni. 2025. Can large language models perform relation-based argument mining? In Proceedings of COLING (31st International Conference on Computational Linguistics), pages 8518–8534, Abu Dhabi, UAE.
- Aaron Grattafiori et al. 2024. The llama 3 herd of models. Preprint, arXiv:2407.21783.
- Vladimir Karpukhin et al. 2020. Dense passage retrieval for open-domain question answering. In Proceedings of EMNLP 2020, pages 6769–6781, Online.
- John Lawrence and Chris Reed. 2020. Argument mining: A survey. Computational Linguistics, 45(4):765–818.
- Tianyu Liu et al. 2022. Autoregressive structured prediction with language models. In Findings of EMNLP 2022, pages 993–1005, Abu Dhabi, UAE.
- Mistral AI. 2024. Model card for ministral-8b-instruct-2410. Accessed 2026-04-16.
- Giovanni Paolini et al. 2021. Structured prediction as translation between augmented natural languages. Preprint, arXiv:2101.05779.
- Christian Stab and Iryna Gurevych. 2017. Parsing argumentation structures in persuasive essays. Computational Linguistics, 43(3):619–659.
- Liang Wang et al. 2022. Text embeddings by weakly-supervised contrastive pre-training. arXiv preprint arXiv:2212.03533.
- An Yang et al. 2025. Qwen3 technical report. Preprint, arXiv:2505.09388.
