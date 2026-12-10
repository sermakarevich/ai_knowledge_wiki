# (NoFB) and 5/8 (AM) vs. 2/8.

(NoFB) and 5/8 (AM) vs. 2/8. The extraction-BSG-generation
pipeline produces better initial code than single-prompt approaches even before feedback.

**Feedback** **helps** **selectively.** Adding feedback raises BER
on S4 (0 to 25%), S6 (0 to 53.3%), and S7 (0 to 43.6%), where
iteration 1 code had the correct endpoint shape but localized
errors (a wrong constant, a missing branch). On S2 (75.8 to
12.1%) and S8 (28.9 to 0%), feedback degrades performance:
the Validator’s corrections introduced cascading regressions.
This motivates regression-aware patching that reverts to the
best iteration rather than always applying the latest patch.

**Baselines are not uniformly zero.** SP-LLM achieves 48.9%
on S8 (banking), where the scenario’s self-contained transaction types align well with single-prompt generation. CoT-LLM
achieves 30.0% on S6 (pricing). The gold-standard tests are
not too strict; they are scenario-specific, generated from each
method’s own API surface, and test for specific business rules
that any correct implementation must satisfy.

_E._ _RQ5:_ _BSG_ _Quality_

Table VII evaluates the Behavioral Specification Graph as
an intermediate representation by measuring how many goldstandard business rules are captured (recall) and what fraction
of extracted rules correspond to real rules (precision).

**Matching Protocol.** Extracted BSG rules and gold-standard
rules use different phrasings, so matching was manual. For
each scenario the primary annotator compared the extracted
rule list against the gold-standard list side by side. A rule
was a true positive if it referred to the same behavioral
decision (same trigger, same effect) as a gold-standard rule
regardless of wording. Gold-standard rules with no match
were misses; extras with no match were classified as _plausible_
(a real business decision the annotator did not include) or
_hallucinated_ (unsupported by the legacy source). A second
annotator spot-checked S1, S5, and S8 with full agreement on
true-positive judgments; inter-rater kappa is not reported due
to the small spot-check sample. Single-annotator matching is
a threat to validity (Section VII).

The BSG achieves 92.3% mean recall and 90.2% precision
across the benchmark: the extraction pipeline captures most
gold-standard business rules even though downstream code
generation fails to preserve many in executable form. The gap
between BSG recall (92.3%) and end-to-end BER (23.0% for
AM with feedback) locates the bottleneck in code generation
and structural alignment, not extraction. S8 (banking) achieves
100% recall with 93.8% precision (one plausible extra rule),
so extraction quality is not restricted to the telecom scenarios
used during development.

TABLE VII
BSG RULE EXTRACTION QUALITY  - PRECISION AND RECALL (%)

**ID** **Gold** **Rules** **BSG** **Rules** **Precision** **Recall** **Missed**

S1 12 25 48.0 **100.0** 0
S2 12 10 **100.0** 83.3 2
S3 14 13 **100.0** 92.9 1
S4 13 12 **100.0** 92.3 1
S5 13 10 **100.0** 76.9 3
S6 12 15 80.0 **100.0** 0
S7 15 14 **100.0** 93.3 1
S8 15 16 93.8 **100.0** 0

**Avg** 13.3 14.4 **90.2** **92.3** 1.0

S1 and S6 have 100% recall but lower precision (48%
and 80%): the Legacy Analyzer extracted additional plausible
business rules the human annotator did not include. S5 has the
lowest recall (76.9%), missing 3 rules related to SLA tracking
thresholds buried in nested conditional logic.

The BRI-to-BSG transfer is lossless: every rule extracted
by Agent 1 is represented in Agent 2’s BSG output. For
practitioners: if the BSG looks right after Agent 2, the problem
is downstream in code generation, not upstream in extraction.

_F._ _Qualitative_ _Analysis_

**Implicit** **Rule** **Preservation** **(S1).** The Legacy Analyzer
correctly identified a suspended-account exemption (BR-004)
implicit in COBOL control flow; the BSG encoded it and the
Transformer preserved it. S1 scores 50.0% for both AM and
SP-LLM.

