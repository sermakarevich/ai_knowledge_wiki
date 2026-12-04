> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tools and Dataset Counts: Slither Dominance and Workflow Profile
**In one sentence:** Audit skills package heuristic/procedural/reporting knowledge and rely overwhelmingly on tool augmentation (88.0% of skills, Slither in 18 skills) organized as moderately complex 4–6-stage executable workflows.
## Key points
- 73 out of 83 skills (88.0%) are tool-augmented, with 438 tool-dependency items distributed across those 73 skills.
- Only 19 skills (23%) carry vulnerability-analysis tool dependencies (82 items across four analysis approaches), while the rest use broader operational support such as grep.
- Static analysis is the dominant vulnerability-analysis subtype, appearing in all 19 skills in the retained subset, versus symbolic execution (12 skills), fuzzing (7 skills), and formal verification (6 skills).
- Slither [49] is the most widely used direct analyzer (18 skills), followed by Mythril [17] (10 skills), with every remaining tool appearing in fewer than ten skills.
- The most frequent representation forms are RF02 (68 skills), RF01 (65 skills), and RF04 (61 skills); at the knowledge-type level KT02 heuristic (80 skills), KT05 artifact/reporting (78 skills), and KT01 procedural (77 skills) dominate.
- The median workflow contains 5 stages, 3 decision points, and 6 execution steps, with 73 skills (88.0%) concentrated between 4 and 6 stages.
- Activation is split between feature/protocol-triggered (28 skills, e.g. proxies, oracles, ERC-4337), implicit/unspecified (20 skills), always-on (18 skills), and user-intent-triggered (17 skills); coordination is mostly single-threaded (62 skills).
---
## Knowledge representation summary
**Covers:** Table III summary — RF/KT grouping

| Level | Item | Count (skills) |
|---|---|---|
| Representation form | RF02 | 68 |
| Representation form | RF01 | 65 |
| Representation form | RF04 | 61 |
| Knowledge type | KT02 heuristic | 80 |
| Knowledge type | KT05 artifact/reporting | 78 |
| Knowledge type | KT01 procedural | 77 |

Table III groups the 15 fine-grained RFs into five higher-level KTs.

> "Finding 2. Smart contract audit skills package knowledge as hybrid auditing playbooks rather than as monolithic prompts. They are dominated by heuristic, procedural, and reporting knowledge, while conceptual and exemplified knowledge serve as common supporting layers."

## Tool dependency (RQ1.3)
**Covers:** RQ1.3 Tool Dependency — corpus scan to vulnerability-analysis categorization

The chunk describes a two-step method: first a corpus-level scan of all tool-related dependencies, then a focus on vulnerability analysis tools categorized by major tool types and most commonly embedded analyzers.

| Scope | Items | Skills | Share |
|---|---|---|---|
| All tool dependencies | 438 | 73 of 83 | 88.0% tool-augmented |
| Vulnerability analysis tools only | 82 | 19 | 23% |

Direct-analysis counts in the chunk (Table IV region):

| Approach | Tool | Skills |
|---|---|---|
| Static analysis | Slither [49] | 18 |
| Static analysis | Aderyn [19] | 8 |
| Static analysis | 4naly3er [41] | 2 |
| Static analysis | Semgrep [43] | 1 |
| Static analysis | solaudit-cli [34] | 1 |
| Symbolic execution | Mythril [17] | 10 |
| Symbolic execution | Manticore [47] | 3 |
| Symbolic execution | Halmos [6] | 2 |
| Fuzzing | Echidna [46] | 7 |
| Fuzzing | Medusa [48] | 2 |
| Formal verification | Certora [15] | 6 |
| Formal verification | Halmos [6] | 2 |
| Formal verification | Scribble [18] | 1 |

Subtotals stated in text: static analysis in all 19 retained skills; symbolic execution 12 skills; fuzzing 7 skills; formal verification 6 skills. Among individual tools, "Slither [49] is by far the most widely used direct analyzer, appearing in 18 skills, followed by Mythril [17] (10 skills)" and "Each remaining tool appears in fewer than ten skills."

Auxiliary analysis tools each appearing in one skill: Slang [36] (AST/language support), KEVM [42] (semantic reasoning infrastructure), Dedaub [20] (bytecode decompilation), and Vertigo [27] (mutation testing); per the chunk they "serve supporting roles in parsing, semantic reasoning, reverse engineering, or evaluation rather than acting as direct vulnerability analyzers."

> "Finding 3. Most smart contract audit skills are tool-augmented (88%), yet only 23% carry vulnerability analysis tool dependencies. In practice, skills rely primarily on static analysis, often complemented by symbolic execution and, less frequently, by fuzzing or formal verification."

## Workflow design (RQ1.4)
**Covers:** RQ1.4 Workflow Design — execution sequences, stages, decision points; Fig. 5 and Table V control logic

Method per the chunk: "extract execution sequences, functional stages, and decision points from each skill" and "code each workflow along four control-logic dimensions: activation, coordination, verification, and delivery."

| Workflow size metric | Median |
|---|---|
| Stages | 5 |
| Decision points | 3 |
| Execution steps | 6 |

73 skills (88.0%) are concentrated between 4 and 6 stages; the chunk concludes these are "moderately complex executable procedures, rather than one-shot prompts or overly long orchestration pipelines."

Control-logic counts visible in the chunk (Table V region):

| Dimension | Feature | #Skills |
|---|---|---|
| Activation | feature/protocol triggered | 28 |
| Activation | implicit/unspecified | 20 |
| Activation | always-on | 18 |
| Activation | user-intent triggered | 17 |
| Coordination / Control Logic | single-threaded | 62 |
| Coordination / Control Logic | centralized orchestration | 10 |
| Coordination / Control Logic | specialist routing | 10 |
| Coordination / Control Logic | parallel specialist delegation | 1 |
| Coordination / Control Logic | direct reporting | 37 |
| Verification | evidence-gated validation | 24 |
| Verification | exploitability gate | 22 |
| Delivery | report | 51 |
| Delivery | finding | 28 |
| Delivery | remediation | 4 |
| Control-Flow Features | milestone gate | 58 |
| Control-Flow Features | parallel delegation | 11 |
| Control-Flow Features | iteration signal | 8 |

Text details: "For activation, 28 skills are triggered by specific protocol features, such as proxies, oracles, or ERC-4337. Another 17 skills are triggered by explicit user inputs or command arguments. The remaining skills either leave the activation condition unspecified or are designed as always-on audit procedures." and "For coordination, most skills (62 skills) adopt single-threaded" (chunk truncates here).
**Covers:** RQ1.3–RQ1.4 / Tables III–V and Fig. 5 region (chunk lines 1–72)
