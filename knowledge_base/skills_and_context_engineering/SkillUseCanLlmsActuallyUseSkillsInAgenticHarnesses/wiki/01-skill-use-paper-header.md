> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tencent Hunyuan SKILL-USE: Can LLMs Actually Use Skills in Agentic Harnesses?
**In one sentence:** The authors introduce SKILL-USE, a benchmark of 79 real skills paired with 177 executable tasks across nine domains that evaluates whether agents trigger, comply with, and respect the boundaries of skills under progressive disclosure, finding the strongest of eight LLMs in two harnesses reaches an SU score of only 0.613.
## Key points
- Skills are defined as structured documents specifying when to act, which procedure to follow, and which tools are allowed.
- Existing evaluations mostly judge skill quality or contribution to task success, leaving unexamined whether an agent can recognize a relevant skill and apply it on its own.
- SKILL-USE evaluates skill use under progressive disclosure, where an agent sees only a skill's name and short description and must retrieve the full procedure before following it.
- Skill use is separated into three facets: Trigger (whether the agent invokes the relevant skill), Compliance (how faithfully it follows the prescribed procedure), and Boundary (whether it avoids forbidden operations).
- A Skill-Use (SU) score combines the three facets and credits execution only after the skill is triggered.
- SKILL-USE pairs 79 real skills with 177 executable tasks across nine domains, each grounded in real files, run in an isolated Docker sandbox, and scored by a trajectory-based rubric.
- Evaluating eight LLMs under two agent harnesses, the strongest configuration reaches an SU of only 0.613, so reliable skill use remains out of reach.
- Triggering and procedural compliance fail as independent bottlenecks, and both scores and model rankings shift with the harness, so skill use behaves as a harness-conditioned capability rather than a fixed property of the model.
---
## Paper header
**Covers:** paper header, authors, and Skill-Use benchmark framing (arXiv:2608.04828v1 [cs.CL] 5 Aug 2026)

Authors listed in the chunk: Jinyi Han, Yuanjian Xu, Ying Liao, Xinyi Wang, Zishang Jiang, Zixiang Di, Fanyang Lu, Zhichao Hu, Yanghua Xiao, with equal-contribution and corresponding-author marks.

| Item | Value from chunk |
|---|---|
| Title | S KILL -U SE: Can LLMs Actually Use Skills in Agentic Harnesses? |
| Affiliations | East China Normal University; Hong Kong University of Science and Technology; Fudan University; Tencent Hunyuan |
| Code | https://github.com/JinyiHan99/Skill-Use-Bench |
| Identifier | arXiv:2608.04828v1 [cs.CL] 5 Aug 2026 |

## Abstract framing
Verbatim claims from the chunk abstract:

> "Large language model (LLM) agents increasingly rely on skills, structured documents that specify when to act, which procedure to follow, and which tools are allowed."

> "Existing evaluations mostly judge the quality of a skill or its contribution to task success, leaving unexamined whether an agent can recognize a relevant skill and apply it on its own."

> "We introduce S KILL -U SE, a benchmark that evaluates skill use under progressive disclosure, where an agent sees only a skill's name and short description and must retrieve the full procedure before following it."

Three facets stated exactly as:

- "Trigger measures whether the agent invokes the relevant skill"
- "Compliance measures how faithfully it follows the prescribed procedure"
- "Boundary measures whether it avoids forbidden operations"

> "A Skill-Use (SU) score combines the three and credits execution only after the skill is triggered."

Benchmark scale stated exactly as: "S KILL -U SE pairs 79 real skills with 177 executable tasks across nine domains, each grounded in real files, run in an isolated Docker sandbox, and scored by a trajectory-based rubric."

Main result stated exactly as: "Evaluating eight LLMs under two agent harnesses, we find that reliable skill use remains out of reach, as the strongest configuration reaches an SU of only 0.613."

Interpretation stated exactly as: "Triggering and procedural compliance fail as independent bottlenecks, and both scores and model rankings shift with the harness, so skill use behaves as a capability conditioned on the harness rather than a fixed property of the model."
