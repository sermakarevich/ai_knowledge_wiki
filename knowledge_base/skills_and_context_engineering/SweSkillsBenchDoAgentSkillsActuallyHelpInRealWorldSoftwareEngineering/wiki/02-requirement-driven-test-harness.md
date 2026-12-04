> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Requirement-driven Test Harness
**In one sentence:** The chunk proposes a requirement-driven harness that translates each SWE requirement into deterministic executable tests under with-skill and without-skill conditions, reports limited average skill gains with domain-specific exceptions, and positions itself as the first SWE-exclusive skill benchmark with fixed-commit repositories and execution-based verification.
## Key points
- The harness translates each SWE requirement into executable test cases and deterministically verifies fulfillment under both with-skill and without-skill conditions.
- Skill injection yields limited marginal gains: 39 of 49 skills produce ∆P = 0, with an average pass-rate improvement of only +1.2%.
- Token overhead is decoupled from correctness: even among zero-delta skills, the token overhead ratio ρ ranges from −78% to +451%, reshaping reasoning paths without improving outcomes.
- A subset of 7 skills encoding specialized procedural knowledge — financial risk formulas, cloud-native traffic management, and GitLab CI patterns — delivers meaningful gains up to +30%.
- Three skills produce negative deltas up to −10% when version-specific conventions conflict with the target project's framework, showing structural context-interference risk.
- SWE-related benchmarks cited (SWE-Bench Verified with 500 instances from 12 Python repositories, TerminalBench with 200 containerized CLI tasks, HumanEval with 164 hand-crafted challenges) do not isolate the marginal benefit of injecting procedural skill documents.
- SkillsBench compares agent performance across skill conditions but is not SWE-specific and is not built around requirement satisfaction in repository-grounded workflows; this work claims to be the first benchmark evaluating agent skills in software engineering via fixed-commit repositories, explicit requirements, and deterministic execution-based verification.
---
## Requirement-driven test harness
**Covers:** bullet "Requirement-driven test harness. We design"

> "We design an automated unit-testing mechanism that translates each SWE requirement into executable test cases, deterministically verifying whether the specified requirement is fulfilled under both with-skill and without-skill conditions."

## Empirical findings
**Covers:** bullet "Empirical findings"

1. "Skill injection yields limited marginal gains: 39 of 49 skills produce ∆P = 0, and the average pass-rate improvement is a modest +1.2%."
2. "Token overhead is decoupled from correctness: even among skills with zero delta, the token overhead ratio ρ ranges from −78% to +451%, indicating that skills reshape the agent's reasoning path without necessarily improving outcomes."
3. "A small subset of 7 skills encoding specialized procedural knowledge—financial risk formulas, cloud-native traffic management, and GitLab CI patterns—delivers meaningful gains up to +30%."
4. "Three skills produce negative deltas (up to −10%) when their version-specific conventions conflict with the target project's framework, demonstrating that skill injection carries a structural risk of context interference."
5. Synthesis claim verbatim: "These results establish that SWE skill utility is highly domain-specific and context-dependent, favoring targeted skill design over blanket adoption."

## Related Benchmarks & Datasets
**Covers:** Section 2

The chunk states: "We organize related work into two threads: SWE- and Skill-related benchmarks. Generally, SWE-related benchmarks does not include skills in their evaluation, Skill-related benchmarks does focus on SWE tasks. To the best of our knowledge, we are the first benchmark to evaluate agent skills in software engineering. Table 1 summarizes the key differences." Table 1 itself is not present in the chunk text.

SWE-related Benchmarks:
- Divided into "SWE real-world benchmarks and code generation benchmarks."
- "SWE real-world benchmarks focus on realistic, project-level software engineering tasks with execution-based verification."
- "SWE-Bench Verified [1] is a human-validated subset of 500 instances from SWE-Bench, drawn from 12 Python repositories and evaluated via fail-to-pass tests."
- "TerminalBench [10] evaluates agents on 200 realistic CLI tasks in containerized environments and provides methodological inspiration for our evaluation setup."
- Limitation: "these benchmarks do not isolate the marginal benefit of injecting procedural skill documents."
- "Code generation benchmarks, in contrast, mainly evaluate models on self-contained coding problems (often algorithmic or snippet-level) without full project context."
- "HumanEval [11] comprises 164 hand-crafted programming challenges at the function level, and therefore does not capture multi-file reasoning, dependency management, or end-to-end SWE workflows."

Skills Benchmarks:
- "SkillsBench [9] takes an important first step toward benchmarking skills as first-class artifacts by comparing agent performance across different skill conditions."
- Limitation: "it is not SWE-specific: software engineering forms only a limited subset of its task suite, and the benchmark is not designed around the central success criterion in real-world development—whether explicit requirements are satisfied in repository-grounded workflows."
- Gap claim: "Our work addresses this gap by constructing a requirement-driven benchmark focused exclusively on SWE, where each skill is paired with fixed-commit repositories, explicit requirements, and deterministic execution-based verification."

## SWE-Skills-Bench Construction (partial)
**Covers:** Section 3 start

> "Constructing SWE-Skills-Bench requires answering three key questions in sequence: which skills to benchmark, how to pair each skill with authentic task instances, and how to verify that the"

The sentence is truncated in the chunk at "and how to verify that the". The remainder of the chunk (lines 45–67) is a garbled figure extraction fragment containing axis labels "Number of Skills", "Number of Generated Tasks", values such as "15.0", "12.5", "10.0", "7.5", "5.0", "2.5", "0.0", "25", "20", "15", "13", "12", "11", "10", "14", "9", "4", "1", and the label "add-admin-api-endpoint"; no usable construction details can be recovered from that fragment.

**Covers:** requirement-driven test harness design for skill evaluation
