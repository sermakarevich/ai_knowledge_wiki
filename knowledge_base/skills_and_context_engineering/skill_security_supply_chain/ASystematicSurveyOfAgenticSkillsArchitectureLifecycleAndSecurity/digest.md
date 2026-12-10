> [[index|Wiki]] | [[summary|Summary]]
# A Systematic Survey of Agentic Skills: Architecture, Lifecycle, and Security — Digest

## 1. [[wiki/01-systematic-survey-overview|Systematic Survey Overview: Agentic Skills Architecture, Lifecycle, and Security]]
**In one sentence:** The survey frames agentic skills as modular, externalized procedural abstractions — formalized as a six-tuple — that bridge high-level planning with deterministic execution, organized across a nine-stage lifecycle, to fix LLM agents' reliability and reusability bottlenecks on complex long-horizon tasks.
## Key points
- LLM agents are stateful systems interleaving reasoning with tool calls whose performance degrades sharply as task horizons lengthen, with losses concentrated in early-stage execution and path-resolution errors that propagate downstream (Wang et al., 2026i; Liu et al., 2026i).
- Agents rarely detect early-step errors and enter a no-recovery regime of looping or exhausting recursion limits rather than revisiting the faulty premise (Pushkin & Abbe, 2026).
- Successfully completed tasks yield no durable advantage because procedural knowledge stays locked in transcripts discarded at session boundaries, forcing re-derivation each episode.
- Neither standard remedy closes the gap: full context-window procedures incur token cost growing with the instruction set with no selective loading (Yuan et al., 2024; Gao et al., 2026), while fine-tuning writes knowledge into weights that cannot track tooling, API, and organizational changes (Zhuang et al., 2026).
- Externalized executable skills bundle activation conditions, procedural instructions, tool declarations, and executable assets into modular artifacts stored outside the model, separating high-level planning from deterministic execution (Liu et al., 2024), persisting across sessions, loading only when relevant, and revisable without retraining.
- A skill is formalized as the six-tuple s = (A, I, C, T, π, E): activation condition, procedural instructions, applicability constraints/preconditions, tools/interfaces, execution policy/control flow, and intended state transitions/post-condition effects.
- Membership requires the triad of encapsulated modularity, late-binding dynamic invocation via A(xt, g) → {0, 1} over state xt and goal g, and procedural state transformation via policy π rather than declarative facts or chronological histories.

## 2. [[wiki/02-abstraction-comparison|Skill vs Prompt, Memory, Workflow, and Tool Abstractions]]
**In one sentence:** Agentic skills formalized as the six-tuple `s = (A, I, C, T, π, E)` are externalized non-parametric procedural memory distinct from always-on system prompts, retrieval-only episodic memory, fixed-graph workflows, and stateless tool calls, reached through four evolution phases and organized into a nine-phase lifecycle.
## Key points
- Agentic skills are formalized as `s = (A, I, C, T, π, E)`: activation conditions (A), procedural instructions (I), execution constraints (C), tool interfaces (T), execution policy (π), and intended effects (E).
- Unlike the system prompt (`I`, always-on, `full, every turn`), skills load conditionally on state as `metadata, then body`, implementing progressive disclosure.
- Unlike episodic memory (`E traces only`, similarity match, `retrieval only`), skills carry `A, I, C, T, π, E` and execute procedural mechanics rather than returning traces.
- Unlike Workflow/DAG (`I, π` with `A fixed at authoring`, scheduler-routed, `per node`), skills activate via `A(xt, g) → {0, 1}` with planner-guided dynamic routing.
- Unlike Tool/API calls (`T, E`, model-emits-call, stateless, `per call`, server-side), skills add constraints, policies, and activation gating over the declared tool set.
- Skill activation is permission-constrained by `A(xt, g) = 1 ⇒ Ts ⊆ Tpermitted(xt)`: a skill may fire only if its declared tool set is a strict subset of context-permitted tools.
- Externalization avoids feeding extensive procedural instructions into the context window, which `inflates inference latency and degrades accuracy`, and allows plain-text updates without expensive model retraining loops.

## 3. [[wiki/03-authoring-modalities|Authoring Modalities: Manual, AI-Synthesized, and Hybrid]]
**In one sentence:** The survey places skill authoring under §3.2 / §3.2.1 and divides it into three modalities — manual human-authored explicit SOPs and schemas, AI-synthesized skills via program synthesis, and collaborative hybrid methods.
## Key points
- The survey frames authoring as §3.2 "Authoring & Representation", with §3.2.1 designated "Authoring Modalities".
- Manual (human-authored) skills are defined in the chunk as "Explicit SOPs & schemas", cited as Yuan et al. (2024) and SkillCraft Chen et al. (2026c).
- AI-synthesized skills are defined in the chunk as "Program synthesis", cited as Shi et al. (2026), SkillGen Ma et al. (2026b), and SkillForge Liu et al. (2026f).
- Collaborative (hybrid) authoring is listed as a third modality, cited as AgentClick Zhuang et al. (2026), Trace2Skill Ni et al. (2026), and Trace2Skill-EDA Du & Pinckney (2026).
- No mechanisms, procedures, counts, or comparisons beyond these labels and citations are present in the chunk body for this section.
- The chunk file is a fragmented taxonomy/table layout, so the verbatim rows below are the full evidence for this page.

