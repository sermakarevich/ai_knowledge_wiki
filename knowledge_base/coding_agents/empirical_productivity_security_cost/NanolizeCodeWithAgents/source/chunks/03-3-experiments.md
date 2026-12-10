# **3. Experiments**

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
