> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Milestone II: Training Foundation Model — Intrinsic vs Adaptive Capabilities
**In one sentence:** Persistent agent improvement comes from updating foundation-model parameters (θt → θt+1) along two complementary pathways — strengthening the model's own reasoning/self-correction and improving its use and coordination of external harness resources (tools, memory, skills).
## Key points
- The chunk defines two parameter-update pathways: Intrinsic Capabilities Improvement (better reasoning, problem-solving, self-correction) and Adaptive Capabilities Improvement (better selection, utilization, and coordination of external harness resources such as tools, memory, and skills).
- Figure 5 illustrates both with a train example (120 km in 2 h + 180 km in 3 h): the before-update model computes total distance 300 km correctly but average speed as 300 ÷ 2 = 150 km/h (wrong), while the after-update model computes total time 2 + 3 = 5 h and average speed 300 ÷ 5 = 60 km/h (correct).
- Intrinsic improvement internalizes training experience via SFT, DPO, and RL/GRPO plus self-training: FLAN/Self-Instruct and InstructGPT (SFT + reward modeling + PPO), then DPO/KTO/ORPO/SimPO preference methods, then STaR/ReST/SPIN/Quiet-STaR and V-STaR/ReST-MCTS*/rStar-Math, then PPO-based RL including DeepSeekMath's GRPO, DeepSeek-R1/Open-Reasoner-Zero, and multi-turn SCoRe for self-correction.
- Autonomous training-experience generation extends this further: Absolute Zero generates and verifies reasoning tasks via executable environments, and R-Zero alternates Challenger and Solver optimization to jointly improve task generation and problem-solving.
- Adaptive improvement trains tool use: Toolformer/ToolLLM from generated or collected calls, FireAct/AgentTuning for longer agent–tool trajectories, ToolCPT for tool functionality/protocol knowledge in continued pretraining, plus multi-turn integration of search and code execution and Agent Lightning for converting existing-harness trajectories into training signals.
- Adaptive improvement also covers memory and skills: Memory-R1/AgeMem for storing, updating, retrieving, and using memory; SkillRL/SAGE linking skill use to policy optimization; Skill1/SkillGraph coupling skill selection or composition with external skill-resource updates; and SkillGym turning external procedures into training experience.
- For changing inventories and heterogeneous resources, AutoTool targets selection across changing inventories and ToolOrchestra trains a dedicated controller to coordinate heterogeneous models and tools; the boundary emphasized is that only revisions changing reusable system capabilities (model parameters or harness components) count as persistent improvement.
---
## Figure 5 — Intrinsic vs Adaptive Capabilities Improvement
**Covers:** Figure 5 caption and diagram text (chunk lines 4–55)

| Pathway | Before update (θt) | Update mechanisms | After update (θt+1) | Outcomes listed |
|---|---|---|---|---|
| Intrinsic Capabilities Improvement: "Strengthen model's own reasoning and self-correction capabilities" | Foundation Model (θt); sample reasoning on train task gives 1. Total distance = 120 + 180 = 300 (marked ❌ in diagram) 2. Average speed = 300 ÷ 2 = 150 (❌) 3. Final answer: 150 km/h (❌); labels: "Limited reasoning", "Weak self-correction" | SFT, DPO, RL, GRPO, Self-training | Foundation Model (θt+1); sample reasoning gives 1. Total distance = 120 + 180 = 300 ✅ 2. Total time = 2 + 3 = 5 h ✅ 3. Average speed = 300 ÷ 5 = 60 ✅ 4. Final answer: 60 km/h ✅ | "Better reasoning", "Better problem solving", "More reliable self-correction"; sub-labels: Enhanced Reasoning, Problem Solving, Self-correction |
| Adaptive Capabilities Improvement: "Improve model's utilization and adaptation of external harness resources" | Foundation Model (θt) with External Agent Harness (Tools, Memory, Skills) and Plan / Select / Invoke / Observe / Adapt loop (marked ❌); labels: "Suboptimal selection", "Limited coordination", "Weak adaptation" | Interaction and Learning Process → Parameter Update (θt → θt+1) | Foundation Model (θt+1) with same harness loop (marked ✅) | "Effective utilization", "Better coordination", "Stronger adaptation"; sub-labels: Enhanced Resource Utilization, Coordination, Adaptation |

> Verbatim caption: "Figure 5 Overview of Training Foundation Model. Intrinsic Capabilities Improvement strengthens reasoning, problem solving and self-correction, while Adaptive Capabilities Improvement enhances the utilization and coordination of external resources. Both establish reusable capabilities through model parameter updates."

## Boundary from Milestone I: why output revision alone is not enough
**Covers:** Section 3 tail (chunk lines 58–75)

