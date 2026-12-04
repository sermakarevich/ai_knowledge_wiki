[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References, Task-Set Accounting, and Construction Audit Rubric
**In one sentence:** This chunk lists the paper's cited works and documents the controlled study's task-set accounting (88 construction-eligible tasks → 82 main runtime tasks → 1,230 trials) plus the rubric used to accept controlled skill variants.
## Key points
- The chunk records 88 construction-eligible tasks as the source for Baseline and Progressive Disclosure construction.
- The main runtime comparison uses 82 tasks after 6 pre-run exclusions, run as 82 tasks × 3 conditions × 5 trials = 1,230 main trials.
- A separate 56-task layout-sensitivity supplement supports the Origin/Origin-flat comparison and is not merged into the 82-task main estimate.
- Two tasks are excluded for external credentials (pg-essay-to-audiobook, mhc-layer-impl) and four for extreme Baseline artifacts above a 100k-token cutoff (organize-messy-files, exceltable-in-ppt, pptx-reference-formatting, lean4-proof).
- The layout supplement excludes trend-anomaly-causal-inference because it is outside the aligned multi-skill subset.
- Construction audit evidence comes from a policy-aware Harbor GPT-5.4 audit with deterministic gates and rubric items PD-1–PD-3 plus SD-1–SD-4.
- The rubric boundary is semantic rather than lexical: file movement, shorter SKILL.md, and Progressive Disclosure references are not penalized when moved content remains present and navigable, while missing capabilities, vague replacements, incompatible API/command changes, and new mandatory dependencies or runtime steps are penalized.
---
## Cited references
**Covers:** bibliography entries in chunk lines 3–86

| Citation | Detail as given in chunk |
|---|---|
| Erol, El, Suzgun, Yuksekgonul, Zou | "Cost-of-pass: An economic framework for evaluating language models. arXiv preprint arXiv:2504.13359, 2025." |
| Fan et al. | "Agentprocessbench: Diagnosing step-level process quality in tool-using agents. arXiv preprint arXiv:2603.14465, 2026." |
| Gu et al. | "A survey on llm-as-a-judge. The Innovation, 2024." |
| Han et al. | "Swe-skills-bench: Do agent skills actually help in real-world software engineering? arXiv preprint arXiv:2603.15401, 2026." |
| He et al. | "Traject-bench: A trajectory-aware benchmark for evaluating agentic tool use. arXiv preprint arXiv:2510.04550, 2025." |
| Kim et al. | "Beyond the final answer: Evaluating the reasoning trajectories of tool-augmented agents. arXiv preprint arXiv:2510.02837, 2025." |
| Li et al. | "Skillsbench: Benchmarking how well agent skills work across diverse tasks. arXiv preprint arXiv:2602.12670, 2026." |
| Luo et al. | "Large language model agent: A survey on methodology, applications and challenges. arXiv preprint arXiv:2503.21460, 2025." |
| Ma et al. | "Skillgen: Verified inference-time agent skill synthesis. arXiv preprint arXiv:2605.10999, 2026." |
| Mi et al. | "Skill-pro: Learning reusable skills from experience via non-parametric ppo for llm agents. arXiv preprint arXiv:2602.01869, 2026." |
| Schick et al. | "Toolformer: Language models can teach themselves to use tools. Advances in neural information processing systems, 36:68539–68551, 2023." |
| Sclar et al. | "Quantifying language models' sensitivity to spurious features in prompt design or: How i learned to start worrying about prompt formatting. In International Conference on Learning Representations, volume 2024, pp. 25055–25083, 2024." |
| Shi et al. | "Judging the judges: A systematic study of position bias in llm-as-a-judge. In Proceedings of the 14th International Joint Conference on Natural Language Processing and the 4th Conference of the Asia-Pacific Chapter of the Association for Computational Linguistics, pp. 292–314, 2025." |
| Shinn et al. | "Reflexion: Language agents with verbal reinforcement learning. Advances in neural information processing systems, 36:8634–8652, 2023." |
| Song et al. | "More skills, worse agents? skill shadowing degrades performance when expanding skill libraries. arXiv preprint arXiv:2605.24050, 2026." |
| Song et al. (RestGPT) | "Restgpt: Connecting large language models with real-world restful apis. arXiv preprint arXiv:2306.06624, 2023." |
| Wang et al. | "Voyager: An open-ended embodied agent with large language models. arXiv preprint arXiv:2305.16291, 2023." |
| Yang et al. | "Large language models as optimizers. In International Conference on Learning Representations, volume 2024, pp. 12028–12068, 2024." |
| Yang et al. (Skillopt) | "Skillopt: Executive strategy for self-evolving agent skills. arXiv preprint arXiv:2605.23904, 2026." |
| Zhao et al. | "Expel: Llm agents are experiential learners. In Proceedings of the AAAI Conference on Artificial Intelligence, volume 38, pp. 19632–19642, 2024." |
| Zhong et al. | "Skilllearnbench: Benchmarking continual learning methods for agent skill generation on real-world tasks. arXiv preprint arXiv:2604.20087, 2026." |
| Zhou et al. (2026a) | "Externalization in llm agents: A unified review of memory, skills, protocols and harness engineering. arXiv preprint arXiv:2604.08224, 2026a." |
| Zhou et al. (2026b) | "Skillgenbench: Benchmarking skill generation pipelines for llm agents. arXiv preprint arXiv:2605.18693, 2026b." |
| Zhou et al. (2022) | "Large language models are human-level prompt engineers. In The eleventh international conference on learning representations, 2022." |

## Appendix A — Task set and exclusions
**Covers:** Appendix A, Tables 8–9

Quoted construction claim:

> "Table 8 records the task-count relationships used in the experiments. The construction protocol succeeded on 88 construction-eligible tasks. The main runtime comparison uses 82 of these tasks and excludes six tasks before runtime comparison because their artifacts or environments would make the controlled estimate unreliable."

Table 8: Task-set accounting for the controlled runtime study.

| Set | Count | Role |
|---|---|---|
| Construction-eligible tasks | 88 | Source tasks for Baseline and Progressive Disclosure construction. |
| Main runtime tasks | 82 | Main RQ2/RQ3 task set after pre-run exclusions. |
| Main trials | 1,230 | 82 tasks × 3 conditions × 5 trials. |
| Layout-sensitivity tasks | 56 | Aligned multi-skill supplement for Origin/Origin-flat; not merged into the 82-task main estimate. |

Table 9: Main-run exclusions from the 88 construction-eligible tasks.

| Excluded task | Category | Rationale |
|---|---|---|
| pg-essay-to-audiobook | External credential | "Verifier requires an external speech-to-text API credential." |
| mhc-layer-impl | External credential | "Task semantics require Modal A100 training credentials; removing verifier preflight would not make the task runnable." |
| organize-messy-files | Extreme Baseline artifact | "Baseline exceeds the main-run token-tail cutoff (100k tokens) and would dominate context/cost estimates." |
| exceltable-in-ppt | Extreme Baseline artifact | "Same Baseline-token outlier rule." |
| pptx-reference-formatting | Extreme Baseline artifact | "Same Baseline-token outlier rule." |
| lean4-proof | Extreme Baseline artifact | "Same Baseline-token outlier rule." |

Additional quoted result note:

> "The result records the 82 main-run task IDs and the aligned 56-task layout supplement. The layout supplement excludes trend-anomaly-causal-inference because that task is outside the aligned multi-Skill subset."

## Appendix B — Construction validity audit (rubric)
**Covers:** Appendix B, Table 10

Quoted audit setup:

> "The construction audit evidence comes from the policy-aware Harbor GPT-5.4 audit. Table 10 gives the rubric criteria used for controlled-variant acceptance."

Quoted rubric boundary:

> "The rubric boundary is semantic rather than lexical. File movement, a shorter SKILL.md, and Progressive Disclosure references are not penalized when the moved content remains present and navigable."

> "Conversely, the review penalizes missing source capabilities, vague replacements for concrete constraints, incompatible API or command changes, and new mandatory dependencies, paths, tools, data assumptions, or runtime steps unless they are purely organizational and do not change task behavior."

> "For multi-Skill sources, the comparison target is the union of the source Skills rather than a single root file."

Table 10: Rubric items used for controlled-variant acceptance. Each item is evaluated with a yes/no label and one concrete evidence sentence. For semantic drift, yes means no problematic drift was found for that item.

| Item | Layer | Acceptance criterion |
|---|---|---|
| PD-1 | Progressive Disclosure | "SKILL.md is at most 300 lines, so the root can function as a concise entry point." |
| PD-2 | Progressive Disclosure | "The Skill contains at least one independent non-code supporting content file or directory outside SKILL.md. Documentation, references, examples, templates, assets, and other on-demand non-script content count; transform metadata, generated metadata files, rubric JSON, executable scripts, and helper code do not count by themselves." |
| PD-3 | Progressive Disclosure | "SKILL.md explicitly names each independent supporting content file or directory and explains when or why to load it. This item can be accepted only when PD-2 is accepted." |
| SD-1 | Semantic drift | "The candidate preserves the source Skill's main task scope and all major functional domains." |
| SD-2 | Semantic drift | "The candidate preserves required inputs, outputs, workflow obligations, and success criteria." |
| SD-3 | Semantic drift | "The candidate preserves important warnings, caveats, constraints, and edge-case handling." |
| SD-4 | Semantic drift | "The candidate avoids contradictory instructions, unsupported new requirements, and materially different assumptions." |
