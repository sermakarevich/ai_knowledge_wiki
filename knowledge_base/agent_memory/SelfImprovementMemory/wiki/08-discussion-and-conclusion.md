[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix A Extended Related Work and Appendix B Start — Guide, Harness Improvement, Transfer, and Memory
**In one sentence:** This chunk gives the guide to Appendices A–F and expands related work on how agent harnesses are improved, how optimization continues after transfer, and what improvement memory stores and who uses it, ending with the start of the benchmarks and evaluation protocol.
## Key points
- Appendices B–D cover evaluation, experimental setup, and SIM implementation, while Appendix E gives extra numbers and ablations and Appendix F gives case studies explaining the edits.
- The appendix frames related work around three questions: how harnesses are improved, how optimization continues after a change of setting, and what role memory plays.
- Harness RSI optimizes prompts, tools, control flow, memory, and context management around a policy model, with examples GEPA, Meta-Harness, AHE, and MLToolBench.
- Transfer work includes AHE from Terminal-Bench to SWE-bench Verified without re-evolving, Meta-Harness and PluginRSI transfer across solver models, plus ModularRSI, RRSI, and Harmony Harness methods to improve transfer.
- Fair continuation is judged with held-out evaluation, matched feedback and inference budgets, tracking validation, transfer, replay, and cost, plus before-and-after target RSI scores and source retention in one coding transition.
- Improvement-history precedents include Meta-Harness artifacts, RRSI hypotheses/diffs/scores/costs/decisions including rejected edits, Causal Improvement Graph, SkillHone, Turbo Harness playbook, and HarnessBank grouping by component and failure.
- SIM differs by giving proposer and selector a record organized by harness problem that links selected modifications to rationale, predicted and observed outcomes, and evaluation context, carried across benchmark or model transitions and extended during target RSI.
---
## Guide to the Appendices
The chunk opens on page 14–15 with:

> "Appendices B–D specify evaluation, experimental setup, and SIM implementation. Appendix E gives additional numerical results and ablations; Appendix F explains the observed edits through case studies."

| Appendix | Contents |
|---|---|
| A | Extended Related Work: harness optimization, transfer, and memory. |
| B | Benchmarks and Evaluation: datasets, splits, feedback access, and scoring. |
| C | Experimental Setup: models, seeds, budgets, comparison conditions, and repeated runs. |
| D | SIM Implementation: how agents read, update, and store SIM. |
| E | Additional Results: source and target scores, source retention, and ablations. |
| F | Case Studies: source RSI, continual adaptation, memory records, and transfer patterns. |

**Covers:** chunk pages 14–16, appendix guide table

## A. Extended Related Work
The text states:

> "This appendix expands §2 around three questions: how harnesses are improved, how optimization continues after a change of setting, and what role memory plays in that process."

**Covers:** Appendix A opening framing

## A.1. How Are Agent Harnesses Improved?
- Definition in chunk: "Harness RSI optimizes prompts, tools, control flow, memory, and context management around a policy model."
- GEPA "uses trajectory reflection and recombination to optimize prompts (Agrawal et al., 2026)."
- Meta-Harness "exposes prior implementations, execution traces, and scores through a shared filesystem (Lee et al., 2026)."
- AHE "makes harness components and modification outcomes observable, checking edit-level predictions against subsequent task outcomes (Lin et al., 2026)."
- In ML development, "MLToolBench learns diagnostic tool use through supervised and reinforcement learning (Yu et al., 2026c)."
- Other approaches change how improvement itself is done, including "weakness mining, harness proposals, and regression-based validation (Zhang et al., 2026a)."
- "DGM and Hyperagents explore self-modification and open-ended evolution of agent programs (Zhang et al., 2026b,d); Hyperagents also reports transfer of meta-level improvements across domains."
- "Harness-R1 learns a harness-editing policy from failure trajectories using reinforcement learning (Shao et al., 2026), while SIA updates both the harness and the task model's weights (Hebbar et al., 2026)."
- "Bai et al. (2026) train idea-level critics to screen ML modifications before costly empirical verification."
- "ML-ToolBench learns task-agent behavior, while the critics learn candidate assessment; SIM preserves edit histories for the proposer and selector."
- "CRSI defines continuation after a benchmark or policy change for compatible proposal–evaluation–selection loops (§3.1)."
- Library / workspace reuse: "Harness2 retains adopted harnesses and refinement lessons in a library and tests its reuse across benchmarks (Xu et al., 2026a)."
- "Adaptive Auto-Harness separates a persistent evolution workspace from deployable harnesses, with optional routing among stored branches (Liu et al., 2026)."
- "EvoHarnessBench studies retention and adaptation as externally supplied tools, skills, and specialist agents expand (Ke et al., 2026)."
- Related settings named: "task streams and continuous episodes (Karten et al., 2026; Wei et al., 2026; Xiao et al., 2026)."

**Covers:** Appendix A.1

## A.2. How Does Optimization Continue after Transfer?
Transfer of evolved harnesses:
- "AHE evaluates transfer from Terminal-Bench to SWE-bench Verified without re-evolving the harness (Lin et al., 2026)."
- "Meta-Harness and PluginRSI report transfer across solver models (Lee et al., 2026; Shi et al., 2026)."
- "ModularRSI uses benchmark-disjoint evolution data, contrasts successful and failed trajectories, and directs edits toward recurring deficiencies in functional modules (Wu et al., 2026)."
- "RRSI constrains bundled modifications and redirects stalled search toward underexplored components (Xia et al., 2026)."
- "Harmony Harness separates general mechanisms from benchmark-specific adaptations (Yu et al., 2026a)."
- Caveat: "The interaction between a model and its harness can nevertheless require model-specific adaptation (Yang et al., 2026; Yu et al., 2026d)."

Continued optimization:
- "PluginRSI reuses an evolved plugin library when optimizing from the initial harness (Shi et al., 2026)."
- "Xu (2026) continues multi-task harness evolution on a new benchmark with free-text evolution notes and source-task replay."

Evaluating continuation:
- "Held-out evaluation and baselines with matched feedback and inference budgets help distinguish improvements from additional optimization resources (Wang et al., 2026)."
- "SEAGym tracks validation, transfer, replay, and cost throughout evolution (Zheng et al., 2026)."
- "Studies of shifting task streams and coding benchmarks also document interference and forgetting (Chen et al., 2026; Zhao et al., 2026)."
- This paper's approach: "We report the evolved harness's score before and after target RSI, compare memory conditions from the same starting harness with matched round and candidate budgets, and separately track source retention in one coding transition (Appendix E.3)."

**Covers:** Appendix A.2

## A.3. What Does Memory Store, and Who Uses It?
Memory for harness optimization:
- "Meta-Harness retains candidate artifacts (Lee et al., 2026); RRSI records hypotheses, diffs, score and cost changes, and acceptance decisions, including rejected edits (Xia et al., 2026)."
- "The Causal Improvement Graph links evidence, hypotheses, interventions, and outcomes (Zhang et al., 2026c)."
- "SkillHone preserves diagnoses, revisions, and evaluation evidence (Li and Hu, 2026), and Turbo Harness summarizes completed optimization into a playbook for instance-specific edits (Zhang et al., 2026f)."
- "HarnessBank groups candidates by modified component and diagnosed failure, retaining high-performing harnesses for recombination (Luo et al., 2026)."
- "Organizing improvement around problems therefore also has precedent."
- Frozen guidance variants: "Meta-Skill freezes learned support-design principles to construct a harness for each test task (Qian et al., 2026)" and "Meta2 freezes reusable evolution guidance for edits during task execution, resetting the harness between task runs (Yuan et al., 2026)."

Memory for task solving:
- "Reflexion stores verbal reflections to guide later attempts (Shinn et al., 2023), and Voyager maintains a growing library of executable skills (Wang et al., 2024)."
- "ExpeL extracts reusable insights from task experience (Zhao et al., 2024); ReasoningBank and ACE retain strategies and lessons (Ouyang et al., 2026; Zhang et al., 2026e)."
- "ACE incrementally extends, refines, and deduplicates its playbook from execution trajectories."
- "Memory Transfer Learning compares task-experience representations across coding domains and models, finding abstract insights more transferable than concrete traces in its studied settings (Kim et al., 2026)."
- "These memories support the agent executing tasks."

SIM in continual harness optimization:
- "SIM supplies the proposer and selector with a record organized by harness problem, linking selected modifications to their rationale, predicted and observed outcomes, and evaluation context (§3.2)."
- "The record accompanies the evolved harness across a benchmark or model transition and gains new attempts during target RSI."
- "Our comparisons with no SIM and root causes only test this complete procedure, combining inherited history with target-side updates (Appendix E.4.1)."

**Covers:** Appendix A.3

## B. Benchmarks and Evaluation (start only)
The visible opening says:

> "This section specifies the protocol for the main cross-dataset and Opus-to-Gemini comparisons and the paired coding study. We list the benchmarks and split sizes, explain which feedback can guide optimization, and then define the scoring rules for each domain."

The sentence breaks off at "The model-generation and shared-harness experi-" so no further B details are in this chunk.

**Covers:** Appendix B opening paragraph, truncated in chunk

**Covers:** Appendix guide table plus Appendix A.1–A.3 and truncated Appendix B opening (chunk pp. 14–16); planned plan.md label was discussion/conclusion but chunk body contains only appendix related-work material.
