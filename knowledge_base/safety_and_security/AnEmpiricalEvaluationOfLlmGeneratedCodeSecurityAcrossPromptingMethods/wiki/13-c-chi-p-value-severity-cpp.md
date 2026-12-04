> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Chi² / p-value Severity — C and C++ (with JSD, Entropy/HHI Context)
**In one sentence:** The chunk presents Fig. 8 Chi-squared/p-value plots for severity and vulnerable-task frequency per LLM and language alongside Tables 18–21 showing Python with the largest WA-0CoT vs. baseline CWE-composition shifts and opposite diversity moves in C versus Python.
## Key points
- Fig. 8 reports Chi-squared test results for each LLM per programming language for both vulnerability severity and vulnerable task frequency with the corresponding p-value.
- Per-language JSD between WA-0CoT and baselines (Table 18, n=15 each) ranks Python highest (Mean 0.147, Median 0.117, P90 0.226, Max 0.357), then Java (0.082 / 0.071 / 0.115 / 0.176), C (0.061 / 0.046 / 0.120 / 0.122), and C++ lowest on mean (0.040 / 0.028 / 0.081 / 0.172).
- Broken out by comparator (Table 19, n=5 each), Python has the largest average shift for every baseline: CoT 0.124, Vanilla 0.127, ZeroShot 0.191.
- The gap is most visible against ZeroShot, which the text says "suggests that adding security security-aware structure moves Python's CWE mix farthest away from minimal prompting."
- Relative to Vanilla, WA-0CoT slightly increases diversity in C (higher H, lower HHI) and concentrates Python (lower H, higher HHI), with mild concentration increases in Java and C++.
- WA-0CoT minus Vanilla deltas (Table 21) are: C ΔH +0.010 / ΔHHI −0.005; C++ −0.018 / +0.010; Java −0.031 / +0.014; Python −0.050 / +0.041.
- Aggregating across LLMs, Python under WA-0CoT "tilts toward RSA padding and secret handling," C and C++ "remain crypto-heavy with certificate and strength checks near the top," and Java keeps crypto and hard-coded credentials among leaders with input/certificate validation swapping prominence.
---
## Fig. 8: Chi-squared / p-value plots
**Covers:** Fig. 8 caption plus axis labels for C, CPP, Java, Python severity and frequency panels

Verbatim caption in chunk:

> "Fig. 8: Chi-squared test results for each LLM per programming language for both the vulnerability severity and the vulnerable task frequency with the corresponding p-value."

Layout recovered from the chunk text:

- Top row: "C: Chi² / p-value Severity", "CPP: Chi² / p-value Severity", "Java: Chi² / p-value Severity", "Python: Chi² / p-value Severity" with Chi² axis ticks (e.g. C: 0.0–2.0; CPP: 0–4; Java: 0.00–3.00; Python: 0.00–1.00) and p-value axis ticks 0.00 / 0.25 / 0.50 / 0.75 / 1.00.
- Bottom row: "C: Chi² / p-value Frequency", "CPP: Chi² / p-value Frequency", "Java: Chi² / p-value Frequency", "Python: Chi² / p-value Frequency" with Chi² axis ticks (e.g. C: 0–4; CPP: 0.0–2.0; Java: 0.0–2.0; Python: 0.0–6.0) and the same p-value ticks.
- Series/legend fragments recovered: "ma - GP 3.1", "ge -4o mi n T", "co i-1.5 de cla stral", "lla ud e-3 .5" (garbled model labels; no numeric Chi²/p values are given as text in the chunk).

## Per-language JSD summary (WA-0CoT vs baselines)
**Covers:** Table 18 and accompanying definitions (p. 26)

Table 18: "Per language summary of JSD between WA-0CoT and baselines (CoT, ZeroShot, Vanilla) across LLMs. Higher values indicate larger changes in CWE composition."

| Language | n | Mean | Median | P90 | Max |
|---|---|---|---|---|---|
| Python | 15 | 0.147 | 0.117 | 0.226 | 0.357 |
| Java | 15 | 0.082 | 0.071 | 0.115 | 0.176 |
| C | 15 | 0.061 | 0.046 | 0.120 | 0.122 |
| C++ | 15 | 0.040 | 0.028 | 0.081 | 0.172 |

Verbatim definitions in chunk:

> "summarizes JSD per language, where n is the number of WA-0CoT versus baseline comparisons included for that language, Mean is the average JSD across those comparisons, Median is the middle JSD which is less sensitive to outliers, P90 is the 90th percentile that captures the upper tail of large shifts, and Max is the single largest observed shift. Higher values in any of these columns indicate larger changes in CWE composition. Python leads on Mean, Median, P90, and Max, Java follows, while C and C++ show smaller shifts."

