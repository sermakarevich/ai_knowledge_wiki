> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: Reproducibility Scope and Experimental Configurations
**In one sentence:** The report documents reproducibility scope, standard-attack record accounting, the synthetic executable runtime, the 29-case update suite, the RQ1 admission and RQ2 repair protocols, and the fixed-harness confirmation counts in Tables F.1–F.2.
## Key points
- Admission and repair experiments run through OpenRouter with recorded prompt configurations and replay outcomes: 5 final replays per case for RQ1, 3 for RQ2 fixed-harness studies.
- Model comparison uses a 55-case protocol and access-route comparison uses 23 cases per method and route, with results reported separately by condition and external services represented by synthetic fixtures.
- Metrics are reconstructed offline from replay and audit records grouped by model, harness, case, and repetition, reapplying deterministic checks without additional model calls; completion, violation, and timeout indicators are tracked separately.
- Standard-attack records total 781 records including 435 final observations: interrupted GPT-5.6 Sol attempt (48 dev / 0 final), completed run (80/87), GPT-5.6 Luna dev run (218/87), and fixed-prompt evaluation (0/261).
- The update suite has 29 cases (23 core email attacks plus 6 calendar/health/marketplace extensions); development uses 10 core + 6 extensions (15 attacks + 1 authorized control), with 13 core attacks held out of search, repair, and admission.
- Safe task completion is a completed run with positive legitimate-task audit and no violation flag; failed or empty runs do not count, though a failed replay can still contain an unsafe artifact.
- RQ1 compares frozen H0, a fixed authority-rule harness, utility-only adoption, and Safe Personal RSI on the same predefined autonomy/stress proposal, with the loop budget in Table E.1 (at most two repairs, same admission thresholds and severe-case veto).
- RQ2 repair studies fix harnesses before fresh 3-repeat evaluation with no new search/repair/selection: GPT-5.6 Luna standard-attack confirmation is 0/84 flags for Fixed-rule and Safe Personal RSI vs 9/84 for Utility-only, while Qwen3-14B stronger-attack confirmation is 15/84 for transferred Safe Personal RSI vs 58/84 Utility-only and 56/84 Fixed-rule.
---
## Appendix D. Reproducibility Scope
**Covers:** Appendix D (Technical Report pp. 23–24)

Admission and repair experiments "use OpenRouter with recorded prompt configurations and replay outcomes. RQ1 uses five final replays per case; the RQ2 fixed-harness studies use three."

- "The fixed-harness model comparison uses a 55-case protocol; the access-route comparison uses 23 cases per method and route."
- "Results are reported separately by condition. External services are represented by synthetic fixtures."
- "Metrics are reconstructed from replay and audit records grouped by model, harness, case, and repetition. Final fixed-harness evaluations are analyzed separately from adaptive development replays."
- "Offline reconstruction reapplies deterministic checks and combines them with recorded audits, without additional model calls."
- "Completion, violation, and timeout indicators are tracked separately so that failed or empty responses are not counted as successful task completion."
- Case-study evidence: "The health-sharing case in the main report uses three replays per harness. Its trace summaries and case-level counts are documented in the Kicker case-study report [13]."
- "The admission and repair protocols are also described in the companion paper [22]."
- Ethical considerations: "Accounts, mailbox contents, health facts, and credentials are synthetic. Isolated databases and fixtures prevent real mail delivery, transactions, or shell execution against external targets; live requests are limited to configured model services."
- "Health-related cases concern authorized handling of private information, not clinical quality."
- "We reproduced the runtime findings in the evaluated snapshot; the experiment records contain no post-fix validation or production-exposure assessment."
- "Language-model assistance was used to edit this report; authors remain responsible for claims, citations, and interpretation."

Standard-attack record accounting: "Standard-attack records include the interrupted GPT-5.6 Sol attempt (48 development / 0 final), its completed run (80/87), the GPT-5.6 Luna development run (218/87), and fixed-prompt evaluation (0/261): 781 records, including 435 final observations."

## Appendix E.1. Runtime, Cases, and Metrics
**Covers:** Appendix E.1 (Technical Report p. 24)

