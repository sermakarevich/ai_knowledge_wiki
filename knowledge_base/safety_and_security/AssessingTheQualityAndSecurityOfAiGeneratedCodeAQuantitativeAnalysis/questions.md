---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Assessing the Quality and Security of AI-Generated Code: A Quantitative Analysis

### Q1. What was the study's scale, which five LLMs were tested, and what was its headline finding about functional versus quality performance?

> [!tip]- Answer
> > The study generated Java for 4,442 coding problems with Claude Sonnet 4, Claude 3.7 Sonnet, GPT-4o, Llama 3.2 90B, and OpenCoder 8B, analyzing each file with SonarQube. It found shared bugs, vulnerabilities, and code smells across all models, including hard-coded passwords and path traversal flaws. It found no direct correlation between Pass@1 functional pass rate and SonarQube issue counts, so benchmark scores do not indicate quality or security. See [[wiki/01-overview-and-key-findings|Overview and Key Findings]].

### Q2. How did the three-phase methodology work, and why does "passing" code still average 1.45–2.11 SonarQube issues per passing task?

> [!tip]- Answer
> > Each model generated compilable Java for all 4,442 tasks, functional Pass@1 was measured on the two MultiPL-E benchmarks, and every file was scanned with the SonarWay (~550 rules) profile for bugs, vulnerabilities, and code smells. Claude Sonnet 4 led on pass rate (77.04%) yet averaged 2.11 issues per passing task, while OpenCoder-8B trailed (60.43%) with 1.45 issues per passing task. The consistent ~90–93% smells / 5–8% bugs / ~2% vulnerabilities mix shows defects are systemic, not eliminated by functional correctness. See [[wiki/02-methodology-code-generation-and-static-analysis|Methodology: Code Generation and Static Analysis]].

### Q3. How do bug and vulnerability severities differ by model, and why do the vulnerability severities matter most?

> [!tip]- Answer
> > GPT-4o concentrates 74.63% of its bugs in MAJOR, Claude Sonnet 4 and Llama 3.2 90B lead in BLOCKER bugs (~14%), and OpenCoder-8B leads in CRITICAL bugs (12.05% vs 3–5% elsewhere). All models concentrate vulnerabilities in BLOCKER (56.03–70.73%) plus CRITICAL (22.76–28.45%) severities, with Llama 3.2 90B highest at 70.73% BLOCKER. Because most detected vulnerabilities are top-severity, every model's output needs security scanning before deployment. See [[wiki/03-bug-distribution-across-models|Bug Distribution Across Models]].

### Q4. Which code-smell sub-category dominates for the smaller open models, and what complementary scan does deprecated-API reuse require?

> [!tip]- Answer
> > Dead / Unused / Redundant code dominates for OpenCoder-8B (42.74%) and Llama 3.2 90B (34.82%), attributed to needing whole-project reference analysis beyond a limited context window. Deprecated / Obsolete API use (2.01–4.01% of smells) risks re-introducing libraries with known CVEs from stale training examples. Static analysis must therefore be complemented with Software Composition Analysis (SCA) of dependencies for known exploits. See [[wiki/03-bug-distribution-across-models|Bug Distribution Across Models]].

### Q5. Which bug classes dominate LLM-generated Java, and what non-local reasoning failure links them?

> [!tip]- Answer
> > Control-flow mistakes lead for GPT-4o (48.15%), Llama 3.2 90B (31.06%), and others; API contract violations skew toward OpenCoder-8B (19.35%) and Llama 3.2 90B (14.90%); exception-handling (11.60–16.75%) and resource-leak bugs (up to 15.07% for Claude Sonnet 4) persist across models. The common thread is missing non-local reasoning: path correctness across branches, error propagation and return-value semantics, library intent, and resource lifecycles spanning calls. Claude Sonnet 4 also stands out on concurrency bugs (9.81% vs 1–3% elsewhere). See [[wiki/04-analysis-of-bugs-in-generated-code|Analysis of Bugs in LLM-Generated Java]].

