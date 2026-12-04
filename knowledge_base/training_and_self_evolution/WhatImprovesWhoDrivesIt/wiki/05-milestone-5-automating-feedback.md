> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Milestone V: Automating Feedback
**In one sentence:** Sustained agent self-improvement requires automating feedback acquisition, interpretation, and evaluation through four stages — Human-Steered, Environment-Grounded, AI-Facilitated, and Evolving Feedback — reducing dependence on human judgment.
## Key points
- Human-steered preference learning turns limited human comparisons (trajectory segments, summaries, InstructGPT responses, WebGPT browser-supported answers) into reusable reward functions, with iterated retraining as behavior changes.
- Annotation efficiency is improved by reuse mechanisms: PEBBLE relabels past experience when the reward model changes, SURF uses confidence-based pseudo-labeling plus trajectory augmentation, and active acquisition (uncertainty, coverage) plus PILAF policy-aware sampling target useful comparisons.
- Environment-grounded feedback enables automatic candidate selection and training without per-attempt human evaluation via execution outcomes: AlphaCode behavioral filtering, CodeT dual execution agreement, STaR retaining rationales leading to correct answers, ReST-EM generate-filter-finetune loops, and rule/verifiable rewards in DeepSeekMath, Tulu-3, and DeepSeek-R1.
- Finer-grained execution signals come from RLTF (unit-test outcomes at multiple granularities), RLEF (multi-step code revision), and SWE-Gym (repository-level codebases plus tests plus trajectories), but utility depends on test coverage, reference correctness, and rule properties.
- AI-facilitated feedback adds three paradigms: LLM-as-Judge for semantic judgments (G-Eval, MT-Bench, Chatbot Arena, PandaLM, JudgeLM; FLASK skills, Prometheus rubrics; Self-Refine, CriticGPT critiques; Constitutional AI, UltraFeedback, RLAIF for training), Agent-as-Judge for trajectory and tool-verified assessment (Agent-as-a-Judge, CodeVisionary, Mind2Web 2, IntellAgent, Auto-Eval Judge, AJ-Bench, Themis, VerifiAgent, EvalAgent, FACT-AUDIT, GUI-PRA, VAGEN, RewardAgent, OpenReward/OpenRM, AgentV-RL), and Decision-Model-as-Judge for cheap structured verdicts with confidence routing (PairRanker, MiniCheck, BERT-as-a-Judge, Luna-2, Skywork-Reward-V2, RewardBench, Jev, JEV-as-a-Judge, Trust or Escalate).
- AI judges have documented limits: position bias and evaluation artifacts, JETTS finding competitive reranking but weaker step-level search and ineffective critique-guided refinement in tested settings, and correlated decision-model plus generative-judge errors limiting cascade gains.
- Evolving Feedback updates the feedback mechanism itself (reward functions, rubric generators, criteria, metrics) as agents evolve: diagnostic-driven reward refinement, DynamicRubric/EvoRubric/GenRubric, SERPO discriminative criteria, EvoRS executable reward systems, and Who Grades the Grader composing failure detectors against anchored references.
---
## Overview: four feedback mechanisms
**Covers:** Section 7 intro + Figure 8

As improvement extends from agent components to environments, identifying deficiencies, evaluating candidate modifications, and guiding updates become harder; sustained autonomy requires reducing dependence on human judgments through automated feedback acquisition, interpretation, and evaluation.

Figure 8 overview (verbatim summary from chunk):

| Mechanism | How it learns |
|---|---|
| Human-Steered Feedback (Human Judgment; Active Querying) | Learn reusable supervision signals from diverse human judgments. |
| Environment-Grounded Feedback (Outcome Checking: Execute/Check, Tests, Reference Answer, Rules; Candidate Selection; Self-Training; Verifiable Reward) | Learn from verified outcomes. |
| AI-Facilitated Feedback (LLM as Judge: Output + Rubric, Score 8/10, Critique, Diagnosis; Agent as Judge: Trajectory, Tool Use, Environment State; Decision Model as Judge: Label + Probability, Evidence, Low confidence) | Learn from AI judgments. |
| Evolving Feedback (I. Rule/Rubric Evolution Rubric v1 -> Rubric v2; II. Judge/Critic Adaptation Critic v1 -> Critic v2 via Meta-Evaluation/Improvement; III. Reliability and Audit: Evolved Metric vs Validated Metric, Strong Judge, Exploitation) | Improve the feedback mechanism itself. |

