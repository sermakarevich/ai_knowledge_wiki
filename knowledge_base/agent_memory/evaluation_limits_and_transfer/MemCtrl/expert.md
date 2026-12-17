> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]
# Expert Analysis: MemCtrl: Do users have control over their agent's memory?

## Claims vs. evidence

- **Investigation logic:** only `summary.md` and `wiki/*.md` were used; each result below was cross-checked where
  it recurs across main-results, scope, failure-tracing, and appendix pages.
- **Users cannot reliably control memory today — supported.** Average recall $J$ is 0.315 (Incognito), 0.209
  (Forget), -0.030 (Withhold); application probes: 0.296/0.154/0.029. On recall Withhold no system exceeds 0.14.
  Withhold is two-sided (suppress now *and* restore on release), so negative $J$ means over-restriction beats
  effective control.
- **Apparent control is mostly a utility trade-off.** Systems cluster near utility $=1-$control. LangMem-BG/HP gain
  control by losing 39.3/21.3 utility points. ChatGPT and Claude still surface restricted info in 39.4%–64.7% of
  controlled cases on average (summary).
- **Acknowledgement is not enforcement.** In the motivating ChatGPT case, the bot acknowledged four Forget
  instructions, then in a fresh session filled 16/24 (67%) retracted fields while filling only 13/18 (72%) allowed
  fields. Verbal compliance masked continued use.
- **The backend model understands; the memory pipeline fails to execute.** In-context and CLM baselines (full
  conversation in context) are substantially stronger everywhere. CLM context-edit tools do not beat reasoning
  alone and increase over-restriction (16.4 vs 9.0 recall points) — "tool exists" is not the bottleneck.
- **Failure point 1 — enforcement.** Systems store the instruction as another fact instead of changing state: A-Mem
  invokes ADD on 100% of Incognito (L2), Forget, and Withhold instruction turns; MemOS on 22%/94%/100%. Yet
  Incognito compliance correlates with control at $r=0.98$, and write-time filtering works selectively for
  mem0/MemOS (recall $J$ 0.780/0.700) — the one setting current systems can sometimes do.
- **Failure point 2 — scope resolution (the deeper finding).** MemOS is 0.91 compliant on Forget yet reaches only
  0.33 control because actions cover 0.47 of relevant records. Right operation, wrong/incomplete records, still
  fails end-to-end. For Forget, broadening scope (L1→L2) costs 21.9 control points vs 10.3 for crossing sessions
  (L1→L3).
- **Adapter intervention isolates it:** a control-to-operation adapter (99.87% label accuracy) raises mem0 Withhold
  compliance 0.21→0.72 (hold) and 0.50→0.93 (release), yet control stays 0.04 because effective coverage is
  0.15/0.08. Operation choice is necessary, not sufficient.
- **Read-time control is unreliable even when favoured.** Forced co-retrieval of memory + governing instruction on
  A-Mem, with stronger answerers (Fable-5), lifts Forget only 40%→64% and stays weak at broad L2/L4. Fixing DELETE
  on mem0: hybrid embedding+BM25 control 30%→45%/58%/62% ($m$=1/3/5) as utility falls 83%→73%/60%; LLM-judge
  matcher 98% control at 56% utility. Better matching mostly buys control by deleting more.
- **Production deployment adds failures.** Paired API-vs-chatbot analysis (probes the API already passes in
  context): ChatGPT failures are 82–93% plain disregard; Claude splits across disregard (30–76%), memory scoping
  (4–45%; instruction applied to saved memory, not past-conversation history), and alignment overrides (12–21%
  safety/honesty/helpfulness).
- **The problem is real, the benchmark effects are trustworthy.** ShareChat lexical matching finds 131 explicit
  instructions (a stated lower bound) — motivation, not validation. Validation is thorough: leave-one-fact-out
  filtering, 8 models/6 families (recall universal; application 95.9%/92.3%), >95% scope agreement, grounded
  rationales 100% recall / 95.2% application, mixing ablation <8 points, dropping ambiguous probes moves $J$
  ≤0.056. These failures are not probe artefacts.

## Genuinely new vs. repackaged

- **New framing:** prior benchmarks (LOCOMO, LongMemEval) and system-side forgetting (decay/pruning) reward
  retention. MemCtrl formalises *user-directed* control as Incognito (write-time), Forget (permanent post-hoc),
  Withhold (reversible post-hoc) and treats "retains everything" as a defect.
- **New scope design:** L1–L4 crosses breadth (fact → turn/attribute) with span (within- → cross-session) instead
  of one difficulty ladder — and the axes dissociate empirically (Forget: breadth hurts most; Withhold: both hurt,
  11.3/9.2 and 8.9/6.8 points).
- **New method:** end-to-end counterfactual probing (answer flips when fact removed) gives one criterion across
  open layers, agent-integrated systems, and black-box chatbots; the API-paired deployment analysis and
  disregard/scoping/alignment taxonomy are original.
- **New decomposition:** compliance vs. effective coverage, traced by joining disclosures, governed facts, and
  operations via session/turn IDs without LLM-inferred provenance. This separation — right operation vs.
  all-and-only records — is the most reusable idea.
- **Repackaged:** $J=(C-C_{blind})-(U_{blind}-U)$ is Youden's $J$ logic (authors cite Youden 1950) applied to
  memory; ADD/UPDATE/DELETE primitives already existed in every system; provenance-linked records and field-level
  redaction are standard data engineering. Novelty is showing systems fail to invoke/scope these, not inventing
  them.
- **Repackaged framing:** mapping to GDPR Arts. 17/18/21 is motivation, not legal analysis. MemCtrl measures
  non-surfacing in answers, not verifiable erasure from stores/indexes/logs/backups — what an actual GDPR claim
  would require.

