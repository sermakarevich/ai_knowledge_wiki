> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Skill Lifecycle Model: Discovery, Practice, and Storage
**In one sentence:** Skills are traced from formation to retirement through discovery of recurring task patterns, practice/refinement and distillation into compact representations, and storage with similarity-based retrieval, with unsupervised discovery remaining open.
## Key points
- Discovery is defined as identifying recurring task patterns that warrant encapsulation into a reusable module, seeded in current systems by pre-defined task curricula or human demonstrations.
- Voyager [33] discovers skills via a curriculum mechanism in Minecraft: when the agent succeeds at a novel task, the solution trajectory becomes a candidate skill.
- DEPS [37] discovers skills through plan decomposition where a high-level planner identifies sub-goals and repeated sub-goal patterns are promoted to skills; AppAgent [39] discovers them from user demonstrations by identifying reusable mobile interaction patterns.
- SayCan [45] discovers executable skills by grounding language in robot affordances, scoring candidates by both language relevance and physical feasibility; DECKARD [48] uses language-guided world models to discover skills through embodied decision making by imagining plans before executing them.
- Reflexion [35] provides a verbal reinforcement learning practice loop where the agent reflects on failed attempts and generates textual feedback guiding subsequent trials, improving reliability without parameter updates.
- Distillation converts raw traces into compact generalizable representations: AgentTuning [41] distills traces from GPT-4 into smaller models via supervised fine-tuning, FireAct [43] fine-tunes on diverse ReAct-style traces, and Eureka [47] autonomously designs robotic reward functions via evolutionary search to human-level performance; practice improves reliability through iteration while distillation changes representation.
- Storage/retrieval uses indexed libraries: Voyager [33] indexes by natural-language descriptions with embedding-similarity retrieval, CRADLE [40] adds multi-level memory storing skills with episodic context for task- plus state-based retrieval, and Generative Agents [46] retrieve behavioral patterns by recency, importance, and relevance; the core tradeoff is precision versus recall in novel contexts.
---
## Lifecycle framing and Table 2
**Covers:** Lifecycle model: discovery, practice, refinement, distillation.

The chunk states: "We organize the literature around a lifecycle model that traces an agentic skill from initial formation to eventual retirement. Rather than viewing skills as static artifacts, this" [sentence truncated in chunk].

TABLE 2. LIFECYCLE MAPPING: REPRESENTATIVE SYSTEMS AND THEIR PRIMARY CONTRIBUTIONS TO SKILL LIFECYCLE STAGES. "✓" = PRIMARY FOCUS; "∼" = PARTIAL COVERAGE.

| System/Paper | Environment | Signal | Discovery | Practice | Distillation | Storage | Retrieval | Execution | Evaluation | Representation |
|---|---|---|---|---|---|---|---|---|---|---|
| Voyager [33] | Minecraft | Self-verify | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ∼ | Code |
| JARVIS-1 [36] | Minecraft | Multimodal | ∼ | ✓ | ∼ | ✓ | ✓ | ✓ | ∼ | Hybrid |
| DEPS [37] | Minecraft | LLM planner | ✓ | ✓ | ∼ | ∼ | ∼ | ✓ | ✗ | NL |
| Reflexion [35] | Multi | Verbal RL | ✗ | ✓ | ∼ | ∼ | ✗ | ✓ | ✓ | NL |
| Skill-it! [38] | Language | Curriculum | ✓ | ✓ | ✓ | ✗ | ✗ | ∼ | ✓ | Latent |
| SWE-agent [2] | SWE | Execution | ✗ | ∼ | ✗ | ✗ | ✗ | ✓ | ✓ | Code |
| AppAgent [39] | Mobile | Demonstrations | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ∼ | Hybrid |
| WebArena agents [1] | Web | Task reward | ✗ | ∼ | ✗ | ✗ | ✗ | ✓ | ✓ | NL/Code |
| CRADLE [40] | Games | Multi-source | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Hybrid |
| MemGPT [24] | Multi | Self-edit | ✗ | ✗ | ✗ | ✓ | ✓ | ∼ | ✗ | NL |
| AgentTuning [41] | Multi | SFT | ∼ | ∼ | ✓ | ✗ | ✗ | ✓ | ✓ | Policy |
| CodeAct [42] | Multi | Code exec | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ | ✓ | Code |
| FireAct [43] | Multi | Trajectories | ✗ | ∼ | ✓ | ✗ | ✗ | ✓ | ✓ | Policy |
| HuggingGPT [4] | Multi | API routing | ✗ | ✗ | ✗ | ✓ | ✓ | ✓ | ∼ | Hybrid |
| TaskWeaver [44] | SWE | Code-first | ✗ | ∼ | ∼ | ✓ | ✓ | ✓ | ∼ | Code |
| SayCan [45] | Robotics | Affordance | ✓ | ∼ | ∼ | ✓ | ✓ | ✓ | ∼ | Hybrid |
| MetaGPT [6] | Multi | Role assign | ∼ | ∼ | ✓ | ✓ | ✓ | ✓ | ∼ | Code |
| Generative Agents [46] | Social | Self-observe | ∼ | ∼ | ∼ | ✓ | ✓ | ✓ | ∼ | NL |
| Eureka [47] | Robotics | Reward search | ✓ | ✓ | ✓ | ∼ | ✗ | ✓ | ✓ | Code |

