> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Measurement and Confounding Model
**In one sentence:** StackEvolve makes claimed speedups trustworthy by normalizing stage time to frozen original work, verifying workload parity fail-closed, timing candidate and parent back-to-back in balanced same-node AB/BA pairs on the same 8-GPU node, gating merges with a conservative Empirical-Bayes sequential rule, and tracking whether benchmark gains transfer to whole steps.

## Key points
- Optimizing raw $T_{wall}(H,t)$ directly fails for three structural reasons: external pool spikes swamp multi-fold GPU gains, non-stationary thermal or load drift $\delta(t)$ biases sequential A-then-B timings, and a patch $\Delta$ can shrink realized workload $N(H \oplus \Delta)$ — by skipping zero-advantage tokens, truncating trajectories, or dropping requests — to fabricate spurious speedups.
- Fixed-work replay latency is normalized by the frozen baseline count of original valid tokens $N_{orig} \equiv N(H)$, not candidate counts, and expressed as "ms per 1k original valid tokens" (Eq. 2); serving adapters substitute fixed request-batch volume, while free-running whole-step evaluations additionally report token-normalized throughput.
- During merge gating the kernel verifies workload parity across every declared workload key and all non-rate numeric counters from parent and candidate within explicit zero-default tolerances, failing closed if any counter is omitted or diverges — "ensuring a narrow key whitelist can never hide halved token counts."
- Every candidate $B = H \oplus \Delta$ is benchmarked back-to-back against its exact parent $A = H$ on the same 8-GPU node in balanced order-reversed pairs ($n_{AB} = n_{BA} \ge 1$); the log-runtime ratio $d_b = \ln T_b(A) - \ln T_b(B)$ cancels equal-magnitude opposing order bias or symmetric temporal drift ($+\delta$ on an AB block, $-\delta$ on its paired BA block) in the block mean $\bar d$.
- Stack attribution tracks $T_{ctrl}$ ($T_{non\text{-}env}$ in coding-agent RL) while $T_{ext}$ is logged verbatim in end-to-end profiles, and a rolling bench-to-whole-step transfer ratio $\rho_k$ over the last $k=4$ eligible merges flags an instrument as suspect once $\rho_k < 0.3$; in the live `verl` campaign $\rho_4$ remained above 1.0 while actor updates dominated step time.
- Because $n=30$ paired repeats would exhaust cluster budgets yet paired $t$-tests at $n \in \{2,4\}$ have only df $=1,3$ (for df $=1$, even a one-sided Bonferroni threshold at $\alpha/3$, $\alpha=0.05$, demands $t > 19.08$), StackEvolve uses a zero-dependency Empirical-Bayes moderated-$t$ sequential gate with prior weight $\nu_0 = 4$, a one-sided variance floor $s_{eff} = \max(\tilde s, s_{obs})$, and pre-registered balanced looks $n \in \{2,4,8\}$ against Bonferroni thresholds $\alpha_{look} = \alpha/|L|$ at $\alpha = 0.05$.
- Enforcement lives in a frozen harness (six core modules totaling 3,266 lines of Python, with thin adapters for `verl`, `vLLM`, and `Slime`) built from failure modes seen across 471 proposals: Gate 1 AST/scope checks run at 0 GPU before any verification GPU is allocated, and Gate 3 packages a diff capped at 256 KiB plus raw timings and parity/SLO logs into a checksummed evidence directory separated from untrusted author notes.

---
## Why raw wall time fails as the objective

The chunk opens mid-sentence: reward-model stages when present are handled in the preceding (truncated) clause, while zero-sandbox math RL and standalone `vLLM` serving protocols set $T_{ext} = 0$. Against that background, optimizing raw $T_{wall}(H,t)$ directly fails for three structural reasons:

