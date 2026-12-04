> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Model Capability

**In one sentence:** Beam is Reflection's first open-weight model (501B-parameter sparse MoE, 23B active) that pairs competitive coding and agentic scores with much lower inference compute, thanks to 23.8T tokens of pretraining and a very large, stable, asynchronous RL run.

## Key points
- Beam is a sparse Mixture-of-Experts model with 501B total and 23B active parameters, built for coding, reasoning and agentic workloads.
- It was pretrained on 23.8 trillion curated tokens from the web and proprietary licensed datasets, matching or beating similar-sized open base models.
- The RL run generated over 100 million rollouts on 10.5K NVIDIA GB300 GPUs over 4 weeks, with 256K max context, about 1.3 billion sandboxes and one million environments; scores kept improving with no plateau.
- Beam is competitive with GLM 5.2, approaches Qwen 3.8-Max on coding/agentic tasks, and trails Kimi K3 on raw capability; its edge is efficiency, with reasoning scores comparable to GLM-5.2 at 3–4× less inference compute.
- New algorithms keep fully asynchronous RL stable even with data a day old (107 weight versions behind the current policy).
- A controllable length penalty taught the model to reason with fewer tokens first, then to spend more tokens usefully; users set this with a reasoning effort parameter.
- RL transferred to untrained skills: browsing improved without browsing tasks in the mix, and Beam learned to query other LLMs and use OCR APIs.
- Weights, technical report and model card are promised later in the month; Beam is in final red-teaming and evaluation, with early-access sign-up open.

---

## Announcement
Beam is Reflection's first open-weight model: sparse MoE, 501 billion total parameters, 23 billion active. Pretraining used 23.8T tokens from the web and proprietary licensed data. The RL run: over 100 million rollouts, 10.5K NVIDIA GB300 GPUs, 4 weeks. Result: "competitive open-weight performance with frontier inference compute efficiency." Beam is "undergoing final red-teaming and evaluations"; weights, technical report, model card and developer artifacts are due "later this month."

## Model Capability
Beam "advances the Western open-weight frontier and is competitive with larger open models like GLM 5.2 and approaching Qwen 3.8-Max on coding and agentic tasks. Where frontier open models like Kimi K3 remain ahead on raw capability, Beam's advantage is efficiency at inference time." NR = not reported.

Columns: Beam / Inkling / Nemotron 3 Ultra / GLM 5.2 / GLM 5.3 / Kimi K3 / Qwen 3.8 Max / DeepSeek V4.1 Flash.

### Agentic coding / terminal
| Benchmark | Beam | Inkling | Nemotron 3 Ultra | GLM 5.2 | GLM 5.3 | Kimi K3 | Qwen 3.8 Max | DeepSeek V4.1 Flash |
|---|---|---|---|---|---|---|---|---|
| DeepSWE v1.1 | 44.4 | NR | NR | 44.0 | 61.0 | 68.0 | 51.0 | 74.2 |
| SWE Bench Pro v2-Hard | 77.2 | 56.9 | NR | NR | 84.3 | 88.2 | NR | NR |
| SWE Bench Pro v1 | 65.5 | 54.3 | 46.4 | 62.1 | NR | NR | 67.7 | NR |
| Terminal Bench v2.1 | 80.1 | 63.8 | 56.4 | 81.0 | 88.2 | 88.3 | 86.6 | 90.6 |
| SWE Atlas Codebase QnA | 34.6 | NR | NR | NR | 61.0 | 68.0 | NR | NR |
| SWEBench Multilingual | 78.0 | NR | 67.7 | NR | NR | NR | NR | NR |
| SWEBench Verified | 80.9 | 77.6 | 70.7 | NR | NR | NR | NR | NR |

### Reasoning
| Benchmark | Beam | Inkling | Nemotron 3 Ultra | GLM 5.2 | GLM 5.3 | Kimi K3 | Qwen 3.8 Max | DeepSeek V4.1 Flash |
|---|---|---|---|---|---|---|---|---|
| AIME 2026 | 97.8 | 97.1 | NR | 99.2 | NR | NR | NR | NR |
| HLE no tools | 36.2 | 29.7 | 26.7 | 40.5 | 42.3 | 46.9 | 43.6 | 39.1 |
| SciCode | 49.7 | 46.1 | 44.6 | NR | 59.0 | 58.7 | 52.1 | 52.0 |
| CriPT AA | 16.3 | 5.4 | 3.1 | 20.9 | 19.1 | 23.4 | 20.0 | 14.3 |
| GPQA Diamond | 90.5 | 87.2 | 87 | 91.2 | 91.7 | 93.5 | 92.6 | 90.9 |

### Tool calling / search
| Benchmark | Beam | Inkling | Nemotron 3 Ultra | GLM 5.2 | GLM 5.3 | Kimi K3 | Qwen 3.8 Max | DeepSeek V4.1 Flash |
|---|---|---|---|---|---|---|---|---|
| AutomationBench public | 37.0 | NR | NR | 26.2 | 48.2 | 46.7 | 39.8 | 54.8 |
| MCP Atlas | 78.7 | 76.0 | 63.1 | 77.8 | 84.2 | 82.3 | 84.5 | NR |
| tau3 banking | 38.0 | 25.0 | 22.6 | 37.1 | NR | 37.1 | 55.2 | NR |
| BrowseComp w/ context management | 77.4 | 77.1 | 44.4 | NR | NR | 91.2 | NR | NR |
| DeepSearchQA w/ context management | 80.1 | NR | NR | NR | NR | 95.0 | NR | NR |