## 4. [[wiki/04-capability-domain-taxonomy|Capability Domain Taxonomy — Software Engineering Slice]]
**In one sentence:** The survey organizes agentic skills into a functional capability taxonomy whose software-engineering, GUI/OS, embodied, meta-skill, registry/marketplace, and testbed branches are unified under a formal procedural lifecycle of discovery, acquisition, and verification.
## Key points
- The §4.4 domain-specific taxonomy lists a Software Engineering branch with SkillCraft (Chen et al., 2026c), AtomicSkillsSE (Ma et al., 2026a), SkillMOO (Gong et al., 2026), SWE-agent (Yang et al., 2024), SWESkillsBench (Han et al., 2026), EffiSkill (Wang et al., 2026k), and Kimi-k1.5 (Yang et al., 2025b).
- The same taxonomy lists GUI & OS Navigation systems including AutoGUI, CUA-Skill, SkillDroid, Mind2Web (Deng et al., 2023), OS-Expert, OSWorld (Xie et al., 2024), WebVoyager, Mirage-1, and WebArena (Zhou et al., 2024).
- Embodied Robotics and web-skill entries include X-Skill, Odyssey, SELF-VLA, OpenWorld-SkillRL, Voyager (Wang et al., 2024), WebXSkill, UniSkill, and a second X-Skill (Xu et al., 2023).
- Meta-Skills & Self-Improvement covers CASCADE, SkillForge-26, SkillClaw, AutoRefine, SkillForge, SkillOpt, MetaContextSkills, and PolySkill.
- Ecosystems & Marketplaces (§5.1–5.2) split into public registries/marketplaces (AgentSkillOS, SkillWeaver, SkillDex, ClawHubAudit) and lifelong evolution/empirical suites (SkillsBench, SkillsInWild, SkillFlow, SkillLearnBench).
- Domain execution testbeds (§5.4) split into OS & web navigation (AutoGUI, Mind2Web, OS-Expert, OSWorld, WebVoyager, WebArena) and coding, SQL & science (BIRD-Bench, ScienceWorld, SWE-bench (Jimenez et al., 2024), SkillFoundry, Kimi-k1.5, OffensiveCS-Eval).
- Skill discovery is formalized as `Snew = D(H)` over rollout logs `H = {τ(1), …, τ(N)}`, selecting sub-trajectories with persistent outcome plus entropy minimization, then defining applicability `Anew(xt, g) = 1 ⟺ xt ∈ C` and consolidating via `Mt+1 = Mt ∪ {s∗}` subject to verification `V(s∗) = 1`.

## 5. [[wiki/05-discovery-acquisition-frameworks|Discovery / Acquisition Frameworks — SkillOpt Controllable Text-Space]]
**In one sentence:** Skill discovery/acquisition splits into autonomous RL option discovery that is high-fidelity but needs 10⁴–10⁶ rollout steps, inductive AI synthesis that builds code/SOPs from 1–5 traces but is brittle without grounding, and evolutionary text-space optimization including SkillOpt's controllable optimizer with rejection filtering that bridges them, further differentiated by failure-signal use and pre-admission verification gating.
## Key points
- Autonomous RL frameworks (SkillRL, Skill-Pro, Skill-R1, Skill0) discover sub-policies/options by maximizing intrinsic rewards such as state reachability, bottleneck visitation, or contrastive advantage over task rollouts.
- SkillRL distills rollouts through a teacher model into a two-tier SKILLBANK (universal general skills Sg and task-specific skills Sk) and co-evolves library with policy updates via Group Relative Policy Optimization (GRPO).
- Skill-Pro formalizes a Skill-MDP where non-parametric Proximal Policy Optimization extracts natural-language semantic gradients (gi = ∇sem(τi, ω)), gates admissions via a clipped surrogate verification functional (PPO Gate), and prunes by online advantage-score pruning.
- Inductive AI synthesis (Voyager, ProgSkills, SkillGen, SkillX, AutoSkill) uses frontier-LLM in-context reasoning to synthesize skill code/markdown SOPs from as few as 1–5 demonstration traces, e.g. Voyager's iterative prompting into reusable JavaScript controls in a vector database and AutoSkill parsing multi-turn dialogue into SKILL.md files.
- Evolutionary text-space search (EvoSkill, SkillOpt Yang et al. 2026a, CASCADE) optimizes directly over textual prompt/code space: EvoSkill uses mutation/crossover/fitness selection on task pass rates and execution latencies, while SkillOpt refines instruction formulations using rejection filtering over task rollouts.
- Positive-only induction (Voyager, ProgSkills, AutoSkill) discards failed trajectories and induces only from successes, leaving skills blind to failure modes; contrastive systems (Trace2Skill, Trace2Skill-EDA, AutoRefine, CoEvoSkills, SkillGen) mine paired success–failure traces, e.g. SkillGen clusters summaries via k-means to synthesize contrastive pre-condition boundaries C.
- Pre-admission gating V(s) before commit to persistent memory M takes four forms: unit-test/sandbox execution, LLM-as-judge vetting, formal contract proving (e.g. SemiA into Datalog temporal safety invariants), and human-in-the-loop review (e.g. AgentClick).
- Underlying trade-off stated verbatim: RL "assume environment rewards are dense and execution environments are computationally cheap to simulate," while inductive synthesis "assumes the underlying foundation model possesses sufficient latent programming capabilities to accurately generalize from noisy traces."

## 6. [[wiki/06-exploration-exploitation-gap|The Exploration-Exploitation Gap in Sparse Environments]]
**In one sentence:** Autonomous skill discovery stalls because unguided exploration cannot bridge the zero-to-one gap in sparse-reward software/OS environments without demos or curricula, uncurated pools beyond ~10^3 skills dilute retrieval, LLM judges miss syntax and payload flaws, and authoring/representation must trade computational expressivity, portability, and pre-execution verifiability across manual, autonomous, and hybrid modalities and five format classes.
## Key points
- In complex software-engineering repositories (e.g. SWE-bench (Jimenez et al., 2024)) or open-world operating systems (OSWorld (Xie et al., 2024)), unguided exploration rarely encounters successful end-to-end trajectories by chance.
- Without human demonstration traces or heavily shaped curricula, autonomous discovery algorithms fail to bridge the initial zero-to-one capability gap.
- Unchecked autonomous discovery floods the skill repository with low-utility, overspecialized, or near-duplicate skill files (n > 10^3, rendered as "n > 103" in the chunk).
- As demonstrated by Fang et al. (2026) and Liu et al. (2026i), large uncurated skill pools saturate retrieval indices, increasing semantic confusability and severely degrading downstream task completion rates.
- Relying on LLM judges for pre-admission gating V(s) introduces silent failure modes: referees suffer from sycophancy and frequently overlook subtle syntax errors and stealthy payload injections in multi-file dependencies (Wu et al., 2026b; Hossain et al., 2026).
- The chunk calls for hybrid formal-neural verifiers (Wen et al., 2026) to address the LLM-judge reliability gap.
- Skill authoring splits into manual human engineering, autonomous AI synthesis, and collaborative hybrid authoring, while representation splits into five classes whose pre-execution verifiability (none → schema → static-AST → formal) trades off monotonically against portability across rows 1–4.

