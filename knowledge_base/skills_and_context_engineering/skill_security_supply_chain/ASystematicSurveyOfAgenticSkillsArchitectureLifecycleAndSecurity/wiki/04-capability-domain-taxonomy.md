[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Capability Domain Taxonomy — Software Engineering Slice
**In one sentence:** The survey organizes agentic skills into a functional capability taxonomy whose software-engineering, GUI/OS, embodied, meta-skill, registry/marketplace, and testbed branches are unified under a formal procedural lifecycle of discovery, acquisition, and verification.
## Key points
- The §4.4 domain-specific taxonomy lists a Software Engineering branch with SkillCraft (Chen et al., 2026c), AtomicSkillsSE (Ma et al., 2026a), SkillMOO (Gong et al., 2026), SWE-agent (Yang et al., 2024), SWESkillsBench (Han et al., 2026), EffiSkill (Wang et al., 2026k), and Kimi-k1.5 (Yang et al., 2025b).
- The same taxonomy lists GUI & OS Navigation systems including AutoGUI, CUA-Skill, SkillDroid, Mind2Web (Deng et al., 2023), OS-Expert, OSWorld (Xie et al., 2024), WebVoyager, Mirage-1, and WebArena (Zhou et al., 2024).
- Embodied Robotics and web-skill entries include X-Skill, Odyssey, SELF-VLA, OpenWorld-SkillRL, Voyager (Wang et al., 2024), WebXSkill, UniSkill, and a second X-Skill (Xu et al., 2023).
- Meta-Skills & Self-Improvement covers CASCADE, SkillForge-26, SkillClaw, AutoRefine, SkillForge, SkillOpt, MetaContextSkills, and PolySkill.
- Ecosystems & Marketplaces (§5.1–5.2) split into public registries/marketplaces (AgentSkillOS, SkillWeaver, SkillDex, ClawHubAudit) and lifelong evolution/empirical suites (SkillsBench, SkillsInWild, SkillFlow, SkillLearnBench).
- Domain execution testbeds (§5.4) split into OS & web navigation (AutoGUI, Mind2Web, OS-Expert, OSWorld, WebVoyager, WebArena) and coding, SQL & science (BIRD-Bench, ScienceWorld, SWE-bench (Jimenez et al., 2024), SkillFoundry, Kimi-k1.5, OffensiveCS-Eval).
- Skill discovery is formalized as `Snew = D(H)` over rollout logs `H = {τ(1), …, τ(N)}`, selecting sub-trajectories with persistent outcome plus entropy minimization, then defining applicability `Anew(xt, g) = 1 ⟺ xt ∈ C` and consolidating via `Mt+1 = Mt ∪ {s∗}` subject to verification `V(s∗) = 1`.
---
## Figure 1 — Architectural Blueprint and Systems Landscape
**Covers:** Figure 1 taxonomy listing (§4.4 domain-specific, §5.1–5.2 registries & lifelong suites, §5.4 domain execution testbeds)

Figure caption (verbatim):

> "Figure 1: Architectural Blueprint and Systems Landscape of the Agentic Skills Framework, categorizing key system methodologies, lifecycle stages, and domain environments."

| Branch | Systems as listed in chunk |
|---|---|
| Software Engineering (§4.4) | SkillCraft Chen et al. (2026c), AtomicSkillsSE Ma et al. (2026a), SkillMOO Gong et al. (2026), SWE-agent Yang et al. (2024), SWESkillsBench Han et al. (2026), EffiSkill Wang et al. (2026k), Kimi-k1.5 Yang et al. (2025b) |
| GUI & OS Navigation (§4.4) | AutoGUI Li et al. (2026c), CUA-Skill Chen et al. (2026e), SkillDroid Chen et al. (2026b), Mind2Web Deng et al. (2023), OS-Expert Liu et al. (2026c), OSWorld Xie et al. (2024), WebVoyager He et al. (2024), Mirage-1 Xie et al. (2025), WebArena Zhou et al. (2024) |
| Embodied Robotics (§4.4) | X-Skill Jiang et al. (2026a), Odyssey Liu et al. (2025), SELF-VLA Liu et al. (2026a), OpenWorld-SkillRL Yuan et al. (2023), Voyager Wang et al. (2024), WebXSkill Wang et al. (2026j), WebVoyager He et al. (2024), UniSkill Xie et al. (2026a), X-Skill Xu et al. (2023) |
| Meta-Skills & Self-Imp (§4.4) | CASCADE Huang et al. (2026), SkillForge-26 Liu et al. (2026e), SkillClaw Ma et al. (2026c), AutoRefine Qiu et al. (2026), SkillForge Liu et al. (2026f), SkillOpt Yang et al. (2026a), MetaContextSkills Ye et al. (2026), PolySkill Yu et al. (2025) |
| Registries & Marketplaces (§5.1–5.2) | AgentSkillOS Li et al. (2026a), SkillWeaver Zheng et al. (2025), SkillDex Saha & Hemanth (2026), ClawHubAudit Hu et al. (2026a) |
| Lifelong Evolution & Empirical Suites (§5.1–5.2) | SkillsBench Li et al. (2026d), SkillsInWild Liu et al. (2026i), SkillFlow Zhang et al. (2026e), SkillLearnBench Zhong et al. (2026) |
| OS & Web Navigation testbeds (§5.4) | AutoGUI Li et al. (2026c), Mind2Web Deng et al. (2023), OS-Expert Liu et al. (2026c), OSWorld Xie et al. (2024), WebVoyager He et al. (2024), WebArena Zhou et al. (2024) |
| Coding, SQL & Science testbeds (§5.4) | BIRD-Bench Wretblad et al. (2024), ScienceWorld Wang et al. (2022), SWE-bench Jimenez et al. (2024), SkillFoundry Shen et al. (2026), Kimi-k1.5 Yang et al. (2025b), OffensiveCS-Eval Chacko et al. (2026) |

## Procedural Skill Lifecycle framing and execution definition
**Covers:** §3 intro and Definition 4 (Eq. 5)

- The chunk states the lifecycle "represents the core operational architecture of modern agent platforms, governing how skills transition from initial creation to runtime deployment, adaptation, and eventual decommissioning."
- It states: "While this section details the operational lifecycle of skills, a comprehensive functional classification across domains is provided in Section 4 (Table 9), and an analysis of skill ecosystems and marketplaces is provided in Section 5 (Table 10)."
- Privilege escalation is defined as "any violation of this subset condition (Ts ⊄ Tpermitted(xt))", establishing "a formal boundary between runtime sandboxing and pre-deployment static auditing."
- Definition 4 (Skill Execution), verbatim equation:

> "xt+1 = s(xt) = π(xt, I, T) if A(xt, g) = 1 (5)"

- The chunk glosses Eq. 5 as formalizing "procedural execution, deterministic tool interaction, and reasoning under conditional invocation Zheng et al. (2026)."

## Skill Discovery and Acquisition
**Covers:** §3.1–§3.1.1 (Eqs. 6–9)

- Claim (verbatim): "When deployed in open-ended or unfamiliar operational environments, autonomous language agents cannot rely exclusively on fixed, pre-compiled skill libraries."
- Contemporary frameworks "approach discovery from fundamentally different assumptions regarding trajectory sources, failure signal utilization, and pre-admission verification rigor" (Table 2 summary).
- Discovery input: "a distribution of unstructured, long-horizon rollout logs H = {τ(1), τ(2), …, τ(N)}, where each trajectory τ = (x1, a1, r1, …, xH) records sequences of environment observations, actions, intermediate rewards, and conversational context (Zhang et al., 2026b; Yang et al., 2025a)."
- Discovery operator (verbatim):

> "Snew = D(H) (6)"

- `D` identifies "an optimal sub-trajectory τi:j ⊆ τ (with 1 ≤ i < j ≤ H)" satisfying "(1) persistent environmental outcome, inducing a predictable state transformation E, and (2) entropy minimization, reducing the branching factor of future policy decisions (Xia et al., 2026a; Shu et al., 2017)."
- Applicability induction (verbatim):

> "Anew(xt, g) = 1 ⟺ xt ∈ C (7)"

where `C ⊆ X` is "the region of state space where the procedural routine remains numerically or semantically stable."
- Acquisition operator consolidates "raw candidates s ∈ Snew into production-ready skills s∗ = (A∗, I∗, C∗, T∗, π∗, E∗) committed to persistent procedural memory M":

> "Mt+1 = Mt ∪ {s∗} (8)"

- Production skill optimizes instructions and policy (verbatim):

> "s∗ = arg max Ex∼C [R(s, x)] subject to V(s∗) = 1 (9)"

- `V(s∗) ∈ {0, 1}` formalizes "pre-commit verification (e.g., unit test pass rates, static AST analysis, or formal Datalog invariant proving)" to guard against "syntactic regressions, interface drift, or privilege escalation vulnerabilities (Wen et al., 2026; Xia et al., 2025)."

## Discovery, Acquisition & Authoring table (partial)
**Covers:** Table 2 header and Autonomous RL rows (§3.1 & §3.2.1)

Table 2 scope (verbatim): "Comparison of procedural skill creation and evolution frameworks (n = 19 systems). Sorted primarily by Authoring modality (Autonomous RL → AI-synthesized → Hybrid → Manual), then secondarily by Updates over time."

Columns: System; Core Contribution; Trajectory Source (dialogue, task rollout, embodied, or manual); Authoring Modality (autonomous RL, AI-synthesized, hybrid HITL, or manual); Failure Signal Usage (repair signal, contrastive RL pairs, rejection filter, or not used); Verified Before Commit (formal, unit test, LLM judge, HITL review, or none); Updates Over Time (instructions, policy, library membership, or none).

| System | Core Contribution | Trajectory Source | Authoring Modality | Failure Signal Usage | Verified Before Commit | Updates Over Time |
|---|---|---|---|---|---|---|
| SkillRL Xia et al. (2026a) | RL-induced procedural policy | Task rollout | Autonomous RL | Contrastive pairs | Unit test | Policy, membership |
| Skill-Pro Mi et al. (2026) | Non-parametric PPO over Skill-MDP | Task rollout | Autonomous RL | Contrastive pairs | PPO Gate | Membership, instructions |
| Skill-R1 Vishe et al. (2026) | RL-based skill evolution | Task rollout | Autonomous RL | Contrastive pairs | Unit test | Membership |
| Skill0 Lu et al. (2026a) | In-context RL internalization | Task rollout | Autonomous RL | Contrastive pairs | None | Policy (internalized) |

**Covers:** functional capability taxonomy and software-engineering domain slice (plan.md); chunk §4.4/§5.1–5.2/§5.4 Figure 1 taxonomy plus §3–§3.1.1 lifecycle/discovery formalism (Eqs. 5–9) and partial Table 2