1. **External pool spikes swamp multi-fold GPU gains** — time outside the controlled stack moves the total more than the optimization being measured.
2. **Non-stationary drift biases sequential timing** — cluster thermal or load drift $\delta(t)$ systematically favors whichever of A or B runs second in a one-off comparison.
3. **Workload shrink fabricates speedups** — a candidate patch $\Delta$ can shrink realized workload volume $N(H \oplus \Delta)$, e.g. by skipping zero-advantage tokens, truncating trajectories, or dropping requests, and thereby cut raw seconds without doing the same work.

StackEvolve therefore enforces three mandatory measurement invariants, described below. Figure 2 shows where these checks sit in the overall system: coding agents propose diffs inside isolated git worktrees using read-only context, only the candidate diff crosses the read/write boundary into the frozen four-gate harness, and accepted commits merge onto trunk under periodic whole-step rollback and offline regression hardening.

![Figure 2: System overview of StackEvolve (part 1)](images/source-p4-1.png)
![Figure 2: System overview of StackEvolve (part 2)](images/source-p4-2.png)

> "Only the candidate diff crosses the read/write boundary into the frozen four-gate harness (middle): AST scope guards, same-node paired AB/BA benchmarking with conservative Empirical Bayes (EB) gating, and evidence-only review."

## The three mandatory measurement invariants

### 1. Fixed-work normalization and fail-closed workload parity

Fixed-work replay stage latency (in ms) is normalized by the frozen baseline count of original valid tokens $N_{orig} \equiv N(H)$ rather than candidate counts — serving adapters substitute fixed request-batch volume, while free-running whole-step evaluations additionally report token-normalized throughput:

$$T_s^{us}(t) = \frac{T_s(t)}{N_{orig}/1000} \quad \text{(ms per 1k original valid tokens)} \tag{2}$$

(Eq. 2 as extracted from the chunk is partly garbled; the denominator $N_{orig}/1000$ and the "ms per 1k original valid tokens" unit are legible.)

During merge gating, the kernel additionally verifies workload parity across **every declared workload key and all non-rate numeric counters** emitted by parent and candidate, within explicit zero-default tolerances, **failing closed if any counter is omitted or diverges**. This is what prevents a narrow key whitelist from hiding, for example, halved token counts.

### 2. Balanced same-node AB/BA timing

On the standard timing track, every candidate $B = H \oplus \Delta$ is benchmarked back-to-back against its exact parent $A = H$ on the **same 8-GPU node** in balanced order-reversed pairs ($n_{AB} = n_{BA} \ge 1$). For block $b \in \{1, \dots, n\}$ the recorded quantity is the log-runtime ratio

$$d_b = \ln T_b(A) - \ln T_b(B).$$

Equal-magnitude opposing order bias or symmetric temporal drift in log-time adds $+\delta$ to an `AB` block and $-\delta$ to its paired `BA` block, cancelling in the block mean $\bar d = \frac{1}{n}\sum_{b=1}^{n} d_b$.

### 3. Control-plane attribution and the bench-to-whole-step transfer ratio

While $T_{ext}$ is logged verbatim in end-to-end profiles, stack attribution tracks $T_{ctrl}$ ($T_{non\text{-}env}$ in coding-agent RL). A rolling transfer ratio over the last $k = 4$ eligible merges on each instrument,

$$\rho_k = \frac{\sum_{i=1}^{k} \Delta_i^{realized}}{\max\left(\epsilon, \sum_{i=1}^{k} \Delta_i^{pred}\right)},$$

with both deltas expressed as fractional step-time savings (positive for speedups), flags an instrument as suspect once $k$ samples accumulate and $\rho_k < 0.3$.

In the live `verl` campaign, $\rho_4$ remained **above 1.0** while actor updates dominated step time, and the ratio automatically signaled diminishing whole-step leverage once actor share shrank, guiding workers to shift focus to rollout generation (MTP and selective MoE-FP8).

## 2.2 Conservative Empirical-Bayes Sequential Gating

Full-context multi-GPU benchmarks are expensive: running $n = 30$ paired repeats per candidate would exhaust cluster budgets, yet standard paired $t$-tests at $n \in \{2,4\}$ suffer near-zero degrees of freedom (df $= 1, 3$):

