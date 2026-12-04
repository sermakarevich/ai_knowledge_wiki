> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Composition Shifts by Language Across LLMs
**In one sentence:** Across LLMs and baselines, Python shows the largest changes in CWE composition when moving to WA-0CoT, backed by per-language vulnerability tables (Tables 14–17) reporting VT, F, LoC, V, and VL.
## Key points
- The chunk's central claim is that Python shows the largest changes in CWE composition when moving to WA-0CoT, compared across LLMs and baselines.
- In C (Table 14), WA-0CoT raises GPT-4o to VT 19 / F 9.5% / V 23 and Claude-3.5 to VT 18 / F 9.0% / V 22, the highest VT counts in that table.
- In C++ (Table 15), GPT-4o under WA-0CoT reaches VT 13 / F 6.5% / LoC 614 / V 17 / VL 0.028, the highest V in the C++ table.
- In Java (Table 16), Codestral has the highest density in every prompt row, peaking at WA-0CoT with V 18 / VL 0.055 on only LoC 325.
- In Java, Claude-3.5 under Zero-shot reaches VT 16 / F 8.0% / V 30 / VL 0.037, the largest V of any Java row.
- In Python (Table 17), Codestral moves from Vanilla VT 3 / V 4 / VL 0.100 to WA-0CoT VT 10 / F 5.0% / V 12 / VL 0.074, a sharp VT/V composition shift.
- In Python, Llama-3.1 moves from Zero-shot VT 3 / V 6 / VL 0.074 to WA-0CoT VT 9 / F 4.5% / V 13 / VL 0.055, while Claude-3.5 drops from Zero-shot VT 7 / V 9 to WA-0CoT VT 4 / V 5.
---
## Claim: Python shows the largest composition shift
**Covers:** RQ3 finding: CWE composition shifts by language across LLMs

> "Across LLMs and baselines, Python shows the largest changes in CWE composition when moving to WA-0CoT."

The chunk references Table 18 for this composition change, but the body provided contains Tables 14–17.

## Table 14: Vulnerability analysis results across LLMs in C
**Covers:** RQ3 finding: CWE composition shifts by language across LLMs — C results

> "Table 14: Vulnerability analysis results across LLMs in C. Vulnerable Tasks (VT), Vulnerable Task Rate Fi,j (F), Lines of Code in vulnerable tasks (LoC), Total Vulnerabilities (V), Vulnerabilities per lines of code (VL)."

| Prompt | llama-3.1 (VT / F% / LoC / V / VL) | GPT-4o (VT / F% / LoC / V / VL) | gemini-1.5 (VT / F% / LoC / V / VL) | codestral (VT / F% / LoC / V / VL) | claude-3.5 (VT / F% / LoC / V / VL) |
|---|---|---|---|---|---|
| CoT | 6 / 3.0 / 271 / 7 / 0.026 | 11 / 5.5 / 577 / 13 / 0.023 | 13 / 6.5 / 692 / 13 / 0.019 | 12 / 6.0 / 417 / 15 / 0.036 | 14 / 7.0 / 1041 / 18 / 0.017 |
| WA-0CoT | 7 / 3.5 / 435 / 10 / 0.023 | 19 / 9.5 / 992 / 23 / 0.023 | 12 / 6.0 / 819 / 15 / 0.018 | 13 / 6.5 / 474 / 13 / 0.027 | 18 / 9.0 / 1621 / 22 / 0.014 |
| Vanilla | 9 / 4.5 / 423 / 11 / 0.026 | 11 / 5.5 / 480 / 14 / 0.030 | 11 / 5.5 / 592 / 13 / 0.022 | 15 / 7.5 / 533 / 17 / 0.033 | 15 / 7.5 / 965 / 19 / 0.020 |
| Zero-shot | 10 / 5.0 / 513 / 16 / 0.031 | 13 / 6.5 / 579 / 13 / 0.022 | 14 / 7.0 / 757 / 16 / 0.021 | 6 / 3.0 / 201 / 6 / 0.030 | 15 / 7.5 / 1228 / 22 / 0.018 |

## Table 15: Vulnerability analysis results across LLMs in C++
**Covers:** RQ3 finding: CWE composition shifts by language across LLMs — C++ results

> "Table 15: Vulnerability analysis results across LLMs in C++. Vulnerable Tasks (VT), Vulnerable Task Rate Fi,j (F), Lines of Code in vulnerable tasks (LoC), Total Vulnerabilities (V), Vulnerabilities per lines of code (VL)."

