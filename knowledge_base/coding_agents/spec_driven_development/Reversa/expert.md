> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: Reversa: A Reverse Documentation Engineering Framework for Converting Legacy Software into Operational Specifications for AI Agents

## Claims vs. evidence

**Claim 1: Legacy code can be converted into traceable operational contracts for agents.**
Evidence is process-existence, not efficacy: the Discovery pipeline did produce inventory,
module analyses, architecture, domain/state models, requirements/design/tasks, matrices,
and confidence/gap reports into `_reversa_sdd/` for the `banco-atm` system. Traceability
exists as artifact structure (`code-spec` and `spec-impact` matrices), but traceability
density was only observed qualitatively, not measured per requirement.

**Claim 2: Confidence marking prevents false certainty.**
Supported as a mechanism, unsupported as an outcome. The 517 active-scope claims were
classified 490 confirmed / 24 inferred / 3 gaps for a 97.1% internal index
(confirmed=1.0, inferred=0.5; per-module 95.9–98.5%), plus 10 project gaps
(3 critical, 3 moderate, 2 cosmetic, 2 out-of-scope; 5 resolved, 3 residual, 2 excluded).
The paper itself cautions this is self-classification, not externally audited precision.
Expert precision was proposed but not measured.

**Claim 3: Role separation improves auditability and coverage.**
Plausible but unisolated. Scout, Archaeologist, Detective, Architect, Writer, Reviewer
plus Migration and Code Forward teams have explicit inputs/outputs, and the Reviewer
does recheck code and reclassify claims into `questions.md`, `gaps.md`,
`confidence-report.md`. There is no ablation: no single-prompt baseline (i),
no-spec agent baseline (ii), or static-analysis baseline (iii) was run.

**Claim 4: Artifacts usefully guide migration.**
Partially demonstrated. The bridge from zero tests to 53 Gherkin parity scenarios
(login, balance, withdrawal, deposit, transfer, statement, formatting, keyboard masking)
and a Go/SQLite implementation sequence is real work product. But reconstruction stopped
at 9 of 11 tasks, Docker parity in progress, cutover pending, final validation unrun.
Agent utility — the decisive metric — was not measured in a controlled way.

**Claim 5: Portable, non-destructive installation.**
Strongest engineering evidence. Node CLI (`bin/reversa.js`: install, update, status,
uninstall, add-agent, add-engine, export-diagrams), 13-engine detection (Claude Code,
Codex, Cursor, Gemini CLI, Windsurf, Antigravity, Kiro, Opencode, Cline, Roo Code,
Copilot, Aider, Amazon Q), state in `.reversa/`, SHA-256 manifest classifying files
as intact/modified/missing to preserve user edits. This is verifiable implementation,
not an empirical claim.

## Genuinely new vs. repackaged

Genuinely new is the framing and contract discipline, not the components:
- Naming **reverse documentation engineering** as derivation of behavior, architecture,
rules, gaps, and confidence into agent-consumable contracts — distinct from binary
reverse engineering and from human-readable repo summarization.
- Making **uncertainty a first-class output**: confirmed vs. inferred vs. gap, Writer
omission rule, Reviewer re-audit, blocking-gap prioritization. The Macke-Doyle
justification (wrong docs harm; missing docs harm less) is well-chosen.
- Closed loop Discovery → Migration → Code Forward, where specs are maintained
operational artifacts for regression and contract updates, not frozen reports.
- Five-stage, seven-metric protocol (file/unit coverage, traceability density,
confidence distribution, blocking gaps, expert precision, agent utility + cost)
with an auditable artifact package and utility-over-volume comparison rule.

Repackaged or incremental:
- Multi-agent role decomposition echoes ChatDev-style pipelines; novelty is applying
it to mapping/analysis/extraction/synthesis/writing/review, without superiority proof.
- Repo-level inventory, hierarchical summarization, knowledge-graph context,
SRS/contract generation (RepoAgent, ReqInOne, AutoReSpec, KerSpecGen) are surveyed
honestly and recombined rather than superseded.
- CLI + skills + templates + manifest preservation is solid DevEx, but conventional
package-management practice applied to prompt/skill distribution.
- COBOL-to-Go ATM demo is an educational single-user, single-process, single-stakeholder
system with `.DAT` files and no tests/CI/Docker — a worked example, not validation.

## Weaknesses and blind spots

- **N=1 toy system.** Simplified banking domain, five in-scope modules
(`MENU`, `CONTA`, `EXTRATO`, `UTIL`, `kbdread`), two exclusions, no production use.
No basis for external validity to industrial, regulated, concurrent, or
integration-heavy legacy.
- **Self-graded confidence.** 97.1% looks rigorous but measures the pipeline agreeing
with itself. Without independent expert precision review it cannot be quoted as accuracy.
- **No causal evidence.** Cost (time, interactions, questions, artifact size, review and
traceability-maintenance effort) was prescribed but not reported; utility unmeasured.
- **Dynamic and hidden behavior under-instrumented.** Highly dynamic code,
database-hidden rules, and production-dependent behavior are acknowledged as needing
"additional instruments" — precisely where legacy risk concentrates.
- **Traceability maintenance cost.** Cited mapping work notes traceability helps but
costs; Reversa generates more trace links to maintain without showing the upkeep model.
- **Determinism and engine variance.** Artifact quality admitted to depend on agents,
prompts, engine, project, and evidence availability, yet no cross-engine variance study.
- **Human bottleneck underspecified.** Five gaps resolved by documented decision sounds
good; who qualifies as resolver, how disagreements adjudicate, and residual-risk sign-off
remain procedural gaps.

## Applicability

General fit: teams facing spec-less legacy before delegating to coding agents;
migration/replatform planning where parity criteria must be explicit; regulated contexts
needing auditable claim-to-evidence chains. Poor fit: greenfield work, well-specified
systems, or cases needing deep dynamic/production inference without extra tooling.

**Relevance to my work**
- **AI/ML engineering:** adopt the confirmed/inferred/gap discipline and Writer omission
rule for any LLM-generated docs, runbooks, or data contracts; self-reported confidence
without independent precision sampling should be rejected in review gates.
- **Agentic systems:** copy the Scout → Archaeologist → Detective → Architect →
Writer → Reviewer checkpointing with explicit inputs/outputs and stage-attributed errors;
add the missing ablation (single-prompt vs. roles vs. no-spec) before claiming wins.
- **Elisity data platform:** pilot Reversa-style Discovery on one legacy ETL/policy or
identity-graph module to produce inventory, rule extraction, blocking gaps, and Gherkin
parity scenarios before agent-led refactor; require `questions.md`/`gaps.md` sign-off
and preserve the auditable package (version, config, engines, decisions) per migration.

## What this changes

It repositions context recovery from throwaway prompting to an engineered, reviewable
stage with its own artifacts, metrics, and human sign-off. If the protocol matures —
independent precision audits, controlled agent-utility deltas, reported cost, multi-system
replication — the `_reversa_sdd/` pattern (inventory, specs, matrices, gaps, confidence,
parity scenarios) could become the standard handoff between legacy understanding and
agent execution. Until then it changes practice more than evidence: demand traceable,
gap-honest specs and parity tests before letting agents rewrite load-bearing systems.

## Verdict

Useful framework, honest limitations, premature empirical claims. The installation
preservation design and uncertainty protocol are worth stealing immediately; the
multi-agent pipeline is worth piloting on a bounded legacy slice with baselines and
cost tracking. Do not treat the ATM numbers as validation or buy the full migration
loop yet. **trial**
