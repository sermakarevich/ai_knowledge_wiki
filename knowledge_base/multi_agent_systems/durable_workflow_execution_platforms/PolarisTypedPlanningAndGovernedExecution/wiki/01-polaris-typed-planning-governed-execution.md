> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# POLARIS: Typed Planning and Governed Execution
**In one sentence:** POLARIS treats enterprise back-office automation as typed plan synthesis and validated execution over LLM agents — a Chain-of-Action planner proposes structurally diverse type-checked DAGs, a rubric-guided selector picks one compliant plan, and validator-gated execution with compiled policy guardrails produces auditable decision objects while reaching 0.81 micro-F1 on SROIE and 0.95–1.00 anomaly-routing precision on a synthetic suite.
## Key points
- POLARIS stands for Policy-Aware LLM Agentic Reasoning for Integrated Systems, a modular orchestration framework that casts automation as typed plan synthesis plus validated execution over LLM agents.
- The plan–select–act loop is: (1) a Chain-of-Action planner proposes a small set of structurally diverse, type-checked DAGs; (2) a lightweight rubric-guided reasoning selector chooses a single compliant plan on compliance, safe sequencing, and parsimony; (3) execution is guarded by validator-gated checks, a bounded/targeted parser–validator repair loop, and compiled policy guardrails.
- Compiled policy guardrails (e.g., thresholds, currency rules, segregation-of-duties) block, route, or annotate actions prior to external side effects, and validator checks gate side effects before they occur.
- Output is decision-grade artifacts (validated records, approvals, audit reports) plus a full execution trace / auditable decision object suited to regulated environments, with reduced human intervention.
- Empirically reported in this chunk: micro-F1 of 0.81 on the SROIE dataset and 0.95–1.00 precision for anomaly routing on a controlled synthetic suite with preserved audit trails.
- Enterprise requirement framing: actions must be auditable, operationally predictable, policy-aligned, governed before any side effects, and reliably evaluable against reproducible metrics; generic stacks fail via untyped I/O in free-form messages, best-of-N prompting without structural-diversity guarantees, missing compiled policy checks, and no reuse of past experience.
- Claimed differentiation versus prior multi-agent DAG systems: (i) type-sound composition with first-class diversity constraints at generation, not just prompt sampling; (ii) policy-aware rubric selector emitting auditable JSON decisions; (iii) validator-gated repair loop targeting only failing fields before external side effects, bounding latency and cost.
---
## Abstract and problem framing
**Covers:** Title + Abstract + §1 Introduction + §2 Related Work + §3 Preliminaries (opening: task setting and X / τ notation start)

POLARIS targets document-centric finance / back-office tasks (e.g., accounts payable, contract checks, invoice processing) where heterogeneous inputs — PDFs, emails, prompts, or API events — must yield decision-grade artifacts such as validated records, approvals, or audit reports.

| Stage | Mechanism (per chunk) |
|-------|------------------------|
| Plan | Chain-of-Action planner proposes a small set of structurally diverse, type-checked DAGs |
| Select | Lightweight reasoning selector chooses one plan via rubric over compliance, safe sequencing, parsimony; emits auditable JSON decision |
| Act | Validator checks gate side effects; targeted parser–validator repair loop fixes only failing fields; compiled policy guardrails block/route/annotate before external effects |

Exact numbers stated in this chunk:

- SROIE micro-F1: 0.81
- Controlled synthetic suite anomaly-routing precision: 0.95–1.00 with preserved audit trails

Verbatim framing from the chunk:

> "Enterprise back-office workflows require agentic systems that are auditable, policy-aligned, and operationally predictable, capabilities that generic multi-agent setups often fail to deliver."

> "treats automation as typed plan synthesis and validated execution over LLM agents"

> "actions must be auditable, operationally predictable, policy-aligned, and governed before any side effects occur, and reliably evaluable against reproducible metrics."

## Introduction — why typed, governed planning
The chunk argues untyped tool calls, best-of-N prompting, and open-ended retries yield brittle pipelines with unclear provenance and no predictable SLA guarantees. Required recasting:

> "meeting enterprise guarantees requires re-casting orchestration as typed, governed planning and execution where plans are type-checked and structurally diverse; selection is rubric-based and policy-aware; and execution is guarded by validators and compiled policy checks that gate side effects."

Failure modes of common stacks listed in the chunk:

- (a) pass untyped input/output in free-form messages
- (b) treat plan generation as best-of-N prompting without structural diversity guarantees
- (c) lack compiled policy checks that gate side effects
- (d) don't use past experience to guide future decisions

Paper organization stated in chunk: §2 reviews prior advances in agentic process automation, benchmarking, and programmatic prompting; §3 introduces enterprise task setting, notation, and agent taxonomy; §4 formalizes POLARIS (typed plan synthesis, rubric-based reasoning, dependency-aware execution); §§4.6–4.7 describe validator-gated repair loop, policy guardrails, and risk control; §5 evaluations; §6 conclusion.

## Related work as summarized in chunk
- General orchestration / domain systems: ProAgent reframes RPA as Agentic Process Automation (LLM-synthesized executable workflows, sub-agents for data-dependent branches); SmartFlow adds vision + LLM planning for changing enterprise UIs; FinRobot maps intents to ERP tasks via rule-constrained planning, Chain-of-Actions execution, human-in-the-loop; Agent-S formalizes SOP execution with state-decision planner, action executor, shared execution memory; RL-guided multi-agent parser handles layout drift in invoices/POs; Generative Agents contribute memory/retrieval/reflection patterns.
- Benchmarks/evaluation: AgentBench and AgentBoard (structured multi-environment, fine-grained metrics); BrowserGym and WebArena (reproducible web environments for planning/tool use/long-horizon reasoning); Safe Agents and LLM-as-Judge (accountability, transparent traces). Chunk states its focus — typed planning, policy-aware selection, validator-gated repair producing auditable traces — is not emphasized in UI/web benchmarks.
- Programmatic prompting/planning priors: DSPy compiles declarative LLM pipelines into self-improving modules with structured priors for optimizable, type-constrained synthesis; AutoGen shows scalable multi-agent conversations but lacks type contracts or compiled guardrails; Voyager shows exemplar-guided exploration and continual learning. POLARIS claim: unifies typed planning, policy compliance, and bounded repair as a governance layer for auditability and reliability.

## Preliminaries — task setting start (partial in chunk)
The chunk begins §3 with: document-centric enterprise workflows (e.g., invoice processing) where heterogeneous inputs must yield decision-grade artifacts. Notation introduced at the cutoff:

- X denotes raw inputs
- τ ∈ T is the normalized task record summarizing metadata and required fields

The chunk truncates mid-sentence after this notation; agent taxonomy and remaining formalism are not in this chunk.

**Covers:** POLARIS title/authors/abstract + §1 Introduction + §2 Related Work + §3 Preliminaries opening (X and τ ∈ T definition; truncates thereafter)