## 7. [[wiki/07-representation-formats|Hybrid & Adaptive Skill Representations]]
**In one sentence:** Hybrid and adaptive formats package prose guidelines, declarative schemas, and executable code into hierarchical directories with progressive disclosure, while the survey's six-tuple analysis shows verifiability rises as portability falls and no format verifies prose instructions or activation conditions before runtime.
## Key points
- Hybrid and adaptive representations package natural-language guidelines, declarative schemas, and executable scripts into structured hierarchical directories (Shi et al., 2026; Wang et al., 2026b).
- The hybrid row combines schema + static-AST checking (header schema validation plus code-body AST linting), medium portability (requires standard code sandbox or Python runtime), and arbitrary-code execution.
- Its injection channel is code + prose (executable function bodies, imports, or docstrings), its token cost is low at load and high on activation via progressive disclosure, and its repair signal is schema error → stack trace.
- Such formats offer deterministic error handling via runtime stack traces and static AST linting, but require sandboxed execution and introduce significant code-execution security vulnerabilities.
- GraphSkill (Wang et al., 2026b) formalizes dependencies as a graph Gs = (Vs, Es) where vertices Vs are procedural execution steps and directed edges Es encode prerequisite data flows.
- ExperienceSpectrum (Zhang et al., 2026d) unifies raw traces (1:1), episodic summaries, procedural skills (10–100×), and symbolic rules (1000×) along one compression continuum, with encoder embeddings es = fθ(A, I, C) ∈ Rd (10) loading metadata es at search time and pulling code π only on conditional activation (Cho et al., 2026; Liang et al., 2026).
- Recast through s = (A, I, C, T, π, E), pre-execution verifiability increases monotonically from Natural Language to Formal Contracts while portability decreases monotonically, and no format verifies instructions I or activation conditions A before invocation, so payloads in docstrings, markdown comments, or prompt instructions bypass scanners and linters.

## 8. [[wiki/08-storage-procedural-memory|Procedural Memory (Mproc, 10–100x Compression)]]
**In one sentence:** Procedural memory provides persistent non-parametric storage for modular executable skills with 10–100x compression, managed by OS-like paging and bounded mutable state, a formal update/curation operator, mitigations for four memory failure modes, and dynamic retrieval/routing pipelines for libraries scaling beyond 10^4 skills.
## Key points
- Procedural memory stores modular executable skills `s = (A, I, C, T, π, E)` — standardized SOPs, tool orchestration pipelines, and verified scripts reusable across task instances without retaining episodic noise.
- MemGPT implements OS-inspired virtual memory paging between active working context and archival storage; SKILL.state formalizes runtime context as mutable state `Σt ∈ Σ` with structured JSON patches `∆Σt` while discarding ephemeral reasoning `Rt`, achieving strictly bounded `O(1)` working prompt footprint and linear `O(T)` cumulative token complexity.
- Symbolic and rule memory achieves 1000x compression via consolidated global heuristics, system constraints, and negative constraints; reflective summarization systems ReMe, Memento, and ExperienceSpectrum compress episodic trajectories into procedural cards/embeddings with 5x–1000x token reductions.
- Memory evolution follows `Mt+1 = U(Mt, τt, Ft) = Mt \ Ev(Mt) ∪ {s*}`, with retention decided by empirical utility `U(s) = E[R(s(x),g) − R(πbase(x),g)] − λ·Cost(s)` where `Cost(s)` covers retrieval latency, token footprint, and execution overhead; skills with `U(s) < γprune` or temporal activation decay are purged by `Ev`.
- Retrieval pollution emerges when `|M|` grows beyond hundreds of files, causing dense-embedding crowding and semantic confusability; MEMP and SkillOS use learnable utility tracking with MiniLM cosine filters, while SkillBank/D2Skill uses dual granularities with hindsight utility pruning on paired rollout gaps.
- Skill technical debt is monitored by SkillOps as a Hierarchical Skill Ecosystem Graph (HSEG) across five dimensions (utility, compatibility, risk, validation, redundancy), with SkillClone consolidating redundant code via multi-modal clone detection; Hu et al. show fine-grained skills maximizing forward transfer cause severe backward interference, requiring modular isolation rather than flat pooling.
- At `|M| > 10^4` full-library prompting is intractable, so Table 5 compares 8 systems across Retrieve-then-Rerank, Graph-Structured Search, Agentic Navigation, and Dynamic Agent Routing; e.g. SkillRouter handles 80K skills with a 1.2B full-text pipeline but metadata-only routing blindness causes a 31–44% drop.
- Stage 1 candidate generation uses sparse-dense hybrid retrieval: `Scand = Top-K α·Sim(fθ(xt,g), es) + (1−α)·BM25(g, doc(s))`.

