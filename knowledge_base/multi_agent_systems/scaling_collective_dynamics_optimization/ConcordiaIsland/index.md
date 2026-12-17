---
type: index
title: "Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents"
description: "Folder index for Concordia Island, a 100-agent sandbox town for evaluating generative-agent psychology longitudinally with psychometric instruments, controlled shocks, and evidence-bound qualitative audits."
generated:
  by: claude/muse-ember-1.1
  at: 2026-12-17T09:52:45Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.16981
  - id: local-copy
    resource: source/source.md
tags:
  - generative-agents
  - psychology-evaluation
  - multi-agent-simulation
  - psychometrics
  - sandbox-worlds
---

# Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents

Concordia Island is a simulated town where 100 generative agents live, work, talk, and keep daily records for about twelve days, with a Game Master advancing time and limiting what each agent can see to its own location. The paper asks whether those agents keep steady identities, keep questionnaires behaving as they do for people, and respond believably when half lose their jobs or are mugged on Day 6 — and finds stable baselines and above-chance psychometrics, but only partial human-like emotional structure and no condition believable enough to count as a fully lived life. This folder collects a short summary, three levels of reading, and detailed wiki pages on the world, methods, results, qualitative audits, and appendices behind that claim.

## How to work through this (summary ~2 min → beginner ~5 min → intermediate ~10 min → expert ~10 min → wiki pages)

Start with [summary](summary.md) for the whole story, then [beginner](beginner.md) for plain-words definitions, [intermediate](intermediate.md) for mechanisms and evidence in detail, and [expert](expert.md) for claims versus evidence and limitations. Use the wiki pages below to dig into each part of the paper.

## Read This Folder

- [Summary](summary.md) — Two-minute overview: the sandbox, the three-lens evaluation suite, the Day 6 shocks, the 3-by-5 factorial findings, and future directions.
- [Beginner](beginner.md) — Plain-language walkthrough defining every term it uses, with the steady baselines, shock recoveries, and believability scores in accessible form.
- [Intermediate](intermediate.md) — Detailed explanation of the Game Master town, three decision logics, persona generation, psychometrics, qualitative audit and coding, evidence, and how to apply the harness.
- [Expert](expert.md) — Critical assessment of claims versus evidence, what is genuinely new versus repackaged, weaknesses and blind spots, applicability, and verdict.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview.md) | Overview: a scalable, open-ended sandbox in which generative agents live, work, and socialize so their longitudinal psychological responses can be audited with psychometric and qualitative methods. |
| [02](wiki/02-introduction.md) | Introduction: validation as the central challenge for LLM-based multi-agent simulation, addressed with a 100-agent sandbox plus a synthetic psychology evaluation suite. |
| [03](wiki/03-related-work.md) | Related work: prior believable-agent and controlled-replication results, and the open question of whether individuals behind aggregate outcomes have coherent, culturally situated lives in the US, Nigeria, and India settings. |
| [04](wiki/04-methods.md) | Methods: 100 text-grounded agents in a Game-Master world advancing in 120-minute ticks, three decision logics, persona generation and psychometric measures under controlled shocks, plus deductive audit and bottom-up coding. |
| [05](wiki/05-results.md) | Results: across 15 model-by-logic conditions, stable baselines and above-chance psychometrics, persistent job-loss scarring mainly under Enacted Self Agent with stronger models, and partial emotional structure (φ = 0.60–0.78, below 0.85). |
| [06](wiki/06-qualitative-audit-results.md) | Qualitative audit results: base model drives fidelity (22.5–58.9) far more than decision logic, Enacted Self Agent is generally strongest except for Qwen3's collapse, and no agent reaches the Inhabited band (≥ 75). |
| [07](wiki/07-qualitative-themes-and-failure-modes.md) | Qualitative themes and failure modes: bottom-up fixations such as neighbour surveillance, lock-checking, and compulsive tidying that emerge pre-shock and are amplified after shocks. |
| [08](wiki/08-discussion.md) | Discussion: base-model capability governs trait stability while decision-logic scaffolding shapes adaptation, recurrent feedback can amplify latent attractors, and cultural and policy use still need expert evaluation and validation. |
| [09](wiki/09-references.md) | References: the paper's alphabetical bibliography from Bales (1950) to several 2026-dated works, with no argument or results beyond the cited sources. |
| [10](wiki/10-appendix.md) | Appendix figures: life satisfaction after Day-6 job-loss and mugging shocks, Big Five stability, emotion-correlation structure, and pre- and post-shock behavioural profiles across five models and three logics. |
| [11](wiki/11-appendix-model-results.md) | Appendix model results: realistic shock-appropriate coping across models, baseline attractors sharpening under scaffolding (e.g. lock checks in Gemini 3.8 Flash), and Surulere conversations summarised into eight higher-order categories. |
| [12](wiki/12-appendix-conversations.md) | Appendix conversations: a 100-agent Surulere, Lagos run dominated by domestic and personal talk rather than workplace talk, plus figures separating genuine persona spread from ceiling and scale compression and affective inertia. |
| [13](wiki/13-extended-simulation-environment.md) | Appendix A extended environment: five-tier residential, workplace, and public-space hierarchy, Game-Master location-only filtering and co-present dialogue, four cultural reskins, the 120-minute-tick schedule with Day 6 shock, and the three decision logics. |
| [14](wiki/14-psychometric-scale-inventories.md) | Appendix C psychometric inventories: every instrument and prompt used, administered non-causally unless noted, with schedules, item wordings, response scales, and the DEQ-based affect lexicon extended from 32 to 46 items. |
| [15](wiki/15-qualitative-auditing-and-coding-protocol.md) | Appendix D auditing and coding protocol: an evidence-first 12-dimension deductive audit with a 15-probe calibration checklist, paired with a two-stage bottom-up HICode pipeline over exhaustive logs. |

## Original Source

- Original paper: [Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents](https://arxiv.org/pdf/2612.16981) (arXiv, 2026-12-11).
- Local copy: [source/source.md](source/source.md).
