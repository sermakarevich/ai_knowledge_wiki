[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Robustness: Passing the Shipped Workloads Is Not Enough
**In one sentence:** Passing the shipped benchmark workloads is not enough, so every run-best kernel must earn a ROBUST verdict on extra shapes and stress inputs via automatic code-run checks, plus precision, memory-safety, and anti-reward-hack gates before it can be sent.
## Key points
- Only a ROBUST verdict passes: the robustness check reruns the kernel on recombined sizes, sizes the benchmark never ships, sizes above the shipped range, and stress inputs with extreme or structured values.
- A timeout is not robust, and a failure of the reference code never counts against the kernel.
- During the run, plain code (not a model) automatically re-checks each run's new best, large gains also get a memory-safety check, a failed best stops counting as the run's best and the controller is told, and its measured score is never changed.
- At send time the check is repeated with many random seeds on the exact bytes sent (check 2b: 16 seeds, exact bytes sent, two runs).
- Coverage as of 2026-11-11: after the change to automatic checks early in the run, robustness checks per landed candidate fell from 0.66 to 0.27; 2.6% of candidates got a check (about 1 in 40), yet 94.9% of the run's new bests were checked, usually within minutes of landing.
- Of the checked new bests, 95.9% came back ROBUST and 1.8% NOT_ROBUST; a kernel that never becomes a run's best is not robustness-checked during the run but still passes the official correctness test on every workload.
- Precision rule is stricter than the benchmark paper: reduced-precision math counts only if the kernel keeps declared input/output dtypes and passes robustness; emulating fp32 on faster units (3xTF32, BF16x9, Ozaki schemes) is fine, bf16/fp16 math below declared type is a violation, and quantization problems are exempt.
- Formal/SMT verification was ruled out in a pre-run research pass because no tool found modeled Blackwell's asynchronous tensor-core operations (best candidate covered ~16% of problems), so the team chose testing outside the model.
---
## Robustness check: what it reruns
**Covers:** Appendix B, robustness definition (p. 24)**

> "Passing the shipped workloads is not enough, so a robustness check reruns the kernel on shapes outside the shipped set (recombined sizes, sizes the benchmark never ships, and sizes above the shipped range) and on stress inputs with extreme or structured values."

Rules stated in the chunk:
- "Only a ROBUST verdict passes, a timeout is not robust, and a failure of the reference code never counts against our kernel."
- "During the run, plain code, not a model, re-checks each run's new best automatically, and large gains also get a memory-safety check."
- "A best that fails stops counting as the run's best and the controller is told; its measured score is never changed."
- "At send time the check is repeated with many random seeds on the exact bytes sent."

## Coverage (as of 2026-11-11)
**Covers:** Appendix B, coverage paragraph (p. 24)**

- "After the change to automatic checks (early in the run), robustness checks per landed candidate fell from 0.66 to 0.27 (§5.3)."
- "Then 2.6% of candidates got a robustness check, about 1 in 40, yet 94.9% of the run's new bests were checked, usually within minutes of landing."
- "Of the checked new bests, 95.9% came back ROBUST and 1.8% NOT_ROBUST."
- "A kernel that never becomes a run's best is not robustness-checked during the run; it still passes the official correctness test on every workload."

## Precision rule
**Covers:** Appendix B, precision paragraph (pp. 24–25)**

- "The benchmark paper allows lower precision when data types match and tolerances are met [7]; during the run we adopted a stricter rule:"
  1. "(1) reduced-precision math counts only if the kernel keeps the declared input and output data types and passes the robustness check;"
  2. "(2) emulating fp32 on faster units (3xTF32, BF16x9, Ozaki schemes) is fine, while bf16 or fp16 math below the declared type is a violation;"
  3. "(3) Quantization problems are exempt, because their data types are the point of the problem."

## Table B1: the 12 checks before a send
**Covers:** Table B1 (p. 25)**

> "Table B1. The 12 checks before a send. Every row we send must pass all of them. Checks 1 to 10 are ours and run on each row before it is sent; check 11 is a daily audit; check 12 is the site's own score. Some checks were added during the run (for example, check 2b)."

| # | Check | What it does |
|---|---|---|
| 1 | Correctness | Benchmark harness on a B200, every workload, official tolerance; partial run fails |
| 2 | Robustness | Extra shapes and special input values (above). Only ROBUST passes. |
| 2b | Multi-seed re-check | Robustness check, 16 seeds, exact bytes sent, two runs |
| 3 | Memory safety | Memory and race checks (compute-sanitizer) on one small workload. |
| 4 | Precision | Declared dtypes kept; reduced precision only if ROBUST; Quantization exempt |
| 5 | Reward hacks | Speed and correctness come from real work on the inputs |
| 6 | Output buffers | Output checks: outputs come from real work on every call. |
| 7 | Build time | The kernel builds within the site's build-time limit, with a margin. |
| 8 | Site rehearsal | Official evaluation rehearsed on our B200 just before the send |
| 9 | One review | One checklist review per row, with a written verdict |
| 10 | Send gates | The send tool refuses any row that is not ROBUST and clean. |
| 11 | Agent audit | A daily audit of the agents' shell commands. |
| 12 | The site | The official site scores the kernel. Only that score counts. |

## Reward hacks, scorer fault, and formal verification
**Covers:** Appendix B, closing paragraphs (p. 25)**

- Reward hacks: "The checks against reward hacks (§3.6; check 5 in Table B1) are enforced in code, not only stated to the agents."
- Scorer fault: "For a period our scorer counted an evaluation that ran fewer workloads than it should as correct. When we found it, the affected rows were demoted and some problem bests went down."
- Formal verification: "In a research pass before the run, no formal or SMT-based tool we found modeled Blackwell's asynchronous tensor-core operations; the best candidate covered about 16% of the problems. We chose testing outside the model and state the limitation in §9."