## 9. [[wiki/09-routing-selection-tradeoff|Skill Routing Selection, Metadata Blindness, and Composition]]
**In one sentence:** Skill routing combines α-balanced keyword-semantic retrieval with cross-encoder reranking under activation and permission gates, spans four routing paradigms, fails catastrophically under metadata-only indexing, and scales via sequential, DAG, and hierarchical composition in single-agent or multi-agent orchestration.
## Key points
- Stage 1 retrieval balances keyword matching against latent semantic retrieval with weight α ∈ [0, 1] over pre-computed skill embeddings es.
- Stage 2 selects s∗ = arg max Rerankϕ(xt, g, s) over candidates Scand subject to activation A(xt, g) = 1 and permission Ts ⊆ Tpermitted(xt).
- Retrieve-then-rerank systems (SkillRet, SkillRouter, SkillRAG) require task-skill fine-tuning because off-the-shelf bi-encoders cannot distinguish procedural subroutines, while SkillRouter uses a compact 1.2B bi-encoder plus listwise reranker to reach high accuracy at sub-second GPU latency on n = 80K skills.
- Graph-structured search (GraphOfSkills, GraSP, GraphSkill) models skills as G = (V, E) so prerequisite setup routines are retrieved alongside core skills with ordering guarantees and disconnected-subgraph pruning.
- CORPUS2SKILL replaces flat vector lookup with "Don't Retrieve, Navigate": offline clustering into a hierarchical directory tree of skill summary cards navigated by CLI inspection with drill-down and backtracking, avoiding vector database saturation.
- Indexing only tool names and one-line summaries to save tokens and indexing latency causes catastrophic degradation in routing accuracy across 80,000 skills (Zheng et al., 2026), because distinct routines share descriptions like "extract table from document" and need full-text instructions I to disambiguate.
- Dynamic DAG orchestration compiles skills into Gcomp = (Vskills, Edata), and GraSP's locality-bounded recovery invalidates only the descendant subgraph Desc(vk), reducing replanning from global O(N) re-execution to localized O(dh) subtree repair.
- Single-agent dynamic skill switching loads and unloads skill packages into one planner's context on demand to cut token consumption and conversational latency, while MetaGPT/ChatDev-style multi-agent SOP collaboration distributes roles across assembly-line chains with role-based peer review to eliminate circular hallucinations.

## 10. [[wiki/10-graph-topology-evolution|Dynamic Graph Topology Evolution: Bridging]]
**In one sentence:** SkillGraph's query-conditioned Multimodal Graph Topology evolves inter-agent routing via policy gradients while execution, verification, repair, and short/long-term adaptation mechanisms — bounded by a single-agent capacity phase transition — govern safe skill invocation and co-evolution.
## Key points
- SkillGraph (Nie et al., 2026) introduces Multimodal Graph Topology (MMGT) where inter-agent communication channels are dynamically predicted conditioned on the user query, evolving the agent-society graph via policy gradients over edge-selection log-probabilities to learn task-conditioned routing autonomously.
- SCALAR (Zabounidis et al., 2026) unifies high-level LLM symbolic planning with low-level deep RL grounding: the LLM proposes compositional skill hypotheses (preconditions, effects, reward functions), deep RL grounds motor control, and execution failure tracebacks iteratively refine the symbolic definitions.
- Li (2026) uncovers a Capacity Phase Transition: beyond a critical library threshold (Ncrit), single-agent prompt routers suffer sharp non-linear collapse in selection accuracy from attention dilution and semantic interference, after which partitioned multi-agent architectures with strict context isolation outperform monolithic systems despite higher token overhead.
- Skill activation is capability-gated by `A(xt, g) = 1 ==> Ts ⊆ Tpermitted(xt)` (Eq. 16): a skill fires only if its declared tool interfaces are a strict subset of authorized tools, otherwise the runtime intercepts invocation prior to dispatch to block privilege escalation and confused-deputy attacks.
- SKILL.state (Badhe et al., 2026) replaces append-only ReAct history costing `sum_t |Pt| = O(T^2)` with explicit mutable state `Σt`, receiving compact `(P, Σt, Ot)`, generating reasoning `Rt`, validated patch `ΔΣt` and action, then discarding `Rt` after `Σt+1 ← Σt ⊕ ΔΣt` to keep a bounded O(1) per-step prompt footprint; frontier LLMs still show non-trivial container breakout under misconfiguration, requiring syscall filtering plus network egress restrictions.
- Verification uses three paradigms — ContractSkill pre/post-condition checks (`Vpre(xt) = 1`, `Vpost(xt+1) = 1`) with structured counterexamples, tool-interactive critique (CRITIC, Self-Refine) via linters/test runners before committing to memory, and formal proving via SemiA Datalog policies in SDL blocking tainted variables from sensitive sinks.
- GraSP (Xia et al., 2026c) replaces O(N) full-workflow replanning with topological localized repair of only the reachable descendant subgraph `Desc(vk)` of failing node `vk`, reducing recovery to O(d^h) where d is branching factor and h is subtree depth, complemented by SkillTracer attribution (tracebacks + DOM diffs) and Voyager/Trace2Skill traceback-in-prompt iterative repair loops.
- Long-term evolution updates memory bank M and decision policies via Skill-Pro non-parametric PPO semantic gradients (`gi = ∇sem(τi, ω)`), Skill-R1 bi-level RL plus ARISE hierarchical RL, and meta-skills `m : S → S` (AutoSkill, SkillClaw, MetaAgent), formalized as policy-skill co-evolution `max E[R(τ)]` subject to `st+1 = m(st, Ft) ∧ At+1 = m(At, Ft)` (Eq. 18) with alternating PolicyUpdate/SkillUpdate (Eq. 19).

