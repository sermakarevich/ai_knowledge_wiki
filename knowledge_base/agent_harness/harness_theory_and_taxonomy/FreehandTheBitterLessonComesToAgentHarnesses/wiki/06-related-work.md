[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Related Work
**In one sentence:** Related work either engineers richer harness priors, evolves harnesses automatically, or argues strong external control is essential — while Freehand moves in the opposite direction by returning strategy, execution, and memory control to frontier models.
## Key points
- Mainstream agent research builds on the observe–reason–act loop [6] by adding richer external priors: specialized agent–computer interfaces [10], multi-tool coding and hierarchical GUI platforms [20, 21], step-level action verifiers [22], and lifecycle verification mechanisms and independent critics [23].
- Audits of production coding agents show hidden instruction stacks — especially tool definitions — expanding sharply across releases in most audited agents [11].
- Automatic harness evolution trains from execution traces [13, 14] or trains external text state such as skill documents through validation-gated edits under feedback [24], but Zhao et al. [25] report severe cross-task degradation from benchmark-specific verification, deliverable constraints, conflicting hardened workflows, and budget-strategy conflicts that inflate execution time.
- Zhang et al. [26] show harness choices can outweigh model differences and invert rankings, arguing external control remains a long-horizon bottleneck stronger models cannot eliminate; Hu et al. [27] study non-thinking open-weight models and conclude complex harnesses amplify capability on open-ended tasks.
- The paper challenges that conclusion for frontier reasoning models: granting full autonomy at the harness layer yields stronger performance, and the prior findings reflect weaker models where external presets still serve as a crutch.
- Pi [4] is the key conceptual precursor that inspired the minimalist direction, arguing frontier models already know how to act as coding agents without heavy prompts and advocating lightweight shell tooling; Pi is also the paper's strongest and cheapest baseline.
- Patel et al. [28] replace JSON calls with Python code over predefined stubs; Patel et al. [29] and Brilliantov et al. [30] question outer orchestrators in single domains (analytics and MLE) while leaving Codex or OpenCode untouched; Li et al. [31] find third-party harnesses can beat vendor-native ones but frame this as per-setting selection.
- Freehand goes beyond file-tool minimalism and harness selection by removing remaining execution and memory presets via a single self-timed `bash` primitive, editable native-format memory, and a resource meter, establishing a cross-domain crutch-to-cage reversal.
---
## Harness engineering and automated evolution
**Covers:** Section 6 Related Work — Harness engineering and automated evolution

Built on the observe–reason–act loop [6], mainstream work improves capability by engineering richer external priors and preset abstractions around the model:

- Specialized agent–computer interfaces [10].
- Multi-tool coding and hierarchical GUI platforms [20, 21].
- Step-level action verifiers [22].
- Lifecycle verification mechanisms and independent critics [23].
- Audits of production coding agents likewise show hidden instruction stacks — especially tool definitions — expanding sharply across releases in most audited agents [11].

A second line evolves harnesses automatically from execution traces [13, 14], or trains the agent's external text state, such as skill documents, through validation-gated edits under feedback [24]. Against this, Zhao et al. [25] report:

- Severe cross-task degradation from benchmark-specific verification and deliverable constraints.
- Conflicting workflows hardened during evolution.
- Budget-strategy conflicts that inflate execution time.

Verbatim positioning:

> "Rather than crafting or evolving heavier external presets, we move in the opposite direction: systematically returning strategy, execution, and memory control to frontier models."

## Harness effects on agent performance
**Covers:** Section 6 Related Work — Harness effects on agent performance

Parallel work studies how strongly harnesses shape performance and largely concludes that strong external control remains essential:

- Zhang et al. [26] show harness choices can outweigh model differences and invert rankings, arguing external control remains a long-horizon bottleneck stronger models cannot eliminate.
- Hu et al. [27] — evaluating non-thinking open-weight models — conclude complex harnesses amplify capability on open-ended tasks.

The paper's counter-claim is specific to frontier reasoning models:

- Granting full autonomy at the harness layer instead yields stronger performance.
- The prior findings align with the paper's hypothesis because they reflect weaker models, where external presets still serve as a crutch.

## Rethinking heavy harness presets
**Covers:** Section 6 Related Work — Rethinking heavy harness presets

Among practitioner systems, Pi [4] is identified as the key conceptual precursor that inspired the minimalist direction:

- Pi argues frontier models already know how to act as coding agents without heavy prompts.
- Pi advocates lightweight shell tooling.
- Pi is the paper's strongest and cheapest baseline, corroborating the value of simpler harnesses on frontier models.

In parallel academic work:

| Study | What it does | Limitation stated by this paper |
|---|---|---|
| Patel et al. [28] | Replaces JSON calls with Python code over predefined stubs | Stays within file-tool minimalism / predefined stubs |
| Patel et al. [29] and Brilliantov et al. [30] | Question outer orchestrators in single domains (analytics and MLE) | Leave Codex or OpenCode untouched |
| Li et al. [31] | Find third-party harnesses can beat vendor-native ones | Frames this as per-setting selection |

Going beyond both file-tool minimalism and selecting among existing harnesses, Freehand removes the remaining execution and memory presets via:

- A single self-timed `bash` primitive.
- Editable native-format memory.
- A resource meter.

Verbatim claim:

> "Showing that once frontier models reach today's level of intelligence, the harness design paradigm needs to shift from compensating for model limits to unlocking model-native agency."

**Covers:** Section 6 Related Work