| Regime | Problem stated in the chunk |
|---|---|
| $n = 30$ paired repeats | Would exhaust cluster budgets |
| $n = 2$, two coincidentally aligned blocks | Artificially tiny sample variance $s_{obs}^2 \approx 0$, exploding false positives |
| Modest block-to-block jitter, df $= 1$ | Collapses statistical power: even a one-sided Bonferroni threshold at $\alpha/3$ with $\alpha = 0.05$ demands $t > 19.08$ |

StackEvolve instead uses a zero-dependency **Empirical-Bayes (EB) moderated-$t$ sequential gate**, adapted from limma variance shrinkage [6] with a one-sided variance floor. For each benchmark schema, the kernel estimates a historical noise prior $s_0$ from recent scale-compatible proposals (with A/A null calibration fallback; details in Appendix A2). Given $n$ balanced blocks with sample mean $\bar d$ and variance $s_{obs}^2$, it computes the EB posterior scale $\tilde s$ with prior weight $\nu_0 = 4$ and enforces a one-sided conservative variance floor (Eq. 3, reconstructed from the garbled extraction):

$$\tilde s^2 = \frac{\nu_0 s_0^2 + (n-1)s_{obs}^2}{\nu_0 + n - 1}, \qquad s_{eff} = \max(\tilde s, s_{obs}), \qquad df_{eff} = (n-1) + \nu_0 \min\left(1, \frac{s_0^2}{s_{obs}^2}\right). \tag{3}$$

Taking $s_{eff} = \max(\tilde s, s_{obs})$ (clamping $s_0^2/s_{obs}^2$ to 1 when $s_{obs} = 0$) ensures variance shrinkage never pulls scale estimates below $s_{obs}$:

- when two lucky blocks yield $s_{obs} \ll s_0$, $s_{eff} = \tilde s$ raises the denominator toward the benchmark's empirical noise floor;
- conversely, when an unstable patch exhibits $s_{obs} > s_0$, the gate keeps $s_{obs}$ intact and discounts prior degrees of freedom proportionally.

Because $df_{eff}$ is data-dependent, Eq. (3) serves as an empirical decision rule tested at reachable pre-registered balanced looks $n \in L \subseteq \{2, 4, 8\}$ against nominal Bonferroni tail thresholds $\alpha_{look} = \alpha/|L|$ ($\alpha = 0.05$). Non-positive candidates ($\bar d \le 0$) are rejected immediately, inconclusive positive candidates request additional blocks up to budget, and memory or stability patches use the same machinery for one-sided non-inferiority testing (Appendix A2). Section 3 empirically validates Eq. (3) against simpler gating rules across **239 historical multi-block proposals**.

## Algorithm 1: Verification and Post-Merge Rollback Loop

**Require:** candidate diff $\Delta$ from isolated worktree, frozen contract $C$, current trunk $H$, noise prior $(s_0, \nu_0)$.

| Step | Gate / action |
|---|---|
| `ASTScopePrecheck(Δ, C)` fails → `Reject(Gate1)` | Gate 1: context-sensitive AST & scope guard (0 GPU) |
| `UnitSmoke(Δ)` fails → `Reject(Gate3)` | Gate 3 (pre-bench): CPU smoke & scope check |
| $P \leftarrow$ `RunPairedABBA(H, H ⊕ Δ, denom = N_orig)` | Gate 2: same-node balanced AB/BA |
| `WorkloadParity(P)` fails → `Reject(Gate2-Parity)` | Fail-closed workload conservation |
| $v \leftarrow$ `EBModeratedT(P, s_0, ν_0)` | Eq. (3); looks $n \in \{2, 4, 8\}$ |
| `RejectOrExtend(v, P)` | Reject if $\bar d \le 0$ / budget hit; else queue next look |
| $F \leftarrow$ `BuildEvidenceBundle(P, Δ)` | Gate 3: bundle measured data; exclude author notes |
| `FidelitySLOGates(F, Δ)` or `IsolatedReviewer(F)` fails → `Reject(Gate3)` | Evidence-only fidelity/SLO review |
| $H' \leftarrow$ `AtomicMergeIfHead(H, Δ)` | Advance trunk only if head $= H$; else supersede |
| `ShouldRunWholeStepCheck(H')` and check fails → `AutoRollback(H')` | Gate 4: periodic multi-phase full-step guard; revert commit batch on OOM, crash, or regression |
| `UpdateSharedContext(F, H')` | Refresh stage profiles, failure log & read-only mirror |

