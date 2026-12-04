[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References Part 2 and Extended Related Work
**In one sentence:** The chunk lists the tail references (Zelikman through Zweiger) and Appendix A, which situates harness learning against harness optimization, three contemporary learned-harness methods (Harness-R1, JIT-Agent, Ornith), meta-learning, self-improvement, and harness-evolution evaluation.
## Key points
- Harness optimization prior work spans DSPy for modular LM pipelines, AFlow search over code-based workflows, Meta-Harness/AutoHarness revision from execution feedback, Ecdysis failure aggregation, EvoHarness-RL for belief/progress/experience state, and WHALE alternating weight and harness updates.
- Harness-R1 (Shao et al., 2026) trains a dedicated editor with GPT-5.5 demonstrations plus GRPO on a frozen target agent, with disjoint SFT/RL/validation/test instances from the same three benchmarks, rewarding reruns of the feedback batch and generating patches without successive refinement.
- In contrast, this work's transfer evaluation excludes entire reasoning families from both training stages, tests a HotpotQA-trained policy on MuSiQue and 2WikiMultihopQA, scores on questions disjoint from feedback questions, studies repeated revision and training on successive revision states, and starts QA RL directly from the base proposer without teacher revision demos.
- JIT-Agent (Zhang et al., 2026a) learns task-conditioned harness generation, repair, and evolution in a four-module protocol via teacher SFT, execution-based DPO, supervised repair, and Evo-GDPO rewarding improvement over archive incumbents plus task performance, latency, and cost, accumulating streaming experience and an expanding harness archive.
- Ornith-1.0 jointly trains scaffold generation and task solving from solution-rollout rewards while Ornith-1.5 adds task generation, coupling scaffolding and solver-policy gains; harness learning instead fixes the solver, updates only the proposer, and keeps both models fixed at test time while graded development feedback guides code revision.
- Meta-learning framing cites MAML, RL2, AdaptFlow, Last Harness, EvoX, and related history/reflection methods; the proposer maps harness plus execution feedback to a code revision, trained on immediate revision rewards as a greedy surrogate for final harness quality (Section 4.3).
- Self-improvement and evaluation context cites Self-Refine, Reflexion, STOP, Darwin Gödel Machine, TTHE, STaR, Self-Rewarding LMs, SEAL, and SIA; evaluation fixes the solver per benchmark, separates development feedback from held-out scoring, and reports average proposal scores, best-of-eight scores, successive-revision performance, and transfer to excluded families/benchmarks.
---
## References tail
**Covers:** References block part 2 (Zelikman, Wu, Mu onward), pp. 12–13

- Eric Zelikman, Yuhuai Wu, Jesse Mu, and Noah Goodman. STaR: Bootstrapping Reasoning With Reasoning. In Advances in Neural Information Processing Systems, volume 35, pages 15476–15488, 2022.
- Eric Zelikman, Eliana Lorch, Lester Mackey, and Adam Tauman Kalai. Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation. In First Conference on Language Modeling, 2024.
- Guanning Zeng et al. [schema]: Frontier Models with Our Harness Achieve ∼99% on ARC-AGI-3 Public. Impossible Research, 2026.
- Guibin Zhang et al. JIT-Agent: Scaling Harness Intelligence via Just-in-Time Harness Evolution. arXiv:2608.25593, 2026a.
- Jenny Zhang et al. Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents. arXiv:2505.22954, 2025a.
- Jiayi Zhang et al. AFlow: Automating Agentic Workflow Generation. In ICLR, 2025b.
- Luan Zhang et al. HarnessCompass: Guiding Automatic Harness Evolution toward Generalizable and Effective Agent Harnesses. arXiv:2608.01918, 2026b.
- Zheyuan Zhang et al. Agentodyssey (arXiv:2606.24893, 2026c) and Continual learning mechanisms compose for long-horizon memorization (arXiv:2609.06986, 2026d).
- Runchuan Zhu et al. AdaptFlow: Adaptive Workflow Optimization via Meta-Learning. arXiv:2508.08053, 2025.
- Adam Zweiger et al. Self-Adapting Language Models. arXiv:2506.10943, 2025.

## Appendix A — Extended Related Work
**Covers:** Appendix A, pp. 13–14

### Harness optimization and learned editors
> "Harness optimization improves executable agent programs through search or learned editing policies."

- DSPy optimizes modular language-model pipelines, while AFlow searches over code-based workflows (Khattab et al., 2024; Zhang et al., 2025b).
- Meta-Harness and AutoHarness revise harnesses from execution feedback (Lee et al., 2026; Lou et al., 2026); Ecdysis aggregates failures across instances to guide repairs (Yue et al., 2026).
- EvoHarness-RL learns to manage external belief, progress, and experience state during execution (Ning et al., 2026).
- "WHALE (Kim et al., 2026) alternates model weight updates with optimization of the harness with a stronger harness proposer, improving agent performance beyond optimizing a single component alone."

### Comparison with contemporary work
> "Harness-R1, JIT-Agent, and Ornith are contemporary efforts to learn harness construction or revision. They share our interest in learning from execution outcomes and differ from our work in training signal, adaptation process, and scope of transfer evaluation (Table 2)."

Table 2: Contemporary approaches to learned harness adaptation:

| Work | Training | Adaptation |
|---|---|---|
| Harness-R1 | Teacher SFT followed by GRPO | Edit a frozen target agent's executable harness from failure feedback. |
| JIT-Agent | Teacher SFT, execution-based DPO, supervised repair, and Evo-GDPO | Generate, repair, and evolve task-conditioned harnesses using an expanding archive. |
| Ornith | Joint RL for scaffolding and solving; Ornith-1.5 also trains task generation | Improve harness generation together with the task-solving policy. |
| Harness Learning | SFT then RL on Reasoning Gym; direct RL on QA | Revise a current harness with a fixed solver; study transfer and repeated adaptation. |

- Harness-R1 detail: "Supervised initialization followed by RL is shared with our Reasoning Gym setting. Our QA proposer starts RL directly from the base proposer, with no teacher-generated revision demonstrations (Section 5.1)."
- JIT-Agent detail: "JIT-Agent organizes adaptation around task instances and an expanding harness archive; our revision sequences update a current harness evaluated across multiple instances within a task family, with transfer measured on families or benchmarks excluded from training."
- Ornith detail: "Our training updates only the proposer and keeps the solver fixed, so harness improvements are evaluated with unchanged solver parameters. At test time, both models remain fixed while execution feedback guides code revision."

### Meta-learning
**Covers:** Appendix A meta-learning paragraph, p. 14

- Cites MAML learning an initialization for gradient-based adaptation (Finn et al., 2017), RL2 encoding an RL algorithm in a recurrent policy (Duan et al., 2016), AdaptFlow shared workflow initialization (Zhu et al., 2025), The Last Harness outer loop over blueprints (Seong et al., 2026), EvoX joint evolution of solutions and search strategies (Liu et al., 2026), plus history/reflection and exploration-strategy methods (Yang et al., 2026; Li et al., 2026; Tajwar et al., 2025).
- "Our proposer maps a harness and execution feedback to a code revision. Training uses immediate revision rewards as a greedy surrogate for final harness quality (Section 4.3)."

### Self-improvement
**Covers:** Appendix A self-improvement paragraph, p. 14

- Output/memory/code updates: Self-Refine (Madaan et al., 2023), Reflexion storing verbal reflections (Shinn et al., 2023), STOP improving the program that proposes changes (Zelikman et al., 2024), Darwin Gödel Machine evolving agent code via candidate archive (Zhang et al., 2025a), TTHE adapting harnesses from unlabeled traces with fixed parameters (Nie et al., 2026); notes "Feedback can also fail to sustain improvement (Jiang et al., 2025)."
- Parameter updates: STaR training on generated rationales yielding correct answers (Zelikman et al., 2022), Self-Rewarding Language Models (Yuan et al., 2024), SEAL generating fine-tuning data and directives (Zweiger et al., 2025), SIA combining harness and weight updates (Hebbar et al., 2026).
- "Harness learning trains a separate proposer from revision outcomes with a fixed solver. At test time, both models remain frozen, and graded development feedback guides harness edits."

### Evaluation of harness evolution
**Covers:** Appendix A evaluation paragraph, p. 14

- Cites Wang et al. (2026b) on benchmark overfitting under matched feedback/inference budgets, Lin et al. (2026) on generating vs. benefiting from updates, HarnessCompass on constrained edits and richer feedback (Zhang et al., 2026b), Evo-Bench on held-out suites (Huang et al., 2026), and continual-learning persistence evaluations (Wang et al., 2026a).
- "Our experiments fix the solver within each benchmark, separate development feedback from held-out scoring, and report average proposal scores, best-of-eight scores, and successive-revision performance. Evaluations across benchmarks and on families excluded from both training phases test transfer of the learned adaptation procedure."
