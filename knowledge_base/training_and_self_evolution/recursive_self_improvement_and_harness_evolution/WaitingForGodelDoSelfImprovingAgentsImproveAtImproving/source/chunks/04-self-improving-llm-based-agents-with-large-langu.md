# **Self-improving LLM-based agents** With large language

**Self-improving LLM-based agents** With large language
models, weights can be self-modified by training on selfgenerated data, from filtered outputs (Zelikman et al., 2022;
Huang et al., 2023; Gulcehre et al., 2023; Singh et al., 2024)
and self-generated experience (Surina et al., 2025; Yuksekgonul et al., 2026) to self-distillation from feedback (Hübotter et al., 2026), self-written updates (Zweiger et al., 2025)
and self-proposed tasks (Zhao et al., 2025; Havrilla et al.,
2025). Other methods leave the weights fixed and instead
target model outputs, prompts, workflows and entire agent
implementations. Self-Refine (Madaan et al., 2023) revises
outputs using self-generated feedback, prompt optimisers
such as APE (Zhou et al., 2023), OPRO (Yang et al., 2024a),
DSPy (Khattab et al., 2024) and GEPA (Agrawal et al.,
2026) optimise prompts, and AFlow (Zhang et al., 2025)
searches over workflows. GPTSwarm (Zhuge et al., 2024)
represents agents as computational graphs and automatically optimises their prompts and connections. AlphaEvolve
(Novikov et al., 2025) uses LLM-guided evolutionary search
to discover and optimise algorithms, including components
of AI training infrastructure. ADAS (Hu et al., 2025) and
Meta-Harness (Lee et al., 2026) use a fixed meta agent to
write the code of another agent, while Gödel Agent (Yin
et al., 2025), SICA (Robeyns et al., 2025) and the Darwin

Gödel Machine (Zhang et al., 2026b) permit agents to modify their own harness implementations. Harness [2] (Xu et al.,
2026) and Prime Agent (Karten et al., 2026) extend harness
adaptation across tasks. These systems provide settings for
studying whether self-modification improves not only task
performance but also the ability to produce further improvements.

**Improving the improvement process.** Several methods
modify how subsequent improvements are proposed, evaluated or selected. Promptbreeder (Fernando et al., 2024)
evolves mutation prompts alongside task prompts. STOP
(Zelikman et al., 2024) recursively rewrites a programimprovement scaffold and compares the resulting improver
with its seed on downstream optimisation tasks, providing a
precedent for evaluating self-modification through improving ability. Hyperagents (Zhang et al., 2026c), extending the
Darwin Gödel Machine (Zhang et al., 2026b), jointly evolve
task-solving and self-modification code across domains, reporting benefits over a fixed-meta-agent ablation and transfer of meta-level improvements. The Huxley–Gödel Machine (Wang et al., 2026) identifies a mismatch between
coding performance and metaproductivity, using descendant performance to guide archive expansion. Our final
evaluation instead compares editors on common targets,
controlling for the different opportunities encountered along
evolutionary branches. This evaluation also connects to
learned-optimiser research, which assesses update procedures across optimisation problems (Andrychowicz et al.,
2016; Wichrowska et al., 2017). Other work targets the
feedback guiding improvement: Self-Rewarding Language
Models (Yuan et al., 2024) report improved reward assessment during iterative training, while the Red Queen Gödel
Machine (Iacob et al., 2026) co-evolves agents and evaluators. Such changes may support better subsequent updates,
but their contribution must be distinguished from improvements in task performance or evaluator quality alone.

**Benchmarks** **and** **measurement** **of** **self-improvement.**
StreamBench (Wu et al., 2024), SEA-Eval (Jiang et al.,
2026) and SEAGym (Zheng et al., 2026) evaluate whether
agents improve at tasks from experience accumulated over
a task stream, while EvoPathBench (Lin et al., 2026) tests
frozen checkpoints throughout evolution on held-out tasks.
In all of these, the procedure that updates the agent is fixed;
we instead test whether self-modification improves that procedure itself. Other benchmarks assess capabilities relevant
to AI development, including kernel generation (Ouyang
et al., 2025), post-training (Rank et al., 2026), training-data
strategies (Meng et al., 2026), training algorithms (Chi et al.,
2026), evaluator design (Zhang et al., 2026d) and broader
AI R&D (Wijk et al., 2025; RSI-Exam Team, 2026; Chen
et al., 2026). These evaluations measure adaptation or capabilities that can contribute to AI development, but do not

8

**Waiting for Gödel:** **Do Self-Improving Agents Improve at Improving?**

by themselves isolate whether self-modification strengthens
improving ability. Our editor comparisons directly target
that contribution.

**6. Discussion and Conclusion**

**Model** **weights** **induce** **different** **types** **of** **self-**
**modifications than evolved harnesses.** By introducing a
new measurement for RSI that deconfounds improvement
on a benchmark from the capability to self-improve, we
shed light on the mechanisms behind current approaches
to RSI. We found that stronger base models improve
which interventions an editor chooses, whereas evolved
harnesses mainly streamline how those interventions are
executed. In our experiments, harness evolution mostly
codifies routines that a capable initial agent can already
discover and perform on its own (such as log analysis, patch
validation, and regression checks). This aligns with recent
findings that simple agentic loops with minimal tools can
match elaborate workflows, with performance governed
primarily by the underlying base model (Moalla et al., 2026;
Tsoukalas et al., 2026; Brilliantov et al., 2026; Fan et al.,
2026b). Additional harness structure can also backfire if
accumulated instructions mislead later edits or narrow the
editor’s search strategies.

