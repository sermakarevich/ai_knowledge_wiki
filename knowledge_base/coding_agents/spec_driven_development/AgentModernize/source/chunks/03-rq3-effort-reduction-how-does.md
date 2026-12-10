# _•_ **RQ3** **(Effort** **Reduction):** How does

_•_ **RQ3** **(Effort** **Reduction):** How does the manual effort required for AgentModernize-assisted modernization
compare to single-prompt LLM baselines?

_•_ **RQ4** **(Agent** **Contribution):** What is the individual
contribution of each agent to the overall modernization
quality?

_•_ **RQ5** **(BSG** **Quality):** How accurately does the Behavioral Specification Graph capture the gold-standard
business rules?

_•_ **RQ6 (Model Sensitivity):** How does modernization quality vary across LLM model sizes?

_B._ _Benchmark:_ _LegacyModernize-8_

**All** **eight** **scenarios** **in** **LegacyModernize-8** **are** **synthetic**,
hand-authored to reflect realistic legacy patterns (COBOL/PLSQL procedures with embedded business logic, multi-step
workflows, and implicit rules in exception handlers and default
values) rather than sampled from production codebases. Seven

scenarios are drawn from telecommunications and one from
banking (S8) to test generalization beyond telecom. Each scenario is a legacy artifact bundle plus a gold-standard behavioral
specification curated by a domain expert (AI-assisted drafting,
human-reviewed). Table I summarizes them.

TABLE I
LEGACYMODERNIZE-8 BENCHMARK SCENARIOS

**ID** **Scenario** **Domain** **Complexity** **Rules** **LOC**

S1 Order Validation Orders Medium 12 248
S2 Billing Disputes Billing High 12 195
S3 Service Activation Provisioning High 14 245
S4 Circuit Inventory Inventory High 13 280
S5 Fault Escalation Fault Mgmt High 13 230
S6 Contract Renewal Contracts High 12 210
S7 Account Migration Accounts Very High 15 280
S8 Bank Transactions Banking Very High 15 310

**Scenario** **Design.** Each scenario contains explicitly documented rules and at least three implicit rules inferable only
from code patterns. Complexity reflects the number of conditional branches, external dependencies, and state transitions.
Scenarios S1–S7 cover telecom-domain challenges: multi-step
validation (S1), tier-based conditional logic (S2), capacity
management with exemptions (S3), lifecycle management with
parent-child dependencies (S4), SLA tracking with tiered
escalation (S5), stacking discount calculations (S6), and multiphase migration with rollback semantics (S7). S8 is a COBOL
banking transaction processor with multi-type transactions,
tier-based withdrawal limits, overdraft protection, transfer fees,
fraud detection, and dormant account handling.

**Gold-Standard** **Construction.** For each scenario we produced three artifacts before any pipeline run: the legacy code,
a specification listing every business rule the scenario is
intended to encode, and a reference Python implementation
used later by the fair-evaluation test generator. The rule list
was drafted by the primary annotator with LLM assistance
(GPT-4o enumerated candidate rules from the legacy code),
then manually reviewed, edited, and filtered. Each retained rule
is labeled explicit or implicit. We treat rule authorship
as a single-annotator ground truth (Section VII). To avoid
inflating preservation scores, we excluded tautological rules:
generic input sanitization, rules trivially implied by the target
type system, and pure field-presence assertions unless presence
is itself a business decision. A rule was retained only if a naive
translation could plausibly get it wrong (thresholds, exemptions, state-dependent branches, ordering constraints, crossfield invariants, error-handling policies). Filtering removed 4–9
candidate rules per scenario, roughly one third of the LLMdrafted set.

_C._ _Metrics_

Both metrics are computed against a **gold-standard** **test**
**suite** withheld from the pipeline. _Test_ _cases_ _are_ _not_ _derived_
_from_ _the_ _BSG._ They are synthesized fresh at evaluation time
by GPT-4o-mini from two inputs: the gold-standard scenario

specification (human-authored, AI-assisted drafting, humanreviewed) and the method’s own modernized code. Each
method receives tests generated from its own API surface
(endpoint names, request schemas), ensuring fair comparison:
a method that names its endpoint /process instead of
/validate is not penalized for a naming choice. The same
gold-standard business rules are tested for every method; only
the HTTP-level test harness differs. Assertions are executed
deterministically by pytest, so BER depends on the testgeneration prompt but not on any pipeline artifact.

**M1 — Behavioral Equivalence Rate (BER):** The percentage of gold-standard test cases that pass against the generated
code: _BER_ = _|passing_ _tests|/|total_ _tests|_ .

