> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# 1 Introduction and 2 Theory (opening)

**In one sentence:** Because an agent's real capability depends on its model *and* its harness, and hand-built specialized harnesses are hard to scale and combine, Raven treats each model–harness pair as a composable unit coordinated by a Host Agent through a DAG, adds harness evolution, memory and skill reuse, backs this with a theory of when composition helps, and shows gains on a new benchmark (MAOB).

## Key points
- An agent's practical capability depends on both its model and its harness, defined as "the tool interfaces, context management, skills, execution policies, and recovery mechanisms surrounding the model".
- Two challenges follow: (1) more tools and conditions mean more interacting design choices, so manual harness development does not scale across models and domains; (2) specialized harnesses encode assumptions about tools, context and outputs, so combining them needs matching subtasks to executors and compatible handoffs.
- Raven is an open-source multi-agent ecosystem with native specialists (Raven-Research, Raven-Code, Raven-Design, Raven-Oncall) and third-party agents (Claude Code, Codex, Hermes Agent, OpenClaw), joined through execution adapters and an agent registry.
- The Host Agent matches subtasks to registered capabilities and represents dependencies as a DAG (nodes = agent calls, edges = artifact dependencies); the runtime checks the plan before dispatch, schedules ready nodes, and records artifacts for handoff and reuse.
- Adaptation: an external evolver (building on HarnessBank) diagnoses failures, proposes candidate harnesses and evaluates them with a frozen task model; memory comes from a host archive plus the optional EverOS backend; Skill Forge retrieves procedures from local skills, memory-derived skills and SkillHub (built on SkillCorpus).
- Theory: for a given agent pool and task family, capability is formalized as reliable task coverage under a common resource budget, with sufficient conditions (complementary local capabilities, compatible handoffs, bounded planning and execution errors) under which the composition solves tasks no single agent reliably solves alone; planning and coordination cost is counted.
- Empirics: on the new Multi-Agent Orchestration Benchmark (MAOB), Raven ranks first on all four graph metrics under both tested backbones, with Exact Match gains of 10.4 and 10.5 percentage points over the strongest baseline; a curated SkillCorpus library improves Raven on three benchmarks, with larger gains than OpenClaw on two.

---

## Motivation
- LLM advances such as instruction following [47] and code generation [9] underpin agents that interpret goals and act through software; LLMs can learn to invoke tools [55].
- Interleaving reasoning with actions and observations lets an agent gather information and revise decisions from feedback [74]; specialized execution interfaces shape what agents can do, as in automated software engineering [73].
- Open question: how can agents with different expertise and execution mechanisms work toward a shared goal?
- Example: developing and operating a first-person shooter (FPS) game spans requirements research, gameplay programming, visual design, integration testing and sustained operation, each with different tools and completion criteria whose outputs must support later stages.

## The two challenges
- Manual harness development is hard to scale [56, 24].
- Combining specialized harnesses is hard: multi-agent failure analyses name inter-agent misalignment and inadequate task verification as recurring problems [6]. Multi-agent conversation and role-based workflows help organize collaboration [69, 22], but benefit "still depends on task structure, local capabilities, and coordination cost" [30].
- Central problem: "to construct and improve specialized harnesses while making their capabilities composable across domains."

## The Raven system (Figure 2)
| Element | Role |
|---|---|
| Native specialists | Raven-Research, Raven-Code, Raven-Design, Raven-Oncall |
| Third-party agents | Claude Code, Codex, Hermes Agent, OpenClaw |
| Execution adapters | Connect agents to a shared orchestration interface, preserving their tools and internal policies (Native Loop, CLI, ACP, Model API) |
| Agent registry | Describes identity, capability and backend to the Host Agent; extensible |
| Host Agent | Decomposes tasks, matches agents, composes the DAG, synthesizes results, handles exceptions |
| Graph runtime | Admission check, ready-node dispatch, result inspection, exception reports |
| Artifact ledger | Records prompt, output, transcript; reuse by reference |

