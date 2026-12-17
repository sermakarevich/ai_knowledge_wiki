> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Forward/backward skipping, runtime microbatch regrouping, and related context
**In one sentence:** Forward/backward skipping, runtime microbatch regrouping, native shared-expert overlap, and a compact LM head compressed an 8-GPU actor replay by 6.58× and cut peak VRAM by 24.6 GiB/GPU, while the search that found such gains (1,460.4 GPU-hours across three stacks) breaks even after 722 evolved GPU-hours on the primary coding-agent RL workload, and §8 positions StackEvolve against earlier autonomous optimization frameworks by what is evaluated, who controls the evaluator, and what updates during a run.

## Key points
- Forward/backward skipping, runtime microbatch regrouping, native shared-expert overlap, and a compact LM head compressed an 8-GPU actor replay of 2.89M tokens by **6.58× (118.1 → 17.94 s)**, while cutting peak VRAM by **24.6 GiB/GPU (70.4 → 45.8 GiB)**.
- In same-node colocated paired whole-step verification after merge 6 — 128 multi-turn episodes, all evidence and parity checks passing — StackEvolve achieved **1.40× whole-step speedup (4,135.5 → 2,951.7 s)**, **1.53× non-environment speedup (3,803.7 → 2,487.8 s)**, and **1.71× Megatron actor speedup (3,257.3 → 1,901.7 s; 18.8k → 31.5k tok/s)**; the next four merges further trimmed VRAM and lifted actor throughput to **33.1k tok/s (2,928.2 s/step)**.
- Search consumed **953.5 GPU-h on `verl`**, **409.1 GPU-h on `vLLM`**, and **97.8 GPU-h on `Slime`** (**1,460.4 GPU-h total**, alongside **478.5 mean GPU-hours avoided by Gate 1 static prechecks**; Figure 9a), under the paired-benchmark accounting in Table 2 (Appendix A6).
- On the unified `Slime` harness, queue-wall overhead above paired subsystem compute fell below 2% (**99.3 vs. 97.8 GPU-h**), and `verl` hit **4.04× learner speedup within ~298 GPU-h (proposal 54)**, with subsequent budget compounding rollout-stage gains across MTP, selective MoE-FP8, and serving kernels.
- Every GPU-hour spent running an evolved stack at speedup *S* > 1 avoids (*S* − 1) baseline GPU-hours, so search breaks even after *C*_break = *C*_search / (*S* − 1) evolved GPU-hours — or *D*_break(*N*) = *C*_search / (24*N*(*S* − 1)) days on an *N*-GPU fleet, assuming identical per-GPU savings (Figure 9b).
- On the primary **coding-agent RL** workload at the balanced paired whole-step speedup *S* = 2.32× per training step (2.18× token-normalized), the 953.5 GPU-h of search breaks even after **722 GPU-hours** of evolved training — **3.76 days on a single 8-GPU node** (**2.37 days** at the 3.09× snapshot speedup), or **0.47 days on a 64-GPU cluster**; on `vLLM` (409.1 GPU-h), warm steady-state *S* = 1.214× breaks even after **1,912 GPU-hours** (**9.96 days** on one 8-GPU node; **1.24 days** on 64 GPUs).
- An evolved stack is reusable infrastructure, not a one-off tune: once search breaks even, verified optimizations transfer across runs and models at zero marginal search cost, directly observed when reusing the evolved `verl` stack unchanged on dense 9B coding RL and 200-step dense 9B math RL (*S* = 1.65×, saving 65.4 GPU-h per 8-GPU run).
- StackEvolve is positioned along three axes — _what is evaluated_, _who controls the evaluator_, and _what updates during a run_ (Table 6) — with agent weights and the verification kernel fixed within a run; only target code and read-only context evolve, supported by evidence across **471 proposals on three live 8-GPU stacks**.

---
## Forward/backward skipping, runtime microbatch regrouping, native shared-expert overlap, and compact LM head

> "forward/backward skipping, runtime microbatch regrouping, native shared-expert overlap, and a compact LM head compressed 8-GPU actor replay (2.89M tokens) by **6.58×** (118.1 → 17.94 s) while cutting peak VRAM by 24.6 GiB/GPU (70.4 → 45.8 GiB)."

This opening fragment (the chunk begins mid-sentence) is followed by the same-node colocated paired whole-step verification numbers after merge 6:

| Measurement (after merge 6, 128 multi-turn episodes) | Speedup | Before | After |
|---|---|---|---|
| Whole step | 1.40× | 4,135.5 s | 2,951.7 s |
| Non-environment | 1.53× | 3,803.7 s | 2,487.8 s |
| Megatron actor | 1.71× | 3,257.3 s | 1,901.7 s |
| Megatron actor throughput | — | 18.8k tok/s | 31.5k tok/s |

All evidence and parity checks passed in that verification. The next four merges further trimmed VRAM and lifted actor throughput to 33.1k tok/s (2,928.2 s/step; recurring cross-stack lessons in Appendix A5).

