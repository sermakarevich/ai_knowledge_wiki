> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Skill Routing Selection, Metadata Blindness, and Composition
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
---
## Retrieval scoring tradeoff and gated reranking
**Covers:** §3.4 Stage 1–Stage 2, Eq. (14)

- Stage 1 score uses `α ∈ [0, 1]` where α balances keyword matching against latent semantic retrieval, with `es` the pre-computed embedding of skill `s`.
- Stage 2 is "Cross-Encoder Reranking and Capability Gating": a cross-encoder scoring network `Rerankϕ` evaluates joint interaction between the full task prompt and full-text procedural instructions.
- Selection rule (verbatim constraint form):
  > `s∗ = arg max Rerankϕ (xt, g, s) subject to A(xt, g) = 1 ∧ Ts ⊆ Tpermitted (xt) (14)`
  > `s∈Scand`

## Comparative paradigms in procedural routing
**Covers:** §3.4.2

Four distinct architectural paradigms:

1. **Retrieve-then-Rerank Pipelines:** SkillRet (Cho et al., 2026), SkillRouter (Zheng et al., 2026), SkillRAG (Su et al., 2026).
   - SkillRet establishes a large-scale benchmark proving off-the-shelf bi-encoders struggle without task-skill fine-tuning.
   - In production registries with `n = 80K skills`, SkillRouter deploys a compact `1.2B` bi-encoder and listwise reranker, achieving high retrieval accuracy at sub-second GPU latency.
2. **Graph-Structured Search and Dependency Traversal:** GraphOfSkills (Liu et al., 2026b), GraSP (Xia et al., 2026c), GraphSkill (Wang et al., 2026b).
   - Skills form topological dependency graphs `G = (V, E)`; directed edges enforce automatic retrieval of prerequisites such as environment initialization and database connections, prune disconnected subgraphs, and guarantee execution ordering.
3. **Agentic Navigation:** CORPUS2SKILL (Sun et al., 2026), paradigm quote:
   > "Don't Retrieve, Navigate"
   - Offline clustering compiles corpora into a hierarchical, navigable directory tree of skill summary cards; the agent navigates via CLI inspection, drilling into relevant sub-trees and backtracking from dead ends, entirely avoiding vector database saturation.
4. **Dynamic Multi-Agent Routing via Skill Profiles:** SkillOrchestra (Wang et al., 2026f).
   - Routes queries across heterogeneous specialized agents by estimating cross-agent skill transfer utility and mapping sub-tasks to the agent with the highest historical completion probability.

## Metadata-only blindness
**Covers:** §3.4.3

- Failure mode: "metadata-only routing blindness" — platforms index only tool names and one-line summary descriptions to conserve token costs and minimize indexing latency.
- Evidence: Zheng et al. (2026) across `80,000 skills` show hiding the full skill body causes "catastrophic substantial degradation" in task completion / routing accuracy.
- Mechanism: semantically distinct routines share near-identical high-level descriptions, e.g. verbatim:
  > "extract table from document"
- Consequence stated: full-text procedural instructions `I` are essential for disambiguating tool constraints and preventing execution failures.

## Skill composition and synthesis
**Covers:** §3.5, Table 6 (n = 6 systems)

- Claim: as objectives scale from single-turn tool calls to long-horizon, multi-modal workflows, isolated individual skills are insufficient; platforms need architectures that combine, chain, and orchestrate atomic skills.
- Table 6 compares procedural composition, DAG compilation, and multi-agent orchestration; sorted primarily by Orchestration paradigm (`Dynamic Graph Topology → Single-Agent Skill Switching → Multi-Agent SOP Collaboration`).

| System | Core Contribution | Orchestration Paradigm | Communication Topology | Task Decomposition Mechanism | Verification & Error Recovery |
|---|---|---|---|---|---|
| SkillGraph Nie et al. (2026) | Multimodal graph topology evolution | Dynamic Graph Topology | Dynamic graph (MMGT) | Query-conditioned graph predictor | Policy gradient on edge log-probs |
| SingleAgentSkills Li (2026) | Compiling multi-agent into single-agent skill selection | Single-Agent Skill Switching | In-context prompt loading | Skill router / selector | Capacity phase transition (sharp drop at critical size) |
| MetaGPT Hong et al. (2024) | SOP-guided multi-agent assembly lines | Multi-Agent SOP Collaboration | Assembly line chain | Role-specific SOP prompts | Role-based code review & testing |
| ChatDev Qian et al. (2024) | Software development agent society | Multi-Agent SOP Collaboration | Assembly line chain | Role-specific SOP prompts | Role-based code review & testing |
| AgentVerse Chen et al. (2024) | Emergent multi-agent peer collaboration | Multi-Agent SOP Collaboration | Dynamic broadcast / peer chat | Conversational dialogue turn | Multi-agent peer critique / voting |
| AutoGen Wu et al. (2024) | Conversable multi-agent programming | Multi-Agent SOP Collaboration | Dynamic broadcast / peer chat | Conversational dialogue turn | Multi-agent peer critique / voting |

## Formalizing compositional structures
**Covers:** §3.5.1, Eq. (15)

1. **Sequential Pipeline Composition:** `(s2 ◦ s1)(xt) = s2(s1(xt)) = π2π1((xt, I1, T1), I2, T2) (15)`, subject to precondition `E1 ⊆ C2` ensuring effects of `s1` satisfy applicability context of `s2` (Microsoft, 2024).
2. **Dynamic DAG Orchestration:** skills compile into typed DAG `Gcomp = (Vskills, Edata)` with vertices as execution nodes and edges encoding data-flow and control dependencies (Xia et al., 2026b;c); in GraSP, repair invalidates only topological descendant subgraph `Desc(vk) ⊂ Vskills`, reducing complexity from global `O(N)` full re-execution to localized `O(dh)` subtree repair.
3. **Hierarchical and Recursive Invocation:** high-level master planner delegates sub-goals to specialized sub-skills, isolating intermediate traces and preserving context budget (Du et al., 2024; Jiao et al., 2026); recursive invocation lets skills invoke themselves or ancestral routines for nested sub-problems (Xia et al., 2026a).

## Single-agent vs multi-agent orchestration
**Covers:** §3.5.2

- **Single-Agent Dynamic Skill Switching:** one centralized planner dynamically loads and unloads modular skill packages on demand (Li, 2026); compiling multi-agent systems into single-agent loaders substantially reduces inference token consumption and eliminates multi-agent conversational latency while maintaining competitive reasoning accuracy.
- **Multi-Agent SOP Collaboration and Assembly Lines:** MetaGPT (Hong et al., 2024), ChatDev (Qian et al., 2024), AgentVerse (Chen et al., 2024), AutoGen (Wu et al., 2024) distribute expertise across roles such as Product Manager, Software Architect, Code Reviewer, and QA Engineer; MetaGPT and ChatDev coordinate via Standard Operating Procedures (SOPs) as assembly-line chains, passing structured design artifacts and performing role-based peer reviews to eliminate circular hallucinations.
