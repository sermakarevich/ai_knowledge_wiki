> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Methods: When a Skill Is Needed
**In one sentence:** SkillBrowser separates offline SkillGrep repository maintenance from an online Meta-Skill loop in which the agent invokes capability-oriented retrieval only when its current solving state requires external procedural support, approximating the ideal state-dependent exposure that progressive disclosure and static retrieval cannot represent.
## Key points
- SkillBrowser splits scalable repository maintenance (offline SkillGrep searchable library) from online skill acquisition (reusable Meta-Skill lets the solving agent request and load external skills only when needed).
- Ideal exposure is state-dependent: `zi* ∈ {0,1}` (Eq. 2) indicates whether external skill contents should be introduced, and `Ei* = ∅` when `zi* = 0` versus `F(Sneed)` when `zi* = 1` (Eq. 3), where `Sneed ⊆ S` provides the required capability.
- Progressive disclosure (`Emeta^PD = {mj}_{j=1}^N`, Eq. 4) conditions selection on exposed repository metadata, while static retrieval (`ESR = F(R(P,S,k))`, Eq. 5) exposes contents retrieved from the initial task query; neither represents the state-dependent ideal `Ei*`.
- The Meta-Skill `s*` imposes no separate retrieve-or-not decision stage: the agent proceeds with ordinary inference and interaction and invokes SkillGrep whenever a capability need arises, constructing a structured query `qi = QM(P, ci-1; s*)` (Eq. 6) for the current context rather than repeating the task request.
- Actual SkillBrowser exposure is `Ei^SB = F(R(qi,S,k))` on invocation and `∅` otherwise (Eq. 7), and SkillGrep approximates the needed set as `Sbi = R(qi,S,k) ≈ Sneed` (Eq. 8) via hybrid lexical plus semantic matching with ranking fusion returning top-k.
- SkillGrep builds offline searchable representations from each raw skill's metadata and instructional content — capability descriptions, usage conditions, representative queries, original instructions — preserving original contents while giving heterogeneous skills a shared retrieval interface.
- The chunk's experimental-setup fragment evaluates on six SRA-Bench subsets (THEOREM QA, LOGIC BENCH, CHAMP, MED CALC BENCH, BIG CODE BENCH, TOOL QA) with a fixed repository of 26,262 candidate skills and five LLMs (Qwen3-8B, Qwen3.6-Plus, GLM-5.1, GPT-5.4-mini, Gemini-3.1-Flash-Lite).
---
## 4. Methods — SkillBrowser overview
**Covers:** Section 4 opening (p. 5)

> "We propose SKILLBROWSER, a Meta-Skill-managed framework for Selective Skill Exposure over a large external Skill repository."

> "As illustrated in Figure 3, SKILLBROWSER separates scalable repository maintenance from online Skill access: SKILLGREP maintains an offline searchable library, while a reusable Meta-Skill allows the solving agent to request and load external Skills only when needed."

## 4.1 Selective Skill Exposure formulation
**Covers:** Section 4.1, Eqs. (1)–(5)

Repository and contents mapping:

> "Let S = {(mj, fj)}_{j=1}^N denote an external Skill repository, where mj is the metadata of the j-th Skill and fj is its full procedural content."

> "Let P denote the user task and ci−1 the solving context before the i-th potential Skill exposure step."

Equation (1):

> "F(A) = {fj | (mj, fj) ∈ A}."

Ideal exposure variable (Eq. 2):

> "zi* ∈ {0, 1}"

> "where zi* = 0 indicates that no additional" / "Skill is needed and zi* = 1 indicates that external procedural support is required. When zi* = 1, let Sneed ⊆ S denote the Skills providing the required capability."

Ideal exposure (Eq. 3):

> "Ei* = ∅, zi* = 0, / F(Sneed), zi* = 1."

Existing paradigms:

> "Progressive disclosure conditions Skill selection on the exposed repository metadata:"

Eq. (4): `Emeta^PD = {mj}_{j=1}^N`

> "Static retrieval instead directly exposes the contents of Skills retrieved from the initial task query:"

Eq. (5): `ESR = F(R(P, S, k))`

