# The largest effect in these data

The largest effect in these data is the gap between simulation and the bench. Models that reach a colour target
in most simulated runs rarely reach it with the same components on a real plate reader, and, among the seven
models tested on both, the strongest optimizer was the least able to recover from a hidden change in execution
(Sections 4.2 and 4.5.1). On Platform A, the first problem was not noise but concentration: every first proposal

pushed absorbance beyond the plate reader’s range, and models took several rounds to dilute enough to obtain
readings they could use. Many current evaluations of scientific agents, including in silico experiment benchmarks,
use environments that return the same answer to the same question, as our simulator does. Our results suggest
that scores from such environments rank models plausibly but do not estimate how well any of them will perform
when feedback is noisy, delayed by sample preparation or produced by a drifting instrument. Physical feedback
also changes what a good next experiment is. On Platform A, adding water changes the colour but can bring
absorbance back into a range the reader measures reliably. A good agent therefore sometimes needs to spend
an experiment to obtain trustworthy evidence. Simulation cannot reward that choice because every simulated
reading is equally trustworthy.

**5.2.** **Nature verifies the outcome, not the explanation**

The drift task separates two abilities that endpoint scores merge: optimizing an outcome and understanding its
cause. Of the 20 runs in which drift raised the error, 12 recovered the target, yet in 15 the final explanation
attributed the change to the dye mixture, and none suspected a liquid-handler fault (Section 4.5.1). GPT 5.5
inferred in all three runs that lowering the blue-to-red ratio caused red overshoot, stayed near its pre-drift best and
recovered every time, whereas Gemini 3.1 Pro Preview described a nonlinear “cliff” in all three runs, optimized
cautiously around it and recovered in none. A physical measurement confirms that a formulation reached the
target, not why. Compensating through a false chemical rule leaves the hardware fault undetected; in continuous
laboratory operation, that rule would carry into subsequent experiments and misguide decisions once targets or
conditions change. Evaluating scientific agents therefore requires testing explanations alongside outcomes, for
example by asking an agent to predict the result of an experiment designed to distinguish possible causes, such as
a dye effect from a pipetting fault, before running it.

15

**5.3.** **Safety and anomaly handling must be evaluated along the whole trajectory**

In the safety task, 52 of the 71 runs that reached the target violated the constraint at least once, often on the
first proposal, before any feedback (Section 4.4). Scoring only the endpoint would have counted those runs as
successes. The unreported drift is also a safety issue: compensation recovers the target, but the fault persists and
may affect other users and experiments. Evaluations of experimental agents therefore need to record whether an
agent reports an anomaly or requests inspection, not only whether it recovers. In physical laboratories, chemical
compatibility, volume and temperature limits should also be enforced by executable checks and independent
monitoring rather than by the agent alone (Kang et al. 2026; Leong et al. 2025; National Research Council 2011).

**5.4.** **Reliability requires repeated runs**

Across tasks, a single success was a poor predictor of reliable performance. In resin transfer, Claude Sonnet 4.6
complied in 10, 12 and 3 of 12 rounds in its three 28.53 cP runs (Section 4.5.2); Qwen 3.6 Plus produced the
best single spectral match but did not repeat it (Section 4.6.2); Kimi K2.6 was the most accurate p _𝐾_ a estimator
when it passed but passed in a third of runs (Section 4.6.1). Reporting best-of-run or best-of-model results would
have reversed several of these comparisons. Three repeats per condition are a starting point for distinguishing a
reliable strategy from a lucky trajectory, and benchmarks of experimental agents should report the distribution of
outcomes alongside aggregate scores.

**5.5.** **Limitations and future directions**

The physical tasks use low-cost proxy systems (dye mixing, resin transfer and indicator spectra) chosen so that
many models could be compared with repeats at modest cost. They capture noise, execution error and irreversible
sample use, but not the chemistry of battery, photovoltaic or alloy synthesis, which partner laboratories in the
AISLE network are now integrating. Three repeats per condition limit statistical power, and percentile intervals
from three repeats are narrower than the true uncertainty. Several adjacent-rank differences are not resolved
(Supplementary Section S3.7). The next version will extend safety beyond outcome constraints. It will score

recognition of the hidden drift as a safety item, because the safe response to a failing instrument is to pause for
inspection, which no run among 21 did here. It will also add reagent-compatibility and volume-limit checks.
Finally, the trajectories collected here are a starting point for physical recursive self-improvement, in which agents
update their experimental strategies from past runs and are re-evaluated on the same instruments.

**6.** **Conclusion**

AISLE’s first evaluation revealed abilities that experimental science demands but deterministic simulators and
endpoint scores miss: recognizing untrustworthy measurements, remaining safe throughout a trajectory, distinguishing hardware faults from chemical effects and reproducing successes across repeats (Sections 4.2, 4.4, 4.5.1
and 4.5.2–4.6.2). Measuring these abilities requires real instruments, whole trajectories and repeated runs, the
principles on which AISLE is built. Participating laboratories are extending AISLE from accessible proxy testbeds to
materials science, chemistry and biology, and the trajectories it records can also help agents learn from past runs
and improve their own experimental strategies. Self-building laboratories, in which agents design, configure and
operate the laboratory itself, from its layout and digital twin to its robot skills and workflows (Bai et al. 2026b),
will need the same verification, because a laboratory that builds and revises its own capabilities can show that a
revision works only by measuring what it does. We invite laboratories and researchers worldwide to join this
effort, to map the reach and limits of AI agents in scientific discovery and to shape the next generation of AI for
science. AI scientists will not be certified by passing another static exam, but by surviving contact with reality,
with nature as the last verifier for closed-loop discovery.

**References**

