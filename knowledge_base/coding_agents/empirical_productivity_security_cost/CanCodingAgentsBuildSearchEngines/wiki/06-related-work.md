> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 5 Related Work
**In one sentence:** Search-Engine Bench is positioned against software/terminal agent benchmarks, autonomous research and specialized engineering benchmarks, and retrieval benchmarks as an executable benchmark that requires agents to build and optimize complete search systems under runtime, resource, and compliance gates, rather than passing binary functional tests, tuning isolated components, or scoring static offline runs.

## Key points
- Coding benchmarks progressed from function generation (Chen et al., 2021; Jain et al., 2025) to repository issues, freelance tasks, and library construction (Jimenez et al., 2024; Miserendino et al., 2025; Zhao et al., 2025), while shell and computer-use suites test multi-step containerized workflows (Yang et al., 2023; Liu et al., 2024a; Xie et al., 2024; Merrill et al., 2026).
- Those software and terminal benchmarks “mainly check functional correctness via binary tests,” whereas Search-Engine Bench uses Harbor’s container execution to evaluate end-to-end search pipelines on continuous quality metrics under strict runtime limits.
- Autonomous-research and specialized-engineering work applies coding agents to autonomous research, algorithm evolution, and model training (Lu et al., 2024; Novikov et al., 2025; Karpathy, 2026), experiment-driven iteration in ML competitions, scientific discovery, and AI R&D (Huang et al., 2024; Chan et al., 2025; Chen et al., 2025; Wijk et al., 2025; Nathani et al., 2025), GPU kernel optimization (Ouyang et al., 2025), and paper reproduction (Starace et al., 2025).
- Search-Engine Bench shares the experiment-driven validation loop with that work but moves beyond isolated tuning or single kernels to full search-system co-design, requiring submissions to rebuild or load without error, generalize to held-out queries under hard latency, memory, and storage limits, and pass artifact and trajectory compliance audits.
- Conventional retrieval benchmarks measure ranking quality for ad-hoc and zero-shot retrieval, multilingual search, multimodal and visual documents, reasoning-intensive retrieval, and retrieval-augmented QA, but they score static models or precomputed runs designed offline by humans.
- Search-Engine Bench instead turns retrieval objectives and quality–efficiency trade-offs into executable tasks that test whether agents can build and optimize search systems under fixed resource limits.
- The conclusion excerpt included in this chunk reports 47 containerized tasks, 14 configurations covering six proprietary and eight open-weight models, and Claude Fable 5.2 with Claude Code leading at 52.7% Score@1 — the only configuration above 50% — while all eight open-weight models remain below 30%.

---
## Software and Terminal Agent Benchmarks
Coding benchmarks have progressed “from function generation (Chen et al., 2021; Jain et al., 2025) to repository issues, freelance tasks, and library construction (Jimenez et al., 2024; Miserendino et al., 2025; Zhao et al., 2025), while shell and computer-use suites test multi-step containerized workflows (Yang et al., 2023; Liu et al., 2024a; Xie et al., 2024; Merrill et al., 2026).”

The stated limitation of that prior work is that “Both mainly check functional correctness via binary tests.” By contrast, “Search-Engine Bench uses Harbor’s container execution to evaluate end-to-end search pipelines and models on continuous quality metrics under strict runtime limits.”

## Autonomous Research and Specialized Engineering Benchmarks
Recent agentic systems apply coding agents to “autonomous research, algorithm evolution, and model training (Lu et al., 2024; Novikov et al., 2025; Karpathy, 2026).” Related benchmarks test experiment-driven iteration across “ML competitions, scientific discovery, and AI R&D (Huang et al., 2024; Chan et al., 2025; Chen et al., 2025; Wijk et al., 2025; Nathani et al., 2025), GPU kernel optimization (Ouyang et al., 2025), and paper reproduction (Starace et al., 2025).”

Search-Engine Bench “shares this validation loop but moves beyond isolated tuning or single kernels to full search-system co-design.” Its submissions must:

- rebuild or load without error;
- generalize to held-out queries under hard latency, memory, and storage limits; and
- pass artifact and trajectory compliance audits.

## Retrieval Benchmarks
Ad-hoc and zero-shot retrieval suites “measure ranking quality across web passages and diverse domains (Bajaj et al., 2016; Craswell et al., 2025; Thakur et al., 2021; Muennighoff et al., 2023).” Newer benchmarks target:

- multilingual search (Zhang et al., 2023);
- multimodal and visual documents (Wei et al., 2024; Faysse et al., 2025);
- reasoning-intensive retrieval (Su et al., 2025); and
- retrieval-augmented QA (Yang et al., 2018, 2024b).

The contrast drawn in the source is that “Conventional IR benchmarks score static models or precomputed runs designed offline by humans.” Search-Engine Bench “instead turns retrieval objectives and quality–efficiency trade-offs into executable tasks that test whether agents can build and optimize search systems under fixed resource limits.”

| Related-work line | Prior-work emphasis in the chunk | Search-Engine Bench positioning |
|---|---|---|
| Software and terminal agent benchmarks | Function generation, repository issues, freelance tasks, library construction, and containerized shell/computer-use workflows, mainly checked by binary functional-correctness tests | End-to-end search pipelines evaluated in Harbor containers on continuous quality metrics under strict runtime limits |
| Autonomous research and specialized engineering benchmarks | Experiment-driven iteration for ML competitions, scientific discovery, AI R&D, GPU kernels, and paper reproduction | Full search-system co-design beyond isolated tuning or single kernels, with rebuild, held-out generalization, hard resource limits, and compliance audits |
| Retrieval benchmarks | Ranking quality of static models or precomputed offline runs across web, multilingual, multimodal, reasoning-intensive, and QA retrieval | Executable tasks requiring agents to build and optimize search systems under fixed resource limits |

## 6 Conclusion (excerpt included in this chunk)
The chunk file continues into the opening of Section 6. It states that Search-Engine Bench comprises **47 containerized tasks** covering core search pipelines, backbone model training, and retrieval-augmented generation over heterogeneous data types, with each task separating interactive development on public validation data from private held-out verification under functional, runtime, and compliance gates.

Across **14 configurations** covering **six proprietary and eight open-weight models**, **Claude Fable 5.2 with Claude Code leads at 52.7% Score@1, the only configuration above 50%**, while **all eight open-weight models remain below 30%**. Leading proprietary agents already surpass formula-embedded reference anchors on most anchored tasks but retain headroom, especially on quality-gated efficiency and low-level vector search; open-weight models remain competitive mainly on standardized model training. Trajectory analysis identifies four bottlenecks: adapting designs to task requirements, balancing quality against runtime limits, using validation feedback reliably, and generalizing beyond small public splits.

**Covers:** Section 5 Related Work — software and terminal agent benchmarks; autonomous research and specialized engineering benchmarks; retrieval benchmarks — plus the opening of Section 6 Conclusion included in the chunk file.