## Skill discovery
**Covers:** Lifecycle model: discovery, practice, refinement, distillation.

- Definition (verbatim): "Skill discovery is the process of identifying recurring task patterns that warrant encapsulation into a reusable module."
- Voyager [33]: discovery driven by a curriculum mechanism proposing increasingly complex tasks in Minecraft; success at a novel task makes the solution trajectory a candidate skill.
- DEPS [37]: plan decomposition — high-level planner identifies sub-goals, repeated sub-goal patterns promoted to skills.
- AppAgent [39]: user demonstrations on mobile interfaces, identifying reusable interaction patterns across applications.
- SayCan [45] (robotics): grounds language instructions in robot affordances, scoring candidate skills by language relevance and physical feasibility, "effectively discovering which skills apply in a given context."
- DECKARD [48]: language-guided world models to discover skills through embodied decision making, imagining plans before executing them.
- Open question (verbatim): "A key open question is unsupervised discovery: identifying skill boundaries without human-provided task definitions or explicit success signals." Chunk adds: "Current systems rely on either pre-defined task curricula or human demonstrations to seed the discovery process."

## Practice, refinement, and distillation
**Covers:** Lifecycle model: discovery, practice, refinement, distillation.

- "Once a candidate skill is identified, it must be refined into a reliable procedure."
- Reflexion [35]: verbal reinforcement learning loop where the agent reflects on failed attempts and generates textual feedback guiding subsequent trials; serves as a practice loop improving reliability "without parameter updates."
- Distillation (verbatim): "Distillation converts raw traces into compact, generalizable skill representations."
- AgentTuning [41]: distills traces from GPT-4 into smaller models through supervised fine-tuning, producing agents with internalized skills.
- FireAct [43]: fine-tunes agents on diverse ReAct-style traces, distilling multi-step reasoning patterns into model weights.
- Inner Monologue [49]: extends verbal feedback to embodied agents via language-based scene descriptions and success signals to iteratively refine robotic action sequences.
- Eureka [47]: LLMs autonomously design reward functions for robotic skill acquisition through evolutionary search, "achieving human-level performance" and automating the practice-and-refine loop for physical skills.
- Distinction (verbatim): "The distinction between practice and distillation is important: practice improves a skill's reliability through iteration, while distillation changes its representation (e.g., from a verbose trajectory to a compact code function or from prompt-based instructions to model weights)."

## Storage and retrieval
**Covers:** Lifecycle model: discovery, practice, refinement, distillation.

- Voyager [33]: skill library indexed by natural-language descriptions, using embedding similarity to retrieve relevant skills for new tasks.
- CRADLE [40]: multi-level memory storing skills alongside episodic context, enabling retrieval based on both task similarity and environmental state.
- Intersection with memory architectures: MemGPT [24] provides hierarchical memory (main memory = context window; archival storage = external database) supporting different access patterns, offered as possible infrastructure for skill libraries.
- Generative Agents [46]: memory architecture for simulated social agents where behavioral patterns analogous to social skills are stored and retrieved based on "recency, importance, and relevance," a model for integrating skill libraries with broader memory systems.
- Challenge (verbatim): "The challenge is designing retrieval policies that balance precision (returning the most applicable skill) with recall (not missing relevant skills in novel contexts)."
