> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: From Prompt to Process: a Process Taxonomy and Comparative Assessment of Frameworks Supporting AI Software Development Agents

## Claims vs. evidence

- **Six dimensions make comparison replicable.** Evidence is moderate. The taxonomy — specification, context, roles, execution, validation, portability — has clear guiding questions and observable indicators, and the 0/1/2 rubric can be re-applied from docs.
  But scoring is single-rater and docs-only with no inter-rater reliability, so "replicable" currently means auditable judgement rather than measured agreement.
- **No framework covers all six; depth trades against portability.** Evidence is suggestive, not proven. Totals are BMAD 10/12, Spec Kitty 9, Spec Kit 8, OpenSpec 6, Reversa 6, GSD 4.
  Spec Kit and OpenSpec score 2 on portability but 0–1 on roles and validation; BMAD is deepest yet drops to 1 on portability and execution; GSD zeros roles, validation, portability.
  With n=6 and overlapping lenses where one worktree feature scores twice, this is a documented regularity, not a structural law.
- **Convergence on artifacts, contracts, traceability, review.** Evidence is moderate-strong but partly circular. Having "some process" was an inclusion condition, so convergence is expected.
  Still, the concrete form — prompt becoming constitution, spec, PRD, plan, task, epic, story, checklist plus gates — recurs across genuinely different starts: greenfield SDD, agile roles, context engineering, worktree isolation, legacy recovery.
- **Adoption and completeness are orthogonal.** Evidence is a strong existence proof but weak generalization. Out-of-sample Spec-Flow (~85 stars, excluded for low traction) scores 11/12 with 2 in five dimensions and 1 in portability, beating every included framework.
  One case breaks "stars equal quality" without characterizing the long tail of low-traction tools.
- **Recurring risks are real but unmeasured.** Spec-code drift, over-trust in plausible artifacts, extension fragility, platform coupling, and missing whole-process benchmarks are well argued from docs plus formal literature.
  Yet no incident counts, exploit demos, drift rates, token costs, or defect data are presented; productivity claims are rightly quarantined as limitations, not findings.

## Genuinely new vs. repackaged

- **New: the unit of analysis.** The object is the support layer running *over* an already-operated agent, excluding agents/runtimes (Claude Code, Codex CLI, Gemini CLI), closed IDEs/platforms (Antigravity, Kiro), and builder SDKs (LangChain, LangGraph, AutoGen, CrewAI, Agno, ADK).
  Prior surveys classify agents by task or cognition; product guides compare install friction. This process-layer cut is the paper's sharpest move.
- **New: portability as a first-class dimension.** Cross-agent, cross-vendor, and cross-model survival is usually an install footnote. Scoring it alongside specification and validation is what makes the depth-vs.-portability tension visible at all.
  Without it, Spec Kit and OpenSpec would look merely "lighter" rather than structurally different from BMAD.
- **New: greenfield plus legacy in one matrix.** Full and lightweight SDD (Spec Kit, OpenSpec), agile roles (BMAD), context engineering (GSD), and worktree review (Spec Kitty) sit alongside reverse-documentation recovery (Reversa: legacy to traceable specs with confidence and gap labels).
  Compared greenfield-only guides have no equivalent joint coverage of the brownfield direction.
- **New as method: auditable search plus out-of-sample test.** A four-condition functional filter, an explicit traction floor (≥1,000 stars plus a push in the last six months, GitHub API May 2026, snapshot recorded), named exclusions with reasons, and Spec-Flow used to test generality beyond the sample.
  Modest, but a real advance over undeclared roundups — including one comparison written by a compared vendor.
- **Repackaged with credit: contracts, roles, recovery.** Spec-as-living-contract follows Piskala; role decomposition replays ChatDev and persona-based multi-agent work; Reversa's code-to-spec path restates Chikofsky and Cross (1990) design recovery with the agent rather than the human as consumer.
  A-SDLC (Bhati) and verification harnesses (Sengupta et al.) already frame the lifecycle and contract arguments.
- **Repackaged framing: from prompt to session to process.** The diagnosis is well stated but familiar: autonomous plan-edit-run-test-iterate sessions reproduce pointwise pathologies — lost context, unrecorded decisions, hard review — at larger scale.
  The value added is operationalization into scorable dimensions and concrete review mechanics: gates, checklists, worktree accept/merge, confidence labels.

## Weaknesses and blind spots

- **Docs-only evidence with promotional bias.** Every profile rests on official documentation and repositories. Grey-literature optimism is acknowledged and checked against formal work, but there is no execution, repo mining, issue/PR analysis, or user interviews.
  Documented gates may therefore describe aspiration rather than practiced process.
- **One coder and overlapping lenses inflate totals.** No second reader, no kappa. Dimensions are "complementary lenses, not disjoint partitions," so one mechanism (e.g. Spec Kitty worktrees) boosts both execution and validation.
  Conceptually defensible, yet it weakens discrimination and makes totals harder to interpret as maturity scores.
- **One saturated and one thin dimension.** Specification is near-universal (five of six score 2) and barely discriminates; roles and validation do the real discriminating work. Portability is mostly "declares N integrations" rather than tested migration across IDE, model, or vendor.
  The headline trade-off is therefore under-measured where it matters most.
- **Volatile traction proxy defines the sample.** Stars plus recency is transparent and dated (Spec Kit 106,786 down to Reversa 1,100 and Spec Kitty 1,273 at the threshold; a 3,748-star candidate excluded for no push since 2025-09), but stars reward marketing and incumbency.
  The paper admits the limit and still lets the snapshot select the six.
