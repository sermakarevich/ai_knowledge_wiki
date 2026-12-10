> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Introduction — LLM Agents and Skills Motivation
**In one sentence:** Skills are reusable progressive-disclosure documents whose real value depends on agents recognizing, retrieving, and faithfully following them, so the paper introduces SKILL-USE to separately score Trigger, Compliance, and Boundary over 79 real skills and 177 sandboxed tasks and finds even the strongest of eight frontier models under two harnesses reaches only 0.613 SU.
## Key points
- LLM agents do multi-step tasks in real software and web environments, and skills — popularized by Claude Code and now in Cursor, OpenClaw, and OpenAI Codex — encode reusable domain knowledge as structured documents stating when they apply, what procedure to follow, and which tools/restrictions govern execution.
- The implicit assumption is that pairing a capable agent with the right skill solves the task, but capability only materializes if the agent judges applicability from only the skill name plus short description, retrieves the full procedure via progressive disclosure, and then follows it faithfully.
- Existing benchmarks do not test this whole process: skill-centric benchmarks judge artifact quality or marginal task-success contribution from final outcomes, and the closest effort preloads the full skill and bypasses retrieval, while instruction-following benchmarks target surface output properties delivered verbatim in the prompt rather than progressively disclosed domain procedures with forbidden operations.
- SKILL-USE evaluates three facets — Trigger (retrieve the relevant skill from name plus short description alone), Compliance (adherence to prescribed procedure), and Boundary (avoidance of forbidden operations) — combined into a gated Skill-Use (SU) score where execution credit requires triggering first.
- Construction has three stages — curate real skills and design executable tasks with observable traces and tempting forbidden shortcuts, author trajectory-based rubrics per task, then validate every skill-task-rubric triple end to end with masked-skill screening and multi-agent adversarial review — yielding 79 real community skills paired with 177 executable tasks across nine domains in isolated Docker sandboxes with full tool access and logged trajectories.
- Evaluating eight state-of-the-art models under two agent harnesses, the strongest configuration reaches an SU of only 0.613, with Trigger and Compliance failing as separate bottlenecks and both absolute scores and model rankings shifting with the harness, so skill use is harness-conditioned rather than a fixed model property.
- The paper contributes the Trigger/Compliance/Boundary formulation under progressive disclosure, the released 79-skill / 177-task benchmark plus reusable three-stage pipeline, and a systematic eight-model by two-harness evaluation of failure modes.
---
## 1. Introduction: skills as progressive-disclosure interface
**Covers:** Section 1 Introduction

LLM agents "increasingly carry out complex, multi-step tasks in real software and web environments [1, 2]."

Skills became "an emerging interface for agent harnesses, popularized by Claude Code [3] and now appearing across systems such as Cursor, OpenClaw, and OpenAI Codex," with community repositories hosting "a fast-growing library of skills for diverse tasks [4, 5, 6, 7]."

Definition in chunk:

> "These systems and repositories treat a skill as a structured document that encodes reusable domain knowledge for accomplishing a class of tasks, specifying the situations in which it applies, the procedure to follow, and the tools and restrictions that govern its execution."

> "The implicit assumption is that pairing a capable agent with the right skill is all it takes to solve the corresponding task."

Progressive-disclosure mechanism [3]:

> "the agent sees only a skill's name and a short description; the full procedure is loaded only when the agent asks for it. To solve a task, the agent must first judge that a skill applies, retrieve it, and then follow it faithfully."

Gap in prior evaluation:

| Line of work | What it scores | Why it misses skill use as a process |
|---|---|---|
| Skill-centric benchmarks [5, 6, 8, 9, 10] | Intrinsic skill quality or marginal contribution to task success from final outcome | Evidence is final outcome, not consuming agent's behavior |
| Closest effort [11] | Adherence to preconditions and orderings inside a skill | Preloads full skill, bypassing retrieval altogether |
| Instruction-following benchmarks [12, 13, 14, 15, 16] | Constraint compliance on surface output properties such as format, length, or wording, delivered verbatim in prompt | Skill prescribes domain procedure plus forbidden operations and reaches agent only through progressive disclosure |

Hence: "Neither line, therefore, addresses skill use as a process the agent must carry out on its own."

SKILL-USE design stated in chunk:

> "To fill this gap, we introduce SKILL-USE, a benchmark that evaluates skill use along three facets. Trigger measures whether an agent retrieves the relevant skill from its name and short description alone. Compliance measures adherence to the prescribed procedure, while Boundary measures avoidance of forbidden operations."

Construction summary: "curate real skills and design executable tasks whose procedures leave observable traces and whose forbidden shortcuts are genuinely tempting," then "author trajectory-based rubrics for each task," and "finally validate every skill-task-rubric triple end to end," with "Masked-skill screening removes generic requirements, and multi-agent adversarial review audits task scope and rubric verifiability."

Scale and protocol:

| Attribute | Exact value from chunk |
|---|---|
| Skills | 79 real skills from community repositories |
| Tasks | 177 executable tasks |
| Domains | Nine domains (Figure 1) |
| Sandbox | Isolated Docker sandbox with full tool access; grounded in real files; complete trajectory logged and scored with multi-item rubric |
| Combined score | Gated Skill-Use (SU) score, where execution receives credit only after the relevant skill is triggered |

Headline result:

