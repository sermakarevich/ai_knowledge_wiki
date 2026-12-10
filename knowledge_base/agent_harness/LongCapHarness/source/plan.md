# Plan — LongCapHarness: Capability-Guided Auto-Harnessing for Long-Context Reasoning

Source: https://arxiv.org/abs/2611.10463 (kind: pdf → Paper)
Research dir: /Users/sergii/ai/knowledge/media/2026-11-29-nov-priority-papers/11-longcapharness

Chunk index taken from `chunks.json` (titles only; chunk bodies belong to later workers).

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-longcapharness-capability-guided-auto-harnessing | 01-framework-overview.md | Covers paper abstract, Fig.1 claims, and LongCapHarness framework overview (no data synthesis / no post-training). |
| 02-1-available-context-window-solving-such | 02-motivation-problem-framing.md | Covers introduction/motivation: why long-context reasoning needs explicit task structure beyond fitting the context window. |
| 03-sign-improves-model-based-systems-by-searching | 03-related-work.md | Covers related work: data-synthesis long-context methods, model–program semantic operators, agent/harness design. |
| 04-3-save-cap-part-of-the | 04-capability-formalism.md | Covers capability definition, decomposition into primitives, and capability-harness formalism (Eqs. 1–4, rerank example). |
| 05-4-between-the-answer-generated-by | 05-harnessing-process-execution.md | Covers RSI harnessing loop (primitive impl, control logic, capability state) and test-time execution + experimental setup. |
| 06-6-table-2-longbench-v2-score-with | 06-main-results.md | Covers main results on HELMET/RULER/LongBench-v2, cross-model transfer, and primitive-evolution (V0→V2) analysis. |
| 07-8-7-ethical-considerations-cheng-ping-hsieh | 07-costs-limitations-conclusion.md | Covers cost-effectiveness analysis, strengths/limitations discussion, conclusion and ethical considerations. |
| 08-9-openai-gpt-5-6-sol-https-developers-openai | 08-references.md | Covers bibliography/references cited by the paper. |
| 09-category-subtask-dev-test-total-recall | 09-appendix-splits.md | Covers appendices: dev/test split table, capability decompositions, and per-task details. |
