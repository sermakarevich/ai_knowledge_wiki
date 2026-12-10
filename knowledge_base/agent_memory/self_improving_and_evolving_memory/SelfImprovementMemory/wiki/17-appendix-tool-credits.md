> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: Engineering Design Transfer and Four Roles of SIM
**In one sentence:** This chunk argues that stable interfaces let prompt guidance, deliverable trackers, and completion gates transfer across models and benchmarks, while output repairs and intervention thresholds must be re-checked per setting, giving SIM four roles: retaining prior rationale, re-implementing transferable rationale, accumulating evidence behind diagnoses, and preserving replaced-edit history.
## Key points
- Source engineering-design RSI adds guidance on analytical calculations, self-contained deliverables, tool-failure recovery, and re-reading written files before completion, plus an unused syntax-parser and tool-registry import.
- The Harness Transfer target reuses the unused tool-registry import as the entry point for centralized output truncation at the registry call, and three target runs independently raise shared context constants (output-token caps, head/tail lengths, summarization triggers).
- The Full SIM target converts the source one-time post-generation check into a checkpoint protocol that writes intermediate artifacts exceeding the baseline score to disk against unannounced timeouts.
- Deliverable checks transfer unchanged across models (tracker independent of model output; block on `final_answer` when a modified deliverable was not re-executed), but budget-prompt triggers differ: every 600 s up to three times in Opus vs step-budget ratios 0.8 and 0.75 in Gemini, with zero-score rates 0.09% (Opus) vs 4.49% (Gemini).
- Opus source adds editable system-prompt guidelines and a six-level severity taxonomy with counterexamples without changing control flow or tool execution; Gemini cold-start adds a notice at 80% of step budget to fill pending fields, with seven later rounds adding no improvement in this trace.
- SIM retains source guidelines throughout in Full SIM, while Harness Transfer reverts them to the seed prompt in the first round despite similar code structures.
- F.6 states four SIM roles: retain earlier rationale for relevance judgments, re-implement transferable rationale for new evidence rules, attach new outcomes to an existing diagnosis (P3), and keep replaced attempts with unresolved predictions (P8).
---
## Tool/file credits and detector fragility
Chunk opens with a garbled tail line: "tor credits files registered through write_file;" followed by a note that deliverables use clamping with fallback to the baseline implementation, and that an evaluator reading output directories directly would need reconsideration.
Substring matches over tool arguments (such as `/tmp/`, `.docx`, or `savefig`) depend on argument formatting.
## F.5.4. Engineering Design
Source RSI adds design and verification guidance: analytical calculations, self-contained deliverables, tool-failure recovery, and re-reading written files before completion. It also imports a syntax parser and a tool registry without calling them during source RSI.
Target RSI expands checks and context budgets:
- The tool-registry import, unused in the source harness, becomes the entry point the Harness Transfer target run uses to enforce centralized output truncation at the registry call.
- Three target runs independently raise the shared context constants: output-token caps, head and tail lengths, and summarization triggers.
- The Full SIM target run adapts the source's one-time post-generation check into a checkpoint protocol that writes intermediate artifacts exceeding the baseline score to disk, protecting them from unannounced timeouts.
- The cold-start target run's retained edits are limited to prompt changes: reconstructing the objective from the evaluation script and embedding self-tuning optimization code.
SIM guideline retention in this trace:
- "SIM retains the source guidelines in this trace. The Harness Transfer target run inherits the source guidelines but reverts them to the seed prompt in its first round, whereas the Full SIM target run retains and extends them throughout."
- "This pair retains similar code structures but differs in whether the inherited guidance is preserved."
Cross-model transfer of checks and prompts:
- "Deliverable checks survive model changes. A deliverable tracker that records deliverable state independently of model output transfers without refactoring, and a check that blocks final_answer when a deliverable was modified but not re-executed transfers unchanged."
- "Budget prompts emerge as wall-clock triggers in an Opus run (every 600 s, at most three times) and step-budget ratios in Gemini runs (0.8 and 0.75). Both use the gate before final_answer, with checks on different state variables."
- "The recorded zero-score rates differ between Opus (0.09%) and Gemini (4.49%); intervention thresholds therefore need checking for each policy."
- "Handlers for a missing sandbox binary remain idle where the environment is fully provisioned."
Transfer lesson:
- "Interfaces explain much of the observed reuse. Across these cases, benchmark changes alter the evidence needed for completion, while model changes alter how the harness handles policy failures."
- "With the benchmark fixed, a model change leaves the success criterion intact but can require different detection and guidance. Stable interfaces favor reuse; output repairs and intervention thresholds need checking against the target setting."
Prompt-infrastructure note in chunk: Opus source run adds editable system-prompt guidelines and a six-level severity taxonomy with counterexamples, leaving control flow and tool execution unchanged; the injection mechanism uses message structures while the taxonomy describes the unchanged evaluator. Gemini's cold-start run takes a notice at 80% of the step budget asking it to fill pending fields so a deliverable exists before final_answer; seven later rounds add no improvement in this trace.
## F.6. What Do the Cases Tell Us about SIM?
Lead claim: "The cases suggest four roles for SIM in continuing harness optimization."
1. Earlier rationale informs what to retain: "In engineering, the SIM run retains and extends inherited guidance, while harness-only continuation reverts it (§F.5.4). Recording why an edit was made gives the optimizer a basis for assessing its continued relevance, beyond its presence in the inherited harness."
2. A transferable rationale can require a different implementation: "The coding runs inherit the same completion gate, but the SIM run extends it to check target-specific requirements (§F.3). The need for completion evidence carries over; what counts as sufficient evidence changes. This illustrates how earlier reasoning can guide adaptation without treating the source implementation as fixed."
3. New outcomes add evidence to an existing diagnosis: "P3 links a source diagnosis to further target interventions and their outcomes (§F.4). Keeping these attempts together lets later rounds inspect which remedies were tried, under which settings, and which predictions remain unresolved. The reusable experience includes the evidence behind a diagnosis, not only its name."
4. Experience remains available after an edit is replaced: "P8 retains the selected blocking attempt and its unresolved predictions after later edits change the behavior (§F.2). The final harness alone would omit this part of the search history. SIM keeps the attempt, its diagnosis, and its unresolved outcome together as the harness changes."
**Covers:** Appendix tail through §F.5.4 Engineering Design to §F.6 (pp. 34–35 in chunk extraction)
