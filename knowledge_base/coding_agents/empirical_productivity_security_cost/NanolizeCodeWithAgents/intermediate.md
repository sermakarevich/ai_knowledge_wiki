> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Nanolize Code with Agents — Intermediate

## The problem

Mature open-source libraries accumulate years of optional features, compatibility shims, and layered abstractions that no single author designed all at once.

Agent-written code makes this growth faster, because code-generating agents add new code far more quickly than anyone consolidates or removes old structure.

That bloat matters twice over: it raises cognitive load for human maintainers, and it directly raises token cost for coding agents, which must read, trace, and reason across more files, more dependencies, and more dispatch logic.

Editing such a repository in place leaves its file layout and legacy abstractions intact, so there is little room to shrink no matter how many lines are trimmed.

Shortening lines without changing structure therefore does not solve the problem, since the wrappers, registries, and compatibility paths an agent must trace all remain.

Nanolize reframes the task at repository scale: instead of patching the old tree, rebuild a compact nano repository from scratch in an empty workspace.

The rebuild follows a behavioral specification of the public interfaces that callers actually rely on, keeping only essential comments and documentation.

Depending on what the user selects, the rewrite preserves either the full repository behavior or only chosen features together with the dependencies those features require.

The central risk is that writing code directly against visible tests invites shortcuts such as hard-coding expected outputs, tailoring tests to bugs in the new code, or weakening checks until they pass.

Preventing those shortcuts through isolation between writing and checking is treated as a first-class design requirement rather than an afterthought.

In short, the problem is structural bloat that inflates both human effort and agent token budgets, and the proposed answer is a verified rebuild rather than another round of edits.

## Main ideas

1. **Rebuild-from-scratch specification-driven rewriting.** Nanolize never patches the original tree in place but has an author agent implement the selected capabilities anew in an empty workspace. The behavioral specification fixes public interfaces, type signatures, configuration defaults, command-line flags, and observable behavior while leaving internal file layout and helper names unconstrained. Larger repositories are partitioned into dependency-ordered scopes that are written layer by layer before merging, so independent scopes within one layer proceed together. Whitelisted files such as data tables, hand-tuned kernels, and toolchain configurations pass through unchanged, with import and export consistency checked between rewritten and whitelisted code. Simplification happens in the initial rewrite itself rather than in post-hoc compression passes, and repairs always prioritize correctness over size without dropping selected features. Shared authoring rules consolidate duplicate logic while preserving signatures, diagnostics, and strings read at runtime.

2. **Anti-hacking firewall between writing and checking.** The core principle is anti-hacking to ensure functional consistency, enforced by strict view restrictions and tool prerequisites rather than by good intentions. The test designer reads original code, existing tests, and capability specifications but never sees new code, while the author works from the specification with test files and history blocked. The controller schedules work without reading source or judging outcomes, so no single agent can both write the code and grade it. Because prose specifications cannot capture every edge case, the author gets read-only reference access to targeted production sources, while copying, importing, or executing original code stays prohibited. The design blocks three cheating paths at once: weakening checks, faking test results, and delivering untested edits. Tests and baselines stay frozen under verifier control, checks run in an isolated sandbox with hidden sentinel tests that reject faked runs, and each verification pass binds to exact content hashes so any later edit demands a full retest.

3. **Freeze checks with knock-out validation and deterministic verification.** Existing suites are rarely sufficient for a full rewrite, since tests may be flaky, leave selected features uncovered, or import internal helpers the new implementation will drop. Freeze checks therefore filters, strengthens, and adapts tests on the original code before anything new is tested. Retained checks target public interfaces, tests touching internals are adapted onto public entry points, and purely descriptive assertions are marked unverified. Repeated runs on the original record a stable baseline and filter out flaky checks. Each selected capability leaf is then temporarily disabled in an isolated copy of the original through fault instrumentation, and when that loss goes undetected the test designer adds public-interface tests whose expected outputs are captured on the original. Every addition is accepted only after stability runs and successful knock-out detection. During verification, deterministic verifier code runs all frozen checks on each saved version and returns only concise failure summaries with test files hidden, screening failed and related checks during repair up to a bounded limit and ending in Succeeded, Completed with gaps, or Delivered with failures.

4. **Controller with forty modular tools and interactive target selection.** An interactive host agent statically indexes symbols and calls into a capability-graph tree with per-feature token counts and dependency requirements. The user starts from a Core or All preset, toggles optional capabilities while foundations stay locked, optionally consults a read-only assistant, and launches from a review page with live run and report pages for progress, repair passes, tokens, time, and per-capability results. Four roles of controller, author, test designer, and deterministic verifier act through forty modular tools with enforced prerequisites, so required steps cannot be skipped. Routine stages advance automatically while the controller decides at decision points such as using targeted check subsets for diagnosis, rolling back, merging disjoint changes, or exploring alternatives in separate workspaces. Beyond concurrent Freeze checks and Rewrite on opposite sides of the firewall, independent test-design, verification, and module-rewriting tasks run together by default. An optional parallel mode adds streaming check validation, cross-layer authoring, and split or speculative repair to trade extra agent tokens for shorter wall time under unchanged acceptance rules.

## How it works

The run begins with target selection, where the host agent maps the repository into a capability graph and the user chooses which capabilities the nano repository must keep.

That choice fixes the behavioral specification: the public surface that must stay compatible, plus the whitelisted files that pass through untouched.

Freeze checks and Rewrite then proceed in parallel on opposite sides of the firewall, so checking matures while writing proceeds and neither side can see the other.

On the checking side, existing tests are adapted onto public entry points, baselined through repeated runs on the original, hardened with new public-interface tests wherever knock-out faults go undetected, and finally frozen.

