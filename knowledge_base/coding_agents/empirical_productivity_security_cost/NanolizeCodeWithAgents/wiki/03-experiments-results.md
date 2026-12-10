[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 3. Experiments
**In one sentence:** Nanolize is evaluated across 23 repositories in seven languages for size reduction with frozen behavior checks plus cost/time, downstream agent task cost, and structural/safety improvements.
## Key points
- Evaluates 23 open-source repositories in seven languages across full-repository and feature-selected rewrites, measuring code-size reduction, frozen behavior-check pass rates, cost and wall-clock time.
- Controlled full-repository comparison covers nine Python repositories (tomli, python-dotenv, bidict, tqdm, more-itertools, packaging, requests, click, full-repository Detectron2) against native Goal mode; broader evaluation covers 14 additional repositories across distributed training, 3D reconstruction, LLM quantization, serving and inference, video generation, web UI frameworks, reverse engineering, compression, networking and developer utilities.
- Both nanolize and single-agent Goal-mode baseline use Claude Fable 5.2 on all nine repositories and are asked to reduce size while retaining the full public feature set; Goal mode runs as one long-horizon run without nanolize's verification firewall or behavioral specification.
- Pipeline metrics report percentage change in code size in tokens, passing frozen behavior checks, cost and wall-clock time, excluding whitelisted files and omitting tests including embedded unit tests; summary rows use unweighted per-repository means for size, cost and time and pooled totals for checks.
- Downstream task-cost evaluation solves frozen examiner-defined tasks repeatedly in clean snapshots of original and nano repositories under identical settings with hidden history and checks, grading via deterministic test scripts (modify, execute) and rubric-based judge agent (understand, diagnose), then comparing geometric-mean token usage and runtime as nano/original ratios with 95% Welch t intervals on log-transformed counts.
- Full-repository rewrites shrink all nine repositories by 36.0% to 59.2% (45.3% average) while passing all 715 frozen checks at $126.86 and 1h 15min per repository, versus Goal mode at 38.5% mean reduction, 703/722 checks with failures on four of nine repositories, $233.52 and 5h 28min.
- Fourteen additional repositories show 19.8% to 62.0% reduction on seven full-feature rewrites and 47.6% to 99.2% on seven feature-selected rewrites, averaging 58.8% with all 603 checks passing at $168.78 and 3h 12min per repository.
- Rewritten code consolidates modules and class hierarchies while tightening safety: Go uuid 16 files to six with all 92 exports preserved, llm-awq fused_attn.py three 378-line paths to 18 declarative lines, Rust httparse unsafe blocks 43 to 25 with all 12 undocumented blocks eliminated, and Go uuid unlock-before-lock cases 8 to 0.
---
## 3.1 Experimental Setup
**Covers:** Sec. 3.1 — Repositories, Models and execution, Pipeline metrics

**Repositories.** The 23 repositories span Python, C, C++, Rust, Go, JavaScript and TypeScript across two complementary settings. First, a controlled full-repository comparison against native *Goal mode* covers nine Python repositories: tomli (TOML parsing), pythondotenv (environment configuration), bidict (bidirectional mappings), tqdm (progress bars), moreitertools (iterator combinators), packaging (packaging specifications), requests (HTTP), click (command-line interfaces) and full-repository Detectron2 (object detection and segmentation [44]). Second, a broader multi-language and feature-selected evaluation covers 14 additional repositories spanning distributed training, 3D reconstruction, LLM quantization, serving and inference, video generation, web UI frameworks, reverse engineering, compression, networking and developer utilities.

**Models and execution.** In the controlled comparison, nanolize is compared against native *Goal mode*, described verbatim as:

> "a single-agent autonomous baseline instructed to simplify the repository directly in one long-horizon run without nanolize's verification firewall or behavioral specification."

Both methods are asked to reduce each repository's size while retaining its full public feature set, using Claude Fable 5.2 on all nine repositories.

**Pipeline metrics.** For each run, the chunk reports percentage change in code size (measured in tokens), passing frozen behavior checks, cost and wall-clock time. Code-size change is measured across source and configuration files in Tab. 1 and across source files in Tab. 2, excluding whitelisted files from both numerator and denominator and omitting tests (including embedded unit tests). On feature-selected rewrites, the original count includes unselected features, capturing the combined reduction from rewriting and feature selection. Summary rows report unweighted per-repository means for size change, cost and time, and pooled totals for behavior checks.

## 3.2 Downstream Task-Cost Evaluation
**Covers:** Sec. 3.2 — frozen tasks, examiner/solver/judge protocol, token and runtime ratios

To test whether compact rewrites lower downstream agent cost, coding agents are evaluated on frozen tasks across the original and rewritten repositories (Fig. 7). An isolated *examiner* defines tasks from the reference repository across four categories:

- *understand* (predict outputs for unseen inputs with source evidence)
- *diagnose* (reproduce a fault and identify its cause)
- *modify* (implement a targeted change without regressions)
- *execute* (run the project end to end in a clean environment)

Each task is solved repeatedly in clean snapshots of both repositories under identical model and runner settings, with Git history and acceptance checks hidden; modified tests are restored before grading via deterministic test scripts (*modify*, *execute*) and a rubric-based *judge* agent (*understand*, *diagnose*). Across passed runs, token usage and runtime are aggregated via geometric means and compared as nano / original ratios with 95% Welch *t* confidence intervals on log-transformed counts.

On Detectron2, coding agents working on the rewritten repository spent 36.5% fewer tokens to understand the code and 35.1% fewer to run it end to end than on the original repository.

![Downstream task-cost evaluation diagram, part 1](images/source-p7-1.png)

![Downstream task-cost evaluation diagram, part 2](images/source-p7-2.png)

Figure 7 — **Downstream task-cost evaluation.** Verbatim caption: "Outside the rewriting pipeline, frozen tasks across four engineering categories are solved repeatedly (_×n_) in isolated snapshots of the original and nano repositories; hidden test scripts and a judge agent check task correctness after the solver finishes, and passed runs proceed to token and runtime measurement summarized in the cost report with 95% confidence intervals."

## 3.3 Main Rewriting Results
**Covers:** Sec. 3.3 — full-repository rewrites and further repositories/languages (Tab. 1, Tab. 2)

**Full-repository rewrites across nine repositories.** Tab. 1 compares full-repository rewrites across nine Python repositories. Nanolize shrinks every repository by 36.0% to 59.2% (45.3% on average) while passing all 715 frozen behavior checks, averaging $126.86 and 1h 15min per repository. By contrast, single-agent Goal mode achieves a smaller mean reduction (38.5%), fails behavior checks on four of the nine repositories (703/722 overall), and requires nearly twice the cost ($233.52) and over four times the wall-clock time (5h 28min). Nanolize uses its frozen checks inside the repair loop, whereas Goal mode is evaluated on its frozen check suite after delivery.

![Full-repository rewrites of nine repositories, Table 1](images/source-p8-1.png)

Table 1 — **Full-repository rewrites of nine open-source repositories with nanolize and native Goal mode.** Verbatim description: "Code Size Δ is the percentage change in source and configuration tokens, excluding whitelist files and non-code files. The summary row averages code-size change, cost and time per repository and pools behavior check counts."

**Further repositories and languages.** Tab. 2 extends the evaluation to 14 additional repositories across seven languages, covering seven full-feature rewrites and seven feature-selected rewrites. The full-feature rewrites reduce source tokens by 19.8% to 62.0% (such as 42.5% on accelerate, passing 153/153 checks in 2h 23min at $274.04), while the feature-selected rewrites reduce source tokens by 47.6% to 99.2%, including 94.8% on llama.cpp, 85.6% on React and 72.3% on LongLive. Across all 14 repositories, source tokens fall by 58.8% on average with all 603 frozen behavior checks passing, at a mean cost of $168.78 and 3h 12min per repository.

![Nanolize across 14 additional repositories, Table 2](images/source-p9-1.png)

Table 2 — Verbatim description: "In the Features column, _All_ retains the full feature set and _Selected_ retains a chosen subset (where Δ reflects both rewriting and dropping unselected features). Code Size Δ is the percentage change in source tokens, excluding whitelisted files and tests."

## 3.4 Analysis of Rewritten Code
**Covers:** Sec. 3.4 — module-level, structure-level, and code-safety changes (Fig. 8, Tab. 3)

To examine what changes inside a rewritten repository, representative examples are inspected across module layout, class structure (Fig. 8) and static code safety (Tab. 3).

**Module-level nanolization (Fig. 8a).** Rewriting in a clean workspace reorganizes historical file splits and cross-file glue while keeping public entry points intact. On Go uuid, nanolize consolidates 16 scattered files (six version constructors, three core files with duplicated hex parsers, three marshaling helpers and four clock or node files) into six cohesive modules (−62.5% files, −62.0% source tokens) while preserving all 92 public exports. The same pattern folds four registry files into a single Map-backed module in superjson (−33.3% internal import edges) and merges 17 DensePose files into two in Detectron2.

**Structure-level nanolization (Fig. 8b).** Rewriting from behavioral specifications consolidates duplicated class hierarchies and imperative dispatch logic. In llm-awq (fused_attn.py), the original repeats 5D KV-cache layout, rotary embeddings and single-query attention across three forward paths (378 lines), overriding self.forward at runtime according to sequence length. Nanolize factors out a shared RotaryAttention base and expresses both fused-attention variants in 18 declarative lines (−91.5% code tokens). Similarly, React replaces 11 hand-unrolled 24-method Hook dispatchers with a single factory (1,368 → 225 lines).

![Module- and structure-level nanolization, part 1](images/source-p9-2.png)

![Module- and structure-level nanolization, part 2](images/source-p9-3.png)

Figure 8 — **Module- and structure-level nanolization in rewritten repositories.** Verbatim caption: "**(a)** Rewriting from behavioral specifications reorganizes 16 scattered legacy files in Go uuid into six cohesive modules while preserving all 92 public exports. **(b)** In Python llm-awq (fused_attn.py), three copy-pasted 5D attention paths and runtime self.forward monkey-patching across 378 lines collapse into 18 declarative lines over a shared RotaryAttention base."

**Preserving and tightening code safety (Tab. 3).** Replacing legacy workarounds from clean specifications also tightens memory, type and concurrency safety alongside code reduction. In Rust httparse, substituting bounds-checked slice matching for raw pointer arithmetic reduces unsafe blocks in rewritten files by 41.9% (43 to 25) and eliminates all 12 undocumented unsafe blocks. In TypeScript, antfu/utils removes in-place mutation of caller input arrays and cuts compiler type-check suppressions in the selected source files from 18 to 2 (−88.9%), while superjson reduces untyped casts from 5 to 1 and adds explicit prototype-pollution key filtering. In Go uuid, all eight functions that originally scheduled mutex unlock before acquiring the lock are standardized to acquire the lock first (8 to 0).
