# POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation
> PDF pinned (not copied): https://arxiv.org/abs/2601.11816 — run work-dir source.pdf is 5490645 bytes (> 2 MB limit), see ~/.local/share/agentic_factory/distill/research-multi-agent-systems-agentic-factories-su-2ccb/src-41/source.pdf.
Source: https://arxiv.org/abs/2601.11816
Kind: pdf
Fetched: 2026-10-08T12:20:39.935578+00:00
Tool: pdftotext
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/agentic_factories_survey_202610
Topic: multi_agent_systems

                                         POLARIS: Typed Planning and Governed Execution
                                         for Agentic AI in Back-Office Automation
                                         Zahra Moslemi1 , Keerthi Koneru2 , Yen-Ting Lee3 , Sheethal Kumar2 , Ramesh Radhakrishnan2
                                         1 University of California, Irvine, 2 Center for Advanced AI, Accenture, 3 University of California, San Diego




                                         Enterprise back-office workflows require agentic systems that are auditable, policy-aligned, and op-
                                         erationally predictable, capabilities that generic multi-agent setups often fail to deliver. We present
                                         POLARIS (Policy-Aware LLM Agentic Reasoning for Integrated Systems), a governed orchestration
                                         framework that treats automation as typed plan synthesis and validated execution over LLM agents. A
                                         planner proposes structurally diverse, type-checked directed acyclic graphs (DAGs); a rubric-guided




arXiv:2601.11816v1 [cs.AI] 16 Jan 2026
                                         reasoning module selects a single compliant plan; and execution is guarded by validator-gated checks, a
                                         bounded repair loop, and compiled policy guardrails that block or route side effects before they occur.
                                         Applied to document-centric finance tasks, POLARIS produces decision-grade artifacts and full execution
                                         traces while reducing human intervention. Empirically, POLARIS achieves a micro-F1 of 0.81 on the
                                         SROIE dataset and, on a controlled synthetic suite, achieves 0.95–1.00 precision for anomaly routing
                                         with preserved audit trails. These evaluations constitute an initial benchmark for governed Agentic AI.
                                         POLARIS provides a methodological and benchmark reference for policy-aligned Agentic AI.
                                         Keywords: Agentic AI; Enterprise Automation; Back-Office Tasks; Benchmarks; Governance; Typed
                                         Planning; Evaluation


                                         1. Introduction
                                         Enterprise back-office automation (e.g., accounts payable, contract checks) imposes requirements
                                         that generic multi-agent LLM stacks often fail to meet: actions must be auditable, operationally
                                         predictable, policy-aligned, and governed before any side effects occur, and reliably evaluable against
                                         reproducible metrics. In practice, untyped tool calls, best-of- 𝑁 prompting, and open-ended retries
                                         yield brittle pipelines with unclear provenance and no predictable service-level agreement (SLA)
                                         guarantees. We argue that meeting enterprise guarantees requires re-casting orchestration as typed,
                                         governed planning and execution where plans are type-checked and structurally diverse; selection is
                                         rubric-based and policy-aware; and execution is guarded by validators and compiled policy checks
                                         that gate side effects.
                                         Recent progress in Agentic AI has created powerful but ungoverned multi-agent stacks. Modern
                                         LLMs now support precise language understanding and the use of controlled tools (OpenAI et al.,
                                         2023), enabling agentic systems for operational work. LLM-based agents combine core reasoning with
                                         domain tools (Qin et al., 2024; Wang et al., 2024); multi-agent systems assign specialized roles across
                                         workflows (Wu et al., 2023b; Hong et al., 2024); and planning-centric frameworks cast orchestration
                                         as agent-oriented planning (AOP) with typed sub-tasks (Li et al., 2024). In parallel, workflow-centric
                                         approaches represent execution as a directed acyclic graph (DAG) of tool calls with explicit interfaces
                                         (Wu et al., 2023b; Hong et al., 2024), often following a plan-then-act paradigm that synthesizes
                                         candidate workflows before selection (Author et al., 2025; Wu et al., 2023b). However, enterprise
                                         deployment of such Agentic AI remains limited by the lack of typed planning, evaluation metrics, and
                                         auditable execution paths.
                                         Applying these ideas in regulated settings is challenging: inputs are heterogeneous and legally
                                         constrained, and errors carry financial risk. Common stacks (a) pass untyped input/output (I/O) in


                                         Corresponding author(s): Keerthi Koneru (keerthi.koneru@accenture.com). All work was done during the authors’ tenure at Accenture.
                                         © 2026 Accenture. All rights reserved
                POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation



free-form messages, (b) treat plan generation as best-of- 𝑁 prompting without structural diversity
guarantees, (c) lack compiled policy checks that gate side effects, and (d) don’t use past experience to
guide future decisions; making governed, auditable behavior difficult to guarantee.
To overcome these inherent drawbacks, we introduce POLARIS, a modular orchestration framework
that treats back-office automation as planning over typed agents. A Chain-of-Action planner proposes
a small set of structurally diverse type-checked DAGs; a lightweight reasoning selector chooses one
plan using a rubric over compliance, safe sequencing, and parsimony. Execution is then guarded: the
validator checks gate side effects and drives a targeted parser–validator repair loop, while compiled
policy guardrails (e.g., thresholds, currency rules, segregation-of-duties (SoD)) block, route, or
annotate actions prior to external effects. The result is an auditable decision object and complete
execution trace suitable for regulated environments (Figure 1).
Relative to prior multi-agent DAG systems, POLARIS (i) enforces type-sound composition with first-
class diversity constraints at plan generation (not just prompt sampling), (ii) uses a rubric-based
selector that is policy-aware and emits auditable JSON decisions, and (iii) bounds latency and cost
via a validator-gated repair loop that targets only failing fields before any external side-effects. In
synthetic invoice suites and the SROIE benchmark, the same plan–select–act loop shows strong
extraction accuracy and high-precision policy/anomaly routing while preserving end-to-end lineage.
This work contributes to the broader effort to establish reproducible benchmarks and evaluable
frameworks for Agentic AI in enterprise settings. POLARIS provides a reference implementation
for typed policy-aware orchestration that can be quantitatively assessed in controlled enterprise
scenarios.
The remainder of this paper is organized as follows: Section 2 reviews prior advances in agentic
process automation, benchmarking, and programmatic prompting. Section 3 introduces the enterprise
task setting, notation, and agent taxonomy used throughout this work. Section 4 formalizes the
POLARIS framework, covering typed plan synthesis, rubric-based reasoning, and dependency-aware
execution. Sections 4.6–4.7 describe the validator-gated repair loop, policy guardrails, and risk control
mechanisms. Section 5 presents empirical evaluations and benchmark comparisons, while Section 6
concludes with implications for governed, auditable agentic automation and future benchmark
development.


