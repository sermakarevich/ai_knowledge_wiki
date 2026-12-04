[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Conclusion. Aggregated Counts Can Hide Variance
**In one sentence:** Mitigation-aware CoT (MA-CoT) gives the most reliable security improvements across models, languages, and datasets, but aggregate drops hide variance that requires severity, CWE, and rule-level analysis to interpret.
## Key points
- Study evaluated mitigation-aware prompting across three LLMs, three languages (C, Java, Python), and four prompting strategies on a 200-task primary dataset with external validation on LLMSecEval.
- Primary dataset high-severity findings (Blocker + Critical) decreased from 90 to 39 (56.7%) across all models and languages.
- On LLMSecEval, high-severity findings dropped from 45 to 2 (95.6%) and total findings from 73 to 4 (94.5%).
- MA-CoT consistently outperforms baselines (RQ1), improvements hold across languages and models (RQ2), and residual risk concentrates in narrower hardening-oriented CWE patterns (RQ3).
- Language-core issues demand safer constructs and bounded memory handling, whereas stack-driven issues require secure-by-default libraries, OS-atomic file patterns, and toolchain-safe primitives.
- In C the net high-severity burden decreases (52 to 31) even though Blocker increases due to strict secure-erasure enforcement dominated by c:S5798 flagging non-guaranteed wiping with memset.
- Model-level responsiveness varies (claude-4.5 benefits strongly, while gpt-5 is more stable on the primary dataset), so model selection and prompting policy should be evaluated jointly.
---
## Aggregated counts hide variance
Aggregated counts can hide variance across tasks and mask category shifts. To improve interpretability, the authors reported totals alongside severity and CWE distributions and used expert reviews to validate the findings and explain rule-level effects rather than using aggregate metrics alone.

**Covers:** Section VIII Conclusion and Future Work — why aggregated counts hide variance
## Study scope and headline reductions
This study evaluates mitigation-aware prompting for secure code generation across three LLMs, three languages (C, Java, Python), and four prompting strategies on a 200-task primary dataset, with external validation on LLMSecEval.

> "The key finding is that mitigation-aware prompting (MA-CoT) yields the most reliable security improvements and generalizes under dataset shift."

| Dataset | Metric | Before | After | Reduction |
|---|---|---:|---:|---|
| Primary (all models and languages) | High-severity findings (Blocker + Critical) | 90 | 39 | 56.7% |
| LLMSecEval | High-severity findings | 45 | 2 | 95.6% |
| LLMSecEval | Total findings | 73 | 4 | 94.5% |

The results are summarized as: (RQ1) MA-CoT consistently outperforms baselines; (RQ2) improvements hold across languages and models; and (RQ3) residual risk concentrates in narrower hardening-oriented CWE patterns.

**Covers:** Section VIII, primary dataset and LLMSecEval conclusions (RQ1–RQ3)
## Language-core vs language-stack distinction
A practical contribution of this work is the distinction between language-core and language-stack causes, which prevents overstatement of what is truly "language-specific."

> "This distinction is critical for mitigation: language-core issues demand safer constructs and bounded memory handling, whereas stack-driven issues require secure-by-default libraries, OS-atomic file patterns, and toolchain-safe primitives."

> "Positioning mitigation at the appropriate layer transforms cross-language comparisons into actionable guidance, enhancing system reliability rather than yielding broad claims."

**Covers:** Section VIII, language-core vs language-stack mitigation guidance
## What changes beyond aggregates
Beyond aggregate reductions, the results clarify what changes. MA-CoT removes recurring high-risk patterns while shifting residual issues toward implementation-level hardening.

In C, the net high-severity burden decreases (52 to 31) even though Blocker increases due to strict secure-erasure enforcement (dominated by c:S5798 rule), which flags non-guaranteed wiping with memset.

At the model level, Table VI shows that responsiveness to mitigation guidance varies (i.e., claude-4.5 benefits strongly, while gpt-5 is more stable on the primary dataset), reinforcing that model selection and prompting policy should be evaluated jointly for dependable code generation.

**Covers:** Section VIII, C high-severity shift and Table VI model-level variance
## Research contribution and future work
For researchers, the main contribution is evidence that prompt design is a first-order reliability control: generic prompting and unguided reasoning are inconsistent, whereas mitigation-aware constraints yield consistent reductions across datasets.

Future work should extend evaluation beyond static analysis by combining static and dynamic validation and standardizing secure-by-construction primitives and wrappers (e.g., guaranteed wiping, safe file-open patterns) to eliminate residual hardening-oriented failure modes under MA-CoT.

**Covers:** Section VIII, researcher contribution and future-work directions