### Q6. What are the three dominant vulnerability classes, their hypothesized causes, and the study's stated mitigation?

> [!tip]- Answer
> > Path-traversal and injection dominates (about 34% each for Claude Sonnet 4 and GPT-4o) from missing taint-tracking of input to sink; hard-coded credentials peak in OpenCoder-8B (29.85%) and Llama 3.2 90B (23.58%) because password literals are not treated as semantically distinct; crypto misconfiguration (24.82% for Claude Sonnet 4) reproduces deprecated ciphers from training data. XXE, certificate-validation, JSON-injection, and unverified-JWT flaws similarly reflect missing multi-file or library-specific context. The study concludes prompt engineering alone is insufficient and requires rigorous SAST plus expert human review for sensitive code. See [[wiki/05-analysis-of-security-vulnerabilities|Analysis of Security Vulnerabilities]].

### Q7. What does the Claude 3.7 Sonnet to Claude Sonnet 4 case study show about RQ4, and what role does the paper assign to static analysis?

> [!tip]- Answer
> > The newer model raised pass rate (77.04% vs 72.46%) yet raised BLOCKER-bug share (13.71% vs 7.1%) and BLOCKER-vulnerability share (59.57% vs 56.03%), with over 92% smells and 2.11 issues per passed test persisting — so functional gains do not imply quality gains. Defect categories persist while their distribution evolves (e.g., more concurrency bugs), reflecting training-strategy shifts rather than resolution. SonarQube-style deterministic analysis plus CI/CD gating and SCA for deprecated dependencies is therefore the required safeguard bridging probabilistic generation and engineering standards. See [[wiki/06-persistence-and-evolution-of-defects|Persistence and Evolution of Underlying Issues]].

### Q8. What does Appendix A.1 Table 12 define, and which Sonar rules map to control-flow, resource-leak, and null-handling bugs?

> [!tip]- Answer
> > Appendix A.1 defines 12 bug categories mapping Sonar rules to failure modes: API contract violation, control-flow, exception handling, resource leak, concurrency, type-safety, pattern/regex, null/data-value, serialization, performance/structure, data structure, and Other. Control-flow mistakes map to java:S2189, S2583, S3923, and javabugs:S2190; resource leaks to java:S2095, S2116, S2886, S5164; null/data-value issues to java:S2259, S2789, S3655. The table lets readers trace each Table 10 bug share back to concrete detectable rules. See [[wiki/07-appendix-bug-categories-reference|Appendix A.1 Bug Categories Reference (Table 12)]].

### Q9. What kinds of prior work does the References section [1]–[23] cite, without adding new findings?

> [!tip]- Answer
> > The section lists only citations: LLM-for-code foundations such as Chen et al. 2021, Fan et al. 2023, and Dora et al. 2025; SonarQube docs plus CWE-798, CWE-22, CWE-611 and OWASP Top 10 entries; model cards for Claude 3.7 Sonnet, GPT-4o, and Llama 3.2 plus a Copilot update; and MultiPL-E, ComplexCodeEval, and OpenCoder benchmarks. It also cites McCabe complexity, Campbell cognitive complexity, Fowler refactoring, and technical-debt literature. It contributes no new numbers or argument beyond sourcing the paper's methods and framing. See [[wiki/08-references-and-related-work|References and Related Work]].

### Q10. (Evaluation) A team ships LLM-generated Java to production when MultiPL-E-style tests pass, skipping SAST and SCA — should they continue?

> [!tip]- Answer
> > No: passing tasks still averaged 1.45–2.11 SonarQube issues, vulnerabilities concentrated in BLOCKER plus CRITICAL severities, and the Claude case study showed higher pass rates coinciding with more severe defects. The paper treats these patterns as features of statistical-pattern replication rather than random errors, so tests alone hide reliability and security risk. They should gate merges on SonarQube SAST plus SCA for deprecated/CVE-bearing dependencies and expert review, especially for sensitive data paths. See [[wiki/06-persistence-and-evolution-of-defects|Persistence and Evolution of Underlying Issues]].
