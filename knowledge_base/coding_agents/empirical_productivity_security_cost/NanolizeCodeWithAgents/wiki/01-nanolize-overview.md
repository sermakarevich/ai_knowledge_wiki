[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# nanolize Code with Agents
**In one sentence:** Nanolize rebuilds bloated repositories from scratch in a fresh workspace from a behavioral specification behind a rewriting–verification firewall, cutting source tokens by 45.3% on nine full-repository rewrites and 58.8% on 14 additional rewrites while passing all frozen behavior checks and lowering downstream agent token cost.
## Key points
- Open-source libraries accumulate years of optional features, compatibility layers and scattered abstractions, and agent-written code accelerates this growth, raising cognitive load and directly raising token costs for coding agents to understand, modify and run code.
- Simply compressing line counts does not remove this structural clutter; the chunk argues the codebase needs clearer module structure and fewer unnecessary dependencies.
- Nanolize does not modify the codebase in place but rebuilds the repository from scratch in a fresh workspace following a behavioral specification of the public interfaces callers rely on, retaining only essential comments and documentation, and preserving either full-repository behavior or only selected features and their required dependencies.
- Quality is enforced through the principle of "anti-hacking to ensure functional consistency": a firewall keeps the author from seeing any tests and the test designer from seeing any new code, with a test designer strengthening and freezing behavior checks on the original repository, an author agent writing new code without seeing test files, and deterministic verifier code rather than a model deciding what passes.
- After an interactive host agent maps the repository's capabilities and the user selects target features, a top-level controller drives the workflow by calling forty modular tools that validate and expand original tests, run the author in fresh workspaces, check new code against frozen checks, track code size, and generate the delivery report, sending only failure summaries without test code to guide repairs.
- Across nine controlled full-repository rewrites, every rewrite is smaller, reducing code size measured in tokens by 36.0% to 59.2% (45.3% mean) while passing all 715 frozen behavior checks.
- Across 14 additional multi-language repositories in seven languages including C, C++, Rust and Go, code size falls by 58.8% on average with all 603 frozen behavior checks passing.
- On Detectron2 downstream tasks, agents using the rewrite spend 36.5% fewer tokens predicting outputs (understanding tasks) and 35.1% fewer running the project end to end than with the original.
---
## Abstract — thesis and headline numbers
**Covers:** Abstract (p. 1, Fig. 1)

Modern open-source libraries accumulate "years of optional features, compatibility layers and scattered abstractions," and agent-written code accelerates this growth. The abstract states this bloat "rais[es] cognitive load, leading directly to higher token costs for coding agents to understand, modify and run code," and that "[s]imply compressing line counts does not remove this structural clutter."

Nanolize is presented as rewriting "software repositories across diverse domains and programming languages into compact implementations that preserve the behavior of all or selected features and cut downstream token cost." It "separates rewriting from verification": an agent rewrites the repository from scratch using a behavioral specification, while "[t]ests and baseline outputs on the original repository are strengthened and frozen as behavior checks before testing any new code."

Reported headline results:

- Nine open-source repositories including Detectron2: 45.3% average reduction in code size measured in tokens, passing all 715 frozen behavior checks.
- Fourteen additional repositories: 58.8% average code-size reduction, passing all 603 frozen checks across seven languages, including C, C++, Rust and Go.
- Separate downstream Detectron2 understanding tasks: agents use 36.5% fewer tokens with the rewrite than with the original.

Paper attribution in the chunk: NVIDIA Research Efficient AI Team and Singapore Lab, dated 2026-12-8, with GitHub Code and Project Page links.

![Figure 1 illustration, part 1](images/source-p1-1.png)

![Figure 1 illustration, part 2](images/source-p1-2.png)

Figure 1 — **nanolize code with agents**, illustrated with Detectron2. Verbatim caption: "Selected features and their dependencies glow green as other nodes fade. Their behavioral specifications guide the rewrite. Nine full-repository rewrites averaged 45.3% fewer source and configuration tokens (excluding whitelisted files) and passed all 715 frozen behavior checks (Tab. 1)."

## 1. Introduction — why rebuild from scratch
**Covers:** Sec. 1 Introduction (pp. 1–2)

As coding agents take on more software tasks, repositories "already layered with years of optional features, compatibility layers and scattered abstractions grow faster than ever." This bloat raises cognitive load, "slowing developers and directly raising token costs for coding agents [17, 42, 48]."

The chunk states that editing an existing codebase in place "leaves its file layout and legacy abstractions intact, giving little room to shrink." Instead, nanolize:

- Rebuilds the repository from scratch in a fresh workspace.
- Follows a "behavioral specification of the public interfaces callers rely on, retaining only essential comments and documentation."
- Removes redundant structure while preserving either full-repository behavior or only selected features and their required dependencies, producing a compact "nano" repository (Fig. 1).

The reason tests alone are insufficient is stated verbatim in mechanism form: "writing code directly against tests invites shortcuts—such as overfitting to test cases, weakening checks, or copying the original code." Preventing these shortcuts is described as "essential for producing a high-quality, faithful rewrite."

## Pipeline preview — roles, firewall, and controller
**Covers:** Sec. 1 continued + Fig. 2 overview (p. 2)

The core design principle is named verbatim as "_anti-hacking to ensure functional consistency_" (Fig. 2, top), enforced by a firewall between writing and checking roles:

- A _test designer_ strengthens and freezes behavior checks on the original repository without ever seeing new code.
- An _author_ agent writes new code without ever seeing test files.
- Deterministic _verifier_ code rather than a model decides what passes.

After an interactive _host agent_ maps the repository's capabilities and the user selects the target features, a top-level _controller_ drives the remaining workflow by calling forty modular tools (Fig. 2, middle and bottom). Per the chunk, dedicated tools:

- Validate and expand original tests to freeze the behavior checks and baseline.
- Run the author in fresh workspaces to write or merge versions.
- Check new code against the frozen checks and track code size.
- Generate the delivery report.

By calling these tools as needed, the controller "sends failure summaries without exposing test code to guide repairs, rolls back or combines saved versions, and delivers the nano repository without relaxing any frozen check." Freezing behavior checks and rewriting code proceed in parallel on opposite sides of the firewall while verification results feed back for repair.

![Overview of nanolize, part 1](images/source-p2-1.png)

![Overview of nanolize, part 2](images/source-p2-2.png)

Figure 2 — **Overview of nanolize.** Verbatim caption: "Top: four roles and the core design principle, anti-hacking to ensure functional consistency. A firewall keeps the author from seeing any tests and the test designer from seeing any new code. Middle: roles act by calling forty self-checking tools. Bottom: the controller drives a flexible and parallel five-stage pipeline from a bloated repository to a nano repository, freezing behavior checks and rewriting code in parallel on opposite sides of the firewall while feeding verification results back for repair."

## Evaluation scope stated in this chunk
**Covers:** Sec. 1 closing summary (p. 2, Tabs. 1–2 preview, Sec. 3.2 preview)

The chunk states evaluation covers "23 open-source repositories in seven programming languages, from a TOML parser to Detectron2 (Tabs. 1 and 2)":

- Nine controlled full-repository rewrites: every rewrite smaller than its original, 36.0% to 59.2% reduction (45.3% mean), all 715 frozen behavior checks passing (Tab. 1).
- Fourteen additional multi-language repositories: 58.8% average code-size fall with all 603 frozen behavior checks passing (Tab. 2).
- Comparison of coding agents on original versus rewritten Detectron2: on downstream tasks, agents using the rewrite spend 36.5% fewer tokens predicting outputs and 35.1% fewer running the project end to end (Sec. 3.2).