## 2.3 Failure Modes, Static AST Guards, and Evidence Isolation

Treating coding agents as untrusted proposers does not assume malice; under optimization pressure, accidental shortcuts, brittle scripts, and unintended side effects produce the same broken patches. Table 1 maps the six failure modes encountered across **471 proposals** to their enforcement mechanisms inside the frozen harness (six core modules totaling **3,266 lines of Python**, paired with thin adapters for `verl`, `vLLM`, and `Slime`). The chunk's extraction duplicates several Table 1 rows, so the five distinct rows legible in this chunk are reproduced here:

| Failure mode | Observed mechanism in live campaigns | Primary enforcement layer |
|---|---|---|
| Ledger / harness edits | Editing benchmarks, following symlinks into run logs, or probing benchmark environment variables | Isolated worktree, symlink-safe read-only mirror, pre-tool hooks |
| Precision / scope drift | Setting `fp32_output=False`, sneaking FP16/FP8 casts, or modifying frozen eval paths | Gate 1 iterative Python AST escape analysis & scope guard (0 GPU) |
| Order bias & workload shrink | Single-block noise (84 order flips) or dropping/truncating tokens to cut raw seconds | Gate 2 balanced AB/BA, fail-closed workload parity, Eq. (3) EB gate |
| Permissive check scripts | Fast patches exiting with status 0 despite gradient-norm drift or collapsed seeds | Gate 3 checksummed evidence bundle + isolated reviewer (notes excluded) |
| Colocated cross-phase OOM | Single-stage replays missing offload memory retention or erased MTP drafter weights | Gate 4 periodic whole-step check + automatic batch rollback |

Three implementation mechanisms keep this boundary reliable in practice:

1. **Read-only mirror.** For each optimization task, StackEvolve refreshes a whitelisted read-only mirror of prior stage profiles, maps, and verdicts using atomic, symlink-refusing (`O_NOFOLLOW`) temporary files — excluding lock files, raw benchmark sandboxes, and evidence bundles — paired with pre-tool hooks that deny writes to the live run directory.
2. **Gate 1 AST analysis.** Gate 1 parses modified Python files with an iterative AST analyzer (avoiding recursion limits on deeply nested attribute chains), masking only tokens whose runtime values are provably discarded inside pure boolean or identity guards (`if` / `assert` / `is None`) alongside explicit read-only dtype comparisons, and deterministically rejects escaping precision downgrades, frozen-path edits, and benchmark-variable leaks **before allocating a verification GPU**.
3. **Evidence isolation.** After paired timing, Gate 3 packages bounded ground-truth artifacts — git diff (capped at **256 KiB**), raw block timings, statistical summary, deterministic parity/SLO logs, and active invariants — into a checksummed evidence directory physically separated from untrusted author notes and child logs. Before issuing a verdict, the independent reviewer checks file digests and path boundaries and inspects *only* the measured evidence directory. _(The chunk ends mid-sentence at this point.)_

**Covers:** Continuation of §2 (confounding model tail, fixed-work normalization Eq. 2, balanced same-node AB/BA measurement, transfer ratio $\rho_k$, Figure 2), §2.2 Conservative Empirical-Bayes Sequential Gating (Eq. 3), Algorithm 1 Verification and Post-Merge Rollback Loop, and §2.3 Failure Modes, Static AST Guards, and Evidence Isolation through Table 1 and the start of the evidence-isolation description.
