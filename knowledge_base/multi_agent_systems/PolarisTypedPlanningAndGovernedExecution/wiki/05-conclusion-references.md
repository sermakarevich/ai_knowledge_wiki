> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References and Expanded Preliminaries
**In one sentence:** This chunk lists POLARIS references and expands preliminaries with document-centric task setting, typed agent I/O contracts, typed-DAG plans, and compliance/anomaly formulas.
## Key points
- Document-centric workflows transform heterogeneous inputs (PDFs, scans, email threads, prompts, API events) into validated records, approvals/rejections, anomaly alerts, and audit-ready reports, with raw inputs X and normalized task record τ ∈ T.
- Each GPT-backed component (Autogen ConversableAgent) A declares capability description, typed I/O contracts with optional confidences, preconditions/postconditions, and policy/risk tags for eligibility, side effects, and segregation constraints.
- Agent roles are Normalizer, Planning/Selection, Data Extraction, Data Processing, and Reconciliation, with Table 6 defining Data Processor and Reconciliation roles (RiskControl, RecordMatcher, APIAccess, Approval, ReportGenerator, Scheduler).
- A plan p is a typed DAG G_p = (V_p, E_p) of agent invocations (A, ι, σ) requiring type-compatible edges, compliance-order sequencing, and concurrency limits, executed with completion-based semantics enabling safe partial fan-out and aggregation.
- Compliance checks cover unknown vendor, threshold breach without approval, and currency mismatch, with violation defined as ¬ E(v) ∨ (E(v) ∧ a(i) > τ(v)) ∨ (E(v) ∧ c(i) ≠ c*(v)).
- Anomaly detection uses vendor-wise MAD-based score zMAD(x;v) = |x − median_v| / (1.4826 · MAD_v), triggering when zMAD > k_mad (default 3.5), with fallback to cohort/global baselines and date-sanity rules for impossible timestamps.
- Scheduler is a dependency-aware executor compiling ordered stages into a DAG for safe parallelism, where a node is eligible once all predecessors finish.
---
## References (excerpt)
**Covers:** pp. 15–16 reference list

| Citation in chunk | Detail as stated |
|---|---|
| A. Author, B. Author, and C. Author | Gentask: Generalizable planning for llm agent collaboration, 2025. ICLR 2025 (to appear) or arXiv preprint. |
| Zhen Hong, Ge Zhang, Ming Zhuge, et al. | Metagpt: Meta programming for multi-agent collaboration, 2024. |
| Y. Huang et al. | Safe agents: Enforcing control and accountability in llm-based systems. ACL, 2024. |
| Raghav Jain et al. | Smartflow: Robotic process automation using llms and vision. arXiv preprint arXiv:2405.12842, 2024. |
| Omar Khattab, Christopher Re, and Christopher Potts | Dspy: Compiling declarative language model calls into self-improving pipelines. arXiv preprint arXiv:2310.03714, 2023. |
| Yash Kulkarni et al. | Agent-s: Llm agentic workflow to automate standard operating procedures. arXiv preprint arXiv:2503.15520, 2025. |
| Christian Lemke et al. | The browsergym ecosystem for web agent research. arXiv preprint arXiv:2412.05467, 2024. |
| Kai Li, Yujia Wang, Hao Zhou, et al. | Aop: Agent-oriented planning for llm-based multi-agent systems, 2024. |
| Xiao Liu, Hao Yu, Jie Tang, et al. | Agentbench: Evaluating llms as agents. arXiv preprint arXiv:2308.03688, 2023. |
| Chang Ma, Junlei Zhang, and Junxian He | Agentboard: An analytical evaluation board of multi-turn llm agents. In NeurIPS Datasets and Benchmarks Track, 2024. |
| OpenAI, Josh Achiam, et al. | Gpt-4 technical report, 2023. |
| Joon Sung Park et al. | Generative agents: Interactive simulacra of human behavior. arXiv preprint arXiv:2304.03442, 2023. |
| Chengwei Qin et al. | A survey on large language model based agents: Architectures, applications, and challenges, 2024. |
| Z. Wang et al. | Voyager: An open-ended embodied agent with large language models. In NeurIPS, 2023. |
| Qian Wu et al. / Xidao Wu et al. | Autogen: Enabling next-gen llm applications via multi-agent conversation. arXiv preprint arXiv:2308.08155, 2023a / 2023b. |
| Linyi Yang et al. | Finrobot: Generative business process ai agents for enterprise resource planning in finance. arXiv preprint arXiv:2506.01423, 2025. |
| Yujia Ye et al. | Proagent: From robotic process automation to agentic process automation. arXiv preprint arXiv:2311.10751, 2023. |
| B. Zheng et al. | Llm-as-judge: Multi-aspect evaluation for agentic systems. ICLR, 2024. |
| Xuezhou Zhou et al. | Webarena: A realistic web environment for building autonomous agents. In NeurIPS Datasets and Benchmarks Track, 2023. |

