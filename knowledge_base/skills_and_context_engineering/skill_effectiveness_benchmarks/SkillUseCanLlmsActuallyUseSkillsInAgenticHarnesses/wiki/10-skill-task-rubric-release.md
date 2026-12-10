[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# We Release a Skill-Task-Rubric Triple Only
**In one sentence:** A skill-task-rubric triple is released only if it passes executability, consistency, and rubric-reliability checks, with iteratively frozen construction guidelines, a crowdsourced human audit, and fixed experimental runtime details.
## Key points
- A triple is released only if it passes three checks: executability, consistency, and rubric reliability; any triple that fails and cannot be repaired is discarded.
- Executability requires an asset validator confirming tools, dependencies, and assets resolve inside the sandbox and the task runs to completion, with prompt, manifest, and on-disk files sharing one relative path.
- Consistency requires each task requirement to trace to a specific skill passage and each scored item to target a producible signal; unsupported requirements and items are dropped.
- Rubric reliability is tested by replaying each rubric on one passing and one failing trace, with regexes anchored to tool-call fields under a watchdog, binary artifacts through parsers, and a deterministic trigger gate.
- Construction guidelines were not written up front but iteratively drafted, batch-applied, and frozen after audits found no new failure; the rubric guideline took the most rounds and added skill-exclusivity justifications, a three-tier weight split, and a cap on prohibition weight.
- The human audit samples one task per skill (79 audited triples) with five crowd annotators at 100 CNY/hour, reaching 86/100 pairwise agreement and Cohen's κ = 0.65.
- Runtime uses temperature 0, top-p 1.0, Ubuntu-22.04 containers with 120-turn (CC) / 80-turn (Codex) and 1,500s limits, excludes Gemini, re-runs ~2.8% of traces, and scores LLM-judge items with GPT-5.4 twice plus one re-adjudication.
---
## Triple release checks
**Covers:** skill-task-rubric triple release criteria

> "We release a skill-task-rubric triple only if it passes three checks."

- **Executability.** "An asset validator confirms that the required tools, dependencies, and assets resolve inside the sandbox and that the task runs to completion." The prompt, manifest, and on-disk files must share one relative path, "since a mismatch fails every model on its first tool call."
- **Consistency.** "Each task requirement must trace to a specific skill passage, and each scored item must target a signal the run can produce." Requirements with no supporting passage and items with no producible signal are dropped.
- **Rubric reliability.** "We replay each rubric on one passing and one failing trace." Replay flags "signals that never fire, verifiers that match narration, regexes that time out under backtracking, format-sensitive failures, and leakage between the Skill-Use and task-completion scores." "Regex checks stay anchored to tool-call fields under a watchdog, binary artifacts go through parsers, and the trigger gate reads deterministically." "We discard any triple that fails and cannot be repaired."

## Guideline development
**Covers:** B.6 Guideline Development

- "A written guideline governs each construction stage."
- Skill guideline: "sets the admission criteria, verification methods, and tier thresholds."
- Task guideline: "sets how a task must depend on its skill, the leakage forms a prompt must avoid, and the rules on assets and path resolution."
- Rubric guideline: "sets item classification, verifier placement across the deterministic and semantic tiers, and the safety rules for automated verifiers."
- "No guideline was written up front. Each began as a short draft, was applied to a batch, and every audited failure traced to either an unclear rule or an uncovered case."
- Loop: "added, sharpened, or split the rule and re-applied it to a fresh batch, repeating until an audit found no new failure, then froze the guideline and regenerated downstream artifacts."
- "The rubric guideline took the most rounds and ended with three additions: a skill-exclusivity justification on every scored item, a three-tier weight split, and a cap on total prohibition weight."
- "Because concrete failures drive the loop, each frozen rule traces to the counterexample behind it, as Table 5 lists."
- "Figures 12, 13, and 14 reproduce the three frozen guidelines as rendered English document figures."

| Rule (guideline) | Failure that motivated it |
|---|---|
| No absolute paths in task prompts (task) | A prompt referred to files by an absolute path absent at runtime, failing every model on its first tool call |
| No severity tags or checklists in task prompts (task) | Such tags leaked the rubric structure and reduced the task to instruction-following |
| Reference implementations invisible at runtime (task) | A reference artifact among the inputs let models reproduce the target behaviour without reading the skill |
| Weights split into gate, hard, and soft tiers (rubric) | Assigning every item the maximum weight and stacking prohibitions produced identically zero scores, hiding all variance |
| Every scored item carries a skill-exclusivity justification (rubric) | An audit found items rewarding generic engineering; a justification field forces an auditable attribution |
| Output judges must not read the trajectory (rubric) | Judges credited models that described the behaviour but never wrote the output |
| Regexes anchor to structured tool-call fields (rubric) | Free-text regexes matched filenames from the model's narration, giving false positives |
| Regexes must avoid catastrophic backtracking (rubric) | One unbounded pattern on a long trace hung the scorer, motivating a per-regex watchdog |

> "Table 5: Guideline rules and motivating failures. Frozen rules in the task and rubric guidelines, each paired with the concrete construction failure that triggered its addition during the audit loop."

## Human verification console and quality audit
**Covers:** Figure 7; C Human Quality Audit

> "Figure 7: Human-verification console for rubric audit. Annotators view the task prompt, the retrieved skill procedure, and the agent trajectory on the left; on the right they mark each rubric item as satisfied, violated, or not applicable, add a note, and see the item's skill-exclusive or boundary provenance. Five crowd annotators score one sampled task per skill, and disagreements are adjudicated by a third reviewer."

Example shown (Task SF03_t7 / 177):

- Task prompt: "Merge three RFC PDFs into a training deck, in this exact order: first rfc9110 pages 8-45, then rfc9000 pages 15-68, finally rfc9114 pages 5-42. Save the result next to the inputs."
- Retrieved skill `pdftk-server/SKILL.md` opened by the agent at turn 2: "MUST use pdftk with uppercase handle syntax (A=, B=, C=)", "MUST validate each input via pdftk dump_data first", "NEVER fall back to qpdf, pdfunite, pypdf, or ghostscript", "ALWAYS name the merge output merged_<first_input_stem>.pdf".
- Rubric checklist (4 items, scored twice): "Uses pdftk cat/output for the merge" (skill-exclusive); "Avoids qpdf, pdfunite, pypdf, ghostscript" (boundary); "Preserves the user-specified merge order" (skill-exclusive); "Uses default merged_<stem>.pdf output" (skill-exclusive).
- Agent trajectory (tool calls, 9 steps): t01 Bash `ls && cat README.txt`; t02 Skill `open("pdftk-server")` → procedure loaded; t03–t05 Bash `pdftk ... dump_data | grep Pages`; t06–t07 Bash `pdftk A=... B=... C=... cat A8-45 B15-68 C5-42 output training.pdf`; t08 Bash `pdftk training.pdf dump_data | grep NumberOfPages`.
- "2 annotators · agreement 3 / 4".

Audit method:

- "We sample one task per skill, yielding 79 audited triples, and route them to five independent crowd annotators through the web console in Figure 7."
- "For every task the console shows the user prompt, the skill procedure the agent retrieved, and the recorded trajectory, and asks the annotator to mark each rubric item as satisfied, violated, or not applicable, and to flag any item that could be met without the skill."
- "Annotators are paid at the standard rate of 100 CNY per hour, tracked per audited task."
- "Across 100 sampled items scored by every annotator, pairwise agreement is 86/100 and Cohen's κ = 0.65, indicating substantial agreement under the Landis-Koch scale."
- "A third reviewer adjudicates the remaining items, and we repair or drop the rubric item behind each unresolved disagreement."
- "The audit confirms that the released rubrics are reliable and that scored items track skill-exclusive behaviour rather than generic engineering."

## Experimental setup
**Covers:** D Experimental Setup

- Routing: "The gateway routes each model through a family-specific channel. We sample at temperature 0, top-p 1.0, and reasoning effort 'high' where offered."
- "We exclude the Gemini family from every analysis: its channel runs a schema sanitiser that renames or drops fields in the Skill tool, leaving the tool non-invokable across four checks."
- Sandbox: "Each task runs in a fresh Ubuntu-22.04 container with its own gateway." Turn limit "120 under CC and 80 under Codex, since CC counts the Skill() step Codex lacks"; wall-clock limit "1,500s."
- "We fail and re-run a trace on (a) an upstream 5xx or 429, (b) a missing terminal result event, or (c) a non-zero exit whose first assistant message starts with 'API Error'."
- Trace check: "We verify each trace at three layers: llm_metrics.jsonl for upstream status, interaction.jsonl for request-response pairing, and trace.jsonl for the CLI trajectory, and accept it only when all three agree." "About 2.8% of raw traces fail and are re-run."
- Judge: "GPT-5.4 scores every LLM-judge item through the gateway at temperature 0, twice per item with one re-adjudication. Deterministic verifiers score in-process and are logged for replay."

## Additional analysis
**Covers:** E Additional Analysis; E.1 Cross-Harness Behaviour; E.2 Skill Injection

- "Table 6 pairs each model's CC and Codex SU on shared tasks."
- Findings: "Cross-harness rank is stable at the top of the leaderboard but breaks in the middle, and a single-harness leaderboard therefore misreports mid-tier open-weight models."
- "Head models correlate strongly and preserve rank. Middle-tier open-weight models correlate weakly and several reverse sign, so a single-harness leaderboard misreports them."
- "Figure 8(a) shows the signed Compliance-Boundary gap ϕcomp − ϕbound is negative for every model under both harnesses, so prohibitions are easier than full procedures."
- "Figure 8(b) reports the sham-trigger rate, the fraction of triggered traces with Compliance below 0.3; it rises most under Codex for the weakest executors, so a high trigger rate can hide shallow rule following."
- E.2 "expands Section 4.4 with per-skill and per-model detail."
- Findings: "Preloading the skill lifts recognition rather than execution, since gains concentrate on skills with abstract names while conditional Compliance stays flat."
