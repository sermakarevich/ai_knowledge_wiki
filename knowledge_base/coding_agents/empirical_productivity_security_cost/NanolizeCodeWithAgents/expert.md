> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]
# Expert Analysis: Nanolize Code with Agents

## Claims vs. evidence
- **Full-repo cut: 45.3% mean reduction, 715/715 frozen checks pass.**
  Nine Python rewrites (tomli, dotenv, bidict, tqdm, more-itertools, packaging, requests, click, Detectron2) each shrink 36.0–59.2% at $126.86 and 1h15m per repo.
- **Beats Goal-mode baseline on same model.**
  Both use Claude Fable 5.2; Goal mode reaches only 38.5%, fails 4/9 repos (703/722), costs ~2x ($233.52) with >4x time (5h28m).
- **Broader cut: 58.8% mean, 603/603 checks across 14 more repos.**
  Seven full-feature cuts of 19.8–62.0% (e.g. accelerate 42.5%, 153/153) plus seven feature-selected cuts of 47.6–99.2% (llama.cpp 94.8%, React 85.6%, LongLive 72.3%).
  The pooled mean conflates deleting features with simplifying code.
- **Downstream saving: 36.5% fewer tokens to understand, 35.1% fewer end-to-end.**
  Frozen examiner tasks on Detectron2, clean snapshots, hidden history/checks, geometric-mean ratios with 95% Welch-t intervals. Careful but single-repo evidence.
- **Structural change, not line shortening.**
  Go uuid 16 files to 6 with all 92 exports kept; superjson 4 registries to 1 Map-backed module; DensePose 17 files to 2.
  llm-awq 3x378-line attention paths to 18 declarative lines; React 11 dispatchers to 1 factory.
- **Safety tightens as a side effect.**
  Rust httparse unsafe 43 to 25 with all 12 undocumented blocks gone; antfu/utils suppressions 18 to 2; superjson casts 5 to 1 plus pollution filtering; Go uuid lock faults 8 to 0.
- **Circularity caveat.**
  Frozen checks are built by Nanolize itself via adaptation, baselining, flaky filtering, and knock-out additions; sentinels, sandboxing, and hash-bound retest help,
  but Goal mode is graded post-hoc on that suite while Nanolize repairs against its summaries.

## Genuinely new vs. repackaged
- **New: enforceable anti-hacking firewall.**
  Test designer never sees new code; author never sees tests (blocked tests/history, read-only reference access without copy/import/execute); controller sees neither source nor tests.
  Verifier alone owns frozen checks and delivery.
- **New: three cheat paths explicitly closed.**
  Cannot weaken checks (verifier-owned suite, diagnostics never count); cannot fake results (sandbox, hidden state, two sentinels); cannot deliver untested edits (hash binding forces retest).
- **New: freeze-then-rewrite with knock-out gating.**
  Adapt tests to public entry points, baseline repeatedly, filter flaky checks, mark descriptive assertions unverified; fault-disable each leaf in an isolated original copy,
  and force new public-interface tests captured on the original when loss goes undetected.
- **New packaging: capability graph plus 40 gated tools.**
  Host agent indexes symbols/calls into a tree with per-feature tokens and dependencies; user starts from Core or All with foundations locked.
  Controller drives Select, Freeze+Rewrite in parallel, Verify, Deliver, with rollback, merge, and split/speculative repair.
- **Repackaged: rebuild-from-scratch intuition.**
  Agentless patches in place; Commit0 rebuilds from visible tests; ZeroRepo/RPG plan before generation; RepoGenesis goes README-to-repo; AlphaTrans/Syzygy translate fragment-wise or in order.
  RAZOR/RL/LLM debloaters prune via traces/tests; minGPT/nanoGPT motivate compactness. Twist is same-language fresh layout with hidden tests.
- **Repackaged verification, composed well.**
  Daikon invariants, CodaMosa inputs, differential testing, and mutation testing are acknowledged; composition into streaming validation, interleaved speed rounds,
  injected-slowdown checks, and Succeeded / Gaps / Failures statuses is pragmatic.
