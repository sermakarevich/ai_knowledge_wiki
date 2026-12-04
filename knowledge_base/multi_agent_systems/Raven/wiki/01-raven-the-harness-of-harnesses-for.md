> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Raven: The Harness of Harnesses for Composable Agentic Intelligence
**In one sentence:** Raven (EverMind AI, open source) automatically builds and evolves modular model–harness pairs and orchestrates them through a Host Agent, with a theory of sufficient conditions for composition to widen reliable task coverage and results that beat the strongest baselines on orchestration, research, coding, design and on-call tasks.

## Key points
- Two challenges motivate the work: growing harness complexity makes manual design hard to scale, and tight coupling to a domain limits the generality of one harness.
- The central question shifts from "how to engineer a stronger harness for one domain" to "how to autonomously construct specialized harnesses, improve them through experience, and orchestrate them across domains".
- Raven treats each executable model–harness pair as a composable unit of intelligence, supporting an "All-Domain Collaboration Network".
- The Host Agent decomposes goals, matches subtasks to specialized agents, coordinates execution dependencies and integrates results; a host archive and EverOS preserve experience, and Skill Forge turns it into reusable procedures.
- The theory gives sufficient conditions for composition to expand reliable task coverage beyond the individual agents under a shared resource budget.
- Multi-agent orchestration (Qwen3.8-27B): Node F1 0.923 vs 0.776 (+0.147), Edge F1 0.812 vs 0.744 (+0.068), Partial Order Accuracy 0.950 vs 0.780 (+0.170), Exact Match Rate 0.711 vs 0.607 (+0.104).
- Raven-Code gains: SWE-Refactor 16.5 vs 7.0 (+9.5), SWE-bench Pro 54.4 vs 52.4 (+2.0 pp); Raven-Oncall reaches 82.35% success at $5.10 per case vs 64.71% at $13.60 (+17.6 pp success, 62.5% lower cost).
- The paper has 9 sections plus appendices A–D (theory details, method details, evaluation details, author list).

---

## Abstract
AI agents are moving "beyond isolated, domain-specific tasks toward long-horizon, cross-domain workflows". Raven is "an open-source multi-agent ecosystem that automatically constructs and evolves modular harnesses for specific models and domains". Components: Host Agent (decompose, match, coordinate, integrate), host archive and EverOS (experience across tasks), Skill Forge (experience as reusable procedures). Code: https://github.com/EverMind-AI/Raven. Preprint arXiv:2609.33439v1 [cs.AI], 27 Sep 2026.

## Figure 1: performance overview
Scores are compared against the strongest reported comparator per backbone and metric; data as of 2026-09-25.

**(a) Multi-agent orchestration** (0–1 scale, higher is better)

| Backbone | Metric | Raven | Best Baseline | Gain |
|---|---|---|---|---|
| Qwen3.8-27B | Node F1 | 0.923 | 0.776 | +0.147 |
| Qwen3.8-27B | Edge F1 | 0.812 | 0.744 | +0.068 |
| Qwen3.8-27B | Partial Order Accuracy | 0.950 | 0.780 | +0.170 |
| Qwen3.8-27B | Exact Match Rate | 0.711 | 0.607 | +0.104 |
| DeepSeek-V4-Flash-0731 | Node F1 | 0.963 | 0.854 | +0.109 |
| DeepSeek-V4-Flash-0731 | Edge F1 | 0.897 | 0.813 | +0.084 |
| DeepSeek-V4-Flash-0731 | Partial Order Accuracy | 0.918 | 0.844 | +0.074 |
| DeepSeek-V4-Flash-0731 | Exact Match Rate | 0.867 | 0.762 | +0.105 |

**(b) Raven-Research** (DeepResearch Mixed accuracy %; the figure notes historical observations have answer exposure and unequal containment settings)

| Backbone | Best Baseline | Raven | Gain |
|---|---|---|---|
| Qwen3.6-35B-A3B | 49.7 | 56.3 | +6.6 pp |
| Qwen3.5-397B-A17B | 56.0 | 59.3 | +3.3 pp |
| DeepSeek-V4-Flash | 68.9 | 76.5 | +7.6 pp |

**(c) Raven-Code** (original benchmark metrics)

| Benchmark / backbone | Best Baseline | Raven | Gain |
|---|---|---|---|
| SWE-bench Pro, Qwen3.8-27B (resolved) | 52.4 | 54.4 | +2.0 pp |
| SWE-bench Verified, DeepSeek-V4-Flash (resolved) | 90.4 | 91.0 | +0.6 pp |
| WorkBuddy-Code, DeepSeek-V4-Flash (reward) | 76.7 | 78.1 | +1.4 pp |
| SWE-Refactor, DeepSeek-V4-Flash (mean score) | 7.0 | 16.5 | +9.5 |

**(d) Raven-Design** (Claude Opus 5; Dashboard and SVG are ArtifactsBench tasks; native score definitions)

| Benchmark | Best Baseline | Raven | Gain |
|---|---|---|---|
| PresentBench | 78.3 | 80.2 | +1.9 |
| ArtifactsBench Dashboard | 64.4 | 66.3 | +1.9 |
| ArtifactsBench SVG | 83.4 | 86.2 | +2.8 |
| GDPval | 89.2 | 91.9 | +2.7 |

**(e) Raven-Oncall** (AI4S internal evaluation, Claude Opus 5, same backbone)

| System | Success rate | Mean cost per case |
|---|---|---|
| Raven-Oncall | 82.35% | $5.10 |
| Best Baseline | 64.71% | $13.60 |

Raven-Oncall gives +17.6 pp success and 62.5% lower cost.

## Contents (paper map)
1. Introduction (p.4)
2. Theory (p.6): harnessed agents and task-relative capabilities; resource limits and scope of composition; host-mediated harness composition; reliability of composed execution; capabilities beyond individual agents; reliable task-family coverage.
3. Multi-Agent Collaboration (p.13): task decomposition and orchestration; host-mediated graph execution; multi-agent memory flow; shared group memory.
4. Agent Harness Self-Evolution (p.24): modular harness design; diagnosis-driven evolution; harness gene bank and recombination; gated screening and selection.
5. Memory System (p.29): episodic trace formation; semantic consolidation; reconstructive retrieval; user context assembly; agent experience and cross-session reuse.
6. Skill Forge (p.34): curated skill catalog; task-aware retrieval and selection; experience-driven skill self-evolution.
7. Evaluation (p.40): multi-agent orchestration benchmark, metrics, setup, results; harness self-evolution; Raven-Research; Raven-Code; Raven-Design; Raven-Oncall; skill retrieval and reuse.
8. Related Work (p.56); 9. Conclusion and Future Work (p.59).
- Appendices: A Additional Theory Details (p.65), B Method Implementation Details (p.73), C Evaluation Details (p.77), D Author List (p.82).

**Covers:** Title page, abstract, Figure 1 and table of contents (pp. 1–3)
