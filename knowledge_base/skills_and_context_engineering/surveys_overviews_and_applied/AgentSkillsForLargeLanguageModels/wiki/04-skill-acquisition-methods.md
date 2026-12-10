> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Skill Acquisition Methods
**In one sentence:** Rather than training on isolated tasks, agents acquire reusable skills through skill-library RL, autonomous discovery, structured knowledge engineering, dynamic composition, and compilation of multi-agent systems into single-agent libraries.
## Key points
- SAGE deploys the agent across chains of similar tasks with skills from earlier tasks preserved for reuse, using a Skill-integrated Reward that combines outcome-based verification with a signal rewarding high-quality, reusable skill creation.
- On AppWorld, SAGE achieves 72.0% Task Goal Completion and 60.7% Scenario Goal Completion, an 8.9% absolute improvement over baseline GRPO without skill libraries, while requiring 26% fewer interaction steps and 59% fewer generated tokens.
- SEAgent autonomously discovers skills for previously unseen software via a World State Model for stepwise trajectory assessment and a Curriculum Generator producing increasingly complex tasks from a continuously updated software guidebook memory, plus a specialist-to-generalist training strategy.
- On five novel software environments in OSWorld, SEAgent improves success rates from 11.3% to 34.5%, a 23.2 percentage point gain over the UI-TARS baseline.
- CUA-Skill encodes human computer-use expertise as parameterized execution graphs and composition graphs with typed parameters, preconditions, and composability rules, achieving a state-of-the-art 57.5% success rate on WindowsAgentArena.
- Agentic Proposing composes modular reasoning skills dynamically during problem-solving via a specialized agent modeling problem synthesis as a goal-driven process, with a 30B parameter solver reaching 91.6% on the AIME 2025 mathematical competition benchmark.
- Multi-agent systems can often be "compiled" into single-agent skill libraries with substantial reductions in token usage and latency while maintaining accuracy, but beyond a critical library size skill selection accuracy degrades sharply, imposing fundamental limits on manageable library size.
---
## RL with skill libraries (SAGE)
**Covers:** skill acquisition — chains of similar tasks and Skill-integrated Reward

Rather than training on isolated tasks, the agent is deployed across chains of similar tasks, with skills generated in earlier tasks preserved and available for reuse in subsequent ones. A Skill-integrated Reward combines outcome-based verification with an additional signal rewarding high-quality, reusable skill creation.

| Benchmark | Metric | Result |
|---|---|---|
| AppWorld | Task Goal Completion | 72.0% |
| AppWorld | Scenario Goal Completion | 60.7% |
| vs baseline GRPO without skill libraries | Absolute improvement | +8.9% |
| Efficiency | Interaction steps | 26% fewer |
| Efficiency | Generated tokens | 59% fewer |

The chunk notes this efficiency gain is "particularly significant for production deployment, where token consumption directly translates to cost."

## Autonomous skill discovery (SEAgent)
**Covers:** Section 4.3 — discovering skills for previously unseen software

SEAgent addresses the question: "can agents autonomously discover skills for previously unseen software?" Its mechanisms are:

- World State Model for stepwise trajectory assessment
- Curriculum Generator that produces increasingly complex tasks from a continuously updated software guidebook memory
- Specialist-to-generalist training strategy that integrates insights from domain-specific agents into a unified model

| Evaluation | Result |
|---|---|
| Five novel software environments in OSWorld, UI-TARS baseline | 11.3% success rate |
| SEAgent | 34.5% success rate |
| Gain | +23.2 percentage points |

## Structured skill bases (CUA-Skill)
**Covers:** Section 4.4 — knowledge-engineering approach

CUA-Skill takes "a knowledge-engineering approach, encoding human computer-use expertise as parameterized execution graphs and composition graphs." Each skill has typed parameters, preconditions, and composability rules. The CUA-Skill Agent supports dynamic skill retrieval, argument instantiation, and memory-aware failure recovery.

| Benchmark | Result |
|---|---|
| WindowsAgentArena | 57.5% success rate, described as state-of-the-art, "substantially outperforming approaches that lack structured skill representations" |

## Compositional skill synthesis (Agentic Proposing)
**Covers:** Section 4.5 — dynamic composition during problem-solving

Agentic Proposing demonstrates "that skills can be composed dynamically during problem-solving. A specialized agent selects and composes modular reasoning skills from a library, modeling problem synthesis as a goal-driven process."

| Evaluation | Result |
|---|---|
| 30B parameter solver with skill composition, AIME 2025 mathematical competition benchmark | 91.6% |

Within the scope of the cited evaluation, "this result illustrates how skill composition can yield capabilities that exceed what any individual skill provides."

## Skill compilation: multi-agent to single-agent
**Covers:** Section 4.6 — Li [15] phase transition and library-size limits

A "provocative finding from Li [15] is that multi-agent systems can often be 'compiled' into single-agent skill libraries with substantial reductions in token usage and latency while maintaining accuracy." However, "this compression exhibits a phase transition: beyond a critical library size, skill selection accuracy degrades sharply."

Practical implication stated in the chunk: "there exist fundamental limits on how many skills a single agent can effectively manage," which matters for skill library management.
**Covers:** skill acquisition: RL with skill libraries, autonomous discovery, synthesis (chunk 04-rather-than-training-on-isolated-tasks; Sections 4.3–4.6 plus SAGE lead-in)
