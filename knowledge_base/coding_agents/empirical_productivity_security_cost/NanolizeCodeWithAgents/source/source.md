# Nanolize Code with Agents
Source: https://arxiv.org/pdf/2612.10354
Kind: pdf
Fetched: 2026-12-10T16:36:47.718746+00:00
Tool: pdfparse

2026-12-8

## **nanolize Code with Agents**


**NVIDIA Research Efficient AI Team and Singapore Lab**


          - **[GitHub Code](https://github.com/NVlabs/nanolize)**           - **[Project Page](https://nvlabs.github.io/nanolize/)**


**Abstract:** Modern open-source libraries accumulate years of optional features, compatibility layers and scattered abstractions, and

agent-written code accelerates this growth. This bloat raises cognitive load, leading directly to higher token costs for coding agents to
understand, modify and run code. Simply compressing line counts does not remove this structural clutter. We present _**nanolize**_, which

rewrites software repositories across diverse domains and programming languages into compact implementations that preserve the
behavior of all or selected features and cut downstream token cost. _**nanolize**_ separates rewriting from verification. An agent rewrites

the repository from scratch using a behavioral specification of the original. Tests and baseline outputs on the original repository are

strengthened and frozen as behavior checks before testing any new code, verifying that the rewrite preserves the selected behavior.
Across nine open-source repositories, including Detectron2, a well-known, large-scale computer vision framework, _**nanolize**_ reduces

code size measured in tokens by 45.3% on average while passing all 715 frozen behavior checks. On 14 additional repositories,
_**nanolize**_ cuts code size by 58.8% on average and passes all 603 frozen checks across seven languages, including C, C++, Rust and

Go. On separate downstream Detectron2 understanding tasks, agents use 36.5% fewer tokens with the rewrite than with the original.



![](../images/source-p1-1.png)

![](../images/source-p1-2.png)

















Figure 1 _|_ _**nanolize**_ **code with agents**, illustrated with Detectron2. Selected features and their dependencies glow green
as other nodes fade. Their behavioral specifications guide the rewrite. Nine full-repository rewrites averaged 45.3%
fewer source and configuration tokens (excluding whitelisted files) and passed all 715 frozen behavior checks (Tab. 1).


### **1. Introduction**

As coding agents take on more software tasks, repositories
already layered with years of optional features, compatibility layers and scattered abstractions grow faster than ever.
This bloat raises the cognitive load of understanding, modifying and running code, slowing developers and directly
raising token costs for coding agents [17, 42, 48]. Yet simply compressing code into fewer lines does not lower this
cognitive load; the codebase needs clearer module structure and fewer unnecessary dependencies. To this end, we
present _**nanolize**_, which rewrites a bloated repository into
a compact _nano_ repository (Fig. 1), removing redundant
structure while preserving either full-repository behavior
or only selected features and their required dependencies.


Achieving such structural reduction requires rethinking
how codebases are simplified. Editing an existing codebase in place leaves its file layout and legacy abstractions
intact, giving little room to shrink. _**nanolize**_ does not mod

Contributors are listed before the references.
© 2026 NVIDIA. All rights reserved.



ify the codebase in place. Instead, it rebuilds the repository
from scratch in a fresh workspace. The rebuild follows a
_behavioral specification_ of the public interfaces callers rely
on, retaining only essential comments and documentation.
Ensuring the rebuilt code matches this specification requires tests. Yet writing code directly against tests invites
shortcuts—such as overfitting to test cases, weakening
checks, or copying the original code. Preventing these
shortcuts is essential for producing a high-quality, faithful rewrite. _**nanolize**_ addresses this through the principle
of _anti-hacking to ensure functional consistency_ (Fig. 2,
top), enforced by a firewall between writing and checking
roles. Across this boundary, a _test designer_ strengthens
and freezes behavior checks on the original repository
without ever seeing new code, an _author_ agent writes new
code without ever seeing test files, and deterministic _veri-_
_fier_ code rather than a model decides what passes.


After an interactive _host agent_ maps the repository’s capabilities and the user selects the target features, a top-level

_**nanolize**_ Code with Agents



![](../images/source-p2-1.png)

![](../images/source-p2-2.png)





































Figure 2 _|_ **Overview** **of** _**nanolize**_ **.** **Top:** four roles and the core design principle, anti-hacking to ensure functional
consistency. A firewall keeps the author from seeing any tests and the test designer from seeing any new code. **Middle:**
roles act by calling forty self-checking tools. **Bottom:** the controller drives a flexible and parallel five-stage pipeline
from a bloated repository to a nano repository, freezing behavior checks and rewriting code in parallel on opposite sides
of the firewall while feeding verification results back for repair.



_controller_ drives the remaining workflow by calling forty
modular tools (Fig. 2, middle and bottom). Dedicated tools
validate and expand original tests to freeze the behavior
checks and baseline, run the author in fresh workspaces to
write or merge versions, check new code against the frozen
checks and track code size, and generate the delivery report. By calling these tools as needed, the controller sends
failure summaries without exposing test code to guide repairs, rolls back or combines saved versions, and delivers
the nano repository without relaxing any frozen check.


We evaluate _**nanolize**_ across 23 open-source repositories
in seven programming languages, from a TOML parser to
Detectron2 (Tabs. 1 and 2). Across nine controlled fullrepository rewrites, every rewrite is smaller than its original, reducing code size measured in tokens by 36.0% to
59.2% (45.3% mean) with all 715 frozen behavior checks
passing (Tab. 1). Across 14 additional multi-language
repositories, code size falls by 58.8% on average with all
603 frozen behavior checks passing (Tab. 2). We also compare coding agents on the original and rewritten versions
of Detectron2. On downstream tasks, agents using the
rewrite spend 36.5% fewer tokens predicting outputs and
35.1% fewer running the project end to end (Sec. 3.2).


### **2. Method**

_**nanolize**_ rewrites a bloated repository into a nano repository that preserves the selected behavior and lowers comprehension effort and agent token cost. Large reductions
require rewriting from scratch rather than patching code
in place, which in turn requires separating code rewriting
from test design so agents cannot game the evaluation.
Sec. 2.1 defines the problem setup, user target selection
and oversight (Fig. 3), and Sec. 2.2 presents the roles,
tools and five-stage pipeline (Fig. 2). Sec. 2.3 and 2.4
explain the anti-hacking firewall, freezing behavior checks
and verification (Fig. 4), followed by specification-driven
rewriting from scratch (Sec. 2.5, Fig. 5) and optional parallel execution (Sec. 2.6, Fig. 6).


**2.1.** **Problem Setup, Target Selection, and Oversight**


_**nanolize**_ takes an original repository, its tests and the target
features the user selects. Depending on whether the user
keeps all capabilities or a subset, it returns a full-repository
or feature-selected rewrite and a verification report.


The deterministic _verifier_ requires the rewrite to install
cleanly in a fresh environment and pass all retained behavioral tests, which are fixed on the original repository


2

_**nanolize**_ Code with Agents



![](../images/source-p3-1.png)

![](../images/source-p3-2.png)

































Figure 3 _|_ **Target selection and human oversight across three pages.** (a) On the review page, the user starts from the
agent-recommended preset ( _Core features_ ) or _All features_, toggles optional capabilities while foundations and required
dependencies stay locked, optionally consults a read-only assistant, and clicks _Submit & start_ . (b) On the run page, the
user tracks live progress across stages and repair passes ( _Pass 1_, _Pass 2_ ), active roles, steps, tokens and time. (c) The
report page summarizes behavior checks and code reduction above the capability graph, check results and repair history.



before any new code is tested. When optional performance
checking is enabled, speed checks are frozen and verified
alongside behavior, with unresolved slowdowns flagged
as explicit verification gaps instead of behavior failures.
Code size, measured in tokens, serves as a soft objective
secondary to behavioral correctness.


Only the user knows which optional features a project
needs, and repository-scale runs take time and tokens.
_**nanolize**_ therefore provides three web pages for target
selection and run oversight (Fig. 3). Before a run, the _re-_
_view page_ (Fig. 3a) shows the repository’s capability graph,
per-feature token counts and dependency requirements prepared by the host agent; starting from the recommended
_Core features_ preset or _All features_, the user selects which
optional capabilities to keep while foundational and required dependencies remain locked. During execution,
the _run page_ (Fig. 3b) monitors pipeline progress, repair
passes and resource usage in real time. After delivery, the
_report_ _page_ (Fig. 3c) shows behavior verification, code
reduction, per-capability check results and repair history.


**2.2.** **Roles, Tools, and the Flexible Pipeline**


Four core roles run the workflow (Fig. 2, top left). The _con-_
_troller_ is the top-level scheduling agent that decides what
runs next without reading source code or judging check
outcomes. It coordinates three roles: the _author_, an agent
that writes and repairs the new code; the _test designer_, an



agent that adds public-interface tests where coverage is
missing; and the _verifier_, deterministic code that executes
checks, tracks code size and packages delivery.


The roles act through forty modular tools, one per operation (Fig. 2, middle), each enforcing its own prerequisites
so required steps cannot be skipped. Routine stages advance automatically in a default order, while the controller
chooses the next tool at decision points.


The five-stage pipeline (Fig. 2, bottom) begins with an
interactive _host agent_, which statically indexes the repository’s symbol and call structure, organizes its features
into a tree called the _capability graph_, and prepares the
behavioral specification. In **Select target**, the user chooses
the desired capabilities on this graph to launch the run.


Two stages run concurrently on opposite sides of the firewall. In **Freeze checks**, _**nanolize**_ validates existing tests
on the original repository, has the test designer fill coverage gaps, records a stable baseline and freezes the behavior
checks. In **Rewrite**, the author builds the new implementation from the behavioral specification in a fresh workspace.


Once both stages finish, **Verify** runs the frozen behavior
checks on each saved version and records its code size.
Failed checks return to **Rewrite** as _failure summaries_ without test code to guide repair. Finally, **Deliver** outputs the
selected nano repository and its verification report.


Tool-level control makes this pipeline both flexible and


3

![](../images/source-p4-1.png)

![](../images/source-p4-2.png)









_**nanolize**_ Code with Agents

























Figure 4 _|_ **Test design, code rewriting, and verification across the anti-hacking firewall.** (a) _Test design_ combines
existing tests with newly written public-interface tests and filters them via feature-disabling knock-out checks to freeze
the _behavior checks_ . (b) _Code rewriting_ builds _nano code_ from the behavioral specification across a central firewall that
blocks tests from reaching the author and nano code from reaching the test designer. (c) _Verification_ runs the frozen
behavior checks against the nano code, summarizes any failures without test code, and issues a delivery report stating
whether the run _Succeeded_, _Completed with gaps_ (such as unverified or flaky original checks) or _Delivered with failures_ .



parallel (Fig. 2, left link). Once the first full check completes, the controller steers repair and delivery: it can
run targeted check subsets for rapid diagnosis, roll back
to an earlier version, merge disjoint file changes across
saved versions, or explore alternative fixes in separate
workspaces. Beyond running **Freeze checks** and **Rewrite**
in parallel, _**nanolize**_ executes independent test-design, verification and module-rewriting tasks concurrently by default, and offers an optional parallel mode that further
accelerates check freezing, authoring and repair (Sec. 2.6).


**2.3.** **Anti-Hacking Firewall and Safeguards**


To uphold _anti-hacking to ensure functional consistency_,
_**nanolize**_ isolates code writing from checking behind a
strict firewall (Fig. 2, top right). Without this boundary,
shortcuts are easier than genuine simplification: test designers could tailor tests to bugs in the new code, authors
could hard-code visible test cases, and the controller could
weaken editable checks to pass.


Fig. 4a,b illustrates how each role’s view is restricted. In
test design (Fig. 4a), the test designer reads the original
code, existing tests and capability specifications, never the
new code. In code rewriting (Fig. 4b), the author works
from the behavioral specification in an empty workspace
with all test files and commit history blocked; the controller sees neither source code nor tests. Because prose
specifications cannot capture every subtle edge case or
type detail, the author is granted read-only reference access to the original production source of the targeted capabilities and their dependencies, while copying, importing



or executing original code is prohibited.


Backed by the verifier, this firewall blocks three ways to
cheat. First, agents _cannot weaken checks_ . Tests and baselines stay frozen under the verifier’s sole control: neither
the author nor the controller can edit or skip a frozen check,
diagnostic subsets never count for delivery, and only the
user can authorize new checks.


Second, agents _cannot fake test results_ . Checks execute
in an isolated sandbox with a read-only filesystem and no
network access by default, hiding the original checkout
and job state while blocking imports of preinstalled copies
of the target package. Each test run also injects two hidden
verifier-owned _sentinel_ tests, one required to pass and one
required to fail; the verifier rejects any run in which the
failing sentinel passes, a sentinel disappears, or production
code accesses test-runner internals.


Third, agents _cannot deliver untested edits_ . Every verification pass is bound to the tested files’ exact content hashes,
so any subsequent edit, even to shrink code size, invalidates the pass and requires a full retest before delivery.


**2.4.** **Freezing Behavior Checks and Verification**


Existing test suites rarely suffice for a full rewrite: tests
may be flaky, leave selected features uncovered, or import
internal helpers that a new implementation drops. **Freeze**
**checks** therefore filters, strengthens and adapts tests on
the original code before freezing them (Fig. 4a).


First, _**nanolize**_ adapts existing checks onto public behavior
and records the _baseline_ . It retains checks that already


4

_**nanolize**_ Code with Agents



![](../images/source-p5-1.png)

![](../images/source-p5-2.png)



























Figure 5 _|_ **Specification-driven rewriting from scratch.** (a) The behavioral specification defines five components ( _API_,
_Behavior_, _Config_, _CLI_ and _whitelisted files_ such as device kernels and data tables) while leaving internal file layout and
helper names free. (b) In an empty workspace, the author builds _Nano code_ from specification blocks ( _Spec blocks_ ),
consulting module-specific files from the _Original code_ only as a read-only blueprint for open details, while whitelisted
blocks pass directly into _Nano code_ unchanged.



target public interfaces, adapts tests that touch internal
helpers or excluded features onto public entry points, and
marks assertions on purely descriptive comments or docstrings as unverified. Repeated runs on the original repository record a stable baseline and filter out flaky checks.


To verify that the suite detects broken features, _**nanolize**_
temporarily disables ( _knocks out_ ) each selected capability leaf in an isolated copy of the original repository via
automated fault instrumentation across interpreted and
compiled languages, then reruns the related checks. When
a knock-out goes undetected, the _test designer_ adds publicinterface tests whose expected outputs are captured on the
original repository; each addition is accepted only after
passing repeated stability runs and catching the knock-out.


When optional performance checking is enabled, _**nanolize**_
also freezes speed checks from documented repository
benchmarks and capability-level microbenchmarks validated with injected slowdowns. Once behavioral checks
pass, it compares the original and rewritten implementations in interleaved rounds on the same machine.


During **Verify** (Fig. 4c), the verifier runs all frozen checks
on the candidate code and returns concise failure summaries (error types, failure locations in the new code and
truncated assertion diffs) while keeping test files hidden.
Each repair screens failed and related checks before rerunning the full suite, up to a bounded repair limit. At
termination, _**nanolize**_ selects the strongest saved version



and assigns one of three statuses: _Succeeded_ when every
frozen check passes without unverified items; _Completed_
_with gaps_ when all executed checks pass but verification
gaps remain (such as skipped flaky original tests or unresolved speed checks); and _Delivered with failures_ when
behavior check failures remain.


**2.5.** **Specification-Driven Rewriting**


On the writing side of the firewall, the author implements
the nano repository from the behavioral specification in
an empty workspace, reorganizing modules and functions
freely around the selected capabilities (Fig. 5b). The specification fixes public interfaces, type signatures, configuration defaults, CLI flags and observable behavior (Fig. 5a),
flagging details left open by static analysis while leaving
internal file layout and helper names unconstrained. For
larger repositories, _**nanolize**_ partitions selected capabilities
into dependency-ordered scopes: by default, independent
scopes within each dependency layer are written concurrently layer by layer before merging, while optional crosslayer authoring is supported in parallel mode (Sec. 2.6).


The specification lists the _whitelisted_ _files_ (Fig. 5a,b),
such as literal data tables, hand-tuned GPU or device kernels, toolchain configurations and user-specified paths.
Whitelisted files pass directly into the nano repository, and
the verifier statically checks module imports and exports
between rewritten and whitelisted code.


5

_**nanolize**_ Code with Agents



![](../images/source-p6-1.png)

![](../images/source-p6-2.png)













































Figure 6 _|_ **Within-stage** **parallelism** **in** _**nanolize**_ **.** Each panel contrasts sequential execution ( _Serial_ ) with parallel
execution ( _Parallel_ ) under unchanged acceptance rules. (a) _Streaming check freezing_ validates each leaf’s tests as soon as
its test designer finishes and rebinds the recorded baseline without rerunning checks when the capability set is unchanged.
(b) _Cross-layer_ _authoring_ writes dependent capability layers (Layer 1: _𝐴, 𝐵_ ; Layer 2: _𝐶, 𝐷_ ) concurrently before
merging and verifying. (c) _Parallel & speculative repair_ either fixes independent scope failures concurrently before a
single check ( _Split_ ) or explores alternative fixes for the same failure and keeps the best verified version ( _Speculate_ ).



Structural simplification occurs in the initial rewrite without post-hoc compression passes, and repairs always prioritize behavioral and performance correctness over the soft
size target without dropping selected features. Guided by
a shared set of authoring rules, the author consolidates duplicate logic, preserves public signatures, diagnostics and
runtime-read strings, and omits redundant prose comments
beyond brief notes on non-obvious contracts.


**2.6.** **The Parallel Option**


Beyond the cross-stage concurrency of **Freeze checks** and
**Rewrite** (Sec. 2.2) and the default same-layer concurrency
across capability scopes (Sec. 2.5), _**nanolize**_ provides an
optional _parallel mode_ targeting three within-stage bottlenecks: check freezing, initial authoring and repair (Fig. 6).


In **Freeze checks** (Fig. 6a), sequential execution designs
leaf tests one after another and re-executes the baseline
suite at the end. Parallel mode instead _streams_ validation: each capability leaf’s stability and knock-out checks
run immediately once its test designer finishes while remaining leaves continue in parallel, and when the retained
capability set is unchanged, _**nanolize**_ rebinds the recorded
baseline directly instead of rerunning it.


For **Rewrite** (Fig. 6b), even layer-by-layer authoring waits
for foundational capabilities (Layer 1) before starting dependent ones (Layer 2). Parallel mode removes this barrier



via _cross-layer authoring_ : because the behavioral specification fixes public interfaces and each author has read-only
access to the original source of upstream dependencies
(Sec. 2.3), scopes across all dependency layers are written
concurrently in isolated workspaces and merged into a
single candidate before **Verify** .


To accelerate repair (Fig. 6c), parallel mode offers two
alternatives to one author fixing every failure in turn. Each
counts as one step toward the repair limit (Sec. 2.4). When
failures fall in disjoint capability scopes, _split repair_ assigns concurrent authors to the failing scopes and verifies
their merged changes together; for coupled or stubborn
failures, _speculative repair_ has multiple authors explore alternative fixes in parallel, evaluates each candidate against
the frozen suite, and retains the strongest version.


All three stages retain the same verification and acceptance
criteria (Fig. 6, bottom): parallel mode trades extra agent
tokens for shorter wall time without relaxing any check.

### **3. Experiments**


We evaluate _**nanolize**_ across 23 open-source repositories in
seven programming languages, measuring code-size reduction, frozen behavior-check pass rates, cost and wall-clock
time across full-repository and feature-selected rewrites
(Sec. 3.3). We also evaluate downstream coding-agent


6

_**nanolize**_ Code with Agents



![](../images/source-p7-1.png)

![](../images/source-p7-2.png)















Figure 7 _|_ **Downstream task-cost evaluation.** Outside the rewriting pipeline, frozen tasks across four engineering
categories are solved repeatedly ( _×𝑛_ ) in isolated snapshots of the original and nano repositories; hidden test scripts and
a judge agent check task correctness after the solver finishes, and passed runs proceed to token and runtime measurement
summarized in the cost report with 95% confidence intervals.



token cost (Sec. 3.2) and analyze structural and safety
improvements inside rewritten repositories (Sec. 3.4).


**3.1.** **Experimental Setup**


**Repositories.** The 23 repositories span Python, C, C++,
Rust, Go, JavaScript and TypeScript across two complementary settings. First, a controlled full-repository
comparison against native _Goal mode_ covers nine Python
repositories (Tab. 1): tomli (TOML parsing), pythondotenv (environment configuration), bidict (bidirectional mappings), tqdm (progress bars), moreitertools (iterator combinators), packaging (packaging specifications), requests (HTTP), click
(command-line interfaces) and full-repository Detectron2
(object detection and segmentation [44]). Second, a
broader multi-language and feature-selected evaluation
covers 14 additional repositories spanning distributed training, 3D reconstruction, LLM quantization, serving and
inference, video generation, web UI frameworks, reverse
engineering, compression, networking and developer utilities (Tab. 2).


**Models** **and** **execution.** In the controlled comparison
(Tab. 1), we compare _**nanolize**_ against native _Goal mode_,
a single-agent autonomous baseline instructed to simplify
the repository directly in one long-horizon run without
_**nanolize**_ ’s verification firewall or behavioral specification.
Both methods are asked to reduce each repository’s size
while retaining its full public feature set, using Claude
Fable 5.2 on all nine repositories.


**Pipeline** **metrics.** For each run, we report percentage
change in code size (measured in tokens), passing frozen
behavior checks, cost and wall-clock time. Code-size



change is measured across source and configuration files
in Tab. 1 and across source files in Tab. 2, excluding
whitelisted files from both numerator and denominator
and omitting tests (including embedded unit tests). On
feature-selected rewrites, the original count includes unselected features, capturing the combined reduction from
rewriting and feature selection. Summary rows report unweighted per-repository means for size change, cost and
time, and pooled totals for behavior checks.


**3.2.** **Downstream Task-Cost Evaluation**


To test whether compact rewrites lower downstream agent
cost, we evaluate coding agents on frozen tasks across
the original and rewritten repositories (Fig. 7). An isolated _examiner_ defines tasks from the reference repository
across four categories: _understand_ (predict outputs for unseen inputs with source evidence), _diagnose_ (reproduce a
fault and identify its cause), _modify_ (implement a targeted
change without regressions) and _execute_ (run the project
end to end in a clean environment).


Each task is solved repeatedly in clean snapshots of both
repositories under identical model and runner settings,
with Git history and acceptance checks hidden; modified tests are restored before grading via deterministic
test scripts ( _modify_, _execute_ ) and a rubric-based _judge_
agent ( _understand_, _diagnose_ ). Across passed runs, token
usage and runtime are aggregated via geometric means
and compared as nano / original ratios with 95%
Welch _𝑡_ confidence intervals on log-transformed counts.
On Detectron2, coding agents working on the rewritten
repository spent 36.5% fewer tokens to understand the
code and 35.1% fewer to run it end to end than on the


7

_**nanolize**_ Code with Agents


Table 1 _|_ **Full-repository rewrites of nine open-source repositories with** _**nanolize**_ **and native Goal mode.** Code
Size Δ is the percentage change in source and configuration tokens, excluding whitelist files and non-code files. The
summary row averages code-size change, cost and time per repository and pools behavior check counts.



![](../images/source-p8-1.png)



original repository.


**3.3.** **Main Rewriting Results**


**Full-repository rewrites across nine repositories.** Tab. 1
compares full-repository rewrites across nine Python
repositories. _**nanolize**_ shrinks every repository by 36.0%
to 59.2% (45.3% on average) while passing all 715 frozen
behavior checks, averaging $126.86 and 1h 15min per
repository. By contrast, single-agent Goal mode achieves
a smaller mean reduction (38.5%), fails behavior checks
on four of the nine repositories (703/722 overall), and
requires nearly twice the cost ($233.52) and over four
times the wall-clock time (5h 28min). _**nanolize**_ uses its
frozen checks inside the repair loop, whereas Goal mode
is evaluated on its frozen check suite after delivery.


**Further repositories and languages.** Tab. 2 extends the
evaluation to 14 additional repositories across seven languages, covering seven full-feature rewrites and seven
feature-selected rewrites. The full-feature rewrites reduce source tokens by 19.8% to 62.0% (such as 42.5%
on accelerate, passing 153/153 checks in 2h 23min
at $274.04), while the feature-selected rewrites reduce
source tokens by 47.6% to 99.2%, including 94.8%
on llama.cpp, 85.6% on React and 72.3% on
LongLive. Across all 14 repositories, source tokens
fall by 58.8% on average with all 603 frozen behavior
checks passing, at a mean cost of $168.78 and 3h 12min
per repository.


**3.4.** **Analysis of Rewritten Code**


To examine what changes inside a rewritten repository,
we inspect representative examples across module layout,
class structure (Fig. 8) and static code safety (Tab. 3).


**Module-level nanolization (Fig. 8a).** Rewriting in a clean



workspace reorganizes historical file splits and cross-file
glue while keeping public entry points intact. On Go
uuid, _**nanolize**_ consolidates 16 scattered files (six version
constructors, three core files with duplicated hex parsers,
three marshaling helpers and four clock or node files)
into six cohesive modules ( _−_ 62 _._ 5% files, _−_ 62 _._ 0% source
tokens) while preserving all 92 public exports. The same
pattern folds four registry files into a single Map-backed
module in superjson ( _−_ 33 _._ 3% internal import edges)
and merges 17 DensePose files into two in Detectron2.


**Structure-level** **nanolization** **(Fig.** **8b).** Rewriting
from behavioral specifications consolidates duplicated
class hierarchies and imperative dispatch logic. In
llm-awq (fused_attn.py), the original repeats 5D
KV-cache layout, rotary embeddings and single-query attention across three forward paths (378 lines), overriding
self.forward at runtime according to sequence length.
_**nanolize**_ factors out a shared RotaryAttention base
and expresses both fused-attention variants in 18 declarative lines ( _−_ 91 _._ 5% code tokens). Similarly, React replaces 11 hand-unrolled 24-method Hook dispatchers with
a single factory (1 _,_ 368 _→_ 225 lines).


**Preserving** **and** **tightening** **code** **safety** **(Tab.** **3).** Replacing legacy workarounds from clean specifications also
tightens memory, type and concurrency safety alongside
code reduction. In Rust httparse, substituting boundschecked slice matching for raw pointer arithmetic reduces
unsafe blocks in rewritten files by 41.9% (43 to 25)
and eliminates all 12 undocumented unsafe blocks. In
TypeScript, antfu/utils removes in-place mutation of
caller input arrays and cuts compiler type-check suppressions in the selected source files from 18 to 2 ( _−_ 88 _._ 9%),
while superjson reduces untyped casts from 5 to 1
and adds explicit prototype-pollution key filtering. In Go
uuid, all eight functions that originally scheduled mu

8

_**nanolize**_ Code with Agents


Table 2 _|_ _**nanolize**_ **across 14 additional open-source repositories in seven languages.** In the Features column, _All_
retains the full feature set and _Selected_ retains a chosen subset (where Δ reflects both rewriting and dropping unselected
features). Code Size Δ is the percentage change in source tokens, excluding whitelisted files and tests.



![](../images/source-p9-1.png)



![](../images/source-p9-2.png)

![](../images/source-p9-3.png)





















Figure 8 _|_ **Module- and structure-level nanolization in rewritten repositories.** **(a)** Rewriting from behavioral specifications reorganizes 16 scattered legacy files in Go uuid into six cohesive modules while preserving all 92 public exports.
**(b)** In Python llm-awq (fused_attn.py), three copy-pasted 5D attention paths and runtime self.forward
monkey-patching across 378 lines collapse into 18 declarative lines over a shared RotaryAttention base.



tex unlock before acquiring the lock are standardized to
acquire the lock first (8 to 0).

### **4. Related Work**


**4.1.** **Coding Agents and Repository-Level Rewriting**


On SWE-bench [17], Agentless localizes defects and
patches existing files [45]. Commit0 asks agents to rebuild
function bodies from documentation and visible tests [51].
ZeroRepo plans capabilities and dependencies before generation [31], while RepoGenesis evaluates generation from



README specifications [37]. Migration targets version
and API changes [30, 34]. AlphaTrans translates Java
repositories into Python one fragment at a time [14], while
Syzygy translates C code and tests into Rust in dependency
order [39]. Cross-language translation can introduce semantic errors [36], motivating checks such as VERT’s
comparison with a WebAssembly reference [47].


Within a language, refactoring benchmarks test multi-file
edits [9, 41], and debloating tools prune code using execution traces or generated tests [26, 38]. The hand-written
GPT implementations minGPT and nanoGPT illustrate
how compactly a working language model can be ex

9

_**nanolize**_ Code with Agents


Table 3 _|_ **Static code-safety improvements in rewritten repositories.** Specification-driven rewrites tighten memory,
type and concurrency safety ( _[†]_ counted across rewritten httparse source files, excluding carried SIMD and tests).



![](../images/source-p10-1.png)



Table 4 _|_ **Comparison of** _**nanolize**_ **with related repository-transformation paradigms.** The four middle columns
indicate whether a method runs automatically without manual authoring ( _Automated_ ), builds a new module layout
from scratch rather than editing files in place ( _Fresh layout_ ), supports keeping only user-selected capabilities ( _Feature_



![](../images/source-p10-2.png)





pressed [20, 21]. As Tab. 4 shows, _**nanolize**_ builds a fresh
implementation in the original language from a specification of selected behavior. The author can change module
boundaries while the acceptance tests stay hidden.


**4.2.** **Behavioral and Trustworthy Verification**


Inferred invariants and postconditions identify properties
to check [6, 7]. Generated tests and additional inputs can
expose faults missed by an existing suite [2, 24, 29]. Differential testing compares implementations on shared inputs [33], and mutation testing asks whether checks detect
injected faults [15]. We disable each selected capability on
the original and check whether the suite detects the loss. If
the checks still pass, the test designer adds public-interface
cases before freezing the suite. A passing rewrite agrees
with the original on the behaviors these checks exercise.


Agents may game tests [4, 22, 52], exploit benchmark
hints [1] or recall repository details [25]. Models can
also misjudge equivalence when implementations differ
structurally [43]. Our deterministic verifier runs the frozen
checks. During repair, the author receives a summary of
each failure while the test files stay hidden.


**4.3.** **Token Cost of Agents**


Kapoor et al. [19] argue for evaluating inference cost
alongside accuracy. On SWE-bench Verified, repeated
file inspection accounts for substantial input-token use [3].



LLMLingua prunes prompt tokens [16], while other methods remove stale trajectory steps, mask past tool observations or learn compression guidelines [18, 27, 46]. Other
work builds reusable playbooks [50], selects code for context [10, 35, 40] or optimizes agent harnesses [13, 23, 28,
49]. Classical complexity metrics estimate effort from
static code [5, 11, 32]. A repository map can locate an
entry point in either snapshot. Rewriting can also consolidate the wrappers an agent must trace after it finds that
entry point. We measure token use on the same tasks with
the model and runner held fixed (Sec. 3.2).

### **5. Conclusion**


_**nanolize**_ rewrites a repository from a behavioral specification of the features its users need. An independent
verifier runs checks frozen on the original repository and
hidden from the author. We evaluated 23 repositories in
seven languages. In nine full-repository rewrites, source
and configuration tokens fell by 45.3% on average and
all 715 frozen checks passed. Across 14 additional repositories, source tokens fell by 58.8% on average and all
603 checks passed. In the seven feature-selected rewrites,
savings come from simplifying retained code and omitting unselected features. On Detectron2, agents using the
rewrite spent 36.5% fewer tokens predicting outputs and
35.1% fewer running the project end to end. When these
savings cover the upfront cost of a rewrite depends on the
frequency and mix of subsequent tasks.


10

_**nanolize**_ Code with Agents

### **Contributors**


**Core Developers** (equal contribution)


Yukang Chen [1] Weian Mao [1,2] Yi Ge [3] Tianhe Ren [3]


**Additional Contributors**


Wei Huang [1] Bohan Zhang [2] Shuai Yang [1] Zhengqin Li [1] Shaoteng Liu [4]

Zeming Li [4] Haotong Lin [4] Xihui Liu [3] Xiaojuan Qi [3] Song Han [1,2]


1 NVIDIA 2 MIT 3 HKU 4 Independent


### **References**


[1] Reem Aleithan, Haoran Xue, Mohammad Mahdi

Mohajer, Elijah Nnorom, Gias Uddin, and Song
Wang. SWE-Bench+: Enhanced coding benchmark
for LLMs. _arXiv preprint arXiv:2410.06992_, 2024.


[2] Nadia Alshahwan, Jubin Chheda, Anastasia Finogen
ova, Beliz Gokkaya, Mark Harman, Inna Harper,
Alexandru Marginean, Shubho Sengupta, and Eddy
Wang. Automated unit test improvement using large
language models at Meta. In _Companion Proceed-_
_ings_ _of_ _the_ _ACM_ _International_ _Conference_ _on_ _the_
_Foundations of Software Engineering (FSE)_, 2024.


[3] Longju Bai, Zhemin Huang, Xingyao Wang, Jiao

Sun, Rada Mihalcea, Erik Brynjolfsson, Alex Pentland, and Jiaxin Pei. How do AI agents spend
your money? Analyzing and predicting token consumption in agentic coding tasks. _arXiv_ _preprint_
_arXiv:2604.22750_, 2026.


[4] Bowen Baker, Joost Huizinga, Leo Gao, Zehao

Dou, Melody Y. Guan, Aleksander Madry, Wojciech Zaremba, Jakub Pachocki, and David Farhi.
Monitoring reasoning models for misbehavior and
the risks of promoting obfuscation. _arXiv preprint_
_arXiv:2503.11926_, 2025.


[5] G. Ann Campbell. Cognitive complexity: An
overview and evaluation. In _International_ _Confer-_
_ence_ _on_ _Technical_ _Debt_ _(TechDebt)_, pages 57–58,
2018.


[6] Madeline Endres, Sarah Fakhoury, Saikat
Chakraborty, and Shuvendu K. Lahiri. Can
large language models transform natural language
intent into formal method postconditions? _Proceed-_
_ings of the ACM on Software Engineering_, 1(FSE),
2024.


[7] Michael D. Ernst, Jeff H. Perkins, Philip J. Guo,

Stephen McCamant, Carlos Pacheco, Matthew S.
Tschantz, and Chen Xiao. The Daikon system for
dynamic detection of likely invariants. _Science_ _of_
_Computer Programming_, 69(1–3):35–45, 2007.




[8] Martin Fowler. _Refactoring:_ _Improving the Design_

_of Existing Code_ . Addison-Wesley Professional, 2nd
edition, 2018.


[9] Dhruv Gautam, Spandan Garg, Jinu Jang, Neel

Sundaresan, and Roshanak Zilouchian Moghaddam.
RefactorBench: Evaluating stateful reasoning in language agents through code. In _International Confer-_
_ence on Learning Representations (ICLR)_, 2025.


[10] Paul Gauthier. Building a better repository map with

Tree-sitter. [Aider blog. https://aider](https://aider.chat/2023/10/22/repomap.html) _._ chat/
[2023/10/22/repomap](https://aider.chat/2023/10/22/repomap.html) _._ html, 2023.


[11] Maurice H. Halstead. _Elements of Software Science_ .

Elsevier, 1977.


[12] Kihong Heo, Woosuk Lee, Pardis Pashakhanloo, and

Mayur Naik. Effective program debloating via reinforcement learning. In _ACM SIGSAC Conference_
_on Computer and Communications Security (CCS)_,
2018.


[13] Shengran Hu, Cong Lu, and Jeff Clune. Automated

design of agentic systems. In _International Confer-_
_ence on Learning Representations (ICLR)_, 2025.


[14] Ali Reza Ibrahimzada, Kaiyao Ke, Mrigank Pawagi,

Muhammad Salman Abid, Rangeet Pan, Saurabh
Sinha, and Reyhaneh Jabbarvand. AlphaTrans:
A neuro-symbolic compositional approach for
repository-level code translation and validation. _Pro-_
_ceedings_ _of_ _the_ _ACM_ _on_ _Software_ _Engineering_,
2(FSE):2454–2476, 2025.


[15] Yue Jia and Mark Harman. An analysis and sur
vey of the development of mutation testing. _IEEE_
_Transactions on Software Engineering_, 37(5):649–

678, 2011.


[16] Huiqiang Jiang, Qianhui Wu, Chin-Yew Lin, Yuqing

Yang, and Lili Qiu. LLMLingua: Compressing
prompts for accelerated inference of large language
models. In _Conference on Empirical Methods in Nat-_
_ural Language Processing (EMNLP)_, pages 13358–
13376, 2023.


11

_**nanolize**_ Code with Agents




[17] Carlos E. Jimenez, John Yang, Alexander Wettig,

Shunyu Yao, Kexin Pei, Ofir Press, and Karthik
Narasimhan. SWE-bench: Can language models resolve real-world GitHub issues? In _International_
_Conference_ _on_ _Learning_ _Representations_ _(ICLR)_,
2024.


[18] Minki Kang, Wei-Ning Chen, Dongge Han,
Huseyin A. Inan, Lukas Wutschitz, Yanzhi Chen,
Robert Sim, and Saravan Rajmohan. ACON: Optimizing context compression for long-horizon LLM
agents. In _Proceedings_ _of_ _the_ _43rd_ _International_
_Conference_ _on_ _Machine_ _Learning_, volume 306 of
_Proceedings of Machine Learning Research_, 2026.


[19] Sayash Kapoor, Benedikt Stroebl, Zachary S. Siegel,

Nitya Nadgir, and Arvind Narayanan. AI agents that
matter. _Transactions on Machine Learning Research_,
2025.


[20] Andrej Karpathy. minGPT. [https://](https://github.com/karpathy/minGPT)
github _._ [com/karpathy/minGPT, 2020.](https://github.com/karpathy/minGPT)


[21] Andrej Karpathy. nanoGPT. [https://](https://github.com/karpathy/nanoGPT)
github _._ [com/karpathy/nanoGPT, 2022.](https://github.com/karpathy/nanoGPT)


[22] Victoria Krakovna, Jonathan Uesato, Vladimir Miku
lik, Matthew Rahtz, Tom Everitt, Ramana Kumar,
Zac Kenton, Jan Leike, and Shane Legg. Specification gaming: The flip side of AI ingenuity. DeepMind Blog, 2020.


[23] Yoonho Lee, Roshen S. Nair, Qizheng Zhang, Kang
wook Lee, Omar Khattab, and Chelsea Finn. MetaHarness: End-to-end optimization of model harnesses. In _Conference_ _on_ _Language_ _Modeling_
_(COLM)_, 2026.


[24] Caroline Lemieux, Jeevana Priya Inala, Shuvendu K.

Lahiri, and Siddhartha Sen. CodaMosa: Escaping
coverage plateaus in test generation with pre-trained
large language models. In _International Conference_
_on Software Engineering (ICSE)_, 2023.


[25] Shanchao Liang, Spandan Garg, and
Roshanak Zilouchian Moghaddam. The SWE-Bench
illusion: When state-of-the-art LLMs remember
instead of reason. In _Proceedings of the IEEE/ACM_
_48th International Conference on Software Engineer-_
_ing:_ _Software Engineering in Practice (ICSE-SEIP)_,
pages 395–405, 2026.


[26] Bo Lin, Shangwen Wang, Yihao Qin, Liqian Chen,

and Xiaoguang Mao. Large language models-aided
program debloating. _IEEE Transactions on Software_
_Engineering_, 51(9):2651–2670, 2025.


[27] Tobias Lindenbauer, Igor Slinko, Ludwig Felder,

Egor Bogomolov, and Yaroslav Zharov. The complexity trap: Simple observation masking is as efficient as LLM summarization for agent context



management, 2025. arXiv:2508.21433. Presented
at the Fourth Deep Learning for Code Workshop at
NeurIPS 2025.


[28] Haozhe Liu, Tian Ye, Sensen Gao, Qihang Cao, Yi
tong Li, Mingchen Zhuge, Duomin Wang, Ruihua
Zhang, Ping Luo, Jiawang Bian, Lei Zhu, Ligeng
Zhu, Enze Xie, and Song Han. SoL-Pi: Recursively
scaling auto-research loops for efficient agent harness. _arXiv preprint arXiv:2609.20519_, 2026.


[29] Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, and

Lingming Zhang. Is your code generated by ChatGPT really correct? Rigorous evaluation of large
language models for code generation. In _Advances in_
_Neural Information Processing Systems (NeurIPS)_,
volume 36, 2023.


[30] Linbo Liu, Xinle Liu, Qiang Zhou, Lin Chen, Yi
han Liu, Hoan Nguyen, Behrooz Omidvar-Tehrani,
Xi Shen, Jun Huan, Omer Tripp, and Anoop Deoras.
MigrationBench: Repository-level code migration
benchmark from Java 8. In _Proceedings of the 32nd_
_ACM_ _SIGKDD_ _Conference_ _on_ _Knowledge_ _Discov-_

_ery and Data Mining V.2 (KDD)_, pages 9427–9438,
2026.


[31] Jane Luo, Xin Zhang, Steven Liu, Jie Wu, Jianfeng

Liu, Yiming Huang, Yangyu Huang, Chengyu Yin,
Ying Xin, Yuefeng Zhan, Hao Sun, Qi Chen, Scar
lett Li, and Mao Yang. RPG: A repository planning
graph for unified and scalable codebase generation.
In _International Conference on Learning Represen-_
_tations (ICLR)_, 2026.


[32] Thomas J. McCabe. A complexity measure. _IEEE_

_Transactions on Software Engineering_, SE-2(4):308–

320, 1976.


[33] William M. McKeeman. Differential testing for soft
ware. _Digital_ _Technical_ _Journal_, 10(1):100–107,
1998.


[34] Stoyan Nikolov, Daniele Codecasa, Anna Sjö
vall, Maxim Tabachnyk, Satish Chandra, Siddharth
Taneja, and Celal Ziftci. How is Google using AI
for internal code migrations? In _Proceedings of the_
_IEEE/ACM 47th International Conference on Soft-_
_ware Engineering:_ _Software Engineering in Practice_
_(ICSE-SEIP)_, pages 481–492, 2025.


[35] Siru Ouyang, Wenhao Yu, Kaixin Ma, Zilin Xiao,

Zhihan Zhang, Mengzhao Jia, Jiawei Han, Hongming Zhang, and Dong Yu. RepoGraph: Enhancing
AI software engineering with repository-level code
graph. In _International Conference on Learning Rep-_
_resentations (ICLR)_, 2025.


12

_**nanolize**_ Code with Agents




[36] Rangeet Pan, Ali Reza Ibrahimzada, Rahul Krishna,

Divya Sankar, Lambert Pouguem Wassi, Michele
Merler, Boris Sobolev, Raju Pavuluri, Saurabh Sinha,
and Reyhaneh Jabbarvand. Lost in translation: A
study of bugs introduced by large language models
while translating code. In _Proceedings of the 46th_
_IEEE/ACM_ _International_ _Conference_ _on_ _Software_
_Engineering (ICSE)_, 2024.


[37] Zhiyuan Peng, Xin Yin, Pu Zhao, Fangkai Yang,

Lu Wang, Ran Jia, Xu Chen, Qingwei Lin, Saravan Rajmohan, and Dongmei Zhang. RepoGenesis:
Benchmarking end-to-end microservice generation
from readme to repository. In _Proceedings_ _of_ _the_
_64th Annual Meeting of the Association for Compu-_
_tational Linguistics (Volume 1:_ _Long Papers)_, pages
9161–9189. Association for Computational Linguistics, 2026.


[38] Chenxiong Qian, Hong Hu, Mansour Alharthi,

Pak Ho Chung, Taesoo Kim, and Wenke Lee. RAZOR: A framework for post-deployment software
debloating. In _USENIX Security Symposium_, 2019.


[39] Manish Shetty, Naman Jain, Adwait Godbole, San
jit A. Seshia, and Koushik Sen. Syzygy: Dual codetest C to (safe) Rust translation using LLMs and
dynamic analysis. _arXiv preprint arXiv:2412.14234_,
2024.


[40] Yuling Shi, Yichun Qian, Hongyu Zhang, Beijun

Shen, and Xiaodong Gu. LongCodeZip: Compress
long context for code language models. In _40th_
_IEEE/ACM International Conference on Automated_
_Software Engineering (ASE)_, pages 141–153, 2025.


[41] Alex Thillen, Niels Mündler, Veselin Raychev, and

Martin Vechev. CodeTaste: Can LLMs generate
human-level code refactorings? In _Proceedings_
_of_ _the_ _43rd_ _International_ _Conference_ _on_ _Machine_
_Learning_, volume 306 of _Proceedings_ _of_ _Machine_
_Learning Research_, pages 120544–120572. PMLR,
2026.


[42] Xingyao Wang, Boxuan Li, Yufan Song, Frank F.

Xu, Xiangru Tang, Mingchen Zhuge, Jiayi Pan,
Yueqi Song, Bowen Li, Jaskirat Singh, Hoang Tran,

Fuqiang Li, Ren Ma, Mingzhang Zheng, Bill Qian,
Daniel Shao, Niklas Muennighoff, Yizhe Zhang,
Binyuan Hui, Junyang Lin, Robert Brennan, Hao
Peng, Heng Ji, and Graham Neubig. OpenHands: An
open platform for AI software developers as generalist agents. In _International Conference on Learning_
_Representations (ICLR)_, 2025.


[43] Anjiang Wei, Jiannan Cao, Ran Li, Hongyu Chen,

Yuhui Zhang, Ziheng Wang, Yuan Liu, Thiago S.

F. X. Teixeira, Diyi Yang, Ke Wang, and Alex Aiken.
EquiBench: Benchmarking large language models’



reasoning about program semantics via equivalence
checking. In _Proceedings of the 2025 Conference on_
_Empirical Methods in Natural Language Processing_
_(EMNLP)_, 2025.


[44] Yuxin Wu, Alexander Kirillov, Francisco
Massa, Wan-Yen Lo, and Ross Girshick.
Detectron2. [https://github](https://github.com/facebookresearch/detectron2) _._ com/
[facebookresearch/detectron2, 2019.](https://github.com/facebookresearch/detectron2)


[45] Chunqiu Steven Xia, Yinlin Deng, Soren Dunn, and

Lingming Zhang. Demystifying LLM-based software engineering agents. _Proceedings of the ACM_
_on Software Engineering_, 2(FSE):801–824, 2025.


[46] Yuan-An Xiao, Pengfei Gao, Chao Peng, and Yingfei

Xiong. Reducing cost of LLM agents with trajectory
reduction. _Proceedings_ _of_ _the_ _ACM_ _on_ _Software_
_Engineering_, 3(FSE), 2026.


[47] Aidan Z. H. Yang, Yoshiki Takashima, Brandon

Paulsen, Josiah Dodds, and Daniel Kroening. VERT:
Polyglot verified equivalent Rust transpilation with
large language models. In _40th IEEE/ACM Interna-_
_tional Conference on Automated Software Engineer-_
_ing (ASE)_, pages 1453–1463. IEEE, 2025.


[48] John Yang, Carlos E. Jimenez, Alexander Wettig,

Kilian Lieret, Shunyu Yao, Karthik Narasimhan, and
Ofir Press. SWE-agent: Agent-computer interfaces
enable automated software engineering. In _Advances_
_in Neural Information Processing Systems (NeurIPS)_,
2024.


[49] Jenny Zhang, Shengran Hu, Cong Lu, Robert Lange,

and Jeff Clune. Darwin Gödel Machine: Openended evolution of self-improving agents. In _Inter-_
_national_ _Conference_ _on_ _Learning_ _Representations_
_(ICLR)_, 2026.


[50] Qizheng Zhang, Changran Hu, Shubhangi Upasani,

Boyuan Ma, Fenglu Hong, Vamsidhar Kamanuru,
Jay Rainton, Chen Wu, Mengmeng Ji, Hanchen Li,
Urmish Thakker, James Y. Zou, and Kunle Olukotun. Agentic context engineering: Evolving contexts for self-improving language models. In _Inter-_
_national_ _Conference_ _on_ _Learning_ _Representations_
_(ICLR)_, 2026.


[51] Wenting Zhao, Nan Jiang, Celine Lee, Justin T. Chiu,

Claire Cardie, Matthias Gallé, and Alexander M.
Rush. Commit0: Library generation from scratch. In
_International Conference on Learning Representa-_
_tions (ICLR)_, 2025.


[52] Ziqian Zhong, Aditi Raghunathan, and Nicholas Car
lini. ImpossibleBench: Measuring LLMs’ propensity
of exploiting test cases. In _International Conference_
_on Learning Representations (ICLR)_, 2026.


13