Feedback is used in three ways: Selection (select high-quality outputs), Revision (refine outputs through feedback-guided correction), Training (optimize agent policies).

## 7.1 Human-Steered Feedback
**Covers:** Section 7.1

Preference learning translates comparisons of trajectory segments into reward functions for repeated optimization [52]. The same principle extends to language: summary optimization and InstructGPT learn rewards from response comparisons, reusing limited annotations during training [259, 314]. WebGPT applies preference supervision to browser-sourced answers [247]. Iterated helpful-and-harmless assistant training refreshes preference models and policies with new comparisons as behavior changes [11].

Efficiency mechanisms:

- Experience reuse and unlabeled data: PEBBLE relabels past experience when its reward model changes; SURF combines confidence-based pseudo-labeling with trajectory augmentation [174, 264].
- Active acquisition: uncertainty-based preference learning and balancing information with representation coverage in active reward modeling [246, 299].
- PILAF designs response sampling around the policy-improvement objective [83].

Directly verifiable outcomes provide a complementary automatic supervision source.

## 7.2 Environment-Grounded Feedback
**Covers:** Section 7.2

Derives automatic signals from verifiable task outcomes for candidate selection and training without per-attempt human evaluation.

- Selection: behavioral filtering in AlphaCode; dual execution agreement in CodeT, which additionally generates tests with a language model while grounding ranking in execution results [30, 189].
- Training supervision from correctness checks: STaR retains rationales leading to correct answers (including rationales regenerated with the known answer); ReST-EM alternates generation, binary outcome filtering, and fine-tuning [307, 433].
- Policy optimization: DeepSeekMath rule-reward experiments, Tulu-3 RL with verifiable rewards, DeepSeek-R1 rule-reward reasoning stages [107, 166, 297].
- Failure/finer-grained signals: RLTF converts unit-test outcomes and error info into online RL signals at multiple granularities; RLEF trains multi-step code generation to exploit execution feedback during revisions [94, 210]; SWE-Gym couples real codebases and tests with trajectories for software-engineering agents [261].

Limitation stated in chunk: feedback utility depends on test coverage, reference correctness, and assessment-rule properties; interpreting causes of failures and open-ended quality motivate AI-based interpretation and diagnosis.

## 7.3 AI-Facilitated Feedback
**Covers:** Section 7.3 intro (three paradigms: generative semantic judgment; agentic evidence acquisition and verification; specialized decision-oriented evaluation)

### 7.3.1 LLM as a Judge
**Covers:** Section 7.3.1

For open-ended tasks needing semantic judgments beyond executable checks:

- Organization and agreement: G-Eval organizes generated evaluation steps and structured scoring; MT-Bench and Chatbot Arena examine LLM-human preference agreement [220, 476].
- Reusable evaluators: PandaLM compares instruction-tuning candidates for configuration selection; JudgeLM distills generated judgments into scalable evaluators [348, 490].
- Explicit dimensions: FLASK decomposes assessment into instruction-relevant skills; Prometheus and Prometheus 2 train evaluators to use supplied rubrics across scoring and comparison formats [163, 164, 419].
- Critiques for local correction: Self-Refine task-local correction; CriticGPT code-defect detection for human oversight [235, 238].
- Training signals: Constitutional AI links principle-guided criticism and revision to supervised training then AI-generated preferences; UltraFeedback supplies diversified multidimensional judgments; RLAIF trains policies with AI preferences or direct judge rewards [12, 57, 171].
- Artifacts/limits: position bias and evaluation artifacts [180, 341]; JETTS finds competitive reranking but weaker step-level search than process reward models and ineffective critique-guided refinement in tested settings [486]. Agreement, revision success, and training gains are complementary evidence of utility.