- **Repackaged token-cost framing, better measurement.**
  Kapoor cost-plus-accuracy, SWE-bench input-token dominance, LLMLingua/trajectory/observation pruning, playbooks, repo maps, and McCabe/Halstead/cognitive complexity are cited.
  Contribution is same-task nano/original ratios with model/runner fixed.

## Weaknesses and blind spots
- **Self-graded correctness.**
  Frozen-pass means agreement on exercised behaviors, not full equivalence; skipped flaky tests, unverified doc assertions, and flagged speed gaps can survive a Succeeded label.
- **Headline average is inflated by scoping.**
  Feature-selected deltas count dropped features as savings; whitelisted files and tests are excluded from both counts. The clean full-feature figure is 45.3%, not 58.8%.
- **Single-model, shallow-per-language evaluation.**
  Controlled test uses only Claude Fable 5.2; 23 repos span seven languages thinly; no ablation isolates firewall vs. spec vs. controller; parallel-mode tradeoff lacks cost curves.
- **Downstream generality unproven.**
  Savings come from Detectron2 alone; no proof of transfer to Rust/C++/Go/TS repos, to diagnose vs. modify separately, or to agents with different repo-map strategies.
- **Operability and scale gaps.**
  At $127–$169 and 1–3h per repo plus interactive selection, one-time slimming is fine but CI use is heavy; very large monorepos and kernel/data/config-heavy repos lean on whitelisting.
- **Human maintainability untested.**
  No developer study shows nano code is easier to review or extend; consolidation helps agents trace less but may hurt team familiarity; safety wins lack fuzz parity.
- **Residual gaming surface.**
  Summaries-only repair still leaks hints; baseline capture may reward memorization; read-only access risks structural copying; judge-graded understand/diagnose tasks add subjectivity.

## Applicability
- **Use when the API matters more than internals.**
  Stable libraries with well-tested public behavior where bloat inflates agent context and a Core subset satisfies most callers; budget ~$100–300 and hours per repo.
- **Avoid when behavior is implicit or performance-bound.**
  Undocumented edge cases, hand-tuned kernels, build configs, data tables, flaky suites, or zero-drift contracts make frozen-spec rewriting risky.
- **Adopt safely in stages.**
  Start feature-selected on a peripheral service; require Succeeded not Completed-with-gaps; keep the original parallel; add differential, fuzz, and microbenchmark gates.
- **Relevance to my work**
  - **AI/ML engineering:** slim inference/serving glue, vision stacks like Detectron2, quantization paths like llm-awq, and tqdm/click/requests-style helpers to cut context before eval loops.
  - **Agentic systems:** reuse hidden acceptance checks, deterministic verifier, summaries-only repair, hash-bound retest, and sentinel runs to curb test overfitting and fake-green results.
  - **Elisity data platform:** trial Core-preset rewrites on stable connectors, SDK wrappers, and CLI/config layers to lower diagnose/modify/execute tokens; whitelist data, kernels, auth/network, and toolchains.

## What this changes
- **Refactor target moves from files to repositories.**
  When context cost dominates, rebuilding around a frozen public spec beats incremental cleanup that preserves legacy layout and glue.
- **Verification becomes the durable product.**
  Capability graphs, knock-out-validated frozen checks, deterministic verifiers, explicit gap statuses, and prerequisite-enforcing tools outlive any one prompt.
- **Feature selection becomes legitimate scoping.**
  Core-vs-All with locked foundations turns 70–95% cuts from vanity metrics into product decisions when features are truly unneeded.
- **Cost reporting must include agents.**
  Size delta plus frozen-pass rate, dollars, wall time, and downstream nano/original token ratios beats accuracy-only scoreboards.
- **Smaller is not automatically better.**
  Without independent equivalence oracles, human studies, and multi-repo replication, this is a strong pipeline demo, not a general law.

## Verdict
- Nanolize earns attention: controlled Python wins are real, with larger cuts, all frozen checks green, roughly half the cost and a quarter the time vs. Goal mode.
- It does not earn blind trust: correctness is self-certified, top percentages mix deletion with simplification, and downstream savings rest on one repo.
- The sensible path is a scoped, instrumented trial on one stable service with Succeeded-gated promotion and parallel retention of the original.
  Overall: **trial**
