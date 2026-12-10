[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Other Variants, Training Systems, Tasks, Limitations and Conclusion
**In one sentence:** Terminal-RSI positions fixed asymmetric clipping, critic inheritance, turn-aware credit, and evolving rewards against alternative stabilizers, async training systems, and task-construction curricula, then reports 50.58% macro-average success while listing causal-attribution, evaluation, verification, and scope limits.
## Key points
- Other update stabilizers use length-normalized sequence ratios, second-moment token masking, or mismatch-adaptive clipping, whereas Terminal-RSI adopts fixed asymmetric clipping [47, 53, 54].
- Critic-based alternatives leverage learned value baselines, initialization, and skip-observation credit assignment [13, 49, 50], while other formulations regress log-ratios toward optimal advantages, approximate critic-free mirror descent, or center prefix-conditional scores [26, 32, 40, 52].
- Long-interaction pipelines support interaction-chunk optimization with persistent runtime states and pair synthesized tasks with mismatch-controlled asynchronous updates, enabling direct policy optimization on capable base models without supervised fine-tuning [16, 33].
- Distributed RL architectures decouple actor trajectory generation from learner policy updates [5, 8, 30], and scalable post-training infrastructures bridge distributed model-parallel training backends with high-throughput structured rollout execution engines [38, 55, 56].
- Task curricula include TerminalTraj, CLI-Gym, Terminal-TaskGen, SkillSynth, CLI-Universe, RST, Environment Evolution, and Terminal-Universe, complementing Terminal-RSI's critic handoff and reward calibration, while SWR and LHTB separate progress resolution from feedback frequency [20–22].
- Terminal-RSI-27B reaches 50.58% macro-average success, with 19.84% on Terminal-Bench 4.0, 86.52% on Terminal-Bench 2.1, 16.95% on Terminal-Bench 3.0, and 79.00% on Terminal-Bench Hard.
- LHTB process reward rises from 0.21 to 0.37 with 5/46 strict completions; SWR100 reaches 6.00%, twice Base but unchanged after RPR-1.
- Stated limits: three evaluations do not replace independent seeds, checkpoint selection needs protected validation, tests certify enforced requirements only with a Rust–C native-architecture gap, SWR100 is training-disjoint with broader overlap incompletely audited, and five stages of one 27B backbone establish neither scaling laws nor universal monotonicity.
---
## Other update and critic variants
**Covers:** related-work tail, paragraph "[1, 14, 35, 36, 48]. Other"

Verbatim claim from the chunk:

> "[1, 14, 35, 36, 48]. Other variants stabilize updates through length-normalized sequence ratios, secondmoment token masking, or mismatch-adaptive clipping, whereas Terminal-RSI adopts fixed asymmetric clipping [47, 53, 54]."

> "Meanwhile, critic-based approaches leverage learned value baselines, initialization, and skip-observation credit assignment [13, 49, 50]. Alternative formulations regress log-ratios toward optimal advantages, approximate critic-free mirror descent, center prefix-conditional scores [26, 32, 40, 52]."

No new numbers or mechanisms beyond these contrasts are given in the chunk.

## Long-interaction and asynchronous training systems
**Covers:** related-work paragraph "Long-interaction and asynchronous training systems"

Verbatim claims from the chunk:

> "Recent agentic training pipelines support interaction-chunk optimization with persistent runtime states and couple synthesized tasks with mismatchcontrolled asynchronous updates, enabling direct policy optimization on capable base models without supervised fine-tuning [16, 33]."

> "Concurrently, distributed reinforcement learning architectures decouple actor trajectory generation from learner policy updates across varying compute scales to maximize system throughput [5, 8, 30]."

> "Furthermore, scalable post-training infrastructures accelerate large-scale reinforcement learning by bridging distributed model-parallel training backends with high-throughput structured rollout execution engines [38, 55, 56]."

## Tasks, environments, and the object of recursion
**Covers:** related-work paragraph "Tasks, environments, and the object of recursion"

Verbatim claims from the chunk:

> "TerminalTraj supplies executable-verified trajectories, while CLI-Gym constructs repair tasks by environment inversion [25, 45]."

> "Terminal-TaskGen combines adapted and skill-synthesized data; SkillSynth samples scenario–skill graphs; CLI-Universe grounds fail-to-pass tasks in technical documentation [6, 15, 31]."

> "RST recursively expands aligned solutions, environments, and verifiers and studies multistage supervised and policy optimization [19]."

> "Environment Evolution schedules scenario and skill complexity; Terminal-Universe reconstructs environments from trajectories [7, 44]."

> "These construction curricula complement our critic handoff and reward calibration."

> "SWR and LHTB separate progress resolution from feedback frequency [20–22]."

## Limitations and Conclusion — Section 5
**Covers:** Section 5 "Limitations and Conclusion," p. 13 in chunk

| Limitation heading | Verbatim statement in chunk |
|---|---|
| Causal attribution | "Compute-matched alternation, isolated TB-GAE, matched online reward, and inherited-versus-reset critic controls remain necessary. Stage-specific learning rates, rewards, and initialization change together; estimator identities and offline rescoring do not isolate their training effects." |
| Evaluation and selection | "Three evaluations do not replace independent training seeds or establish statistical superiority. Checkpoint selection requires protected validation, not adaptation to final benchmarks." |
| Verification coverage | "Tests certify enforced requirements only: the Rust–C case exposes a nativearchitecture gap. Reward calibration may retain shortcuts, while replay filtering may discard useful behavior." |
| Scope | "SWR100 is training-disjoint; broader repository and pretraining overlap remain incompletely audited. Five stages of one 27B backbone establish neither scaling laws nor universal monotonicity." |

Concluding results, verbatim:

> "Terminal-RSI coordinates verified rewriting, critic-inheriting refinement, turn-aware credit, and evolving rewards. Terminal-RSI-27B reaches **50.58%** macro-average success, with **19.84%** on **Terminal-Bench** **4.0**, **86.52%** on **Terminal-Bench** **2.1**, **16.95%** on **Terminal-Bench** **3.0**, and **79.00%** on **Terminal-Bench** **Hard**. LHTB process reward rises from 0.21 to **0.37** with **5/46** strict completions; SWR100 reaches **6.00%**, twice Base but unchanged after RPR-1."

Open question stated in the chunk:

> "Controlled studies should establish how these components interact under matched training budgets. Matched task exposure, inference budgets, and checkpoint selection would distinguish the separate contributions of critic transfer and reward evolution."

## References fragment in this chunk
**Covers:** References [1]–[29] as printed on pp. 13–14 of the chunk

The chunk reproduces reference entries [1] through [29], including REINFORCE-style optimization [1], IMPALA [5], SkillSynth/skill-graph synthesis [6], Environment Evolution [7], AReaL [8], single-rollout asynchronous optimization [13], REINFORCE++ [14], CLI-Universe [15], TMax [16], RST/recursive synthesis [19], SWR/LHTB entries [20–22], score centering [26], Terminal-Bench 4.0 [27], and Terminal-Bench [28]. No factual claims beyond bibliographic details are used from this fragment.