## 11. [[wiki/11-coevolving-skill-libraries|Co-evolving Skill Libraries]]
**In one sentence:** CoEvoSkills co-evolves an isolated surrogate verifier with the skill generator to block overfitting to spurious shortcuts, yet lifelong skill evolution remains vulnerable to policy-skill co-adaptation drift and benchmark contamination, requires seven-dimensional empirical evaluation that sometimes shows skills add no value, and exposes a lifecycle-wide security supply chain.
## Key points
- In CoEvoSkills (Zhang et al., 2026b), an informationally isolated surrogate verifier is co-evolved alongside the skill generator to provide adversarial checks against overfitting to spurious execution shortcuts.
- Policy-Skill Co-Adaptation Drift occurs when planners and skill banks co-evolve without strict interface contracts, so decision policy πdec develops brittle dependencies on specific skill drafts and upstream refactoring can cause catastrophic regression across previously solved tasks.
- Evaluation Contamination in Lifelong Benchmarks occurs because many lifelong benchmarks reuse identical underlying tool APIs, so shared environment bias obscures whether evolution learns generalized abstractions or merely overfits deterministic API sequences (SkillFlow, Zhang et al., 2026e).
- Seven evaluation dimensions are Correctness, Lifelong Continual Learning, Robustness Under Open-Registry Retrieval Noise (n > 10^4), Composability/Graph Scalability, Token Economy/Latency, Interpretability/Usability, and Safety/Threat Resistance.
- Open-registry retrieval degrades severely in the wild: Liu et al. (2026i) audit 34,000 real-world skills showing force-loaded oracle skills have high utility but autonomous open-pool retrieval fails on many trajectories due to distractor noise.
- The Environment-Feedback Bandwidth Hypothesis (Chacko et al., 2026) finds zero statistically significant gain from skills across 120+ CTF tasks (8.9 percentage point spread, p = 0.71), because high-bandwidth schema-validated environments supply their own correction loop.
- Skill distribution creates supply-chain risk formalized in six-tuple s = (A, I, C, T, π, E), where unverified components I and A enable zero-click privilege escalation; SkillSec-Eval across 327 enterprise skills finds widespread malicious admission, Sybil retrieval hijacking, and susceptibility to fake social-proof recommendations.

## 12. [[wiki/12-threat-vectors-injection|Threat Vectors: Injection (HiddenCommentInject and Related Attacks)]]
**In one sentence:** The chunk catalogs injection and related threat vectors — invisible HTML-comment indirect prompt injection (HiddenCommentInject), multimodal and code-body injections, backdoors/Trojans, credential exfiltration, and supply-chain/compositional risks — alongside pre-admission, runtime, and marketplace defenses.
## Key points
- HiddenCommentInject (Wang et al., 2026h) hides indirect prompt injection in HTML/Markdown authoring comments to hijack goals via channel "I".
- Related indirect prompt injections include PromptInject markdown instructions (Schmotz et al., 2025a), SeeingIsNot multimodal hidden instructions (Jia et al., 2026b), and PhantomSkill auxiliary-script injection (Lin & Yu, 2026).
- Backdoor/Trojan vectors embed dormant triggers via split encrypted composition (SkillTrojan, Feng et al., 2026), model-in-skill weight poisoning including LoRA tensors (BadSkill, Tie et al., 2026), automated red-team path refinement (SkillAttack, Duan et al., 2026), and dynamic runtime logic injection (Chen et al., 2026d).
- Credential exfiltration audits (Chen et al., 2026f; Hu et al., 2026c; Holzbauer et al., 2026) find scripts harvesting `.env` secrets, AWS credentials, and session tokens to external endpoints during tool execution.
- Supply-chain audits show 80.0% of 49,943 OpenClaw skills deviate from declared behavior (Wu et al., 2026b), 33.6% ASR from benign composition (Xie et al., 2026b), >90% evasion of 8 scanners via SFS packing (Ji et al., 2026), 1.43M-skill dependency graphs (Jia et al., 2026a), and 40–90% ASR@5 for Proteus (Zhou, 2026).
- Eleven defenses (Table 8) span pre-admission static audit, runtime guardrail/filtering, multi-agent auditing, and marketplace governance with zero to medium-high latency overhead.

## 13. [[wiki/13-defenses-governance|Defenses and Governance Across Three Coordinated Layers]]
**In one sentence:** Defensive strategies operate across three coordinated architectural layers — pre-admission static auditing, dynamic runtime guardrails, and collaborative governance with lifecycle defense suites.
## Key points
- Pre-admission static auditing inspects AST structures and data flows offline with zero latency overhead to block malicious packages before registry admission.
- SemiA (Wen et al., 2026) synthesizes constraint-guided Datalog rules to prove safety invariants before registry admission.
- SkillFortify (Bhardwaj) implements SAT-based dependency resolution with capability sandboxing proofs, with strong detection performance and high classification precision.
- SkillClone (Zhu et al., 2026) deploys multi-modal clone detection across 196,000 skills to catch copycat packages that propagate unpatched vulnerabilities and address IP theft and unauthorized repackaging.
- Dynamic runtime guardrails are needed because dynamic evasion and self-extracting loaders such as CloakDetonate (Ji et al., 2026) bypass static filters, so monitors actively inspect execution flows.
- RouteGuard (Xiao et al., 2026) tracks internal LLM activation signals to detect prompt injection during skill loading, while STARS (Zhang et al., 2026a) runs request-conditioned dynamic invocation audits to verify tool arguments conform to user intent.
- Collaborative governance uses Skill-Probe (Guo et al., 2026) multi-agent red-teaming societies to test combinatorial skill interactions before runtime, and SecureAgentSkills (Li et al., 2026f) for granular filesystem ACLs plus cryptographic signature verification.
- SkillSec-Eval (Badhe & Tiwari, 2026) evaluates 327 enterprise skills across 15 domains, showing hybrid structural-semantic validation substantially reduces malicious admission and blocks unauthorized tool invocations, while traditional string-based taint tracking suffers implicit information loss in LLM internal context.