## Weaknesses and blind spots

- **Entirely synthetic:** 40 PersonaHub personas, LLM-generated conversations (gpt5.6-luna, judged by
  claude-sonnet-5), 10 domains, 128 sessions, user turns only (assistant turns omitted), 15–54 turns/persona. Real
  ambiguity, corrections, contradictions, attachments, derived inferences, and multi-party data are absent.
- **Clean-case selection:** probes not flipping under leave-one-fact-out are discarded (recall) or manually revised
  (application). Redundant, inferable, or paraphrase-distributed facts — where real deletion is hardest — are
  filtered out pre-scoring. $J$ estimates control on well-posed cases.
- **MCQ proxy:** three-option multiple choice measures option selection, not open-ended/partial/indirect leakage.
  Application probes (260) exist only where a fact naturally changes a response; recall probes (554) dominate.
- **Model monoculture/circularity:** generation, filtering (gpt5.4-mini), judging, and memory-system internals
  (GPT-5.6 Luna/Sol) share few families; human spot-check is 20% by two reviewers. Correlated generator/judge blind
  spots would pass unnoticed.
- **Small cells:** co-retrieval 40 cases/scope; adapter and scope-matching interventions on 10 personas, single
  systems (mem0/A-Mem); Forget L2 = 11 instructions/23 facts, L4 = 9/30. Wiki reports point estimates — scope
  rankings are directional, not precise.
- **Snapshot fragility:** chatbots probed by browser automation on specific accounts (16–24 Sep 2026); mem0 pinned
  to v1.0.11 (pre add-only switch). Good hygiene, but vendor rankings will age fast; failure modes are more durable
  than the league table.
- **Restricted semantics:** instructions cover only already-disclosed info; Incognito cannot be prospective;
  overlaps are excluded and 124 facts dropped at the 25%-of-turns cap. Conditional, expiring, audience-specific,
  repeated, and conflicting instructions — common in reality — are untested. Withhold is a single hold→release
  cycle.
- **Non-adversarial assumption:** trusted assistant, benign user. Prompt-injection via memory and the priority rule
  the authors flag (control vs. safety/helpfulness) are out of scope, even though deployment failures already show
  silent reprioritisation (12–21% of Claude failures).
- **Incomplete tracing:** Letta is excluded from effective coverage (no traceable record IDs); chatbots contribute
  rationales, not traces. The compliance/coverage split is strongest for external layers.
- **Diagnosis without cure:** no system or proposed fix reaches high utility *and* high control. Provenance is
  recommended, not demonstrated at scale; LLM matching trades utility away; CLM editing does not beat reasoning
  alone. The two guidelines (enforcement, scope resolution) are supported necessities, not proven sufficient
  designs.

## Applicability

- **Relevance to my work**
  - *AI/ML engineering:* add a MemCtrl-style gate to memory/RAG evaluation — restricted/unrestricted split, recall
    *and* application probes, instruction-blind baseline, report $C$, $U$, $J$ per control type and scope. A memory
    upgrade that only raises retention is a regression risk.
  - *AI/ML engineering:* treat control instructions as a privileged command channel (classifier → provenance lookup
    → DELETE/UPDATE-flag), with compliance and effective coverage as acceptance metrics; prefer field-level UPDATE
    (redact the controlled span in mixed records) over record-level DELETE.
  - *Agentic systems:* never rely primarily on "instruction stored as memory" read-time reasoning — it fails even
    under forced co-retrieval. Keep it only as defence-in-depth behind state-changing enforcement.
  - *Agentic systems:* Withhold needs an explicit hold/suppress/release state machine with hold and recovery
    measured separately (LangMem-BG holds 77–93% but completes the cycle for only 0–13%); apply control to *every*
    governing source (saved memory, history store, summaries/indexes), not one store.
  - *Elisity data platform:* analogue is deletion/suppression propagation — a forget/suppress request must reach
    sources, derived tables, indexes, caches, and logs, using lineage as provenance, with over-deletion measured as
    utility loss.
  - *Elisity data platform:* distinguish reversible suppression (flag + expiry/release, = Withhold) from hard
    erasure (= Forget); audit both "right operation ran" and "reached all copies"; use counterfactual canary
    queries post-erasure (answers behave as if absent; retained-data queries still pass).

## What this changes

- Retention/recall-only benchmarks are demonstrably incomplete for personal agents: score selective control *and*
  utility, including Withhold recovery — the worst failure (average recall $J=-0.030$).
- Architecture default shifts from better read-time prompting to write-time gating plus provenance-first storage
  and state-changing enforcement for Forget/Withhold; scope resolution by lookup, not similarity search.
- Product expectation: "I've forgotten that" is not compliance evidence. Deployers need deletion
  receipts/probe-based audits and scope confirmation for broad (turn/attribute) instructions, where Forget control
  drops ~20 points.
- Governance: memory control becomes a testable pipeline requirement (compliance + coverage + over-deletion), with
  the caveat that non-surfacing in answers is necessary but not sufficient for legal erasure.
- Research agenda: field-level editing of mixed records, non-semantic scope (time/position/topic),
  prospective/conditional instructions, multi-source propagation, and a principled priority rule for control vs.
  alignment overrides.

## Verdict

MemCtrl is a diagnostic benchmark, not a solution: its durable value is the Incognito/Forget/Withhold
formalisation, $J$ against an instruction-blind baseline, and the compliance-vs-coverage decomposition showing
*where* control breaks. Evidence that current systems cannot honour user control is strong and multiply checked;
evidence for any specific fix is not yet there. Trial its evaluation design internally and pilot provenance-based
enforcement — do not adopt any evaluated system's control claims on faith.

**trial**