## 7.3 Search Compute Economics and Fleet Payback

> "Autonomous systems optimization only pays off if verified end-to-end speedups amortize the GPU compute spent searching and benchmarking."

Paired search compute (Table 2; Appendix A6) and Gate-1 savings:

| Stack | Paired benchmark GPU-h | Proposals (Figure 9) |
|---|---|---|
| `verl` 262k RL | 953.5 | 297 proposals |
| `vLLM` 8-GPU | 409.1 | 142 proposals |
| `Slime` 262k RL | 97.8 | 32 proposals |
| **Total** | **1,460.4** | — |
| Gate 1 static precheck saved (mean est.) | 478.5 mean GPU-hours avoided | — |

Additional accounting given in the text:

- On the unified `Slime` harness, queue-wall overhead above paired subsystem compute fell below 2% (99.3 vs. 97.8 GPU-h).
- `verl` hit 4.04× learner speedup within ~298 GPU-h (proposal 54), with subsequent budget compounding rollout-stage gains across MTP, selective MoE-FP8, and serving kernels.

### Break-even formula

> "every GPU-hour spent running an evolved stack at speedup *S* > 1 avoids (*S* − 1) baseline GPU-hours, so search breaks even after *C*_break = *C*_search / (*S* − 1) evolved GPU-hours—or *D*_break(*N*) = *C*_search / (24*N*(*S* − 1)) days on an *N*-GPU fleet assuming identical per-GPU savings (Figure 9b)."

| Workload | Search compute | Speedup *S* | Break-even | On 1× 8-GPU node | On 64 GPUs |
|---|---|---|---|---|---|
| Coding-agent RL, balanced paired whole-step (per training step) | 953.5 GPU-h | 2.32× (2.18× token-normalized) | 722 GPU-hours of evolved training | 3.76 days | 0.47 days |
| Coding-agent RL, snapshot speedup | 953.5 GPU-h | 3.09× | — | 2.37 days | — |
| `vLLM`, warm steady-state | 409.1 GPU-h | 1.214× | 1,912 GPU-hours | 9.96 days | 1.24 days |

At *S* = 2.32×, break-even is under one day on 64 GPUs even under the broader queue-wall estimate in Appendix A6.

### Reusable infrastructure, not a one-off tune

> "An evolved training or serving stack acts as *reusable infrastructure* rather than a one-off job tune: once initial search breaks even, verified stack optimizations transfer across runs and models at zero marginal search cost, as directly observed when reusing the evolved `verl` stack unchanged on dense 9B coding RL and 200-step dense 9B math RL (*S* = 1.65×, saving 65.4 GPU-h per 8-GPU run)."

### Figure 9

> "Figure 9: **Paired search compute versus static filtering savings and fleet payback scaling.** (a) Completed paired subsystem benchmark GPU-hours across all three stacks (Table 2; Appendix A6) alongside mean GPU-hours saved by Gate 1 zero-GPU static prechecks. (b) Fleet break-even days *D*_break(*N*) = *C*_search / (24*N*(*S* − 1)) across 8 to 256 GPUs."

Figure 9(a) is titled "Paired Search Compute vs. Static Filtering Savings" and Figure 9(b) "Fleet Compute Payback Break-Even Curve", with fleet size *N* (GPUs, log2 scale) from 8 to 256. The chunk text layer for the figure is garbled (overlapping labels such as "Coding RL break-even = 722 GPU-h"), so the plot itself is not embedded here; the numbers above are taken from the prose and the legible figure labels.

## 8 Related Work and Conclusion

### 8.1 Related Work

> "We position StackEvolve along three axes that distinguish autonomous infrastructure systems: *what is evaluated*, *who controls the evaluator*, and *what updates during a run* (Table 6)."

Table 6: **Comparison of StackEvolve with autonomous code, kernel, and self-improving agent frameworks.**

| Framework | Target Scale | What Evolves | Evaluator Control | Drift / Rollback Guard | Long-Horizon RL Eval |
|---|---|---|---|---|---|
| FunSearch / AlphaEvolve [1, 7] | Algorithms, isolated kernels | Target functions | Frozen deterministic | Single-node deterministic | Not applicable |
| ADRS / KernelAgent [2, 3] | Systems algorithms, GPU kernels | Target code / kernels | Frozen benchmark | Fixed harness | Isolated / short-horizon |
| GLM Infra Agent [8] | Serving | Serving code | Harness-gated | Single-stack | Serving only |
| EvoTrainer [9] | RL training capability | Policy + RL harness | Co-evolved | Task reward | Capability-focused |
| DGM / Hyperagents [10, 11] | Agent coding benchmarks | Agent code / meta-loop | Benchmark harness | Archive selection | Coding benchmarks |
| PACEvolve / ACE [12, 13] | Context / search evolution | Non-parametric memory | Fixed benchmark | Search regularization | Short-horizon / non-RL |
| **StackEvolve (this work)** | **Long-ctx RL + 8-GPU serving** | **Target code + read-only context** | **Frozen harness + isolated review** | **AB/BA EB-*t* + Gate-4 rollback** | **200-step 9B math + 35B coding** |