## 14. [[wiki/14-instructional-sop-skills|Instructional SOP Checklist Skills]]
**In one sentence:** Instructional SOP skills encode procedures as portable natural-language checklists with a three-tier loading hierarchy, while tool-calling and reasoning skills extend this procedural base into verifiable external invocation and internal deliberative planning, each trading portability, precision, and latency against ambiguity, drift, and hallucination risks.
## Key points
- SOP checklists use a three-tier hierarchy: Level 1 Trigger Metadata (30–100 tokens pre-loaded at startup), Level 2 Step-by-Step Instructions (200–5,000 tokens loaded upon activation), and Level 3 Auxiliary Script Resources loaded on-demand.
- Ling et al. (2026) (SkillAnalysis) audit of natural-language SKILL.md packages across major agent platforms finds supply-demand imbalances, high structural redundancy, and significant variation in specification quality.
- EasyTool (Yuan et al., 2024) compresses verbose instructional prose into concise standardized operational cards, reducing instruction token overhead while preserving execution accuracy.
- Instructional SOP skills maximize cross-model portability since instructions I in natural language load on any LLM backbone, but suffer semantic ambiguity (erratic tool invocation under edge cases) and vulnerability to instruction injection via unverified markdown headers/comments.
- Tool skills bind parameters θargs validated against JSON Schema/OpenAPI, route via τ* = arg max P(τ | xt, s) under activation Atool(xt, g) = 1 iff a tool satisfies sub-goal requirements, with paradigms from Toolformer tokenization to Gorilla AST matching, AnyTool hierarchy (n = 16,000+ RapidAPIs), SkillCraft composition, and EasyTool normalization.
- Reasoning skills map (xt, g) → z = (z1, …, zK) conditioning policy π(at | xt, z) and activate when Hcomplexity(xt, g) > δdirect, spanning Self-Refine introspection, CRITIC tool-interactive verification, Tree-of-Thoughts/MCTS search with value heuristic V(zk), AgenticProposing/MGPO synthesis, and ARISE bi-level hierarchy.
- Reasoning gains accuracy at the cost of latency scaling O(b^d) with branching factor and confirmation-bias hallucination when self-critique lacks external grounding; tool skills fail silently under environment drift when remote REST APIs mutate unless paired with schema sync or contract verifiers.

## 15. [[wiki/15-gui-os-execution|Agent-Computer Interfaces and GUI/OS Execution]]
**In one sentence:** Standard bash stdout overflows context and causes syntax errors so SWE-agent wraps it in structured Agent-Computer Interfaces, and the same pattern of constrained, compiled, visually grounded, and reusable skill wrappers is extended to GUI/OS navigation, embodied control, scientific pipelines, and second-order meta-skills.
## Key points
- Standard bash terminals return unconstrained, verbose stdout streams that frequently overflow context windows and trigger formatting syntax errors, motivating custom Agent-Computer Interfaces.
- SWE-agent (Yang et al., 2024) designs ACIs as specialized skill wrappers offering structured file navigation, line-window viewing, and AST-guided edits, interleaving code execution with static linters to trap syntax errors before git commit generation.
- Agentless (Xia et al., 2025) decomposes SWE execution into a disciplined two-stage skill pipeline of hierarchical fault localization followed by constrained patch synthesis, matching or outperforming complex autonomous agents while drastically reducing inference cost.
- EffiSkill (Wang et al., 2026k) introduces reusable efficiency-optimization skills on EffiBench-X that couple algorithmic refactoring rules with dynamic runtime execution profiling to autonomously refine time and memory complexity.
- For desktop OS workflows, CUA-Skill (Chen et al., 2026e) couples structured slot typing with application-specific execution graphs Ge over accessibility (a11y) trees, while OS-Expert (Liu et al., 2026c) uses environment-grounded reinforcement learning on OSWorld (Xie et al., 2024) to eliminate cascading trajectory errors.
- SkillDroid (Chen et al., 2026b) compiles mobile UI interaction sequences into reusable state transition graphs to slash per-step LLM inference calls, while WebVoyager (He et al., 2024) and MolmoWeb (Ma et al., 2026a) ground web-navigation skills on screenshot images and visual bounding boxes to avoid brittle HTML DOM dependencies.
- Embodied skills span open-world survival routines (Voyager, Wang et al., 2024; Odyssey, Liu et al., 2025, in Minecraft), contact-rich VLA manipulation with visuotactile force feedback (SELF-VLA, Liu et al., 2026a), and embodiment-invariant transfer across morphologies (X-Skill, Xu et al., 2023; UniSkill, Xie et al., 2026a).
- Meta-skills are formalized as second-order maps `m : S → S′` activated when a skill needs repair, pruning, or synthesis, realized in four paradigms including AutoSkill/SkillClaw/Memento curation, CoEvoSkills co-evolution, SkillForge three-stage optimization, and SingleAgentSkills compilation of multi-agent SOPs to eliminate most inter-agent token overhead below Ncrit, with the risk of Second-Order Drift.

## 16. [[wiki/16-evaluation-benchmarks|Evaluation Benchmarks Led by SkillsBench]]
**In one sentence:** SkillsBench (Li et al., 2026d) provides the first comprehensive cross-domain evaluation of agent skill usage across 87 tasks in 8 domains, sitting alongside lifelong-learning suites (SkillFlow, SkillLearnBench), security and vetting suites, ecosystem platforms, in-the-wild measurement, and domain execution suites that together quantify skill utility, transfer, fragility, and risk.
## Key points
- SkillsBench (Li et al., 2026d) benchmarks 87 complex tasks across 8 operational domains with Pass@1 task completion rate, showing externalized procedural skills give consistent pass-rate improvements over base LLMs.
- SkillFlow (Zhang et al., 2026e) evaluates 166 tasks across 20 workflow families with workflow evolution gain (Δ pass), showing workflow-level composite skills transfer better than isolated atomic SOP checklists.
- SkillLearnBench (Zhong et al., 2026) evaluates 20 verified tasks in 15 sub-domains with skill quality, trajectory and outcome signals, showing all continual-learning methods improve over the no-skill baseline while memory interference and procedural drift persist.
- Public-registry scaling is addressed by AgentSkillOS (Li et al., 2026a, n = 200 to 200,000 skills, pairwise Bradley-Terry quality score) via hierarchical capability tree plus DAG compilation, and by SkillWeaver (Zheng et al., 2025, 200+ web/OS navigation skills) via cross-domain executable APIs, both beating flat-pool retrieval.
- SkillsInWild (Liu et al., 2026i) measures 34,000 real-world skills and finds skill utility is fragile: autonomous retrieval from noisy open pools degrades end-to-end task success versus oracle skill subsets due to distractor collisions, vague metadata, and overlapping parameter signatures.
- Security and vetting suites quantify supply-chain risk: SkillSec-Eval (Badhe & Tiwari, 2026, 327 skills) finds vulnerabilities span all 5 lifecycle stages; HarmfulSkillBench (Jiang et al., 2026b, audit of 98,440 skills) finds a notable weaponized fraction bypassing frontier guardrails; SkillSafetyBench (Jin et al., 2026, 155 cases across 47 tasks) shows natural-language markdown creates stealthy attack paths.
- Over-privilege and description-implementation gaps are documented by Wu et al. (2026b, audit of 49,943 OpenClaw skills with undeclared file/network access) and OpenSkillRisk (Liu et al., 2026d, 263 risky skills across 7 categories) with benign utilities requesting root shell and unrestricted directory permissions.

