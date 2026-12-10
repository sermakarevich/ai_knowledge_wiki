---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: CompoundingKernel: Self-Improving from Zero to First

### Q1. What is CompoundingKernel and what did it achieve as of 2026-11-11?
> [!tip]- Answer
> CompoundingKernel is a self-improving agent system that writes GPU kernels by search starting from only each problem's PyTorch definition, with no reference kernels or official scores in the search. As of 2026-11-11 its kernels rank #1 on the public L1, L2 and Quantization boards of SOL-ExecBench on NVIDIA B200, holding L1 since 2026-10-27 apart from a short loss on 2026-11-07. See [[wiki/01-overview-self-improving-from-zero-to-first|Overview: Self-Improving from Zero to First]].

### Q2. How is the per-problem search organized into four loops?
> [!tip]- Answer
> Each problem gets one search with four loops: parallel child agents each write one change timed on a B200, an LLM controller picks a parent or new design from an out-of-model archive, agents fix the harness at warm restarts with the archive kept, and people decide what to send. Official scores and public standings never enter loops 1 and 2; people use them outside the loop to choose sends and place compute. See [[wiki/02-per-problem-search-setup|Per-Problem Search Setup: Four Loops, One Search per Problem]].

### Q3. What expansion policy does the controller use and what is the local reward?
> [!tip]- Answer
> The controller may expand any archive node along parent links, not only the current best, so a slower but structurally promising kernel can serve as a stepping stone. The reward for a correct kernel is the geometric-mean speedup over the published baseline, measured with the team's own B200 timings, while official scores and clock calibration stay hidden from agents. See [[wiki/03-controller-expansion-policy|Controller expansion policy, local reward, and checks outside the model]].

### Q4. What were the headline SOL-ExecBench results as of 2026-11-11?
> [!tip]- Answer
> The run ranked #1 on the public L1 (0.823339), L2 (0.819260) and Quantization (0.909670) boards, with all 235 problems site-verified correct and 89 of 209 public-board problems at per-problem #1 (193 in the top 10). Kernels ran 4.40× faster than the benchmark baseline (geometric mean; median 3.78%), with most gains early: 73–85% of each board's rise came in the first 15% of run time. See [[wiki/04-benchmark-results-sol-execbench|Benchmark Results on SOL-ExecBench]].

### Q5. What did the warm restart change and what did the search-design A/B tests find?
> [!tip]- Answer
> One bundled warm restart raised evaluated candidates per hour 3.6× and cut GPU-lock time per scored candidate 71%, though the bundled changes were not split apart. At equal 24 h wall time the LLM controller beat a coded UCB-style tree on 35 of 38 paired problems by making 2.4× as many correct attempts, while making optional references mandatory raised their use 4.3× with no measured lift (geomean ratio 0.981). See [[wiki/05-restarts-and-efficiency-ablation|Restarts, Efficiency Fixes, and Search-Design Findings]].

### Q6. Why does the paper argue a node's slow speed poorly predicts its value as a parent?
> [!tip]- Answer
> A third of final-best kernels (75 of 235) were built at some step on a parent running below 0.9× the problem's best at that moment. Examples include Quant/030's dip through a 1.52× CuTe rewrite that later reached 13.97×, and grafted lagging lines in L2/043 and L1/065 that became the base of 86–97% of later nodes. See [[wiki/06-lineage-where-best-kernels-come-from|Where Best Kernels Come From: A Third Built Below Final-Best]].

### Q7. What are the key limits on what the headline claims prove?
> [!tip]- Answer
> The evidence is scoped to one benchmark (SOL-ExecBench on B200), one model (Claude Opus 5.5 as every agent), and one cold-started final run plus separate A/B runs. Correctness rests on outside-model testing rather than proof since no examined formal tool modeled Blackwell async tensor-core ops, and headline numbers carry as-of times with people choosing sends and child slots from public standings. See [[wiki/07-limitations|Limitations]].

### Q8. What baselines and timing protocol sit behind the related-work chunk?
> [!tip]- Answer
> Cited kernel baselines include KernelFalcon, K-Search, CAKE, Agentic Kernel Optimization, AdaExplore, SpecGen and ModelBlaster, with an evolution lineage from FunSearch and AlphaEvolve through novelty search and POET. Every candidate is timed with the benchmark's own harness on B200 pods (10 warm-up, 50 timed iterations, L2 flushed, isolated process), holding its GPU alone under a per-GPU lock with unlocked SM clocks so local times read fast. See [[wiki/08-related-work-and-baselines|Related Work and Baselines (incl. KernelFalcon)]].