### 7.3.2 Agent as a Judge
**Covers:** Section 7.3.2

For complex tasks requiring inspection of intermediate actions, trajectories, and external evidence:

- Requirement-guided inspection: Agent-as-a-Judge checks hierarchical requirements; CodeVisionary combines contextual analysis with fine-grained code assessment [346, 494]; structured checks cover source attribution (Mind2Web 2), policy-sensitive dialogue diagnostics (IntellAgent), decomposed completion requirements (Auto-Eval Judge) [15, 101, 178]; AJ-Bench evaluates information acquisition, state verification, and process verification [303].
- Active verification: Themis invokes external tools for preference assessment; VerifiAgent selects reasoning-specific verification tools and returns feedback for further reasoning [111, 183]; EvalAgent retrieves expert-authored guidance for implicit criteria; FACT-AUDIT adapts fact-checking probes and assesses justifications [199, 332]; GUI-PRA gathers criterion-guided visual evidence; VAGEN combines trajectory inspection with environment probing [56, 395].
- Selection/training role: RewardAgent combines preferences with factuality and instruction-following verification for selection and preference training; OpenReward trains tool-augmented OpenRM for response and training-data selection [126, 268]; AgentV-RL learns tool-interleaved verification; competitive-coding verifiers learn discriminative inputs exposing discrepancies [234, 452]. Multi-step reasoning and tool use add cost, motivating compact judgments for frequent decisions.

### 7.3.3 Decision Model as a Judge
**Covers:** Section 7.3.3

Efficient structured judgments with selective escalation to capable judges:

- Models: PairRanker joint candidate comparisons; MiniCheck claim-vs-document verification; BERT-as-a-Judge answer correctness vs references [97, 140, 324]; Luna-2 single-token evaluation; Skywork-Reward-V2 preference-trained scoring [98, 208]; RewardBench benchmarks preference reward models [167]; Jev decision-only interface returning typed verdicts and label probabilities [191].
- Confidence routing: JEV-as-a-Judge accepts confident verdicts and routes uncertain cases to reasoning judges; Trust or Escalate calibrates selective acceptance to a human-agreement level [150, 191]; uncertainty-based reward-model routing calls a strong judge for uncertain pairs [402]; rubric-judging experiments find correlated errors limiting cascade gains [279]; broader Jev benchmarking distinguishes useful probability rankings from unsuitable fixed binary thresholds [67]. Benefits depend on workload-specific threshold validation and joint error patterns.

## 7.4 Evolving Feedback
**Covers:** Section 7.4 (chunk truncated mid-section)

Fixed evaluation mechanisms may become less informative as capabilities evolve; Evolving Feedback persistently updates rules and criteria for generating, interpreting, diagnosing, and evaluating feedback:

- Diagnostic-driven reward refinement revises reward functions using training evidence in sparse structured tasks [350].
- DynamicRubric and EvoRubric adapt rubric generation as policies evolve; GenRubric trains rubric generation with self-consistency signals [42, 105, 333].
- SERPO maintains discriminative criteria as archives and policies evolve; EvoRS expands revision to executable reward systems with scoring and signal composition [185, 339].
- Who Grades the Grader evolves metrics by composing failure detectors against anchored references; its anchor-removal results show downstream skill effects [462] (sentence truncated in chunk).

Note: the chunk file ends with fragmentary lines about Asynchronous/Synchronous Co-Evolution (environment-agent alternation, joint optimization equations) that appear to belong to a different section and are cut off; they are not summarized here beyond this note since the Milestone V body text ends mid-sentence.
**Covers:** Sections 7–7.4 (chunk file 05-7-milestone-v-automating-feedback-as.md, lines 1–216; final lines truncated/bleed from co-evolution material)
