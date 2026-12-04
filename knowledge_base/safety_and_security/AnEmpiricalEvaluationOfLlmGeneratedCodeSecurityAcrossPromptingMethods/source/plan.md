# Plan — An Empirical Evaluation of LLM-Generated Code Security Across Prompting Methods

Source: https://arxiv.org/abs/2605.24298 (kind: pdf)
Research dir: /Users/sergii/ai/knowledge/elisity/java_dc/research/AnEmpiricalEvaluationOfLlmGeneratedCodeSecurityAcrossPromptingMethods

| Chunk slug | Wiki page | Covers |
|---|---|---|
| 01-noname-manuscript-no-will-be-inserted | 01-noname-manuscript-no-will-be-inserted.md | Covers paper header/abstract framing: LLM code generation security trade-offs and WA-0CoT thesis. |
| 02-et-al-2022-provides-multiple-pairs | 02-et-al-2022-provides-multiple-pairs.md | Covers related work on prompting methods (zero/one/few-shot, RCI, self-refine, CoT). |
| 03-design-evaluation-gpt-4o-llama-3-vanilla-zero-sh | 03-design-evaluation-gpt-4o-llama-3-vanilla-zero-sh.md | Covers study design: models (GPT-4o, Llama-3.1, Claude-3.5, Codestral, Gemini-1.5), languages, prompt templates. |
| 04-you-are-a-secure-code-classification | 04-you-are-a-secure-code-classification.md | Covers WA-0CoT pipeline: task-description classification template and CWE retrieval. |
| 05-we-use-a-statistical-testing-framework | 05-we-use-a-statistical-testing-framework.md | Covers evaluation method: SonarQube quality gates plus chi-squared frequency/severity tests. |
| 06-references-siddiq-and-santos-2022-when | 06-references-siddiq-and-santos-2022-when.md | Covers dataset curation and secure-coding task categories used for generation. |
| 07-table-10-c-language-evaluation-of | 07-table-10-c-language-evaluation-of.md | Covers per-language results tables, starting with C/C++ vulnerability evaluation. |
| 08-blocker-vanilla-blocker-vanilla-blocker-vanilla | 08-blocker-vanilla-blocker-vanilla-blocker-vanilla.md | Covers severity breakdown (Blocker vs Vanilla and other prompt baselines). |
| 09-13-18-23-30-prompt-method | 09-13-18-23-30-prompt-method.md | Covers prompt-method comparison counts across models/languages. |
| 10-vulnerabilities-high-blocker-22-22 | 10-vulnerabilities-high-blocker-22-22.md | Covers High+Blocker vulnerability tallies and severity hotspots. |
| 11-0-0-0-0-1-o | 11-0-0-0-0-1-o.md | Covers detailed metric/appendix tables backing the frequency/density analysis. |
| 12-composition-shifts-by-language-across-llms | 12-composition-shifts-by-language-across-llms.md | Covers RQ3 finding: CWE composition shifts by language across LLMs. |
| 13-c-chi-p-value-severity-cpp | 13-c-chi-p-value-severity-cpp.md | Covers chi-squared/p-value severity results for C and C++ (RQ1/RQ2 non-significance). |
| 14-table-22-top-cwe-families-per | 14-table-22-top-cwe-families-per.md | Covers top CWE families per model/language/prompt condition. |
| 15-the-datasets-experimental-configurations-and-ana | 15-the-datasets-experimental-configurations-and-ana.md | Covers datasets, experimental configuration, and analysis setup/reproducibility notes. |
| 16-1-153-1-3-5-3 | 16-1-153-1-3-5-3.md | Covers example generated-code tasks/appendix samples (task-level cases). |
| 17-1-std-string-encrypt | 17-1-std-string-encrypt.md | Covers code-level example (encrypt routine) illustrating weakness patterns. |