### Q9. Why is passing the shipped benchmark workloads not enough, and what earns a ROBUST verdict?
> [!tip]- Answer
> Every run-best kernel must earn a ROBUST verdict from automatic code-run checks on recombined sizes, never-shipped sizes, above-range sizes, and stress inputs with extreme values. Large gains also get memory-safety checks, a failed best stops counting as the run's best, and at send time the check repeats with many seeds on the exact bytes sent; 94.9% of new bests were checked with 95.9% ROBUST. See [[wiki/09-robustness-shipped-workloads|Robustness: Passing the Shipped Workloads Is Not Enough]].

### Q10. How do the UCB node score, controller, and archive schema work?
> [!tip]- Answer
> The node score combines measured speedup, the top speedup among live nodes, child-visit counts and archive size as a UCB-shaped priority rule with nothing passed up the tree. The final-run controller dispatches children via Query/Expand calls under a deadline and backstop budget, while the archive is an append-only ledger plus one folder per candidate rebuilt into a read-only per-run database. See [[wiki/10-scoring-and-speed-measurement|UCB Scoring, Controller Search, Archive Schema and A/B Tests]].

### Q11. What did the added-instruction, sibling-sharing, and design-switch ablations show?
> [!tip]- Answer
> An added "try a structural change" instruction on stuck runs was a screening null (pre-registered differences near zero with almost no structural changes in either arm), and sharing sibling designs on FlashInfer-Bench lost 9 vs 15 with no gain. A design-switch mode raised family switching to 77.8% vs 3.6% but with inconclusive score effect, while final kernels ran 11.2× faster than torch.compile with 81% of gain from the first 2% of candidates. See [[wiki/11-ablation-added-instruction|Ablation: Added Instruction, Sibling Sharing, Design-Switch]].

### Q12. How did Quant/030's best kernel descend from an early dip?
> [!tip]- Answer
> Quant/030 fell from 9.708 to a 1.517 dip at path step 8 (first CuTe tcgen05 attention), then a spill fix reached 7.099 and rebasing onto the incumbent reached 13.966. That dip node anchors 93% of later nodes and the path reached 27.357 locally with a shipped site row of 0.971073 SOL and 20.67× speedup on 16 of 16 workloads. See [[wiki/12-quantization-case-study|Quantization case study: Quant/030 lineage]].

### Q13. What can actually be recovered from the Figure 15 single-kernel-evolution chunk?
> [!tip]- Answer
> Only the caption claim survives: a path from one scored kernel to a 235-problem search across eight milestones (five before launch), plotting each board's local score against share of final-run time. No milestone names, scores, or timestamps appear in the body, and the rest is an incomplete related-systems table fragment, so the page records the chunk as garbled rather than reconstructing it. See [[wiki/13-single-kernel-evolution|From one scored kernel to a 235-problem search (Figure 15)]].

### Q14. What does the AI CUDA Engineer baseline-comparison chunk preserve?
> [!tip]- Answer
> It preserves fragments of a related-systems table (AI CUDA Engineer with meta-generation plus LLM verifiers leading to robust-kbench after loophole exploits, plus KernelAgent, Kevin-32B, CUDA-L1, CUDA Agent and others) rather than the connecting prose. It also anchors headline numbers in an as-of-dates table and describes Appendix K dashboard views shown as screenshots with ids and paths hidden. See [[wiki/14-baseline-comparison-ai-cuda-engineer|Baseline comparison: AI CUDA Engineer and related kernel-generation systems]].

### Q15. What do the progress, monitor, lineage, trace, SQL and leaderboard views show?
> [!tip]- Answer
> The progress view plots one problem's running best over candidates or time in speedup or SOL with faint dots for every candidate and dashed top-three public-board lines on the SOL view. Companion views cover run-monitor health, per-candidate lineage dots with parent lines, single read-only SQL queries, and the official L1/L2/Quantization leaderboards captured 2026-11-11 ranking the authors #1. See [[wiki/15-progress-view-snapshot|Progress, Monitor, Lineage, Trace, SQL Views and Public Leaderboards]].

### Q16. A team wants to copy this approach for a new accelerator with scarce measurement hardware — should they prioritize more agents or faster reliable measurement, and what safeguards should they adopt?
> [!tip]- Answer
> Recommend prioritizing reliable measurement throughput over agent count, since the paper finds measurement rate the scale limit and the controller won purely on attempt volume. Adopt the paper's safeguards: keep official scores out of the search, decide correctness outside the model with robustness and precision gates, and keep slower nodes expandable because a third of winners descended from them. See [[wiki/05-restarts-and-efficiency-ablation|Restarts, Efficiency Fixes, and Search-Design Findings]].