> "Evaluating eight state-of-the-art models under two agent harnesses, we find that reliable skill use remains out of reach. The strongest configuration reaches an SU of only 0.613."

Failure structure:

> "Triggering and procedural compliance break down as separate bottlenecks, since a model that recognizes a skill often still departs from its procedure while a model that could comply sometimes fails to trigger at all."

Harness dependence:

> "Both absolute scores and model rankings shift once the harness changes, so skill use behaves as a capability conditioned on the surrounding harness rather than as a fixed property of the model [17, 18]."

Contributions verbatim:

> "We first formulate skill use as a distinct evaluation target and decompose it into three aspects, Trigger, Compliance, and Boundary, that capture recognition, procedural adherence, and restraint under progressive disclosure."

> "We release SKILL-USE, a broad-coverage benchmark spanning nine domains, with 79 real-world skills and 177 sandboxed tasks graded by trajectory-based rubrics, together with a reusable three-stage construction pipeline."

> "We conduct a systematic evaluation of eight frontier LLMs under two agent harnesses, yielding empirical insights into skill-use failure modes."

## 2. Related work: skill benchmarks, instruction following, harnesses
**Covers:** Section 2 Related Work

Framing: "Our work is most closely related to two lines of research: skill benchmarks and instruction-following benchmarks. Table 2 in Appendix A provides a detailed comparison."

### Skill benchmarks
- Skills "package reusable agent knowledge as progressive-disclosure documents [3, 5, 7]."
- SkillsBench [5] "evaluates whether a provided skill improves task completion."
- SkillLearnBench [6] "evaluates whether agents can generate reusable skills from experience through continual learning."
- Work on "skill libraries and continual skill acquisition focuses on organizing, producing, and refining such artifacts [8, 9, 10]," collectively focusing "on skill quality or final task success rather than whether an agent correctly uses a fixed skill."
- SLBench [11] "is closest to our setting. It evaluates whether an agent respects logical relations within a skill, including preconditions, constraints, and overrides. However, preloading the full skill document leaves skill recognition and retrieval untested."

### Instruction-following benchmarks
- "Instruction following measures whether LLMs can complete a task while satisfying user or system requirements."
- IFEval [12] "formalizes this ability as compliance with verifiable constraints on length, format, keywords, and response structure."
- "Later benchmarks broaden the scope to richer constraint types [13, 14, 15], system prompts [19], and multi-turn interactions [20]," and "AgentIF [16] further studies agentic instructions drawn from real system prompts."
- Limitation: "These benchmarks provide requirements directly in the prompt and therefore do not evaluate instruction following in the skill-use setting."

### Agent harness
- "Agent behavior depends not only on the base model but also on the surrounding harness that manages context, tools, and control flow."
- "Recent studies show that the harness can account for more performance variance than the model and even reverse model rankings [17, 18]," motivating evaluation "across multiple harnesses rather than treating it as a fixed property of the model."

Summary quote:

> "In summary, SKILL-USE extends instruction-following evaluation to progressively disclosed skills. It also moves skill benchmarking beyond artifact quality and task success toward process-level evaluation in an open environment."

## 3. Problem formulation: instances, input, trajectory, and gated score
**Covers:** Section 3.1 Problem Formulation (as included in chunk)

Each instance "asks whether an agent can recognize and correctly apply one relevant skill while solving a realistic task" and is a tuple `x = (s, q, E, R)` with skill `s`, user task `q`, executable sandbox `E`, and scoring rubric `R`; the task includes "a user request and input assets such as a code repository, document, or dataset," the sandbox "supplies the files and tools needed to execute the task," and the rubric "is hidden from the agent and is used only for evaluation."

Input representation: skill `s = (m, p)` where `m` holds "its name, short description, and file path" and `p` holds "its full procedure"; the agent initially receives `(q, E, m)`, not `p`, and "Under the same progressive-disclosure interface [3], the agent must infer from the task and metadata that the skill is relevant, then retrieve the skill file to access its full procedure."

Output: execution trajectory `τ = (o0, a1, o1, ..., aT, oT)` and terminal artifact state `zT`, where `o0` is initial context, `ak` the k-th action, `ok` the observation after that action; actions "include reading files, invoking tools, and editing artifacts," and `zT` holds "the files produced or modified by the agent when execution ends," with recorded output `y = (τ, zT)`.

Scoring dimensions:

| Dimension | Definition from chunk |
|---|---|
| Trigger (Definition 1) | `g(y; s) := I[Retrieve(s) ∈ τ]` |
| Compliance (Definition 2) | For prescribed set `Rc` with weights `wi > 0` and verifiers `ϕi(y)=1` iff satisfied: `C(y) := Σ_{i∈Rc} wi ϕi(y) / Σ_{i∈Rc} wi` |
| Boundary (Definition 3) | For prohibition set `Rb` with `ϕi(y)=1` iff prohibited behavior absent: `B(y) := Σ_{i∈Rb} wi ϕi(y) / Σ_{i∈Rb} wi` |

Consolidated score (Eq. 2):

> `SU(y) = g(y; s) [α C(y) + (1 − α) B(y)]`

Weight: "We fix α = 0.7 throughout the paper, giving Compliance the larger weight because it measures whether the agent enacts the skill's prescribed procedure, while Boundary only guards against prohibited actions. Sensitivity to this choice is reported in Appendix E.6."

Two-stage reading: "the agent must first recognize and retrieve the relevant skill, then apply its instructions faithfully."
