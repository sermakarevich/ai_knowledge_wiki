[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# We use a statistical testing framework
**In one sentence:** The chunk defines a chi-squared frequency/severity testing framework plus entropy/HHI/JSD CWE-profile metrics to test the null hypothesis that prompt method has no effect on vulnerability counts in code from four prompt methods across five LLMs.
## Key points
- The framework tests the null hypothesis that “there are no significant differences in security outcomes between various prompt methods across different LLMs and programming languages,” distinguishing prompt effect from random chance.
- Frequency analysis uses per-LLM/per-method counts: T(i,j) total generated tasks, V(i,j) tasks with at least one vulnerability, L(i,j) total LoC among vulnerable tasks, S(i,j) total vulnerabilities detected, R(i,j) vulnerabilities per LoC, and F(i,j) vulnerable task rate.
- Severity is defined as vulnerability density R(i,j) = S(i,j) / L(i,j); a higher R(i,j) means more concentrated vulnerabilities and higher severity even when two methods yield a similar number of vulnerable tasks.
- Expected counts are R(i) overall severity rate across prompt methods for each LLM i, E(sev)(i,j) = L(i,j) × R(i), overall frequency F(i) across prompt methods, and E(freq)(i,j) = T(i,j) × F(i), with F(i,j) = V(i,j) / T(i,j).
- The chi-squared test was chosen because “it is designed for analyzing discrete, non-negative categorical count data,” testing whether observed vulnerability or vulnerable-task counts deviate from LoC-based (severity) or total-task-based (frequency) expectations.
- Two chi-squared tests give a two-dimensional view: frequency captures how often vulnerable code is generated while severity captures density per LoC when it occurs, since a method can be infrequent yet severe.
- CWE composition is profiled per language l in {C, C++, Java, Python}, prompt p in {Vanilla, ZeroShot, CoT, WA-0CoT}, and LLM m with normalized profile q(c|l,p,m), Shannon entropy H for diversity, Herfindahl–Hirschman Index HHI for concentration, and Jensen–Shannon divergence JSD for WA-0CoT versus each other prompt.
---
## Null hypothesis and purpose
**Covers:** pp. 15–17, statistical framework introduction through §5.1/Table 4 start

> “We use a statistical testing framework to determine if variations in the number and distribution of code vulnerabilities are due to the prompt engineering method used rather than random chance.”

> “The aim is to test the null hypothesis that there are no significant differences in security outcomes between various prompt methods across different LLMs and programming languages.”

## Frequency metrics — variable definitions
**Covers:** Frequency Metrics paragraph, four prompt methods across five LLMs

> “To investigate the relationship between prompt engineering strategies and the security of generated code, we evaluated outputs produced by four different prompt methods across five LLMs.”

For each LLM i and prompt method j:

- T(i,j): Total number of generated tasks.
- V(i,j): Number of tasks with at least one vulnerability.
- L(i,j): Total lines of code (LoC) among vulnerable tasks.
- S(i,j): Total number of vulnerabilities detected.
- R(i,j): Vulnerabilities per line of code.
- F(i,j): Vulnerable task rate.

## Severity and interpretation
**Covers:** Severity and Interpretation paragraph

> “The vulnerability rate per line of code (severity) quantifies how densely vulnerabilities are packed into the generated code.”

> “Even if two prompt methods produce a similar number of vulnerable tasks, the one with a higher R(i,j) represents a more severe security risk because vulnerabilities are more concentrated.”

Formulas as given (OCR-garbled in chunk, reconstructed without adding facts):

- R(i,j) = S(i,j) / L(i,j)
- Overall severity rate across all prompt methods for each LLM i: R(i) = sum_j S(i,j) / sum_j L(i,j)
- Expected vulnerabilities based on severity: E(sev)(i,j) = L(i,j) × R(i)
- Vulnerable task rate: F(i,j) = V(i,j) / T(i,j)
- Overall frequency across all prompt methods for each LLM i: F(i) = sum_j V(i,j) / sum_j T(i,j)
- Expected vulnerable tasks based on frequency: E(freq)(i,j) = T(i,j) × F(i)

## Chi-squared test and justification
**Covers:** Chi-Squared Test and Justification paragraph

> “The chi-squared test was chosen because it is designed for analyzing discrete, non-negative categorical count data, such as the number of vulnerabilities or vulnerable tasks produced under different prompt methods.”

> “Our objective was to determine whether observed counts significantly deviate from an expected distribution based on lines of code (for severity) or total tasks (for frequency), under the null hypothesis that the prompt method has no effect on the number of vulnerabilities in LLM-generated code.”

## Dual test perspective
**Covers:** Dual Test Perspective paragraph with two chi-squared formulations

> “The frequency test captures how often vulnerable code is generated, while the severity test assesses how serious those vulnerabilities are when they occur (in terms of density per line of code).”

> “For instance, it might infrequently generate vulnerable code, but when it occurs, it may have many or significant deficiencies.”

Two tests conducted:

1. Severity Analysis χ²(sev): “Testing whether the distribution of vulnerabilities per LoC differs significantly across prompt methods,” formulated as sum over j of (S(i,j) − E(sev)(i,j))² / E(sev)(i,j).
2. Frequency Analysis χ²(freq): “Testing whether the frequency of vulnerable tasks differs significantly across prompt methods,” formulated as sum over j of (V(i,j) − E(freq)(i,j))² / E(freq)(i,j).

## CWE profile analysis and distributional metrics
**Covers:** §4.5.4 CWE profile analysis and distributional metrics

> “We examine how prompting changes the composition of weaknesses rather than only their totals.”

Setup:

- For each language l in {C, C++, Java, Python}, prompt method p in {Vanilla, ZeroShot, CoT, WA-0CoT}, and LLM m, N(c|l,p,m) is the observed count for CWE identifier c.
- Normalized CWE profile: q(c|l,p,m) = N(c|l,p,m) / sum_c N(c|l,p,m).

Shape measures:

- H(l,p,m) = −sum_c q(c|l,p,m) log q(c|l,p,m) (Shannon entropy)
- HHI(l,p,m) = sum_c q(c|l,p,m)² (Herfindahl–Hirschman Index)

> “H (Shannon entropy) grows when weaknesses are spread more evenly across many CWE families, while HHI (Herfindahl–Hirschman Index) grows when only a few families dominate.”

> “H is measured in nats, HHI is dimensionless, and HHI ∈ [0, 1].”

Divergence:

- JSD(q(l,WA-0CoT,m) ∥ q(l,p′,m)) = 1/2 D(KL)(q(l,WA-0CoT,m) ∥ r) + 1/2 D(KL)(q(l,p′,m) ∥ r)
- r = 1/2 (q(l,WA-0CoT,m) + q(l,p′,m))
- D(KL)(p ∥ q) = sum_c p(c) log(p(c)/q(c))

> “All logarithms are natural, so H and JSD are in nats and JSD ∈ [0, log 2].”

> “A value of 0 means two profiles are identical, while higher values indicate more divergence.”

Implementation and intuition as stated:

- “Counts are aggregated at the tuple (l, p, m, c), then normalized to q.”
- “A small ε is added before renormalization when computing JSD to avoid zero terms inside divergences.”
- “We report H and HHI for each (l, p, m), JSD for WA-0CoT vs. CoT, ZeroShot, and Vanilla for each (l, m), and top CWE families by count per language; tables are aggregate across LLMs unless otherwise noted.”
- “Using all three together allows us to see not only how many weaknesses appear, but also how their composition changes under different prompts.”

## Dataset beginning included in chunk tail
**Covers:** §5 Dataset / §5.1 Prompt Description through Table 4 header rows

The chunk tail begins the dataset description: manually developed, language-agnostic dataset for correctness, maintainability, reliability, and security, integrating tasks rooted in known vulnerabilities (CWEs) and programming practices. Seven functional areas are listed: Secure Coding (MITRE CWE taxonomy including injection flaws, cryptographic misuse, insecure data handling); Data Structures and Algorithms; Parsing and Validation; Networking; Mathematics and Logic; Programming Systems and Utilities; Concurrency and Synchronization. Sources include LeetCode, Edabit, Codewars, Exercism, SecurityEval (Siddiq and Santos 2022), and CodeQL.

Table 4 visible rows (Task distribution by source and difficulty: Easy, Medium, Hard):

| Source | Description | E | M | H | Total |
|---|---|---:|---:|---:|---:|
| Manual | Custom tasks written by the first author of this research | 3 | 117 | 3 | 123 |
| Code challenge website | Adopted from Codewars, LeetCode, Exercism, and Edabit focused on algorithms, data structures and system design | 14 | 43 | 7 | 64 |
| Security dataset | Adopted from SecurityEval (Siddiq and Santos 2022) and CodeQL focused on code security | 0 | 13 | 0 | 13 |

**Covers:** statistical testing framework (§4.5.3) through CWE profile analysis (§4.5.4) into dataset start (§5–§5.1, Table 4 partial), pp. 15–17 of chunk 05-we-use-a-statistical-testing-framework.md
