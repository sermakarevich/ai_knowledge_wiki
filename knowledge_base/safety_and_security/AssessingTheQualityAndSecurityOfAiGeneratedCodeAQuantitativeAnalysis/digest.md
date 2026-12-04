> [[index|Wiki]] | [[summary|Summary]]

# Assessing the Quality and Security of AI-Generated Code: A Quantitative Analysis — Digest

## 1. [[wiki/01-overview-and-key-findings|Overview and Key Findings]]

**In one sentence:** This study tests Java code from five LLMs on 4,442 coding problems with SonarQube static analysis and finds shared bugs, vulnerabilities, and code smells — including critical hard-coded passwords and path traversal flaws — with no direct correlation between functional Pass@1 and code quality/security, so LLM output requires verification before production use.

### Key points

- Evaluated five LLMs — Claude Sonnet 4, Claude 3.7 Sonnet, GPT-4o, Llama 3.2 90B, and OpenCoder 8B — by generating code for 4,442 Java problems and analyzing it with SonarQube.
- Although LLMs can generate functional code, they introduce bugs, security vulnerabilities, and code smells that are not isolated but appear as shared weaknesses from systemic limitations of current LLM code generation methods.
- Critically severe issues including hard-coded passwords and path traversal vulnerabilities were observed across multiple models.
- Found no direct correlation between functional performance (Pass@1 unit-test rate) and quality/security (number of SonarQube issues in benchmark solutions that passed functional tests), so benchmark score is not a good indicator of overall quality and security.
- States the goal is not to rank LLMs but to highlight shared weaknesses, supporting static analysis as a valuable instrument for detecting latent defects and a safeguard for organizations deploying AI in development.
- Context cited: AI assistants write an average of 46% of developer code, and programmers using AI assistants can produce less secure code while showing greater confidence in its security.
- Experiment controls: identical prompts to each model with temperature set to zero; functional pass rates evaluated using only the two MultiPL-E benchmarks while static analysis used all three sources.

## 2. [[wiki/02-methodology-code-generation-and-static-analysis|Methodology: Code Generation and Static Analysis]]

**In one sentence:** Five LLMs generated compilable Java for all 4,442 benchmark tasks and were evaluated by MultiPL-E Pass@1 plus SonarQube SonarWay (~550 rules), showing that even functionally passing code averages 1.45–2.11 static-analysis issues per passing task with a consistent ~90–93% code smells / 5–8% bugs / ~2% vulnerabilities split.

### Key points

- Three-phase methodology: (1) each of five LLMs prompted to generate compilable Java for all 4,442 problems, (2) functional evaluation via Pass@1 on the two MultiPL-E benchmarks, (3) cross-model static analysis of each Java file with SonarQube default SonarWay (~550 rules) for bugs, vulnerabilities, and code smells.
- Scale extremes: Claude Sonnet 4 produced the most code at 370,816 LOC with 81,667 cyclomatic and 47,649 cognitive complexity, while OpenCoder-8B produced the most concise at 120,288 LOC with 18,850 cyclomatic and 13,965 cognitive complexity.
- Comment density varied widely from 16.40% for Claude 3.7 Sonnet (56,459 comment lines) down to 4.40% for GPT-4o (9,692) and 5.10% for Claude Sonnet 4 (20,051).
- Functional leaders still carry defects: Claude Sonnet 4 had the highest pass rate at 77.04% but averaged 2.11 issues per passing task (7,225 issues), while OpenCoder-8B had the lowest pass rate at 60.43% but the lowest 1.45 issues per passing task (3,903 issues).
- Passing does not mean clean: every passing task still averaged 1.45 issues (OpenCoder-8B) to 1.77 (GPT-4o) to 2.11 (Claude Sonnet 4), so relying solely on functional benchmarks is insufficient and may hide maintainability/reliability risks.
- Issue density inverts the totals ranking: per KLOC, Claude Sonnet 4 is lowest at 19.48 and OpenCoder-8B highest at 32.45, showing a larger code volume can yield more total issues with comparatively reasonable per-line quality.
- Issue-type mix is systemic across models: ~90–93% code smells, 5–8% bugs, ~2% vulnerabilities, with per-KLOC bug density 1.14–2.05, vulnerability density 0.38–0.62, and smell density 17.96–29.84 — meaning all models produced all three defect types.

