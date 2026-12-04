[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Related Work: Harness Engineering and Control
**In one sentence:** Prior work adds richer external priors, verifies steps, or auto-evolves harnesses, and parallel studies claim strong external control is essential — but Freehand argues this only holds for weaker models and advances the opposite paradigm of returning control to frontier models.
## Key points
- Mainstream agent work builds on the observe–reason–act loop [6] by adding external priors and preset abstractions: specialized agent–computer interfaces [10], multi-tool coding and hierarchical GUI platforms [20, 21], step-level action verifiers [22], and lifecycle verification plus independent critics [23].
- Audits of production coding agents show hidden instruction stacks — especially tool definitions — expanding sharply across releases in most audited agents [11].
- A newer line evolves harnesses automatically from execution traces [13, 14], or trains the agent's external text state such as skill documents through validation-gated edits under feedback [24].
- Zhao et al. [25] report severe cross-task degradation from benchmark-specific verification and deliverable constraints and conflicting workflows hardened during evolution, with budget-strategy conflicts inflating execution time.
- Zhang et al. [26] show harness choices can outweigh model differences and invert rankings, arguing external control remains a long-horizon bottleneck stronger models cannot eliminate; Hu et al. [27] on non-thinking open-weight models conclude complex harnesses amplify capability on open-ended tasks.
- Freehand challenges that conclusion for frontier reasoning models: granting full autonomy at the harness layer yields stronger performance, and the prior findings reflect weaker models where external presets still serve as a crutch.
- Narrow rethinks of heavy presets (Python-code tool calls [28], single-domain MLE/analytics orchestrators [29, 30], cross-harness empirical selection [31]) stay confined to narrow settings without rethinking general-purpose harness design, while Freehand demonstrates a crutch-to-cage reversal across diverse harnesses, domains, and model tiers.
---
## Harness engineering and automated evolution
**Covers:** Section 6, thread 1 — engineering richer priors and auto-evolution

Built on the observe–reason–act loop [6], mainstream work improves capability by engineering richer external priors and preset abstractions around the model: specialized agent–computer interfaces [10], multi-tool coding and hierarchical GUI platforms [20, 21], step-level action verifiers [22], and lifecycle verification mechanisms and independent critics [23].

Audits of production coding agents likewise show "hidden instruction stacks — especially tool definitions — expanding sharply across releases in most audited agents [11]."

The automated-evolution line evolves harnesses automatically from execution traces [13, 14], or trains external text state such as skill documents through validation-gated edits under feedback [24]. Counter-evidence cited: "Zhao et al. [25] report severe cross-task degradation from benchmark-specific verification and deliverable constraints and conflicting workflows hardened during evolution (while budget-strategy conflicts inflate execution time)."

Positioning quote: "Rather than crafting or evolving heavier external presets, we advance the opposite paradigm: returning control to frontier models."

## Harness effects on agent performance
**Covers:** Section 6, thread 2 — parallel work claiming external control is essential

Parallel work studies how strongly harnesses shape performance and largely concludes strong external control remains essential: "Zhang et al. [26] show harness choices can outweigh model differences and invert rankings, arguing external control remains a long-horizon bottleneck stronger models cannot eliminate."

Similarly, "Hu et al. [27] — evaluating non-thinking open-weight models — conclude complex harnesses amplify capability on open-ended tasks."

Freehand's rebuttal: "Our experiments challenge this conclusion: for frontier reasoning models, granting full autonomy at the harness layer instead yields stronger performance; in fact, their findings align with our hypothesis, reflecting weaker models where external presets still serve as a crutch."

## Rethinking heavy harness presets
**Covers:** Section 6, thread 3 — narrow rethinks vs general-purpose paradigm shift

Recent studies question heavy presets but remain confined to narrow settings: Patel et al. [28] replace JSON tool calls with Python code but stay limited to invoking pre-defined tool stubs on a function-calling benchmark; Patel et al. [29] and Brilliantov et al. [30] study single domains (data analytics and autonomous MLE), showing heavy hand-crafted outer orchestrators — custom pipelines, search trees, multi-agent teams — yield diminishing or no advantage over general coding agents, while taking mainstream coding harnesses (Codex, or a session built atop OpenCode) as baseline "without questioning the presets inside general-purpose harnesses themselves."

Li et al. [31] compare existing harnesses across models on benchmarks including Terminal-Bench 4 and ALE-CLI, finding third-party harnesses can outperform vendor-native pairings on certain models, yet frame this as model- and task-dependent empirical fit — advocating per-setting selection among existing harnesses rather than rethinking the harness paradigm itself.

Contrast claim: "In contrast, we evaluate diverse general-purpose harnesses alongside Freehand across multiple domains and model capability tiers, directly demonstrating a crutch-to-cage reversal: the prevailing paradigm of introducing external priors, preset abstractions, and constraints aids weaker models yet turns counterproductive on frontier ones, calling for harness design itself to shift from compensating for model limitations to unlocking model-native agency."

**Covers:** Section 6 related work: harness engineering, automated harness evolution, and control/context mechanisms.
