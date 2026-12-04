[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Discovery / Acquisition Frameworks — SkillOpt Controllable Text-Space
**In one sentence:** Skill discovery/acquisition splits into autonomous RL option discovery that is high-fidelity but needs 10⁴–10⁶ rollout steps, inductive AI synthesis that builds code/SOPs from 1–5 traces but is brittle without grounding, and evolutionary text-space optimization including SkillOpt's controllable optimizer with rejection filtering that bridges them, further differentiated by failure-signal use and pre-admission verification gating.
## Key points
- Autonomous RL frameworks (SkillRL, Skill-Pro, Skill-R1, Skill0) discover sub-policies/options by maximizing intrinsic rewards such as state reachability, bottleneck visitation, or contrastive advantage over task rollouts.
- SkillRL distills rollouts through a teacher model into a two-tier SKILLBANK (universal general skills Sg and task-specific skills Sk) and co-evolves library with policy updates via Group Relative Policy Optimization (GRPO).
- Skill-Pro formalizes a Skill-MDP where non-parametric Proximal Policy Optimization extracts natural-language semantic gradients (gi = ∇sem(τi, ω)), gates admissions via a clipped surrogate verification functional (PPO Gate), and prunes by online advantage-score pruning.
- Inductive AI synthesis (Voyager, ProgSkills, SkillGen, SkillX, AutoSkill) uses frontier-LLM in-context reasoning to synthesize skill code/markdown SOPs from as few as 1–5 demonstration traces, e.g. Voyager's iterative prompting into reusable JavaScript controls in a vector database and AutoSkill parsing multi-turn dialogue into SKILL.md files.
- Evolutionary text-space search (EvoSkill, SkillOpt Yang et al. 2026a, CASCADE) optimizes directly over textual prompt/code space: EvoSkill uses mutation/crossover/fitness selection on task pass rates and execution latencies, while SkillOpt refines instruction formulations using rejection filtering over task rollouts.
- Positive-only induction (Voyager, ProgSkills, AutoSkill) discards failed trajectories and induces only from successes, leaving skills blind to failure modes; contrastive systems (Trace2Skill, Trace2Skill-EDA, AutoRefine, CoEvoSkills, SkillGen) mine paired success–failure traces, e.g. SkillGen clusters summaries via k-means to synthesize contrastive pre-condition boundaries C.
- Pre-admission gating V(s) before commit to persistent memory M takes four forms: unit-test/sandbox execution, LLM-as-judge vetting, formal contract proving (e.g. SemiA into Datalog temporal safety invariants), and human-in-the-loop review (e.g. AgentClick).
- Underlying trade-off stated verbatim: RL "assume environment rewards are dense and execution environments are computationally cheap to simulate," while inductive synthesis "assumes the underlying foundation model possesses sufficient latent programming capabilities to accurately generalize from noisy traces."
---
## Discovery / acquisition framework table
| Framework | Discovery pattern | Trajectory source | Authoring modality | Failure signal usage | Verified before commit | Updates over time |
|---|---|---|---|---|---|---|
| SkillOpt Yang et al. (2026a) | Controllable text-space optimizer | Task rollout | AI-synthesized | Rejection filter | Unit test, LLM judge | Instructions |
| Voyager Wang et al. (2024) | Continual embodied skill library | Embodied | AI-synthesized | Repair signal | Unit test | Membership |
| AutoSkill Yang et al. (2026b) | Experience-driven lifelong dialogue | Dialogue, rollout | AI-synthesized | Not used | LLM judge | Membership |
| EvoSkill Alzubi et al. (2026) | Automated evolutionary discovery | Task rollout | AI-synthesized | Repair signal | LLM judge | Instructions, membership |
| ProgSkills Wang et al. (2025b) | Programmatic skill induction | Task rollout | AI-synthesized | Not used | Unit test | Membership |
| SkillGen Ma et al. (2026b) | Inference-time verified synthesis | Task rollout | AI-synthesized | Contrastive pairs | Unit test, HITL | Membership |
| SkillX Wang et al. (2026a) | Automated skill construction | Task rollout | AI-synthesized | Not used | Unit test | Membership |
| Trace2Skill Ni et al. (2026) | Distills trajectory failure lessons | Task rollout | AI-synthesized | Repair signal | Unit test | Membership |
| Trace2Skill-EDA Du & Pinckney (2026) | Trajectory exploratory analysis | Task rollout | AI-synthesized | Repair signal | Unit test | Membership |
| AutoRefine Qiu et al. (2026) | Refining trajectory expertise | Task rollout | AI-synthesized | Repair signal | LLM judge | Membership |
| CASCADE Huang et al. (2026) | Cumulative skill development | Task rollout | AI-synthesized | Repair signal | Unit test | Membership |
| CoEvoSkills Zhang et al. (2026b) | Co-evolving decision & skill banks | Task rollout | AI-synthesized | Repair signal | LLM judge | Membership, instructions |
| PSN Shi et al. (2026) | Programmatic skill networks | Embodied | AI-synthesized | Repair signal | Unit test | Membership |
| AgentClick Zhuang et al. (2026) | Skill-based HITL review | Dialogue | Hybrid | n/a | HITL review | Instructions |
| EasyTool Yuan et al. (2024) | Manual SOP schema wrappers | None (manual) | Manual | n/a | None | None |

Column definitions verbatim from chunk notes:
- "Trajectory Source: Origin of procedural experience (Task rollout: agent-environment interaction traces; Dialogue: multi-turn conversational logs; Embodied: physical/3D simulator actions; None (manual): human-authored from scratch)."
- "Authoring Modality: Creation mechanism (Autonomous RL: reinforcement learning optimization; AI-synthesized: LLM-generated code/SOPs from trajectories; Hybrid: AI synthesis with Human-in-the-Loop review; Manual: human engineering)."
- "Failure Signal Usage: How failed rollouts inform synthesis (Contrastive pairs: success/failure trajectories used as RL reward signals; Repair signal: error tracebacks fed back to LLM for iterative correction; Rejection filter: failed rollouts discarded without learning; Not used: only successful trajectories retained)."
- "Verified Before Commit: Pre-admission quality gating (Unit test: executable validation against test suites; LLM judge: model-based utility/schema inspection; HITL review: human review before commit; None: unverified admission)."
- "Updates Over Time: Target of continual adaptation (Instructions: textual SOP/prompt refinement; Policy: parametric weight or RL policy updates; Membership: adding/pruning skills in the library; None: static library)."

## Comparative paradigms: autonomous RL vs. inductive AI synthesis
The chunk states: "The literature diverges sharply on how the discovery operator D and acquisition operator A are instantiated."

Autonomous Reinforcement Learning (Option Discovery): "Frameworks such as SkillRL (Xia et al., 2026a), Skill-Pro (Mi et al., 2026), Skill-R1 (Vishe et al., 2026), and Skill0 (Lu et al., 2026a) ground skill discovery in classical hierarchical reinforcement learning and Markov Decision Process (MDP) option discovery." They "discover sub-policies by maximizing intrinsic reward signals (e.g., state reachability, bottleneck state visitation, or contrastive advantage) over task rollouts." Limitation verbatim: "Autonomous RL methods assume environment rewards are dense and execution environments are computationally cheap to simulate." They "achieve high execution fidelity in bounded game environments or robotics simulations (Wu et al., 2025; Liu et al., 2026a)," but "their sample complexity (10⁴–10⁶ rollout steps) becomes prohibitively expensive when applied to real-world software engineering repositories or API-constrained web agents where every rollout consumes external model tokens."

Inductive AI Synthesis (Code and SOP Induction): "To overcome the sample inefficiency of RL, architectures such as Voyager (Wang et al., 2024), ProgSkills (Wang et al., 2025b), SkillGen (Ma et al., 2026b), SkillX (Wang et al., 2026a), and AutoSkill (Yang et al., 2026b) leverage the in-context reasoning of frontier LLMs to synthesize skill code and markdown SOPs from as few as 1–5 demonstration traces." Examples: "In Voyager (Wang et al., 2024), an iterative prompting mechanism converts interactive Minecraft environment feedback and execution errors into reusable JavaScript control programs stored in a vector database." "In dialogue-centric and workflow domains, AutoSkill (Yang et al., 2026b) continually parses multi-turn conversation trajectories, distilling conversational insights into structured SKILL.md procedural files without human supervision." Limitation verbatim: "Inductive synthesis assumes the underlying foundation model possesses sufficient latent programming capabilities to accurately generalize from noisy traces." Consequence: "unsupervised synthesis without execution grounding frequently produces brittle skills that overfit to idiosyncrasies of the specific rollout trace, suffering from parameter hallucinations and ambiguous activation boundaries."

## Evolutionary search in text space
"Bridging RL and inductive synthesis, EvoSkill (Alzubi et al., 2026), SkillOpt (Yang et al., 2026a), and CASCADE (Huang et al., 2026) frame skill discovery as evolutionary optimization directly over textual prompt and code spaces." Mechanisms given: "EvoSkill applies genetic operators (mutation, crossover, and fitness selection) over candidate skill instructions, using task pass rates and execution latencies as multi-objective fitness scores." "SkillOpt introduces a controllable text-space optimizer that refines instruction formulations using rejection filtering over task rollouts."

## The role of failure signals: positive-only vs. contrastive mining
Positive-Only Induction: "Early architectures, including Voyager (Wang et al., 2024), ProgSkills (Wang et al., 2025b), and AutoSkill (Yang et al., 2026b), discard failed trajectories entirely, inducing skills strictly from successful rollout trajectories." Chunk assessment: "While computationally straightforward, positive-only induction leaves skills blind to operational failure modes, producing procedures that fail catastrophically when encountering runtime exceptions."

Contrastive Mining and Error Tracebacks: "Recent systems, such as Trace2Skill (Ni et al., 2026), Trace2Skill-EDA (Du & Pinckney, 2026), AutoRefine (Qiu et al., 2026), CoEvoSkills (Zhang et al., 2026b), and SkillGen (Ma et al., 2026b), demonstrate that analyzing paired success-failure traces significantly improves skill robustness." Details:
- "Trace2Skill (Ni et al., 2026) deploys asymmetric analyst sub-agents: a success analyst A+ extracts positive execution patterns while an interactive error analyst A− inspects execution tracebacks, file diffs, and ground-truth mismatches to generate targeted patch proposals."
- "These patches are merged through hierarchical many-to-one consolidation into standard operating procedures (e.g., formula recalculation, write-back verification), drastically improving wall-clock consolidation efficiency over sequential prompt editing."
- "In hardware engineering, Trace2Skill-EDA (Du & Pinckney, 2026) proves that coupling dense verifier feedback with task-wise error distillation substantially boosts complex EDA script execution success."
- "SkillGen (Ma et al., 2026b) clusters failure and success summaries via k-means embeddings to synthesize contrastive pre-condition boundaries C, preventing the skill from triggering in out-of-distribution states."

## Pre-admission quality gating and verification
"Before a discovered skill candidate is committed to persistent memory M, frameworks enforce varying degrees of quality gating V(s):"
- "Unit Testing and Sandbox Execution: Systems like Voyager (Wang et al., 2024), SkillRL (Xia et al., 2026a), ProgSkills (Wang et al., 2025b), and PSN (Shi et al., 2026) demand that synthesized skills pass deterministically constructed unit tests inside isolated sandbox containers prior to library admission."
- "LLM-as-a-Judge Vetting: Frameworks operating on natural language SOPs (AutoRefine (Qiu et al., 2026), CASCADE (Huang et al., 2026), EvoSkill (Alzubi et al., 2026)) deploy secondary LLM judges to inspect candidate skill descriptions, evaluating clarity, modularity, and redundancy against the existing skill bank."
- "Formal Contract Proving: Verification frameworks like SemiA (Wen et al., 2026) translate skill instructions and execution bodies into formal Datalog rules, checking temporal safety invariants before permitting deployment to production registries."
- "Human-in-the-Loop Review: Collaborative platforms like AgentClick (Zhuang et al., 2026) inject human verification checkpoints where human engineers approve or modify synthesized procedures before deployment into production workflows."

**Covers:** discovery/acquisition frameworks such as SkillOpt and RL-induced methods (chunk §§3.1.2–3.1.4 plus framework comparison table; §3.1.5 truncated in chunk)
