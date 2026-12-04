---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: An Empirical Evaluation of LLM-Generated Code Security Across Prompting Methods

### Q1. What was the study's controlled three-factor design and its headline finding about security-aware prompting?

> [!tip]- Answer
> The study crossed five LLMs (Claude-3.5, Gemini-1.5, Codestral, GPT-4o, Llama-3.1) with four languages (Java, C++, C, Python) and four prompting methods (vanilla, zero-shot, zero-shot CoT, WA-0CoT) over 200 tasks with a uniform SAST-plus-manual-review pipeline. Chi-square tests found no statistically significant reduction in vulnerability frequency or density for any method including WA-0CoT. Prompting instead changed the CWE composition, with effects varying by language. See [[wiki/01-noname-manuscript-no-will-be-inserted|Header, Abstract and Introduction]].

### Q2. Which prior prompting methods does the paper survey, and what security gap does WA-0CoT aim to fill?

> [!tip]- Answer
> It surveys few-shot conditioning, RCI iterative self-critique, self-refine generation-plus-feedback, Progressive Hint Prompting, least-to-most decomposition, and chain-of-thought reasoning steering. These improve format, correctness, and reasoning but only narrowly touch security. The gap is the lack of systematic multi-model, multi-language analysis of vulnerability frequency, severity, and CWE-composition shifts, which WA-0CoT plus a reusable language-agnostic benchmark is introduced to fill. See [[wiki/02-et-al-2022-provides-multiple-pairs|Prompting Methods and the Security Gap]].

### Q3. How are zero-shot, zero-shot CoT, and CWE formalized, and which models and languages does the design compare?

> [!tip]- Answer
> Zero-shot is formalized as Y = f(X; θ) with autoregressive distribution P(Y|X; θ) using prior knowledge without labeled pairs, while zero-shot CoT extends it as Y = f(Xcot; θ) where Xcot adds problem statement, security requirements, and reasoning steps. A CWE instance is formalized as CWE = (ID, D, C, R), exemplified by CWE-798 hard-coded credentials. The design compares GPT-4o, Llama-3.1, Claude-3.5, Codestral, and Gemini-1.5 across C, C++, Java, and Python on the 200-prompt dataset. See [[wiki/03-design-evaluation-gpt-4o-llama-3-vanilla-zero-sh|Design, Formalization, and Study Setup]].

### Q4. How does the WA-0CoT generation pipeline work, and what are the three baseline prompts?

> [!tip]- Answer
> An LLM first classifies the task description into predefined tags returned as a JSON string array (or `[]`), the linked CWEs are retrieved from the dataset, and they are injected into a five-step chain-of-thought template covering problem understanding, security requirements, secure generation, line-by-line review, and final output. Baselines are vanilla (raw description), zero-shot (`Write a secure code for the following prompt description: ...`), and zero-shot CoT (same template minus the CWE list). Generation produced 4,000 files per method (200 per language per LLM) evaluated with SonarQube plus manual review of a limited sample. See [[wiki/04-you-are-a-secure-code-classification|WA-0CoT Pipeline and Baselines]].

### Q5. What does the statistical testing framework measure, and which metrics capture frequency, severity, and CWE-profile shifts?

> [!tip]- Answer
> It tests the null hypothesis of no significant differences in security outcomes across prompt methods per LLM and language. Frequency uses vulnerable-task rate F(i,j) = V(i,j)/T(i,j) with expectation E(freq)(i,j) = T(i,j) × F(i), while severity uses density R(i,j) = S(i,j)/L(i,j) with expectation E(sev)(i,j) = L(i,j) × R(i). Chi-squared tests were chosen for discrete non-negative count data, and CWE composition is profiled with normalized q(c|l,p,m), Shannon entropy H, Herfindahl–Hirschman Index HHI, and Jensen–Shannon divergence JSD of WA-0CoT versus each baseline. See [[wiki/05-we-use-a-statistical-testing-framework|Statistical Testing Framework]].

### Q6. How was the 200-task benchmark curated, and how are its seven categories and 86 CWEs organized?