**M2** **—** **Business** **Rule** **Preservation** **Score** **(BRPS):** The
percentage of gold-standard business rules correctly represented in the modernized output. A rule is preserved
if it appears in the BSG and the modernized code enforces it, as verified by targeted test cases: _BRPS_ =
_|preserved_ _rules|/|total_ _rules|_ .

_D._ _Baselines_

**B1** **—** **Single-Prompt** **LLM** **(SP-LLM):** A single GPT4o-mini prompt that receives the entire legacy artifact bundle
and instructions to produce a modernized implementation. No
intermediate representation, no verification.

**B2** **—** **Chain-of-Thought** **LLM** **(CoT-LLM):** A single
GPT-4o-mini prompt with chain-of-thought instructions: “First
analyze the business logic, then design the modern API, then
implement it.” Still a single model call, but with structured
reasoning.

**B3** **—** **AgentModernize** **(No** **Feedback):** The full AgentModernize pipeline with the feedback loop disabled, measuring the contribution of iterative refinement.

_E._ _Implementation_ _Details_

All agents use GPT-4o-mini (OpenAI) as the default LLM
backend, with GPT-4o used for the model comparison study
and GPT-5.3-codex for the frontier model study (Section V-G).
The pipeline is orchestrated using LangGraph (Python) for
stateful execution. Test cases are executed using pytest. Legacy
artifacts are written in COBOL/PL-SQL; modernized output
targets Python (FastAPI). Temperature is set to 0.2 for extraction/specification agents and 0.0 for code generation. The
feedback loop runs for a maximum of 3 iterations. The model
override is implemented at the pipeline level, allowing any
OpenAI-compatible model to be substituted without architectural changes.

V. RESULTS

_A._ _RQ1:_ _Behavioral_ _Equivalence_

Table III compares behavioral equivalence rates across all
scenarios and methods.

No single method dominates all scenarios. AgentModernize
with feedback (AM) achieves the highest BER on S4 (25.0%),
S6 (53.3%), and S7 (43.6%), where iterative correction fixes
localized errors. AM without feedback (AM-NoFB) leads on

TABLE II
REPRODUCIBILITY DETAILS

**Item** **Details**

Repository _[anonymized_ _for_ _double-blind_ _review]_
Python 3.11
Core libraries LangGraph, pytest, OpenAI SDK
Models GPT-4o-mini, GPT-4o, GPT-5.3-codex
Temperature 0.2 (extraction), 0.0 (generation/eval)
Trials 3 per scenario per method
Random seed N/A (temperature 0.0 for generation)
Run command python run_fair_eval_existing.py
--model all --trials 3
Output fair_eval_summary.json, per-scenario folders
Total API cost _<_ $15 for full evaluation suite

TABLE III
BEHAVIORAL EQUIVALENCE RATE (%) — FAIR EVALUATION
(GPT-4O-MINI). CELLS REPORT THE MEAN OF 3 TRIALS. NON-ZERO _σ_
VALUES: AM ON S2 (10.5), S6 (5.8), S7 (4.4); AM-NOFB ON S2 (10.5),

S5 (48.1), S8 (3.8); COT ON S2 (5.2), S6 (17.3); SP-LLM ON S8 (3.8).

ALL OTHER CELLS _σ_ = 0 _._ 0.

**Scenario** **SP-LLM** **CoT-LLM** **AM** **(No** **FB)** **AM**

S1 50.0 0.0 **58.3** 50.0
S2 0.0 6.1 **75.8** 12.1
S3 0.0 0.0 0.0 0.0
S4 0.0 0.0 0.0 **25.0**
S5 0.0 0.0 **27.8** 0.0
S6 0.0 30.0 0.0 **53.3**
S7 0.0 0.0 0.0 **43.6**
S8 **48.9** 0.0 28.9 0.0

**Avg** 12.4 4.5 **23.9** 23.0

S1 (58.3%), S2 (75.8%), S5 (27.8%), and S8 (28.9%). SPLLM achieves 48.9% on S8, the highest single-cell BER
for any baseline, demonstrating that a well-shaped single
prompt can sometimes outperform the full pipeline on specific
scenarios. CoT-LLM scores 30.0% on S6.

The feedback loop is not universally beneficial: on S2,
feedback degrades BER from 75.8% (no feedback) to 12.1%,
and on S8 from 28.9% to 0.0%. In these cases the Validator’s
corrections introduced regressions. On S4, S6, and S7 the
pattern reverses: feedback raises BER from 0.0% to 25.0%,
53.3%, and 43.6% respectively. Section VI-B analyzes when
feedback helps versus hurts. S3 remains at 0.0% across all
methods, indicating a structural complexity that no configuration handles.

