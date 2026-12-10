> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# December 2026 Freehand: The Bitter Lesson
**In one sentence:** The Bitter Lesson now applies to agent harnesses — fixed presets help weak models but cage frontier models, so Freehand gives the model only a shell, its own memory, and a meter and lets it decide everything else.
## Key points
- The Bitter Lesson claim: knowledge built into AI systems helps at first and is eventually outgrown by general methods; the paper says this lesson has now come to agent harnesses.
- Mainstream harnesses decide on the model's behalf before the model sees the task: prompts prescribe how to approach a task, tool suites and timeouts fix how to act, and threshold compaction decides what to remember.
- For weaker models these presets are a crutch; for frontier models they become a cage.
- Freehand's one rule: give the model a shell, its own memory, and a meter — and let it decide everything else.
- Tested across five domains and three frontier model families, Freehand is better, cheaper, and faster at the same time.
- It outscores the first-party harness of every model (Codex, Claude Code, and Gemini CLI) in all 11 settings, by 5.1 points on average at 49% lower cost.
- In a controlled side-by-side rerun it runs fastest on average: each of the other harnesses takes 17–62% longer.
- It also beats OpenCode, Pi, DeepSeek Harness, and a bash-only harness that still fixes its workflow and timeouts — while with lower-tier models the first-party harnesses win again.
---
## Paper identity
**Covers:** Title block and arXiv header

- Title: "Freehand: The Bitter Lesson Comes to Agent Harnesses".
- Authors: Zezi Zeng, Yuke Zhao, Muzhao Tian, Yifan Yang, Qi Dai, Bei Liu, Kai Qiu, Bohan Zhuang, Jihua Zhu, Chong Luo (affiliations in chunk: Xi'an Jiaotong University, Zhejiang University, Fudan University, Microsoft Research, plus State Key Laboratory of Human-Machine Hybrid Augmented Intelligence).
- Identifier: arXiv:2612.02442v1 [cs.AI] 1 Dec 2026.
- Code: https://github.com/microsoft/FreeHand
- Page: https://microsoft.github.io/FreeHand/

## Core thesis: crutch to cage
**Covers:** Abstract argument

> "The Bitter Lesson holds that knowledge we build into AI systems helps at first and is eventually outgrown by general methods. We show that this lesson has now come to agent harnesses."

> "Mainstream harnesses decide a great deal on the model's behalf—prompts prescribe how to approach a task, tool suites and timeouts fix how to act, and threshold compaction decides what to remember—and every such decision is fixed before the model has seen the task."

> "For weaker models these presets are a crutch; for frontier models they become a cage."

> "We introduce Freehand, a general-purpose harness built on one rule: give the model a shell, its own memory, and a meter—and let it decide everything else."

Closing line of the argument:

> "As models grow stronger, the best harness is the one that decides the least."

## Headline result
**Covers:** Abstract results paragraph

- Scope: five domains and three frontier model families.
- Claim: Freehand is better, cheaper, and faster at the same time.
- Vs first-party harnesses (Codex, Claude Code, and Gemini CLI): wins in all 11 settings, by 5.1 points on average at 49% lower cost.
- Speed: fastest on average; in a controlled side-by-side rerun, each of the other harnesses takes 17–62% longer.
- Vs others: outperforms OpenCode, Pi, DeepSeek Harness, and a bash-only harness that still fixes its workflow and timeouts.
- Scale reversal: with lower-tier models the first-party harnesses win again.

## Architecture contrast (Figure 2)
**Covers:** Figure 2 (a) Harness design labels

- Harnesses audited: Codex · Claude Code · Gemini CLI · DeepSeek Harness · OpenCode · Pi.
- Mainstream side: detailed instructions (rules · workflows), 20+ preset tools, runtime reminders, and auto-compaction where history is summarized at a fixed threshold.
- Freehand side: ~200-word runtime description with no rules, one tool: bash, model-set timeouts, and runtime context self-management where the model prunes its own history via bash.
- The chunk's own summary sentence (truncated in source):

> "the model in behavioral rules, runtime reminders, preset tool suites, and threshold auto-compaction, whereas Freehand exposes only a ∼200-word runtime description, a single bash interface, and runtime"