This contrast between intervention choice and execution also
separates edit quality from editing efficiency. Evolved editors tend to generate fewer tokens per edit. If these savings
translate into faster or cheaper iterations, self-modification
could accelerate progress by enabling more improvement
attempts within a fixed budget, even without increasing the
gain from any single edit.

**The starting harness shapes the scope for improvement.**
The scope and headroom for improvement also depend on
the starting harness. Our Hyperagents experiments show
changing the starting prompt to explicitly state the path
to evaluation history recovers much of the apparent benefit of editor evolution, motivating our comparisons against
a well-informed initial editor. More generally, a prompt
change that elicits useful behaviour could be supplied at
initialisation or discovered through self-editing. For example, an instruction to explore creative interventions might
encourage a broader search; if beneficial, adding it through
self-editing would register as an improvement in editing
ability, whereas including it from the start would raise the
baseline. As with any measurement of improvement, editor
advantage is relative to a starting point: the initial harness
determines which editing capabilities are already available
and which remain to be acquired through self-modification.

**Broadening** **the** **scope** **of** **self-modification.** Although
our setting permits open-ended modification, this may offer

limited scope for improving editing ability. Parts of our
control loop, including parent selection and evaluation tasks,
are fixed. The small editor advantages observed here therefore do not rule out... The affordances of the agent define
which aspects of the system it can change. These fixed
constraints serve as “laws of physics” within the agent’s environment. Although our setting permits open-ended modification, this may offer limited scope for improving editing
ability. Parts of our control loop, including parent selection and evaluation tasks, are fixed. Therefore, small editor
advantages observed here do not rule out the possibility
that current models could produce robustly better improvers
given broader affordances for self-modification.

In particular, becoming a better improver likely involves
recognising which capabilities to improve next. Agents
could construct and expand curricula of tasks at the edge
of their capabilities (Leibo et al., 2019; Clune, 2019), allocating an experimental budget to identify bottlenecks and
test interventions that address them. Adding the model’s
weights to the set of things the agent can modify would
enable more fundamental changes that cannot readily be
expressed through prompts, tools or control flow. Such
modifications could arise through model-directed training,
including the generation of training data and training algorithms (Rank et al., 2026; Li et al., 2026; Meng et al., 2026;
Kirsch et al., 2020), or through weight-space programming,
in which agents directly inspect and edit neural network
weights (Takehi et al., 2026; Fan et al., 2026a; Schmidhuber,
1992).

The scope of self-modification could extend even beyond
software to the hardware on which the agents run. The
Gödel machine invests in faster computational hardware
when it can prove that doing so increases its expected cumulative reward (Schmidhuber, 2003). Each expansion of
the agent’s affordances brings previously fixed aspects of
the system under the agent’s control; in the limit, its effective “laws of physics” could reduce to the actual laws
of physics. We focus on harness modifications as an initial test of whether self-modification can produce better
self-improvers while keeping model weights and hardware
fixed. It is an open question whether broader forms of
self-modification would enable current models to produce
robustly better improvers, as measured by our evaluation.
Another extension of scope is to view an entire organization
or society as the recursively self-improving system, wherein
humans and agents co-evolve to improve each other. Extending our evaluation to the setting where humans are in
the loop poses an interesting and important challenge, since
one cannot make counterfactual interventions on humans or
human groups.

**From editor advantage to sustained feedback.** A positive editor advantage shows that self-modification improves

9

**Waiting for Gödel:** **Do Self-Improving Agents Improve at Improving?**

the ability to produce further improvements. Finding one
such instance does not establish that this advantage creates a
persistent feedback loop. Connecting local gains in editing
ability to sustained recursive improvement requires measuring how these gains accumulate as the system develops.

As AI systems take greater control over their own development, assessing their potential and risks requires understanding how self-modification changes their capacity for further
improvement. Measuring the recursive mechanism directly
provides a blueprint for evaluations that can be run under
controlled conditions before deployment, and extended as
self-modification reaches model weights, training recipes
and eventually hardware. Recursive feedback is easiest to
steer while it is still weak, which is when trajectories are
least likely to reveal it.

**Impact Statement**

**Measuring RSI** Recursive self-improvement (RSI) may
increase risks from AI misuse or misalignment. Misalignment in the initial system could perpetuate through successors, while capability progress from automated AI R&D
enables both good and bad actors. This makes effectively
measuring RSI essential for companies, regulators, and the
broader public. We contribute a method for measuring RSI
that is focused on process (improving at self-improving)
rather than outcomes (increasing benchmark scores). We
believe our approach is more robust to false negatives and
false positives than current methods, allowing it to inform
costly decisions about whether to proceed with further AI
R&D on the threshold of RSI. However, methods for measuring RSI can also guide the development of more capable
AI systems, so our evaluation must be used responsibly and
judiciously.