On the writing side, the author builds the new implementation scope by scope from the specification in a fresh workspace, consulting original production sources read-only and reorganizing modules freely.

Each candidate version then enters Verify, where the deterministic verifier installs it cleanly in a fresh environment and runs every frozen check.

Failures return to Rewrite as short summaries describing error types, failure locations in the new code, and truncated assertion diffs, never exposing test code itself.

Repair iterates within a bounded limit, screening failed and related checks before each full-suite rerun, and the controller may roll back to an earlier saved version, merge disjoint fixes, or explore rival fixes in separate workspaces.

Optional speed checks, when enabled, are frozen from documented benchmarks and capability-level microbenchmarks, then compared in interleaved rounds on the same machine once behavior passes, with unresolved slowdowns flagged as gaps rather than behavior failures.

Delivery selects the strongest saved version, binds it to its tested content hashes, and emits the nano repository together with a report covering behavior verification, code reduction, per-capability results, and repair history.

## Evidence

Across nine controlled full-repository Python rewrites, Nanolize shrinks source and configuration tokens by a mean of 45.3% fewer tokens than the corresponding originals, with per-repository reductions ranging from 36.0% fewer tokens than the original down to 59.2% fewer tokens than the original.

Those nine rewrites pass all 715 frozen behavior checks defined on the originals, compared with zero tolerated check failures under the Succeeded acceptance rule.

The same nine-repository comparison puts the single-agent Goal-mode baseline at 38.5% fewer tokens than the originals on average, which is a smaller mean reduction than the 45.3% fewer tokens than the originals achieved by Nanolize.

Goal mode additionally passes only 703 of 722 checks defined for its post-delivery evaluation, compared with 715 of 715 frozen checks passing for Nanolize, and it fails checks on four of the nine repositories versus zero repositories with failures for Nanolize.

Cost and time favor the pipeline as well: Nanolize averages $126.86 per repository versus $233.52 per repository for Goal mode, and about one hour fifteen minutes per repository versus about five hours twenty-eight minutes per repository for Goal mode, using the same model for both methods.

Across fourteen additional multi-language rewrites, source tokens fall by 58.8% fewer tokens than the originals on average, with all 603 frozen checks defined on the originals passing compared with zero allowed failures.

Within that set, seven full-feature rewrites reduce source tokens by amounts ranging from 19.8% fewer tokens than the original down to 62.0% fewer tokens than the original, including 42.5% fewer tokens than the original on accelerate while passing 153 of 153 checks defined on its original.

The seven feature-selected rewrites in the same set reduce source tokens by amounts ranging from 47.6% fewer tokens than the original down to 99.2% fewer tokens than the original, because the baseline counts unselected features that the rewrite intentionally drops.

Standout selections include 94.8% fewer tokens than the original on llama.cpp, 85.6% fewer tokens than the original on React, and 72.3% fewer tokens than the original on LongLive, each passing all of its frozen checks defined on the original.

Downstream usefulness is tested on Detectron2 with frozen examiner-defined tasks solved repeatedly in clean snapshots under identical settings: agents on the nano repository spend 36.5% fewer tokens than agents on the original repository when predicting outputs, and 35.1% fewer tokens than agents on the original repository when running the project end to end.

Inspection shows structural change rather than line shortening: Go uuid consolidates from 16 files in the original down to 6 files in the rewrite while preserving all 92 public exports counted in the original, and Detectron2 merges from 17 DensePose files in the original down to 2 files in the rewrite.

At class level, llm-awq collapses from 3 copy-pasted forward paths spanning 378 lines in the original down to 18 declarative lines in the rewrite over a shared base, while React replaces 11 hand-unrolled dispatchers in the original with a single factory shrinking from 1368 lines in the original down to 225 lines in the rewrite.

Safety tightens alongside size: Rust httparse falls from 43 unsafe blocks in the original down to 25 unsafe blocks in the rewrite, with all 12 undocumented unsafe blocks in the original eliminated down to zero in the rewrite.

Type-level hygiene follows the same pattern, with one TypeScript utility cutting compiler suppressions from 18 in the original down to 2 in the rewrite, another cutting untyped casts from 5 in the original down to 1 in the rewrite plus added pollution filtering, and Go uuid standardizing unlock-before-lock faults from 8 affected functions in the original down to zero in the rewrite.

## How to apply it

Start from the selection question rather than the code: decide whether you need the full repository or only a subset of capabilities, since feature selection contributes a large share of the reduction measured against the original token count.

Map the public surface before rewriting by indexing symbols and calls into a capability tree with per-feature costs and dependencies, so foundations stay locked while optional features can be toggled.

Freeze behavior before writing new code: adapt retained tests onto public entry points, baseline them with repeated runs on the original, and add tests wherever a disabled capability goes undetected.

Keep the author and the tests mutually blind throughout, granting at most read-only reference access to targeted production sources and letting only deterministic code decide what passes.

Rewrite in dependency order scope by scope, merging layer by layer, and pass data tables, tuned kernels, and toolchain files through as whitelisted files with import and export checks.

Verify every candidate in a clean environment against the full frozen suite, repair from concise failure summaries without exposing test files, and bind delivery to exact content hashes so no edit ships untested.

Track three outcomes separately: behavior failures that block delivery, gaps such as skipped flaky tests or unresolved slowdowns that ship explicitly labeled, and token reduction measured against the original.

Treat the reported cost of roughly one to three hours and on the order of one to two hundred dollars per repository versus the cost of manual consolidation as the planning anchor, and spend parallel-mode tokens only to shorten wall time since acceptance rules stay unchanged.