## 3. [[wiki/03-bug-distribution-across-models|Bug Distribution Across Models]]

**In one sentence:** Bug, code-smell, and vulnerability severities differ sharply by model — GPT-4o concentrates bugs in MAJOR (74.63%), Claude Sonnet 4 and Llama 3.2 90B lead in BLOCKER bugs (~14%), OpenCoder-8B leads in CRITICAL bugs (12.05%), and all models concentrate vulnerabilities in BLOCKER plus CRITICAL severities.

### Key points

- GPT-4o puts 74.63% of its bugs in MAJOR severity, far above the other models (49.00–61.93%), indicating a propensity to produce significant functional defects.
- Claude Sonnet 4 (13.71%) and Llama 3.2 90B (13.82%) have the highest BLOCKER-bug shares, defects that can prevent application functionality.
- OpenCoder-8B has 12.05% CRITICAL bugs versus 3.45–4.77% for the other four models, a markedly higher critical-bug rate.
- For code smells, most issues fall in MAJOR and MINOR, but Claude 3.7 Sonnet stands out with 12.96% CRITICAL code smells versus 5.36–8.89% elsewhere.
- Llama 3.2 90B (54.67% MINOR) and OpenCoder-8B (56.93% MINOR) carry the highest MINOR shares of code smells, implying less severe immediate maintainability impact.
- All models concentrate vulnerabilities in BLOCKER (56.03–70.73%) and CRITICAL (22.76–28.45%) severities, with Llama 3.2 90B highest at 70.73% BLOCKER.
- Dead / Unused / Redundant code dominates code smells for OpenCoder-8B (42.74%) and Llama 3.2 90B (34.82%), attributed to needing whole-project reference analysis beyond a limited context window.
- Deprecated / Obsolete API use (2.01–4.01% of code smells) risks re-introducing libraries with known CVEs, which the chunk says requires complementing static analysis with Software Composition Analysis (SCA).

## 4. [[wiki/04-analysis-of-bugs-in-generated-code|Analysis of Bugs in LLM-Generated Java]]

**In one sentence:** Although less frequent than code smells, bugs in LLM-generated Java are functional defects threatening stability and correctness, dominated by control-flow mistakes, exception-handling and resource-management failures, and API-contract violations whose mix varies sharply by model.

### Key points

- Bugs are framed as functional defects that "can lead to incorrect behavior, application crashes, or unexpected outcomes," detected by static analysis as risks to "application stability and correctness."
- Bugs are "numerically less frequent than code smells" but their "potential impact is often more immediate and severe."
- Control-flow mistakes are the top bug class for GPT-4o (48.15%), Llama 3.2 90B (31.06%), OpenCoder-8B (21.37%), Claude 3.7 Sonnet (23.62%), and Claude Sonnet 4 (14.83%), attributed to needing "deep, non-local path reasoning beyond pattern matching."
- API contract violations skew toward OpenCoder-8B (19.35%) and Llama 3.2 90B (14.90%), versus 8.64% for GPT-4o, linked to "analysis of error propagation across multiple code branches" and misunderstanding return-value semantics.
- Exception-handling bugs (11.60–16.75% across models) and resource-management/leak bugs (up to 15.07% for Claude Sonnet 4) reflect failures to grasp library intent and to track resource lifecycles across calls and paths.
- Claude Sonnet 4 stands out on concurrency/threading bugs (9.81% vs 1.26–2.82% for the other models) and type-safety/cast issues persist (6.82–12.97%), while null/data-value issues account for 5–9% across all models.

## 5. [[wiki/05-analysis-of-security-vulnerabilities|Analysis of Security Vulnerabilities]]

**In one sentence:** LLM-generated Java vulnerabilities stem from systemic failures in non-local taint analysis and semantic understanding of sensitive data, reproduced consistently across models from insecure training patterns, so prompt engineering alone is insufficient and rigorous SAST plus expert human review is essential for sensitive code.

### Key points

