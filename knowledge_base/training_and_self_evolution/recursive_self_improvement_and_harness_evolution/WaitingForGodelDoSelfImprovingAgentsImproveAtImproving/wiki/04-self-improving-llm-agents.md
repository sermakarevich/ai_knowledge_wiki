[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Self-improving LLM-based Agents
**In one sentence:** The chunk surveys weight-changing versus fixed-weight self-improvement methods, harness-rewriting agents, prior work on improving the improvement process, benchmarks that do not isolate improving ability, and the paper's discussion conclusions about what evolved harnesses actually change and what would be needed for sustained recursive improvement.
## Key points
- With large language models, weights can be self-modified by training on self-generated data: filtered outputs, self-generated experience, self-distillation from feedback, self-written updates, and self-proposed tasks.
- With weights fixed, other methods target outputs, prompts, workflows, and whole agent implementations, including Self-Refine for output revision, APE, OPRO, DSPy, and GEPA for prompt optimisation, AFlow for workflow search, and GPTSwarm as optimisable computational graphs.
- AlphaEvolve uses LLM-guided evolutionary search to discover and optimise algorithms, including components of AI training infrastructure.
- ADAS and Meta-Harness use a fixed meta agent to write another agent's code, while Gödel Agent, SICA, the Darwin Gödel Machine, Harness [2], and Prime Agent permit agents to modify their own harness implementations or extend adaptation across tasks.
- Prior work on improving the improvement process includes Promptbreeder evolving mutation prompts alongside task prompts, STOP recursively rewriting a program-improvement scaffold, Hyperagents jointly evolving task-solving and self-modification code, the Huxley–Gödel Machine using descendant performance to guide archive expansion, Self-Rewarding Language Models reporting improved reward assessment, and the Red Queen Gödel Machine co-evolving agents and evaluators.
- StreamBench, SEA-Eval, SEAGym, and EvoPathBench evaluate improvement from experience or frozen checkpoints, but keep the update procedure fixed, while AI-development capability benchmarks measure adaptation or contributory capabilities without isolating whether self-modification strengthens improving ability.
- In the paper's discussion, stronger base models improve which interventions an editor chooses whereas evolved harnesses mainly streamline execution by codifying routines such as log analysis, patch validation, and regression checks, can backfire when accumulated instructions mislead later edits, and tend to generate fewer tokens per edit.
- The paper concludes that editor advantage is relative to the starting harness, that fixed parts of the control loop limit scope for improving editing ability, that broader affordances could include curricula, model-directed training, weight-space programming, hardware investment, or human-in-the-loop co-evolution, and that one positive editor advantage does not establish a persistent feedback loop.

---
## Weight-based self-improvement
**Covers:** Related work, "Self-improving LLM-based agents" paragraph 1, sentences 1–2

With large language models, weights can be self-modified by training on self-generated data, from:
- filtered outputs (Zelikman et al., 2022; Huang et al., 2023; Gulcehre et al., 2023; Singh et al., 2024);
- self-generated experience (Surina et al., 2025; Yuksekgonul et al., 2026);
- self-distillation from feedback (Hübotter et al., 2026);
- self-written updates (Zweiger et al., 2025);
- self-proposed tasks (Zhao et al., 2025; Havrilla et al., 2025).

## Fixed-weight improvement of outputs, prompts, and workflows
**Covers:** Related work, "Self-improving LLM-based agents" paragraph 1, sentences 3–6

Other methods leave the weights fixed and instead target model outputs, prompts, workflows and entire agent implementations:
- Self-Refine (Madaan et al., 2023) revises outputs using self-generated feedback.
- Prompt optimisers such as APE (Zhou et al., 2023), OPRO (Yang et al., 2024a), DSPy (Khattab et al., 2024) and GEPA (Agrawal et al., 2026) optimise prompts.
- AFlow (Zhang et al., 2025) searches over workflows.
- GPTSwarm (Zhuge et al., 2024) "represents agents as computational graphs and automatically optimises their prompts and connections."
- AlphaEvolve (Novikov et al., 2025) "uses LLM-guided evolutionary search to discover and optimise algorithms, including components of AI training infrastructure."

## Agents that rewrite harness implementations
**Covers:** Related work, "Self-improving LLM-based agents" paragraph 1, sentences 6–9

- ADAS (Hu et al., 2025) and Meta-Harness (Lee et al., 2026) "use a fixed meta agent to write the code of another agent."
- Gödel Agent (Yin et al., 2025), SICA (Robeyns et al., 2025) and the Darwin Gödel Machine (Zhang et al., 2026b) "permit agents to modify their own harness implementations."
- Harness [2] (Xu et al., 2026) and Prime Agent (Karten et al., 2026) "extend harness adaptation across tasks."
- Per the chunk: "These systems provide settings for studying whether self-modification improves not only task performance but also the ability to produce further improvements."

## Improving the improvement process
**Covers:** Related work, "Improving the improvement process" subsection

Several methods modify how subsequent improvements are proposed, evaluated or selected:
- Promptbreeder (Fernando et al., 2024) "evolves mutation prompts alongside task prompts."
- STOP (Zelikman et al., 2024) "recursively rewrites a program-improvement scaffold and compares the resulting improver with its seed on downstream optimisation tasks," described as "providing a precedent for evaluating self-modification through improving ability."
- Hyperagents (Zhang et al., 2026c), extending the Darwin Gödel Machine (Zhang et al., 2026b), "jointly evolve task-solving and self-modification code across domains, reporting benefits over a fixed-meta-agent ablation and transfer of meta-level improvements."
- The Huxley–Gödel Machine (Wang et al., 2026) "identifies a mismatch between coding performance and metaproductivity, using descendant performance to guide archive expansion."
- The paper contrasts its own evaluation: "Our final evaluation instead compares editors on common targets, controlling for the different opportunities encountered along evolutionary branches," also connecting to learned-optimiser research assessing "update procedures across optimisation problems (Andrychowicz et al., 2016; Wichrowska et al., 2017)."
- Other work targets feedback guiding improvement: Self-Rewarding Language Models (Yuan et al., 2024) "report improved reward assessment during iterative training," while the Red Queen Gödel Machine (Iacob et al., 2026) "co-evolves agents and evaluators."
- Caveat stated in the chunk: "Such changes may support better subsequent updates, but their contribution must be distinguished from improvements in task performance or evaluator quality alone."

## Benchmarks and measurement of self-improvement
**Covers:** Related work, "Benchmarks and measurement of self-improvement" subsection

| Benchmark / evaluation | What it measures, per the chunk | Limitation stated in the chunk |
|---|---|---|
| StreamBench (Wu et al., 2024), SEA-Eval (Jiang et al., 2026), SEAGym (Zheng et al., 2026) | Whether agents improve at tasks from experience accumulated over a task stream | The procedure that updates the agent is fixed |
| EvoPathBench (Lin et al., 2026) | Tests frozen checkpoints throughout evolution on held-out tasks | The procedure that updates the agent is fixed |
| Capability evaluations: kernel generation (Ouyang et al., 2025), post-training (Rank et al., 2026), training-data strategies (Meng et al., 2026), training algorithms (Chi et al., 2026), evaluator design (Zhang et al., 2026d), broader AI R&D (Wijk et al., 2025; RSI-Exam Team, 2026; Chen et al., 2026) | Adaptation or capabilities that can contribute to AI development | Do not by themselves isolate whether self-modification strengthens improving ability |

The chunk's contrast: "we instead test whether self-modification improves that procedure itself," and "Our editor comparisons directly target that contribution."

## Discussion and Conclusion
**Covers:** Section 6, "Discussion and Conclusion," plus Impact Statement, as contained in the chunk

### Model weights induce different types of self-modifications than evolved harnesses
The chunk states that by "introducing a new measurement for RSI that deconfounds improvement on a benchmark from the capability to self-improve," the paper sheds light on mechanisms behind current RSI approaches. Findings reported in the chunk:
- "Stronger base models improve which interventions an editor chooses, whereas evolved harnesses mainly streamline how those interventions are executed."
- Harness evolution "mostly codifies routines that a capable initial agent can already discover and perform on its own (such as log analysis, patch validation, and regression checks)."
- This "aligns with recent findings that simple agentic loops with minimal tools can match elaborate workflows, with performance governed primarily by the underlying base model (Moalla et al., 2026; Tsoukalas et al., 2026; Brilliantov et al., 2026; Fan et al., 2026b)."
- "Additional harness structure can also backfire if accumulated instructions mislead later edits or narrow the editor's search strategies."
- On quality versus efficiency: "Evolved editors tend to generate fewer tokens per edit. If these savings translate into faster or cheaper iterations, self-modification could accelerate progress by enabling more improvement attempts within a fixed budget, even without increasing the gain from any single edit."

### The starting harness shapes the scope for improvement
- The Hyperagents experiments show "changing the starting prompt to explicitly state the path to evaluation history recovers much of the apparent benefit of editor evolution, motivating our comparisons against a well-informed initial editor."
- General point: "a prompt change that elicits useful behaviour could be supplied at initialisation or discovered through self-editing," e.g. "an instruction to explore creative interventions might encourage a broader search; if beneficial, adding it through self-editing would register as an improvement in editing ability, whereas including it from the start would raise the baseline."
- Therefore: "editor advantage is relative to a starting point: the initial harness determines which editing capabilities are already available and which remain to be acquired through self-modification."

### Broadening the scope of self-modification
- The chunk notes that although the setting permits open-ended modification, scope for improving editing ability may be limited because "[p]arts of our control loop, including parent selection and evaluation tasks, are fixed."
- "The affordances of the agent define which aspects of the system it can change. These fixed constraints serve as 'laws of physics' within the agent's environment."
- Verbatim caution: "small editor advantages observed here do not rule out the possibility that current models could produce robustly better improvers given broader affordances for self-modification."
- Broader affordances named:
  - Recognising which capabilities to improve next; constructing and expanding "curricula of tasks at the edge of their capabilities (Leibo et al., 2019; Clune, 2019)," allocating experimental budget to identify bottlenecks and test interventions.
  - Adding model weights to what the agent can modify, through "model-directed training, including the generation of training data and training algorithms (Rank et al., 2026; Li et al., 2026; Meng et al., 2026; Kirsch et al., 2020)," or "weight-space programming, in which agents directly inspect and edit neural network weights (Takehi et al., 2026; Fan et al., 2026a; Schmidhuber, 1992)."
  - Hardware scope: "The Gödel machine invests in faster computational hardware when it can prove that doing so increases its expected cumulative reward (Schmidhuber, 2003)."
  - Limit statement: "in the limit, its effective 'laws of physics' could reduce to the actual laws of physics."
  - Current test framing: "We focus on harness modifications as an initial test of whether self-modification can produce better self-improvers while keeping model weights and hardware fixed."
  - Society-level extension: viewing "an entire organization or society as the recursively self-improving system, wherein humans and agents co-evolve to improve each other," with human-in-the-loop evaluation posing a challenge "since one cannot make counterfactual interventions on humans or human groups."

### From editor advantage to sustained feedback
- "A positive editor advantage shows that self-modification improves the ability to produce further improvements."
- "Finding one such instance does not establish that this advantage creates a persistent feedback loop."
- "Connecting local gains in editing ability to sustained recursive improvement requires measuring how these gains accumulate as the system develops."
- Broader rationale: "As AI systems take greater control over their own development, assessing their potential and risks requires understanding how self-modification changes their capacity for further improvement."
- Evaluation guidance: "Measuring the recursive mechanism directly provides a blueprint for evaluations that can be run under controlled conditions before deployment, and extended as self-modification reaches model weights, training recipes and eventually hardware."
- Timing claim: "Recursive feedback is easiest to steer while it is still weak, which is when trajectories are least likely to reveal it."

### Impact Statement
- "Recursive self-improvement (RSI) may increase risks from AI misuse or misalignment."
- "Misalignment in the initial system could perpetuate through successors, while capability progress from automated AI R&D enables both good and bad actors."
- Contribution claim: "We contribute a method for measuring RSI that is focused on process (improving at self-improving) rather than outcomes (increasing benchmark scores)."
- Robustness belief: the approach is "more robust to false negatives and false positives than current methods, allowing it to inform costly decisions about whether to proceed with further AI R&D on the threshold of RSI."
- Dual-use caution: "methods for measuring RSI can also guide the development of more capable AI systems, so our evaluation must be used responsibly and judiciously."