- Prior methods revise the candidate in the same task: Self-Refine iterates generation, feedback, and revision in one model; RCI extends recursive critique to plans and actions; Chain-of-Verification uses independently answered questions to check factual claims [68, 161, 235].
- External evidence strengthens critiques: CRITIC uses search and execution tools; Self-Evolve and Self-Debugging use interpreter errors, execution outcomes, or code explanations; LDB adds fine-grained runtime diagnosis; SWE-agent adds repository-level inspection, editing, and testing [39, 102, 142] [407, 479].
- Limits stated: "intrinsic self-correction can fail or degrade performance, whereas reliable error identification can improve revision outcomes [129, 152, 329]."
- Key boundary (verbatim sense): "The important boundary is the object being updated, not whether a critique comes from the model or an external tool."
- Even a retained revised artifact "does not necessarily represent persistent agent improvement unless the revision also changes reusable system capabilities, such as model parameters or harness components."
- This motivates "two immediate pathways of persistent improvement: internalizing experience into Foundation Model parameters and retaining reusable changes in external Agent Harness components."

## Milestone II intro: Foundation model evolution
**Covers:** Section 4 (chunk lines 77–84)

- "Moving beyond output refinement, one route to persistent improvement is to update the foundation model's parameters using experience from earlier runs."
- "Foundation model evolution internalizes reasoning, execution, and feedback experience through parameter updates, establishing reusable capabilities for subsequent executions."
- "As shown in Fig. 5, foundation model evolution follows two complementary pathways: strengthening the model's own problem-solving and correction strategies, and improving its understanding, selection, utilization, and coordination of external harness resources."

## 4.1 Enhancing Intrinsic Capabilities
**Covers:** Section 4.1 (chunk lines 86–115)

- Supervised / instruction foundation: "FLAN and Self-Instruct improve instruction following and task generalization through multi-task instruction tuning and self-generated instruction data, respectively, while InstructGPT combines supervised fine-tuning (SFT), reward modeling, and proximal policy optimization (PPO) to align model behavior with human preferences [53, 259, 347]."
- Preference optimization: "Beyond supervised learning, DPO directly optimizes model policies from preference pairs, whereas KTO, ORPO, and SimPO extend preference optimization through binary desirability signals, joint supervised and preference learning, and reference-free objectives, respectively [76, 117, 243, 277]."
- Iterative self-training: "STaR iteratively generates and filters reasoning trajectories for fine-tuning, ReST alternates data generation and policy optimization, and SPIN improves models through self-play against previous generations [44, 106, 433]. Quiet-STaR extends this approach to learning internal reasoning during general text prediction [434]."
- Quality/search extensions: "V-STaR incorporates incorrect solutions into verifier training, while ReST-MCTS* and rStar-Math leverage search-generated trajectories and process feedback for iterative policy improvement [104, 119, 440]."
- RL for reasoning/self-correction: "Building on policy optimization methods such as PPO, DeepSeekMath introduces group relative policy optimization (GRPO), which optimizes reasoning policies using group-relative rewards without a separate value model [297]. DeepSeek-R1 and Open-Reasoner-Zero further demonstrate the effectiveness of reward-driven reasoning optimization [107, 120], while SCoRe employs multi-turn RL to internalize self-correction as a reusable model capability [165]."
- Autonomous experience generation: "Absolute Zero generates and verifies reasoning tasks through executable environments, while R-Zero alternates Challenger and Solver optimization to jointly improve task generation and problem-solving capabilities [128, 469]."

## 4.2 Strengthening Adaptive Capabilities
**Covers:** Section 4.2 (chunk lines 117–189)

- Tool-invocation learning: "Toolformer and ToolLLM learn tool-invocation behavior from generated or collected calls, while FireAct and AgentTuning internalize longer agent–tool interaction trajectories; ToolCPT further incorporates tool functionality and protocol knowledge during continued pretraining [29, 274, 290, 416, 436]."
- Caveat stated: "These studies establish learning to use available tools, but do not alone establish adaptation to tools that evolve after training."
- Memory and skill coordination: "Memory-R1 and AgeMem train decisions for storing, updating, retrieving, and using memory [406, 427]. SkillRL and SAGE connect skill use to policy optimization, while Skill1 and SkillGraph couple learned skill selection or composition with updates to external skill resources [187, 304, 338, 384]. SkillGym instead turns external procedures into training experience, allowing some skill knowledge to be internalized into model behavior [93]."
- Dynamic selection/coordination: "Multi-turn tool learning further improves the integration of search and code execution into reasoning [82, 149]; AutoTool targets selection across changing inventories, and ToolOrchestra trains a dedicated controller to coordinate heterogeneous models and tools [315, 495]. Agent Lightning provides a complementary means of converting trajectories from existing harnesses into parameter-training signals [230]."
- Closing transition in chunk: these approaches extend "from individual resource utilization toward adaptive selection, multi-step coordination, and interaction with evolving external capabilities, providing complementary foundations for the harness evolution discussed in the next milestone."

## Note on trailing Milestone III text in this chunk
**Covers:** Sections 5–5.1 and Figure 6 text present at end of chunk file (chunk lines 137–209)

- The chunk file also contains the start of Milestone III (Agent Harness Evolution: workflows, tools, memory, skills, integrated architectures), the Figure 6 overview text, and Section 5.1 Workflow Optimization (GPTSwarm, ADAS, AutoFlow, AFlow, EvoFlow, A2 Flow, prompt–topology and communication-graph methods).
- That material belongs to the Milestone III wiki page per plan.md and is not detailed here to avoid duplicating the 04 page; it is mentioned only because it is physically present in this chunk file.
