[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Waiting for Gödel: Do Self-Improving Agents Improve at Improving? — Overview
**In one sentence:** The paper defines recursive self-improvement as a feedback mechanism where improvements also improve the ability to produce further improvements, and proposes isolating that mechanism by comparing initial and self-modified editors on the same targets rather than by looking for accelerating benchmark scores.
## Key points
- Recursive self-improvement (RSI) is defined as a feedback loop in which improvements to a system also make it better at producing further improvements.
- The paper distinguishes two roles — the editor making a modification and the target being modified — and defines editor advantage as the difference in the gains two editors achieve on a fixed target.
- The evaluation method compares initial and self-modified agents as editors of the same targets under matched budgets, with both editors and targets produced by self-referential edits from a single starting point.
- The study applies this method to self-modification of agent harnesses across five models and three benchmarks, keeping model weights fixed.
- Self-modification improves validation task performance across all models, but evolved editors do not consistently produce better edits than their initial counterparts, even with explicit selection for editor advantage.
- Evolved editors do generate fewer tokens per edit, suggesting gains in efficiency rather than edit quality.
- A rerun of the Hyperagents ablation reproduces the reported evolved-editor gap under the original prompt, but the gap substantially narrows when the starting prompt states the location of evaluation logs.
---
## Abstract
**Covers:** Abstract; 1. Introduction; 2. Measuring RSI: performance trajectory versus recursive mechanism (opening through lineage formalism)

The chunk contains the paper title, authors, abstract, full introduction, and the opening of Section 2 up to the self-edit lineage formalism.

Authors and correspondence as given in the chunk:

| Item | Value |
|---|---|
| Title | **Waiting for Gödel: Do Self-Improving Agents Improve at Improving?** |
| Authors | **Anja Surina** [1 2] **Thomas Foster** [1] **Louis Kirsch** [1] **Edward Hughes** [1] |
| Affiliations | 1 Inherent Laboratories 2 EPFL |
| Correspondence | Anja Surina <anja@inherentlaboratories.com> |

Central claims from the abstract:

- RSI is a feedback loop in which improvements to a system also improve further-improvement ability.
- Looking for accelerating benchmark performance can be misleading because benchmark improvements do not necessarily isolate changes in improving ability.
- Comparing initial and self-modified agents as editors of the same targets quantifies recursive self-improvement capability.
- Results show validation-task improvement across all models, no consistent evolved-editor advantage even with explicit selection for editor advantage, but fewer tokens per edit.
- A simple prompt change substantially narrows the evolved-editor advantage reported in prior work.

## 1. Introduction
**Covers:** Section 1, paragraphs on AI labs, safety measurement, benchmarks, self-improving systems, trajectory versus mechanism, and editor-advantage method

Frontier-laboratory context:

- The chunk states that frontier AI laboratories report models already play a substantial role in developing the next generation of AI systems, citing Anthropic (2026c), OpenAI (2026), Cunningham et al. (2026), and Google DeepMind (2026).
- The central question is quoted in the chunk as asking how much better systems become at autonomously developing the next generation, following Schmidhuber (1987) and Kirsch (2025).
- AI safety frameworks and emerging regulation are said to depend on measuring this feedback, while there is no widely accepted measurement protocol.

Existing evaluations and their limitation:

- Existing benchmarks measure capabilities relevant to the loop, including machine learning engineering, language-model post-training, research-level mathematics, training-data design, and autonomous AI R&D.
- The chunk states these evaluations determine whether agents can improve a model or research method, but not:

> _to_ _what_ _extend would a system left to modify itself become a better_ _improver?_

Self-improving systems:

- A self-improving agentic system is one where an agent modifies itself and the modified agent carries out the next modification.
- Modifications can target model weights through self-generated training data and training algorithms, or the harness — the code that runs the model, including prompts, tools, and control flow.
- These methods are evaluated by whether the loop raises reward on a pre-specified task distribution; the chunk states rising reward shows the agent became better at benchmark tasks, but not necessarily a better improver.

Trajectory versus mechanism:

- The mechanism underlying RSI is recursive feedback in which self-improvements improve the ability to produce further improvements.
- Accelerating benchmark performance is neither necessary nor sufficient evidence of that feedback: shrinking headroom can hide better improvers, while changes in improvement opportunities or axis rescaling can produce acceleration without them.
- Composite capability indices are said to face related interpretive limitations.
- Safety consequence stated verbatim in effect: a system whose self-modifications already produce better improvers may show flat or decelerating benchmark rewards, so the RSI mechanism could be in place in deployment before trajectory-based indicators register it.

Measurement method:

- Each self-edit changes both the agent making the next edit and the target it will edit; successive self-edit gains therefore mix changes in improving ability with changes in the target's opportunities for improvement.
- The proposed separation is to compare agents as improvers of the same target agents under matched budgets.
- Editor advantage is defined as the difference in the gains two editors achieve on a fixed target.
- Both editors and targets are products of self-referential edits from a single starting point, so no additional external factors are introduced.

Intended evidence:

- The aim is to identify robust instances where self-modifications improve both task performance and improver quality.
- Such instances link mechanism to trajectory because better improvers increase successive self-edit gains, even without necessarily producing accelerating benchmark scores.
- This would show improved ability to produce further improvements, a prerequisite of sustained RSI, but would not establish that recursive feedback persists indefinitely.

Reported study and results:

| Design element | Chunk statement |
|---|---|
| Scope | Harness-based self-improvement, model weights fixed |
| Scale | Five models and three benchmarks |
| Selection | Agent-generation procedure explicitly selects for both task reward and editor advantage |
| Final comparison | Initial and evolved editors compared on equal footing |

| Result | Chunk statement |
|---|---|
| Task performance | Harness self-modification improves benchmark performance across models |
| Model strength | Stronger models reach higher scores as both editor and task solver, and produce larger gains when the task-solving model is held fixed |
| Improving at improving | Evolved editors are not reliably better than the initial editor |
| Selection outcome | Despite explicit selection for editor advantage, differences in post-edit reward are small |
| Efficiency | Evolved editors generate fewer tokens per edit, suggesting efficiency rather than edit-quality gains |

Contrast with Hyperagents:

- Hyperagents (Zhang et al., 2026c) is reported as finding that a self-modifying meta agent becomes better at improving, based on advantage over an ablation whose editor is kept fixed.
- The authors rerun that ablation and reproduce the gap under the original prompt.
- The gap substantially narrows when the starting prompt states the location of evaluation logs.
- The chunk concludes that much of the observed advantage can be recovered by directing the fixed initial editor to information already available in the environment.

## 2. Measuring RSI: performance trajectory versus recursive mechanism — opening
**Covers:** Section 2 opening through mechanistic definition, trajectory criterion, power-law model, and self-edit lineage notation

Mechanistic definition:

- The mechanistic definition of RSI is a feedback loop built on the recursive premise that a more capable system is also a better improver: each improvement makes the system better at producing the next.
- Intellectual lineage cited: Schmidhuber et al. (1997), Chalmers (2010), Yudkowsky (2013), Bostrom (2014), going back to Good (1965) on a machine surpassing humans at design and setting off an "intelligence explosion."
- The Gödel machine (Schmidhuber, 2003) is described as making the loop concrete as a program that may rewrite any part of itself, including the procedure that searches for rewrites, once it has proved the rewrite increases expected utility.

Trajectory criterion:

- A possible observable signature is accelerating capability growth: better improvers would produce larger improvements per unit time.
- Let _q_(_t_) denote capability score at time _t_; the chunk lists alternative interpretations: abstract intelligence level, total factor productivity, level of technology, and computational efficiency.
- A trajectory-based criterion looks for _q_ ˙ _>_ 0 and _q_ ¨ _>_ 0: performance increases and its rate of increase also rises.

Power-law illustration:

- The simple model is _q_ ˙ = _c q_ _[α]_ _,_ _c >_ 0 _,_ _q_ _>_ 0 _._
- Capability growth accelerates when _α >_ 0, meaning a more capable system improves faster, and decelerates when _α <_ 0; for 0 _< α <_ 1, absolute gains increase while the proportional growth rate declines.
- Footnote caveat in the chunk: positive second derivative does not by itself imply the exponential or super-exponential dynamics usually meant by an "intelligence explosion"; under this power law, _q_ ¨ _>_ 0 for every _α >_ 0.

Self-edit formalism introduced at the end of the chunk:

- Capability is measured by _r_(_A_), the mean reward of agent _A_ on benchmark tasks, playing the role of _q_.
- _B_ [[] _[A]_ []] denotes the agent resulting when editor _A_ edits target _B_.
- Edit gain is _g_(_B_; _A_) := _r_(_B_ [[] _[A]_ []]) _−_ _r_(_B_).
- The trajectory is a lineage in which each agent edits itself: _A_ _n_+1 := _A_ _n_ [[] _[A][n]_ []], with self-edit gain _g_(_A_ _n_; _A_ _n_) = _r_(_A_ _n_+1) _−_ _r_(_A_ _n_), the discrete counterpart of _q_ ˙ with generation _n_ in place of time.
