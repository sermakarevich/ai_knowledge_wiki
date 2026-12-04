> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Procedural Memory (Mproc, 10–100x Compression)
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
---
## Procedural memory as storage substrate
The chunk defines Procedural Memory `(Mproc, 10–100x Compression)` as:

> "The persistent, non-parametric storage substrate for modular, executable skills s = (A, I, C, T, π, E)"

It "decouples high-level operational workflows from raw execution mechanics, storing standardized SOPs, tool orchestration pipelines, and verified scripts that can be invoked across disparate task instances without retaining episodic noise."

**Covers:** §3.3 Procedural Memory header

## Virtual OS paging and mutable execution state
- Mechanism `Ct ⊂ M`: bridges fixed context windows with massive external memory by dynamically paging memory blocks between active working context and archival storage, exemplified by MemGPT (Packer et al., 2023).
- SKILL.state (Badhe et al., 2026) formalizes runtime working context as explicit mutable execution state `Σt ∈ Σ`.
- Projects observations into structured JSON patches `(∆Σt)` and immediately discards ephemeral intermediate reasoning `Rt`.
- Result: strictly bounded `O(1)` working prompt footprint and linear `O(T)` cumulative token complexity across extended horizons.

**Covers:** §3.3 Virtual OS Paging and Mutable Execution State

## Symbolic and rule memory
- Described as `1000x Compression`.
- Content: highly consolidated global heuristics, system constraints, and negative constraints extracted from lifelong experience (Zhang et al., 2026d).

**Covers:** §3.3 Symbolic and Rule Memory

## Mathematical formalization of the memory update and curation operator
Per §3.3.2, as the agent interacts with sequential environments, procedural memory bank `Mt` evolves via operator `U`:

```
Mt+1 = U(Mt, τt, Ft) = Mt \ Ev(Mt) ∪ {s*}
```

where `τt` is the recent execution trace, `Ft` is environmental feedback, `s*` is a newly consolidated candidate skill, and `Ev(Mt) ⊂ Mt` is the evicted/pruned set.

Retention uses empirical utility (Eq. 12):

```
U(s) = E(x,g)∼D [R(s(x), g) − R(πbase(x), g)] − λ·Cost(s)
```

- First term: counterfactual performance gain of injecting skill `s` over baseline policy `πbase` (Tu et al., 2026; Ouyang et al., 2026).
- `Cost(s)`: retrieval latency, token footprint, and execution overhead.
- Eviction rule: purge when `U(s) < γprune` or activation frequency exhibits temporal decay, to maintain library solvency.

**Covers:** §3.3.2, Eqs. (11)–(12)

## Mitigating memory failures: the four operational bottlenecks
Per §3.3.3, unconstrained accumulation triggers four failure modes:

1. **Context Overflow and Saturation:** unbounded histories exhaust context windows; ReMe (Cao et al., 2026), Memento (Zhou et al., 2026), ExperienceSpectrum (Zhang et al., 2026d) use reflective summarization to compress trajectories into procedural cards/embeddings, achieving 5x–1000x token reductions.
2. **Retrieval Pollution and Confusability:** beyond hundreds of files, near-duplicate docstrings/descriptions crowd dense embedding space and degrade success (Fang et al., 2026; Liu et al., 2026i); MEMP (Fang et al., 2026) and SkillOS (Ouyang et al., 2026) couple learnable utility tracking with MiniLM-based sentence-embedding cosine filters; SkillBank/D2Skill (Tu et al., 2026) uses dual granularities (high-level task skills and low-level step skills) with hindsight utility pruning on paired rollout performance gaps.
3. **Skill Technical Debt and Dependency Drift:** tool APIs mutate and sub-skills become incompatible; SkillOps (Pu et al., 2026) models a Hierarchical Skill Ecosystem Graph (HSEG) monitoring five dimensions — utility, compatibility, risk, validation, redundancy — to refactor stale dependencies; SkillClone (Zhu et al., 2026) uses multi-modal clone detection to consolidate redundant implementations.
4. **Stability–Plasticity Dilemma and Catastrophic Forgetting:** Hu et al. (2026b) show memory-augmented agents face a severe stability–plasticity trade-off where fine-grained skills maximizing forward transfer introduce severe backward interference and memory-level forgetting, proving external memory needs structured modular isolation rather than flat pooling.

**Covers:** §3.3.3 Bottlenecks 1–4

## Skill retrieval and dynamic routing
Per §3.4, repositories scale from dozens of local scripts to tens of thousands of ecosystem packages (`|M| > 10^4`), making full-library prompting computationally intractable (Zheng et al., 2026; Liu et al., 2026i). Agents need pipelines that identify, rank, and route the optimal skill or composable sub-graph conditioned on active state `xt` and goal `g`.

Table 5 (n = 8 systems, sorted by paradigm then scale descending):

| System | Core contribution | Retrieval/routing paradigm | Retrieval granularity | Selection/ranking signal | Pollution/redundancy control |
|---|---|---|---|---|---|
| SkillRet, Cho et al. (2026) | Large-scale retrieve-then-rerank IR | Retrieve-then-Rerank | Atomic skill SOP | Dense vector + cross-encoder | Contrastive reranking |
| SkillRouter, Zheng et al. (2026) | Full-text retrieve-and-rerank, 1.2B pipeline, 80K skills | Retrieve-then-Rerank | Atomic skill SOP | Semantic sim. + listwise loss | Metadata-only routing blindness (31–44% drop) |
| SkillRAG, Su et al. (2026) | Hybrid BM25 skill retrieval | Retrieve-then-Rerank | Atomic skill SOP | BM25 + vector hybrid | None (top-k only) |
| GraphOfSkills, Liu et al. (2026b) | Dependency-aware structural retrieval | Graph-Structured Search | Sub-graph workflow | Structural dependency edges | Dependency constraints |
| GraSP, Xia et al. (2026c) | Graph-structured skill compositions | Graph-Structured Search | Sub-graph workflow | Structural dependency edges | Dependency constraints |
| GraphSkill, Wang et al. (2026b) | Documentation-guided skill graph | Graph-Structured Search | Sub-graph workflow | Structural dependency edges | Documentation hierarchy |
| CORPUS2SKILL, Sun et al. (2026) | Offline distillation into navigable hierarchical directory | Agentic Navigation | Sub-graph workflow | Agentic tree drilling & backtracking | Flat retrieval saturation & context blindness |
| SkillOrchestra, Wang et al. (2026f) | Cross-agent skill transfer routing | Dynamic Agent Routing | Agent capability profile | Cross-agent transfer utility | Policy transfer |

Column definitions from Notes: paradigm covers Retrieve-then-Rerank (vector/sparse + cross-encoder/listwise rerank), Graph-Structured Search (dependency/data-flow traversal), Agentic Navigation (offline hierarchical directories traversed without vector DBs), Dynamic Agent Routing (routing across multi-agent pools by skill profiles); granularity is Atomic skill SOP vs Sub-graph workflow vs Agent capability profile.

**Covers:** §3.4 and Table 5

## Two-stage retrieval-routing pipeline: Stage 1
Per §3.4.1, Stage 1 is Candidate Generation (Sparse-Dense Hybrid Retrieval): given `xt` and `g`, retrieve top-K set `Scand ⊂ M` via dense similarity plus lexical BM25 (Su et al., 2026; Cho et al., 2026):

```
Scand = Top-K α·Sim(fθ(xt,g), es) + (1−α)·BM25(g, doc(s))
```

**Covers:** §3.4.1 Stage 1, Eq. (13)

**Covers:** §§3.3–3.4.1, Table 5, Eqs. (11)–(13)