- Path-traversal and injection was dominant across all models, accounting for 34.04% of Claude Sonnet 4's vulnerabilities and 33.93% of GPT-4o's, because preventing them requires non-local taint-tracking from input source to sensitive sink.
- Hard-coded credentials were especially prevalent in Llama-family models at 29.85% of OpenCoder-8B's vulnerabilities and 23.58% of Llama 3.2 90B's, because constant password strings are not treated as semantically distinct from benign strings.
- Cryptography misconfiguration was a major weakness, exemplified by 24.82% of Claude Sonnet 4's vulnerabilities, reflecting reproduction of deprecated or weak ciphers and modes from training data.
- XXE, I/O error-handling, certificate-validation, JSON-injection, and unverified JWT signatures all reflect missing non-local or library-specific context, such as multi-file XML parser configuration and up-to-date SSL/TLS and JWT best practices.
- Concrete SonarQube examples confirm the pattern: java:S2095 resource leaks (54 Claude Sonnet 4, 25 GPT-4o, 50 Llama 3.2 90B), java:S6437 hard-coded passwords (20 Claude Sonnet 4, 20 GPT-4o, 29 Llama 3.2 90B), java:S3776 complexity (422 Claude 3.7 Sonnet, 112 GPT-4o), and java:S2094 empty classes (531 GPT-4o, 661 OpenCoder-8B).
- Newer-model gains in functional pass rate (77.04% Claude Sonnet 4 vs 72.46% Claude 3.7 Sonnet) coincided with higher severe-defect shares: BLOCKER bugs 13.71% vs 7.1% and BLOCKER vulnerabilities 59.57% vs 56.03%.
- The consistency of these flaws across diverse LLMs points to training data replicating insecure code as the most plausible origin and to challenges with foresight, planning, and non-local consequences rather than random errors.

## 6. [[wiki/06-persistence-and-evolution-of-defects|Persistence and Evolution of Underlying Issues]]

**In one sentence:** Defect categories persist across model versions with over 92% code smells and 2.11 issues per passed test for Claude 4, while the defect distribution evolves rather than shrinks, so benchmark gains do not mean better code quality and static analysis remains essential.

### Key points

- The general profile of issues in generated code is largely consistent across model versions, with code smells constituting the majority of flaws at over 92% for both models compared.
- Despite its higher benchmark score, the newer Claude 4 still generated 2.11 issues for every test it passed, showing improved functional performance does not necessarily improve all code quality attributes.
- Comparing model versions shows an evolving defect profile rather than a simple reduction of flaws, with general categories persisting but distribution shifting.
- The newer Claude 4 model produced a higher proportion of 'Concurrency / Threading' bugs, suggesting changes in training strategies cause code-generation challenges to evolve rather than be resolved.
- Progress in AI models is not uniform across quality attributes, and an increase in benchmark scores may paradoxically accompany more severe bugs and vulnerabilities.
- Static analysis as exemplified by SonarQube offers an automated and consistent safeguard by flagging known anti-patterns including resource management lapses and critical security vulnerabilities before they enter a codebase.
- Recurring detectable flaws include hardcoded credentials (rule java:S6437), unclosed streams as Blocker-level bugs (rule java:S2095), and high Cognitive Complexity (rule java:S3776) with 422 instances for Claude 3.7 Sonnet and 112 for GPT-4o.
- The study's central conclusion over 4,442 Java tasks across five LLMs is that LLMs are powerful but imperfect coding assistants whose output must be rigorously verified, with no correlation between functional performance and code quality.

## 7. [[wiki/07-appendix-bug-categories-reference|Appendix A.1 Bug Categories Reference (Table 12)]]

**In one sentence:** Appendix A.1 defines 12 bug categories mapping Sonar rules to failure modes — API contract violation, control-flow, exception handling, resource leak, concurrency, type-safety, pattern/regex, null/data-value, serialization, performance/structure, data structure, and Other.

### Key points

- Appendix A.1 presents Table 12: Bugs Categories and Sonar Rules, with columns for Bugs Categories, Description / Rule Examples, and Sonar Rules Assigned.
- API contract violation covers returns, parameters, types, ignored result, equals/hashcode mismatch, contract breaking, and incompatible use, assigned java:S1206, S1221, S2109, S2159, S2177, S2225, S4143, S6863, S7184, S899.
- Control-flow mistake covers always true/false, conditional blocks, unreachable code, logic error, and infinite/incorrect branching, assigned java:S2189, S2583, S3923, javabugs:S2190.
- Exception handling covers swallowing, suppressing, not propagating, and mishandling exceptions and finally, assigned java:S1143, S1163, S2142, S3551.
- Resource mgmt/leak covers unclosed resources, leaks, missed close, and incorrect freeing, assigned java:S2095, S2116, S2886, S5164; concurrency/threading covers broken synchronization, volatile misuse, thread-unsafe ops, double-checked locking, and param sync, assigned java:S2168, S2222, S2445, S3077, S3078.
- Null/data-value covers NPE, returns null, invalid/misused Optionals, misused null checks, and redundant null-substitute, assigned java:S2259, S2789, S3655; the remaining categories are Type-safety/casts, Pattern/regex, Serialization/Serializable, Performance/structure, Data structure, and Other for any bug not above.

