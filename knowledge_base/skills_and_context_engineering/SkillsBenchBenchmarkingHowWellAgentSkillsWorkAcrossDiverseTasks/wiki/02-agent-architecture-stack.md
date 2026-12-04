> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Agent Architecture Stack (Figure 1)
**In one sentence:** Figure 1 previews SkillsBench's main result — curated Skills lift resolution rates by +16.6 pp on average across 18 model–harness configurations on 87 tasks — within a layered stack where Skills are file-system packages mediated by the agent harness without changing model weights.
## Key points
- Figure 1 plots resolution rates across 18 model–harness configurations on 87 SkillsBench tasks, with each bar stacking the no-Skills baseline plus the curated-Skills lift.
- Open/filled interval markers denote 95% CIs for the baseline/total, bars are ordered by curated-Skills pass rate and colored by model family.
- Harness abbreviations are OH = OpenHands, CC = Claude Code, GCLI = Gemini CLI.
- Foundation models provide broad capabilities but lack day-one specialist procedural knowledge, while per-domain fine-tuning is expensive and sacrifices generality.
- Agent Skills are structured packages of instructions, code templates, resources, and reference material that augment agents at inference time without modifying model weights, encoding SOPs, conventions, and heuristics as modular artifacts mediated by the harness.
- The construction snapshot counts 2,014,000 source-partitioned Skills, yet no prior benchmark systematically asked how much Skills help and when they fail.
- Matched no-Skills vs curated-Skills evaluation lifts task-macro pass rate from 33.9% to 50.5% (+16.6 pp; 25.5% normalized gain), with configuration-level heterogeneity of +4.1 to +25.7 pp.
---
## Figure 1: what it shows
**Covers:** Figure 1 caption (chunk lines 3–6)

> "Figure 1: Agent architecture stack and resolution rates across 18 model–harness configurations on 87 SkillsBench tasks. Each bar stacks the no-Skills baseline and curated-Skills lift; open/filled interval markers denote 95% CIs for the baseline/total. Bars are ordered by Curated-Skills pass rate and colored by model family. Harness abbreviations: OH = OpenHands, CC = Claude Code, GCLI = Gemini CLI."

## Introduction: tension and previewed result
**Covers:** §1 Introduction (chunk lines 17–49)

- Agents are deployed in production workflows including software engineering, sustaining task horizons of up to 10 hours of human effort, plus expertise-heavy domains beyond it.
- Existing agent benchmarks measure raw capability in isolation, folding model, harness, and augmentation effects into one pass rate; they do not answer "will adding this Skill help my agent on this task, and by how much?"
- Narrow contribution: quantitative answer "how much do Skills help?" — 33.9% to 50.5% (+16.6 pp; 25.5% normalized gain) on 87 tasks across 18 model–harness configurations, with +4.1 to +25.7 pp heterogeneity.
- Broad contribution: a paired-evaluation framework (paired with-vs-without protocol, contributor-driven sourcing, leakage-controlled task-to-artifact decoupling, BenchFlow containerized harness) generalizable to other artifacts such as retrieval pipelines, memory stores, and scaffolding; benchmark, harness, and public trajectories/results are open-sourced.

## Background: Skill, augmentation, harness
**Covers:** §2 Background (chunk lines 51–79)

- Skill definition: "a reusable, file-system-based procedural package for a class of agent tasks"; each Skill contains a required `SKILL.md` file with natural-language instructions and may optionally include scripts, templates, reference files, or worked examples.
- Skill augmentation: "the inference-time mechanism by which an agent harness makes relevant Skills available to an agent for solving a task"; relative to other paradigms it is modular and reusable, provides procedural guidance rather than factual context alone, can include executable resources, and is cross-model portable because Skills are files rather than model parameters.
- Agent harness: "the execution layer that wraps an LLM and connects it to its environment"; it exposes tools, manages files and workspace state, executes scripts, returns observations, and in Skill-augmented agents discovers and loads relevant Skills during inference.
- "Thus, a Skill is neither model weights nor an executable tool by itself; it becomes actionable through a compatible harness that injects its instructions and exposes its resources."

### Table 1: runtime augmentation paradigms
**Covers:** Table 1 (chunk lines 71–79)

| Criterion | Prompts | RAG | Tools | Skills |
|---|---|---|---|---|
| Modular/reusable | × | ✓ | ✓ | ✓ |
| Procedural guidance | Limited | × | × | ✓ |
| Executable resources | × | × | ✓ | ✓ |
| Cross-model portable | ✓ | ✓ | ✓ | ✓ |

Table caption in source: "Comparison of runtime augmentation paradigms. Skills combine modular packaging, procedural guidance, executable resources, and portability."

## Pipeline context (Figure 2, as extracted in chunk)
**Covers:** Figure 2 caption and §3 lead-in (chunk lines 81–124)

> "Figure 2: SKILLSBENCH pipeline overview. Construction aggregates 2,014,000 source-partitioned Skills and 400 candidate task submissions from 142 contributors. Filtering applies automated checks and human review, retaining an 87-task public evaluation aggregate across 8 domains. Evaluation runs each task under matched Skill-access conditions across 18 model–harness configurations on BenchFlow, producing 9,396 selected public result files."

- Current evaluated inventory contains 87 tasks across 8 domains, drawn from 400 submissions by 142 contributors.
- Each task is a containerized unit with fixed data, an oracle solution, and a deterministic verifier, evaluated under matched no-Skills and Skills-augmented conditions to isolate the Skill's contribution from the model–harness configuration.
