[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Reasoning Tasks Catalog and Experimental Protocol Details
**In one sentence:** This chunk lists SkillsBench task-catalog rows by domain, capability, and difficulty (including Reasoning science/lab tasks) and details Appendix N's experimental protocol: four model–harness pairs at temperature 0, matched No-Skills vs Curated-Skills conditions, containerized execution with deterministic verifier pass/fail, and task-macro pass-rate scoring over 87 tasks × 3 trials.
## Key points
- Science/Reasoning catalog rows shown all carry difficulty X except two E exceptions: `mars-clouds-clustering` (Reasoning, E) and `seismic-phase-picking` (Reasoning, E), with `gravitational-wave-detection`, `lab-unit-harmonization`, `lake-warming-attribution`, `protein-expression-analysis`, `quantum-numerical-simulation`, and `radar-vital-signs` all marked Reasoning X.
- Office & White Collar domain has n = 14 tasks spanning documents, spreadsheets, presentations, forms, PDFs, OCR, and enterprise search, with rows such as `court-form-filling` (Tool Use, C), `enterprise-information-search` (Search & Research, E), and `offer-letter-generator` (Tool Use, C).
- Mathematics & OR domain has n = 8 tasks (proofs, optimization, planning, routing, scheduling, combinatorial reasoning), while Finance & Economics has n = 9, Cybersecurity n = 7, and Media & Content Production n = 5.
- Evaluation uses four terminal-agent harnesses in the latest aggregate — OpenHands, Claude Code, Codex CLI, and Gemini CLI — each model evaluated with its harness in Appendix Table 5, all at temperature 0, with results reported at the model–harness level.
- Each task is evaluated under two matched conditions: No Skills (only task.md body plus task data, no `environment/skills/` content) vs Curated Skills (full `environment/skills/` directory including SKILL.md files, examples, scripts, and references); a third self-generated-Skills condition on three dedicated-harness configurations is reported separately in Appendix D.6, not in the Table 2 aggregate.
- For the curated-Skills condition, skills are exposed before the task instruction via each harness's native loading mechanism, with identical task environment, input data, resource limits, and verifier; selection requires a public result file, complete trajectory metadata, and a healthy verifier-scored pass/fail outcome, with timeout rows only as failure backfill and stale/rate-limited/unscored runs rerun rather than counted.
- Primary score is task-macro pass rate over the fixed set of 87 tasks, averaging three selected public trials per task–condition (s_{t,c} = mean of r_{t,c,i}), reporting absolute improvement Δ = PassRate(curated) − PassRate(no Skills) and normalized gain g = Δ / (1 − PassRate(no Skills)), with Figure 1 confidence intervals from the Appendix G binomial calculation.
---
## Task catalog rows in this chunk
**Covers:** Reasoning-task catalog entries (science/lab examples).

| Task | Capability | Diff. |
|---|---|---|
| gravitational-wave-detection | Reasoning | X |
| lab-unit-harmonization | Reasoning | X |
| lake-warming-attribution | Reasoning | X |
| mars-clouds-clustering | Reasoning | E |
| protein-expression-analysis | Reasoning | X |
| quantum-numerical-simulation | Reasoning | X |
| radar-vital-signs | Reasoning | X |
| seismic-phase-picking | Reasoning | E |

## Office & White Collar (n = 14)
**Covers:** Reasoning-task catalog entries (science/lab examples).

> "Office documents, spreadsheets, presentations, forms, PDFs, OCR, and enterprise search."

| Task | Capability | Diff. |
|---|---|---|
| citation-check | Search & Research | X |
| court-form-filling | Tool Use | C |
| edit-pdf | Tool Use | X |
| enterprise-information-search | Search & Research | E |
| exceltable-in-ppt | Tool Use | X |
| jpg-ocr-stat | Multimodal | E |
| latex-formula-extraction | Multimodal | X |
| offer-letter-generator | Tool Use | C |
| organize-messy-files | Tool Use | X |
| paper-anonymizer | Multimodal | X |
| pdf-excel-diff | Multimodal | X |
| powerlifting-coef-calc | Tool Use | C |
| pptx-reference-formatting | Tool Use | X |
| sales-pivot-analysis | Tool Use | X |

## Finance & Economics (n = 9)
**Covers:** Reasoning-task catalog entries (science/lab examples).

> "Financial modeling, accounting, macroeconomic analysis, risk, and fraud workflows."

| Task | Capability | Diff. |
|---|---|---|
| econ-detrending-correlation | Tool Use | X |
| financial-modeling-qa | Multimodal | E |
| invoice-fraud-detection | Multimodal | E |
| reserves-at-risk-calc | Tool Use | X |
| sec-financial-report | Search & Research | E |
| shock-analysis-demand | Tool Use | X |
| shock-analysis-supply | Tool Use | E |
| weighted-gdp-calc | Tool Use | X |
| xlsx-recover-data | Tool Use | X |

## Mathematics & OR (n = 8)
**Covers:** Reasoning-task catalog entries (science/lab examples).

> "Formal proofs, optimization, planning, routing, scheduling, and combinatorial reasoning."

| Task | Capability | Diff. |
|---|---|---|
| bike-rebalance | Reasoning | X |
| civ6-adjacency-optimizer | Reasoning | E |
| exam-block-sequencing | Reasoning | E |
| lean4-proof | Reasoning | X |
| paratransit-routing | Reasoning | E |
| pddl-airport-planning | Reasoning | X |
| pddl-tpp-planning | Reasoning | X |
| travel-planning | Search & Research | X |

## Cybersecurity (n = 7)
**Covers:** Reasoning-task catalog entries (science/lab examples).

> "CVE remediation, IDS, fuzzing, dependency audit, network security."

| Task | Capability | Diff. |
|---|---|---|
| dapt-intrusion-detection | Multimodal | E |
| fix-druid-loophole-cve | Agentic Coding | E |
| fix-erlang-ssh-cve | Agentic Coding | E |
| setup-fuzzing-py | Agentic Coding | X |
| software-dependency-audit | Search & Research | X |
| suricata-custom-exfil | Multimodal | X |
| syzkaller-ppdev-syzlang | Agentic Coding | X |

## Media & Content Production (n = 5)
**Covers:** Reasoning-task catalog entries (science/lab examples).

> "Video, audio, 3D content, dubbing, media transformation, and content production."

| Task | Capability | Diff. |
|---|---|---|
| mario-coin-counting | Multimodal | X |
| multilingual-video-dubbing | Multimodal | X |
| threejs-structure-parser | Multimodal | X |
| threejs-to-obj | Multimodal | X |
| video-silence-remover | Multimodal | E |

## Appendix N — Experimental Protocol Details
**Covers:** Reasoning-task catalog entries (science/lab examples).

> "This appendix expands the concise experimental setup in §4. It is separated from the benchmark-construction appendix to keep the evaluation protocol, agent configurations, and scoring choices easy to audit."

### N.1 Model–Harness Configurations
- "We evaluate four terminal-agent harnesses in the latest aggregate: OpenHands, Claude Code [Anthropic, 2025b], Codex CLI [OpenAI, 2025], and Gemini CLI [Google, 2025]."
- "Each model is evaluated with the harness shown in Appendix Table 5. All models use temperature 0."
- "These commercial harnesses tightly couple model behavior, context construction, tool interfaces, and execution control. We therefore report results at the model–harness level rather than treating models as isolated components."
- "Claude models have been trained with awareness of the Agent Skills specification [Anthropic, 2025a], which may affect how they interpret Skill-formatted instructions."

### N.2 Skills Conditions
- "No Skills: The agent receives the task instruction (the task.md body) and task data, but no environment/skills/ content is present."
- "Curated Skills: The complete environment/skills/ directory is available, including SKILL.md files, examples, scripts, and references."
- "A third condition, self-generated Skills, is evaluated on the three dedicated-harness configurations and reported separately (Appendix D.6); it is not part of the two-condition aggregate in Table 2."

### N.3 Execution Protocol
- "For the curated-Skills condition, task Skills are exposed before the task instruction using each harness's native loading mechanism. The task environment, input data, resource limits, and verifier are otherwise identical across conditions."
- "The agent interacts with the containerized environment until it submits a final answer or artifact. The verifier then runs deterministic assertions and writes a pass/fail result."
- "Selected rows first require a public result file, complete trajectory metadata, and a healthy verifier-scored pass/fail outcome; timeout rows are used only as failure backfill when healthy replacements are unavailable."
- "Stale, rate-limited, or otherwise unscored runs are treated as incomplete coverage and rerun rather than as benchmark outcomes."

### N.4 Scoring
- "The primary score is task-macro pass rate, following Terminal-Bench [Merrill et al., 2026]."
- Per task t and condition c, average of the three selected public trials: s_{t,c} = (1/3) Σ_{i=1}^{3} r_{t,c,i}, where r_{t,c,i} ∈ [0, 1].
- Over the fixed set of 87 tasks: PassRate(c) = (1/87) Σ_{t=1}^{87} s_{t,c}.
- "The main no-Skills and curated-Skills conditions use this fixed three-trial denominator per task–model pair."
- Absolute improvement: Δ = PassRate(curated) − PassRate(no Skills); normalized gain: g = (PassRate(curated) − PassRate(no Skills)) / (1 − PassRate(no Skills)).
- "Normalized gain measures proportional progress toward perfect performance, but it can overstate small absolute gains near the ceiling. We therefore interpret g jointly with absolute pass-rate deltas."
- "The confidence intervals shown in Figure 1 use the binomial calculation described in Appendix G."
