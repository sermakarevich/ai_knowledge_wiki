[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# After Refitting and Recertifying the Map
**In one sentence:** After refitting and recertifying under the same budget the full evidence state beats every leave-one-feature-out variant, and the frozen certified map plus executor post-training (50.8→53.3 macro F1) motivates binding admission certificates to the audited executor–task distribution.
## Key points
- Under the same budget, the full evidence state achieves higher utility than every leave-one-feature-out variant after refitting and recertifying the map.
- The largest utility advantages are 1.78 points over the variant omitting evidence coverage and 1.32 points over the variant omitting retrieval relevance.
- For RQ4, the workflow library, tree, and verified assignments are frozen, then the executor is trained under these assignments to test whether an improved RAG harness improves policy learning.
- Executor post-training raises macro F1 from 50.8 to 53.3 and macro EM from 46.3 to 48.6 across the 5 general-domain benchmarks.
- The trained executor exceeds CW-GRPO by 3.6 macro F1, with execution diagnostics in Appendix C.7.
- REMEDY-RAG conditions workflow reuse on verified evidence-conditioned gains over no intervention while preserving executor autonomy, improving frozen-executor accuracy and efficiency and complementing post-training.
- A Qwen3-8B map benefits Qwen3-32B and GPT-5.4 without adaptation, supporting cross-executor reuse, and certification improves matched-coverage utility, query-level regressions, and lower-tail outcomes across three end-to-end reconstructions.
---
## Map refit and recertification ablation
**Covers:** opening paragraph of chunk 04-after-refitting-and-recertifying-the-map

> "After refitting and recertifying the map under the same budget, the full evidence state achieves higher utility than every leave-one-feature-out variant. Its largest utility advantages are 1.78 and 1.32 points over variants that omit evidence coverage and retrieval relevance, respectively."

- Comparison is leave-one-feature-out against the full evidence state.
- Reported deltas: +1.78 (evidence coverage omitted) and +1.32 (retrieval relevance omitted).

## 5.5 Executor post-training with a self-evolved RAG harness
**Covers:** Section 5.5, Answer to RQ4

> "**Answer to RQ4.** To test whether an automatically improved RAG harness also provides a better environment for policy learning, we freeze the workflow library, tree, and verified assignments, then train the executor under these assignments."

- Result reported with Table 1: "post-training raises macro F1 from 50.8 to 53.3 and macro EM from 46.3 to 48.6 across the 5 general-domain benchmarks."
- "The trained executor exceeds CW-GRPO by 3.6 macro F1."
- "Appendix C.7 reports the execution diagnostics."

## 6 Conclusion
**Covers:** Section 6

> "We presented REMEDY-RAG, which conditions workflow reuse on verified evidence-conditioned gains over no intervention while preserving executor autonomy."

- "Across five QA benchmarks, it improves frozen-executor accuracy and efficiency, complements post-training, and transfers to unseen domains."
- "A Qwen3-8B map benefits Qwen3-32B and GPT-5.4 without adaptation, supporting crossexecutor reuse."
- "Across three end-to-end reconstructions, certification improves matched-coverage utility, query-level regressions, and lower-tail outcomes."
- "Certification is central to reliable reuse under joint coverage and downside constraints."
- Deployment rule stated verbatim:

> "These results motivate a modular deployment rule: transfer workflow structure across settings, but bind admission certificates to the audited executor–task distribution. Material executor or domain changes trigger recertification of admission rather than rediscovery of procedural knowledge."

## Reproducibility and statements
**Covers:** back matter in chunk (AI use, reproducibility, references fragment)

- "Appendix B.1 details the data splits, implementation settings, and hyperparameters."
- "The certification procedure is specified in Appendix B.2."
- "Code and evaluation scripts are available at https://github.com/ZJU-REAL/Remedy-RAG."
- "Generative AI tools (OpenAI Codex) were used to assist with literature search, help interpret and present experimental results, and generate small icons that improve the visual presentation of figures."
- The chunk continues into a references list (Asai et al., Chen et al., Dai et al., and others); full bibliography synthesis belongs to the references page, so entries are not repeated here.
