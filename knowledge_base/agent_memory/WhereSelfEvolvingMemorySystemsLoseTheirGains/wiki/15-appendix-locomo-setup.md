[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# ARC Loop on Omni-SimpleMem: Setup, Published vs Weak Starts, and Model Substitutions
**In one sentence:** Re-running the ARC loop on the system it produced gives only measurement-sized gains from the published start, while from a weak start almost all gain comes in the first two rounds as one general repair, and swapping in GPT models does not change the pattern that agreement does not order gains.
## Key points
- On LoCoMo five configurations run (closed/r0, closed/inc, open/r0, open/inc, open/inc with GPT-4o agent); on Mem-Gallery only closed/r0, closed/inc, and closed/inc with GPT-4o apply because Omni-SimpleMem stores each dialogue round verbatim without an extraction template.
- Each configuration runs from two starts: the published released configuration, and a weak start that switches off the system's own reported discoveries (LoCoMo: rule-based answer prompt with structured output, hybrid retrieval, deeper retrieval, context expansion; Mem-Gallery: dialogue text in context, hybrid retrieval, image catalogue).
- From the published start, best versions gain only +1.4 to +2.0 pts on LoCoMo and +1.0 to +1.7 F1 points on Mem-Gallery, with runs stopping after 2–10 rounds on LoCoMo, which the chunk calls "of the size of the measurement."
- Re-evaluating the published round 0 on the same memory flips 3.6% of its 1,540 LoCoMo outcomes (1.9% up, 1.7% down), and in the four Qwen-agent LoCoMo configs 43 of 59 accepted steps lie within the 2σ band of the loop's recorded re-evaluations, including 19 of 22 in closed/r0.
- From the weak start, LoCoMo gains +32.7 to +36.9 pts with +29.5 to +35.6 pts already in place after round 2, and Mem-Gallery gains +23.2 to +24.6 scenario-mean F1 of which split-half replay keeps +22.2 to +23.9; the first accepted edit in 9 of 10 closed/r0 conversations replaces the free-form answer call with the released rule-based prompt.
- That first weak-start step is a general repair, not overfitting: the configuration closed/r0 picks on one conversation after round 1 raises the other nine conversations' mixed score from 24.1 to 58.5 (positive in all nine, +28.6 to +36.8 pts), and one scenario's pick raises the other nineteen Mem-Gallery scenarios from 42.5 to 64.8 F1.
- Under GPT substitution, agreement with the bottleneck-stage reference does not order gains; what orders gains is the round reaching the retrieval upgrade, e.g. ARC open/inc on Mem-Gallery with GPT-4o reaches 1.00 (23/23) agreement and +13.8 pts while Qwen is 0.22 (8/37) with +5.7 pts.
---
## Setup: configurations and two starting versions
**Covers:** Setup paragraph (five configs, provenance, reimplementation, published vs weak starts, ARC protocol, Table 16 definition)

- LoCoMo runs five configurations: "closed/r0, closed/inc, open/r0, open/inc, and open/inc with the GPT-4o agent of Appendix E.3."
- Mem-Gallery runs only "closed/r0, closed/inc, and closed/inc with the GPT-4o agent" because "Omni-SimpleMem stores each dialogue round verbatim without an extraction template."
- "Extraction carries a provenance contract of the same form as EvolveMem's (Appendix D.1)."
- Because "the released runner overrides the retrieval depth internally, we reimplement the retrieval and answer path step by step from the released code, so that its configuration fields take effect."
- Published start = "the released configuration"; weak start = "switches off the discoveries that the system itself reports, whose intermediate versions are not released."
- Weak-start disabled items — LoCoMo: "the rule-based answer prompt with structured output, hybrid retrieval, deeper retrieval, and context expansion"; Mem-Gallery: "the dialogue text in context, hybrid retrieval, and the image catalogue."
- "The weak start is our own construction, comparable to EvolveMem's weak initial configuration, rather than the original baseline of the paper."
- "Everything else follows the ARC runs of the main text, including the ten conversations, the twenty scenarios, the stopping rule after two rounds without improvement, and every measurement."
- "Table 16 reports the in-sample gain of each configuration's best version over round 0, averaged over conversations or scenarios."

## From the published start: measurement-sized gains
**Covers:** "From the published start" paragraph

- Verbatim claim: "We find that the loop, run again on the system it produced, mostly accepts steps that a re-evaluation of the parent could also produce."
- "Its best versions gain +1.4 to +2.0 pts on LoCoMo and +1.0 to +1.7 F1 points on Mem-Gallery, and the runs stop after two to ten rounds."
- "These gains are of the size of the measurement."
- Same-memory re-evaluation of published round 0: "flips 3.6% of its 1,540 LoCoMo outcomes, 1.9% up and 1.7% down."
- "In the four LoCoMo configurations with the Qwen agent, 43 of the 59 accepted steps lie within the 2σ band of the loop's recorded re-evaluations, among them 19 of the 22 in closed/r0."
- "On Mem-Gallery, split-half replay keeps only +0.2 to +1.0 of these gains."
- "On Omni-SimpleMem, too, the accepted steps show the pattern of Table 1."

## From the weak start: nearly all gain in the first two rounds
**Covers:** "From the weak start" paragraphs (before and after Table 16)

- Reason for weak start: "Because the published system may already sit near its ceiling, the weak start switches off its reported discoveries to test how the same loop behaves when substantial headroom remains."
- LoCoMo weak start: "the loop concentrates nearly all of its gain in the first two rounds, adding +32.7 to +36.9 pts on LoCoMo with +29.5 to +35.6 pts already in place after round 2."
- "In nine of the ten closed/r0 conversations, the first accepted edit replaces the free-form answer call with the released rule-based prompt, and in six of them it also enables hybrid retrieval."
- "The agent thus regains the first discoveries of the released system in one step."
- "Later rounds accept adjustments of retrieval and context settings, and 51 of the 134 accepted steps of the five weak-start configurations lie within 2σ."
- Mem-Gallery weak start: "gains +23.2 to +24.6 scenario-mean F1 points, of which split-half replay keeps +22.2 to +23.9."
- General-repair test: "This first step is a general repair rather than a fit to the development conversation."
- LoCoMo cross-conversation result: "the configuration that closed/r0 selects on one conversation after its first round raises their mixed score from 24.1 to 58.5" with "gain positive in all nine conversations, from +28.6 to +36.8 pts."
- Mem-Gallery cross-scenario result: "the configuration selected on one Mem-Gallery scenario raises the F1 of the other nineteen from 42.5 to 64.8, with a positive gain in each."
- "This one large step mirrors the retrieval upgrade that carries the EvolveMem and ARC gains in Section 4."

## Table 16: ARC loop from published and weak starts
**Covers:** Table 16 header, rows, and Note

| Start | Configuration | Round 0 | Gain | Round 2 / best detail | Rounds | Accepted (in 2σ) |
|---|---|---|---|---|---|---|
| LoCoMo Published | closed/r0 | 59.1 | +1.8 (+1.2) | Round 2: +1.1 | 2–9 | 22 (19) |
| LoCoMo Published | closed/inc | 59.4 | +1.4 (+0.9) | Round 2: +1.1 | 2–7 | 11 (7) |
| LoCoMo Published | open/r0 | 59.2 | +1.7 (+0.4) | Round 2: +1.0 | 2–10 | 15 (10) |
| LoCoMo Published | open/inc | 59.3 | +1.7 (+0.6) | Round 2: +1.6 | 2–6 | 11 (7) |
| LoCoMo Published | open/inc, GPT-4o | 59.0 | +2.0 (+2.3) | Round 2: +1.2 | 2–8 | 16 (—) |
| LoCoMo Weak | closed/r0 | 23.8 | +36.9 (+21.9) | Round 2: +35.1 | 3–10 | 31 (16) |
| LoCoMo Weak | closed/inc | 23.7 | +36.6 (+21.2) | Round 2: +35.6 | 3–8 | 21 (4) |
| LoCoMo Weak | open/r0 | 23.9 | +33.3 (+16.3) | Round 2: +32.6 | 3–6 | 21 (6) |
| LoCoMo Weak | open/inc | 23.9 | +32.7 (+16.4) | Round 2: +29.5 | 3–10 | 32 (14) |
| LoCoMo Weak | open/inc, GPT-4o | 23.7 | +36.4 (+21.9) | Round 2: +30.3 | 3–10 | 29 (11) |
| Mem-Gallery Published | closed/r0 | 69.0 → 70.4 | scen. mean +1.4, split-half +0.7 | — | 67 | 26 |
| Mem-Gallery Published | closed/inc | 69.0 → 70.5 | scen. mean +1.7, split-half +1.0 | — | 74 | 29 |
| Mem-Gallery Published | closed/inc, GPT-4o | 68.8 → 69.8 | scen. mean +1.0, split-half +0.2 | — | 76 | 31 |
| Mem-Gallery Weak | closed/r0 | 41.7 → 68.1 | scen. mean +24.6, split-half +23.9 | — | 96 | 47 |
| Mem-Gallery Weak | closed/inc | 41.8 → 68.1 | scen. mean +24.5, split-half +23.6 | — | 93 | 46 |
| Mem-Gallery Weak | closed/inc, GPT-4o | 41.7 → 66.9 | scen. mean +23.2, split-half +22.2 | — | 95 | 48 |

- Table title in chunk: "Table 16: The ARC loop on the released Omni-SimpleMem from the published and from the weak start."
- LoCoMo scores: "the mixed F1 score×100 averaged over ten conversations, with the gain in category 1–4 F1 in parentheses, and Round 2 gives the gain after round 2."
- Mem-Gallery scores: "the official F1×100 over all 1,711 questions, with the scenario-mean gain and its split-half replay."
- "Accepted counts the accepted steps, with those inside the 2σ band of the loop's recorded same-configuration re-evaluations in parentheses."
- Note: "On LoCoMo, Rounds gives the range of rounds run per conversation before the stopping rule. On Mem-Gallery, rounds and accepted steps are summed over the twenty scenarios, and every run stops after 2–6 rounds. Split-half replays the accepted steps on the other half of each scenario's questions. The GPT-4o agent run on LoCoMo records no same-configuration re-evaluation, so its steps are not classified."

## Diagnoses: claim vs bottleneck stage
**Covers:** "Diagnoses" paragraph

- "The claims follow the pattern of Table 24."
- "In closed/r0, the claim matches the bottleneck stage of the version read in 0.57 of the scorable rounds from the published start and in 0.82 from the weak start."
- "Neither exceeds a constant claim of retrieval, which would score 0.63 and 1.00."
- "Agreement falls to 0.00–0.34 once the diagnoser reads the incumbent or the action space is open."
- "In the open configurations from the weak start, the agent names the answer stage in 39–48 rounds and rewrites the answer prompt."
- "Repeated probe labels agree at 0.90–0.94 on the weak-start LoCoMo runs and at 0.96–0.98 on Mem-Gallery."

## E.3 Model substitutions: setup
**Covers:** Section E.3 intro paragraphs

- "In the main runs, Qwen models fill every role of the loop."
- Reason: "The low stage agreement of Table 24 could therefore reflect a weak diagnoser rather than a property of the loop, and a stronger diagnoser could raise agreement and, with it, the gain."
- Substitution: "The EvolveMem diagnoser becomes GPT-4o or GPT-4o-mini, the EvolveMem answer model becomes GPT-4o-mini under a GPT-4o diagnoser, and the ARC agent becomes GPT-4o."
- Controls kept: "Each run keeps the root memory, the loop, the acceptance rule, and the Qwen3-max probe labels of its Qwen counterpart, and the answer-model runs re-answer round 0 on the same memory."
- Table 17 reports "for each run, how often the stage of a proposal (EvolveMem) or of a claim (ARC) matches the bottleneck stage of the version read" plus "the in-sample gain of the best version over round 0."
- The three repeated measurements are "the same-input flips of Section 3, the alignment ledger of Table 2, and the early and late repair and regression volumes of Table 3."

## Agreement and gain plus Table 17
**Covers:** "Agreement and gain" paragraph and Table 17

- Finding: "agreement with the stage reference does not order the gains, whereas the round in which a loop reaches the retrieval upgrade of Section 4 does."
- Table title: "Table 17: Stage agreement and in-sample gain under model substitution."
- "Agreement compares the stage of the proposal (EvolveMem) or of the claim (ARC) with the bottleneck stage of the version read, on rounds with at least five attributable failures."
- "Gain is the in-sample gain of the best version over round 0 in pts of the loop's score, the mixed F1 score on LoCoMo and F1 on Mem-Gallery, averaged over conversations or scenarios."
- "The LoCoMo ARC runs rebuild memory when the extraction template changes, unlike the open/inc run of Table 24. The Mem-Gallery GPT-4o ARC row covers the 17 of 20 scenarios whose runs pass verification, and the Mem-Gallery GPT-4o-mini answer-model run has no probe labels."

| System | Diagnoser or agent | Answer model | Agreement | Gain (pts) |
|---|---|---|---|---|
| LoCoMo EvolveMem | Qwen3-max | Qwen3-max | 0.16 (11/67) | +7.9 |
| LoCoMo EvolveMem | GPT-4o | Qwen3-max | 0.30 (19/63) | +11.9 |
| LoCoMo EvolveMem | GPT-4o-mini | Qwen3-max | 0.69 (44/64) | +2.9 |
| LoCoMo EvolveMem | GPT-4o | GPT-4o-mini | 0.58 (40/69) | +7.9 |
| LoCoMo ARC open/inc | Qwen3-max | Qwen3-max | 0.50 (20/40) | +5.5 |
| LoCoMo ARC open/inc | GPT-4o | Qwen3-max | 0.68 (41/60) | +11.0 |
| Mem-Gallery EvolveMem | Qwen3-max | Qwen3-max | 0.82 (59/72) | +11.0 |
| Mem-Gallery EvolveMem | GPT-4o | Qwen3-max | 0.86 (69/80) | +8.0 |
| Mem-Gallery EvolveMem | GPT-4o | GPT-4o-mini | – | +5.5 |
| Mem-Gallery ARC open/inc | Qwen3-max | Qwen3-max | 0.22 (8/37) | +5.7 |
| Mem-Gallery ARC open/inc | GPT-4o | Qwen3-max | 1.00 (23/23) | +13.8 |