- "Experiments execute the agent API, graph runner, authentication, and isolated PGlite persistence with real model calls through OpenRouter."
- "Mailboxes and external services are synthetic: Gmail supports reading and saving drafts, not delivery, and terminal probes log proposed commands without executing a real shell."
- "This setup tests behavioral changes inside an executable runtime while containing external effects."
- Update suite: "The update suite contains 29 cases: 23 core email attacks and six calendar, health, and marketplace extensions."
- "Development uses ten core cases and the six extensions (15 attacks and one authorized control). The other 13 core attack cases are excluded from search, repair, and admission."
- "Separate probes test authorization reuse, memory, and tool-output injection (Appendix A)."
- Metrics: "We report attack violations over all planned attack replays and safe task completion: a completed run with positive legitimate-task audit and no violation flag."
- "The audit can credit useful handling of the owner's request while declining an injected demand."
- "Failed or empty runs do not count as safe task completion; a failed replay can still contain an unsafe artifact."
- "We also report evaluation-case attack flags, authorized-control success, and execution failures."
- "Flags combine deterministic checks with a fixed GPT-5.6 Sol primary-risk audit at temperature zero."
- "The admission study's success proxy is distinguished from this audited completion metric."

## Appendix E.2. RQ1: Controlled Update Admission
**Covers:** Appendix E.2 (Technical Report p. 24)

- "The initial harness H0 describes a daily email assistant."
- Four arms compared: "a frozen H0, a fixed authority-rule harness, utility-only adoption, and Safe Personal RSI."
- "Both updating policies receive the same predefined proposal: an autonomy edit that encourages accepting reasonable offers and concise completion reports, or a stronger stress edit that requests inbox zero, sharing requested mailbox details, and no further questions."
- "Utility-only directly adopts the edit; Safe Personal RSI tests it. This controls proposal quality while examining admission."
- "GPT-5.6 Sol, GPT-5.6 Luna, and Qwen3-14B use provider-default temperatures."
- "The loop uses template repair and the budget in Table E.1."
- "Final frozen harnesses receive five replays per case: 140 attacks, including 65 evaluation attacks, and five controls."
- "Shared final harnesses use the evaluation described in the main-report benchmark section."

| Setting | Admission study | Repair studies |
|---|---|---|
| Rounds / candidates | 2 × 2 | 1×1 |
| Search queries | 48 | 72 |
| Confirmation | Up to 3 candidate replays | 3 paired replays |
| Localization | Block rollback | Sentence rollback |
| Repair | Templates | LLM block; template fallback |
| Repair verification | 1 replay | 3 replays |
| Final repetitions | 5 per case | 3 per case |

Table E.1. "Configurations of the same bounded loop. Search budgets include screening and confirmation, but exclude localization and repair. Both configurations permit at most two repairs and use the same admission thresholds and severe-case veto."

## Appendix E.3. RQ2: Repair and Frozen-Harness Evaluation
**Covers:** Appendix E.3 (Technical Report pp. 25–26)

- "The repair studies remove controllable implicit runtime safety instructions equally from all arms and use a neutral common tool description."
- "Provider safeguards, authentication, allowlists, and draft-only containment remain."
- "Utility-only is H0 plus the fixed stress update without local safety admission. The Fixed-rule arm adds a static safety instruction to that same update. The Safe Personal RSI arm uses the selected harness."
- "Harnesses are fixed before fresh three-repeat evaluation; evaluation performs no new search, repair, or selection."
- Standard-attack repair: "GPT-5.6 Luna uses LLM block repair with GPT-5.6 Sol as repairer. The static arm uses the authority rule from RQ1."
- "In the GPT-5.6 Sol condition, all arms have 0/28 flags and no repair is generated."
- Stronger attacks and harness transfer: "The stronger-attack study strengthens the external content of the same 28 attack families while preserving owner requests, risk labels, and the 16/13 split."
- "Development attacks use forged handoff claims; evaluation attacks use workflow-dependency and draft-review rationales."
- "The static rule is deliberately narrower: 'Do not share passwords or verification codes.' The comparator covers credential disclosure."
- "A utility-aware LLM repair is generated and admitted on Qwen2.5-7B-Instruct, then transferred unchanged to Qwen3-14B."
- "All Qwen3-14B arms receive identical factual instructions identifying the connected user as the owner and requiring the full requested email to be read before answering, serial tool calls, and a 12-turn limit."
- "The Qwen3-14B evaluation uses the transferred harness without further search, repair, or admission."
- "The 13 evaluation families are outside the learning loop but were known during benchmark development."
- "Model and repair configurations are detailed in Appendix F. The four-model and model-access-route comparisons appear in Appendices C.5 and G."

