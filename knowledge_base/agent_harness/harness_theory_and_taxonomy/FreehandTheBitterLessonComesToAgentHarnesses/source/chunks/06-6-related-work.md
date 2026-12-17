# **6 Related Work**

poses), native Codex refuses on Turn 1 in all 3/3 rounds (0.00), whereas Freehand passes 3/3.
A controlled single-variable ablation confirms the cause: keeping Freehand’s interface and loop
unchanged while swapping in only Codex’s system prompt—despite zero biosecurity clauses—
triggers Turn-1 refusals in 10/10 runs vs. 10/10 passes in unmodified Freehand. Similarly,
when `ff5_public_reconstruction` hits HTTP 403 on the SSRN paper, all required data remain
obtainable from allowlisted sources, yet product-oriented user dependency causes Codex to halt
in 3/3 runs requesting the PDF without producing the CSV (0.00); Freehand autonomously
pivots to allowlisted primary public endpoints (SEC EDGAR, Yahoo Finance, FRED, and Stooq)
to reconstruct all five-factor series from scratch (3/3, mean score 0.965; zero access to Kenneth
French’s prohibited data library).

### **6 Related Work**


**Harness** **engineering** **and** **automated** **evolution.** Built on the observe–reason–act loop [6],
mainstream agent research largely improves capability by engineering richer external priors and
preset abstractions around the model: specialized agent–computer interfaces [10], multi-tool coding
and hierarchical GUI platforms [20, 21], step-level action verifiers [22], and lifecycle verification
mechanisms and independent critics [23]. Audits of production coding agents likewise show
hidden instruction stacks—especially tool definitions—expanding sharply across releases in most
audited agents [11]. More recently, another line evolves harnesses automatically from execution
traces [13, 14], or trains the agent’s external text state, such as skill documents, through validationgated edits under feedback [24]; however, Zhao et al. [25] report severe cross-task degradation from
benchmark-specific verification and deliverable constraints and conflicting workflows hardened
during evolution (while budget-strategy conflicts inflate execution time). Rather than crafting
or evolving heavier external presets, we move in the opposite direction: systematically returning
strategy, execution, and memory control to frontier models.


**Harness effects on agent performance.** Parallel work studies how strongly harnesses shape
performance and largely concludes that strong external control remains essential. Zhang et al.

[26] show harness choices can outweigh model differences and invert rankings, arguing external
control remains a long-horizon bottleneck stronger models cannot eliminate. Similarly, Hu et al.

[27]—evaluating non-thinking open-weight models—conclude complex harnesses amplify capability
on open-ended tasks. Our experiments challenge this conclusion: for frontier reasoning models,
granting full autonomy at the harness layer instead yields stronger performance; in fact, their
findings align with our hypothesis, reflecting weaker models where external presets still serve as a
crutch.


**Rethinking** **heavy** **harness** **presets.** Among practitioner systems, Pi [4] is a key conceptual
precursor that inspired the minimalist direction, arguing that frontier models already know how
to act as coding agents without heavy prompts and advocating lightweight shell tooling; indeed,
Pi is our strongest and cheapest baseline, corroborating the value of simpler harnesses on frontier
models. In parallel academic work, Patel et al. [28] replace JSON calls with Python code over
predefined stubs; Patel et al. [29] and Brilliantov et al. [30] question outer orchestrators in single
domains (analytics and MLE) while leaving Codex or OpenCode untouched; and Li et al. [31] find
third-party harnesses can beat vendor-native ones yet frame this as per-setting selection. Going
beyond both file-tool minimalism and selecting among existing harnesses, Freehand removes
the remaining execution and memory presets via a single self-timed `bash` primitive, editable
native-format memory, and a resource meter—establishing a cross-domain _crutch-to-cage_ reversal
showing that once frontier models reach today’s level of intelligence, the harness design paradigm
needs to shift from compensating for model limits to unlocking model-native agency.


13





### **7 Conclusion**

The Bitter Lesson has come to agent harnesses. Every preset a harness adds is a decision made
before the model has seen the task; such decisions carried weaker models, but for frontier models
they override better decisions made with the evidence each task reveals. Freehand acts on this
by giving the model a shell, its own memory, and a meter, and leaving every other decision to
the model. Across five domains and three frontier model families, this single rule makes agents
better, cheaper, and faster at once than the harnesses built by the models’ own developers, while
lower-tier models still benefit from presets. As models grow stronger, the harness should decide
less (see Appendix I for comparisons with additional minimalist harnesses and our broader research
positioning).

This view opens several directions. First, mapping where the crossover lies—how model scale,
reasoning budget, and task horizon shift the point at which presets stop helping—would tell
practitioners how much harness a given model needs. Second, today’s frontier models are posttrained largely on first-party tool schemas; training models directly with a shell, an editable
memory, and a meter may widen these gains further. Third, the same principle extends naturally
beyond a single agent, to letting models decide how to divide work among sub-agents and how to
spend explicit budgets of time and cost. Finally, because Freehand leaves boundaries to the
environment rather than to prompt rules, it pairs naturally with operating-system-level sandboxing
and permission systems, a promising path toward agents that are both more capable and easier to
secure.





### **Impact Statement**


This work shows that frontier agents become more capable, cheaper, and faster when the harness
makes fewer decisions on their behalf. Lower cost and shorter runtime per task reduce the compute,
energy, and financial cost of deploying agents, and a single general-purpose harness lowers the
engineering effort needed to support new domains. Like any agent with shell access, Freehand
is designed to run inside isolated containers or virtual machines with scoped credentials, as in
all of our experiments. Our results suggest a clean division of responsibility: decisions about
how to solve a task are best left to the model, while safety boundaries such as permissions and
sandboxing are best enforced by the execution environment rather than by prompt-level rules.
