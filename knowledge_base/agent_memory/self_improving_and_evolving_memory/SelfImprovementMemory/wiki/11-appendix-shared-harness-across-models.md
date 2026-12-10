[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Shared Harness Across Models and SIM Implementation Details
**In one sentence:** The chunk tests a single text-classification harness shared by Grok 4.20 Reasoning, Claude Opus 5.5 and Gemini 3.8 Flash under five construction schemes, and documents SIM entry-matching, proposer/selector guidance, the JSON record format, and source-RSI/retention results.
## Key points
- The shared-harness test uses Grok 4.20 Reasoning, Claude Opus 5.5, and Gemini 3.8 Flash on the text-classification target suite, with 500 examples and five rollouts per example (2,500 rollouts) in each of the evolve and held-out splits.
- Five harness constructions are compared: B1 per-model harnesses, B2 shared unevolved seed, S1 sequential CRSI in weaker-to-stronger order (Grok 4.20 Reasoning → Gemini 3.8 Flash → Claude Opus 5.5), S2 unified synthesis pooling trajectory feedback each round, and S3 single-agent transfer evaluated cross-model.
- SIM entry matching is decided by the proposer itself with no separate similarity model, saved in the round's change manifest before evaluation, and merged deterministically only when root-cause text is identical while preserving all attempts.
- The proposer/selector guidance has eight rules, including treating entries as flexible prior experience, checking domain/benchmark/model, reusing rationales across changes, revising on new evidence, creating a new entry when no diagnosis fits, and weighting task-specific evidence less when both benchmark and model change.
- Each run stores SIM in one JSON file with `next_id`, `carried_from`, `aliases` (e.g. `"P6": "P5"`), and `problems`; each entry has `{id, name, opened_round, attempts[]}` and each attempt has `{round, sample, accepted, backfilled, what, files, predicted, fixed, missed, passed, total, domain}`.
- Source RSI with Gemini 3.8 Flash improves the held-out source score in all six settings by 2.75–6.41 points, with held-out gain exceeding evolve-set gain in five of six settings except FewShotAll (6.41 held-out vs 6.60 evolve-set).
- In the source-retention trace from a common start of 90.22, Full SIM ends at 88.89 and Problem-Only Memory at 88.44 with a lowest score of 88.44 (1.78-point drop), versus Harness Transfer falling to 86.67 in round 2 and ending at 87.56 and Cold Start going from 85.78 to 85.33.
---
## Shared-harness experiment setup
> "We test a harness shared by Grok 4.20 Reasoning, Claude Opus 5.5, and Gemini 3.8 Flash on the text-classification target suite (Table 2)."

| Item | Value from chunk |
|---|---|
| Models | Grok 4.20 Reasoning, Claude Opus 5.5, Gemini 3.8 Flash |
| Suite | text-classification target suite (Table 2) |
| Evolve set | 500 examples, five rollouts per example (2,500 rollouts per split) |
| Held-out set | 500 examples, five rollouts per example (2,500 rollouts per split) |

Harness construction:

- "B1: Per-model harnesses. Each policy model runs its own RSI and is evaluated with its own evolved harness."
- "B2: Shared seed. All three models use the same unevolved harness."
- "S1: Sequential CRSI. The order is Grok 4.20 Reasoning, Gemini 3.8 Flash, then Claude Opus 5.5, from weaker to stronger policies in this setting. Each model passes the evolved harness and SIM to the next."
- "S2: Unified synthesis. Each round pools trajectory feedback from all three models to propose updates to one shared harness."
- "S3: Single-agent transfer. We evolve a harness separately with each of the three policy models, then evaluate each resulting harness with all three models."

> "This experiment tests the performance of a common harness; Table 6 separately tests the effect"

## SIM implementation (Appendix D)
**Covers:** Appendix D, §§D.1–D.3

> "We supplement §3 with entry-matching details, prompt guidance, and the stored record format."

### D.1. How Are Entries Matched?
> "For the update in §3.2, the proposer itself decides whether a diagnosis matches an existing root cause; no separate similarity model is used. Its choice is saved in the round's change manifest before evaluation. Entries are merged deterministically when their root-cause text is identical, preserving all attempts."

### D.2. How Do the Proposer and Selector Use SIM?
> "The prompt guidance for §3.3 is summarized below:"

1. "Treat entries as prior experience, with flexibility to choose a different edit."
2. "Check the domain, benchmark, and model behind each entry."
3. "Start with an existing diagnosis when it explains the current failure."
4. "Reuse the rationale and reassess the edit after a benchmark or model change."
5. "Revise, replace, or override a harness modification when new evidence warrants it."
6. "Revisit a tested direction only when new evidence justifies it."
7. "Create a new problem entry when existing diagnoses do not explain the failure."
8. "Give task-specific evidence more weight in similar settings and less when both benchmark and model change."

### D.3. What Does a SIM Record Contain?
> "Each run stores SIM in one JSON file, with the following schematic structure:"

```
{ "next_id": 10,
  "carried_from": { "arm": <source run>, "domain": "coding_enriched",
                    "into": <target run> },
  "aliases": { "P6": "P5" },              // P6 was merged into P5
  "problems": [ ...entries P1 P2 P3 P4 P5 P7 P8 P9... ] }
```

- "Each problem entry contains {id, name, opened_round, attempts[]}. name gives the root-cause hypothesis, and opened_round records its first diagnosis."
- "Each attempt contains: {round, sample, accepted, backfilled, what, files, predicted, fixed, missed, passed, total, domain}. what and files describe the edit, and domain identifies its setting."
- "predicted lists the tasks expected to be fixed before evaluation; fixed and missed record the outcomes afterward."
- "passed/total gives the successful and total trials in that attempt's evolve-set evaluation."
- "accepted means the selector chose the edit in that round, even if some predicted fixes failed."
- "The edit may later be changed or replaced while its record stays in SIM, as in the P8 case in Appendix F.2."
- "Predictions for the same task in different rounds are separate observations."
- "carried_from identifies the source and target runs; aliases keeps the identifiers of merged entries (for example, P6→P5)."
- "Read each entry's ID and opened_round within its recorded run context. Appendix F gives records as stored, including P3 in Figure 12."

## Additional results (Appendix E)
**Covers:** Appendix E, §§E.1–E.3 plus Figure 7 caption

> "We report source-RSI scores (§E.1), exact target scores (§E.2), source retention (§E.3), and memory and harness-agent ablations (§E.4)."
> "The model-generation, shared-harness, and ten-pair coding results are in the main text (Tables 1, 2, and 3); edit histories and cases are in Appendix F."
> "Evaluation and reporting follow Appendices B and C.4; differences are absolute score points."

### E.1. Does Source RSI Improve the Seed Harness?
> "Source RSI improves the held-out source score in all six settings, by 2.75–6.41 points (Figure 7). In five settings, the held-out gain exceeds the evolve-set gain; the exception is FewShotAll, with held-out and evolve-set gains of 6.41 and 6.60 points."
> "Section 4.2 examines whether these source gains yield a better target starting point."

### E.2. How Do the Methods Compare on the Target?
> "Tables 5 and 6 give the numerical results plotted in Figures 3 and 4, respectively."

### E.3. How Much Source Performance Is Retained?
> "Both memory conditions retain more source performance in this run. In Figure 8, Full SIM and Problem-Only Memory end at 88.89 and 88.44, respectively, from the common starting score of 90.22. Their lowest source score is 88.44, a drop of 1.78 points. Harness Transfer falls to 86.67 in round 2 and ends at 87.56; Cold Start begins at 85.78 and ends at 85.33."
> "Section 4.4 relates this trace to target progress: the two memory conditions retain similar source performance, while Full SIM improves more on TB4."

Figure 7 caption as stored:
> "Figure 7 | Source RSI with Gemini 3.8 Flash: scores of the seed harness H0 and the source-evolved harness HS on the source evolve set and the held-out source evaluation set. (a) Coding on TB2.1 from the AHE seed; (b) coding on TB2.1 from Terminus-2; (c) text classification on the source suite from NoMemory; (d) the same from FewShotAll; (e) workspace tasks on Harvey LAB; (f) engineering design on EngDesign. HS is the starting harness of Harness Transfer, Problem-Only Memory, and Full SIM in Figure 3. Open and teal bars show seed and source-evolved scores for each split, with both values labeled. All panels share a zero baseline and the same score scale."

**Covers:** Chunk 11/17 slug `11-we-test-a-harness-shared-by` — shared-harness setup (B1/B2/S1–S3) plus Appendix D (SIM implementation) and Appendix E.1–E.3 / Figure 7 (source RSI and retention numbers)
