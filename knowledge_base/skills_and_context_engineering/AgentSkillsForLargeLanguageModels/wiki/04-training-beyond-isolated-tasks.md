> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Training Beyond Isolated Tasks: Reusable Skill Acquisition and Deployment
**In one sentence:** Rather than training on isolated tasks, agents trained across chains of similar tasks with reusable skill libraries, structured skill bases, compositional synthesis, and compiled multi-agent skills achieve higher success with far fewer steps and tokens, but face limits on manageable library size.
## Key points
- SAGE deploys agents across chains of similar tasks with skills from earlier tasks preserved for reuse, using a Skill-integrated Reward that combines outcome-based verification with a signal for high-quality, reusable skill creation.
- On AppWorld, SAGE achieves 72.0% Task Goal Completion and 60.7% Scenario Goal Completion — an 8.9% absolute improvement over baseline GRPO without skill libraries — with 26% fewer interaction steps and 59% fewer generated tokens.
- SEAgent autonomously discovers skills for previously unseen software via a World State Model for stepwise trajectory assessment, a Curriculum Generator producing increasingly complex tasks from a continuously updated software guidebook memory, and specialist-to-generalist training, improving OSWorld success on five novel software environments from 11.3% to 34.5% (23.2 percentage point gain over UI-TARS).
- CUA-Skill encodes human computer-use expertise as parameterized execution graphs and composition graphs with typed parameters, preconditions, and composability rules, plus dynamic retrieval, argument instantiation, and memory-aware failure recovery, reaching state-of-the-art 57.5% success on WindowsAgentArena.
- Agentic Proposing composes modular reasoning skills dynamically via a specialized agent modeling problem synthesis as goal-driven, with a 30B solver reaching 91.6% on AIME 2025, illustrating composition exceeding any individual skill.
- Multi-agent systems can often be "compiled" into single-agent skill libraries with substantial token and latency reductions while maintaining accuracy, but beyond a critical library size skill-selection accuracy degrades sharply, implying fundamental limits on manageable library size.
- Computer-use agents are the most visible deployment domain because GUI operation maps naturally to perception–reasoning–action skill sequences and exposes the full perception–grounding–action loop, though software-engineering, web, function-calling, embodied, scientific, and tutoring agents also need reusable procedural knowledge.
- GUI grounding advances include UGround (ICLR 2025 Oral, 10 million GUI elements from 1.3 million screenshots, up to 20% absolute gain) and Jedi (4 million examples via UI decomposition), while architectures report UI-TARS-2 at 47.5% OSWorld / 73.3% AndroidWorld and OpenCUA-72B at 45.0% on OSWorld-Verified.
---
## Skill Libraries Across Task Chains (SAGE)
**Covers:** Section 4.2–4.3 lead-in (SAGE)

Rather than training on isolated tasks, the agent is deployed across chains of similar tasks, with skills generated in earlier tasks preserved and available for reuse in subsequent ones. A Skill-integrated Reward combines outcome-based verification with an additional signal rewarding high-quality, reusable skill creation.

| Benchmark | Task Goal Completion | Scenario Goal Completion | Gain vs baseline GRPO w/o skills | Efficiency |
|---|---|---|---|---|
| AppWorld (SAGE) | 72.0% | 60.7% | +8.9% absolute | 26% fewer interaction steps; 59% fewer generated tokens |

> "This efficiency gain is particularly significant for production deployment, where token consumption directly translates to cost."

## Autonomous Skill Discovery (SEAgent)
**Covers:** Section 4.3

SEAgent addresses: "can agents autonomously discover skills for previously unseen software?" Mechanisms:

- World State Model for stepwise trajectory assessment
- Curriculum Generator producing increasingly complex tasks from a continuously updated software guidebook memory
- Specialist-to-generalist training integrating insights from domain-specific agents into a unified model

On five novel software environments in OSWorld, success rates improve from 11.3% to 34.5% — a 23.2 percentage point gain over the UI-TARS baseline.

## Structured Skill Bases (CUA-Skill)
**Covers:** Section 4.4

CUA-Skill takes a knowledge-engineering approach, encoding human computer-use expertise as parameterized execution graphs and composition graphs. Each skill has typed parameters, preconditions, and composability rules. The CUA-Skill Agent supports dynamic skill retrieval, argument instantiation, and memory-aware failure recovery. On WindowsAgentArena: state-of-the-art 57.5% success rate, "substantially outperforming approaches that lack structured skill representations."

## Compositional Skill Synthesis (Agentic Proposing)
**Covers:** Section 4.5

Agentic Proposing demonstrates skills can be composed dynamically during problem-solving: a specialized agent selects and composes modular reasoning skills from a library, modeling problem synthesis as a goal-driven process. A 30B parameter solver achieves 91.6% on the AIME 2025 mathematical competition benchmark; within the cited evaluation this illustrates how skill composition can yield capabilities exceeding what any individual skill provides.

## Skill Compilation: Multi-Agent to Single-Agent
**Covers:** Section 4.6

From Li: multi-agent systems can often be "compiled" into single-agent skill libraries with substantial reductions in token usage and latency while maintaining accuracy. However, this compression exhibits a phase transition: beyond a critical library size, skill selection accuracy degrades sharply. Practical implication: there exist fundamental limits on how many skills a single agent can effectively manage.

## Deployment: Computer-Use Agents and the GUI Stack
**Covers:** Section 5–5.2 (as present in chunk)

Computer-use agents (CUAs) are the most visible deployment domain since operating a computer through a GUI requires composing perception, reasoning, and action sequences mapping naturally to skill abstractions. Other domains requiring reusable procedural knowledge: software-engineering agents, web agents, function-calling systems, embodied agents, scientific assistants, and educational tutors. CUAs receive extended treatment because their benchmarks expose the full perception–grounding–action loop and their failure modes are unusually concrete.

GUI agent architectures (as present in chunk):

| System | Claim in chunk |
|---|---|
| UI-TARS (Jan 2025) | New baselines across ten GUI benchmarks via enhanced perception, unified action modeling, System-2 reasoning |
| UI-TARS-2 | Data flywheel for scalable trajectory generation, stabilized multi-turn RL; 47.5% OSWorld, 73.3% AndroidWorld |
| Agent S2 | Compositional generalist-specialist with Mixture-of-Grounding; 18.9% and 32.7% relative improvements over Claude Computer Use and UI-TARS on OSWorld |
| OpenCUA (NeurIPS 2025 Spotlight) | AgentNet: first large-scale CUA dataset spanning three OSs and 200+ applications; OpenCUA-72B 45.0% on OSWorld-Verified, strongest open-source result |

GUI grounding advances:

| System | Data / result |
|---|---|
| UGround (ICLR 2025 Oral) | Trained on 10 million GUI elements from 1.3 million screenshots; largest GUI visual grounding dataset; outperforms existing models by up to 20% absolute |
| Jedi | Scaled grounding data to 4 million examples via UI decomposition |
