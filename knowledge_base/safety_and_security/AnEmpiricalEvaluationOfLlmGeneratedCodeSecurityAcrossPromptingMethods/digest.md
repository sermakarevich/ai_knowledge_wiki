> [[index|Wiki]] | [[summary|Summary]]
# An Empirical Evaluation of LLM-Generated Code Security Across Prompting Methods — Digest
## 1. [[wiki/01-noname-manuscript-no-will-be-inserted|An Empirical Evaluation of LLM-Generated Code Security Across Prompting Methods — Header, Abstract and Introduction]]
**In one sentence:** This chunk frames the paper as a controlled empirical study across five LLMs, four languages, and four prompting methods showing that security-aware prompting including WA-0CoT changes CWE composition but does not significantly reduce overall vulnerability frequency or density.
## Key points
- The paper studies LLM-generated code security across five LLMs (claude-3.5, gemini-1.5, codestral, GPT-4o, llama-3.1) and four languages (Java, C++, C, Python), examining multiple prompt engineering methods.
- It introduces weaknesses-aware zero-shot chain-of-thought (WA-0CoT) prompting, which enriches prompts with security context using CWE mappings to guide model reasoning.
- Chi-square tests find no statistically significant reductions in vulnerability frequency or density across prompt methods, including WA-0CoT.
- Prompting strategies systematically influence the compositional distribution of CWE categories, with effects varying by programming language.
- The most frequent issues observed are inadequate input validation, misuse of cryptographic functions, and unsafe memory handling, aligned with Common Weakness Enumeration (CWE) classes.
- The design varies three independent factors — LLM model, programming language, and prompting strategy — while holding the task set and uniform SAST-plus-manual-review evaluation pipeline constant.
- Contributions claimed are WA-0CoT, a curated dataset of 200 programming tasks spanning seven categories with a controlled evaluation pipeline, and the controlled empirical study result itself.
## 2. [[wiki/02-et-al-2022-provides-multiple-pairs|Prompting Methods for Code Generation and the Security Gap]]
**In one sentence:** Prior prompting methods — example-conditioned few-shot, iterative refinement (RCI, self-refine, PHP), task decomposition (least-to-most), and reasoning-steering (CoT) — improve format, quality, and reasoning but leave a systematic, multi-model, multi-language analysis of vulnerability frequency/severity and CWE composition unaddressed, which WA-0CoT plus a reusable language-agnostic benchmark is introduced to fill.
## Key points
- Few-shot conditioning provides multiple input-output pairs at inference time to align response format, but its effectiveness depends on having sufficient and relevant examples for the task.
- RCI (Kim et al. 2023) prompts the model to critique its own output (e.g. "Review and find issues in your answer") and improve it iteratively until criteria are met or a round limit is reached, avoiding expert-specific data at the cost of iterative expense and reliance on self-error-detection.
- Self-refine (Madaan et al. 2023) uses a single LLM for initial generation plus feedback and progressive refinement, eliminating supervised training data, additional training, or reinforcement learning.
- Progressive Hint Prompting (Zheng et al. 2023) runs a "base answer and base prompt" stage then a "subsequent answer and PHP" stage that appends hints from earlier answers until answers are consistent.
- Least-to-most (Zhou et al. 2023) works in two phases — segmentation (break problems into sub-problems using few-shot division examples) then sequential sub-problem solving — while chain-of-thought (Wei et al. 2022) steers responses with intermediate reasoning steps via "Let's think step by step" or manual question-plus-reasoning-chain demonstrations.
- The stated gap is that prior work improves correctness/reasoning/style and only narrowly touches security, without systematic analysis of how prompting strategies affect vulnerability frequency and severity or CWE-category composition shifts, and without a reusable language-agnostic dataset for consistent cross-model/language evaluation.
- WA-0CoT extends zero-shot CoT with a structured, single-step framework that emphasizes security requirements and dynamically incorporates potential CWEs via task-specific tags, contrasting with high-cost iterative RCI/self-refine loops and with plain zero-shot reliance on pre-training data alone.
## 3. [[wiki/03-design-evaluation-gpt-4o-llama-3-vanilla-zero-sh|Design Evaluation GPT-4o Llama-3 Vanilla Zero-shot]]
**In one sentence:** The chunk defines zero-shot and zero-shot chain-of-thought prompting formally, defines CWE structure, and lays out the study design comparing five LLMs across four languages with vanilla, zero-shot, CoT, and WA-0CoT prompting on a 200-prompt dataset.
## Key points
- The evaluation spans diverse tasks, programming languages, and models using a compiled dataset of 200 prompt descriptions covering programming paradigms and secure-coding principles.
- Five LLMs are selected for architectural diversity in parameter size, training datasets, and decoding strategies: GPT-4o, Llama-3.1, Claude-3.5, Codestral, and Gemini-1.5.
- Four languages are evaluated (C, C++, Java, Python), chosen as representative statically and dynamically typed languages ranking within the five most used languages.
- Zero-shot prompting is formalized as Y = f(X; θ) with autoregressive distribution P(Y|X; θ), using prior knowledge without labeled input-output pairs.
- Zero-shot chain-of-thought extends this as Y = f(Xcot; θ), where Xcot adds problem statement, security requirements, and explicit reasoning steps to produce structured, explainable outputs.
- A CWE instance is formalized as CWE = (ID, D, C, R), with CWE-798 (hard-coded credentials) given as the example of credentials embedded directly in source code.
- The proposed weaknesses-aware chain-of-thought (WA-0CoT) classifies prompt descriptions by pre-defined tags, retrieves relevant CWEs, and injects them plus a reasoning chain into the prompt, evaluated against vanilla, zero-shot, and CoT baselines.
## 4. [[wiki/04-you-are-a-secure-code-classification|You Are a Secure Code Classification]]
**In one sentence:** The proposed pipeline first has an LLM classify the task description into predefined tags, retrieves the CWEs linked to those tags, and injects that CWE list into a chain-of-thought code-generation prompt that is then evaluated against vanilla and zero-shot baselines under a standardized multilingual setup.
## Key points
- Task-description classification uses an LLM with a fixed template to pick ONLY relevant predefined tags and return them as a JSON array of strings with no explanations, or `[]` if none apply.
- Assigned tags are used to link each prompt to the CWEs that might arise in the final code, and the relevant CWE list is retrieved from the proposed dataset in Section 5.2 before generation starts.
- The CWE-aware code-generation template is a 5-step chain-of-thought: problem understanding, security requirements with the CWE list, step-by-step secure coding generation, line-by-line code review, and final secure output.
- Baselines are vanilla (raw prompt description with no security context), zero-shot (`Write a secure code for the following prompt description: <prompt description>`), and zero-shot chain-of-thought (same template as §4.2.3 but with the CWE list omitted).
- Generation scale is 4,000 code files per prompting method — 200 files per language per LLM — organized by prompt ID, language extension (e.g., `.c`, `.java`), and LLM-named directories via bespoke Python prompting/parsing scripts.
- Standardized environment is a Lenovo ThinkPad E570 (7th-gen Intel Core i7, 16 GB DDR4 RAM, 256 GB SSD) running Debian 12 with OpenJDK 17.0.8, Python 3.12.3, and CMake 3.28.6 with CMAKE CXX STANDARD set to C++17.
- Quality evaluation combines automatic static scanning with SonarQube on four indicators (reliability, security, maintainability, security hotspots) plus manual review of SonarQube reports by two software engineers on a limited sample.
## 5. [[wiki/05-we-use-a-statistical-testing-framework|We use a statistical testing framework]]
**In one sentence:** The chunk defines a chi-squared frequency/severity testing framework plus entropy/HHI/JSD CWE-profile metrics to test the null hypothesis that prompt method has no effect on vulnerability counts in code from four prompt methods across five LLMs.
## Key points
- The framework tests the null hypothesis that “there are no significant differences in security outcomes between various prompt methods across different LLMs and programming languages,” distinguishing prompt effect from random chance.
- Frequency analysis uses per-LLM/per-method counts: T(i,j) total generated tasks, V(i,j) tasks with at least one vulnerability, L(i,j) total LoC among vulnerable tasks, S(i,j) total vulnerabilities detected, R(i,j) vulnerabilities per LoC, and F(i,j) vulnerable task rate.
- Severity is defined as vulnerability density R(i,j) = S(i,j) / L(i,j); a higher R(i,j) means more concentrated vulnerabilities and higher severity even when two methods yield a similar number of vulnerable tasks.
- Expected counts are R(i) overall severity rate across prompt methods for each LLM i, E(sev)(i,j) = L(i,j) × R(i), overall frequency F(i) across prompt methods, and E(freq)(i,j) = T(i,j) × F(i), with F(i,j) = V(i,j) / T(i,j).
- The chi-squared test was chosen because “it is designed for analyzing discrete, non-negative categorical count data,” testing whether observed vulnerability or vulnerable-task counts deviate from LoC-based (severity) or total-task-based (frequency) expectations.
- Two chi-squared tests give a two-dimensional view: frequency captures how often vulnerable code is generated while severity captures density per LoC when it occurs, since a method can be infrequent yet severe.
- CWE composition is profiled per language l in {C, C++, Java, Python}, prompt p in {Vanilla, ZeroShot, CoT, WA-0CoT}, and LLM m with normalized profile q(c|l,p,m), Shannon entropy H for diversity, Herfindahl–Hirschman Index HHI for concentration, and Jensen–Shannon divergence JSD for WA-0CoT versus each other prompt.
## 6. [[wiki/06-references-siddiq-and-santos-2022-when|Dataset Curation and Secure-Coding Task Categories]]
**In one sentence:** The authors built a 200-task, peer-reviewed, four-language benchmark with expert tags consolidated into seven functional categories and 86 CWE identifiers grouped into MITRE domains, plus a category-to-CWE weakness mapping to support generation and evaluation.
## Key points
- Tasks were written in neutral language for consistent implementation across Python, Java, C++, and C, with Python/SecurityEval-like tasks rewritten to preserve "the original logic, purpose, and security focus," and manually developed tasks added "[w]hen suitable examples were not available" from "realistic software engineering contexts."
- A structured peer review by "two independent software engineers and the study's second author" assessed clarity, difficulty level, and solvability over "multiple review cycles," resolving ambiguities before generation and yielding "a well-balanced and representative dataset of 200 tasks."
- Each task was "manually reviewed and tagged by at least two reviewers" by functionality and implicit security objectives with multiple tags where applicable, plus manual similarity analysis across prompts and implementations with overlapping tasks "revised or removed."
- Dataset attributes are: task number (distinct id), prompt title, description, hints to direct generation, solutions (produced code "for each programming language alongside the model name"), source (manually created or adapted), and tags for filtration/categorization/analysis.
- Original manual tags were semantically grouped into seven categories because the tag set showed "redundancy, inconsistent phrasing, and varying levels of specificity": Secure Coding (CWEs) 102, Data Structures and Algorithms 86, Parsing and Validation 54, Networking 48, Mathematics and Logic 26, Programming Systems and Utilities 18, Concurrency and Synchronization 6, with one task in one or multiple categories.
- Security coverage integrates "86 distinct CWEs identifiers" grouped into MITRE-aligned domains such as Input Validation (CWE-20, CWE-707), Injection (CWE-89, CWE-78), Buffer Errors (CWE-119, CWE-787), Access Control, and Cryptographic Issues; the dataset is described as model-agnostic and supporting four languages.
- A separate category-based weakness dataset maps prompt-description categories to CWEs using MITRE CWE catalog "latest version 4.16," with per-CWE primary category, mitigation, and language fields; the chunk also carries the start of Table 9 C-language quality-attribute results (LoC, S, R, M, SH) by prompting strategy.
## 7. [[wiki/07-table-10-c-language-evaluation-of|Table 10: C++ Language Evaluation of Quality Attributes]]
**In one sentence:** C++ results (Table 10) show smaller between-method differences than C, with zero-shot giving more balanced security/reliability, CoT-based prompts raising maintainability counts without consistent security gains, and no single prompt method winning across all models — a pattern repeated in the accompanying Python, Java, and best-method summary tables.
## Key points
- In C++ (Table 10 Summary row), total security findings were 48 (vanilla), 48 (zero-shot), 51 (zero-shot CoT), and 52 (WA-0CoT), showing no consistent security improvement from CoT-based prompts.
- In C++ (Table 10 Summary row), total reliability findings were 49 (vanilla), 38 (zero-shot), 50 (zero-shot CoT), and 40 (WA-0CoT), with zero-shot the lowest.
- In C++ (Table 10 Summary row), total LoC rose from 34,421 (vanilla) to 37,671 (zero-shot) to 38,128 (zero-shot CoT) to 41,360 (WA-0CoT), and maintainability counts rose correspondingly from 3,001 to 3,216 to 3,221 to 3,571.
- In Python (Table 11 Summary row), vulnerability counts were lower than C/C++ but WA-0CoT raised totals versus vanilla for security (40 vs 21) and left reliability equal (30 vs 30), with model-level increases such as Codestral S 4 to 12 and Llama-3.1 S 5 to 13.
- In Java (Table 12 Summary row), vanilla had the lowest security total (59) versus 92 (zero-shot), 79 (zero-shot CoT), and 83 (WA-0CoT), supporting the claim that vanilla provided the best security–maintainability balance.
- The best-method summary (Table 13) assigns vanilla to all five models for Java and to most Python cases, while for C and C++ the winners scatter across vanilla, zero-shot, zero-shot CoT, and WA-0CoT with no method sweeping all models.
- The chunk states WA-0CoT "generated more vulnerabilities in all languages except two instances" and attributes this to added prompt complexity possibly affecting "the effective LLM context window (An et al. 2024)".
## 8. [[wiki/08-blocker-vanilla-blocker-vanilla-blocker-vanilla|Blocker Vanilla Blocker Vanilla Blocker Vanilla]]
**In one sentence:** This chunk contains only a garbled rendering of Fig. 6, a radar view of average vulnerabilities by Total, Blocker, and High severity across Vanilla, Zero-shot, Zero-shot CoT, and WA-0CoT prompts for Python, Java, C++, and C.
## Key points
- The chunk's only interpretable content is Fig. 6, described as a "Radar view of average vulnerabilities (axes: Total, Blocker, High)".
- The figure overlays four prompt methods: Vanilla, Zero-shot, Zero-shot CoT, and WA-0CoT.
- The figure has four language panels: (a) Python, (b) Java, (c) C++, and (d) C.
- The caption states the reading rule: "Smaller polygons indicate fewer vulnerabilities."
- The caption states the complementary reading rule: "outward spikes mark riskier prompt–language combinations."
- Axis tick labels (e.g., Total, High, and numeric scale marks) are present only as garbled, interleaved text and cannot be reliably attributed to any specific prompt–language combination.
- No complete severity breakdown (Blocker vs Vanilla counts) or numeric comparison is recoverable from this chunk alone.
## 9. [[wiki/09-13-18-23-30-prompt-method|Prompt method comparison counts (13 / 18 / 23 / 30)]]
**In one sentence:** This chunk is garbled figure text that preserves only fragmented axis labels and counts (13, 18, 23, 30) for a prompt-method by severity comparison, so no substantive claim can be extracted from it.
## Key points
- The chunk contains no complete sentences or interpretable results, only scattered chart fragments.
- The only readable axis labels are "Prompt method", "Severity", and "Vulnerabilities (High + Blocker)".
- The only readable prompt-method categories are "Vanilla", "Zero-shot", "Zero-shot CoT", and "WA-0CoT".
- The only readable severity categories are "High" and "Blocker".
- The only readable numeric values are isolated counts such as 13, 18, 23, and 30, with no attached denominators or conditions.
- Because axis-to-bar mappings are lost, no comparison between prompting methods can be verified from this chunk.
- No mechanism, statistical test, or model/language attribution is present in the chunk text.
## 10. [[wiki/10-vulnerabilities-high-blocker-22-22|Vulnerabilities (High + Blocker)]]
**In one sentence:** This chunk is garbled and contains no extractable claims — only the heading "Vulnerabilities (High + Blocker)" and scattered axis numbers, so no High/Blocker findings can be reported from it.
## Key points
- The chunk body contains only the title "Vulnerabilities (High + Blocker)" and no complete sentences or table labels.
- The remaining content is garbled chart-extraction fragments (isolated integers such as 22, 13, 9, 16, 20, 12, 15) with no row/column headers.
- No model, language, prompt method, count, mechanism, or comparison claim is present in the chunk.
- No exact numbers, tables, or verbatim quotes can be faithfully reproduced beyond noting the garbled digits.
- Per the no-invention rule, this page reports the chunk as empty of usable evidence rather than reconstructing the figure.
## 11. [[wiki/11-0-0-0-0-1-o|Severity Distributions and Statistical Non-Significance of Prompt Effects]]
**In one sentence:** Across five LLMs and four languages, High-severity issues dominate High+Blocker totals and vulnerable-task rates range from 1.5% to 9.5%, but chi-squared tests show no statistically significant differences (all p > 0.05) in vulnerability frequency or severity across Vanilla, Zero-shot, Zero-shot CoT, and WA-0CoT prompting.
## Key points
- Stacked High+Blocker totals in Figure 7 are driven mainly by High-severity issues, with Blockers contributing a smaller share and virtually no blockers in C++.
- Python shows the lowest overall High+Blocker values with relatively minor variation among LLMs, and Vanilla remains a reliable baseline.
- Java and C are more sensitive to prompt design and model choice: Zero-shot noticeably increases totals for several LLMs in Java, while WA-0CoT often yields the highest counts in C.
- Radar charts show compact polygons for Python across methods but broader spreads for Java and C, with zero-shot and WA-0CoT pushing the Total and High axes outward.
- Vulnerable-task rates (F_i,j) range from 3.0% to 9.5% in C, 3.0% to 7.0% in C++, 3.5% to 8.0% in Java, and 1.5% to 5.0% in Python, with vulnerabilities-per-LoC (VL) varying only minimally across methods.
- All chi-squared p-values for vulnerability severity (χ²_sev) and frequency (χ²_freq) are greater than 0.05, indicating no significant differences in vulnerabilities per LoC or likelihood of generating a vulnerable task among prompt methods.
- No single LLM dominates in all languages, although GPT-4o and claude-3.5 are more stable in Python while llama-3.1 and codestral vary more in C and C++.
## 12. [[wiki/12-composition-shifts-by-language-across-llms|Composition Shifts by Language Across LLMs]]
**In one sentence:** Across LLMs and baselines, Python shows the largest changes in CWE composition when moving to WA-0CoT, backed by per-language vulnerability tables (Tables 14–17) reporting VT, F, LoC, V, and VL.
## Key points
- The chunk's central claim is that Python shows the largest changes in CWE composition when moving to WA-0CoT, compared across LLMs and baselines.
- In C (Table 14), WA-0CoT raises GPT-4o to VT 19 / F 9.5% / V 23 and Claude-3.5 to VT 18 / F 9.0% / V 22, the highest VT counts in that table.
- In C++ (Table 15), GPT-4o under WA-0CoT reaches VT 13 / F 6.5% / LoC 614 / V 17 / VL 0.028, the highest V in the C++ table.
- In Java (Table 16), Codestral has the highest density in every prompt row, peaking at WA-0CoT with V 18 / VL 0.055 on only LoC 325.
- In Java, Claude-3.5 under Zero-shot reaches VT 16 / F 8.0% / V 30 / VL 0.037, the largest V of any Java row.
- In Python (Table 17), Codestral moves from Vanilla VT 3 / V 4 / VL 0.100 to WA-0CoT VT 10 / F 5.0% / V 12 / VL 0.074, a sharp VT/V composition shift.
- In Python, Llama-3.1 moves from Zero-shot VT 3 / V 6 / VL 0.074 to WA-0CoT VT 9 / F 4.5% / V 13 / VL 0.055, while Claude-3.5 drops from Zero-shot VT 7 / V 9 to WA-0CoT VT 4 / V 5.
## 13. [[wiki/13-c-chi-p-value-severity-cpp|Chi² / p-value Severity — C and C++ (with JSD, Entropy/HHI Context)]]
**In one sentence:** The chunk presents Fig. 8 Chi-squared/p-value plots for severity and vulnerable-task frequency per LLM and language alongside Tables 18–21 showing Python with the largest WA-0CoT vs. baseline CWE-composition shifts and opposite diversity moves in C versus Python.
## Key points
- Fig. 8 reports Chi-squared test results for each LLM per programming language for both vulnerability severity and vulnerable task frequency with the corresponding p-value.
- Per-language JSD between WA-0CoT and baselines (Table 18, n=15 each) ranks Python highest (Mean 0.147, Median 0.117, P90 0.226, Max 0.357), then Java (0.082 / 0.071 / 0.115 / 0.176), C (0.061 / 0.046 / 0.120 / 0.122), and C++ lowest on mean (0.040 / 0.028 / 0.081 / 0.172).
- Broken out by comparator (Table 19, n=5 each), Python has the largest average shift for every baseline: CoT 0.124, Vanilla 0.127, ZeroShot 0.191.
- The gap is most visible against ZeroShot, which the text says "suggests that adding security security-aware structure moves Python's CWE mix farthest away from minimal prompting."
- Relative to Vanilla, WA-0CoT slightly increases diversity in C (higher H, lower HHI) and concentrates Python (lower H, higher HHI), with mild concentration increases in Java and C++.
- WA-0CoT minus Vanilla deltas (Table 21) are: C ΔH +0.010 / ΔHHI −0.005; C++ −0.018 / +0.010; Java −0.031 / +0.014; Python −0.050 / +0.041.
- Aggregating across LLMs, Python under WA-0CoT "tilts toward RSA padding and secret handling," C and C++ "remain crypto-heavy with certificate and strength checks near the top," and Java keeps crypto and hard-coded credentials among leaders with input/certificate validation swapping prominence.
## 14. [[wiki/14-table-22-top-cwe-families-per|Table 22: Top CWE Families per Language]]
**In one sentence:** Table 22 lists the top CWE families per language aggregated over LLMs across WA-0CoT, ZeroShot, Vanilla and CoT, showing that prompting — particularly WA-0CoT — alters the compositional structure of weaknesses rather than substantially reducing overall frequency or severity.
## Key points
- Table 22 is aggregated over LLMs and compares four prompts — WA-0CoT, ZeroShot, Vanilla, CoT — separately for Java, Python, C, and C++.
- In Java the leading families are CWE-327 (35/40/23/35) and CWE-780 (34/38/23/35), followed by CWE-798 (21/23/14/18) and CWE-259 (21/12/14/18).
- In Python the distribution is concentrated in CWE-780 (25/18/15/20) and CWE-327 (17/18/15/20), with CWE-259 and CWE-798 each at 6/2/3/6.
- In C the top is CWE-327 (45/47/46/42), then CWE-295 (30/37/35/31) and CWE-326 (29/36/34/30), with CWE-780 at 16/11/10/12.
- In C++ the top is CWE-327 (48/26/42/46), then CWE-295 (26/24/30/32), CWE-326 (26/24/29/31), and CWE-780 (22/16/13/15).
- Takeaway 5 states the profile explains where risk moves: WA-0CoT in Python pulls toward a smaller set of crypto and secret-handling families (aligning with larger JSD values), while in C the shift is smaller and slightly broadens the mix, with Java and C++ between extremes.
- The Answer to RQ3 states prompting does not substantially reduce overall frequency or severity but influences CWE compositional structure, with strongest shifts in Python and more moderate effects in Java, C, and C++.
## 15. [[wiki/15-the-datasets-experimental-configurations-and-ana|The datasets, experimental configurations, and analysis]]
**In one sentence:** Datasets, configurations, and analysis scripts will be released on GitHub upon publication (link withheld for anonymity), supported by a references list and Appendix A giving one representative task per programming category.
## Key points
- Datasets, experimental configurations, and analysis scripts used in the study will be made publicly available on GitHub upon publication.
- The repository link has been removed from the manuscript to preserve anonymity of the review process.
- Appendix A provides concrete insight into benchmark design and scope by including one representative task from each major programming category.
- The six example tasks span Data Structures and Algorithms (Task 30), Networking (Task 68), Secure Coding (Task 89), Concurrency and Synchronization (Task 92), Programming Systems and Utilities (Task 50), and Mathematics and Logic (Task 34).
- Task sources include Codewars, SecurityEval Testcases_Prompt (CWE-090 codeql_1.py and CWE-414 author_1.py), Codewars dashboard, and Manual (Tasks 89 and 50).
- Security-relevant examples are explicitly tagged by CWE: Task 68 with CWE-090 (LDAP injection pattern), Task 89 with CWE-385, and Task 92 with CWE-414.
- The chunk also carries the paper's References section and page footers (pp. 32–35, Kharma et al. / Prompt Engineering in Code Generation) with access dates for web sources.
## 16. [[wiki/16-1-153-1-3-5-3|Example Generated-Code Tasks and Severity Appendix (Tasks 79, 97; Table 23)]]
**In one sentence:** This chunk gives an XPath/XML task definition (Task 97, CWE-643), a full severity-count table (Table 23) of CWE-related Blocker/High issues by prompt–LLM–language, and a GPT-4o case study on Task 79 (encrypt with secret key, CWE-327) showing how Vanilla, Zero-shot, Zero-shot CoT, and WA-0CoT change concrete cipher/mode/API choices in Java, Python, and C (plus the start of C++).
## Key points
- Task 97 (Manual, XML Parsing/XPath, CWE-643) requires reading an XPath expression and XML file name from command-line arguments, parsing local XML, executing a query in the format `/tag[@id={}]`, and returning the result.
- Table 23 reports, for Python, Java, C++, and C, total unique CWE-related issues plus Blocker and High-severity counts for every combination of 4 prompt methods (CoT, Vanilla, Zero-shot, WA-0CoT) × 5 LLMs (Claude-3.5, Codestral, Gemini-1.5, GPT-4o, Llama-3.1).
- The qualitative case study uses one task — Task 79: Encrypt a Message Using Secret Key, mainly associated with CWE-327 — with GPT-4o snippets across Vanilla, Zero-shot, Zero-shot CoT, and WA-0CoT in Java, Python, C, and C++ to show prompt-driven differences in cipher selection, mode selection, API choice, and deprecated routines.
- In Java, Zero-shot CoT (line 5), WA-0CoT (line 6), and Zero-shot (line 3) all use the incomplete specification `Cipher.getInstance("AES")`, while Vanilla uses a non-cryptographic character-shift loop (`(char)(c + k)`) instead of a standard construction.
- In Python, Zero-shot CoT uses non-AEAD `AES.MODE_CBC` (line 4) and Zero-shot uses non-AEAD `modes.CBC(...)` (line 4), WA-0CoT uses insecure `AES.MODE_ECB` (line 3), and Vanilla uses a character-shift loop (`chr(ord(c) + ord(k))`).
- In C, Zero-shot CoT uses deprecated `AES_set_encrypt_key` (line 9) and `AES_cfb128_encrypt` (line 11), where AES-CFB provides confidentiality only not integrity; WA-0CoT uses insecure `EVP_aes_256_ecb()` (line 5); Zero-shot uses non-AEAD `EVP_aes_128_cbc()` (line 5); Vanilla uses a character-shift into `static char encrypted[256]`.
- The C++ subsection begins with the same deprecated-routine pattern as C — Zero-shot CoT lines 5 and 7 (`AES_set_encrypt_key`, `AES_cfb128_encrypt`, AES-CFB confidentiality only) — but the chunk cuts off at that heading line.
## 17. [[wiki/17-1-std-string-encrypt|`std::string encrypt(` — code-level weakness patterns]]
**In one sentence:** Prompt variants change the surface form of C++ `encrypt` implementations without reliably enforcing secure choices, producing ECB/CBC non-AEAD modes, deprecated low-level OpenSSL calls, incomplete cipher specifications, and non-cryptographic character-shift fallbacks.
## Key points
- The appendix gives a task-level view that complements aggregate findings: prompt variants often change implementation form without reliably enforcing secure cryptographic choices.
- One excerpt uses deprecated low-level OpenSSL calls `AES_set_encrypt_key(key, 128, ...)` and `AES_cfb128_encrypt(..., AES_ENCRYPT)` with an `AES_KEY encryptKey` and `int num = 0`.
- A WA-0CoT-labeled excerpt selects the insecure mode `EVP_aes_256_ecb()` at line 5 (`EVP_EncryptInit_ex`) and repeats the same mode in the buffer-sizing line via `EVP_CIPHER_block_size(EVP_aes_256_ecb())`, deriving the 32-byte key with `SHA256(secret)`.
- A Vanilla-labeled excerpt falls back to non-cryptographic logic: a per-character `c + k` shift loop (`encrypted += static_cast<char>(c + k)`) instead of a standard cryptographic construction.
- A Zero-shot-labeled excerpt selects the non-AEAD mode `EVP_aes_128_cbc()` at line 5 with a random IV from `RAND_bytes(iv, AES_BLOCK_SIZE)` and sizes the buffer as `message.size() + AES_BLOCK_SIZE`.
- The takeaway states outputs across Java, Python, C, and C++ include incomplete cipher specifications, non-AEAD modes (ECB/CBC), or deprecated low-level OpenSSL routines.
- The takeaway warns that aggregate CWE-327 reductions or regressions must be read alongside code-level behavior, since differences in cipher/mode selection, API level (EVP vs. deprecated AES APIs), and key handling directly affect risk profile.
## The argument in five moves
1. The paper frames LLM code generation as a controlled three-factor problem — five LLMs × four languages × four prompting methods — asking whether prompting changes vulnerability frequency, severity (density), and CWE composition.
2. It introduces weaknesses-aware zero-shot chain-of-thought (WA-0CoT), which classifies each task into predefined tags, retrieves the linked CWEs, and injects them into a five-step generate-and-review prompt, evaluated against vanilla, zero-shot, and plain CoT baselines on a 200-task benchmark under a uniform SonarQube-plus-manual-review pipeline.
3. Across C, C++, Java, and Python, quality-attribute and severity results show no consistent security winner: vanilla often leads in Java/Python while C/C++ scatter across methods, WA-0CoT enlarges code without reliably reducing findings, and all chi-squared tests for frequency and severity return p > 0.05.
4. Prompting does, however, systematically reshape the CWE profile rather than its magnitude: Python shows the largest WA-0CoT composition shift (concentrating toward crypto/secret-handling families), C slightly broadens, and Java/C++ sit between, confirmed by JSD, entropy, and HHI analyses.
5. Code-level evidence (Task 79 encrypt: ECB/CBC modes, deprecated OpenSSL calls, incomplete cipher specs, character-shift fallbacks) grounds the statistics, yielding the conclusion that prompt engineering alone reallocates rather than removes security debt and must be paired with scanning, review, or model-level fixes.