## A. Expanded Preliminaries
**Covers:** p. 17, Appendix A incl. Table 6

### Table 6 — Data Processor and Reconciliation agents and specific roles

| Agent | Role Definitions |
|---|---|
| RiskControl | Applies compliance controls and segregation-of-duties checks; assigns risk level and enumerates triggered rules. |
| RecordMatcher | Matches invoice fields against reference ledgers or reports; flags field-level discrepancies. |
| APIAccess | Interfaces with external ERP/Tax/Bank systems and maps responses to normalized schemas. |
| Approval | Aggregates upstream evidence and produces a reasoned approval or rejection. |
| ReportGenerator | Produces concise, human- and machine-readable execution summaries. |
| Scheduler | Dependency-aware executor compiling ordered stages into a DAG for safe parallelism. |

### Task setting
> "We target document–centric workflows (e.g. invoice processing) where heterogeneous inputs such as PDFs, scans, email threads, prompts, or API events are transformed into decision-grade outputs: validated records, approvals/rejections, anomaly alerts, and audit-ready reports. Let X denote raw inputs and 𝜏 ∈ T a normalized task record capturing document type, metadata, and required fields."

### Typed agents and I/O contracts
> "Each GPT-backed component (Autogen ConversableAgent) 𝐴 declares: (i) a capability description; (ii) typed I/O contracts with optional confidences; (iii) preconditions/postconditions; and (iv) policy and risk tags indicating eligibility, side effects, and segregation constraints."

Roles: Normalizer, Planning/Selection, Data Extraction, Data Processing, and Reconciliation (Table 6).

### Plans as typed DAGs
> "A plan 𝑝 is a typed DAG 𝐺 𝑝 = (𝑉𝑝 , 𝐸 𝑝 ) whose nodes are agent invocations ( 𝐴, 𝜄, 𝜎) with explicit input/output types."

Feasibility requires type-compatible edges, compliance-order sequencing, and concurrency limits. Scheduler executes with completion-based semantics: a node is eligible once all its predecessors finish, enabling safe partial fan-out and aggregation of intermediate results.

### Compliance and anomaly primitives
Compliance checks: (i) unknown vendor; (ii) threshold breach without approval; (iii) currency mismatch.

Anomaly score:
> "𝑧MAD ( 𝑥 ; 𝑣) = | 𝑥 − median𝑣 | / (1.4826 · MAD𝑣)"

Triggering when `𝑧MAD > 𝑘mad (default 3.5)`, with fallback to cohort/global baselines and date-sanity rules for impossible timestamps. Routing logic for anomalies appears in Section 4.8.

Violation condition:
> "¬ 𝐸 ( 𝑣) ∨ ( 𝐸 ( 𝑣) ∧ 𝑎 ( 𝑖) > 𝜏 ( 𝑣)) ∨ ( 𝐸 ( 𝑣) ∧ 𝑐 ( 𝑖) ≠ 𝑐∗ ( 𝑣))"

**Covers:** References pp. 15–16; Appendix A Expanded Preliminaries p. 17 (Table 6, task setting, typed agents/I-O contracts, typed-DAG plans, compliance/anomaly primitives)