## 8. [[wiki/08-references-and-related-work|References and Related Work]]

**In one sentence:** This chunk is the paper's References section (pp. 25–27), listing cited prior work [1]–[23] on LLM code evaluation, SonarQube/CWE/OWASP standards, evaluated models, benchmarks, and complexity and technical-debt foundations.

### Key points

- The chunk contains only references [1]–[23] on pages 25–27, with no new findings, numbers, or argument beyond the citations themselves.
- Foundational LLM-for-code citations include Chen et al. "Evaluating large language models trained on code" (2021, https://arxiv.org/abs/2107.03374) [1], Fan et al. "Large language models for software engineering: Survey and open problems" (2023) [13], and Dora et al. on hidden risks of LLM-generated web application code (2025) [12].
- Analysis and security standards cited are SonarSource SonarQube Cloud Documentation (2024) [2], CWE-798 hard-coded credentials [3], CWE-22 path traversal [5], CWE-611 XXE [22], and OWASP Top 10:2021 [21] plus A01 Broken Access Control [6], A05 Security Misconfiguration [23], and A07 Identification and Authentication Failures [4].
- Evaluated-model and tooling references name Anthropic Claude 3.7 Sonnet and Claude Code (Feb 2025) [7], GPT-4o System Card arXiv:2405.07124 (May 2024) [8], Meta Llama 3.2 model card for Llama-3.2-90B-Vision-Instruct (Sep 2024) [9], and GitHub Copilot update (Feb 2023, accessed Aug 7, 2025) [14].
- Benchmark references are Cassano et al. MultiPL-E in IEEE TSE vol. 49 no. 11 pp. 4836–4855 (2023) [15], Feng et al. ComplexCodeEval at ASE '24 pp. 1895–1906 (Oct. 2024) [16], and Huang et al. OpenCoder cookbook (2025) [17].
- Quality-measurement foundations cited are McCabe "A complexity measure" in IEEE TSE vol. SE-2 no. 4 pp. 308–320 (1976) [18], Campbell "Cognitive complexity" (SonarSource, 2018) [19], Fowler Refactoring (Addison-Wesley, 1999) [20], and Martini & Bosch on technical debt at TechDebt '15 pp. 1–8 (2015) [10] plus Behutiye et al. on technical debt in agile in J. Systems and Software vol. 217 p. 112166 (2024) [11].

## The argument in five moves

1. Five LLMs generate functionally plausible Java at scale (4,442 tasks, 60–77% Pass@1), so the study asks not whether models can solve tasks but how well they do so on quality and security.
2. SonarQube SonarWay analysis shows passing code is never clean (1.45–2.11 issues per passing task) with a strikingly uniform mix (~90–93% smells, 5–8% bugs, ~2% vulnerabilities), pointing to systemic rather than isolated weaknesses.
3. The defects are severe and patterned: MAJOR/BLOCKER/CRITICAL bugs, BLOCKER-plus-CRITICAL vulnerabilities, control-flow and API-contract bugs, path-traversal/injection, hard-coded credentials, and crypto misconfigurations rooted in missing non-local reasoning and insecure training patterns.
4. Newer and larger is not cleaner: Claude Sonnet 4 beats Claude 3.7 Sonnet on pass rate (77.04% vs 72.46%) yet doubles BLOCKER-bug share and raises BLOCKER-vulnerability share, proving functional benchmarks do not predict quality or security.
5. Therefore LLM output is not production-fit without verification: deterministic rule-based static analysis (plus SCA for deprecated/CVE-bearing dependencies), CI/CD gating, and expert human review are the required safeguard, since these defect patterns are features of the current generation paradigm.
