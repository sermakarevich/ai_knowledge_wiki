# **nanolize Code with Agents**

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
