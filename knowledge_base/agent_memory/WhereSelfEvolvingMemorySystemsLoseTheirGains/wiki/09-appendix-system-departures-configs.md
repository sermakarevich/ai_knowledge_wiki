[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix: Departures from Released Systems and Configs (EvolveMem, MemPro, GEPA)
**In one sentence:** EvolveMem and MemPro run released code with fixed model substitutions (Qwen3-max, kimi-k3, Qwen3-30B-A3B), fixed rounds and splits, and documented scoring conventions, while GEPA reuses MemPro's baseline setting.
## Key points
- EvolveMem starts from its paper's initial config: BM25 retrieval only with k = 5 and context budget 8, running round 0 plus at most seven evolution rounds.
- EvolveMem keeps the released code's elitist acceptance loop, which differs from Algorithm 1 of the paper; Algorithm 1 is rerun from the same round 0 in Table 27.
- Harness substitutions for EvolveMem: GPT-4o replaced with Qwen3-max with fixed per-role models, LoCoMo-specific answer flags the diagnoser could switch on are disabled, and provenance is recorded during extraction.
- MemPro runs released evaluation with task temperature 0.3, at most three research iterations, released judge prompt, task model Qwen3-30B-A3B-Instruct-2507, evolving on a random 10% of LoCoMo and selecting by judge accuracy.
- MemPro departs from the paper in three settings: evolving agent is kimi-k3, judge is Qwen3-max instead of GPT-4o-mini, and task decoding uses released temperature 0.3 rather than paper's 0.7 and top-p 0.9.
- At paper temperature settings the root scores 80.00% on all 1,540 questions vs 78.25% and 78.64% in two evaluations at 0.3; the released root already contains evolved components (78.50% held-out vs 72.35% paper initial), with held-out gain after ten rounds +3.8 vs +4.7 pp.
- GEPA follows MemPro's baseline: updates the five prompts of MemPro's initial pipeline on the same development questions, with kimi-k3 reflection, Qwen3-30B-A3B task model, and fifteen passes.
---
## EvolveMem departures
**Covers:** Appendix B.2, EvolveMem paragraph

- Starts from "the initial configuration of its paper, BM25 retrieval only with k = 5 and a context budget of 8, and runs round 0 plus at most seven evolution rounds, as in its reported runs (Liu et al., 2026d)."
- "It keeps the acceptance rule of the released code, an elitist loop that differs from Algorithm 1 of the paper, and we rerun that Algorithm 1 from the same round 0 in Table 27."
- "Our harness replaces GPT-4o with Qwen3-max, fixes the model of each role, disables the LoCoMo-specific answer flags that the diagnoser could otherwise switch on, and records provenance during extraction (Appendix E.1)."
- Settings not listed follow the original papers.

## MemPro departures and GEPA setting
**Covers:** Appendix B.2, MemPro and GEPA paragraphs

- MemPro setup: "task temperature 0.3, at most three research iterations, and the released judge prompt, on the paper's task model Qwen3-30B-A3B-Instruct-2507."
- "As in the paper, it evolves on a random 10% of LoCoMo and selects by judge accuracy (Liu et al., 2026e). The release contains no split, so we draw the splits with our own seeds."
- Three departures: "Its evolving agent is kimi-k3, and its judge is Qwen3-max instead of GPT-4o-mini. Its task model decodes at the released temperature of 0.3 rather than at the paper's temperature 0.7 and top-p 0.9."
- Temperature check: "At the paper's setting, the root scores 80.00% on all 1,540 questions, against 78.25% and 78.64% in two evaluations at 0.3."
- Released root vs paper: "The released root already contains evolved components and scores 78.50% on held-out questions, above the 72.35% of the paper's initial framework. Its held-out gain after ten rounds is nonetheless close to that of the paper, at +3.8 against +4.7 pp."
- GEPA: "follows MemPro's baseline setting. It updates the five prompts of MemPro's initial pipeline on the same development questions, with kimi-k3 as reflection model, Qwen3-30B-A3B as task model, and fifteen passes over the questions."

## Models and roles (Table 7)
**Covers:** Appendix B.3, Table 7

| Role | Loops | Model |
|---|---|---|
| Extraction and answer model | EvolveMem, ARC, Omni-SimpleMem | qwen3-max (GPT-4o-mini answers in Appendix E.3) |
| Diagnoser or agent | EvolveMem, ARC, Omni-SimpleMem | qwen3-max (GPT-4o and GPT-4o-mini in Appendix E.3) |
| Evolving agent | MemPro; GEPA reflection | kimi-k3 |
| Task model | MemPro, GEPA | Qwen3-30B-A3B-Instruct-2507 |
| Selection judge | MemPro, GEPA | qwen3-max |
| Probe solver | EvolveMem, ARC stage probes | qwen3-max (GPT-4o-mini in Appendix C.2) |
| Gold-evidence probe answer models | All | qwen3-max, qwen3-30b-a3b, gpt-4o-2024-11-20, gpt-4o-mini |
| Stage annotator of claims and diffs | EvolveMem claims; MemPro and GEPA diffs | qwen3.8-max, two samples |
| Second judge for fixed-answer rejudging | MemPro held-out answers | GPT-4o-mini |

- "The main EvolveMem and ARC runs use Qwen3-max in every role, and in Appendix E.3 we substitute GPT-4o or GPT-4o-mini for the diagnoser, the answer model, and the ARC agent."

## Scoring conventions
**Covers:** Appendix B.3, Scoring paragraph

- "EvolveMem and ARC select versions by a mixed F1 score. On LoCoMo it combines the F1 of categories 1–4 with the refusal score of category 5 and weights every conversation equally, and on Mem-Gallery it is the official F1."
- "MemPro and GEPA select by judge accuracy."
- Binary outcome for question-level analyses: "For EvolveMem and ARC we count an answer as correct when its category 1–4 F1 is nonzero, which is a lenient criterion rather than a check of semantic correctness. For MemPro and GEPA we use the judge's verdict."
- "Fixed-answer rejudging applies a second judge to the same answers."
- "On Mem-Gallery we report the scenario mean and the question-weighted aggregate separately."

## Datasets and splits (Tables 8–9)
**Covers:** Appendix B.4, Tables 8–9

| Dataset | Units | Questions | Development | Held-out |
|---|---|---|---|---|
| LoCoMo | 10 conversations | 1,540 (categories 1–4) | 154 (seeds 2026–2029) | 1,386 |
| LoCoMo, larger split | 10 conversations | 1,540 | 308 (stratified) | 1,232 |
| Mem-Gallery, caption-only | 20 scenarios | 1,711 | 171 (seeds 2026–2029) | 1,540 |
| LongMemEval_S | 500 histories of about 48 sessions | 500 | 100 (seed 2028) | 400 |

- "Development questions are drawn at random within each dataset, and held-out questions are the rest. LoCoMo development and held-out questions are disjoint but share conversation histories, and Mem-Gallery splits share scenarios in the same way. LongMemEval development questions are drawn within each question type, and every question has its own history."
- Note: "EvolveMem, ARC, and Omni-SimpleMem evolve on all questions of one conversation or scenario and are evaluated in sample, with conversation-level transfer in Table 1b. MemPro and GEPA evolve on the development split and are scored on the held-out split. On LongMemEval, every method does so."

| Setting | Recorded scope |
|---|---|
| EvolveMem | 10 conversations, up to 8 rounds; 77 evaluations and 3,981 failed question–version records |
| ARC | 10 conversations, up to 10 rounds, eight configurations; 361 rounds |
| MemPro | Trees of three splits (seeds 2027–2029); 45 diagnoses and 1,234 failed question–version records |
| Same-input evaluation pairs | 4,152 EvolveMem; 6,410 ARC; 462 MemPro |
| GEPA | Four LoCoMo splits and Mem-Gallery seed 2026 |

## Benchmarks: LoCoMo, Mem-Gallery, LongMemEval, query images
**Covers:** Appendix B.4, benchmark paragraphs

- LoCoMo: "ten long two-speaker conversations, each spanning 19 to 32 timestamped sessions" with "1,540 non-adversarial questions in categories 1–4, namely single-hop, multi-hop, temporal, and open-domain questions, together with 446 adversarial abstention questions in category 5."
- "EvolveMem and ARC build one memory per conversation and evolve on all its questions under their mixed F1 score. Our question-level analyses and the splits of MemPro and GEPA instead use categories 1–4, taking each question as the unit of evaluation (Table 8)."
- Mem-Gallery: "twenty scenarios totaling 240 sessions. Its 1,711 questions span nine categories covering factual, temporal, visual, knowledge-update, and adversarial refusal questions, and all nine enter evaluation and the splits of Table 8."
- Caption-only: "images in the dialogue history and in the queries are represented by the captions supplied with the dataset, so that text-based memory pipelines apply directly."
- LongMemEval_S: "each of its 500 questions has its own history of about 48 sessions" — "We draw 100 development questions at random within each question type and hold out the other 400, so that development and held-out questions share no history."
- LongMemEval models and runs: "We use Qwen3-30B-A3B for extraction, answering, and the stage probes, and Qwen3.7-max as the diagnoser or agent. MemPro and GEPA keep the models of Table 7, with Qwen3.7-max as the judge. We run each loop four times from the same root, and GEPA once."
- LongMemEval loop scope: "Every method evolves on the same development questions, and MemPro and GEPA are scored on the held-out split as on the other two benchmarks. EvolveMem and the four ARC configurations build one memory per question and evolve one configuration shared by all of them."
- Mem-Gallery query-image check: "487 of the 1,711 questions carry one" query image; EvolveMem runs twice from the same initial memory, "once with the query image in the answer model's input and once with the caption in its place."
- Both arms: "both answer with Qwen3-VL-Plus, both diagnose and re-extract with Qwen3.7-max, both are scored by qwen-max, and both keep the protocol, the twenty scenarios, rounds 0–7, and the selection rule of the caption-only runs."
- "The remaining 1,224 questions receive identical input in the two arms, so any difference between the arms there comes from the sampling of the two runs."

## Measurement conventions: revision populations
**Covers:** Appendix B.5, Revision populations paragraph

- "Every edit is paired with the parent it actually modifies. All executed revisions enter the analysis of revision in Section 4, whether the loop accepted them or not."
- "The repair and regression volumes of Section 5 likewise count every evaluated revision against its actual parent, whereas only accepted revisions enter its next-step and lineage analyses (Tables 28 and 32)."
- "For the early and late halves of Tables 3, 27, and 29, we split the evaluated revisions of each run in production order and count an odd extra revision as late."
- "A run is one conversation or scenario for EvolveMem and ARC and one split for MemPro and GEPA."
- "Configuration and memory hashes separate steps that leave the system unchanged from actual updates. Under this rule, two ARC closed/r0 steps that change only category overrides count as actual updates."