- **Declared but unresolved conflict of interest.** The Reversa author wrote this comparison. Same-critical-treatment is stated, and Reversa receives a middling 6/12 with narrow roles and execution flagged — yet a context/spec-heavy legacy slot only Reversa fills plus "partial validation via confidence labels" merit independent re-scoring.
  Dimension design itself can favor the author's tool even when scores look even-handed.
- **Security, cost, and failure modes are agenda, not evidence.** Permission models, secret handling, network scoping, extension signing, verifiable manifests, and audit remain future work — even as GSD's organization migration illustrates supply-chain volatility.
  No token cost, latency, defect, rework, or incident figures appear; no adversarial or drift-rate measurement.
- **No outcome link.** SWE-bench and SWE-agent are cited as final-solution baselines, but nothing connects higher rubric scores to fewer hallucinations, fewer architectural violations, or easier maintenance.
  The per-dimension empirical questions in Table 7 are excellent — and unanswered.

## Applicability

- **Use profiles, not totals, for selection.** Do not crown a "winner." Need cross-tool survival: Spec Kit (8) or OpenSpec (6), accepting weak roles and validation. Need role-heavy agile governance: BMAD (10) if the team can pay process cost and enforce review discipline.
  Need merge-gated autonomy: Spec Kitty (9) if threshold maturity and worktree conventions are acceptable; need brownfield onboarding: Reversa (6) as pre-pass before any SDD flow.
- **Use GSD as a complement, not a full process.** GSD (4) is a context-assembly layer on a coupled stack, useful for grounding discipline — what the agent reads, in what order, under which framing — but with zeros in roles, validation, and portability it cannot stand alone as governance.
  Pair it with explicit gates and a portable contract format.
- **Compose a hybrid stack.** The actionable pattern is Spec Kit or OpenSpec contracts plus BMAD-style role gates plus Spec Kitty worktree isolation and accept/merge review plus Reversa-style confidence/gap labels plus GSD-style explicit read order.
  No single framework covers it today; Spec-Flow's 11/12 suggests the gap is fillable by composition rather than by picking one winner.
- **Apply the validation lesson immediately.** Checklists, readiness gates, pre-merge acceptance, and auditing the path — not just final tests — transfer anywhere. Agents can pass tests while breaking architecture or dropping business constraints.
  Require cited files, decisions, and gaps with every generated spec, and isolate execution before review.
- **Treat installable kits as supply chain.** Pin versions, review skills and commands like code, scope file and network permissions, and isolate execution in worktrees or containers before granting terminal or browser agency — especially for community kits with org churn.
  Future signing, manifests, and provenance review should be procurement requirements.
- **Relevance to my work**
  - *AI/ML engineering:* instrument pilots with the Table 7 questions — spec completeness, artifact consistency, file-citation coverage, hallucinated-API rate, corrections per phase, review rate, decision stability, audit-trail quality — so SDD trials on model and serving repos yield comparable numbers, not anecdotes.
  - *Agentic systems:* keep the runtime interchangeable and score the harness separately: context read order, role prompts, permission policy, gates, portability. Add grounding hooks and tiered gates with voting rather than trusting longer autonomous runs.
  - *Elisity data platform:* sequence brownfield before greenfield — Reversa-style recovery with confidence/gap labels over legacy pipelines and access policies, then worktree-isolated agent changes with human accept/merge, living-spec drift detection, and cross-IDE/model portability so workflows survive vendor switches.

## What this changes

- **Reframes the buying question.** From "which model writes better code?" or counts of agents, commands, and stars, to "which process preserves context, traceability, and control?" Observable indicators let teams test vendor claims instead of trusting demos.
  This is the paper's most portable idea even for teams that adopt none of the six tools.
- **Elevates portability to governance.** Workflows that die on an IDE, model, or vendor switch are technical debt. Open formats, multiple integrations, and local installability become up-front requirements rather than afterthoughts.
  That lens alone justifies keeping contracts in-repo in vendor-neutral markdown rather than proprietary canvases.
- **Legitimizes legacy-to-spec as step one.** For most enterprises the bottleneck is recovering operational contracts with uncertainty labeled before autonomous modification — a sequencing change with immediate pilot value for brownfield estates.
  Reversa's confidence/gap discipline generalizes: never let a generated spec look more reliable than its evidence.
- **Shifts evaluation from answer to path.** Process benchmarks covering understand, specify, plan, decompose, implement, test, review, and update docs, plus grounding metrics (right files cited, no invented APIs, decisions honored) and longitudinal outcomes (defects, review quality, onboarding, cost, incidents) become the bar.
  Final-answer demos and point-solution benchmarks no longer suffice for process claims.
- **Does not yet establish causality.** Without independent re-scoring, execution studies, and whole-process benchmarks, higher scores do not imply better software. This remains a diagnostic lens and research agenda, not a standard.
  Teams that mistake the rubric for a maturity model will over-invest in artifacts and under-invest in gates.

## Verdict

- A strong comparative language and pilot checklist; premature as procurement standard or maturity model. Transparent limits — directed search, May 2026 stars snapshot, single rater, docs-only, declared conflict — make it more, not less, useful than opaque product guides.
  Use it to structure trials and to demand evidence, not to justify a rollout.
- Practical next step is to trial the rubric on one greenfield and one brownfield pilot, compose missing dimensions deliberately, and log Table 7 metrics from day one before any wider standardization.
- Overall: **trial**