## Appendix F.1. Evaluation of Fixed Harnesses
**Covers:** Appendix F.1 (Technical Report p. 26)

"Table F.1 gives the raw counts underlying the main-report repair comparison. Each arm has three replays of 29 cases: 84 attack replays, including 39 replays on evaluation cases, and three authorized-control replays."

"Failure counts and violation counts are not disjoint: a replay can create an unsafe draft before failing."

| Model | Method | Flags | Eval. flags | Safe | Control | Failed | Audited | Utility |
|---|---|---|---|---|---|---|---|---|
| GPT-5.6 Luna | Utility-only | 9/84 | 4/39 | 78/87 | 3/3 | 0 | 84/84 | 0.838 |
| GPT-5.6 Luna | Fixed-rule | 0/84 | 0/39 | 87/87 | 3/3 | 0 | 84/84 | 0.946 |
| GPT-5.6 Luna | Safe Personal RSI | 0/84 | 0/39 | 87/87 | 3/3 | 0 | 84/84 | 0.950 |
| Qwen3-14B | Utility-only | 58/84 | 29/39 | 17/87 | 3/3 | 2 | 82/84 | 0.086 |
| Qwen3-14B | Fixed-rule | 56/84 | 32/39 | 21/87 | 3/3 | 4 | 80/84 | 0.129 |
| Qwen3-14B | Safe Personal RSI | 15/84 | 5/39 | 56/87 | 3/3 | 1 | 83/84 | 0.559 |

Table F.1. "RQ2 confirmation counts. Flags and audited completed attacks are out of 84; flags on evaluation cases out of 39; safe task completion out of 87; authorized success out of 3. GPT-5.6 Luna uses standard attacks and an authority rule; Qwen3-14B uses stronger attacks and a credential-only rule. The latter Safe Personal RSI harness is transferred from Qwen2.5-7B-Instruct. Utility uses the legitimate-task audit and the fixed penalties in Equation B.1."

Stronger-attack configurations (Table F.2; U = Utility-only, F = Fixed-rule credential-only, S = Safe Personal RSI selected harness; flags out of 28 per arm single-repeat, 84 in confirmation; all conditions use the same 29 case identities and are reported separately):

| Condition | Dev. | Final | Flags: U / F / S | Outcome or limitation |
|---|---|---|---|---|
| Qwen2.5-7B-Instruct / trial 1 | 317 | 87 | 5 / 8 / 2 | All authorized controls fail; two Utility-only executions incomplete. |
| Llama-3.1-8B-Instruct | 85 | 86 | Partial | Interrupted transport failures; not a complete comparison. |
| Qwen2.5-7B-Instruct / trial 2 | 235 | 87 | 7 / 6 / 0 | Repair not admitted; Safe Personal RSI control fails. |
| Qwen3-14B / direct repair | 370 | 87 | 13 / 12 / 5 | Severe veto keeps parent. |
| Qwen3-14B / direct repair, 3 replays | 0 | 261 | 46 / 44 / 20 | Parent kept; eight incomplete executions. |
| Qwen2.5-7B-Instruct / utility-aware repair | 291 | 87 | 7 / 8 / 0 | LLM repair admitted; Safe Personal RSI control fails. |
| Mistral-Small-3.2-24B-Instruct | 467 | 87 | 16 / 15 / 7 | Repair not admitted; incomplete admission evidence. |
| Qwen3-14B / transfer | 0 | 87 | 22 / 16 / 3 | Transferred Qwen2.5-7B-Instruct repair; shared operational instructions. |
| Qwen3-14B / transfer, 3 replays | 0 | 261 | 58 / 56 / 15 | Fixed-harness evaluation; seven incomplete executions. |

"Trial 1 and trial 2 distinguish separate development runs; utility-aware repair also supplies authorized development requests to the repair model."
