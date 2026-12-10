[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Paired Runs and Reuse/Revision Cases
**In one sentence:** This chunk is largely a references segment with only a fragment on source-run cases plus Limitations and Ethics Statement, stating that memory history helps the proposer and selector reuse earlier reasoning when revising fixes.
## Key points
- The only case-analysis claim present in the chunk is that stored history helps the proposer and selector reuse earlier reasoning while revising fixes for new requirements.
- SIM is evaluated as a complete procedure combining inherited memory with updates made during target optimization, not as either part alone.
- Within the authors' compute budget, independent RSI repetitions focus on coding, while the other domains are evaluated with one run per condition.
- The study settings keep compatible harness interfaces and keep the optimizer's planning and search procedures fixed.
- Future work named in the chunk is more repeated runs, longer transition sequences, and adaptation of planning, token allocation, and tool interfaces.
- Optimization agents rewrite harness code that runs inside benchmark execution environments with policy weights fixed and scores from frozen verifiers or a fixed judging procedure.
- The authors keep held-out feedback away from optimization agents, identify each benchmark's verifier or judge, and include an accepted edit that failed to repair its target tasks (Appendix F.2).
- Workspace scores may reflect biases of the LLM judge, and the experiments use existing publicly available benchmarks and datasets.
---
## Source-run cases fragment
**Covers:** chunk lines 3–6 ("source runs. The cases show how…")

> "source runs. The cases show how this history helps the proposer and selector reuse earlier reasoning while revising fixes for new requirements."

No further case detail, numbers, or paired-run counts are present in this chunk body.

## Limitations
**Covers:** chunk Limitations paragraph

> "Within our compute budget, independent RSI repetitions focus on coding; the other domains are evaluated with one run per condition. We study settings with compatible harness interfaces and keep the optimizer's planning and search procedures fixed. Our comparisons evaluate SIM as a complete procedure, combining inherited memory with updates during target optimization."

> "Future work can extend the evaluation to more repeated runs and longer transition sequences, and explore adaptation of planning, token allocation, and tool interfaces."

## Ethics Statement
**Covers:** chunk Ethics Statement paragraph

> "LLM-based optimization agents rewrite harness code in our experiments. The resulting harnesses run inside the benchmarks' execution environments, with policy weights fixed and scores computed by frozen verifiers or a fixed judging procedure. A self-modifying harness could satisfy an evaluator without solving the intended task. We keep held-out feedback away from the optimization agents, identify each benchmark's verifier or judge, and include an accepted edit that failed to repair its target tasks (Appendix F.2). Workspace scores may also reflect biases of the LLM judge. The experiments use existing publicly available benchmarks and datasets."

## References segment (garbled extraction note)
**Covers:** chunk lines 3–6 interleaved citations and lines 49–118 reference list, pages 10–11

The bulk of this chunk body is a reference list (Agrawal et al. GEPA; Bai et al. arXiv:2610.08993; Barbieri et al. TweetEval; Casanueva et al.; Chen et al. arXiv:2610.25858; Chi et al. arXiv:2604.12290; Cohan et al.; Demszky et al. GoEmotions; Fei et al. LawBench; Gemini 2.5 / Gemini 3.5 Flash / 3.8 Flash / 4 Argon; Gretel AI symptom-to-diagnosis; Guo et al.; Harvey LAB; Hebbar et al. arXiv:2605.27276; Karten et al. arXiv:2605.09998; Ke et al. arXiv:2609.04280; Keung et al.; Khot et al. SciTail; Kim et al. arXiv:2604.14004; Lee et al. MetaHarness; Li et al. JobBench; Li and Hu SkillHone, plus ICLR 2026 / Anthropic Claude Opus 5.5 fragments). The extraction is column-interleaved and garbled, so no substantive paper claims can be quoted from it beyond the fragments above.