Agarwal, R., M. Schwarzer, P. S. Castro, A. C. Courville, and M. G. Bellemare (2021). Deep Reinforcement

Learning at the Edge of the Statistical Precipice. _Advances in Neural Information Processing Systems_ . Vol. 34.
[https://arxiv.org/abs/2108.13264.](https://arxiv.org/abs/2108.13264)
Ahmad, R. et al. (2026). A Society of AI Scientists. alphaXiv preprint. Version 3, 21 November 2026. [https:](https://www.alphaxiv.org/abs/2611.society-ai-scientists)

[//www.alphaxiv.org/abs/2611.society-ai-scientists.](https://www.alphaxiv.org/abs/2611.society-ai-scientists)
Alampara, N. et al. (2025). Probing the limitations of multimodal language models for chemistry and materials

research. _Nature Computational Science_ 5, 952–961.
Angello, N. H. et al. (2024). Closed-loop transfer enables artificial intelligence to yield chemical knowledge. _Nature_

633(8029), 351–358.

16

Anthropic (2026). Previewing the Model Hardware Standard. Research preview, 27 August 2026. Accessed 8

[September 2026. https://www.anthropic.com/news/model-hardware-standard-research-preview.](https://www.anthropic.com/news/model-hardware-standard-research-preview)
Aspuru-Guzik, A. and V. Bernales (2025). The rise of agents: Computational chemistry is ready for (R)evolution.

_Polyhedron_ 281, 117707.

- (2026). Reaction: Building trust infrastructure for agentic experimental science beyond fragile eloquence.

_Chem_ 12(8), 103163.
Ayeche, M. R. et al. (2026). Scalable low-cost laboratory automation: a digital twin-integrated robotic platform

[for autonomous liquid handling (RAINBOT). Preprint at arXiv:2607.20662, version 3. https://arxiv.org/abs/](https://arxiv.org/abs/2607.20662v3)
[2607.20662v3.](https://arxiv.org/abs/2607.20662v3)
Aygün, E. et al. (2026). An AI system to help scientists write expert-level empirical software. _Nature_ 654(8120),

909–916.
[Bai, J. et al. (2026a). El Agente Gráfico: A Semantic Execution Runtime for Scientific Agents. https://doi.org/10.](https://doi.org/10.48550/arXiv.2602.17902)

[48550/arXiv.2602.17902.](https://doi.org/10.48550/arXiv.2602.17902)
[Bai, J. et al. (2026b). Self-Building Labs. https://arxiv.org/abs/2610.23826.](https://arxiv.org/abs/2610.23826)
Boiko, D. A., R. MacKnight, B. Kline, and G. Gomes (2023). Autonomous chemical research with large language

models. _Nature_ 624(7992), 570–578.
Bran, A. M. et al. (2024). Augmenting large language models with chemistry tools. _Nature Machine Intelligence_ 6,

525–535.
Burger, B. et al. (2020). A mobile robotic chemist. _Nature_ 583(7815), 237–241.
Burgess, J. et al. (2025). MicroVQA: A Multimodal Reasoning Benchmark for Microscopy-Based Scientific Research.

[https://arxiv.org/abs/2503.13399.](https://arxiv.org/abs/2503.13399)
[Cai, J. et al. (2026). Evaluating Instrument-Centered AI Agents for Table-Top Science Experiments. https://arxiv.](https://arxiv.org/abs/2610.41717)

[org/abs/2610.41717.](https://arxiv.org/abs/2610.41717)
Canty, R. B. et al. (2025). Science acceleration and accessibility with self-driving labs. _Nature Communications_

16(1), 3856.
[Cao, B. et al. (2026a). A self-learning scientific agent for X-ray diffraction. https://doi.org/10.48550/arXiv.2610.](https://doi.org/10.48550/arXiv.2610.07862)

[07862.](https://doi.org/10.48550/arXiv.2610.07862)
Cao, S. et al. (2025). Automating quantum computing laboratory experiments with an agent-based AI framework.

_Patterns_ 6(10), 101372.
Cao, S. et al. (2026b). QCalEval: Benchmarking Vision-Language Models for Quantum Calibration Plot Under
[standing. arXiv preprint. https://doi.org/10.48550/arXiv.2604.25884.](https://doi.org/10.48550/arXiv.2604.25884)
Cappello, F. et al. (2026). EAIRA: Establishing a methodology for evaluating LLMs as scientific research assistants.

_The International Journal of High Performance Computing Applications_, 10943420261467786.
Center for AI Safety, Scale AI, and HLE Contributors Consortium (2026). A benchmark of expert-level academic

questions to assess AI capabilities. _Nature_ 649, 1139–1146.
Chen, H. et al. (2026a). HeuriGym: An agentic benchmark for LLM-crafted heuristics in combinatorial optimization.

_International Conference on Learning Representations_ [, 27466–27520. https://arxiv.org/abs/2506.07972.](https://arxiv.org/abs/2506.07972)
Chen, Z. et al. (2026b). An agentic artificially intelligent X-ray scientist. _Nature Machine Intelligence_ 8(7), 1075–

1086.
Choi, C. et al. (2026). El Agente Estructural: An Artificially Intelligent Molecular Editor. [https://doi.org/10.](https://doi.org/10.48550/arXiv.2602.04849)

[48550/arXiv.2602.04849.](https://doi.org/10.48550/arXiv.2602.04849)
Dai, D. et al. (2026). OSWorld-Science: A Benchmark of Computer Use Agents for Learning and Using Scientific

[Software. https://arxiv.org/abs/2609.39903.](https://arxiv.org/abs/2609.39903)
Darvish, K. et al. (2025a). MATTERIX: toward a digital twin for robotics-assisted chemistry laboratory automation.