_B._ _RQ2:_ _Business_ _Rule_ _Preservation_

Table IV lists each scenario’s gold-standard rule composition (total, explicit, implicit) alongside its preservation score.

AgentModernize with feedback preserves rules in S1, S2,
S4, S6, and S7, achieving the highest BRPS on S4, S6, and
S7. SP-LLM preserves 48.9% of rules on S8 (banking), the
highest single-scenario preservation for any baseline. CoTLLM preserves 30.0% on S6 (pricing). The feedback loop adds
value on scenarios where the initial code has correctable point
errors (S4, S6, S7) but can regress preservation on S2 and S8.
Table IV shows the explicit/implicit composition per scenario.

TABLE IV
RULE COMPOSITION AND PRESERVATION   - FAIR EVALUATION.
EXPLICIT/IMPLICIT COLUMNS COUNT RULES IN THE GOLD STANDARD;
BRPS IS THE FRACTION OF GOLD-STANDARD RULES PRESERVED. EACH

GOLD-STANDARD RULE IS EXERCISED BY EXACTLY ONE TEST, SO
NUMERICALLY BRPS EQUALS BER ON A PER-SCENARIO BASIS; THE TWO

TABLES DIFFER IN WHAT THEY MEASURE (TEST-LEVEL VS. RULE-LEVEL

VIEW OF THE SAME EVALUATION).

**ID** **Rules** **Expl.** **Impl.** **SP** **CoT** **AM**

S1 12 7 5 50.0 0.0 50.0
S2 12 8 4 0.0 6.1 12.1
S3 14 8 6 0.0 0.0 0.0
S4 13 9 4 0.0 0.0 **25.0**
S5 13 8 5 0.0 0.0 0.0
S6 12 7 5 0.0 **30.0** **53.3**
S7 15 9 6 0.0 0.0 **43.6**
S8 15 8 7 **48.9** 0.0 0.0

Across the benchmark, 64 of 106 gold-standard rules (60%)
are explicit and 42 (40%) are implicit. Because each rule
maps to exactly one test, the per-scenario BRPS breakdown by
category follows directly from which tests pass: for example,
in S6 where AM preserves 53.3% (5–6 of 10 rules preserved
across trials), the passing set includes both explicit pricing-tier
thresholds and implicit discount-stacking constraints.

_C._ _RQ3:_ _Residual_ _Behavioral_ _Failures_

A framework that preserves more behavior automatically
should leave fewer behavioral failures for engineers to address.
Table V reports failing test counts as a proxy for residual work.

TABLE V
RESIDUAL BEHAVIORAL FAILURES — FAIR EVALUATION

**ID** **Tests** **SP-LLM** **CoT-LLM** **AM** **(No** **FB)** **AM**

S1 12 **6/12** 12/12 **5/12** **6/12**
S2 11 11/11 10/11 **3/11** 10/11
S3 10 10/10 10/10 10/10 10/10
S4 12 12/12 12/12 12/12 **9/12**
S5 12 12/12 12/12 **9/12** 12/12
S6 10 10/10 **7/10** 10/10 **5/10**
S7 13 13/13 13/13 13/13 **7/13**
S8 15 **8/15** 15/15 **11/15** 15/15

The residual failure pattern mirrors Table III. AM with
feedback produces the fewest failures on S4, S6, and S7
(the scenarios where iterative correction works). AM without
feedback achieves the best results on S1, S2, S5, and S8. SPLLM reduces failures significantly on S1 (6/12) and S8 (8/15).
Only S3 shows universal failure across all methods; the multistep validation wiring required exceeds what any configuration
produces correctly.

_D._ _RQ4:_ _Ablation_ _Study_

We compare four configurations to isolate the contribution
of each component. Table VI reports summary results.

The ablation under fair evaluation reveals several findings:
**The** **multi-agent** **decomposition** **helps.** AM without feedback (23.8%) outperforms both SP-LLM (12.4%) and CoTLLM (4.5%) on average, with non-zero BER on 4/8 scenarios

TABLE VI
ABLATION STUDY — BER (%) BY CONFIGURATION (FAIR EVALUATION)

**Config** **SP-LLM** **CoT** **AM** **(No** **FB)** **Full** **AM**

Avg BER 12.4 4.5 **23.8** 23.0
Non-zero scenarios 2/8 2/8 **4/8** **5/8**
