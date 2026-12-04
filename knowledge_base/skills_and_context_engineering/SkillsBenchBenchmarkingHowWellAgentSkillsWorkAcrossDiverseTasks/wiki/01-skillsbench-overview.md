[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks
**In one sentence:** SkillsBench provides a paired no-Skills vs. curated-Skills evaluation over 87 tasks and 18 model–harness configurations showing curated Skills raise average pass rate from 33.9% to 50.5%.
## Key points
- Agent Skills are defined as structured packages of procedural knowledge that augment LLM agents at inference time.
- The paper states there was previously no standard way to measure whether Skills actually help.
- SkillsBench's current inventory contains 87 tasks across 8 domains paired with curated Skills and deterministic verifiers.
- The latest aggregate evaluation runs all 87 tasks under matched no-Skills and curated-Skills conditions for 18 model–harness configurations.
- Curated Skills raise the average pass rate from 33.9% to 50.5% (+16.6 percentage points; 25.5% normalized gain).
- Configuration-level gains range from +4.1 to +25.7 percentage points across the 18 configurations.
- Focused Skills with at most three modules outperform larger or exhaustive bundles, and smaller models with Skills can match larger models without them.
---
## Definition and gap
**Covers:** Title block and Abstract, arXiv:2602.12670v4 [cs.AI] 14 Jun 2026

> "Agent Skills are structured packages of procedural knowledge that augment large language model (LLM) agents at inference time. Despite rapid adoption, there is no standard way to measure whether they actually help."

## Benchmark inventory
**Covers:** Abstract — benchmark contents

| Element | Value (verbatim from chunk) |
|---|---|
| Task count | 87 tasks across 8 domains |
| Paired artifacts | curated Skills and deterministic verifiers |

> "We present SKILLSBENCH, a benchmark whose current inventory contains 87 tasks across 8 domains paired with curated Skills and deterministic verifiers."

## Aggregate evaluation design and result
**Covers:** Abstract — matched evaluation and headline numbers

| Element | Value (verbatim from chunk) |
|---|---|
| Conditions | matched no-Skills and curated-Skills conditions |
| Scale | 87-task benchmark; 18 model–harness configurations |
| No-Skills average pass rate | 33.9% |
| Curated-Skills average pass rate | 50.5% |
| Absolute gain | +16.6 percentage points |
| Normalized gain | 25.5% normalized gain |
| Per-configuration gain range | +4.1 to +25.7 pp |

> "Our latest aggregate evaluation runs the 87-task benchmark under matched no-Skills and curated-Skills conditions for 18 model–harness configurations."
> "Curated Skills raise the average pass rate from 33.9% to 50.5% (+16.6 percentage points; 25.5% normalized gain), with configuration-level gains ranging from +4.1 to +25.7 pp."

## Skill size and model-size findings
**Covers:** Abstract — follow-on findings

> "Focused Skills with at most three modules outperform larger or exhaustive bundles, and smaller models with Skills can match larger models without them."

## Claimed contribution
**Covers:** Abstract — closing sentence

> "SKILLSBENCH establishes paired evaluation as the foundation for rigorous measurement of Skill efficacy on agentic, expertise-heavy work."
