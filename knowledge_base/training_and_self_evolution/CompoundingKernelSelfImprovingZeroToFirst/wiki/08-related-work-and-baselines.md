[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Related Work and Baselines (incl. KernelFalcon)
**In one sentence:** This chunk is the paper's reference list entries [36]–[59], its notation table, and the start of Appendix A on measurement and calibration (timing protocol, unlocked-clock host factor, and scoring/reward definitions).
## Key points
- [36] Laura Wang et al., KernelFalcon: Autonomous GPU kernel generation via deep agents, PyTorch Blog, November 2025, with code at https://github.com/meta-pytorch/KernelAgent.
- Cited kernel-generation baselines include [37] K-Search (2026), [38] CAKE: Compiler-Agent Co-Design for Frontier Kernel Evolution (2026), [39] Agentic Kernel Optimization (2026), [48] AdaExplore (2026), [57] SpecGen (2026), [58] Speed-of-Light Guidance DSL work (2026), and [59] ModelBlaster (2026).
- Cited evolution / open-endedness lineage includes [40] FunSearch in Nature (2024), [41] AlphaEvolve (2025), [42] OpenEvolve (2025), [43] ShinkaEvolve (2025), [44] Darwin Gödel Machine (2025), [45] novelty search (2011), [46] POET (2019), and [47] open-endedness for ASI (2024).
- Timing protocol in Appendix A: every candidate is timed with the benchmark's own harness on B200 pods — 10 warm-up and 50 timed iterations, L2 cache flushed and inputs cloned before each iteration, in an isolated process; correct only if it passes on every workload, and a partial run counts as failure.
- Each timed run holds its GPU alone under a per-GPU lock (Appendix H); pods run the SM clock unlocked (§3.4), so local timings read fast and local SOL reads high.
- Over all 235 final kernels (as of 2026-11-10), pod-timed geomean speedup over the official baseline is 5.30× versus site-basis 4.47× (§4.2); the host factor (site latency divided by local latency for the same kernel) varies by kernel, so a single factor is only a first approximation.
- Calibration is for people only: agents never see the host factor, the estimate, or any official score, and search optimizes raw local measurements; each calibration rule was written down before reading the site results it was tested on and adopted only if it passed.
- Scoring: site computes per-workload score S_w(k) (§2), apparently capping each workload at 1 with unsolved problems counting 0 toward a board mean; the authors' implementation matched a real site result to four decimals (0.99715 vs 0.997192); agents maximized official-baseline speedup R(k) (§3.4) with SOL shown only as context, and a late-run site-style score is the arithmetic mean over workloads of min(1, S_w(k)) from local t_k plus published t_b and t_sol.
---
## References [36]–[59]
**Covers:** refs [36]–[59], pp. 21–22

| Ref | Citation as given in chunk |
|---|---|
| [36] | Laura Wang et al. KernelFalcon: Autonomous GPU kernel generation via deep agents. https://pytorch.org/blog/kernelfalcon-autonomous-gpu-kernel-generation-via-deep-agents/, 2025. PyTorch Blog, November 2025. Code: https://github.com/meta-pytorch/KernelAgent. |
| [37] | Shiyi Cao, Ziming Mao, Joseph E. Gonzalez, and Ion Stoica. K-Search: LLM Kernel Generation via Co-Evolving Intrinsic World Model, 2026. URL https://arxiv.org/abs/2602.19128. |
| [38] | Zihao Ye, Yingyi Huang, Hongyi Jin, Bohan Hou, Junru Shao, Zhongming Yu, Jinqi Chen, Meghan Cowan, Shiyi Cao, Shanli Xing, Hanfeng Chen, Vinod Grover, Tianqi Chen, and Luis Ceze. CAKE: Compiler-Agent Co-Design for Frontier Kernel Evolution, 2026. URL https://arxiv.org/abs/2608.12629. |
| [39] | Mao Luo, Hongbin Li, Feng Lin, Hanling Yi, and Zhe Huang. Agentic Kernel Optimization: Generating State-of-the-Art GPU Kernels Without Hand-Written CUDA, 2026. URL https://arxiv.org/abs/2608.14560. |
| [40] | Bernardino Romera-Paredes et al. Mathematical discoveries from program search with large language models. Nature, 625(7995):468–475, 2024. doi: 10.1038/s41586-023-06924-6. |
| [41] | Alexander Novikov et al. AlphaEvolve: A coding agent for scientific and algorithmic discovery, 2025. URL https://arxiv.org/abs/2506.13131. |
| [42] | OpenEvolve contributors. OpenEvolve: Open-source implementation of AlphaEvolve. https://github.com/algorithmicsuperintelligence/openevolve, 2025. Software repository. |
| [43] | Robert Tjarko Lange, Yuki Imajuku, and Edoardo Cetin. ShinkaEvolve: Towards Open-Ended And Sample-Efficient Program Evolution, 2025. URL https://arxiv.org/abs/2509.19349. |
| [44] | Jenny Zhang, Shengran Hu, Cong Lu, Robert Lange, and Jeff Clune. Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents, 2025. URL https://arxiv.org/abs/2505.22954. |
| [45] | Joel Lehman and Kenneth O. Stanley. Abandoning objectives: Evolution through the search for novelty alone. Evolutionary Computation, 19(2):189–223, 2011. doi: 10.1162/EVCO_a_00025. |
| [46] | Rui Wang, Joel Lehman, Jeff Clune, and Kenneth O. Stanley. Paired Open-Ended Trailblazer (POET): Endlessly Generating Increasingly Complex and Diverse Learning Environments and Their Solutions, 2019. URL https://arxiv.org/abs/1901.01753. |
| [47] | Edward Hughes et al. Open-Endedness is Essential for Artificial Superhuman Intelligence, 2024. URL https://arxiv.org/abs/2406.04268. |
| [48] | Weihua Du et al. AdaExplore: Failure-Driven Adaptation and Diversity-Preserving Search for Efficient Kernel Generation, 2026. URL https://arxiv.org/abs/2604.16625. |
| [49] | Jenny Zhang et al. Hyperagents, 2026. URL https://arxiv.org/abs/2603.19461. |
| [50] | Shu Liu et al. EvoX: Meta-Evolution for Automated Discovery, 2026. URL https://arxiv.org/abs/2602.23413. |
| [51] | Tong Zheng et al. Dream-RSI: Recursive Self-Improvement through Evolving Worlds, 2026. URL https://arxiv.org/abs/2609.14858. |
| [52] | Shiyi Cao, Ziming Mao, Dacheng Li, Joseph E. Gonzalez, and Ion Stoica. Evolving Agent Teams, 2026. URL https://arxiv.org/abs/2610.36848. |
| [53] | Minghao Yan et al. PACEvolve: Enabling Progress-Aware Consistent Evolution, 2026. URL https://arxiv.org/abs/2601.10657. |
| [54] | Bradley Brown et al. Large Language Monkeys: Scaling Inference Compute with Repeated Sampling, 2024. URL https://arxiv.org/abs/2407.21787. |
| [55] | Charlie Snell, Jaehoon Lee, Kelvin Xu, and Aviral Kumar. Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters, 2024. URL https://arxiv.org/abs/2408.03314. |
| [56] | Junlin Wang, Haozhe Chen, Ang Li, Rahul Chalamala, and Zhuang Liu. Test-Time Compute Scales Better with Parallel Agent Teams, 2026. URL https://arxiv.org/abs/2611.09798. |
| [57] | Jihu Guo et al. SpecGen: Accelerating Agentic Kernel Optimization with Speculative Generation, 2026. URL https://arxiv.org/abs/2606.17518. |
| [58] | Siva Kumar Sastry Hari, Vignesh Balaji, Sana Damani, Qijing Huang, and Christos Kozyrakis. Improving Efficiency of GPU Kernel Optimization Agents using a Domain-Specific Language and Speed-of-Light Guidance, 2026. URL https://arxiv.org/abs/2603.29010. |
| [59] | Shengjun Kris Dong et al. ModelBlaster: Closing the Performance Gap through Learning-Augmented Agents Across Models, Kernels and Hardware Backends, 2026. URL https://arxiv.org/abs/2611.04104. |

## Notation table
**Covers:** Notation section, p. 23

| Symbol | Meaning | Defined in |
|---|---|---|
| w, W | a workload (one input shape); the problem's set of workloads | §2 |
| k, t_k(w) | a kernel; its measured time on workload w | §2 |
| t_b(w), t_sol(w) | published time of the benchmark's baseline on w; speed-of-light bound on w | §2 |
| S_w(k) | SOL score of kernel k on workload w | §2, Appendix A |
| R(k) | reward: geometric-mean speedup of k over t_b on W | §3.4, Appendix A |
| A | the problem's archive of correct kernels (one per run) | §3.1, §3.2 |
| p, ⊥ | a parent node; "none" (as a parent, it opens a new root) | §3.1 |
| d, D | one direction for a child; a list of directions | §3.1, Algorithm C2 |
| π_LLM (written π in Algorithm C2) | the controller LLM's choice given the archive | §3.1 |
| Child(p,d), k′ | a child session started from p with direction d; the kernel it writes | §3.1 |
| P, r | a problem; a run | Appendix C |
| n, spd(n) | an archive node; its measured speedup over t_b | Appendix C |
| N | a child's cap on correct candidates (1 in the final run) | Appendix C |
| B, T, slots | backstop budget; deadline; child slots | Algorithm C2 |
| UCB(n), c | the tree arm's node score; its constant (0.7) | Appendix C |
| best, visits(n) | top speedup among live nodes; number of children of n | Appendix C |
| ω, ω_0, ω_min, γ | the tree's width per round, start width, minimum width; width decay | Algorithm C3 |
| m, g | pruning margin; grace (children a node gets before it can be pruned) | Algorithm C3 |

## Appendix A: Measurement and Calibration
**Covers:** Appendix A (Timing protocol; Clocks; Calibration; Score; Reward and aggregation)

- Timing protocol: "Every candidate is timed with the benchmark's own harness on our B200 pods: 10 warm-up and 50 timed iterations, the L2 cache flushed and the inputs cloned before each iteration, in an isolated process. A candidate is correct only if it passes on every workload, and a partial run counts as a failure. Each timed run holds its GPU alone under a per-GPU lock (Appendix H)."
- Clocks: "Our pods run the SM clock unlocked (§3.4), so local timings read fast and local SOL reads high." Host factor defined as "the site's latency divided by ours, for the same kernel."
- "Over all 235 final kernels (as of 2026-11-10), the pod-timed geomean speedup over the official baseline is 5.30×, against the site-basis 4.47× of §4.2 (there, L1, L2 and Quantization are site-timed and FlashInfer-Bench is timed locally). The host factor varies by kernel, so a single factor is only a first approximation."
- "Calibration is for people only. People use a calibrated estimate of the site score to choose what to send. The agents never see the host factor, the estimate or any official score; the search optimizes raw local measurements. Each calibration rule was written down before we read the site results it was tested on, and was adopted only if it passed."
- Score: "For each workload w the site computes the score S_w(k) of §2. Judging from its results, the site caps each workload at 1, and a board's mean counts an unsolved problem as 0. Our implementation matched a real site result to four decimals (0.99715 against 0.997192)."
- Reward and aggregation: "Before the final run and for most of it, the agents maximized the official-baseline speedup R(k) of §3.4. The SOL score was shown only as context and ranked nothing." The late-run site-style ranking score is "the arithmetic mean over workloads of min(1, S_w(k)), computed from our own t_k and the published t_b and t_sol. No official score of our kernels enters either version."
- Aggregation convention: "Speedups in this report are geometric means over problems; SOL scores are arithmetic means; we report medians where a distribution matters and do not report per-class correction factors."
