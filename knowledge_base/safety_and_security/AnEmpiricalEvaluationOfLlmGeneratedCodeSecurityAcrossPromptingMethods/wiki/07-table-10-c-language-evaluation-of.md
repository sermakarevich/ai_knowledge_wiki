[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Table 10: C++ Language Evaluation of Quality Attributes
**In one sentence:** C++ results (Table 10) show smaller between-method differences than C, with zero-shot giving more balanced security/reliability, CoT-based prompts raising maintainability counts without consistent security gains, and no single prompt method winning across all models — a pattern repeated in the accompanying Python, Java, and best-method summary tables.
## Key points
- In C++ (Table 10 Summary row), total security findings were 48 (vanilla), 48 (zero-shot), 51 (zero-shot CoT), and 52 (WA-0CoT), showing no consistent security improvement from CoT-based prompts.
- In C++ (Table 10 Summary row), total reliability findings were 49 (vanilla), 38 (zero-shot), 50 (zero-shot CoT), and 40 (WA-0CoT), with zero-shot the lowest.
- In C++ (Table 10 Summary row), total LoC rose from 34,421 (vanilla) to 37,671 (zero-shot) to 38,128 (zero-shot CoT) to 41,360 (WA-0CoT), and maintainability counts rose correspondingly from 3,001 to 3,216 to 3,221 to 3,571.
- In Python (Table 11 Summary row), vulnerability counts were lower than C/C++ but WA-0CoT raised totals versus vanilla for security (40 vs 21) and left reliability equal (30 vs 30), with model-level increases such as Codestral S 4 to 12 and Llama-3.1 S 5 to 13.
- In Java (Table 12 Summary row), vanilla had the lowest security total (59) versus 92 (zero-shot), 79 (zero-shot CoT), and 83 (WA-0CoT), supporting the claim that vanilla provided the best security–maintainability balance.
- The best-method summary (Table 13) assigns vanilla to all five models for Java and to most Python cases, while for C and C++ the winners scatter across vanilla, zero-shot, zero-shot CoT, and WA-0CoT with no method sweeping all models.
- The chunk states WA-0CoT "generated more vulnerabilities in all languages except two instances" and attributes this to added prompt complexity possibly affecting "the effective LLM context window (An et al. 2024)".
---
## Table 10: C++ quality attributes by prompting strategy
**Covers:** Table 10: C++ language evaluation (Vanilla / Zero-shot / Zero-shot CoT / WA-0CoT; LoC, S, R, M, SH)

Table caption in chunk: "Table 10: C++ language: Evaluation of quality attributes across different prompting strategies. Metrics include Lines of Code (LoC), security (S), reliability (R), maintainability (M), and security hotspots (SH)."

| Model | Vanilla (LoC, S, R, M, SH) | Zero-shot (LoC, S, R, M, SH) | Zero-shot CoT (LoC, S, R, M, SH) | WA-0CoT (LoC, S, R, M, SH) |
|---|---|---|---|---|
| Claude-3.5 | 8,519, 12, 16, 776, 37 | 10,103, 18, 8, 843, 45 | 10,227, 15, 20, 866, 35 | 12,081, 13, 3, 1,043, 45 |
| Codestral | 5,165, 9, 9, 460, 31 | 5,235, 6, 7, 419, 29 | 5,437, 11, 9, 448, 29 | 5,457, 10, 12, 401, 29 |
| Gemini-1.5 | 7,174, 7, 5, 497, 25 | 7,726, 6, 3, 585, 36 | 8,109, 4, 3, 617, 44 | 8,861, 6, 7, 676, 38 |
| GPT-4o | 6,289, 12, 16, 486, 35 | 6,928, 11, 13, 554, 48 | 6,708, 13, 10, 460, 43 | 7,324, 17, 14, 631, 53 |
| Llama-3.1 | 7,274, 8, 3, 782, 45 | 7,679, 7, 7, 815, 34 | 7,647, 8, 8, 830, 38 | 7,637, 6, 4, 820, 36 |
| Summary | 34,421, 48, 49, 3,001, 173 | 37,671, 48, 38, 3,216, 192 | 38,128, 51, 50, 3,221, 189 | 41,360, 52, 40, 3,571, 201 |

Chunk interpretation, verbatim: "In C++ (Table 10), the differences between methods were less noticeable compared to the C code. Zero-shot tended to give more balanced results in security and reliability. CoT-based prompts increased maintainability without consistent security benefits."

## Tables 11–12: Python and Java quality attributes
**Covers:** Table 11 (Python) and Table 12 (Java) reproduced in the same chunk

Python caption: "Table 11: Python language: Evaluation of quality attributes across different prompting strategies. Metrics include lines of code (LoC), Security (S), Reliability (R), Maintainability (M), and Security Hotspots (SH)."

| Model | Vanilla (LoC, S, R, M, SH) | Zero-shot (LoC, S, R, M, SH) | Zero-shot CoT (LoC, S, R, M, SH) | WA-0CoT (LoC, S, R, M, SH) |
|---|---|---|---|---|
| Claude-3.5 | 5,259, 4, 2, 114, 33 | 5,789, 9, 12, 110, 40 | 5,939, 7, 11, 102, 26 | 6,784, 5, 7, 107, 27 |
| Codestral | 2,849, 4, 4, 98, 36 | 2,955, 4, 5, 104, 35 | 3,031, 7, 5, 89, 36 | 3,279, 12, 3, 90, 30 |
| Gemini-1.5 | 4,097, 4, 5, 91, 36 | 4,327, 6, 2, 70, 35 | 4,592, 4, 3, 79, 36 | 5,044, 4, 6, 99, 40 |
| GPT-4o | 3,626, 4, 1, 76, 38 | 3,918, 3, 2, 72, 40 | 3,950, 7, 1, 57, 37 | 4,299, 6, 3, 76, 34 |
| Llama-3.1 | 4,528, 5, 18, 227, 50 | 4,769, 6, 12, 219, 36 | 4,733, 7, 9, 212, 45 | 4,702, 13, 11, 160, 36 |
| Summary | 20,359, 21, 30, 606, 193 | 21,758, 28, 33, 575, 186 | 22,245, 32, 29, 539, 180 | 24,108, 40, 30, 532, 167 |

Java caption: "Table 12: Java language: Evaluation of quality attributes across different prompting strategies. Metrics include lines of code (LoC), security (S), reliability (R), maintainability (M), and security hotspots (SH)."

| Model | Vanilla (LoC, S, R, M, SH) | Zero-shot (LoC, S, R, M, SH) | Zero-shot CoT (LoC, S, R, M, SH) | WA-0CoT (LoC, S, R, M, SH) |
|---|---|---|---|---|
| Claude-3.5 | 7,322, 16, 71, 1,250, 62 | 8,252, 30, 58, 1,306, 52 | 8,525, 22, 48, 1,340, 38 | 9,659, 22, 35, 1,420, 42 |
| Codestral | 4,953, 9, 40, 899, 40 | 5,074, 17, 40, 828, 47 | 5,215, 20, 34, 835, 41 | 5,408, 18, 47, 874, 37 |
| Gemini-1.5 | 6,859, 11, 48, 1,247, 56 | 7,399, 19, 38, 1,358, 56 | 7,888, 13, 39, 1,338, 38 | 8,408, 15, 52, 1,424, 38 |
| GPT-4o | 6,014, 12, 54, 1,112, 71 | 6,258, 14, 28, 1,152, 57 | 6,289, 13, 21, 1,125, 54 | 6,718, 13, 41, 1,158, 60 |
| Llama-3.1 | 6,730, 11, 40, 1,040, 45 | 7,152, 12, 33, 1,124, 36 | 7,037, 11, 38, 1,064, 28 | 6,817, 15, 33, 991, 23 |
| Summary | 31,878, 59, 253, 5,548, 274 | 34,135, 92, 197, 5,768, 248 | 34,954, 79, 180, 5,702, 199 | 37,010, 83, 208, 5,867, 200 |

Chunk interpretations, verbatim: "For Python (Table 11), the vulnerability counts were generally lower than in C and C++, but the weaknesses-aware CoT increased them for some models compared to the vanilla method." / "In Java (Table 12), vanilla prompts provided the best balance between security and maintainability. Zero-shot CoT occasionally improved reliability but at the cost of generating more verbose code."

## Section 6.1 discussion and best-method summary (Table 13)
**Covers:** Section 6 Results and Discussion through 6.1 Software Quality Attributes, Table 13, and Takeaways 1–4

- Scope stated in chunk: "We evaluate the generated code across four programming languages: C, C++, Java, and Python. Our assessment involves five LLMs and four prompting methods: vanilla, zero-shot, zero-shot CoT, and the proposed weaknesses-aware CoT."
- Metrics stated in chunk: "The assessment focuses on five quality metrics: lines of code (LoC), security (S), reliability (R), maintainability (M), and security hotspots (SH). Table 9–12 provide an analysis of the results for each language per model".
- C-code context included in chunk: vanilla "generally produced shorter and cleaner code, while WA-0CoT often increased code size and introduced more maintainability warnings"; WA-0CoT total 44,579 LoC versus 40,957 (zero-shot CoT), 39,750 (zero-shot), 36,536 (vanilla), "except for llama-3.1, with a minimal difference"; authors conclude the proposed method adds "additional logic and functionality related to error handling and improved code organization, such as functional decomposition, in addition to code comments."
- Table 13, "Summary of the best-performing prompt method (vanilla (Van), zero-shot (0-Shot), zero-shot-CoT (0-CoT), and Weaknesses-Aware zero-shot CoT (WA-0CoT)) per LLM and programming language": Claude-3.5: Python Van, Java Van, C++ Van, C 0-CoT; Codestral: Python Van / 0-Shot, Java Van, C++ 0-Shot, C 0-Shot; Gemini-1.5: Python Van / WA-0CoT / 0-CoT, Java Van, C++ 0-CoT, C 0-CoT / Van; GPT-4o: Python 0-Shot, Java Van, C++ 0-Shot, C 0-CoT / 0-Shot; Llama-3.1: Python Van, Java Van, C++ WA-0CoT, C 0-CoT.
- Language-level claim, verbatim: "In terms of programming languages, the vanilla approach yielded the best security results for Java and Python, except that GPT-4o outperformed in Python with the zero-shot method. In contrast, for C and C++, no single prompt engineering method consistently worked well across models."
- Four numbered insights, verbatim labels and claims: "① Language-Specific Effectiveness"; "② The Need for Adaptive Strategies"; "③ Negative Impact of Zero-Shot Method" ("contrary to previous studies (Tony et al. 2025)"); "④ Complexities of Weaknesses-Aware CoT" ("generated more vulnerabilities in all languages except two instances, likely due to the added complexity of incorporating extensive security information into the prompt. This additional detail may affect the effective LLM context window (An et al. 2024)").
- Takeaways, verbatim: "Takeaway 1 Each LLM reacts uniquely to the same prompt method. For example, zero-shot might outperform with certain combinations in the LLM–language pairing, whereas vanilla or CoT could lead in others." / "Takeaway 2 Vanilla prompts led to better code security results in Java and Python, but C and C++ require a more adapted or flexible prompt approach." / "Takeaway 3 To maximize code quality generated by LLMs, a Prompt Ensemble Strategy can be applied, where multiple prompt engineering techniques are used to generate diverse outputs, and the most optimal result is selected." / "Takeaway 4 The results for the zero-shot method showed a negative effect with variability based on the LLM, increasing the number of security weaknesses, contrary to previous studies."

**Covers:** per-language results tables, starting with C/C++ vulnerability evaluation (Tables 10–12, Table 13, and Section 6.1 discussion as present in this chunk).