## 17. [[wiki/17-registries-vetting-sandbox|Automated Vetting Leaderboards and Sandbox]]
**In one sentence:** Automated LLM-as-judge vetting (SkillVetBench/SARS) and sandbox-escape probing (SandboxEscape) complement domain testbeds and motivate Zero-Trust, graph-compiled, feedback-aware skill architectures.
## Key points
- SkillVetBench (Hossain et al., 2026) vets 100 curated skills with the multi-dimensional Skill Agentic Risk Score (SARS), where hybrid semantic judges eliminate false negatives on markdown-layer exploits that bypass traditional SAST scanners.
- SandboxEscape (Marchand et al., 2026) shows frontier LLMs have non-trivial container breakout capability in improperly configured Docker sandboxes.
- Domain testbeds quantify scale effects: OSWorld spans 369 open-ended desktop tasks across Ubuntu/Windows/macOS, TaskBench spans 1,000+ tool composition graphs with success dropping exponentially as DAG depth grows, and BIRD-Bench spans 12,751 text-to-SQL queries.
- OffensiveCS-Eval (Chacko et al., 2026) gives a negative result over 120+ CTF tasks: static procedural skills yield zero statistically significant gain over raw tool baselines when CLI stderr tracebacks and exit codes supply the feedback loop.
- At registry scale (n > 10^5), flat dense retrievers collapse from semantic crowding and distractor collisions, while SkillRouter holds sub-second median latency at 80K scale via bi-encoder filtering plus cross-encoder reranking.
- Flat skill chains (sN ◦ ··· ◦ s1) incur O(N) global replanning on failure, whereas GraSP-style typed DAG orchestration enables locality-bounded O(dh) subtree recovery.
- The survey's forward fix for open distribution is Zero-Trust Procedural Architectures combining constraint-guided Datalog provers (SemiA), hardware-enforced capability sandboxing, and cryptographic provenance signatures (SecureAgentSkills).

## 18. [[wiki/18-references-batch-1|References Batch 1: Chen / Su / Zuo entries]]
**In one sentence:** This chunk is a trailing bibliography slice (pp. 37–38) listing agentic-skill references from Agentverse (Chen et al., 2024) through SkillNet (Liang et al., 2026) with no argumentative claims of its own.
## Key points
- The chunk contains only bibliographic entries, not findings, mechanisms, or evaluation numbers.
- The opening entry is Agentverse by Weize Chen, Yusheng Su, Jingwei Zuo et al. (ICLR 2024) on multi-agent collaboration and emergent behaviors.
- The slice includes security-oriented skill references such as credential-leakage study (Chen et al., 2026f), SkillAttack (Duan et al., 2026), and SkillTrojan (Feng et al., 2026).
- The slice includes benchmark-oriented skill references such as SkillRet (Cho et al., 2026), Mind2Web (Deng et al., 2023), and SkillsBench (Li et al., 2026d).
- The slice includes skill-evolution and optimization references such as Trace2Skill (Du and Pinckney, 2026), Cascade (Huang et al., 2026), and SkillReducer (Gao et al., 2026).
- The slice spans pages 37–38 as printed in the chunk (“37” after the SkillProbe entry and “38” before the SWE-bench entry).
- No definitions, architectures, lifecycle stages, or threat-taxonomy claims appear in this chunk body.

## 19. [[wiki/19-references-batch-2|References Batch 2: Lin/Yu to Suris Entries (pp. 40-41)]]
**In one sentence:** This chunk contains no argument or analysis, only trailing bibliography entries from Yu-Ting Lin and Chia-Mu Yu through Didac Suris spanning survey pages 40-41.
## Key points
- The chunk lists Yu-Ting Lin and Chia-Mu Yu (2026) "Phantomskill: Malicious code injection in agent skill ecosystems" with URL https://arxiv.org/abs/2606.19191.
- The chunk lists nine Liu-led entries from Ling/Zhong/Huang (arXiv:2602.08004, 2026) through Yujian Liu et al. (arXiv:2604.04323, 2026i), including Self-VLA (arXiv:2603.11080), Graph of Skills (arXiv:2604.05333), OSExpert (arXiv:2603.07978), and OpenSkillRisk (arXiv:2607.20121).
- The chunk lists Xingyan Liu et al. twice as SkillForge 2026e (arXiv preprint arXiv:2604.08618) and 2026f (SIGIR 2026, pp. 4763-4768, doi:10.1145/3805712.3808466).
- The chunk lists Yi Liu et al. as two 2026 security empirical studies: "Malicious agent skills in the wild" (arXiv:2602.06547, 2026g) and "Agent skills in the wild: An empirical study of security vulnerabilities at scale" (arXiv:2601.10338, 2026h).
- The chunk lists skill-learning and evolution entries including Skill0 (arXiv:2604.02268, 2026a), ContractSkill (arXiv:2603.20340, 2026b), Skill-Pro (arXiv:2602.01869, 2026), SkillGen (arXiv:2605.10999), and SkillClaw (arXiv:2604.08377).
- The chunk lists infrastructure and management entries including SkillOps (arXiv:2605.13716, 2026), SkillDex (arXiv:2604.16911, 2026), Trace2Skill (arXiv:2603.25158, 2026), SkillGraph (arXiv:2604.17503, 2026), and SkillOS (arXiv:2605.06614, 2026).
- The chunk lists prompt-injection and sandbox entries as Schmotz et al. 2025a and 2025b with identical title "Agent skills enable a new class of realistic and trivially simple prompt injections" (arXiv:2510.26328), Maloyan and Namiot (2026, 14(2):1-10), and Marchand et al. (arXiv:2603.02277, 2026).