The source text is ambiguous for some rows (e.g. tau3 banking, where one value was fused with the model label in the extraction); values above follow the extracted order.

### General capabilities
| Benchmark | Beam | Inkling | Nemotron 3 Ultra | GLM 5.2 | GLM 5.3 | Kimi K3 | Qwen 3.8 Max | DeepSeek V4.1 Flash |
|---|---|---|---|---|---|---|---|---|
| AA-LCR | 79.3 | 77.3 | 79.3 | 78.3 | 79.7 | 88.7 | 80.3 | 84.0 |
| LongBench v2 | 65.5 | NR | 61.9 | 64.0 | NR | NR | 66.3 | NR |
| IFBench | 79.7 | 79.8 | 81.7 | 73.3 | NR | NR | 82.8 | NR |
| AA Omniscience (index), public split only (own results) | 13.0 | 14.2 | 8.6 | NR | 22.6 | NR | NR | 6.6 |

### Efficiency
"Beam pairs coding and agentic capabilities with highly efficient reasoning. On advanced reasoning benchmarks, it achieves scores comparable to GLM-5.2 while using 3–4× less inference compute." The gap is larger against 2T+ parameter models like Qwen 3.8-Max. The claim: "more intelligence per token," lower cost, a "powerful workhorse model for enterprise coding and agentic workloads."

**Figure 2** (DeepSWE, HLE, Terminal Bench 2.1): efficiency in FLOPs and token count. Method: FLOPs ≈ 2 × active parameters × mean generated tokens per attempt (reasoning plus answer); MoE models use activated parameters. Excludes prompt prefill, context-dependent attention and serving overhead, so it is an approximate comparison, not measured cost. Other models' evals come from Artificial Analysis and DataCurve.

## High-Compute Reinforcement Learning
- Scaling RL allows broader exploration of strategies; longer rollouts support multi-step reasoning, tool use and adaptation to feedback.
- Scale: 10.5K GB300 GPUs, four weeks, 100M+ rollouts, 256K max context, ~1.3 billion sandboxes for training and grading, one million coding, agentic and STEM environments. "We believe this is one of the largest scale RL runs conducted by any open lab to date." Capabilities kept improving "with no sign of a plateau."
- **Figure 3:** Terminal-Bench 2.1, HLE and DeepSWE vs cumulative rollouts for Beam's reasoning expert (80M of the 100M+ rollouts). Comparison: Inkling trained on 30M rollouts, MiMo on 753K.
- Asynchronous policy gradients: long rollouts contain tokens from several checkpoints, so early tokens become stale; train/inference numerical mismatch adds to this. New algorithms plus reduced mismatch allow stable fully asynchronous RL "even when learning from interactions generated more than a day earlier."
- **Figure 4:** with one-day staleness, 107 weight versions behind the current policy, numerics stay stable.

## Learning to reason efficiently
- A controllable length penalty rewards successful solutions and discourages unnecessary tokens.
- Early in RL, performance rose while completion lengths fell; later, as agentic skills grew, lengths rose again with further gains. RL improved the capability/token-usage tradeoff throughout.
- **Figure 5:** DeepSWE scores, each point a reasoning effort. The Pareto frontier first contracts (token efficiency), then higher efforts expand outward.
- The reasoning effort parameter: lower settings give shorter responses, higher settings allow longer reasoning for demanding tasks.

## How behavior generalizes with RL
- While training on reasoning, software engineering and terminal tasks, browsing improved consistently despite no browsing tasks in the RL mix.
- With web access, Beam organically learned to search for and query other LLMs and to use OCR APIs to read documents.
- Beam is text-only but can use other modalities when represented as text.

### Demos
| Demo | What Beam did |
|---|---|
| Astronaut Free-Fall Game | Built a 3D p5.js game: astronaut falls toward Earth, dodges or destroys asteroids with "beams"; reasoned about visuals in text. |
| Land/Water Generalization | Fixed 180×90 grid (longitudes -179° to 179°, latitudes -89° to 89°, 16,200 points): 95.5% coverage right, between Opus 5 (92.5%) and Fable 5 (97.8%). |
| NYC Subway Live Map | Used public MTA data: searched docs, checked authentication, found geometries, animated trains between stations, built frontend and backend, kept server running. |
| Fine-tuning Notebook | In OpenCode with Unsloth, wrote a Text2SQL fine-tuning notebook for the latest, smallest Gemma-4 (out of distribution); raised Gemma's held-out accuracy by 66.5%. |

**Covers:** the whole chunk "Model Capability" (announcement, benchmark figure and tables, efficiency Figure 2, High-Compute RL with Figures 3–4, Learning to reason efficiently with Figure 5, How behavior generalizes with RL and demos; page 01 of 04).
