# **2. Method**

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
