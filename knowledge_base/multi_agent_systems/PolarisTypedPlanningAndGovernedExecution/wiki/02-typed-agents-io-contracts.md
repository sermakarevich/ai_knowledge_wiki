[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Typed Agents and I/O Contracts (POLARIS)
**In one sentence:** POLARIS builds back-office workflows as type-checked DAGs over a library of typed, policy-tagged agents — normalized inputs, diversified candidate plans, and rubric-scored selection — with compliance ordering and anomaly primitives enforced before execution.
## Key points
- POLARIS maintains a library A = {A1, ..., An} of GPT-backed components, each declaring a capability description, typed I/O schemas, pre/postconditions, and policy/risk tags (eligibility, side effects, segregation-of-duties).
- Agents are grouped as Normalizer (InputNormalizer); Planning & Selection (CoAPlanner, ReasoningAgent); Data Extractors (DocumentParser, DataValidator); Data Processors (RecordMatcher, PolicyRetrieval, AnomalyDetection, RiskControl, APIAccess, Scheduler); and Reconciliation (Approval, ReportGenerator).
- A plan p is a DAG G_p = (V_p, E_p) of agent invocations whose edges are type-checked against declared I/O contracts; feasibility requires input compatibility, compliance ordering (e.g., parse→validate→risk/approval), and adherence toConcurrency limits.
- Execution uses completion-based semantics — nodes become eligible when all parents finish — allowing safe fan-out and aggregation of partial evidence.
- Compliance checks detect unknown vendors, threshold breaches, and currency mismatches; anomalies use vendor-wise zMAD = |x − median_v| / (1.4826 · MAD_v), flagged if zMAD > k_mad (default 3.5), with cohort/global fallback and date-sanity validation.
- CoAPlanner proposes K typed, feasible, pairwise-diverse DAG hypotheses Π(τ) = {p1, ..., pK}, enforcing diversity during generation (distinct ordered "core chain"/dependency structure) and maximizing Σ s_θ(p; τ) subject to p ∈ F(τ) and p_i ≁ p_j.
- ReasoningAgent selects p̂ = arg max U(p; τ) with U = w1·compliance + w2·sequencing + w3·parsimony + w4·prior, discarding hard-constraint violators and emitting {chosen_index, reason} without altering types or adding actions.
---
## Agent library and taxonomy
**Covers:** Section 3 (Typed agents and I/O contracts)

POLARIS maintains a library `A = {A1, ..., An}` of GPT-backed components, each specifying:

| Attribute | Content |
|---|---|
| Capability description | What the agent does |
| Typed I/O schemas | Declared input/output types for edge checking |
| Pre/postconditions | Invocation requirements and guarantees |
| Policy / risk tags | Eligibility, side effects, segregation-of-duties |

Grouping given in the chunk:

| Group | Agents |
|---|---|
| Normalizer | InputNormalizer |
| Planning & Selection | CoAPlanner, ReasoningAgent |
| Data Extractors | DocumentParser, DataValidator |
| Data Processors | RecordMatcher, PolicyRetrieval, AnomalyDetection, RiskControl, APIAccess, Scheduler |
| Reconciliation | Approval, ReportGenerator |

> "Agents are grouped as: Normalizer (InputNormalizer); Planning & Selection (CoAPlanner, ReasoningAgent); Data Extractors (DocumentParser, DataValidator); Data Processors (RecordMatcher, PolicyRetrieval, AnomalyDetection, RiskControl, APIAccess, Scheduler); and Reconciliation (Approval, ReportGenerator)."

Agent role definitions and Table 6 are in Appendix A (cited, not reproduced in chunk).

## Plans as typed DAGs
**Covers:** Section 3 (Plans as typed DAGs)

A plan `p` is a directed acyclic graph `G_p = (V_p, E_p)` of agent invocations whose edges are type-checked against declared I/O contracts.

Feasibility requires:

1. (i) input compatibility,
2. (ii) compliance ordering (e.g., parse→validate→risk/approval),
3. (iii) adherence to concurrency limits.

> "Execution follows completion-based semantics—nodes become eligible when all parents finish—allowing safe fan-out and aggregation of partial evidence."

## Compliance and anomaly primitives
**Covers:** Sections 3, 4.7–4.8 (as cited in chunk)

Policy checks detect:

- unknown vendors,
- threshold breaches,
- currency mismatches.

Anomaly score (robust vendor-wise):

```text
zMAD(x; v) = |x − median_v| / (1.4826 · MAD_v)
flagged if zMAD > k_mad (default 3.5)
```

With cohort/global fallback and date-sanity validation. Additional details in Sections 4.7–4.8 (cited, not reproduced in chunk).

## Orchestration overview (Figure 1) and plan–select–act loop
**Covers:** Section 4, 4.1 POLARIS Overview; Figure 1

POLARIS operationalizes "a plan–select–act loop over typed agents" that modularizes "normalization, plan synthesis, reasoning-driven selection, guarded execution, and continuous feedback—each stage auditable and policy-aligned."

Figure 1 flow as described in chunk:

1. Raw inputs (prompts/triggers/PDFs) normalized by InputNormalizerAgent.
2. CoAPlannerAgent proposes multiple structured execution plans.
3. Reasoning Agent scores them and selects a single plan.
4. Chosen plan executes as a DAG: DocumentParserAgent and DataValidatorAgent run with a bounded repair loop (orange) to improve extractions, then only required Data Processor Agents are invoked (e.g., RecordMatching, PolicyRetrieval, AnomalyDetection, RiskControl, APIAccess).
5. Reconciliation Agents (Approval, ReportGenerator) produce decision-grade outputs: Structured Report, Approval/Decision Action, Inference/Alert Result.
6. Dashed lines indicate data/control flow across stages; DSPy few-shot learning supplies planning priors.

## Normalization — InputNormalizerAgent
**Covers:** Section 4.2 (1) Normalization

Purpose: "converts heterogeneous input formats from the enterprise into a canonical JSON record, enabling type verification and policy tagging for reproducible downstream execution."

Mapping: raw inputs `x ∈ X` (files, free text, events) to canonical task record `τ = f_norm(x)` consumed by downstream agents; handles schedules, prompts, PDFs, emails, API events; categorizes and normalizes them.

Implementation: an Autogen ConversableAgent prompted with a strict JSON schema, returning a single JSON object with fields:

| Field | Meaning / example |
|---|---|
| task_type | coarse task category (e.g., document_parsing, user_command, event_triggered) |
| input_format | acquisition mode (e.g., file, text, file+instruction, event) |
| file_name | original filename if present, otherwise empty |
| file_type | MIME/extension (e.g., pdf, png, eml, csv) or none |
| timestamp | ISO-8601 time associated with x (ingest or document time) |
| origin | source identifier (e.g., email, upload, chat) |
| instruction | user/system instruction if supplied |
| meta | auxiliary key–value pairs (e.g., locale, BU, region, channel) |

Enforcement: (i) schema-guided prompting, (ii) model invocation via `generate_reply`, (iii) deterministic JSON extraction — the last JSON object in the response is regex-parsed. On failure to recover valid JSON, returns a structured error payload with the raw model response, "enabling safe fallback or escalation without side effects."

## Candidate plan synthesis — CoAPlanner
**Covers:** Section 4.3 (2) Candidate Plan Synthesis

Goal: given normalized task record `τ`, propose `K` typed, feasible, pairwise distinct workflow hypotheses:

```text
Π(τ) = {p1, ..., pK}, p_k ∈ P
```

where each `p_k` is a DAG of agent invocations whose edges respect declared I/O types and policy tags. Synthesis is "diversification under type constraints guided by model priors."

Core reasoning steps (three, sequential, before generating DAGs):

- Interpret Task Intent: derive required outcome from parsed `task_type` of `τ`;
- Select Required Agents: identify task-specific agents relevant to execution;
- Sequence Agent Calls: order agents by dependencies and conditional triggers.

Typed, constraint-guided generation: planner viewed as conditional generator `G_θ(p | τ, E)` on typed DAGs, where `E` is a small exemplar bank. Each draw `p ∼ G_θ` must satisfy feasibility (type-compatible edges; intrinsic orderings such as parse→validate→risk/approval) and minimality (no superfluous stages). Feasibility enforced at generation by emitting node signatures and checking edge composition against I/O contracts; minimality encouraged via a brevity prior.

Diversity as first-class constraint: "Rather than sample duplicates and prune, we **enforce diversity during generation.**" With `∼` an equivalence relation identifying DAGs with the same ordered "core chain" and dependency structure, the planner returns `Π(τ)` such that `p_i ≁ p_j` for all `i ≠ j`. Practically, candidates must differ in agent set, edge structure, or stage ordering while maintaining type soundness.

Optimization (Eq. 1):

```text
max_{Π(τ)} Σ_{p ∈ Π(τ)} s_θ(p; τ) s.t. p ∈ F(τ) ∀p, p_i ≁ p_j ∀i≠j
```

where `s_θ` is the planner's internal plausibility score and `F(τ)` the feasible set.

Domain priors via DSPy few-shot planning: `E` (few-shot memory) instantiated using DSPy (Declarative Self-improving Python), which "compiles LLM prompts into structured, trainable programs." DSPy encodes reusable, optimizable/updateable planning modules; for CoAPlanner, `E` includes compact labeled scenarios (positive/negative, anomaly exemplars, approval thresholds) describing ideal agent chains and rationales, compiled into a reusable planning program conditioning `G_θ`. CoAPlanner biases sampling toward successful chain patterns (e.g., parse→validate→risk/approve) while exploring alternative edge structures. The Reasoner later evaluates these DSPy-guided candidates so "only type- and policy-sound DAGs advance."

Policy-aware invariants (hard-coded, restrict `F(τ)` to type- and policy-sound plans):

- invoices with vendors must retrieve policy context before irreversible actions;
- "month-end" workflows must stage scheduling before report emission;
- approval sinks must trail validation and risk control.

## Reasoning-based selection — ReasoningAgent
**Covers:** Section 4.4 (3) Reasoning-Based Selection

Objective: given diversified set `Π(τ) = {p1, ..., pK}`, choose a single plan (Eq. 2–4):

```text
p̂ = arg max_{p ∈ Π(τ)} U(p; τ)
U(p; τ) = w1·compliance(p) + w2·sequencing(p) + w3·parsimony(p) + w4·prior(p)
```

Rubric terms:

| Term | What it scores |
|---|---|
| compliance | verifies admissible agents and contract/policy eligibility |
| sequencing | ordering quality, favoring safe sequences (parse→validate→risk/approval), penalizing unsafe permutations |
| parsimony | prefers minimal non-redundant step sets |
| prior | planner-assigned self-consistency score |

Weights `(w1, w2, w3)` are fixed in this work (w4 not stated as fixed in chunk).

Selector as constrained reasoner: a lightweight reasoning LLM that (a) evaluates rubric terms against the typed plan specification and (b) emits a structured decision — plan index and short justification. Inputs: normalized record, candidates `K`, rubric; output JSON object containing `chosen_index` and `reason`. "Plans that fail any hard constraint (policy or type) are discarded before scoring."

> "Reasoning-tuned LLMs improve constraint awareness, calibrated comparison, and structured output control. They maintain policy/order invariants, apply rubric ties rationally, and emit strict JSON enabling fail-fast rejection and auditable decisions. Importantly, the selector evaluates only among pre-validated candidates without altering types or adding actions."

## Guarded execution entry and dependency-aware scheduler (Figure 2)
**Covers:** Sections 4.5 (4) Guarded Execution (opening) and Figure 2

Given selected plan `p̂`, "execution proceeds as a dependency graph with completion-based semantics. The scheduler converts CoAPlanner's ordered stages into a typed DAG and runs ready nodes in parallel while honoring dependencies (Figure 2)."

Figure 2 as described: scheduler converts the planner's ordered list of agents into a DAG enabling safe parallelism — DocumentParser runs first; middle-stage checks (Policy Check, Risk Check, Anomaly Check) run concurrently ("Parallel"); sinks (Approval, then Report) wait for all upstream checks.

**Covers:** Chunk 02-typed-agents-and-i-o-contracts-polaris.md, pp. 3–6 (Sections 3, 4–4.5 opening; Figures 1–2; Eq. 1–4; zMAD default k_mad 3.5).
