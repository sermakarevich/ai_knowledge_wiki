> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Top Skills beneficiaries — the 10 highest-∆ tasks
**In one sentence:** The largest Skills gains concentrate in specialized procedural tasks (mean +67.0 pp across the top 10), while compact focused Skills beat exhaustive docs and small models with Skills can match larger models without them — but 13 tasks lose performance when Skills prescribe heavy, brittle pipelines.
## Key points
- The 10 highest-∆ tasks span prefix-cache replay, intrusion detection, SEC filings, wet-lab analysis, hydrology, geoscience, 3D parsing, optimization, and dependency auditing, with mean improvement +67.0 pp.
- `llm-prefix-cache-replay` reaches 94.4% from a 1.9% no-Skills pass rate, and `dapt-intrusion-detection` reaches 81.5% from zero.
- 13 of 87 tasks show negative Skills deltas, led by `exam-block-sequencing` (−7.4 pp) and `suricata-custom-exfil` (−7.4 pp), then `adaptive-cruise-control` / `mars-clouds-clustering` / `r2r-mpc-control` / `econ-detrending-correlation` (−5.6 pp each).
- One Skill per task gains +18.0 pp and 2–3 Skills gain +19.0 pp, but ≥4 Skills give only +10.1 pp, suggesting overhead or conflicting guidance.
- Compact (+19.0 pp) and standard-length Skills (+21.5 pp) outperform detailed (+14.5 pp) and comprehensive documentation (+0.7 pp); focused procedural guidance beats exhaustive prose.
- MiniMax M2.7 with Skills (34.9%) exceeds stronger no-Skills baselines OpenHands + GLM 5.1 (32.7%) and OpenHands + MiniMax M3 (29.7%), so Skills can partly compensate for model capacity on procedural tasks.
- The common cause of negative deltas is a single "correct" pipeline without applicability boundaries or lightweight fallbacks, motivating a proposed complexity contract in SKILL.md frontmatter with tool/token cost, applicability boundaries, and a required lightweight fallback.
---
## Top-10 beneficiaries
**Covers:** chunk 05-top-skills-beneficiaries-the-10-highest.md:1-7

The 10 highest-∆ tasks span prefix-cache replay, intrusion detection, SEC filings, wet-lab analysis, hydrology, geoscience, 3D parsing, optimization, and dependency auditing, with mean improvement +67.0 pp.

| Task | Skills result | No-Skills baseline |
|---|---|---|
| llm-prefix-cache-replay | 94.4% | 1.9% |
| dapt-intrusion-detection | 81.5% | zero (0%) |

> "Top Skills beneficiaries. The 10 highest-∆ tasks span prefix-cache replay, intrusion detection, SEC filings, wet-lab analysis, hydrology, geoscience, 3D parsing, optimization, and dependency auditing, with mean improvement +67.0 pp."

Full list in Appendix J.3; Skill content audit in Appendix F.4.

## Failure modes when Skills hurt
**Covers:** chunk 05-top-skills-beneficiaries-the-10-highest.md:9-15

13 of 87 tasks show negative Skills deltas:

| Task | Delta |
|---|---|
| exam-block-sequencing | −7.4 pp |
| suricata-custom-exfil | −7.4 pp |
| adaptive-cruise-control | −5.6 pp |
| mars-clouds-clustering | −5.6 pp |
| r2r-mpc-control | −5.6 pp |
| econ-detrending-correlation | −5.6 pp |

Paired-trajectory audit (Appendix F.3) surfaces three repeatable patterns:

1. The Skill prescribes an unnecessarily heavyweight pipeline.
2. It displaces a stronger default strategy.
3. It points the agent at a solver it cannot debug.

> "The common cause is a single “correct” pipeline without applicability boundaries or lightweight fallbacks."

## Finding 6: compact, focused Skills win; Skills can substitute for scale
**Covers:** chunk 05-top-skills-beneficiaries-the-10-highest.md:17-27

> "Finding 6: Compact, focused Skills outperform exhaustive ones, and small models with Skills can match larger models without."

Two design ablations (Appendix F):

| Condition | Gain |
|---|---|
| 1 Skill per task | +18.0 pp |
| 2–3 Skills per task | +19.0 pp |
| ≥4 Skills per task | +10.1 pp |

| Skill complexity | Gain |
|---|---|
| compact | +19.0 pp |
| standard-length | +21.5 pp |
| detailed | +14.5 pp |
| comprehensive documentation | +0.7 pp |

> "focused procedural guidance beats exhaustive prose."

Scale comparison:

