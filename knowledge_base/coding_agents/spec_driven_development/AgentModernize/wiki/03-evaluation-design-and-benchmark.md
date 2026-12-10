[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Evaluation Design and Benchmark
**In one sentence:** The chunk defines RQ3–RQ6 alongside the synthetic 8-scenario LegacyModernize-8 benchmark, fair-evaluation BER/BRPS metrics, three baselines, and implementation details, then reports RQ1/RQ2 behavioral results, RQ3 residual failures, and a partial RQ4 ablation.
## Key points
- LegacyModernize-8 contains 8 synthetic hand-authored scenarios (S1–S7 telecom, S8 banking) with 12–15 gold-standard rules and 195–310 LOC each, covering validation, billing, provisioning, inventory, fault, contracts, migration, and banking transactions.
- Each scenario's gold standard (legacy code + rule list + reference Python implementation) was drafted with GPT-4o assistance then human-reviewed, with tautological rules excluded and 4–9 candidate rules per scenario removed (roughly one-third of the LLM-drafted set).
- Behavioral Equivalence Rate (BER) is passing/total gold-standard tests and Business Rule Preservation Score (BRPS) is preserved/total gold-standard rules, both evaluated by fair-evaluation tests synthesized fresh by GPT-4o-mini from the gold specification plus each method's own API surface and executed deterministically by pytest.
- Baselines are B1 Single-Prompt LLM (one GPT-4o-mini call, no intermediate representation or verification), B2 Chain-of-Thought LLM (single call with analyze-design-implement reasoning), and B3 AgentModernize with feedback disabled.
- The default backend is GPT-4o-mini (GPT-4o for model comparison, GPT-5.3-codex for frontier study), orchestrated with LangGraph in Python, temperature 0.2 for extraction/specification and 0.0 for generation, with at most 3 feedback iterations and total evaluation cost < $15.
- RQ1 average BER is 12.4% SP-LLM, 4.5% CoT-LLM, 23.9%/23.8% AM-NoFB, and 23.0% full AM; feedback raises S4/S6/S7 from 0.0% to 25.0%/53.3%/43.6% but degrades S2 from 75.8% to 12.1% and S8 from 28.9% to 0.0%, while S3 is 0.0% for all methods.
- Across 106 gold-standard rules, 64 (60%) are explicit and 42 (40%) are implicit with exactly one test per rule, and RQ3 residual failures mirror BER: full AM is best on S4 (9/12), S6 (5/10), S7 (7/13), while AM-NoFB is best on S1, S2, S5, and S8.
- The partial ablation finds multi-agent decomposition helps: AM without feedback averages 23.8% BER with non-zero BER on 4/8 scenarios versus 2/8 scenarios each for SP-LLM and CoT-LLM.
---
## Research questions
**Covers:** RQ3–RQ6 definitions; Sections _B._–_E._ and V.A–V.D (Tables I–VI)

The chunk labels this page's opening question as:

> **RQ3** **(Effort** **Reduction):** How does the manual effort required for AgentModernize-assisted modernization compare to single-prompt LLM baselines?

It also lists:

- _•_ **RQ4** **(Agent** **Contribution):** What is the individual contribution of each agent to the overall modernization quality?
- _•_ **RQ5** **(BSG** **Quality):** How accurately does the Behavioral Specification Graph capture the gold-standard business rules?
- _•_ **RQ6 (Model Sensitivity):** How does modernization quality vary across LLM model sizes?

Note: the results section later in the same chunk reuses RQ3/RQ4 labels with different meanings (_C._ _RQ3:_ _Residual_ _Behavioral_ _Failures_ and _D._ _RQ4:_ _Ablation_ _Study_).

## Benchmark: LegacyModernize-8
**All** **eight** **scenarios** **in** **LegacyModernize-8** **are** **synthetic**, hand-authored to reflect realistic legacy patterns:

> COBOL/PLSQL procedures with embedded business logic, multi-step workflows, and implicit rules in exception handlers and default values

rather than sampled from production codebases. Seven scenarios are telecommunications and one is banking (S8) to test generalization beyond telecom. Each scenario is a legacy artifact bundle plus a gold-standard behavioral specification curated by a domain expert (AI-assisted drafting, human-reviewed).

TABLE I — LEGACYMODERNIZE-8 BENCHMARK SCENARIOS

| ID | Scenario | Domain | Complexity | Rules | LOC |
|----|---|---|---|---|---|
| S1 | Order Validation | Orders | Medium | 12 | 248 |
| S2 | Billing Disputes | Billing | High | 12 | 195 |
| S3 | Service Activation | Provisioning | High | 14 | 245 |
| S4 | Circuit Inventory | Inventory | High | 13 | 280 |
| S5 | Fault Escalation | Fault Mgmt | High | 13 | 230 |
| S6 | Contract Renewal | Contracts | High | 12 | 210 |
| S7 | Account Migration | Accounts | Very High | 15 | 280 |
| S8 | Bank Transactions | Banking | Very High | 15 | 310 |

## Scenario design
Each scenario contains explicitly documented rules and at least three implicit rules inferable only from code patterns. Complexity reflects the number of conditional branches, external dependencies, and state transitions. Coverage:

- S1 multi-step validation, S2 tier-based conditional logic, S3 capacity management with exemptions, S4 lifecycle management with parent-child dependencies, S5 SLA tracking with tiered escalation, S6 stacking discount calculations, S7 multiphase migration with rollback semantics.
- S8 is a COBOL banking transaction processor with multi-type transactions, tier-based withdrawal limits, overdraft protection, transfer fees, fraud detection, and dormant account handling.

## Gold-standard construction
For each scenario three artifacts were produced before any pipeline run: the legacy code, a specification listing every business rule the scenario is intended to encode, and a reference Python implementation used later by the fair-evaluation test generator. The rule list was drafted by the primary annotator with LLM assistance (GPT-4o enumerated candidate rules from the legacy code), then manually reviewed, edited, and filtered. Each retained rule is labeled explicit or implicit. The chunk states:

> We treat rule authorship as a single-annotator ground truth

To avoid inflating preservation scores, tautological rules were excluded: generic input sanitization, rules trivially implied by the target type system, and pure field-presence assertions unless presence is itself a business decision. A rule was retained only if a naive translation could plausibly get it wrong (thresholds, exemptions, state-dependent branches, ordering constraints, cross-field invariants, error-handling policies). Filtering removed 4–9 candidate rules per scenario, roughly one third of the LLM-drafted set.

## Metrics
Both metrics are computed against a **gold-standard** **test** **suite** withheld from the pipeline. The chunk emphasizes:

> _Test_ _cases_ _are_ _not_ _derived_ _from_ _the_ _BSG._

They are synthesized fresh at evaluation time by GPT-4o-mini from two inputs: the gold-standard scenario specification (human-authored, AI-assisted drafting, human-reviewed) and the method's own modernized code. Each method receives tests generated from its own API surface (endpoint names, request schemas), ensuring fair comparison: a method naming its endpoint /process instead of /validate is not penalized. The same gold-standard business rules are tested for every method; only the HTTP-level harness differs. Assertions are executed deterministically by pytest, so BER depends on the test-generation prompt but not on any pipeline artifact.

- **M1 — Behavioral Equivalence Rate (BER):** percentage of gold-standard test cases passing against generated code: _BER_ = _|passing_ _tests|/|total_ _tests|_ .
- **M2 — Business Rule Preservation Score (BRPS):** percentage of gold-standard business rules correctly represented in modernized output. A rule is preserved if it appears in the BSG and the modernized code enforces it, as verified by targeted test cases: _BRPS_ = _|preserved_ _rules|/|total_ _rules|_ .

## Baselines
- **B1 — Single-Prompt LLM (SP-LLM):** A single GPT-4o-mini prompt that receives the entire legacy artifact bundle and instructions to produce a modernized implementation. No intermediate representation, no verification.
- **B2 — Chain-of-Thought LLM (CoT-LLM):** A single GPT-4o-mini prompt with chain-of-thought instructions: "First analyze the business logic, then design the modern API, then implement it." Still a single model call, but with structured reasoning.
- **B3 — AgentModernize (No Feedback):** The full AgentModernize pipeline with the feedback loop disabled, measuring the contribution of iterative refinement.

## Implementation details
All agents use GPT-4o-mini (OpenAI) as the default LLM backend, with GPT-4o used for the model comparison study and GPT-5.3-codex for the frontier model study. The pipeline is orchestrated using LangGraph (Python) for stateful execution. Test cases are executed using pytest. Legacy artifacts are written in COBOL/PL-SQL; modernized output targets Python (FastAPI). Temperature is 0.2 for extraction/specification agents and 0.0 for code generation. The feedback loop runs for a maximum of 3 iterations. The model override is implemented at the pipeline level, allowing any OpenAI-compatible model to be substituted without architectural changes.

Reproducibility details (TABLE II):

| Item | Details |
|---|---|
| Repository | _[anonymized_ _for_ _double-blind_ _review]_ |
| Python | 3.11 |
| Core libraries | LangGraph, pytest, OpenAI SDK |
| Models | GPT-4o-mini, GPT-4o, GPT-5.3-codex |
| Temperature | 0.2 (extraction), 0.0 (generation/eval) |
| Trials | 3 per scenario per method |
| Random seed | N/A (temperature 0.0 for generation) |
| Run command | python run_fair_eval_existing.py --model all --trials 3 |
| Output | fair_eval_summary.json, per-scenario folders |
| Total API cost | _<_ $15 for full evaluation suite |

## RQ1: Behavioral equivalence
Table III compares behavioral equivalence rates across all scenarios and methods. Cells report the mean of 3 trials. Non-zero standard deviations: AM on S2 (10.5), S6 (5.8), S7 (4.4); AM-NoFB on S2 (10.5), S5 (48.1), S8 (3.8); CoT on S2 (5.2), S6 (17.3); SP-LLM on S8 (3.8). All other cells _σ_ = 0.0.

TABLE III — BEHAVIORAL EQUIVALENCE RATE (%) — FAIR EVALUATION (GPT-4O-MINI)

| Scenario | SP-LLM | CoT-LLM | AM (No FB) | AM |
|---|---|---|---|---|
| S1 | 50.0 | 0.0 | **58.3** | 50.0 |
| S2 | 0.0 | 6.1 | **75.8** | 12.1 |
| S3 | 0.0 | 0.0 | 0.0 | 0.0 |
| S4 | 0.0 | 0.0 | 0.0 | **25.0** |
| S5 | 0.0 | 0.0 | **27.8** | 0.0 |
| S6 | 0.0 | 30.0 | 0.0 | **53.3** |
| S7 | 0.0 | 0.0 | 0.0 | **43.6** |
| S8 | **48.9** | 0.0 | 28.9 | 0.0 |
| Avg | 12.4 | 4.5 | **23.9** | 23.0 |

No single method dominates all scenarios. AgentModernize with feedback (AM) achieves the highest BER on S4 (25.0%), S6 (53.3%), and S7 (43.6%), where iterative correction fixes localized errors. AM without feedback (AM-NoFB) leads on S1 (58.3%), S2 (75.8%), S5 (27.8%), and S8 (28.9%). SP-LLM achieves 48.9% on S8, the highest single-cell BER for any baseline. CoT-LLM scores 30.0% on S6.

Feedback is not universally beneficial: on S2 it degrades BER from 75.8% (no feedback) to 12.1%, and on S8 from 28.9% to 0.0%, where the Validator's corrections introduced regressions. On S4, S6, and S7 feedback raises BER from 0.0% to 25.0%, 53.3%, and 43.6% respectively. S3 remains at 0.0% across all methods.

## RQ2: Business rule preservation
Table IV lists each scenario's gold-standard rule composition (total, explicit, implicit) alongside preservation score.

TABLE IV — RULE COMPOSITION AND PRESERVATION — FAIR EVALUATION. Each gold-standard rule is exercised by exactly one test, so numerically BRPS equals BER on a per-scenario basis; the two tables differ in what they measure (test-level vs. rule-level view of the same evaluation).

| ID | Rules | Expl. | Impl. | SP | CoT | AM |
|---|---|---|---|---|---|---|
| S1 | 12 | 7 | 5 | 50.0 | 0.0 | 50.0 |
| S2 | 12 | 8 | 4 | 0.0 | 6.1 | 12.1 |
| S3 | 14 | 8 | 6 | 0.0 | 0.0 | 0.0 |
| S4 | 13 | 9 | 4 | 0.0 | 0.0 | **25.0** |
| S5 | 13 | 8 | 5 | 0.0 | 0.0 | 0.0 |
| S6 | 12 | 7 | 5 | 0.0 | **30.0** | **53.3** |
| S7 | 15 | 9 | 6 | 0.0 | 0.0 | **43.6** |
| S8 | 15 | 8 | 7 | **48.9** | 0.0 | 0.0 |

AgentModernize with feedback preserves rules in S1, S2, S4, S6, and S7, achieving the highest BRPS on S4, S6, and S7. SP-LLM preserves 48.9% of rules on S8 (banking). CoT-LLM preserves 30.0% on S6 (pricing). The feedback loop adds value where initial code has correctable point errors (S4, S6, S7) but can regress preservation on S2 and S8. Across the benchmark, 64 of 106 gold-standard rules (60%) are explicit and 42 (40%) are implicit. In S6 where AM preserves 53.3%, the passing set includes both explicit pricing-tier thresholds and implicit discount-stacking constraints.

## RQ3: Residual behavioral failures
The chunk states the rationale as:

> A framework that preserves more behavior automatically should leave fewer behavioral failures for engineers to address.

Table V reports failing test counts as a proxy for residual work.

TABLE V — RESIDUAL BEHAVIORAL FAILURES — FAIR EVALUATION

| ID | Tests | SP-LLM | CoT-LLM | AM (No FB) | AM |
|---|---|---|---|---|---|
| S1 | 12 | **6/12** | 12/12 | **5/12** | **6/12** |
| S2 | 11 | 11/11 | 10/11 | **3/11** | 10/11 |
| S3 | 10 | 10/10 | 10/10 | 10/10 | 10/10 |
| S4 | 12 | 12/12 | 12/12 | 12/12 | **9/12** |
| S5 | 12 | 12/12 | 12/12 | **9/12** | 12/12 |
| S6 | 10 | 10/10 | **7/10** | 10/10 | **5/10** |
| S7 | 13 | 13/13 | 13/13 | 13/13 | **7/13** |
| S8 | 15 | **8/15** | 15/15 | **11/15** | 15/15 |

The residual failure pattern mirrors Table III. AM with feedback produces the fewest failures on S4, S6, and S7. AM without feedback achieves the best results on S1, S2, S5, and S8. SP-LLM reduces failures significantly on S1 (6/12) and S8 (8/15). Only S3 shows universal failure across all methods; the multistep validation wiring required exceeds what any configuration produces correctly.

## RQ4: Ablation study (partial)
Four configurations are compared to isolate each component's contribution. The chunk's visible ablation finding is:

> **The** **multi-agent** **decomposition** **helps.** AM without feedback (23.8%) outperforms both SP-LLM (12.4%) and CoT-LLM (4.5%) on average, with non-zero BER on 4/8 scenarios

TABLE VI (partial as present in chunk) — ABLATION STUDY — BER (%) BY CONFIGURATION (FAIR EVALUATION)

| Config | SP-LLM | CoT | AM (No FB) | Full AM |
|---|---|---|---|---|
| Avg BER | 12.4 | 4.5 | **23.8** | 23.0 |
| Non-zero scenarios | 2/8 | 2/8 | **4/8** | **5/8** |

The chunk ends mid-table at this point; further ablation rows are not present in the provided source.
