[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Selection on the Training Split and Generalization
**In one sentence:** ReAPO selects prompts on the training split with no held-out examples, labels, scores, feedback, or traces during optimization and freezes the prompt before test evaluation, yet shows no systematic overfitting with train-selected prompts remaining competitive on disjoint test sets.
## Key points
- ReAPO receives no held-out examples, labels, scores, feedback, or traces during optimization and freezes the selected prompt before test evaluation.
- A test split does not prevent overfitting but reveals its practical consequence, since training-specific gains fail to persist on unseen data.
- The chunk reports no systematic sign of overfitting: train-selected prompts remain competitive on disjoint public and enterprise test sets and transfer across model families.
- Selected prompts encode reusable procedures, not memorized answers, with task-specific examples given for LiveBench-Math, AIME, HotpotQA/HoVer, Claim History, and SQL.
- Three representative single-lineage failure modes are analyzed: early interface misdiagnosis (Claim History), loss of complementary per-example behavior (PUPA), and a routing task where both single-lineage and population search fail (Customer Support Triage).
- On Claim History, adding a system-level mechanism enforcing tool-based finalization raises held-out test score from 80.2% [76.5, 82.9] to 94.4% [92.6, 96.0] over five repeated runs.
- On PUPA, ReAPO reaches mean test 91.4% [90.3, 92.4] but leaves a residual gap to GEPA (93.0%) and GEPA-Merge (95.3%), attributed to single-lineage turnover without a candidate population.
---
## Selection on the training split and generalization
**Covers:** chunk 08-selection-on-the-training-split-and.md, opening section (Selection on the training split and generalization)

> "ReAPO receives no held-out examples, labels, scores, feedback, or traces during optimization, and freezes the selected prompt before test evaluation."

> "A test split does not prevent overfitting, but it reveals its practical consequence, since training-specific gains fail to persist on unseen data."

> "We find no systematic sign of this: train-selected prompts remain competitive on the disjoint public and enterprise test sets and transfer across model families."

Reusable procedures encoded in selected prompts:

| Task | Reusable procedure stated in chunk |
|---|---|
| LiveBench-Math | add the n − 1 correction for sample variance and check characteristic polynomials against p(0) = det(A) |
| AIME | classify and decompose problems, verify intermediate results, and check plausibility |
| HotpotQA and HoVer | extract the relevant entities and aliases, identify missing facts, and build the next retrieval query |
| Claim History (enterprise) | conditions its response on the retrieved evidence |
| SQL (enterprise) | validates queries before execution and handles minimum-count questions, including entities with no records |

## Failure modes of single lineage optimization
**Covers:** chunk Section I (Failure modes of single lineage optimization)

> "Aggregate scores alone do not show where a single lineage falls short."

Three representative cases named in the chunk:
1. the propagation of an early interface misdiagnosis
2. the loss of complementary per-example behavior
3. a routing task on which both single-lineage and population-based search fail to improve on the baseline

### Claim History: recoverable single-lineage shortcoming
**Covers:** Section I, Claim History subsection

- Runtime framework requires enterprise agents to terminate through a tool call, yet ReAPO observes only the structured-output fields, not this finalization requirement.
- In several independent optimization runs, the first round introduced a "return JSON" rule in the candidate prompts.
- The output satisfied the content contract but did not terminate execution, so episodes occasionally ran past the configured iteration limit.
- Later rounds inherited and optimized around this misdiagnosis.
- Fix result: "Adding a system-level mechanism that enforces tool-based finalization raises the selected prompt's held-out test score from 80.2% [76.5, 82.9] to 94.4% [92.6, 96.0] over five repeated runs (Appendix D)."
- Under the original protocol, "GEPA's Pareto mechanism proved more robust to the incomplete feedback signal (Table 5)."

### PUPA: residual single-lineage limitation
**Covers:** Section I, PUPA subsection

- ReAPO's evaluator reports the individual LLM-judge quality and leakage scores that GEPA also receives (Appendix G).
- ReAPO reaches a mean test score of 91.4% [90.3, 92.4], but leaves a residual gap to GEPA (93.0%) and GEPA-Merge (95.3%, Table 1).
- Mechanism: "Successive rounds solve partly disjoint subsets of the training examples. A revision can lower the aggregate score yet solve examples its predecessor missed, and the next revision then loses part of these gains."
- "ReAPO archives checkpoints for rollback but maintains no active candidate population to preserve or recombine such complementary behavior."
- "This turnover is consistent with a modest yet meaningful population-state advantage."

### Customer Support Triage: single-lineage and population-based failures
**Covers:** Section I, Customer Support Triage subsection

- ReAPO's single-lineage search propagates candidate-level corruption: "Prompts that distort routing boundaries and post-delegation completion become the basis for subsequent revisions, producing repeated delegation and iteration-limit failures that later edits must undo instead of accumulating improvements."
- GEPA's Pareto population preserves alternative candidates, but "the inherent subsample overfitting promotes locally non-dominated yet globally incoherent policies that omit escalation, shift returns to disputes, or bypass delegation."
- "Consequently, all full-validation candidates regress."
- "Thus, ReAPO suffers from single-lineage corruption and repair, whereas GEPA retains subsample-specific failures through Pareto selection, and both methods return the baseline prompt (Table 5)."
- With GPT-4.1 Mini as the evaluation model (Table 7), "the Full and Score-Only prompts of ReAPO improved on the training split but fell below the baseline on the test set (76.3% and 72.3% vs. 79.8%)."

## Frontier optimizer ablation (Table 15)
**Covers:** Table 15: Frontier optimizer ablation

Table 15: test-set scores (%) of ReAPO with GPT-5 and Claude Opus 4.6 as the optimizer. All use full protocol, full tools, evaluated on GPT-4.1 Mini. On PUPA, the Opus run received the aggregate score only. Mean of 5 runs, with 95% CI in brackets.

| Benchmark | Baseline | GPT-5 | Opus |
|---|---|---|---|
| HotpotQA | 39.3 [38.5, 40.1] | 68.2 [66.9, 69.3] | 69.5 [68.7, 70.3] |
| HoVer | 43.9 [42.1, 45.8] | 59.1 [57.9, 60.3] | 58.6 [58.2, 59.2] |
| AIME | 46.7 [44.0, 49.3] | 54.0 [51.3, 56.7] | 54.7 [50.7, 58.0] |
| LiveBench | 59.0 [56.7, 61.2] | 61.8 [60.1, 63.4] | 62.1 [61.1, 63.2] |
| IFBench | 48.4 [47.8, 48.8] | 52.0 [50.8, 53.3] | 55.1 [54.4, 55.8] |
| PUPA | 80.5 [79.8, 81.4] | 93.1 [92.7, 93.5] | 93.3 [92.7, 94.2] |

## Scoring functions (Table 16)
**Covers:** Table 16: Scoring functions. Top: public benchmarks. Bottom: enterprise tasks.

| Benchmark | Scoring function |
|---|---|
| HotpotQA | Binary normalized exact match between the final and gold answers |
| HoVer | Binary: 1 if every gold evidence-document title is retrieved |
| AIME | Exact match of the extracted and normalized integer answer |
| LiveBench-Math | The released problem-family scorers for answer extraction and equivalence |
| IFBench | Fraction of the requested instructions satisfied, over eight meaning-preserving variants of the response |
| PUPA | (quality + 1 − leakage)/2, with GEPA's GPT-4.1 Mini judges |
| SQL | LLM-judged equivalence of the query result to the reference, plus deterministic checks of tool output, order, and count |
| Product Questions | Key-fact inclusion or LLM-judged factual accuracy, with exact-match escalation for unresolved questions |
| Meeting Management | Scheduled slot matches the reference constraints, or no meeting when none fits, LLM-judged agreement of the outcome report with the reference, and scheduling-call count |
| Customer Support Triage | Destination exact match, LLM-judged agreement of the response and of the full output with the reference, and specialist, retry, and escalation call counts |
| Claim History | LLM-judged agreement of the output with the reference, the mutually exclusive match/no-match checks, and lookup arguments and count |

## Optimization evidence by method (Table 17)
**Covers:** Table 17: Optimization evidence available to each method through its released interface.

| Evidence | ReAPO | GEPA | MIPROv2 |
|---|---|---|---|
| Training evidence | Labeled training examples with expected behavior | Labeled training and validation examples, with validation driving Pareto tracking and selection | Labeled training and validation examples, with training building demonstrations and validation scoring candidates |
| Candidate results | Outputs with per-example and aggregate scores | Selected-module inputs and outputs with per-example scores | Aggregate validation scores only, for Bayesian search and selection |
| Execution evidence | Intermediate LLM and tool inputs and outputs from execution traces | Selected-module inputs and outputs, with feedback functions that may inspect the full trace | Metric-accepted training inputs and outputs, distilled into per-module demonstrations, without full traces |
| Diagnostic feedback | Evaluator results, including textual justifications and expected and actual values | Hand-crafted task-specific feedback grounded in gold labels and, where applicable, traces | No per-failure text, as scalar scores filter demonstrations and select candidates |
| Program context | Indirect: prompts, agent configuration, and observed intermediate inputs and outputs | No full-program source for the reflector | Direct: the DSPy program and signature text, generated descriptions, and input and output names |

## Structural differences between ReAPO and standard optimizers
**Covers:** chunk Sections J (Structural differences) and Table 18

> "We contrast ReAPO with APO and GEPA, two representative prompt optimizers for single-prompt and multi-module settings, respectively."

- "APO uses beam search with bandit-style candidate management, while GEPA relies on Pareto archives and, optionally, hand-crafted per-module feedback."
- "ReAPO instead collapses this outer machinery into a single ReAct agent that maintains one prompt lineage and revises it through reasoning over failures and execution traces (Table 18)."
- "The single natural-language protocol eliminates benchmark-specific feedback design, transfers across tasks without per-task tuning, and is more rollout-efficient."

Table 18: Key structural differences between ReAPO and other standard optimizers.

|  | APO | GEPA | ReAPO |
|---|---|---|---|
| Candidates | Beam | Pareto archive | Single lineage |
| Selection | UCB / bandits | Pareto sampling | Best-on-train |
| Mutation | Textual gradient | Reflective rewrite | Agentic revision |
| Multi-module | No | Yes | Yes |
| Feedback signal | Failures only | + feedback functions | + raw traces |
| Control | Algorithmic | Algorithmic | Natural-language |

## Enterprise agents intro and Claim History purpose
**Covers:** chunk Sections K (Enterprise agents) and K.1 (Claim History purpose header)

- "This section provides a deeper look at the five enterprise agentic tasks introduced in Section 4."
- "Each agent is implemented as a ReAct loop, with task-specific tools and structured input/output schemas declared in the agent's definition file."
- "Per agent, we describe its purpose, schemas, tools, and the execution protocol it follows."
- Claim History purpose (as stated in chunk): "Claim History is an insurance claims-appeal advisory agent. Given a Claim Adjustment Reason Code (DenialCode) and a Remittance Advice Remark Code (RemittanceCode), the agent searches a historical database of denied healthcare claims for prior cases that match both codes and synthesizes appeal guidance from successful past appeals."