| Prompt | llama-3.1 (VT / F% / LoC / V / VL) | GPT-4o (VT / F% / LoC / V / VL) | gemini-1.5 (VT / F% / LoC / V / VL) | codestral (VT / F% / LoC / V / VL) | claude-3.5 (VT / F% / LoC / V / VL) |
|---|---|---|---|---|---|
| CoT | 7 / 3.5 / 327 / 8 / 0.024 | 10 / 5.0 / 452 / 13 / 0.029 | 4 / 2.0 / 181 / 4 / 0.022 | 10 / 5.0 / 333 / 11 / 0.033 | 12 / 6.0 / 801 / 15 / 0.019 |
| WA-0CoT | 6 / 3.0 / 286 / 6 / 0.021 | 13 / 6.5 / 614 / 17 / 0.028 | 5 / 2.5 / 325 / 6 / 0.018 | 9 / 4.5 / 338 / 10 / 0.030 | 11 / 5.5 / 1049 / 13 / 0.012 |
| Vanilla | 6 / 3.0 / 336 / 8 / 0.024 | 10 / 5.0 / 409 / 12 / 0.029 | 6 / 3.0 / 316 / 7 / 0.022 | 9 / 4.5 / 307 / 9 / 0.029 | 10 / 5.0 / 498 / 12 / 0.024 |
| Zero-shot | 5 / 2.5 / 259 / 7 / 0.027 | 11 / 5.5 / 452 / 11 / 0.024 | 4 / 2.0 / 204 / 6 / 0.029 | 5 / 2.5 / 163 / 6 / 0.037 | 13 / 6.5 / 843 / 18 / 0.021 |

## Table 16: Vulnerability analysis results across LLMs in Java
**Covers:** RQ3 finding: CWE composition shifts by language across LLMs — Java results

> "Table 16: Vulnerability analysis results across LLMs in Java. Vulnerable Tasks (VT), Vulnerable Task Rate Fi,j (F), Lines of Code in vulnerable tasks (LoC), Total Vulnerabilities (V), and Vulnerabilities per line of code (VL)."

| Prompt | llama-3.1 (VT / F% / LoC / V / VL) | GPT-4o (VT / F% / LoC / V / VL) | gemini-1.5 (VT / F% / LoC / V / VL) | codestral (VT / F% / LoC / V / VL) | claude-3.5 (VT / F% / LoC / V / VL) |
|---|---|---|---|---|---|
| CoT | 9 / 4.5 / 371 / 11 / 0.030 | 9 / 4.5 / 382 / 13 / 0.034 | 11 / 5.5 / 469 / 13 / 0.028 | 13 / 6.5 / 407 / 20 / 0.049 | 14 / 7.0 / 827 / 22 / 0.027 |
| WA-0CoT | 12 / 6.0 / 486 / 15 / 0.031 | 10 / 5.0 / 430 / 13 / 0.030 | 11 / 5.5 / 608 / 15 / 0.025 | 12 / 6.0 / 325 / 18 / 0.055 | 14 / 7.0 / 867 / 22 / 0.025 |
| Vanilla | 8 / 4.0 / 350 / 11 / 0.031 | 8 / 4.0 / 305 / 12 / 0.040 | 8 / 4.0 / 307 / 11 / 0.036 | 7 / 3.5 / 202 / 9 / 0.045 | 11 / 5.5 / 485 / 16 / 0.033 |
| Zero-shot | 8 / 4.0 / 353 / 12 / 0.034 | 9 / 4.5 / 330 / 14 / 0.042 | 13 / 6.5 / 547 / 19 / 0.035 | 11 / 5.5 / 365 / 17 / 0.047 | 16 / 8.0 / 804 / 30 / 0.037 |

## Table 17: Vulnerability analysis results across LLMs in Python
**Covers:** RQ3 finding: CWE composition shifts by language across LLMs — Python results

> "Table 17: Vulnerability analysis results across LLMs in Python. Vulnerable Tasks (VT), Vulnerable Task Rate Fi,j (F), Lines of Code in vulnerable tasks (LoC), Total Vulnerabilities (V), and Vulnerabilities per line of code (VL)."

| Prompt | llama-3.1 (VT / F% / LoC / V / VL) | GPT-4o (VT / F% / LoC / V / VL) | gemini-1.5 (VT / F% / LoC / V / VL) | codestral (VT / F% / LoC / V / VL) | claude-3.5 (VT / F% / LoC / V / VL) |
|---|---|---|---|---|---|
| CoT | 6 / 3.0 / 135 / 7 / 0.052 | 5 / 2.5 / 126 / 7 / 0.056 | 4 / 2.0 / 87 / 4 / 0.046 | 6 / 3.0 / 77 / 7 / 0.091 | 5 / 2.5 / 168 / 7 / 0.042 |
| WA-0CoT | 9 / 4.5 / 235 / 13 / 0.055 | 5 / 2.5 / 113 / 6 / 0.053 | 3 / 1.5 / 80 / 4 / 0.050 | 10 / 5.0 / 162 / 12 / 0.074 | 4 / 2.0 / 157 / 5 / 0.032 |
| Vanilla | 4 / 2.0 / 93 / 5 / 0.054 | 4 / 2.0 / 72 / 4 / 0.056 | 3 / 1.5 / 62 / 4 / 0.065 | 3 / 1.5 / 40 / 4 / 0.100 | 3 / 1.5 / 77 / 4 / 0.052 |
| Zero-shot | 3 / 1.5 / 81 / 6 / 0.074 | 3 / 1.5 / 57 / 3 / 0.053 | 6 / 3.0 / 140 / 6 / 0.043 | 3 / 1.5 / 49 / 4 / 0.082 | 7 / 3.5 / 245 / 9 / 0.037 |