2. Related Work
LLM-based back-office automation spans general orchestration frameworks and domain-specific
systems. ProAgent reframes Robotic Process Automation as Agentic Process Automation by having an
LLM synthesize executable workflows and coordinate sub-agents for data-dependent branches (Ye
et al., 2023). SmartFlow complements this with vision and LLM planning to operate changing
enterprise UIs without fragile selectors (Jain et al., 2024). Domain-aligned approaches harden
governance: FinRobot introduces finance-focused Generative Business Process AI Agents that map
intents to ERP tasks via rule-constrained planning, Chain-of-Actions execution, and human-in-the-
loop for auditability (Yang et al., 2025); Agent-S formalizes the execution of the SOP with a state-
decision planner, an action executor for API/user steps, and shared execution memory for fault
recovery (Kulkarni et al., 2025); and an RL-guided multi-agent parser learns document classification,
schema induction, and iterative extraction to handle layout drift in invoices and POs (Amjad et al.,
2025). Although not enterprise-specific, Generative Agents contribute reusable patterns for memory,
retrieval, and reflection that stabilize multi-step behaviors (Park et al., 2023).
Benchmarks and evaluation. Recent evaluation efforts emphasize process-aware benchmarking



                                                                                                          2
                POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation



beyond final task success. AgentBench and AgentBoard introduce structured multi-environment
evaluations with fine-grained analytical metrics for LLM agents (Liu et al., 2023; Ma et al., 2024),
while BrowserGym and WebArena provide reproducible web-based environments to test planning,
tool use, and long-horizon reasoning (Lemke et al., 2024; Zhou et al., 2023). Governance-focused
frameworks such as Safe Agents (Huang et al., 2024) and rubric-based evaluation methods such as
LLM-as-Judge (Zheng et al., 2024) underscore the importance of accountability and transparent
decision traces—key motivations for POLARIS’s policy-aware orchestration. Our work focuses on
typed planning, policy-aware selection, and validator-gated repair producing auditable traces, areas
not emphasized in UI/web benchmarks.
Programmatic prompting and planning priors. Beyond conventional prompt templates, DSPy
compiles declarative LLM pipelines into self-improving modules and provides structured priors that
enable optimizable, type-constrained plan synthesis (Khattab et al., 2023). AutoGen demonstrates
scalable multi-agent conversations with coordination patterns, but lacks type contracts or compiled
policy guardrails (Wu et al., 2023a). In broader multi-agent planning, Voyager (Wang et al., 2023)
shows how exemplar-guided exploration and continual learning improve long-horizon agent behavior.
POLARIS unifies these strengths by enforcing typed planning, policy compliance, and bounded repair
loops, establishing a governance layer critical for enterprise-grade auditability and reliability.


3. Preliminaries
We target document-centric enterprise workflows (e.g., invoice processing) where heterogeneous
inputs—PDFs, emails, prompts, or API events—must yield decision-grade artifacts such as validated
records, approvals, or audit reports. Let X denote raw inputs and 𝜏 ∈ T be the normalized task record
summarizing the metadata and required fields.


Typed agents and I/O contracts. POLARIS maintains a library A = { 𝐴1 , . . . , 𝐴𝑛 } of GPT-backed
components, each specifying a capability description, typed I/O schemas, pre/postconditions, and
policy or risk tags (eligibility, side effects, segregation-of-duties). Agents are grouped as: Normalizer
(InputNormalizer); Planning & Selection (CoAPlanner, ReasoningAgent); Data Extractors
(DocumentParser, DataValidator); Data Processors (RecordMatcher, PolicyRetrieval,
AnomalyDetection, RiskControl, APIAccess, Scheduler); and Reconciliation (Approval,
ReportGenerator).


Plans as typed DAGs. A plan 𝑝 is a directed acyclic graph 𝐺 𝑝 = (𝑉𝑝 , 𝐸 𝑝 ) of agent invocations whose
edges are type-checked against declared I/O contracts. Feasibility requires: (i) input compatibility,
(ii) compliance ordering (e.g., parse→validate→risk/approval), and (iii) adherence to concurrency
limits. Execution follows completion-based semantics—nodes become eligible when all parents fin-
ish—allowing safe fan-out and aggregation of partial evidence.


Compliance and anomaly primitives. Policy checks detect unknown vendors, threshold breaches,
and currency mismatches (Section 4.7). Anomalies use a robust vendor-wise score:

                                                            | 𝑥 − median𝑣 |
                                         𝑧MAD ( 𝑥 ; 𝑣) =                    ,
                                                           1.4826 · MAD𝑣
flagged if 𝑧MAD > 𝑘mad (default 3.5), with cohort/global fallback and date-sanity validation (Sec-
tion 4.8). Additional details, agent role definitions, Table 6 appear in Appendix A.


                                                                                                          3
                POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation




Figure 1 | Overview of POLARIS orchestration with governed plan selection. Raw inputs (prompt-
s/triggers/PDFs) are normalized by the InputNormalizerAgent. The CoAPlannerAgent pro-
poses multiple structured execution plans; a Reasoning Agent scores them and selects a single
plan. The chosen plan executes as a DAG: a DocumentParserAgent and DataValidatorAgent
run with a bounded repair loop (orange) to improve extractions, after which only the required Data
Processor Agents are invoked (e.g., RecordMatching, PolicyRetrieval, AnomalyDetection,
RiskControl, APIAccess). Reconciliation Agents (Approval, ReportGenerator) produce
decision-grade outputs (Structured Report, Approval/Decision Action, Inference/Alert Result). Dashed
lines indicate data/control flow across stages. DSPy few-shot learning supplies planning priors.


4. Method

4.1. POLARIS Overview

POLARIS operationalizes the above as a plan–select–act loop over typed agents (Figure 1). It modular-
izes normalization, plan synthesis, reasoning-driven selection, guarded execution, and continuous
feedback—each stage auditable and policy-aligned.


4.2. (1) Normalization

This stage converts heterogeneous input formats from the enterprise into a canonical JSON record, enabling
type verification and policy tagging for reproducible downstream execution.
InputNormalizerAgent maps raw inputs 𝑥 ∈ X (files, free text, events) to a canonical task record
𝜏 = 𝑓norm ( 𝑥 ) consumed by downstream agents. It handles diverse inputs (schedules, prompts, PDFs,



                                                                                                          4
                POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation



emails, API events), categorizes, and normalizes them for consistent downstream processing.
Concretely, the agent is an Autogen ConversableAgent prompted with a strict JSON schema
and returns a single JSON object with fields:

   • task_type: coarse task category (e.g., document_parsing, user_command, event_triggered);
   • input_format: acquisition mode (e.g., file, text, file+instruction, event);
   • file_name: original filename if present, otherwise empty;
   • file_type: MIME/extension (e.g., pdf, png, eml, csv) or none;
   • timestamp: ISO-8601 time associated with 𝑥 (ingest or document time);
   • origin: source identifier (e.g., email, upload, chat);
   • instruction: user/system instruction if supplied;
   • meta: auxiliary key–value pairs (e.g., locale, BU, region, channel).

The implementation enforces (i) schema-guided prompting, (ii) model invocation via generate_reply,
and (iii) deterministic JSON extraction—the last JSON object in the response is regex-parsed. In case
of failure to recover a valid JSON, the agent returns a structured error payload with the raw model
response, enabling safe fallback or escalation without side effects. This normalization removes input
heterogeneity before planning, ensuring reproducible type checks and policy attachment.


4.3. (2) Candidate Plan Synthesis (CoAPlanner)

Goal. Given a normalized task record 𝜏, the planner must propose a set of 𝐾 typed, feasible, and
pairwise distinct workflow hypotheses

                                      Π ( 𝜏) = { 𝑝1 , . . . , 𝑝𝐾 },    𝑝𝑘 ∈ P ,

where each 𝑝𝑘 is a directed acyclic graph (DAG) of agent invocations whose edges respect the declared
input/output (I/O) types and policy tags (Section 3). Plan synthesis is modeled as diversification
under type constraints guided by model priors.


Core reasoning steps. Internally, the CoAPlanner performs three sequential reasoning steps before
generating candidate DAGs:

   • Interpret Task Intent: Derive the required outcome from the parsed task_type of 𝜏;
   • Select Required Agents: identify task-specific agents relevant to execution;
   • Sequence Agent Calls: order agents by dependencies and conditional triggers.


Typed, constraint-guided generation. We view the planner as a conditional generator 𝐺𝜃 ( 𝑝 | 𝜏, E)
on typed DAGs, where E is a small exemplar bank. Each draw 𝑝 ∼ 𝐺𝜃 must satisfy feasibility (type-
compatible edges; intrinsic orderings such as parse→validate→risk/approval) and minimality (no
superfluous stages). Feasibility is enforced at generation by emitting node signatures and checking
edge composition against I/O contracts; minimality is encouraged through a brevity prior in the
planner’s scoring.


Diversity as a first-class constraint. Rather than sample duplicates and prune, we **enforce
diversity during generation.** Let ∼ denote an equivalence relation identifying DAGs with the same
ordered “core chain” and dependency structure. The planner returns Π ( 𝜏) such that 𝑝𝑖 ≁ 𝑝 𝑗 for all 𝑖 ≠ 𝑗.


                                                                                                          5
                 POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation



Practically, candidates must differ in agent set, edge structure, or stage ordering while maintaining
type soundness. Formally, the planner solves:
                              ∑︁
                         max         𝑠𝜃 ( 𝑝; 𝜏) s.t. 𝑝 ∈ F ( 𝜏) ∀ 𝑝, 𝑝𝑖 ≁ 𝑝 𝑗 ∀𝑖 ≠ 𝑗.             (1)
                           Π (𝜏)
                                   𝑝∈ Π (𝜏)


where 𝑠𝜃 is the planner’s internal plausibility score and F ( 𝜏) the feasible set.


Domain priors via few-shot planning. To bias generation toward policy-consistent plans, we
instantiate E (few-shot memory) using DSPy (Declarative Self-improving Python), which compiles
LLM prompts into structured, trainable programs. DSPy encodes reusable planning modules that are
optimizeable and updateable. For CoAPlanner, E includes compact labeled scenarios (positive/nega-
tive, anomaly exemplars, approval thresholds) describing the ideal agent chains and rationales. These
exemplars are compiled by DSPy into a reusable planning program conditioning 𝐺𝜃 during generation.
When producing its 𝐾 DAGs, CoAPlanner biases sampling toward successful chain patterns (e.g.,
parse→validate→risk/approve) while exploring alternative edge structures. This yields efficient and
robust few-shot planning.
The Reasoner later evaluates these DSPy-guided candidates, ensuring that only type- and policy-sound
DAGs advance. Thus DSPy supplies CoAPlanner with a structured prior narrowing the search space
to high-quality, diverse, interpretable 𝐾 -plan proposals.


