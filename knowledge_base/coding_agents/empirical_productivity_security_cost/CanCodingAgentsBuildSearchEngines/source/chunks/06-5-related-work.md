# **5 Related Work**

### **5 Related Work**


In this section, we review related work from three aspects: software and terminal agent benchmarks,
autonomous research and specialized engineering benchmarks, and retrieval benchmarks.


**Software and Terminal Agent Benchmarks.** Coding benchmarks have progressed from function generation (Chen
et al., 2021; Jain et al., 2025) to repository issues, freelance tasks, and library construction (Jimenez et al., 2024;
Miserendino et al., 2025; Zhao et al., 2025), while shell and computer-use suites test multi-step containerized
workflows (Yang et al., 2023; Liu et al., 2024a; Xie et al., 2024; Merrill et al., 2026). Both mainly check
functional correctness via binary tests. Search-Engine Bench uses Harbor’s container execution to evaluate
end-to-end search pipelines and models on continuous quality metrics under strict runtime limits.


**Autonomous Research and Specialized Engineering Benchmarks.** Recent agentic systems apply coding agents to
autonomous research, algorithm evolution, and model training (Lu et al., 2024; Novikov et al., 2025; Karpathy,
2026). Related benchmarks test experiment-driven iteration across ML competitions, scientific discovery, and
AI R&D (Huang et al., 2024; Chan et al., 2025; Chen et al., 2025; Wijk et al., 2025; Nathani et al., 2025),
GPU kernel optimization (Ouyang et al., 2025), and paper reproduction (Starace et al., 2025). Search-Engine
Bench shares this validation loop but moves beyond isolated tuning or single kernels to full search-system
co-design: submissions must rebuild or load without error, generalize to held-out queries under hard latency,
memory, and storage limits, and pass artifact and trajectory compliance audits.


**Retrieval Benchmarks.** Ad-hoc and zero-shot retrieval suites measure ranking quality across web passages and
diverse domains (Bajaj et al., 2016; Craswell et al., 2025; Thakur et al., 2021; Muennighoff et al., 2023), while
newer benchmarks target multilingual search (Zhang et al., 2023), multimodal and visual documents (Wei
et al., 2024; Faysse et al., 2025), reasoning-intensive retrieval (Su et al., 2025), and retrieval-augmented
QA (Yang et al., 2018, 2024b). Conventional IR benchmarks score static models or precomputed runs designed
offline by humans. Search-Engine Bench instead turns retrieval objectives and quality–efficiency trade-offs into
executable tasks that test whether agents can build and optimize search systems under fixed resource limits.





### **6 Conclusion**


We introduced Search-Engine Bench, a benchmark of 47 containerized tasks for evaluating whether coding

agents can autonomously build and optimize search engines across core search pipelines, backbone model
training, and retrieval-augmented generation over heterogeneous data types. Each task isolates interactive
development on public validation data from private held-out verification under functional, runtime, and
compliance gates. Across 14 configurations covering six proprietary and eight open-weight models, Claude
Fable 5.2 with Claude Code leads at 52.7% Score@1, the only configuration above 50%, while all eight openweight models remain below 30%. Leading proprietary agents already surpass formula-embedded reference
anchors on most anchored tasks yet retain substantial optimization headroom, especially on quality-gated
efficiency and low-level vector search, whereas open-weight models remain competitive mainly on standardized
model training. Trajectory analysis further identifies four recurring bottlenecks in adapting designs to task
requirements, balancing quality against runtime limits, using validation feedback reliably, and generalizing
beyond small public splits. We release all benchmark data and the containerized evaluation toolkit to support
community contributions and advance autonomous search engine development.


12
