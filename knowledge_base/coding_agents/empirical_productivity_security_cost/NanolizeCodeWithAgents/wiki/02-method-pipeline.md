[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Method: Roles, Pipeline, Firewall, and Rewriting
**In one sentence:** nanolize rewrites a bloated repository from scratch into a behavior-preserving nano repository by separating test design from code rewriting behind an anti-hacking firewall, freezing behavior checks, and verifying the rewrite with a deterministic verifier.
## Key points
- nanolize takes the original repository, its tests, and user-selected target features, returning a full-repository or feature-selected rewrite plus a verification report.
- The deterministic verifier requires clean install in a fresh environment and passage of all retained behavioral tests frozen on the original repository; code size in tokens is a soft objective secondary to correctness.
- Four core roles run the workflow: controller (scheduling, reads no source code), author (writes/repairs new code), test designer (adds public-interface tests), and verifier (deterministic execution, size tracking, delivery packaging).
- Forty modular tools (one per operation) enforce prerequisites so required steps cannot be skipped; routine stages advance automatically while the controller decides at decision points.
- The five-stage pipeline is Select target → Freeze checks + Rewrite (concurrent, opposite sides of the firewall) → Verify → Deliver, with failed checks returning to Rewrite as failure summaries without test code.
- The anti-hacking firewall blocks three cheats: weakening checks, faking test results (sandbox + two hidden sentinel tests), and delivering untested edits (content-hash binding requiring full retest after any edit).
- Verification ends in one of three statuses: Succeeded, Completed with gaps, or Delivered with failures; optional parallel mode accelerates freezing, authoring, and repair with unchanged acceptance rules.
---
## 2.1 Problem setup, target selection, and oversight
**Covers:** Sec. 2.1 (Fig. 3)

nanolize takes "an original repository, its tests and the target features the user selects" and, depending on whether the user keeps all capabilities or a subset, "returns a full-repository or feature-selected rewrite and a verification report."

The deterministic verifier "requires the rewrite to install cleanly in a fresh environment and pass all retained behavioral tests, which are fixed on the original repository before any new code is tested." When optional performance checking is enabled, "speed checks are frozen and verified alongside behavior, with unresolved slowdowns flagged as explicit verification gaps instead of behavior failures." "Code size, measured in tokens, serves as a soft objective secondary to behavioral correctness."

Because "only the user knows which optional features a project needs, and repository-scale runs take time and tokens," nanolize provides three web pages for target selection and run oversight:

| Page | Function |
|---|---|
| Review page (Fig. 3a) | Shows capability graph, per-feature token counts, and dependency requirements prepared by the host agent; user starts from recommended _Core features_ preset or _All features_, toggles optional capabilities while foundations and required dependencies stay locked, optionally consults a read-only assistant, clicks _Submit & start_ |
| Run page (Fig. 3b) | Monitors pipeline progress, repair passes (_Pass 1_, _Pass 2_), active roles, steps, tokens, and time in real time |
| Report page (Fig. 3c) | Shows behavior verification, code reduction, per-capability check results, and repair history |

![Target selection review and run pages](images/source-p3-1.png)

![Target selection report page](images/source-p3-2.png)

> Figure 3 — "Target selection and human oversight across three pages." (a) review page with agent-recommended preset, locked foundations/dependencies, and read-only assistant; (b) run page tracking stages and repair passes; (c) report page summarizing behavior checks and code reduction above the capability graph.

## 2.2 Roles, tools, and the flexible pipeline
**Covers:** Sec. 2.2 (Fig. 2)

Four core roles run the workflow: "The _controller_ is the top-level scheduling agent that decides what runs next without reading source code or judging check outcomes," coordinating "the _author_, an agent that writes and repairs the new code; the _test designer_, an agent that adds public-interface tests where coverage is missing; and the _verifier_, deterministic code that executes checks, tracks code size and packages delivery."

"The roles act through forty modular tools, one per operation ..., each enforcing its own prerequisites so required steps cannot be skipped. Routine stages advance automatically in a default order, while the controller chooses the next tool at decision points."

The five-stage pipeline:

1. Interactive _host agent_ statically indexes the repository's symbol and call structure, organizes features into a tree called the _capability graph_, and prepares the behavioral specification.
2. **Select target**: the user chooses desired capabilities on this graph to launch the run.
3. **Freeze checks** + **Rewrite** run concurrently on opposite sides of the firewall: Freeze checks validates existing tests on the original repository, has the test designer fill coverage gaps, records a stable baseline, and freezes behavior checks; Rewrite has the author build the new implementation from the behavioral specification in a fresh workspace.
4. **Verify** runs the frozen behavior checks on each saved version and records code size; "Failed checks return to **Rewrite** as _failure summaries_ without test code to guide repair."
5. **Deliver** outputs the selected nano repository and its verification report.

Tool-level control adds flexibility and parallelism: "Once the first full check completes, the controller steers repair and delivery: it can run targeted check subsets for rapid diagnosis, roll back to an earlier version, merge disjoint file changes across saved versions, or explore alternative fixes in separate workspaces." Beyond Freeze checks/Rewrite parallelism, "nanolize executes independent test-design, verification and module-rewriting tasks concurrently by default."

## 2.3 Anti-hacking firewall and safeguards
**Covers:** Sec. 2.3 (Fig. 2 top right; Fig. 4a,b)

"To uphold _anti-hacking to ensure functional consistency_, nanolize isolates code writing from checking behind a strict firewall." "Without this boundary, shortcuts are easier than genuine simplification: test designers could tailor tests to bugs in the new code, authors could hard-code visible test cases, and the controller could weaken editable checks to pass."

View restrictions:

- In test design, "the test designer reads the original code, existing tests and capability specifications, never the new code."
- In code rewriting, "the author works from the behavioral specification in an empty workspace with all test files and commit history blocked; the controller sees neither source code nor tests."
- Because "prose specifications cannot capture every subtle edge case or type detail, the author is granted read-only reference access to the original production source of the targeted capabilities and their dependencies, while copying, importing or executing original code is prohibited."

The firewall blocks three ways to cheat:

1. Agents _cannot weaken checks_: "Tests and baselines stay frozen under the verifier's sole control: neither the author nor the controller can edit or skip a frozen check, diagnostic subsets never count for delivery, and only the user can authorize new checks."
2. Agents _cannot fake test results_: "Checks execute in an isolated sandbox with a read-only filesystem and no network access by default, hiding the original checkout and job state while blocking imports of preinstalled copies of the target package." "Each test run also injects two hidden verifier-owned _sentinel_ tests, one required to pass and one required to fail; the verifier rejects any run in which the failing sentinel passes, a sentinel disappears, or production code accesses test-runner internals."
3. Agents _cannot deliver untested edits_: "Every verification pass is bound to the tested files' exact content hashes, so any subsequent edit, even to shrink code size, invalidates the pass and requires a full retest before delivery."

![Test design, rewriting, and verification firewall](images/source-p4-1.png)

![Verification delivery statuses](images/source-p4-2.png)

> Figure 4 — "Test design, code rewriting, and verification across the anti-hacking firewall." (a) test design combining existing and new public-interface tests filtered via feature-disabling knock-out checks; (b) rewriting across a central firewall blocking tests from the author and nano code from the test designer; (c) verification issuing _Succeeded_, _Completed with gaps_, or _Delivered with failures_.

## 2.4 Freezing behavior checks and verification
**Covers:** Sec. 2.4 (Fig. 4a,c)

"Existing test suites rarely suffice for a full rewrite: tests may be flaky, leave selected features uncovered, or import internal helpers that a new implementation drops. **Freeze checks** therefore filters, strengthens and adapts tests on the original code before freezing them."

Steps:

- Adapt existing checks onto public behavior and record the _baseline_: retain checks targeting public interfaces, adapt tests touching internal helpers or excluded features onto public entry points, mark assertions on purely descriptive comments or docstrings as unverified; repeated runs on the original repository record a stable baseline and filter out flaky checks.
- Knock-out validation: "temporarily disables (_knocks out_) each selected capability leaf in an isolated copy of the original repository via automated fault instrumentation across interpreted and compiled languages, then reruns the related checks." When a knock-out goes undetected, "the _test designer_ adds public-interface tests whose expected outputs are captured on the original repository; each addition is accepted only after passing repeated stability runs and catching the knock-out."
- Optional performance freezing: freezes "speed checks from documented repository benchmarks and capability-level microbenchmarks validated with injected slowdowns. Once behavioral checks pass, it compares the original and rewritten implementations in interleaved rounds on the same machine."

During **Verify**, "the verifier runs all frozen checks on the candidate code and returns concise failure summaries (error types, failure locations in the new code and truncated assertion diffs) while keeping test files hidden. Each repair screens failed and related checks before rerunning the full suite, up to a bounded repair limit." At termination, nanolize "selects the strongest saved version" with one of three statuses:

| Status | Meaning |
|---|---|
| _Succeeded_ | Every frozen check passes without unverified items |
| _Completed with gaps_ | All executed checks pass but verification gaps remain (e.g., skipped flaky original tests or unresolved speed checks) |
| _Delivered with failures_ | Behavior check failures remain |

## 2.5 Specification-driven rewriting
**Covers:** Sec. 2.5 (Fig. 5)

"On the writing side of the firewall, the author implements the nano repository from the behavioral specification in an empty workspace, reorganizing modules and functions freely around the selected capabilities." The specification "fixes public interfaces, type signatures, configuration defaults, CLI flags and observable behavior ..., flagging details left open by static analysis while leaving internal file layout and helper names unconstrained."

For larger repositories, "nanolize partitions selected capabilities into dependency-ordered scopes: by default, independent scopes within each dependency layer are written concurrently layer by layer before merging, while optional cross-layer authoring is supported in parallel mode."

The specification lists _whitelisted files_ — "such as literal data tables, hand-tuned GPU or device kernels, toolchain configurations and user-specified paths. Whitelisted files pass directly into the nano repository, and the verifier statically checks module imports and exports between rewritten and whitelisted code."

"Structural simplification occurs in the initial rewrite without post-hoc compression passes, and repairs always prioritize behavioral and performance correctness over the soft size target without dropping selected features." The author follows shared authoring rules: "consolidates duplicate logic, preserves public signatures, diagnostics and runtime-read strings, and omits redundant prose comments beyond brief notes on non-obvious contracts."

![Specification components and rewriting flow](images/source-p5-1.png)

![Whitelisted files handling](images/source-p5-2.png)

> Figure 5 — "Specification-driven rewriting from scratch." (a) behavioral specification with five components (_API_, _Behavior_, _Config_, _CLI_, whitelisted files); (b) author building nano code from spec blocks in an empty workspace, consulting original code read-only, with whitelisted blocks passing through unchanged.

## 2.6 The parallel option
**Covers:** Sec. 2.6 (Fig. 6)

"Beyond the cross-stage concurrency of **Freeze checks** and **Rewrite** and the default same-layer concurrency across capability scopes, nanolize provides an optional _parallel mode_ targeting three within-stage bottlenecks: check freezing, initial authoring and repair."

| Stage | Serial behavior | Parallel mode |
|---|---|---|
| Freeze checks (Fig. 6a) | Designs leaf tests one after another, re-executes baseline suite at end | _Streaming_ validation: each leaf's stability and knock-out checks run immediately once its test designer finishes while remaining leaves continue; when retained capability set is unchanged, rebinds recorded baseline directly instead of rerunning |
| Rewrite (Fig. 6b) | Layer-by-layer authoring waits for foundational Layer 1 before dependent Layer 2 | _Cross-layer authoring_: scopes across all dependency layers written concurrently in isolated workspaces (possible because the specification fixes public interfaces plus read-only upstream-source access), then merged into a single candidate before **Verify** |
| Repair (Fig. 6c) | One author fixes every failure in turn | _Split repair_ (disjoint-scope failures assigned to concurrent authors, merged changes verified together) or _speculative repair_ (multiple authors explore alternative fixes for coupled/stubborn failures, strongest verified version retained); each counts as one step toward the repair limit |

"All three stages retain the same verification and acceptance criteria ...: parallel mode trades extra agent tokens for shorter wall time without relaxing any check."

![Within-stage parallelism](images/source-p6-1.png)

![Parallel repair modes](images/source-p6-2.png)

> Figure 6 — "Within-stage parallelism in nanolize." Serial versus Parallel for (a) streaming check freezing, (b) cross-layer authoring of dependent layers (Layer 1: A, B; Layer 2: C, D), and (c) parallel/speculative repair, "under unchanged acceptance rules."