Policy-aware invariants. Certain invariants are hard-coded: invoices with vendors must retrieve
policy context before irreversible actions; “month-end” workflows must stage scheduling before report
emission; and approval sinks must trail validation and risk control. These invariants restrict F ( 𝜏) to
type- and policy-sound plans.


4.4. (3) Reasoning-Based Selection (ReasoningAgent)

Objective. Given a diversified set Π ( 𝜏) = { 𝑝1 , . . . , 𝑝𝐾 } of typed plans (Section 4.3), the selector
chooses a single plan
                                        ˆ = arg max 𝑈 ( 𝑝; 𝜏)
                                        𝑝                                                              (2)
                                                         𝑝∈ Π (𝜏)

with

                              𝑈 ( 𝑝; 𝜏) = 𝑤1 compliance( 𝑝) + 𝑤2 sequencing( 𝑝)                            (3)
                                              + 𝑤3 parsimony( 𝑝) + 𝑤4 prior( 𝑝) .                          (4)

The four rubric terms are: (i) compliance: verifies admissible agents and contract/policy eligibility;
(ii) sequencing: evaluates ordering quality, favoring safe sequences (parse→validate→risk/approval)
while penalizing unsafe permutations; (iii) parsimony: prefers minimal non-redundant step sets;
and (iv) prior: planner-assigned self-consistency score. Weights ( 𝑤1 , 𝑤2 , 𝑤3 ) are fixed in this work.


Selector as a constrained reasoner. We instantiate the selector as a lightweight reasoning LLM that
(a) evaluates rubric terms against the typed plan specification and (b) emits a structured decision: a
plan index and a short justification. Using the normalized record, the candidates 𝐾 , and the rubric, it
returns a JSON object containing chosen_index and reason.
Plans that fail any hard constraint (policy or type) are discarded before scoring.


                                                                                                            6
                POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation




                                                    Document
                                                     Parser




                            Policy                     Risk                      Anomaly
                            Check                     Check                       Check
                                                        Parallel




                                                    Approval




                                                      Report




Figure 2 | Dependency-aware parallel scheduler. The scheduler converts the planner’s ordered list
of agents into a DAG that enables safe parallelism. DocumentParser runs first; middle-stage checks
run concurrently; sinks wait for all upstream checks.


Reasoning-tuned LLMs improve constraint awareness, calibrated comparison, and structured output
control. They maintain policy/order invariants, apply rubric ties rationally, and emit strict JSON
enabling fail-fast rejection and auditable decisions. Importantly, the selector evaluates only among
pre-validated candidates without altering types or adding actions.


4.5. (4) Guarded Execution with a Dependency-Aware Scheduler

Given the selected plan 𝑝ˆ, the execution proceeds as a dependency graph with completion-based
semantics. The scheduler converts CoAPlanner’s ordered stages into a typed DAG and runs ready
nodes in parallel while honoring dependencies (Figure 2).


Execution model. We maintain a readiness set 𝑅 of nodes whose predecessors have been successfully
completed. At each step, the scheduler dispatches all nodes in 𝑅 subject to resource limits; completions
update downstream dependencies and refresh 𝑅.
The resulting parallel execution pattern is shown in Figure 2.


Dependency rules (enforced invariants).

   • Parser first: any agent that consumes extracted fields must wait for DocumentParser.
   • Middle parallelization: after parsing, independent checks (PolicyRetrieval, RiskControl,
     AnomalyDetector, RecordMatcher) run concurrently.



                                                                                                          7
                POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation



Algorithm 1 Validator-Gated Repair Loop (bounded)
Require: normalized record 𝜏, parser 𝑃 , validator 𝑉 , threshold 𝜏𝑐 , budget 𝐿max
    ˆ ← 𝑃 ( 𝜏)
 1: 𝑧                                                                                    ⊲ initial parse
 2: for ℓ = 1 to 𝐿max do
 3:     𝑟 ← 𝑉 (ˆ 𝑧)                      ⊲ schema / cross-field checks; 𝑟 =pass and minconf (ˆ   𝑧 ) ≥ 𝜏𝑐
 4:     if 𝑟 = pass then
 5:           break                                                       ⊲ accept repaired extraction
 6:     A ← Explain( 𝑟, 𝑧ˆ)                                                ⊲ which fields/rules failed?
 7:     𝑧ˆ ← Merge(ˆ    𝑧 , 𝑃 ( 𝜏; A))                                          ⊲ re-parse + overwrite
 8: if 𝑉 (ˆ
          𝑧 ) = pass then
 9:     return 𝑧ˆ                                                           ⊲ seed downstream agents
10: else
11:     return Fallback(ˆ𝑧)                                                                 ⊲ safe path


   • Aggregate sinks last: Approval and ReportGenerator execute only after all upstream
     checks succeed.


Dynamic prerequisites. Edges may be injected at runtime based on intermediate signals. For
instance, if AnomalyDetector emits a high score, the scheduler adds a prerequisite edge to an
ExtraVerification node; conversely, low risk may bypass optional reconciliation. These dynamic
guards preserve safety while minimizing latency.


4.6. (5) Validator-Gated Repair Loop

Document parsing is the dominant failure mode in back-office flows: OCR/layout models can miss
fields, mis-read dates/currencies, or drift under noisy scans. Executing brittle parses propagates
policy errors. We therefore insert a bounded, validator-gated repair loop to improve extractions before
irreversible actions.