**Held-Out** **Scenario** **(S8).** SP-LLM achieves 48.9% on
this banking scenario (authored post-freeze), outperforming
AM (0.0%). S8’s self-contained transaction types suit singleprompt generation; feedback corrections to one type destabilize another. A single scenario is not a generalization claim.

**Failure** **(S3).** All methods score 0.0%: generated code
implements individual validators but fails to wire multi-step
orchestration.

**Feedback** **Success** **(S6).** AM with feedback: 53.3%; without: 0.0%. Three iterations fixed localized pricing-tier errors.

**Feedback Regression (S2).** AM-NoFB: 75.8% (9/11 rules).
With feedback: 12.1% - fixing 2 rules broke 7 others.

_G._ _RQ6:_ _Model_ _Comparison_

To evaluate how model capability affects modernization
quality, we ran the full AgentModernize pipeline with GPT4o and GPT-5.3-codex (a code-specialized frontier model) on
all eight scenarios under the same per-method fair evaluation
protocol. Table VIII shows the results.

**The** **pipeline** **architecture** **is** **model-agnostic**, but whether
the pipeline actually helps depends on the model. Mini benefits: AM (23.0%) beats SP-LLM (12.4%). GPT-4o does not:
SP-LLM (19.6%) beats AM (15.3%). Codex is worse still:
SP-LLM 16.0%, AM only 7.8% (non-zero on 2/8 scenarios).
Weaker models need the structure; stronger models produce
good enough initial code that feedback-loop corrections introduce regressions.

TABLE VIII
MODEL COMPARISON — AGENTMODERNIZE BER (%) FAIR

EVALUATION

**Scenario** **GPT-4o-mini** **GPT-4o** **GPT-5.3-codex**

S1 **50.0** 0.0 33.3
S2 12.1 18.2 0.0
S3 0.0 **40.0** 0.0
S4 **25.0** 0.0 0.0
S5 0.0 0.0 0.0
S6 **53.3** 0.0 0.0
S7 43.6 30.8 0.0
S8 0.0 33.3 28.9

**Avg** **23.0** 15.3 7.8
Non-zero 4/8 4/8 2/8

Codex SP-LLM scores 100% on S5, the only perfect BER;
codex AM scores 0% on the same scenario. No model dominates.

_H._ _RQ6b:_ _Frontier_ _Model_ _Study_

For both GPT-4o and codex, SP-LLM alone outperforms
AM (19.6% vs. 15.3% and 16.0% vs. 7.8%). Stronger models
make the pipeline unnecessary for BER alone. But no single
configuration wins everywhere, and SP-LLM produces no
intermediate artifacts. In regulated domains, the audit trail
(rule inventory, BSG, equivalence report) matters regardless
of BER. Cost: mini $5, GPT-4o $12, codex $18.

VI. DISCUSSION

_A._ _BSGs_ _as_ _a_ _Trust_ _Boundary_

The BSG creates a trust boundary: upstream is extraction
(noisy, confidence-scored); downstream is generation under
contract (verifiable). The 67–69-point gap between BSG recall
(92.3%) and end-to-end BER (23.0%) confirms that Agent 3
(code generation), not extraction, is the bottleneck.

_B._ _Why_ _the_ _Feedback_ _Loop_ _Is_ _Decisive_

AM with feedback (23.0%) and without (23.8%) achieve
similar averages on different scenario subsets. Feedback helps
on S4, S6, S7 (localized errors: wrong constants, missing
branches) but degrades S2 ( _−_ 63.7pp) and S8 ( _−_ 28.9pp)
through cascading regressions. This motivates regressionaware feedback that retains the best iteration. S3 remains 0.0%
everywhere, confirming structural mismatches resist pointerror patching.

_C._ _The_ _Implicit_ _Rule_ _Problem_

We use _implicit_ _rule_ for behavioral requirements inferable
from code patterns (default values, error handlers doubling as
constraints, cross-module dependencies) rather than stated in
source. This is distinct from _data constraints_ (type restrictions,
value ranges), which the BSG captures as node annotations.
We separate these categories because the gap between explicit
and implicit preservation rates reveals where LLM-based extraction struggles.

_D._ _Statistical_ _Power_

