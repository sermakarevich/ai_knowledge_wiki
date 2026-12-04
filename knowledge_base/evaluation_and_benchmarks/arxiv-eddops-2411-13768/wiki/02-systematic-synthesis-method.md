[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Systematic synthesis method: MLR, research questions, and background
**In one sentence:** The paper uses a multivocal literature review (MLR) of academic and practitioner sources to answer three research questions — lifecycle evaluation challenges (RQ1), a procedural process model (RQ2), and an architectural reference design (RQ3) — against a background where existing benchmarks and adaptation techniques leave evaluation-to-change integration unsolved.
## Key points
- The study is guided by a systematic synthesis of evidence via an MLR integrating evaluation practices and architectural considerations across the LLM agent lifecycle from academic and practitioner sources.
- RQ1 asks for key challenges in evaluating LLM agents across their lifecycle, examined via dimensions including contexts, methodological approaches, and architectural concerns to find gaps.
- RQ2 asks how evaluation can be procedurally integrated into the lifecycle, proposing a process model with offline and online evaluation supporting refinements at runtime and during (re)development.
- RQ3 asks how evaluation can be architecturally integrated, designing a reference architecture that embeds evaluation in the agent's design to support online/offline evaluation and evidence-driven improvement.
- Existing model-level benchmarks (e.g., coding, healthcare, legal, finance) assume fixed inputs and static datasets and miss system-level sociotechnical interactions in multi-component agents.
- Fixed benchmarks risk data contamination and miss dynamic contexts; live or periodically refreshed benchmarks update tasks but still stop short of in-situ real-time assessment in the operational environment.
- End-to-end success metrics like pass rate miss intermediate decision steps, while step/trajectory methods add diagnostic detail but can become too complex to aggregate; safety cases give structured reliability justifications but must be continuously updated.
- Five learning-from-evaluation strands (experience replay, reward-free consequence supervision, environment/curriculum shaping, runtime reflection/steering, system-level failure analysis) each adapt only part of the lifecycle, motivating EDDOps as complementary evaluation-to-change integration.
---
## Research questions and paper roadmap
**Covers:** Introduction RQs + Sections 2–8 outline

The study is structured around three research questions (RQs):

1. "RQ1: What are the key challenges in evaluating LLM agents across their lifecycle? To address this question, we conduct a MLR of the current evaluation landscape for LLM agents. The review examines major evaluation dimensions, including contexts, methodological approaches, and architectural concerns, to identify gaps in existing practices."
2. "RQ2: How can evaluation be procedurally integrated into the lifecycle of LLM agents? Building on the MLR data and RQ1 insights, we propose a structured process model that embeds evaluation systematically throughout the lifecycle. The model enables offline and online evaluation, supporting targeted refinements both at runtime and during (re)development."
3. "RQ3: How can evaluation be architecturally integrated into the lifecycle of LLM agents? Informed by the MLR data and RQ1/RQ2 findings, we design a reference architecture that embeds evaluation within the agent's design. The architecture provides the technical infrastructure needed to support both online and offline evaluation, enabling evidence-driven improvement of the agent."

Paper organization as stated in the chunk:

| Section | Content per chunk |
|---|---|
| Section 2 | Background and related work |
| Section 3 | Research methodology including the MLR and use of empirical evidence from the MLR to derive the process model and reference architecture |
| Section 4 | MLR results that motivate and parameterize the process model and reference architecture |
| Section 5 | Lifecycle process model for evaluation-driven development and operations |
| Section 6 | Reference architecture shaped by evidence-derived, architecturally significant requirements |
| Section 7 | Robustness of the MLR; applicability and adequacy of the process model and reference architecture |
| Section 8 | Conclusions and future work |

## Background: why evaluation is central
**Covers:** Section 2 intro

Per the chunk: "Evaluation is central to ensuring that LLM agents perform reliably and safely across deployment contexts. Beyond model accuracy, LLM agents require evaluation of reasoning and planning quality, system-level interactions, and dynamic adaptation over time [4]."

Stated purposes of evaluation:

| Purpose | Detail in chunk |
|---|---|
| Task correctness | "checking task correctness [16]" |
| Quality attributes and risks | "examining quality attributes and risks such as fairness [17, 18]" |
| Capabilities and consequences | "characterizing capabilities and potential unintended consequences [19]" |
| Adaptive improvement and risk control | "continuous evaluation supports adaptive improvement and risk control by allowing agents and their surrounding systems to refine behavior in response to observed outcomes [20]" |

## Existing LLM agent evaluation methods
**Covers:** Section 2.1

| Approach in chunk | Claim in chunk |
|---|---|
| Model-level frameworks [4] | Assess capabilities in coding [21, 22, 23] and domain apps (healthcare [24, 25], legal [26, 27], finance [28, 29]); "typically assume fixed inputs, static datasets, and aggregate scores, and they often do not account for the system-level sociotechnical interactions that arise in complex, multi-component agents [30, 31]" |
| Fixed / periodically updated benchmarks | "Static tests risk data contamination [32] and do not adapt to the dynamic, evolving contexts of real-world applications. Live or periodically refreshed benchmarks (e.g., [33, 34]) mitigate some of these issues by updating tasks over time, yet they generally stop short of enabling in-situ, real-time assessment within the operational environment." |
| System-level end-to-end metrics | "emphasizing end-to-end success metrics such as pass rate as the primary measure of performance. Although these metrics provide a holistic view of overall effectiveness, they often overlook critical intermediate decision-making steps that are essential for diagnosing failures and understanding system behavior [31]." |
| Step-based / trajectory-based methods [31, 35] | "offer finer granularity, revealing workflow efficiency, agent reasoning, and the progression of decision-making processes. However, overemphasis on step-level or trajectory-level analysis can lead to excessive complexity and make it difficult to aggregate findings into a coherent system-level view [36]." |
| Safety cases [37, 15] | "provide structured, evidence-based justifications for the reliability of LLM agents", help "regulators and developers reason about operational risks, but they must be continuously updated to remain aligned with evolving deployment conditions and changing agent behavior" |

Chunk's synthesis sentence: "these strands indicate substantial progress on evaluation, but they provide limited guidance on how evaluation outputs should systematically drive change in agents and their surrounding systems."

## Learning from evaluation: five strands
**Covers:** Section 2.2

The chunk groups work that improves behavior using "experience (such as logged trajectories, future states, and tool feedback) and evaluated evidence (such as diagnostics, structured checks, and reward signals)":

| Strand | Mechanism in chunk | Locus in chunk |
|---|---|---|
| Experience-aware reinforcement and replay [38, 39] | Reuse prior trajectories, prefer medium-difficulty high-information traces; sample multiple reasoning/tool-use paths, score with reward model or verifier, shift policy toward successful ones; mix replay buffers and fresh rollouts under stability controls | "mainly operates at development time, offline, as a model- or policy-level intervention before deployment" |
| Reward-free early experience [40] | Treat observed consequences as supervision: "the future state is what actually happened after the agent acted (for example, whether a tool call advanced the task or whether downstream checks passed)"; contrast progressing vs stalling/failing action–consequence pairs to gain competence "without requiring a curated gold label for every step" | "primarily a development-time, offline mechanism focused on model- or policy-level adaptation" |
| Environment and curriculum shaping [41] | Stage tasks easier-to-harder, enrich feedback with diagnostics instead of opaque codes, give dense per-step progress signals, then remove scaffolds to verify generalization | "treats the evaluation harness itself as an engineering lever during development time and sits at the system or pipeline level" |
| Runtime self-adaptation and self-reflection [42, 43, 14] + uncertainty-triggered steering [44] | Reflection loops (Reflexion, Self-Refine, plan–execute–reflect–memorize patterns such as MUSE) critique recent behavior, record procedural guidance ("when you see X, do Y"), condition later calls/routing/planning on it; monitor confidence, pause at high-risk points, correct before errors cascade; risk "drift or unintended side effects if not supervised" | "adapts at runtime, during operation, without redeploying or changing model weights"; "runtime or online and is mostly model- or policy-level" |
| System-level failure analysis and targeted debugging [45, 14] | Collect failing traces, classify modes (flawed plan decomposition, wrong tool call, stale retrieval, memory contamination), find earliest critical decision; fix where most effective: wrap/throttle risky tools, add guardrail checks before irreversible calls, enforce retrieval constraints, patch planner prompts | "spans both online and offline: it mines production traces and feeds back into controlled redevelopment, and it is explicitly system-level rather than purely model-level" |

Chunk's closing synthesis (cut off mid-sentence at chunk end): "most of this work optimizes the agent or its immediate environment in relative isolation, either by updating parameters during development, shaping the training or evaluation environment, or injecting self-authored guidance, memory, or corrective hints during operation. Our work on EDDOps is complementary. We treat evaluation as a" — sentence incomplete in the chunk source.

**Covers:** chunk 02-guided-by-a-systematic-synthesis-of.md (paper pp. 3–4: RQs, paper roadmap, §2 intro, §2.1, §2.2 up to mid-sentence cut-off)