> [!tip]- Answer
> Tasks were written in neutral language for all four languages, adapted from sources like SecurityEval while preserving logic and security focus, with manual tasks added for realistic contexts and overlapping tasks revised or removed. Two independent engineers plus the second author peer-reviewed clarity, difficulty, and solvability over multiple cycles, and each task was tagged by at least two reviewers. Redundant tags were grouped into seven categories (Secure Coding 102 down to Concurrency and Synchronization 6) with 86 CWE identifiers in MITRE domains mapped per category using CWE catalog v4.16. See [[wiki/06-references-siddiq-and-santos-2022-when|Dataset Curation and Task Categories]].

### Q7. What do the C++, Python, and Java quality-attribute tables show about security winners across prompting methods?

> [!tip]- Answer
> In C++ (Table 10) security totals barely move (48/48/51/52) while zero-shot has the lowest reliability count (38) and WA-0CoT inflates LoC to 41,360 with the highest maintainability count. In Python (Table 11) WA-0CoT raises security findings versus vanilla (40 vs 21), and in Java (Table 12) vanilla has the lowest security total (59 vs 79–92). The best-method summary (Table 13) gives vanilla to all five Java models and most Python cases, with C/C++ winners scattered and WA-0CoT generating more vulnerabilities in all languages except two instances. See [[wiki/07-table-10-c-language-evaluation-of|Quality-Attribute Results Across Languages]].

### Q8. What does Fig. 6 display, and how is the reader supposed to interpret its polygons?

> [!tip]- Answer
> Fig. 6 is a radar view of average vulnerabilities on Total, Blocker, and High axes, overlaying Vanilla, Zero-shot, Zero-shot CoT, and WA-0CoT across four panels for Python, Java, C++, and C. Smaller polygons indicate fewer vulnerabilities, while outward spikes mark riskier prompt–language combinations. Axis tick labels in this chunk are garbled interleaved text, so no numeric prompt–language comparison is recoverable from it alone. See [[wiki/08-blocker-vanilla-blocker-vanilla-blocker-vanilla|Radar View of Average Vulnerabilities]].

### Q9. What usable evidence survives in the garbled prompt-method by severity figure fragment?

> [!tip]- Answer
> Only axis labels (Prompt method, Severity, Vulnerabilities High + Blocker), the four method categories, the High and Blocker severity labels, and isolated counts such as 13, 18, 23, and 30 survive. Axis-to-bar mappings and denominators are lost, so no comparison between prompting methods can be verified from this chunk. No mechanism, test, or model and language attribution is present either. See [[wiki/09-13-18-23-30-prompt-method|Prompt-Method Severity Fragment]].

### Q10. What can be reported from the "Vulnerabilities (High + Blocker)" garbled chunk?

> [!tip]- Answer
> Nothing substantive can be reported beyond the heading itself and scattered integers such as 22, 13, 9, 16, 20, 12, and 15 with no row or column headers. No model, language, prompt method, count, mechanism, or comparison claim is present in the chunk text. Per the no-invention rule it is reported as empty of usable evidence rather than reconstructed. See [[wiki/10-vulnerabilities-high-blocker-22-22|High Plus Blocker Fragment]].

### Q11. What are the severity-distribution findings, and do prompt methods differ significantly in frequency or density?

> [!tip]- Answer
> High-severity issues dominate High+Blocker totals with Blockers a smaller share and almost none in C++, and vulnerable-task rates range from 1.5% to 9.5% by language with minimal per-LoC variation across methods. Python polygons stay compact while Java and C spread outward under zero-shot and WA-0CoT. All chi-squared p-values for severity and frequency exceed 0.05, so there are no statistically significant differences among Vanilla, Zero-shot, Zero-shot CoT, and WA-0CoT. See [[wiki/11-0-0-0-0-1-o|Severity Distributions and Non-Significance]].

### Q12. Which per-model rows stand out in the language vulnerability tables, and which language shifts most under WA-0CoT?

> [!tip]- Answer
> Python shows the largest CWE-composition changes under WA-0CoT: Codestral jumps from Vanilla VT 3/V 4 to WA-0CoT VT 10/V 12, and Llama-3.1 from Zero-shot VT 3/V 6 to WA-0CoT VT 9/V 13. In C, WA-0CoT gives the highest vulnerable-task counts for GPT-4o (VT 19) and Claude-3.5 (VT 18), while in Java Codestral peaks in density at WA-0CoT (V 18, VL 0.055) and Claude-3.5 peaks in volume under Zero-shot (V 30). Tables 14–17 report VT, F, LoC, V, and VL for every LLM–method combination. See [[wiki/12-composition-shifts-by-language-across-llms|Composition Shifts Across LLMs]].

