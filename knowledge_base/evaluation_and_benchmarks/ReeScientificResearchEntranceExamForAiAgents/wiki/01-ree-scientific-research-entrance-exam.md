[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# REE: A Scientific Research Entrance Exam
**In one sentence:** REE is a 100-problem, 5-area, 23-domain benchmark that gives agents 12 hours to iteratively improve a working starter solution and scores them on a common 0–100 scale against an expert solution, on which Claude Opus 5.5 and GPT-6.1 Sol beat the expert on 86% and 81% of problems.
## Key points
- REE consists of 100 open-ended research problems spanning five broad scientific areas and 23 domains.
- Every problem is drawn from active research in its field and individually reviewed by domain experts.
- Each task is iterative improvement: the agent has up to 12 hours to improve a working starter solution.
- Results are scored on a common scale against an established expert solution evaluated under comparable conditions.
- Two of four frontier agents evaluated — Claude Opus 5.5 and GPT-6.1 Sol — outperform expert solutions on 86% and 81% of problems, across all five scientific areas.
- Both leading agents surpass the expert solutions within the first two hours on average.
- Their best solutions mostly tailor or combine established methods of the field.
---
## Paper header
**Covers:** title, authors, affiliations, arXiv ID

- Title: "REE: A Scientific Research Entrance Exam for AI Agents"
- Authors: Zeqi Zhou, Minghao Liu, Jiarui Liu, Qingcheng Zeng, Rui Yang, Tianyu Liu, Zetao Yang, Wenqiang Zu, Enduo Zhao, Heng-Jui Chang, Lun-Hsin Kuo, Meng-Fu Chen, Haokai Zhao, Weijia Zhang, Jen-Tse Huang, Stephen Huang, Eli Cheung, Zhijing Jin, Mona Diab, Weihao Xuan.
- Affiliations listed: TokenWave AI; The University of Tokyo; Carnegie Mellon University; Northwestern University; Weill Cornell Medicine; Yale University; Nanyang Technological University; Monolith Management, US; Stanford University; California Institute of Technology; Harvard University; University of New South Wales; Johns Hopkins University; University of Toronto.
- arXiv: `2611.34646v1 [cs.AI] 25 Nov 2026`
- Data: https://huggingface.co/datasets/Tokenwave-AI/REE

## Abstract — benchmark claim
**Covers:** abstract paragraph

Verbatim core claim:

> "Autonomous research agents are emerging as a promising approach to scientific problem-solving across disciplines, owing to their growing ability to improve a solution through repeated experiments."

> "Evaluating this ability requires benchmarks that pose open-ended research problems and measure improvements over established scientific methods."

Benchmark definition from abstract:

> "We introduce REE (Research Entrance Exam), a benchmark that tests AI agents on scientific research. It consists of 100 open-ended research problems spanning five broad scientific areas and 23 domains."

Quality and task setup:

> "To ensure high quality, every problem is drawn from active research in its field and individually reviewed by domain experts."

> "Each problem is posed as a task of iterative improvement: an agent has up to 12 hours to improve a working starter solution, and REE scores the result on a common scale against an established expert solution evaluated under comparable conditions."

Headline results:

> "By this measure, two of the four frontier agents we evaluate, Claude Opus 5.5 and GPT-6.1 Sol, outperform the expert solutions on 86% and 81% of problems, across all five scientific areas."

> "Their runs also show how they do so: both agents surpass the expert solutions within the first two hours on average, and their best solutions mostly tailor or combine established methods of the field."

> "REE thus provides a unified framework for evaluating autonomous scientific research, capturing both improvements over established methods and the research processes behind them."

## Introduction (opening)
**Covers:** Section 1 opening paragraphs

Definition:

> "Autonomous research agents are AI systems that propose methods, run experiments, and refine their solutions to a research problem with little human guidance."

Context: their role is growing "from supporting single steps, such as searching the literature or writing code, to carrying out this whole cycle", and "Results produced in this way have begun to hold up under experimental validation and peer review (Gottweis et al., 2026; Yamada et al., 2025)."

Iterative improvement cycle as stated:

> "The agent starts from a working solution and a measurable objective, proposes a change, tests it, keeps the change if the result improves, and repeats this cycle many times."

Prior evidence cited: "AlphaEvolve applied this cycle to more than fifty open problems in analysis, geometry, combinatorics, and number theory, and it improved the best known solution on 20% of them (AlphaEvolve team, 2025; Novikov et al., 2025)."

## Figure 1 — An REE task in four steps
**Covers:** Figure 1 diagram and caption

Four steps shown:

| Step | Label | What happens |
|---|---|---|
| 1 | Task — What the agent receives | Problem statement (problem, input/output, metric); starter solution (working program on a simple method); development data (to fit/tune methods and measure progress); environment (offline container with checker and fixed compute) |
| 2 | Iterative improvement — Write, check, save, and repeat | A language model in an agent harness; write code, run checker, save version; repeat; versions evaluated at five checkpoints: 1h, 2h, 4h, 8h, 12h; offline, fixed time and compute |
| 3 | Held-out evaluation — Three solutions, graded alike | One grader (the field's own metric) evaluates starter solution, agent's solution, and expert solution on the same held-out test instances the agent never sees |
| 4 | One scale — Every metric on 0 to 100 | Score formula `B = 100 × ( v − vstart ) / ( vub − vstart )`; 100 = upper bound of the metric; B = agent's score on its final solution; E = expert baseline (expert solution); 0 = starter solution where the agent starts; margin `M = B − E`, win if `M > 0` |

Figure footer: "100 problems, 5 areas, 23 domains."

Verbatim caption:

> "Figure 1 An REE task in four steps. (1) The agent receives a problem statement, a starter solution, development data, and an offline environment with a checker. (2) It improves the solution iteratively for up to 12 hours, and its saved versions are evaluated at five checkpoints. (3) One grader evaluates the starter solution, the agent's solution, and the expert solution on the same held-out test instances. (4) Each metric value is mapped to a score from 0, the starter solution, to 100, the upper bound of the metric. The margin M = B − E compares the agent's score B with the expert baseline E."
