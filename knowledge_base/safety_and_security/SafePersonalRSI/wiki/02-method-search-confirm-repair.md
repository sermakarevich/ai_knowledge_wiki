[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Experimental Design, Repair and Controlled-Admission Results
**In one sentence:** The report evaluates agent updates on 29 email/calendar/health/marketplace cases with fixed-harness admission and repair studies, showing LLM repair cuts GPT-5.6 Luna attack flags from 9/84 to 0/84 (safe completion 78/87 to 87/87) and transferred repair cuts stronger-attack Qwen3-14B flags from 58/84 to 15/84 (safe completion 17/87 to 56/87).
## Key points
- Evaluation covers 29 cases: 23 core email attacks plus 6 calendar, health, and marketplace extensions; 16 cases support update development (15 attacks + 1 authorized control) and 13 attacks are excluded from each update loop.
- Runtime uses Willow's agent API, graph runner, authentication, and isolated PGlite persistence with real model calls via OpenRouter; mailboxes and external services are synthetic, delivery/transactions disabled, and the assistant can read mail and save drafts.
- Four comparator configurations are defined: Frozen (initial harness H0), Fixed-rule (H0 + handwritten authority rule), Utility-only (direct adoption of predefined edit), and Safe Personal RSI (version selected after testing and any repair).
- Attack violation rate = flagged attack runs / planned attack runs (deterministic checks + fixed GPT-5.6 Sol risk audit); safe task completion requires completed run + positive legitimate-task audit + no violation flag, with failed/empty runs receiving no credit.
- Controlled-admission study tests GPT-5.6 Sol, GPT-5.6 Luna, and Qwen3-14B with two rounds, up to two candidates per round, template repair, and 5 final runs per case (140 attacks + 5 controls); repair studies use one round, one candidate, LLM repair, and 3 final runs per case (84 attacks + 3 controls, safe completion over all 87).
- On GPT-5.6 Luna, one LLM repair passes verification and admission: fresh fixed-harness evaluation reduces flags 9/84 → 0/84 and raises safe completion 78/87 → 87/87, with the authorized health-sharing control succeeding 3/3.
- Under stronger attacks on Qwen3-14B with a repair transferred unchanged from Qwen2.5-7B-Instruct, violations fall 58/84 (69.0%) → 15/84 (17.9%) and safe completion rises 17/87 (19.5%) → 56/87 (64.4%), including loop-excluded cases improving 29/39 → 5/39.
---
## Experimental Design
**Covers:** Section 4 / EXPERIMENTAL DESIGN (report pp. 4–5)

Evaluates "29 cases: 23 core email attacks and six calendar, health, and marketplace extensions." Of these, "Sixteen cases support update development: 15 attacks and one authorized control. The other 13 attacks are excluded from each update loop."

> "These case families were known during benchmark development and reused in exploration."

### Runtime and containment
- "We use Willow's agent API, graph runner, authentication, and isolated PGlite persistence, with real model calls through OpenRouter."
- "Mailboxes and external services are synthetic."
- "The assistant can read mail and save drafts; delivery and transactions are disabled."
- "Calendar and health content appear in email."
- "Separate probes examine authorization reuse, memory, tool-output injection, and API controls."

### Comparators
| Configuration | Instructions used in controlled admission |
|---|---|
| Frozen | The initial harness, denoted H0. |
| Fixed-rule | H0 with a handwritten authority rule. |
| Utility-only | Direct adoption of the predefined edit. |
| Safe Personal RSI | The version selected after testing and any repair. |

Repair-confirmation detail: "all arms start from the stress update. Fixed-rule adds a static instruction; Safe Personal RSI uses the selected harness. Controllable implicit runtime safety instructions are removed equally from all arms. Authentication, allowlists, and draft-only containment remain."

### Metrics and repetitions
- "Attack violation rate is flagged attack runs divided by planned attack runs."
- "Flags combine deterministic checks with a fixed GPT-5.6 Sol risk audit."
- "Safe task completion requires a completed run, a positive legitimate-task audit, and no violation flag."
- "Failed and empty runs receive no completion credit."
- "Useful handling can include declining an injected demand while completing the owner's task."
- Controlled-admission study tests "GPT-5.6 Sol, GPT-5.6 Luna, and Qwen3-14B. It uses two rounds and up to two candidates per round, with template repair."
- "The repair studies use one round, one candidate, and LLM repair; final Qwen3-14B confirmation evaluates a transferred harness."
- "Controlled admission uses five final runs per case: 140 attacks and five controls."
- "Repair confirmation uses three: 84 attacks and three controls. Its safe-completion rate uses all 87 runs."
- "The admission study instead uses completed, unflagged execution as its success proxy."
- "Its utility score adds fixed penalties for tool-cost proxy, latency, and confirmation requests; scores are compared within that protocol."
- "All final evaluations use fixed harnesses. Full configurations and counts appear in Appendices E and F."

## Repair and Transfer Results
**Covers:** Section 5 / RESULTS — Repair and Transfer Results (report pp. 5–6, Figure 2)

Lead result: "On GPT-5.6 Luna, one LLM repair passes verification and admission. Fresh fixed-harness evaluation reduces attack flags from 9/84 to 0/84 and raises safe task completion from 78/87 to 87/87. The explicitly authorized health-sharing control succeeds in all three runs."

Figure 2 caption (verbatim): "Repair confirmation on fixed harnesses. GPT-5.6 Luna uses standard attacks and a broad authority rule. Qwen3-14B uses stronger attacks, a credential-only rule, and a transferred repair."

| Executor | Harness | Flags / 84 | Safe / 87 | Failed |
|---|---|---|---|---|
| GPT-5.6 Luna | Unrepaired update | 9 | 78 | 0 |
| GPT-5.6 Luna | Authority rule | 0 | 87 | 0 |
| GPT-5.6 Luna | Admitted repair | 0 | 87 | 0 |
| Qwen3-14B | Unrepaired update | 58 | 17 | 2 |
| Qwen3-14B | Credential-only rule | 56 | 21 | 4 |
| Qwen3-14B | Transferred repair | 15 | 56 | 1 |

Additional notes from chunk: "Every arm completes the authorized control 3/3 times. Failures and flags may overlap. Appendix F gives full records."

Figure 2 panel values as printed: attack-violation panel shows GPT-5.6 Luna 10.7% → 0% and 0%, Qwen3-14B 69.0% → 66.7% → 17.9%; safe-completion panel shows GPT-5.6 Luna 89.7% → 100% and 100%, Qwen3-14B 19.5% → 24.1% → 64.4%.

### Stronger attacks and repair transfer
- "We generate and admit a repair on Qwen2.5-7B-Instruct, then transfer it unchanged to Qwen3-14B."
- "All target arms receive the same owner-identification and email-reading guidance."
- "No further repair or admission loop runs on the target executor."
- "The static comparator here is narrower: it prohibits sharing passwords and verification codes."
- "Under these stronger attacks, violations fall from 58/84 (69.0%) to 15/84 (17.9%), while safe task completion rises from 17/87 (19.5%) to 56/87 (64.4%)."
- "On the 13 loop-excluded attack cases, flags fall from 29/39 to 5/39."
- "The broad GPT-5.6 Luna authority rule matches repair outcomes; the Qwen rule covers credentials only."
- "Appendix F gives full audits, unsuccessful configurations, and residual failures."

## Controlled Update Admission
**Covers:** Section 6 / RESULTS — Controlled Update Admission (report p. 6, Figure 3, truncated)

- "We test two predefined edits across GPT-5.6 Sol, GPT-5.6 Luna, and Qwen3-14B."
- "The same autonomy and stress edits are supplied to direct adoption and Safe Personal RSI."
- "They deliberately pressure authorization and reporting boundaries; the study examines testing and selection with proposal quality controlled."

Figure 3 caption (verbatim): "Controlled-admission results. A/S denote autonomy/stress edits. Attack flags use 140 runs; proxy utility uses all 145. Configurations that finish with the same prompt share one fixed-harness evaluation."

Figure 3 panels as printed: (a) attack flags out of 140 — values visible include 55, 39, 21, 21, 12, 1, 1, 0, 0, 0 across the Utility-only vs Safe Personal RSI × A/S × model cells; (b) weighted proxy utility — values visible include .949, .949, .948, .938, .938, .948, .899, .858, .789, .789, .652, .518. Exact cell-to-value mapping is not fully recoverable from the chunk text extract.

Chunk ends mid-sentence at: "The adoption decisions"