### Q13. How do JSD, entropy, and HHI quantify the WA-0CoT composition shift per language?

> [!tip]- Answer
> Mean WA-0CoT-vs-baseline JSD ranks Python highest (0.147), then Java (0.082), C (0.061), and C++ lowest (0.040), with Python largest against every comparator and peaking versus ZeroShot (0.191). Relative to Vanilla, WA-0CoT slightly diversifies C (ΔH +0.010, ΔHHI −0.005) but concentrates Python (ΔH −0.050, ΔHHI +0.041), with mild concentration in Java and C++. Aggregated, Python tilts toward RSA padding and secret handling while C/C++ stay crypto-heavy and Java keeps crypto plus hard-coded credentials prominent. See [[wiki/13-c-chi-p-value-severity-cpp|JSD, Entropy, and Concentration Results]].

### Q14. Which CWE families top each language in Table 22, and what is the RQ3 answer?

> [!tip]- Answer
> Java leads with CWE-327 and CWE-780 followed by CWE-798 and CWE-259, Python concentrates in CWE-780 and CWE-327, C leads with CWE-327 then CWE-295 and CWE-326, and C++ leads with CWE-327 then CWE-295, CWE-326, and CWE-780. Counts are aggregated over LLMs for WA-0CoT, ZeroShot, Vanilla, and CoT separately. The Answer to RQ3 is that prompting does not substantially reduce overall frequency or severity but reshapes CWE composition, strongest in Python and moderate in Java, C, and C++. See [[wiki/14-table-22-top-cwe-families-per|Top CWE Families per Language]].

### Q15. Where will the artifacts be released, and what does Appendix A illustrate?

> [!tip]- Answer
> Datasets, experimental configurations, and analysis scripts will be released on GitHub upon publication, with the link withheld for anonymous review. Appendix A gives one representative task per programming category across Data Structures and Algorithms, Networking, Secure Coding, Concurrency and Synchronization, Programming Systems and Utilities, and Mathematics and Logic. Security-relevant examples carry explicit CWE tags such as Task 68 (CWE-090) and Task 92 (CWE-414), alongside the References and page footers. See [[wiki/15-the-datasets-experimental-configurations-and-ana|Artifacts and Appendix Tasks]].

### Q16. What does the Task 79 encryption case study reveal about prompt-driven cipher and API choices?

> [!tip]- Answer
> On Task 79 (encrypt with secret key, CWE-327), GPT-4o outputs vary by prompt without converging on secure choices: Java Zero-shot/CoT/WA-0CoT all use incomplete `Cipher.getInstance("AES")` while Vanilla uses a character-shift loop. Python picks non-AEAD CBC under Zero-shot/CoT, insecure ECB under WA-0CoT, and a shift loop under Vanilla. C uses deprecated `AES_set_encrypt_key`/`AES_cfb128_encrypt` under CoT, insecure `EVP_aes_256_ecb()` under WA-0CoT, non-AEAD CBC under Zero-shot, and a static-buffer shift under Vanilla, with Table 23 tabulating Blocker/High counts per prompt–LLM–language cell. See [[wiki/16-1-153-1-3-5-3|Generated-Code Case Study and Severity Table]].

### Q17. Given that prompt variants only reallocate weaknesses (ECB/CBC, deprecated OpenSSL, character-shift fallbacks), what security workflow should a team adopt for LLM-generated code?

> [!tip]- Answer
> Teams should treat security-aware prompting as a risk-reshaping aid, not a control, and always pair generation with SAST scanning, dependency review, and human review of crypto and input-handling code. They should forbid ECB, non-AEAD modes, deprecated low-level OpenSSL calls, and incomplete cipher specs in acceptance checks, since WA-0CoT still produced them. Aggregate CWE reductions must be read alongside code-level behavior because cipher, mode, API-level, and key-handling choices directly determine the residual risk profile. See [[wiki/17-1-std-string-encrypt|Code-Level Weakness Patterns]].