The related-work prose groups prior work under three headings:

- **Autonomous Optimization of Code and AI Systems.** FunSearch [7], AlphaEvolve [1], ADRS [2], KernelAgent [3], and GLM's Infra Agent [8] demonstrate LLM-guided search accelerating algorithms, isolated GPU kernels, and serving components under executable evaluators, while EvoTrainer [9] co-evolves RL policies and harnesses to improve task capability. StackEvolve extends autonomous code search to sustained, semantics-preserving efficiency evolution across live, untruncated long-context distributed RL training stacks (`verl` [4], `Slime`) and multi-GPU serving (`vLLM`), where external sandbox drift, colocated phase transitions, and long-horizon RL convergence dominate.
- **Autonomous Experimentation, Self-Improvement, and Memory.** AI Scientist-v2 [14], AIDE [15], Curie [16], RSI-Master [17], AutoScientists [18], and EvoScientist [19] structure automated research via tree search, controlled transitions, and multi-agent graphs, building on classical multi-fidelity screening [20–22] alongside recent multi-fidelity LLM configuration search [23] and simulator-assisted exploration [24]. Self-modifying lines — STOP [25], SICA [26], the Darwin Gödel Machine [10], Hyperagents [11], AIDE [2] [27], and R2 Flow [28] — allow agents to modify their own code or meta-procedures, while Reflexion, AWM, ACE, ReasoningBank, PACEvolve, PACEvolve++, and RRSI adapt base models through non-parametric memory, search regularization, or test-time advisor learning [12, 13, 29–33]. In StackEvolve, agent weights and the verification kernel stay fixed within a run; only target code and read-only context evolve.
- **Reliable Evaluation and Anti-Exploitation.** Methodological work in systems benchmarking [34], few-run RL evaluation [35], and adaptive data analysis [36] warns against noisy point estimates and repeated holdout queries. PaperBench [37] and RSIGym [38] advance rubric-validated and permission-controlled agent evaluation environments, while PostTrainBench [39], BenchGuard [40], and Rollout Cards [41] document evaluator exploitation and advocate provenance auditing. StackEvolve operationalizes these principles in executable code through isolated agent worktrees, evidence-only review, fixed-denominator AB/BA testing, and post-merge rollback.

### 8.2 Future Work

> "Building on our 8-GPU deployments across three target stacks, two directions naturally extend StackEvolve."

1. Applying the same frozen verification core to multi-node RL clusters, additional training and serving engines, and broader model families will test how verification contracts scale across inter-node collectives and heterogeneous hardware.
2. Training specialized systems-optimization agents on verified evolution trajectories alongside automated adapter synthesis can turn accumulated optimization experience into reusable capability across future AI infrastructure.

### 8.3 Conclusion

> "Can coding agents autonomously optimize real-world AI systems without chasing cluster noise or introducing silent regressions? Our evidence across 471 proposals on three live 8-GPU stacks demonstrates that they can—provided the loop treats every proposed patch as untrusted until proven under frozen contracts."

> "When shared infrastructure drifts across runs and dozens of patches win timing benchmarks while silently violating numerical or service invariants, sustained progress depends less on prompting smarter code generators than on building a disciplined, isolated measurement and verification substrate around them. By coupling profile-guided, failure-aware multi-agent exploration with an isolated four-gate verification core, empirically validating small-sample sequential statistics against real multi-block replays, turning every verified outcome into read-only search context, and reporting each gain under its exact measurement protocol, StackEvolve turns autonomous code search into a practical, reusable systems-engineering framework across distributed RL training and multi-GPU serving."

## References (start of bibliography in this chunk)

The chunk ends partway through the References list. The entries present are:

- [1] Alexander Novikov et al. AlphaEvolve: A coding agent for scientific and algorithmic discovery, 2025. arXiv:2506.13131.
- [2] Audrey Cheng et al. Let the Barbarians In: How AI Can Accelerate Systems Performance Research, 2025. arXiv:2512.14806.
- [3] Kaiming Cheng, Laura Wang, Jack Khuu, Mark Saroufim, Wenyuan Chi, Jiannan Wang, and Joe Isaac — entry begins at the end of the chunk and is cut off.

**Covers:** Opening fragment on forward/backward skipping, runtime microbatch regrouping, native shared-expert overlap and compact LM head (8-GPU actor replay and post-merge-6 whole-step verification); §7.3 Search Compute Economics and Fleet Payback including Figure 9; §8 Related Work and Conclusion (§8.1 Related Work with Table 6, §8.2 Future Work, §8.3 Conclusion); and the start of References ([1]–[3], cut off mid-entry).
