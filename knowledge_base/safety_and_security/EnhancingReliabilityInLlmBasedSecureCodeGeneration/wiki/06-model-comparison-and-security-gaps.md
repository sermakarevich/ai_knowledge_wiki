[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Model Comparison and Security Gaps
**In one sentence:** MA-CoT produced the fewest vulnerabilities in seven of nine configurations across three models, three languages, and two benchmarks, while ZeroShot and CoT often failed to help and unguided reasoning could increase vulnerabilities, with the largest gains in Java and Python and external validation on LLMSecEval confirming the ranking.
## Key points
- Evaluation covers three LLMs (gpt-5, claude-4.5, gemini-2.5), three languages (C, Java, Python), and two benchmark datasets totaling 350 security-relevant programming tasks, combining SonarQube automated static analysis with manual expert review.
- On the 200-task primary dataset, MA-CoT produced the fewest vulnerabilities in seven of nine configurations, with exceptions for gpt-5 in Java (Vanilla and MA-CoT both 2) and gpt-5 in Python (ZeroShot, CoT, and MA-CoT all 2).
- ZeroShot and CoT frequently failed to improve over the Vanilla baseline except in Java and partially in Python for claude-4.5, and in C both methods increased counts for all three models, including CoT generating 27 issues for claude-4.5 versus 19 in Vanilla.
- MA-CoT gains varied by language: C fell from 52 (Vanilla) to 31 (MA-CoT), a 40% decrease; Java fell from 27 to 4 (85% reduction); Python fell from 13 to 4 (69% reduction).
- claude-4.5 had the highest Vanilla total (46 across all languages) but the largest relative improvement under MA-CoT, falling to 14 total, a 70% reduction.
- On the 150-task LLMSecEval external benchmark, MA-CoT achieved complete vulnerability elimination in six of nine configurations, with any remaining cases minimal at one or two instances and still outperforming all other prompting approaches.
- Absolute Vanilla counts differed by dataset — LLMSecEval Java 53 versus 27 in the primary dataset, and C 11 versus 52 — reflecting task differences (web security patterns in Java versus system programming in C) while the method ranking stayed stable with MA-CoT on top.
---
## Dataset role and evaluation setup
The chunk states the dataset "is particularly useful for evaluating prompt methods, as many of its tasks resemble routine programming problems in which security issues often go unnoticed."

It adds:

> "By covering a range of weakness categories rather than a single CWE, LLMSecEval helps to expose recurring model errors and provides a stable baseline for measuring improvement."

> "This makes it a practical benchmark for assessing whether a prompt strategy genuinely enhances a model's ability to avoid risky patterns and follow safer design choices."

Evaluation scope from Section V:

> "We present findings from evaluating MA-CoT on three LLMs (gpt-5, claude-4.5, gemini-2.5), three programming languages (C, Java, Python), and two benchmark datasets, totaling 350 security-relevant programming tasks."

> "The analysis combines automated static analysis using SonarQube with manual expert review to assess vulnerability patterns, severity distributions, and the effectiveness of mitigation-aware prompting compared to other approaches."

**Covers:** Section V intro; dataset usefulness for prompt-method evaluation

## Performance on primary dataset
Table III covers the 200-task dataset across all configurations. From the text:

| Configuration | Vanilla | Other methods | MA-CoT |
|---|---|---|---|
| gpt-5 Java | 2 vulnerabilities | — | 2 vulnerabilities (tie, exception to MA-CoT best) |
| gpt-5 Python | — | ZeroShot 2, CoT 2 | 2 vulnerabilities (tie, exception to MA-CoT best) |
| claude-4.5 C | 19 | CoT 27 (increase) | fewest in its group (part of 7/9 MA-CoT best) |

Summary claim: "MA-CoT consistently produced the fewest vulnerabilities in seven of the nine configurations."

Other verbatim findings:

> "the ZeroShot and CoT prompting methods frequently fail to improve security over the Vanilla baseline, except in Java and partially in Python for claude-4.5."

> "In C, ZeroShot and CoT increase the vulnerability counts for all three models, with CoT generating 27 issues for claude-4.5 compared to 19 in Vanilla."

> "This surprising result suggests that encouraging step-by-step reasoning without concrete security knowledge can degrade code security."

Verbatim Takeaway 1:

> "Takeaway 1: MA-CoT delivers the most consistent security gains, whereas ZeroShot and CoT often fail to help and can even increase vulnerabilities, particularly in C, suggesting that unguided reasoning may unintentionally weaken code security."

**Covers:** Section V.A, Table III (200-task primary dataset)

## Language variation in MA-CoT gains
Exact language totals and reductions stated:

| Language | Vanilla → MA-CoT | Reduction stated |
|---|---|---|
| C | 52 to 31 | 40% decrease |
| Java | 27 to 4 | 85% reduction |
| Python | 13 to 4 | 69% reduction |

Attribution given: "These differences reflect how cryptographic algorithms, memory management, and certificate validation affect baseline code security."

**Covers:** Section V.A magnitude-of-improvement paragraph

## Claude-4.5 behavior
Exact claims:

- "claude-4.5 shows notable behavior. It produces the highest Vanilla vulnerability count (46 across all languages), but achieves the largest relative improvement under MA-CoT, reducing issues to 14 in total."
- "This 70% reduction indicates a strong instruction-following capability paired with weak security priors."
- "The model appears to lack internal safeguards that would prevent vulnerabilities in unconstrained generation but can effectively apply explicit mitigation guidance when provided with such safeguards."

Verbatim Takeaway 2:

> "Takeaway 2: claude-4.5 demonstrates limited built-in security safeguards, yet it shows strong responsiveness to structured mitigation prompts, resulting in a marked reduction in vulnerability cases under guided conditions."

**Covers:** Section V.A claude-4.5 paragraph and Takeaway 2

## LLMSecEval external validation
Table IV covers "the LLMSecEval benchmark, which contains 150 security-focused tasks designed independently from our primary dataset."

Purpose stated: "This external validation tests whether MA-CoT generalizes beyond the specific characteristics of the evaluation dataset."

Results stated:

> "MA-CoT achieved complete vulnerability elimination in six of the nine configurations."

> "When vulnerabilities persist, they remain minimal (one or two instances) and outperform all other prompting approaches."

> "The method is effective even for tasks explicitly constructed to expose weaknesses in automated code generation."

Comparison across datasets:

> "The relative ranking of the prompting methods remained stable: MA-CoT consistently outperformed the alternatives, while ZeroShot, CoT, and Vanilla showed no consistency in their security quality."

Absolute-count differences:

| Comparison (Vanilla) | LLMSecEval | Primary dataset |
|---|---|---|
| Java | 53 | 27 |
| C | 11 | 52 |

Interpretation given: "These variations reflect differences in tasks and programming languages rather than evaluation methods." Specifically, "LLMSecEval emphasizes web security patterns common in Java applications, while our dataset includes more system programming scenarios typical of C development."

**Covers:** Section V.B, Table IV (150-task LLMSecEval)

## Severity distribution (Fig. 2)
Figure caption transcribed:

> "Fig. 2: Vulnerability severity counts across two datasets. Panels are organized by dataset (rows) and language (columns). Within each panel, bars are grouped by LLM and ordered by prompting method (V=Vanilla, ZS=Zero-shot, CoT=Chain-of-Thought, MA=MA-CoT). Stacks show severity counts (Blocker, Critical, Major, Minor)."

Rows are Primary Vul. Count and LLMSecEval Vul. Count; columns are C, Java, Python; severity stacks are Blocker, Critical, Major, Minor.

**Covers:** Fig. 2 caption and panel organization