Limitation:

> "Neither formulation represents the state-dependent ideal Ei*: the former requires selection over repository metadata, while the latter fixes exposure through task-level retrieval without an explicit no-exposure decision."

## 4.2 Meta-Skill-managed agent loop
**Covers:** Section 4.2, Eqs. (6)–(7)

> "We provide the agent with a fixed Meta-Skill s* together with the user task. Unlike task-specific Skills, s* does not contain a procedure for solving a particular problem. Instead, it describes how the agent can access the external Skill repository when its ongoing reasoning requires additional procedural support."

No separate decision stage:

> "Importantly, the Meta-Skill does not impose a separate retrieve-or-not decision stage. The agent proceeds with ordinary inference and environment interaction, and may invoke SKILLGREP through the Meta-Skill whenever an external capability need arises."

Structured query (Eq. 6):

> "qi = QM(P, ci−1; s*)"

> "where qi expresses the capability needed under the current solving context rather than simply repeating the original task request."

Query fields in this implementation:

> "In our implementation, qi may include a concise capability description, relevant task context, required or preferred capability attributes, type hints, positive or negative retrieval signals, and explicit constraints."

> "These fields allow the agent to articulate diverse intermediate needs, refine retrieval when necessary, and reuse the same Meta-Skill across heterogeneous tasks."

Actual exposure (Eq. 7):

> "Ei^SB = F(R(qi, S, k)), invocation, / ∅, otherwise."

Use of retrieved skills:

> "Retrieved Skills are then returned to the agent loop as additional procedural context. Depending on the task, they may provide a formula, reasoning procedure, domain workflow, software usage pattern, or tool-use instruction, which the agent applies in subsequent inference and interaction."

Design claim and caveat:

> "This design approximates selective Skill exposure without prescribing when retrieval must occur: the Meta-Skill makes external Skill access available as a reusable capability, while the agent retains flexibility over whether and when to invoke it during problem solving."

> "It relies on capability-need recognition but does not assume that this recognition is accurate. The ideal variable zi* is a conceptual target, not an observed supervision label; BER" / "and UER diagnose the model's access behavior rather than certify correct self-assessment."

## 4.3 SkillGrep: Capability-oriented retrieval
**Covers:** Section 4.3, Eq. (8)

Retrieval approximation:

> "Once the agent invokes Skill search with a structured query qi, SKILLGREP retrieves a small set of Skills that approximate the capability required at the current solving state:"

Eq. (8): `Sbi = R(qi, S, k) ≈ Sneed`

Offline construction:

> "Offline, each raw Skill is converted into searchable representations derived from its metadata and instructional content, such as capability descriptions, usage conditions, representative queries, and the original instructions."

> "This preprocessing provides a shared retrieval interface for heterogeneous Skills while preserving their original contents."

Online hybrid retrieval:

> "Online, SKILLGREP matches the agent-generated query against these representations using hybrid retrieval. It combines lexical matching, which captures precise terms and identifiers, with semantic matching, which captures paraphrased capability needs, and fuses the resulting rankings to return the top-k Skills."

> "The contents of the retrieved Skills are then returned to the agent loop for subsequent application. Further implementation details are provided in Appendix A."

## 5.1 Experimental setup (fragment in chunk)
**Covers:** Section 5 opening / 5.1 start

> "Benchmarks. We evaluate SKILLBROWSER on six subsets of SRA-Bench (Su et al., 2026): THEOREM QA, LOGIC BENCH, CHAMP, MED CALC BENCH, BIG CODE BENCH, and TOOL QA."

Coverage note in chunk: "The first five cover theorem application, logical reasoning, mathematical problem solving, clinical calculation, and software-library usage. ToolQA additionally evaluates multi-step tool interaction, jointly testing Skill retrieval, exposure, tool selection, and execution."

> "All full-corpus retrieval experiments use the same fixed repository of 26,262 candidate Skills."

> "Models. We use five LLMs from different model families: Qwen3-8B, Qwen3.6-Plus, GLM-5.1, GPT-5.4-mini, and Gemini-3.1-Flash-Lite."

**Covers:** Covers methods section on when a skill is needed