| Configuration | Score |
|---|---|
| MiniMax M2.7 with Skills | 34.9% |
| OpenHands + GLM 5.1, no Skills | 32.7% |
| OpenHands + MiniMax M3, no Skills | 29.7% |

> "so Skills can partly compensate for model capacity on procedural tasks."

## Discussion
**Covers:** chunk 05-top-skills-beneficiaries-the-10-highest.md:29-51

Skills close procedural gaps:

> "Skills are most helpful when success depends on concrete procedures and verifier-facing details (steps, constraints, sanity checks), rather than broad conceptual knowledge."

> "Gains are largest for specialized workflows or brittle formats, and smaller or negative when models already have strong priors or the Skill adds overhead."

Harnesses mediate Skills use:

- Skills efficacy depends not only on Skills quality but also on harness implementation.
- Some harnesses reliably retrieve and use Skills, while others acknowledge Skills content but proceed without invoking it.
- Structured interfaces can also introduce long-trajectory failure modes (e.g., format drift), reducing the influence of early-injected Skills.
- This motivates evaluating Skills under multiple harnesses rather than treating "with Skills" as a single condition.

Implications for Skill authoring — trajectory audit on the 10 highest-∆ tasks (Appendix F.4) yields five recurring patterns:

1. Executable scripts with calibrated defaults.
2. Canonical data sources and parsing quirks.
3. Verifier-facing file-format constraints.
4. Algorithmic invariants.
5. Task-specific description: frontmatter for first-scan matching.

> "Comprehensive prose is essentially flat while focused documentation yields larger aggregate lift (+0.7 pp vs. +19.0/+21.5 pp; Appendix F); Skill authors should optimize for verifier-facing detail an agent cannot infer, not for completeness."

Complexity-aware fallback paths:

> "The three failure modes that drive negative deltas (Appendix F.3) all share the same root cause: the Skill prescribes a pipeline that is correct in principle but too heavy or brittle for routine agent execution."

Proposal: extend the SKILL.md frontmatter with an explicit complexity contract — expected tool and token cost, applicability boundaries, and a required lightweight fallback path — to help agents route around heavy recipes when task evidence does not justify them and force authors to state when their "correct" workflow assumes unusually expensive computation.

## Limitations and future work
**Covers:** chunk 05-top-skills-beneficiaries-the-10-highest.md:53-72

Coverage and generalization: SKILLSBENCH focuses on terminal-based, containerized tasks for reproducible evaluation, so results may not transfer directly to GUI agents, multi-agent coordination, or very long-horizon workflows; limited set of models and harnesses whose Skills integration can change over time; natural extension is multi-modal Skills and protocols for vision-language agents in GUI environments.

Causal attribution and controls: Skills injection increases context length, so observed gains could partly reflect "more context" rather than procedural structure; self-generated Skills condition suggests model-authored procedural text does not reproduce the curated-Skills gain (Appendix D.6), though its deficit mixes content quality with skill-discovery and creator/solver interference effects; future work requires stronger length-matched baselines, such as random or irrelevant text and retrieval-only documentation, to isolate which components (steps, examples, code resources) drive improvement and to study automatic Skills synthesis.

Determinism, contamination, and ecological validity: containerization provides state isolation but not perfect determinism or immunity to training-set leakage; mitigated with multiple runs, a leakage audit (§3), and paired (Skills vs. no Skills) comparisons, yet cannot eliminate all nondeterminism or memorization effects; future work should evaluate ecosystem-representative settings, including lower-quality and automatically selected Skills, and study Skills composition — when multiple Skills help or interfere, and whether composite performance can be predicted from atomic effects.

## Related work and conclusion in this chunk
**Covers:** chunk 05-top-skills-beneficiaries-the-10-highest.md:74-112

- Agent benchmarks measure fixed-agent task completion; SKILLSBENCH instead measures augmentation efficacy via paired evaluation.
- Procedural augmentation and tool use: Skills combine procedural guidance with executable resources (§2); SKILLSBENCH quantifies their actual impact.
- Runs on BenchFlow and uses Terminal-Bench scoring for comparability.
- Conclusion aggregate in chunk: across the latest 87-task, 18-configuration no-Skills vs. curated-Skills aggregate, curated Skills improve performance substantially but unevenly (+16.6 pp on average; range +4.1 pp to +25.7 pp by configuration).

**Covers:** Top-10 tasks with the largest gains from skills (plan.md) — chunk lines 1–112; full chunk also carries failure modes, Finding 6, Discussion §6, Limitations §6.1, Related Work §7 and Conclusion §8 as extracted above.