## JSD by comparator
**Covers:** Table 19 and "Which Prompt Method Baseline Diverges Most" paragraph (p. 26)

Table 19: "JSD between WA-0CoT and each comparator by language. Within each comparator, Python shows the strongest average shifts."

| Comparator | Language | n | Mean | Median | P90 |
|---|---|---|---|---|---|
| CoT | C | 5 | 0.056 | 0.040 | 0.095 |
| CoT | C++ | 5 | 0.031 | 0.021 | 0.067 |
| CoT | Java | 5 | 0.060 | 0.066 | 0.088 |
| CoT | Python | 5 | 0.124 | 0.113 | 0.206 |
| Vanilla | C | 5 | 0.069 | 0.059 | 0.117 |
| Vanilla | C++ | 5 | 0.023 | 0.025 | 0.033 |
| Vanilla | Java | 5 | 0.078 | 0.071 | 0.097 |
| Vanilla | Python | 5 | 0.127 | 0.117 | 0.182 |
| ZeroShot | C | 5 | 0.056 | 0.046 | 0.092 |
| ZeroShot | C++ | 5 | 0.064 | 0.032 | 0.132 |
| ZeroShot | Java | 5 | 0.107 | 0.110 | 0.153 |
| ZeroShot | Python | 5 | 0.191 | 0.218 | 0.307 |

Verbatim finding:

> "Which Prompt Method Baseline Diverges Most. Breaking JSD out by comparator confirms the same picture (Table 19). For every baseline, Python has the largest average shift. The gap is most visible against ZeroShot, which suggests that adding security security-aware structure moves Python's CWE mix farthest away from minimal prompting."

## Diversity and concentration
**Covers:** "Diversity and Concentration" paragraph with Table 20 and Table 21 (pp. 26–27)

Verbatim framing:

> "Diversity and Concentration. Table 20 reports average entropy and HHI per language and method. Relative to Vanilla, WA-0CoT slightly increases diversity in C (higher H, lower HHI), concentrates Python (lower H, higher HHI), and shows mild concentration increases in Java and C++. Table 21 summarizes WA-0CoT minus Vanilla deltas to make the direction explicit."

Table 20: "Average entropy and concentration by language and prompt method. Values are averaged across LLMs. Higher H indicates more diversity. A higher HHI indicates more concentration."

| Language | H: CoT | H: Vanilla | H: WA-0CoT | H: ZeroShot | HHI: CoT | HHI: Vanilla | HHI: WA-0CoT | HHI: ZeroShot |
|---|---|---|---|---|---|---|---|---|
| C | 1.785 | 1.983 | 1.993 | 1.938 | 0.196 | 0.164 | 0.159 | 0.169 |
| C++ | 1.353 | 1.393 | 1.375 | 1.410 | 0.279 | 0.267 | 0.277 | 0.263 |
| Java | 1.884 | 1.970 | 1.939 | 1.944 | 0.176 | 0.152 | 0.166 | 0.170 |
| Python | 1.367 | 1.258 | 1.208 | 1.239 | 0.280 | 0.311 | 0.352 | 0.335 |

Table 21: "WA-0CoT versus Vanilla deltas for entropy and concentration (averaged across LLMs). Positive ∆H means more diversity. Positive ∆HHI means more concentration."

| Language | ∆H = HWA-0CoT − HVanilla | ∆HHI = HHIWA-0CoT − HHIVanilla |
|---|---|---|
| C | +0.010 | −0.005 |
| C++ | −0.018 | +0.010 |
| Java | −0.031 | +0.014 |
| Python | −0.050 | +0.041 |

## Which CWE families move (partial in this chunk)
**Covers:** "Which CWE Families Move" paragraph up to Table 22 reference (p. 26, continued p. 27)

Verbatim text present in chunk:

> "Which CWE Families Move. Aggregating across LLMs, we report the union of the top five CWE families under WA-0CoT and ZeroShot for each language. Table 22 lists per-language counts for both methods, aggregated across LLMs. This full view shows that Python under WA-0CoT tilts toward RSA padding and secret handling, C and C++ remain crypto-heavy with certificate and strength checks near the top, and Java keeps crypto and hard-coded credentials among the leading families with input validation and certificate validation swapping prominence"

Note: Table 22 counts themselves are not in this chunk; per plan.md they belong to chunk 14.

**Covers:** Fig. 8 (Chi² / p-value severity and frequency per LLM per language) and pp. 26–27 Tables 18–21 with Diversity/Concentration text; Table 22 counts excluded (chunk 14).