FPS workflow (Fig. 2b): a research brief (Raven-Research) feeds parallel gameplay (Claude Code) and art/UI (Raven-Design); outputs converge for integration/testing (Codex), then deploy/operate (OpenClaw).

## Adaptation and reuse across tasks
- Prior methods retain insights from past runs [79] or distill interactions into skills [80].
- In Raven, modular harnesses expose execution policies that an external evolver can modify within defined boundaries (HarnessBank [39]).
- Persistent memory: host archive for user context; optional EverOS backend [23, 15] for semantic access to past experience.
- Skill Forge: procedural reuse from local skills, memory-derived skills and SkillHub (corpus and retrieval build on SkillCorpus [64]).

## Theory and evaluation overview
- Theory: sufficient conditions for composed systems to beat individual agents under the same budget, accounting for planning and coordination cost plus worker execution.
- Evaluation separates planning quality, specialist execution, harness adaptation and skill reuse. MAOB compares proposed DAGs with reference graphs before worker execution, measuring specialist selection and dependency prediction. Domain evaluations cover the four native specialists; HarnessBank experiments (published) assess evolution with a frozen backbone.

## Contributions
1. **An Open Ecosystem For Harness Composition**: architecture coordinating native and third-party agents through a shared interface and explicit dependencies, with harness evolution, memory and skill reuse (Sections 3–6).
2. **A Theory Of Composable Agentic Intelligence**: task-relative capabilities and sufficient conditions for reliable composition and expanded coverage under a shared budget (Section 2).
3. **A Benchmark And Evaluation Across Capability Levels**: MAOB plus evidence on orchestration, the four specialists, harness adaptation and skill reuse (Section 7).

## 2 Theory (start of section)
- Goal: formalize composable agentic intelligence as reliable task coverage under a common resource budget, via typed execution contracts, deterministic composition soundness, probabilistic reliability bounds, and conditions for capability beyond individual agents; a final result covers a task family specified independently of observed successes. These are sufficient conditions; applicability depends on whether implemented agents and host satisfy them.
- **2.1 Harnessed agents:** an agent is `ai = Agent(Mi, hi) : Hi → Δ(Ui)`, a stochastic policy over permitted observation histories; actions include tool actions, artifact-return actions and abort; pool size `2 ≤ |A| < ∞`. A task is `t = (rt, µt, Et, Vt)`; a verifier Vt returns 0/1, and aborted or nonterminating runs get Y = ⊥ with Vt = 0.
- **Capability definition:** `pS(t;B) = P[Vt(ω, YS) = 1, CS ≤ B]` and `CS(B, δ) = {t : pS(t;B) ≥ 1 − δ}`. For the host system, cost includes planning, workers, handoffs, runtime verification and retries. Objective correctness Vt is distinct from an agent or judge declaring completion.
- **2.2 Resource limits:** no-free-lunch results [68] and the finite-query argument (Appendix A.3: nqry < Npos queries cannot guarantee finding every target among Npos positions) apply equally to single agents and multi-agent systems with the same total information budget. AgentBench [38] shows deficiencies in long-term reasoning, decision-making and instruction following, motivating capability profiling. Routing picks an agent for a whole request; composition concerns distinct local contracts within one request. "Individual limitations alone do not imply complementary strengths."
- **2.3 Host-mediated composition:** a plan is `π = (G, σ, Φ, Γ, λ, b)` with a finite DAG G=(V,E), assignment σ: V→A, contracts/invariants Γ, and a schedule λ placing u before edge (u,v) and the edge before v. Artifacts go in an append-only ledger separate from mutable state; only the authorized packet and declared messages become worker inputs (the text breaks off at Eq. 5, `xv = Φv(d, (me))`).

**Covers:** Section 1 Introduction (incl. Figure 2 and contributions) and the opening of Section 2 Theory (2.1–2.3, Figure 3, Eqs. 1–5), paper pages 4–7.
