[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Verifiable Recursive Improvement
**In one sentence:** A stronger successor does not prove a better improver, so verifiable recursive self-improvement needs controlled continuations from a common start with matched budgets, reliable update acceptance, and benchmarks that separate what was revised from what feedback drove it.
## Key points
- Present agent scores can diverge from descendant productivity, so HGM [345] uses lineage-potential estimates to guide exploration, dependent on the search process that produces descendants.
- Hyperagents [455] evaluates the improver directly via improvement@k: test-performance gain of a validation-selected successor from a common starting agent within a fixed candidate budget and frozen meta-agent, though equal candidate counts do not imply equal inference and verification costs.
- MetaRSI-v1 [322] from the same start and matched continuation budgets reports second-term gains of 7.2 points with meta-update vs 4.9 without, and five-term cumulative 26.2 vs 20.7, with marginal gains declining on both paths and meta-update costs counted separately.
- AIDE2 [311] compares a discovered research agent vs the original outer improver from a common inner-agent start with three 50-step runs per arm ending at ~0.780 vs ~0.782 — an inconclusive comparison, i.e. setting-specific evidence only.
- Credible comparison needs reliable acceptance (SGM [292] controls erroneous commitments; SAGE [351] paired regression-aware acceptance; anytime-valid certificates [377]), comparable resources (FML-Bench [373], EvoPathBench [200]), generalization outside evolution tasks (RRSI [496], ModularRSI [385]), and independent anchors when evaluators evolve (RQGM [136], Who Grades the Grader [462]).
- Benchmarks split two questions — what is revised and what evidence guides revision — with Table 1 recording What Improves and Who Drives Improve per resource, where F1–F4 = Human-Steered, Environment-Grounded, AI-Facilitated, Evolving Feedback and T/C/G = task-level, cross-task, cross-generation evaluation.
- Direct improver evaluation (STOP [435], Hyperagents [455], MetaRSI [322], AIDE2 [311]) requires common starting systems, independent continuation tasks, matched continuation budgets, and separately reported improver-construction costs.
---
## 9.3 Verifiable Recursive Improvement
**Covers:** Section 9.3 (p. 22)

> "Generating stronger successors does not establish that the revised improver is better at producing future gains. Verifiable RSI therefore evaluates improver capability through controlled comparisons, rather than relying only on current task performance."

- HGM shows present agent scores can diverge from descendant productivity and uses estimates of lineage potential (Clade-Metaproductivity) to guide exploration [345]; interpretation depends on search allocation.
- Hyperagents evaluates the improver via improvement@k: test-performance gain of a validation-selected successor from a common starting agent within a fixed candidate budget and with a frozen meta-agent [455]. Equal candidate counts do not necessarily imply equal inference and verification costs.
- Controlled continuations from the same starting system under matched continuation budgets:
  - MetaRSI-v1 [322]: second-term improvements 7.2 points (meta-updated improver) vs 4.9 (without update); five-term cumulative 26.2 vs 20.7; marginal gains decline along both paths; meta-update costs counted separately.
  - AIDE2 [311]: discovered research agent vs original outer improver from common inner-agent start; three 50-step runs per arm end at approximately 0.780 and 0.782 — inconclusive.
- Verbatim caveat: "These results provide setting-specific evidence, not proof of universally stronger improvers or indefinitely accelerating recursion."
- Reliable update acceptance, comparable resources, independent assessment:
  - SGM controls erroneous commitments under adaptive testing [292]; SAGE applies paired, regression-aware statistical acceptance [351]; anytime-valid certificates support auditable acceptance of constrained self-modifications [377].
  - Harness self-evolution analyses distinguish finding useful changes from reliably validating them [23].
  - FML-Bench examines search dynamics under comparable infrastructure [373]; EvoPathBench tracks successive artifact checkpoints [200]; RRSI and ModularRSI test generalization outside evolution tasks [496, 385].
  - When internal evaluators evolve, RQGM [136] and Who Grades the Grader [462] highlight need for independent evaluation anchors.
- Verbatim caveat: "These methods strengthen the reliability of measured gains, but verified task updates or generalization alone cannot establish sustained growth in future improvement capability."

## 10 Benchmarks and Evaluation
**Covers:** Section 10 (p. 23)

> "Conventional agent benchmarks primarily assess fixed-task performance. Evaluating improvement requires distinguishing revision quality, later-task benefits, and stronger future improvement capability."

- Two complementary questions: what is revised, and what evidence guides its revision; Table 1 jointly records the What Improves and Who Drives Improve of each resource.

## 10.1 What Improves: Target Evaluation
**Covers:** Section 10.1 (pp. 23–24, Table 1)

- Executable research suites evaluate experimentation and training [28, 132, 249]; RE-Bench compares research-engineering performance across time budgets [369].
- Model-training targets: target model may differ from executing agent; PostTrainBench constrains post-training resources [278]; MLRC-Bench measures method performance [464].
- Harness protocols evaluate retained instructions, code, skills, tools, memory under a specified model [131, 330, 381]; matched starting systems and search budgets separate revision gains from additional optimization [87, 354]; Meta-Agent Challenge supplies common agent-development constraints [226]; MaD-RSI [58] uses failures across heterogeneous models to optimize a shared harness, metrics assess success coverage and joint success across models.
- Repository, browser, desktop, application suites supply executable task conditions [63, 72, 148, 217, 327, 391, 483]; paired runs with and without retained updates test persistence benefits.
- Diagnostics: SkillsBench measures paired skill-use benefits [188]; SkillScriptBench separates repair from behavior preservation [221]; EmbodiedCLBench uses offline simulation-derived transition graphs [130]; LoCoMo and LongMemEval test conversational retention and temporal reasoning [236, 371]; MemoryAgentBench adds incremental learning and selective forgetting [124]; dependency/interference diagnostics expose failures hidden by final-answer scores [69, 90].
- Generated tasks/curricula evaluated via learner performance, transfer, data efficiency [66, 109, 266, 342]; Procgen, Meta-World, MiniHack provide complementary test distributions [54, 289, 424]; MetaBench-Harness extends revision to task-construction and evaluation workflows [40]; versioned tasks and verifiers help separate generator changes from learner progress.
- AI4AI-Bench and RSI-Exam evaluate revised methods via independent retraining or sealed evaluation [51, 287]; RSIGym supplies configurable improvement tasks [240]; STOP, Hyperagents, MetaRSI, AIDE2 examine later gains of revised procedures [311, 322, 435, 455]; lineage productivity is complementary evidence dependent on search allocation [345]; full-text audit [48] distinguishes research-product assessment from improver comparison.
- Requirement verbatim: "Such comparisons require common starting systems, independent continuation tasks, and matched continuation budgets, with improver-construction costs reported separately."

Table 1 (abridged to Improver rows most relevant to this chunk; full table in chunk pp. 23–24; F1–F4 = Human-Steered, Environment-Grounded, AI-Facilitated, Evolving Feedback; T/C/G = task-level, cross-task, cross-generation; † = study-specific protocol):

| Benchmark / Study | What Improves | Who Drives Improve | Evaluated Capabilities | Scope |
|---|---|---|---|---|
| AI4AI-Bench [51] | Improver | F2 | Algorithm utility after independent retraining. | T |
| RSI-Exam [287] | Improver | F2 | Revised-method gains under sealed replay. | T |
| STOP† [435] | Improver | F2 | Downstream utility of revised improver code. | T/G |
| Hyperagents† [455] | Improver | F2 | Candidate-generation utility at fixed budgets. | C/G |
| AIDE2† [311] | Improver | F2 | Later gains from frozen research-agent revisions. | T/G |
| MetaRSI† [322] | Improver | F2 | Later gains: original versus revised improver. | G |
| RQGM† [136] | Improver | F4 | Task gains and reliability of co-evolving judges. | G |
| Double Ratchet† [462] | Improver | F4 | Fixed-reference agreement and held-out gains. | C |
| HGM† [345] | Harness | F2 | Lineage potential via Clade-Metaproductivity. | C/G |

## 10.2 Who Drives Improve: Feedback Evaluation
**Covers:** Section 10.2 (p. 25)

- Protocols must distinguish signals available during improvement from measurements used only for final acceptance.
- InstructGPT [259] (study-specific): distinguish preferences collected for improvement from held-out human judgments; report annotation cost and agreement.
- Verifiable outcomes: RSIBench-Data's checkpoint selection and official evaluation share a task subset [239], limiting held-out generalization claims; FinEvolveBench exposes delayed, noisy outcomes with limited experience reuse [492]; control outcome availability, temporal leakage, prior-experience access.
- AI-simulated users/preferences differ from real human guidance: τ-bench and τ2-bench users are AI-simulated [13, 418]; PAHF studies adaptation to simulated preferences [197]; FinEvo-Bench compares retained experience with paired state-reset runs using fixed AI scoring and diagnostic feedback [64]; PaperBench uses AI judges for replication rubrics [312]; MLR-Bench uses AI reviews [32]; human-authored rubrics do not make AI grading Human-Steered; hidden final judgments may assess without guiding revision; report judge versions, prompts, whether diagnoses are available during improvement.
- Feedback-mechanism changes: EvoRubric updates rubric generation and retained criteria [105]; RQGM co-evolves agents and evaluators using ground-truth anchors to govern replacement [136]; Double Ratchet evolves inspectable metrics against anchored references and couples metric/skill updates [462]; comparing feedback versions needs fixed or independently anchored references — improved internal scores alone do not prove more reliable evaluation.
- FinEvo-Bench [64] vs FinEvolveBench [492]: harness evolution with AI-facilitated vs environment-grounded feedback; environment-grounded feedback supports both model and improver evaluation (Table 1); CHASE counterfactual protocol shows fresh tasks alone can preserve protocol shortcuts [489]; report object changed + feedback accessible at each revision, with task exposure, retained state, repeated runs, total development and deployment costs.

## 11 Applications
**Covers:** Sections 11–11.5 (pp. 25–26)

- Table 2 targets: O = Output, M = Model, H = Harness, E = Environment, I = Improver; retains task artifacts, reusable components, improvement procedures.
- 11.1 Software Engineering: executable tests support immediate repair and reusable updates (SWE-agent, Agentless, SWE-Search [7, 383, 407]); later-task gains need retained rules/experience/harness revisions/learned parameters (SWE-Exp, HarnessPro [37, 262], ReTerm, SWE-RL [362], R2E-Gym and SWE-smith [138, 408]); gains qualified by repository overlap, supervision sources, regression behavior, reuse.
- 11.2 Autonomous AI Research: agents iterate over executable code candidates [144, 155, 169, 253, 285]; AI Scientist series extends to manuscripts/review [225, 405]; Athanor trains separate target models [488] vs Épi retains research memory with fixed weights [135]; Épi-turbo FrontierOR comparison uses one run per task/system, limiting statistics [135]; Agentic Scientist includes human collaboration [168] vs ScientistTwo simulated review [248]; STOP, Hyperagents, AIDE2, MetaRSI assess revised procedures via subsequent outcomes [311, 322, 435, 455].
- 11.3 Scientific Discovery: Coscientist, A-Lab, ChemCrow link chemistry/materials decisions to tools/evidence [17, 19, 320]; LLM-RDF uses analytical measurements in Bayesian optimization with human-reviewed plans [288]; biological systems at different validation levels: HypoForge / Little Scientist computational critique [273, 309] vs Co-Scientist, Virtual Lab, Robin physical experiments under reported human-participation conditions [95, 100, 318].
- 11.4 Web and Digital Agents: Mind2Web / WebLINX demonstrations [65, 227], WebVoyager live execution [113]; ExpeL, ReasoningBank, SkillWeaver retain guidance/procedures [260, 468, 472]; Skill-Evo4GUI repeated-task reuse vs empty-library control [121]; Agent S4 revises interaction resources under fixed meta-agent model and harness [1]; benefit depends on later-task success and recovery from obsolete skills as interfaces/evaluators/news change.
- 11.5 Open-World and Embodied Agents: Voyager / WorldCoder retain skills or predictive programs; EnvGen / OMNI-EPIC generate training conditions [77, 323, 335, 432]; Table 2 contrasts EmbodiedEvo frozen-skill transfer to unseen scenes [186] with ReTrace corrections validated on four physical tasks [428]; EvolvingBrain frozen-experience transfer vs ASENA repeated simulation + robot demo [49, 213].
