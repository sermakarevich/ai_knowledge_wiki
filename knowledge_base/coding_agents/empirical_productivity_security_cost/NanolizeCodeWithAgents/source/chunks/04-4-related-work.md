# **4. Related Work**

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
