[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Contents and Introduction Overview
**In one sentence:** The paper's table of contents maps Sections 1–5 plus Appendices A–G, and its opening introduction frames autonomous research as trial-and-error learning, exploration, and communication studied with the simplest fixed-prompt LLM loop using IID and Metropolis harnesses, program-distance metrics, and reward-landscape roughness.
## Key points
- The paper is organized as 5 main sections (Introduction p. 4; formalism and setup p. 9; single-agent autoresearch p. 14; multiagent autoresearch p. 26; Conclusion p. 35) plus Appendices A–G (pp. 44–123).
- Autonomous research is placed at "the intersection of post-training, inference-time compute scaling, continual learning, long-horizon memory and many other ideas," motivated by recent AI-driven discoveries in math, theoretical physics, and code optimization.
- Building an autoresearch system requires choosing (i) foundation model(s) with effort levels, (ii) harness and context-management rules, (iii) computational and time budgets, and (iv) a guard-railed progress measure to prevent cheating and reward hacking.
- The first installment studies "the simplest autoresearch system setup possible: a loop of LLM API calls with fixed rules on the prompt generation," aiming at "a standardized framework for comparing multiagent research systems."
- The IID sampling harness baseline sends the same prompt repeatedly to a memoryless API so each call is an independent draw (analogue of best-of-n / pass@t), using a plain "Direct" prompt and a "Diversity" prompt that steers away from the dominant strategy.
- Continual learning is defined as improvement within a task from accumulated in-context feedback and isolated at equal compute via the performance gap δ(C) = R̂(C) − R̂_IID(C) and compute efficiency ℓ(C) = C_IID(R̂) / C(R̂) (Eq. 1), with C = tc.
- The Metropolis harness holds the current program x_t and reward R(x_t), proposes x′ built on x_t, and accepts with p_acc = min(1, exp[(R(x′) − R(x_t))/T]), where T = 0 builds only on the best program so far and intermediate T accepts setbacks up to about T to cross reward barriers.
- Teams must be compared to a single agent at both fixed compute and fixed time via expected latency t_n(R) and cost C_n(R), plotted as latency versus compute at fixed reward, with cohorts of independent agents as the baseline for any communicating system; whether exploitation or exploration wins depends on the reward correlation length ℓ versus the single-agent step size s.

---
## Contents — full table as printed
| Section | Title | Page |
|---|---|---:|
| 1 | Introduction | 4 |
| 1.1 | Our autoresearch framework | 4 |
| 1.2 | Main findings | 7 |
| 1.3 | Takeaways for practitioners | 9 |
| 2 | Autonomous research — formalism and setup | 9 |
| 2.1 | General formulation | 9 |
| 2.2 | NK theory of autoresearch | 10 |
| 2.2.1 | Some facts about NK theory | 11 |
| 2.3 | Autoresearch tasks: algorithmic search and code optimization | 13 |
| 2.3.1 | An exemplary task: bin packing | 13 |
| 3 | Single agent autoresearch | 14 |
| 3.1 | Single-agent NK theory | 14 |
| 3.1.1 | Memoryless dynamics | 14 |
| 3.1.2 | Solvable cases of the NK theory and general two-phase dynamics | 15 |
| 3.2 | Single-agent code optimization | 18 |
| 3.2.1 | Defining distances between programs | 19 |
| 3.2.2 | Measuring the roughness of the reward landscape | 24 |
| 4 | Multiagent autoresearch | 26 |
| 4.1 | Multiagent NK theory | 27 |
| 4.2 | Multiagent code optimization | 30 |
| 4.3 | Scaling laws for multiagent compute and latency | 33 |
| 5 | Conclusion | 35 |
| A | Related works | 44 |
| B | Semantic distance for code tasks | 45 |
| B.1 | Program Descriptions, Embeddings and Similarity | 45 |
| B.2 | Bin packing benchmark | 47 |
| B.3 | Semantic distance and memory | 51 |
| B.3.1 | Semantic memory | 51 |
| B.4 | Exploring the semantic space of autoresearch programs | 52 |
| B.4.1 | Effect of the diversity prompt and temperature | 55 |
| C | Details of each autoresearch task | 55 |
| C.1–C.8 | Bin packing; Circle-packing with variable dimension; Network pruning on DINOv3; Matrix multiplication; Protein design; Function minimization; Loop lines (AtCoder Heuristic Contest 010); Fast solutions to hard Codeforces problems (each with Prompts and, where listed, memoryless IID / Metropolis harness results) | 55–111 |
| D | Measuring the roughness of the reward landscape | 112 |
| D.1–D.4 | Length scales in the NK model; Estimators; Bin packing; Other tasks | 112–116 |
| E | Pitfalls and challenges: case study with circle-packing (E.1 Circle-packing with Muse Spark 1.3) | 118 |
| F | Multiagent Communications: initial examples (F.1 NK model communications) | 119–120 |
| G | First-passage laws and Weibull scaling (G.1 The Weibull model and its explicit power laws; G.2 What can determine the shape) | 123 |

## 1 Introduction
The chunk states that "we are on the brink of automating scientific research and discovery at scale," citing "a flurry of AI-driven discoveries in math (OpenAI, 2026e,d,f,a,c,b; Anthropic, 2026b), theoretical physics (Cohen-Addad et al., 2026; von Hippel, 2026; OpenAI, 2026a) and code optimization (Romera-Paredes et al., 2024; Novikov et al., 2025; Anthropic, 2026a; Toledo et al., 2025)," following "earlier case studies of frontier models contributing to ongoing research (Bubeck et al., 2025)."

It poses the open selection questions verbatim in spirit:

> "Are there any fundamental principles that can help guide this selection? What quantitative properties (e.g. performance, compute efficiency) are predictable functions of compute or time? What are the ingredients that make an autoresearch system more likely to succeed? Should we use many independent agents working in parallel, a communicating group of agents, a single agent working for a long time, or all of the above combined?"

It adds that "autoresearch runs with large computational budgets have _already_ arrived (OpenAI, 2026e)" and that "baselines and quantities we measure can change what we conclude about performance and efficiency."

## 1.1 Our autoresearch framework
The chunk lists three main challenges of autonomous research:

- "Learning from trial-and-error (continual learning)."
- "Exploration of new directions and ideas once those currently being explored stop producing improvements."
- "Communication of promising ideas/breakthroughs between agents."

Key definitions given in this chunk:

**IID sampling harness.** "Our baseline throughout is the simplest way to use an LLM: send the same prompt to a memoryless API asking for a one-shot solution repeatedly."

**Continual learning.** Defined as "improvement within a task from accumulated in-context feedback," with the footnote that "continual learning is roughly equivalent to in-context reinforcement learning." The confound is stated as: "An agent that hill-climbs a task for _t_ steps will, in expectation, always beat a single attempt by the same agent, but for two confounded reasons," namely best-of-_t_ scaling at cost _C_ = _tc_ versus genuine improvement from feedback.

**The Metropolis harness.** "Inspired by the Metropolis–Hastings sampling algorithm (Metropolis et al., 1953). Its context holds the current program _x_t_ and its reward _R_(_x_t_)." Acceptance probability is _p_acc_ = min(1, exp[(_R_(_x′_) − _R_(_x_t_))/_T_]).

![Figure 1: Schematic of the three effects studied in this paper — continual learning vs IID on smooth vs rugged landscapes, diversity under IID sampling, and single agent vs six-agent ensemble in compute and wall-clock time.](images/source-p5-1.png)

Verbatim caption content in the chunk for Figure 1: "altitude is reward, and dotted lines mark the best reward reached. (a, b) Continual learning versus IID sampling. … (a) On a smooth landscape continual learning is very likely to win; (b) on a rugged landscape it can stall on a low peak while IID sampling can win by exploration. … (c) Diversity under IID sampling. … (d) A single agent versus an ensemble of six independent agents. … Bottom: cohort-best reward versus computational cost _C_ = _nt_ and versus wall-clock time _t_."

**Speed versus compute for agent teams.** "Since a team of agents spends compute faster than a single agent at fixed wall-clock time, it must always be carefully compared with a single agent both at fixed compute and at fixed time."

**Distances between ideas.** "_semantic_ _distance_ compares embeddings of several natural-language descriptions of how each solution works (Equations (19) and (20)); … _behavioral_ _distance_ is the fraction of fixed probe inputs on which two programs act differently (Equation (23))."

**Exploration, diversity, and memory.** "Agents show strong preferences for which strategies to try and subsequently anchor on them (Figure 7)." Correlations between programs at time _t_ + _τ_ and time _t_ "rapidly decay" on smooth landscapes (continual learning "generally effective") and "extend to long times" on rugged landscapes ("the diversity afforded by a multiagent team is essential").

**Roughness of the reward landscape.** "We measure the reward correlation between pairs of programs, which decays with their distance over a _correlation_ _length_ _ℓ_ (Section 3.2.2). Comparing _ℓ_ with the step size _s_ that a single agent takes tells us how…" — the chunk ends mid-sentence here, so no further claim from this chunk is recorded.

**Covers:** Contents (pp. 2–3) and Section 1 through Section 1.1 up to the cut-off mid-sentence on correlation length ℓ vs step size s (p. 4 through p. 6 break).