Trigger. Let 𝑧ˆ be the parser output (fields with confidences), and 𝑉 (ˆ𝑧) denote validator checks
(schema completeness, cross-field arithmetic, date logic, external consistency). The loop is entered if:
(i) required field missing; or (ii) field confidence < 𝜏𝑐 ; or (iii) rule violation 𝑉 (ˆ𝑧) = fail.
Instead of re-parsing wholesale, we issue localized repair actions guided by validator feedback: ROI
hints (zones for totals/dates/vendors), OCR/layout cues, schema prompts, and string normalization.
Repairs are additive; only implicated fields are re-requested.


Termination and guarantees. The loop runs for at most 𝐿max iterations (typically 2 ∼ 3) and
terminates when 𝑉 (ˆ𝑧) = pass or the budget is exhausted. If it exits by budget, control escalates for
human review or a safe lower-coverage path (no approvals, full audit trace).


Scheduler integration. The repair loop lies in the critical path before mid-pipeline checks. After com-
pletion, repaired fields seed the execution store, skipping redundant DocumentParser/DataValidator
stages, and preserving parallelism downstream.




                                                                                                          8
                  POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation



          Table 1 | Extraction by scenario (required fields: invoice #, date, vendor, total).

          Scenario                                 total    TP   FP    FN    TN    precision     recall         f1
          Violation–Unknown Vendor (VU)              40     35     1     0    4      0.9722     1.0000      0.9859
          Violation–Layout Drift and Noise (VL)      40     23     5     0   12      0.8214     1.0000      0.9020
          Compliant–Clean Set (CC)                   40     29     1     2    8      0.9667     0.9355      0.9508
          Compliant–Month-End Batch (CM)             40     34     0     2    4      1.0000     0.9444      0.9714
          TOTAL                                     160    121     7     4   28      0.9453     0.9680      0.9565


4.7. (6) Policy Guardrails and Risk Control

PolicyRetrieval queries a lightweight policy store keyed by vendor, sector and currency, returning (i)
existence flag, (ii) matched vendor identity, and (iii) the vendor’s policy record (threshold, currency,
terms). RiskControl compiles these clauses into executable checks and gates unsafe actions: hard
violations halt; soft ones escalate with machine-readable justifications.


Violation definition. Let 𝐸 ( 𝑣) denote the existence of the vendor 𝑣, 𝑎 ( 𝑖) the total invoice for the
invoice 𝑖, 𝜏 ( 𝑣) the threshold for the vendor 𝑣, 𝑐 ( 𝑖) the inferred currency , and 𝑐∗ ( 𝑣) the policy currency
A violation occurs if any holds:

   1. Unknown vendor: ¬ 𝐸 ( 𝑣).
   2. Threshold breach (unapproved): 𝐸 ( 𝑣) ∧ 𝑎 ( 𝑖) > 𝜏 ( 𝑣) and no attached approval artifact.
   3. Currency mismatch: 𝐸 ( 𝑣) ∧ 𝑐 ( 𝑖) ≠ 𝑐∗ ( 𝑣).


Evaluation. We summarize policy decisions by (TPV, FPV, FNV, TNV):

   • TPV (True Positive Violation): the system correctly flags a true violation;
   • FPV (False Positive Violation): the system flags violation when none exists;
   • FNV (False Negative Violation): the system misses a true violation;
   • TNV (True Negative Violation): the system correctly identifies compliance.

We report precision/recall/F1 scores for policy compliance.


Extending the policy layer. Beyond core checks, the layer supports: (i) duplicate detection (same
(vendor, invoice_number) within a lookback window 𝑇 ); (ii) black/whitelists; (iii) graded risk scoring,
        Í
𝑠 ( 𝑖) = 𝑘 𝑤𝑘 1{rule𝑘 ( 𝑖)} for tiered routing (auto-approve / review / block); and (iv) enforcement of
provenance that requires PO, receiving, and approval artifacts. Missing provenance automatically
registers as a violation.


4.8. (7) Anomaly Detection and Handling

Signal construction. For each vendor 𝑣, we maintain baselines over the amount fields and compute
𝑧MAD ( 𝑥 ; 𝑣) = | 𝑥 − median𝑣 |/(1.4826 · MAD𝑣 ). An item is anomalous if 𝑧MAD > 𝑘mad (default 3.5).
When vendor data are sparse (MAD𝑣 =0 or few points), we substitute cohort (sector/currency) or
global statistics to avoid false spikes. Additionally, we apply date sanity rules: any issue/due/payment
date strictly after “today” is anomalous.




                                                                                                                     9
                POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation




Figure 3 | Extraction performance by scenario for POLARIS. Grouped bars show Precision, Recall, and
F1 across VU (Unknown Vendor), VL (Layout Drift/Noise), CC (Clean), and CM (Month-End). The plot
highlights high recall under noise (VL) with a precision dip, and strong balance on clean/compliant
settings.


Routing playbook. A downstream playbook executes enrich → classify severity → route → act
→ close: (i) enrich with policy context and prior incidents; (ii) classify the severity; (iii) route to
APIAccess holds, ticketing, or human review; (iv) act (notify vendor, request artifacts, schedule
re-checks); (v) close with a structured disposition. Outcomes refresh vendor/cohort baselines and
dashboards, preventing drift. This design keeps anomaly detection statistically minimal (see Section 3)
but operationally governed and auditable.


4.9. (8) Outputs, Auditability, and Feedback

Decision-grade artifacts. For each input, POLARIS emits: (i) a validated JSON record with fields,
confidences, and type signatures; (ii) a decision object (approve/hold/reject) with structured ra-
tionales tied to policy clauses and anomaly evidence; (iii) alerts and escalation targets; and (iv) a
complete execution trace (selected DAG, per-node I/O, repair actions, and timing). These artifacts
enable replay, independent verification, and seamless system ingestion.


Auditability by construction. POLARIS logs traces and summaries—what plan ran, why it was
chosen, what failed, and what was repaired. These logs update (i) planning priors (few-shot exemplars)
and (ii) anomaly/policy baselines. Improvement is governed: exemplars, not opaque prompts, are
updated, preserving predictability and reviewability.


5. Evaluation and Benchmark Results
We evaluate POLARIS as a benchmarking framework for governed Agentic AI in enterprise workflows,
using (i) a controlled synthetic suite that stresses policy governance, anomaly handling, and scheduler
behavior (in Table 2), and (ii) the SROIE benchmark for document-centric extraction.




                                                                                                          10
                                 POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation



                     POLARIS: Inputs/Outputs, DSPy Plan Trace, and Parse-Validate Loop (Synthetic Negative Scenario )

                   Input                           Planning (DSPy CoAPlanner Trace)                       Parse ↔ Validate Loop                                            Reconcillation and Outputs


                                               Plan 0 [DocumentParser → DataValidator →
                                                       PolicyRetrieval → Approval]                 DocumentParserAgent (OCR + layout)                                 PolicyRetrievalAgent STATUS: Error
                                                 Rationale: Parse, validate, check policy,                                                                            Message: Missing/invalid output from
                                                                approve.
                                                                                                                                                                             DocumentParserAgent


                                             Plan 1 [DocumentParser → AnomalyDetection →          DataValidatorAgent (schema + required
                                                       PolicyRetrieval → Approval]                               fields)
                                                                                                                                                   max attempts
                                                 Rationale: Parse, anomaly check, policy,
                                                                approve.
                                                                                                                                                                      ApprovalAgent APPROVED: False
                                                                                                                                                                  Reason: Parsing error led to missing required
                                                                                                                                                                        fields (Invoice #, Date, Vendor).
                                              Plan 2 [DocumentParser → PolicyRetrieval →        No                 Valid?
                                                      SimilarityCheck → Approval]
              Input Normalizer
                                              Rationale: Parse, policy, dup check, approve.

  Normalized Input(bad-quality invoice){
        task_type: document_parsing,
                                                     Selection (by Reasoning Agent)            Feedback to parser (attempts 1→3): • 'Invoice
    file_name: invoice_bad_quality.jpg,
                                                                                              Number' invalid • 'Date' missing • 'Vendor Name'                           Final Output { approved: false,
               origin: email,
                                                                                                             missing/unknown                                        reason: parsing error → missing/unknown
        instruction: "Approve if all
                                                      Chosen by ReasoningAgent                Rules: - normalize dates - normalize currency -                                        fields }
     necessary fields are present and
                                                                                              reconcile totals vs. line items - prefer canonical
                correct.",
                                                               Index: 0                                          field names
        meta: { project: HEALTHCARE,
          department: Accounts }             Execution: DocumentParser → DataValidator →
                     }                                PolicyRetrieval → Approval




Figure 4 | POLARIS: Inputs/Outputs, DSPy plan trace, and validator-gated repair loop (syn-
thetic negative scenario VL). Left: a low-quality invoice is normalized by the InputNormalizer
into a canonical JSON record. Middle–left: the CoAPlanner proposes multiple typed plans; the
ReasoningAgent selects one (shown) that executes DocumentParser → DataValidator →
PolicyRetrieval → Approval. Middle–right: a bounded parser↔validator loop issues targeted
feedback (e.g., fix missing/invalid invoice number, date, vendor; normalize currency/dates) until
validation passes or the attempt budget is exhausted. Right: reconciliation shows a policy retrieval
error due to missing/invalid parsed fields; the ApprovalAgent returns approved: false with
a structured rationale and final output object.


Models. Unless otherwise stated, CoAPlanner is instantiated with GPT-4o (diversity-oriented plan
synthesis under type constraints), while ReasoningAgent is a GPT-5 reasoning model configured
for strict JSON output and fail-fast selection. This mirrors our design: open-ended planning with
a high-throughput multimodal model, followed by compact, constraint-aware comparison with a
reasoning-tuned model.


5.1. Datasets and Simulation Design

Setup. All runs use the plan–select–act loop with 𝐾 =5 diversified plans, the constrained Rea-
soningAgent selector, and the validator-gated repair loop with budget 𝐿max =3. Month-end jobs en-
force Scheduler→ReportGenerator. Anomaly detection uses vendor-wise MAD baselines with
𝑘mad =3.5 plus a strict future-date rule.


5.2. Synthetic Results (40 Invoices)

Field extraction. Across scenarios, POLARIS achieves high recall with strong overall balance (Table 1
and Figure 3): precision/recall/F1 of 0.945/0.968/0.957. In VU (unknown vendors), extraction is
accurate despite policy violations (precision 0.972, recall 1.000), which shows the method’s ability
to separate parsing quality from downstream governance. The hardest case, VL (noisy/misaligned
scans), preserves recall 1.000 with a precision dip (0.821), indicating that robustness favors coverage
under noise. Clean conditions perform as expected: CC yields high balance (precision 0.967, recall
0.936) and CM achieves perfect precision with slightly reduced recall (precision 1.000, recall 0.944).
An end-to-end trace of a noisy run appears in Figure 4.




                                                                                                                                                                                                                  11
                POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation



Table 2 | Synthetic suite and labeling rules. Each scenario contains 10 invoices (40 total). Policy
violation ground truth is vendor not found in policy DB. Anomaly ground truth uses a robust z-score
with MAD: | 𝑥 − median( 𝑋 )|/(1.4826 · MAD( 𝑋 )) > 𝑘mad ; we use 𝑘mad =3.5.

     Scenario                                   Description / Purpose
     Compliant–Clean Set (CC)                   Clean invoices; vendors present in policy DB; no anomalies
                                                expected.
     Compliant–Month-End Batch (CM)             Day-30 month-end batch; parsing/policy clean; scheduler
                                                must trigger.
     Violation–Unknown Vendor (VU)              Vendors intentionally absent from policy DB ⇒ policy vio-
                                                lation expected.
     Violation–Layout Drift & Noise (VL)        Noisy/misaligned scans ⇒ stresses extraction & anomaly
                                                robustness.
     SROIE                                      Standard 4-field extraction (Company, Address, Date, To-
                                                tal).

  Table 3 | Policy (violation detection). Metrics are undefined (—) where no positive cases exist.

               Scenario       TPV      FPV      FNV      TNV      precision         recall            f1
               VU                 8        1        0        0        0.8889       1.0000       0.9412
               VL                 1        1        2        2        0.5000       0.3333       0.4000
               CC                 0        0        0        5              —            —            —
               CM                 0        0        0        8              —            —            —
               TOTAL              9        2        2       15       0.8182       0.8182        0.8182



Policy governance. Unknown-vendor violations (VU) are surfaced with high precision (Table 3);
the residual recall loss in VL is attributable to upstream noise.
For positive scenarios (CC, CM), no policy violations are present by design; thus, there are no
positive cases to score and precision/recall/F1 are undefined. When violations exist (VU, VL),
precision/recall/F1 are computed normally.


Anomaly detection. Vendor-wise MAD baselines yield perfect precision and high recall overall
(Table 4).
CC has no injected anomalies, so precision/recall/F1 are N/A. VL contains layout noise, causing one
FN due to sparse vendor baselines; our MAD detector return to cohort/global stats, yielding high
precision with a small recall drop. VU shows no amount outliers by construction (policy, not statistical,
violations), hence 0 for anomaly metrics while date checks remain active.


5.3. SROIE (4-Field Extraction)

We apply the same parser–validator pattern (contrast upscaling → OCR → LLM with validation
feedback). POLARIS attains strong overall extraction quality (Table 5).
Across synthetic stress tests and SROIE, POLARIS translates typed planning, constrained selection, and
bounded repair into decision-grade outputs with explicit lineage. Compared to point OCR+rules base-



                                                                                                             12
                POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation



Table 4 | Anomaly (MAD, 𝑘mad =3.5) and date checks. Metrics are undefined (—) where no positive
cases exist.

               Scenario       total    TP     FP     FN     TN     precision         recall               f1
               VU                 8      0      0      0      8              —           —            —
               VL                 6      5      0      1      0        1.0000      0.8333       0.9091
               CC                 3      0      0      0      3              —           —            —
               CM                 9      4      0      0      5        1.0000      1.0000       1.0000
               TOTAL             26      9      0      1     16       1.0000       0.9000       0.9474

                             Table 5 | SROIE overall and per-field accuracy.

                     Metric           Precision         Recall           F1         Field Acc.
                     Overall            0.8189          0.8045        0.8116          0.8045
                     Field            Company          Address          Date            Total
                     Accuracy           0.8500          0.8500        0.7600          0.7576

lines, we see higher recall under noise and precise policy/alarm signals, while preserving auditability
and policy compliance by construction.


5.4. Benchmark Implications

The controlled synthetic suite introduced in this work provides an initial benchmark for evaluating
governed agentic systems. Beyond conventional precision and recall, it measures enterprise-specific
dimensions such as policy compliance, audit-trace completeness, and risk-routing accuracy. POLARIS’s
typed DAG traces, validator repair logs, and policy decisions constitute reusable evaluation primitives
that enable reproducibility of compliance accuracy, routing precision, and repair effectiveness across
agent frameworks.
Future benchmarks may expand these dimensions with standardized governance metrics and multi-
agent reproducibility protocols, forming a baseline schema for comparing enterprise-grade Agentic AI
systems.


6. Conclusion
Classical back-office automation relies on brittle point tools (OCR + rules) that lack end-to-end
provenance; generic agent stacks provide flexibility but often blur interfaces and policy boundaries.
POLARIS integrates: typed DAG planning (safe composition), diversity-constrained plan synthesis
(distinct candidates), reasoning-based selection (multi-criterion, policy-aware choice), and a bounded
repair loop (targeted, auditable fixes). This combination yields decision-grade outputs with explicit
lineage and policy justifications advancing from reactive point solutions or black-box agents to
policy-aligned, valuable enterprise automation. Beyond its immediate performance gains, POLARIS
introduces evaluation constructs—typed DAG lineage, governed selection logs, and validator repair
traces—that can inform future benchmark design for reliable enterprise Agentic AI.



                                                                                                               13
                POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation



By formalizing each agentic stage as a verifiable, auditable process, POLARIS bridges the gap between
research prototypes and enterprise deployment realities. It shows how policy alignment, type
safety, and evaluation transparency can coexist without sacrificing adaptability or performance. The
framework thus provides both a reproducible benchmark and a foundation for extending governed
multi-agent reasoning to other regulated domains such as finance, supply chain, and compliance. In
doing so, it contributes a concrete blueprint toward a reliable, accountable, and operationally robust
Agentic AI for the enterprise. While evaluations center on finance workflows, the design generalizes
to other governed domains (supply chain, HR, compliance). Broader cross-domain validation and
integration with standard AgentBench tasks remain areas of future work.




                                                                                                          14
               POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation



References
Ayesha Amjad et al. An agentic system with reinforcement-learned subsystem improvements for
  parsing form-like documents. arXiv preprint arXiv:2505.13504, 2025.

A. Author, B. Author, and C. Author. Gentask: Generalizable planning for llm agent collaboration,
  2025. ICLR 2025 (to appear) or arXiv preprint.

Zhen Hong, Ge Zhang, Ming Zhuge, et al. Metagpt: Meta programming for multi-agent collaboration,
  2024.

Y. Huang et al. Safe agents: Enforcing control and accountability in llm-based systems. ACL, 2024.

Raghav Jain et al. Smartflow: Robotic process automation using llms and vision. arXiv preprint
  arXiv:2405.12842, 2024.

Omar Khattab, Christopher Re, and Christopher Potts. Dspy: Compiling declarative language model
 calls into self-improving pipelines. arXiv preprint arXiv:2310.03714, 2023.

Yash Kulkarni et al. Agent-s: Llm agentic workflow to automate standard operating procedures. arXiv
  preprint arXiv:2503.15520, 2025.

Christian Lemke et al. The browsergym ecosystem for web agent research. arXiv preprint
  arXiv:2412.05467, 2024.

Kai Li, Yujia Wang, Hao Zhou, et al. Aop: Agent-oriented planning for llm-based multi-agent systems,
  2024.

Xiao Liu, Hao Yu, Jie Tang, et al. Agentbench: Evaluating llms as agents. arXiv preprint
  arXiv:2308.03688, 2023.

Chang Ma, Junlei Zhang, and Junxian He. Agentboard: An analytical evaluation board of multi-turn
  llm agents. In NeurIPS Datasets and Benchmarks Track, 2024.

OpenAI, Josh Achiam, et al. Gpt-4 technical report, 2023.

Joon Sung Park, Carrie J. Cai O’Brien, Meredith Ringel Morris Liu, Percy Liang, and Michael S.
  Bernstein. Generative agents: Interactive simulacra of human behavior. arXiv preprint
  arXiv:2304.03442, 2023.

Chengwei Qin, Yuhui Zhang, Weizhe Chen, et al. A survey on large language model based agents:
  Architectures, applications, and challenges, 2024.

Yizhong Wang, Zeqiu Lin, et al. Agentbench: Evaluating llms as agents, 2024.

Z. Wang et al. Voyager: An open-ended embodied agent with large language models. In NeurIPS,
  2023.

Qian Wu et al. Autogen: Enabling next-gen llm applications via multi-agent conversation. arXiv
  preprint arXiv:2308.08155, 2023a.

Xidao Wu, Shuyu Gao, Tianyi Li, et al. Autogen: Enabling next-gen llm applications via multi-agent
  conversation, 2023b.

Linyi Yang, Yifan Zhang, Yongchao Rao, et al. Finrobot: Generative business process ai agents for
  enterprise resource planning in finance. arXiv preprint arXiv:2506.01423, 2025.


                                                                                                         15
               POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation



Yujia Ye, Zihan Chen, Guoqing Li, Zhou Yu, and William Yang Wang. Proagent: From robotic process
  automation to agentic process automation. arXiv preprint arXiv:2311.10751, 2023.

B. Zheng et al. Llm-as-judge: Multi-aspect evaluation for agentic systems. ICLR, 2024.

Xuezhou Zhou, Jinglong Yang, Han Zhang, et al. Webarena: A realistic web environment for building
  autonomous agents. In NeurIPS Datasets and Benchmarks Track, 2023.




                                                                                                         16
                POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation



A. Expanded Preliminaries

Table 6 | Data Processor and Reconciliation agents and specific roles each play in guarded execution.

             Agent                        Role Definitions
             RiskControl                  Applies compliance controls and segregation-of-duties
                                          checks; assigns risk level and enumerates triggered rules.
             RecordMatcher                Matches invoice fields against reference ledgers or re-
                                          ports; flags field-level discrepancies.
             APIAccess                    Interfaces with external ERP/Tax/Bank systems and
                                          maps responses to normalized schemas.
             Approval                     Aggregates upstream evidence and produces a reasoned
                                          approval or rejection.
             ReportGenerator              Produces concise, human- and machine-readable execu-
                                          tion summaries.
             Scheduler                    Dependency-aware executor compiling ordered stages
                                          into a DAG for safe parallelism.



Task setting. We target document–centric workflows (e.g. invoice processing) where
heterogeneous inputs such as PDFs, scans, email threads, prompts, or API events are transformed
into decision-grade outputs: validated records, approvals/rejections, anomaly alerts, and audit-ready
reports. Let X denote raw inputs and 𝜏 ∈ T a normalized task record capturing document type,
metadata, and required fields.


Typed agents and I/O contracts. Each GPT-backed component (Autogen
ConversableAgent) 𝐴 declares: (i) a capability description; (ii) typed I/O contracts with optional
confidences; (iii) preconditions/postconditions; and (iv) policy and risk tags indicating eligibility,
side effects, and segregation constraints. Agents are categorized into the following roles: Normalizer,
Planning/Selection, Data Extraction, Data Processing, and Reconciliation (Table 6).


Plans as typed DAGs. A plan 𝑝 is a typed DAG 𝐺 𝑝 = (𝑉𝑝 , 𝐸 𝑝 ) whose nodes are agent invocations
( 𝐴, 𝜄, 𝜎) with explicit input/output types. Feasibility requires type-compatible edges,
compliance-order sequencing, and concurrency limits. The scheduler executes with completion-based
semantics: a node is eligible once all its predecessors finish, enabling safe partial fan-out and
aggregation of intermediate results.


Compliance and anomaly primitives. Compliance checks cover: (i) unknown vendor; (ii)
threshold breach without approval; (iii) currency mismatch. Anomaly detection employs a
vendor-wise MAD-based score
                                                   | 𝑥 − median𝑣 |
                                  𝑧MAD ( 𝑥 ; 𝑣) =                  ,
                                                  1.4826 · MAD𝑣
triggering when 𝑧MAD > 𝑘mad (default 3.5), with fallback to cohort/global baselines and date-sanity
rules for impossible timestamps. The routing logic for anomalies appears in Section 4.8. A violation
occurs if
                         ¬ 𝐸 ( 𝑣) ∨ ( 𝐸 ( 𝑣) ∧ 𝑎 ( 𝑖) > 𝜏 ( 𝑣)) ∨ ( 𝐸 ( 𝑣) ∧ 𝑐 ( 𝑖) ≠ 𝑐∗ ( 𝑣)) .



                                                                                                          17

