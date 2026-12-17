# Plan — Looped Transformers: From Parameter Efficiency to Inference-Time Scaling

Source: https://arxiv.org/pdf/2612.21644
Kind: pdf
Type: Paper
Research dir: /Users/sergii_makarevych/ai/knowledge/research/LoopedTransformersFromParameterEfficiencyToInferenceTimeScaling
Slug: LoopedTransformersFromParameterEfficiencyToInferenceTimeScaling

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-looped-transformers-from-parameter-efficiency-to | 01-introduction-composition-vs-refinement.md | Title, abstract and introduction: what extra passes do — composing operations vs refining estimates, scope and contributions. |
| 02-reading-across-a-row-gives-a | 02-origins-recurrence-and-parameter-sharing.md | Origins: recurrent stacking results, Universal Transformer, ALBERT parameter sharing, learning a repeatable computation, recurrent LMs at inference. |
| 03-the-availability-of-low-rank-corrections-also | 03-design-training-and-optimization.md | Designing and training: execution order, selective sharing, access to input/earlier states, low-rank corrections, initialization and gradient propagation. |
| 04-mutable-and-read-only-context-in-the | 04-intermediate-supervision-routing-and-capabilities.md | Intermediate supervision and learned halting, token-level routing, mutable vs read-only context, and start of capabilities/expressivity. |
| 05-with-a-shared-permutation-transferring-an | 05-evidence-depth-generalization-and-intermediate-states.md | Evidence from tasks with known dependencies, depth generalization and operand selection, decoding/intervening on intermediate states, convergence and stopping. |
| 06-replacing-a-written-derivation-so-far | 06-language-reasoning-code-and-agents.md | Language, reasoning and agents: language modelling, composing facts/algorithms, mathematics with explicit steps, code generation and tool use. |
| 07-streaming-introduces-a-different-constraint-past | 07-vision-visual-generation-and-streaming.md | Vision and visual generation: visual representations, reasoning, dense prediction, video/multiview geometry, recurrent generators and streaming constraints. |
| 08-question-conditioned-audio-processing-a-transcri | 08-multimodal-embodied-and-specialized-models.md | Multimodal and specialized models: vision-language, question-conditioned audio/speech, embodied control, scientific sequences, adaptive depth at fixed mean passes. |
| 09-the-comparison-above-excludes-the-overhead | 09-evaluation-costs-and-systems.md | Evaluation and systems: choosing comparisons, halting overhead excluded above, work/memory accounting, cache sharing, latency and reproducible comparisons. |
| 10-on-ouro-1-4b-at-four-passes-packing | 10-challenges-and-systems-in-practice.md | Systems/challenges in practice: parallel execution, packing and speculative decoding (e.g. Ouro-1.4B at four passes), and when learned operations generalise. |
| 11-even-overlap-above-this-baseline-could | 11-challenges-conclusion-and-limits.md | Challenges and conclusion: stopping-policy gains, coupling training/inference budgets, seeking more evidence, reliability across exits, and limits of evidence. |
| 12-and-tian-y-training-large-language | 12-references-first-part.md | References, first part: bibliography entries around "Training Large Language Models" and preceding entries. |
| 13-the-process-not-just-the-outcome | 13-references-continued.md | References, continued: remaining bibliography entries, including "the Process, Not Just the Outcome". |