With _N_ = 8 scenarios and 3 trials we cannot make
strong statistical claims. Of 32 scenario-method cells, 20 yield
_σ_ = 0 _._ 0; the largest _σ_ is 48.1 (AM-NoFB on S5). A larger
benchmark would strengthen confidence.

_E._ _Comparison_ _Scope_

We compare against LLM baselines, not commercial tools
(IBM Rational, Micro Focus) or agentic coding systems.
Commercial tools do not publish BER metrics; agentic systems
target different problems (e.g., resolving GitHub issues). A
missing baseline is “LLM + feedback without BSG”: our
ablation shows BSG-based decomposition produces better
initial code, but does not prove BSG is required in addition to
feedback.

_F._ _Limitations_

We evaluated on 100–310 line scenarios; real legacy systems
are orders of magnitude larger and would require hierarchical
BSGs and incremental validation. The pipeline’s benefit is
inversely correlated with model capability: AM outperforms
SP-LLM only with GPT-4o-mini (23.0% vs. 12.4%); with
GPT-4o and codex, SP-LLM wins because stronger models
produce initial code good enough that feedback introduces
regressions.

VII. THREATS TO VALIDITY

**Internal** **validity.** All eight scenarios are synthetic and authored by a single annotator. They reflect realistic complexity
but lack the messiness of production code.

**External** **validity.** Seven telecom and one banking scenario
in COBOL/PL-SQL. Healthcare, government, and other domains remain untested.

**Construct** **validity.** Test-based verification covers tested
paths only; untested edge cases may harbor regressions.

**Reliability.** We use temperature 0.0 for generation and 3
trials. Of 32 cells, 20 yield _σ_ = 0 _._ 0; the largest is 48.1 (AMNoFB on S5). Five cells report 0% BER due to non-executable
code (prose output or Pydantic v1/v2 incompatibility). GPT5.3-codex has restricted availability; results may not transfer
to other model families.

**Selection** **bias.** The primary annotator designed scenarios
and gold-standard rules. S8 (banking, authored after pipeline
freeze) acts as a held-out probe but does not eliminate authoring bias; an independent benchmark would strengthen validity.

**LLM-as-evaluator.** Gold-standard tests are synthesized by
GPT-4o-mini from each method’s own code and the specification, then executed deterministically by pytest. BER depends
on the test-generation prompt but not on any pipeline artifact.

**Artifact** **availability.** Framework implementation, benchmark scenarios, BSG schemas, evaluation scripts, and prompts
are available at _[anonymized_ _for_ _double-blind_ _review]_ . AI
tools (GPT-4o) were used only for grammar editing during
manuscript preparation; all research content was produced by
the authors.

VIII. CONCLUSION

We started by treating legacy modernization as a translation
problem, and it did not work. AgentModernize reframes it as
behavioral preservation, decomposing the task into extraction,
specification, code generation, and validation, linked by Behavioral Specification Graphs.

With GPT-4o-mini, BSG-guided generation (23.9%) nearly
doubles the best baseline (SP-LLM, 12.4%). With stronger
models, SP-LLM wins—the pipeline’s benefit is inversely
correlated with model capability. The BSG captures 92.3% of
gold-standard rules at 90.2% precision; code generation, not
extraction, is the bottleneck. Even when SP-LLM beats the
pipeline on BER, only the pipeline produces inspectable artifacts that regulated industries require. Future work: regressionaware feedback, per-scenario model selection, and human trust
studies of BSG-inspectable modernization.

REFERENCES

[1] S. Comella-Dorda, K. Wallnau, R. Seacord, and J. Robert, “A survey

of legacy system modernization approaches,” Software Engineering
Institute, Carnegie Mellon University, Tech. Rep. CMU/SEI-2000-TN003, 2000.

[2] H. P. Breivold, I. Crnkovic, and M. Larsson, “A systematic
review of software architecture evolution research,” _Information_
_and_ _Software_ _Technology_, vol. 54, no. 1, pp. 16–40, 2012.
doi:10.1016/j.infsof.2011.08.002

[3] R. Kazman, S. G. Woods, and S. J. Carri`ere, “Requirements for

integrating software architecture and reengineering models: CORUM II,”
in _Proc._ _Working_ _Conference_ _on_ _Reverse_ _Engineering_ _(WCRE)_, 1998.
doi:10.1109/WCRE.1998.723185
