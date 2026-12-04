# Plan — Do Language Models Still Need the Compiler? Direct Editing of Executables and the Decoding Bottleneck

Source run: `/Users/sergii/.local/share/agentic_factory/distill/dec-distill-04b-retry` (kind pdf → Paper).
Note: chunk bodies were NOT read; "covers" notes below are derived from the chunk index titles only. An earlier entry for the same arXiv id exists at `research/DirectEditingOfExecutables` but with provenance `https://www.alphaxiv.org/pdf/2611.35246` (exact string differs from this run's `https://arxiv.org/pdf/2611.35246`); per human decision ("New entry") this run gets its own folder.

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-do-language-models-still-need-the | 01-paper-question-and-setup.md | Covers the paper's question, context (patching executables without source), and objectives/methods setup. |
| 02-new-behaviour-old-01000000-00000001-10000000 | 02-task-format-bit-level-edits.md | Covers the task format: behaviour-change requests expressed over bit patterns of the AArch64 executable. |
| 03-5-table-1-the-20-task | 03-task-suite-and-design.md | Covers the task suite design (20 tasks / 100+ tasks, 6,000 runs) and Table 1. |
| 04-3-4-answer-format-and-application-of | 04-answer-format-and-scoring.md | Covers §3.4 answer format, how bit edits are applied, and how hidden tests score runs. |
| 05-deepseek-v4-1-flash-claude-opus-5-5-48-to | 05-main-results-by-model.md | Covers headline results per model (DeepSeek-V4.1-Flash 48→98%, Claude Opus 5.5 98% bits-only). |
| 06-with-the-bits-only-three-models | 06-bits-only-vs-source-conditions.md | Covers the bits-only condition vs source-info conditions across models. |
| 07-table-4-byte-order-slips-a-disassembler | 07-failure-modes-and-byte-order.md | Covers failure analysis incl. Table 4 byte-order slips and disassembler-listing effects. |
| 08-the-listing-comes-first-in-the | 08-disassembler-listing-effect.md | Covers the disassembler-listing prompt condition and its lift (McNemar, adjusted p < 0.001). |
| 09-on-these-small-aarch64-executables-a | 09-conclusions-and-decoding-bottleneck.md | Covers conclusions on small AArch64 executables and the decoding-bottleneck takeaway. |