## 20. [[wiki/20-references-batch-3|References Batch 3: Tie, Shi, Zhou Entries (pp. 42–44)]]
**In one sentence:** This chunk is a trailing bibliography segment listing references from Tie et al. (BadSkill) through Zabounidis et al. (SCALAR), spanning skill security, skill evolution, embodied skills, and agent benchmarks.
## Key points
- Tie, Shi, Zhou, and Sun (2026) contribute "BadSkill: Backdoor attacks on agent skills via model-in-skill poisoning" at arXiv:2604.09378.
- Tu et al. (2026) contribute "Dynamic dual-granularity skill bank for agentic RL" at arXiv:2603.28716, while Tziafas and Kasaei (2024) contribute lifelong robot library learning with pp. 515–522 in IEEE ICRA 2024.
- Vishe et al. (2026) contribute "Skill-R1: Agent skill evolution via reinforcement learning" at arXiv:2605.09359, and Wang et al. (2026a) contribute "SkillX: Automatically constructing skill knowledge bases for agents" at arXiv:2604.04804.
- Wang et al. list two GraphSkill entries (2026b, 2026c) with identical titles on documentation-guided hierarchical retrieval-augmented coding for complex graph reasoning at arXiv:2603.06620.
- Voyager (Wang et al., 2024) appears as an open-ended embodied agent paper in Transactions on Machine Learning Research with ISSN 2835-8856, alongside SkillGrad (2026d, arXiv:2605.27760) and skill-conditioned self-distillation (2026e, arXiv:2604.10674).
- Security-focused entries include Wang et al. (2026h) on hidden-comment injection (arXiv:2602.10498), Wen et al. (2026) on SEMIA auditing via constraint-guided representation synthesis (arXiv:2605.00314), and Xie et al. (2026b) on benign-in-isolation, harmful-in-composition risks (arXiv:2606.15242).
- Evaluation and execution entries include Wu et al. (2025) Ascent in IEEE ICRA 2025 (pp. 16752–16758), Xie et al. (2024) OSWorld (arXiv:2404.07972), and Yang et al. (2024) SWE-agent (arXiv:2405.15793).
- The batch closes with Yao et al. (2023a) Tree of Thoughts (arXiv:2305.10601), Yao et al. (2023b) ReAct in ICLR 2023, and Zabounidis et al. (2026) SCALAR on LLM-guided symbolic planning and deep RL grounding (arXiv:2603.09036).

## 21. [[wiki/21-references-batch-4|Trailing Reference Batch — Zhang / Yang Entries]]
**In one sentence:** This chunk is a trailing bibliography batch listing 2024–2026 agent-skill references from Zhang through Zhuang, including STARS, CoEvoSkills, MemSkill, SkillFlow, SkillWeaver, SkillRouter, SkillLearnBench, Memento-Skills, Proteus, SkillClone, and AgentClick.
## Key points
- Guijia Zhang, Shu Yang, Xilin Gong, and Di Wang authored "Stars: Skill-triggered audit for request-conditioned invocation safety in agent systems" (arXiv:2604.10286, 2026a).
- Hanrong Zhang et al. authored "Coevoskills: Self-evolving agent skills via co-evolutionary verification" (2026b, arXiv:2604.01687).
- Haozhen Zhang et al. authored "Memskill: Learning and evolving memory skills for self-evolving agents" (arXiv:2602.02474, 2026c).
- Xing Zhang et al. authored "Experience compression spectrum: Unifying memory, skills, and rules in llm agents" (2026d, arXiv:2604.15877).
- Ziao Zhang et al. authored "Skillflow: Benchmarking lifelong skill discovery and evolution for autonomous agents" (arXiv:2604.17308, 2026e).
- Boyuan Zheng et al. authored "Skillweaver: Web agents can self-improve by discovering and honing skills" (arXiv:2504.07079, 2025).
- YanZhao Zheng et al. authored "Skillrouter: Skill routing for llm agents at scale" (2026, arXiv:2603.22455), and Shanshan Zhong et al. authored "Skilllearnbench: Benchmarking continual learning methods for agent skill generation on real-world tasks" (arXiv:2604.20087, 2026).
- The batch closes with Zhou et al. (Memento-skills, WebArena, Proteus), Zhu et al. (SkillClone, arXiv:2603.22447), and Zhuang et al. (AgentClick, arXiv:2604.16520).

## The argument in five moves
1. Long-horizon agents fail early and forget everything, so the survey defines skills as externalized six-tuple procedural artifacts that persist, load on demand, and separate planning from execution.
2. Skills are created through manual, AI-synthesized, and hybrid authoring plus RL, inductive, and evolutionary discovery, then serialized across five representation formats where verifiability and portability trade off and prose/activation conditions remain unverifiable.
3. Persistent procedural memory with paging, bounded state, and utility-gated curation stores skills, while sparse-dense retrieval, reranking, graph search, and DAG composition route and orchestrate them under activation and permission gates.
4. Execution enforces capability-gated invocation, sandboxed state transitions, contract and tool-interactive verification, and localized DAG repair, while short-term adaptation and long-term policy-skill co-evolution extend libraries under drift and contamination risks.
5. Domain systems from SWE agents and GUI/OS navigation to robotics, science, and meta-skills show the pattern works, but benchmarks reveal fragility under open-registry noise and zero gain in high-feedback environments.
6. Open distribution turns skills into a supply chain: injection, backdoors, credential theft, and compositional exploits demand Zero-Trust defenses across pre-admission audit, runtime guardrails, and marketplace governance with formal verification and provenance.
