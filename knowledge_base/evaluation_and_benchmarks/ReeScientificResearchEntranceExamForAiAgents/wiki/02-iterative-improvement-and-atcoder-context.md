[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Iterative Improvement and the AtCoder Context
**In one sentence:** The chunk motivates REE by noting agents already win iterative score-refinement contests, defines recursive self-improvement as the stakes, shows evaluation shifting to multi-hour improvement while science lags, and previews REE as 100 open-ended science problems with a 12-hour, 0–100, expert-referenced protocol where frontier agents already beat experts but stay far from the upper bound.
## Key points
- In a four-hour AtCoder Heuristic Contest, an agent took first place ahead of 804 human participants by refining a program against a score (Sakana AI, 2026).
- When the object being improved is the agent itself, the cycle is called recursive self-improvement (RSI), which draws attention because a self-improving agent could speed up all later work (Srikanth et al., 2026).
- Evaluation is moving toward iterative improvement in ML/computing, with benchmarks measuring open-ended improvement over hours instead of one attempt, some explicitly as a step toward RSI (Wijk et al., 2025; Chan et al., 2025; Imajuku et al., 2025; Meng et al., 2026; Chi et al., 2026).
- Most science benchmarks still check output against a known answer or pass criterion, and the few measuring improvement cover limited domains, so measuring iterative improvement across the sciences has received little attention.
- REE poses 100 open-ended research problems across 23 domains in five scientific areas, each problem posed, evaluated, and studied by its community, keeping the field's objective and metric, and reviewed by domain experts.
- Each task gives a problem statement, working starter solution, and development data, allows up to 12 hours with a checker scoring revisions on dev data, then scores the final solution 0–100 on held-out test instances (0 = starter, 100 = metric upper bound).
- Expert solutions — established human-designed solutions such as competition entries or published methods — average 24.4, while Claude Opus 5.5 scores 39.6 and GPT-6.1 Sol 38.2, beating the expert on 86% and 81% of problems and in every one of the five areas.
- Both leaders surpass experts on average within two hours and reach 87% of their final score within four hours, mostly by tailoring the standard method (51%) or combining existing methods (45%), yet 39.6 is still less than halfway to 100.
---
## AtCoder result and recursive self-improvement
**Covers:** chunk opening anecdote and RSI framing

> "in a four-hour AtCoder Heuristic Contest, where participants refine a program against a score, an agent took first place ahead of 804 human participants (Sakana AI, 2026)."

- In both cases the object being improved is "a solution to a given problem."
- "When it is the agent itself, the cycle is known as recursive self-improvement (RSI), a direction that now draws wide attention because an agent that improves itself could speed up all of its later work (Srikanth et al., 2026)."

## Evaluation shift and the gap in the sciences
**Covers:** iterative-improvement benchmarks vs. science benchmarks

- "Evaluation is moving toward iterative improvement as well, most clearly in machine learning and computing, where a growing number of benchmarks measure open-ended improvement over hours in place of a single attempt, some of them explicitly as a step toward RSI (Wijk et al., 2025; Chan et al., 2025; Imajuku et al., 2025; Meng et al., 2026; Chi et al., 2026)."
- "For scientific problems, however, evaluation has not yet followed to the same extent."
- "Most benchmarks in the sciences still check an agent's output against a known answer or a pass criterion (Tian et al., 2024; Chen et al., 2025), and the few that measure improvement cover a limited range of scientific domains (Wang et al., 2026; Zhong et al., 2026)."
- Conclusion stated: "Measuring iterative improvement across the sciences has therefore received little attention so far."

## REE in brief: 100 problems, five areas
**Covers:** REE definition and problem design

- "We introduce REE (Research Entrance Exam), a benchmark for AI agents that measures iterative improvement on 100 open-ended research problems across the sciences (Figure 1)."
- Five areas: "mathematics and computing, physical sciences and engineering, life and health sciences, earth and environmental sciences, and language, society and culture" across 23 domains.
- Name rationale: "We call REE an entrance exam because it asks an agent to do what a field expects of a new researcher, which is to take one of the field's problems and improve on its established solution."
- Each problem "is one that its scientific community poses, evaluates, and continues to study, it keeps the objective and the evaluation metric of its field, and it has been reviewed by domain experts."
- Open-ended means "a solution is a program scored by how far it improves a quantitative metric, and it is never simply marked right or wrong."

## Task format and 0–100 scale
**Covers:** 12-hour protocol, starter/dev/held-out, expert reference

- Input: "The agent receives a problem statement, a working starter solution, and development data on which it can develop and test its methods."
- Budget and scoring during run: "It then has up to 12 hours to improve the solution, and a provided checker scores each revision on the development data."
- Final test: "The final solution is evaluated on held-out test instances that the agent never sees."
- Scale: "It receives a score from 0 to 100, where 0 is the starter solution and 100 is the upper bound of the problem's metric, such as the highest F-score that any output can attain against the labels of two annotators."
- Human reference: "each problem also has an expert solution, an established human-designed solution such as a competition entry or a method published for the problem."
- Comparability fix: "Because published results were obtained on other test data, we evaluate each expert solution ourselves on the same test instances and under comparable conditions."
- Over-time tracking: "We also evaluate the intermediate solutions that an agent saves during a run," which "shows how its progress develops over time."

## Table 1: how REE compares
**Covers:** Table 1 caption, legend, and rows

Table caption and legend as given:

> "Table 1 REE combines a human reference evaluated under comparable conditions, held-out evaluation, and evaluation over time, and it covers 23 scientific domains. Horizon: wall-clock time of one agent run. Human reference: the human result that agents are compared with. ✓ means it is evaluated under conditions comparable to the agent's, and Agent4Sci's ∼ marks a published best model that is re-run as the agent's starting point. Held-out: the test instances are hidden from the agent, and it receives no score on them during the run. Over time: solutions are also evaluated at intermediate times. ✓ yes, ∼ in part, × no, – not applicable."

| Benchmark | Tasks | Fields | Horizon | Human reference | Held-out | Over time |
|---|---|---|---|---|---|---|
| MLE-bench (Chan et al., 2025) | 75 | ML engineering on Kaggle problems from many fields | 24 h | ∼ Kaggle leaderboard, recorded | ∼ | ∼ |
| RE-Bench (Wijk et al., 2025) | 7 | ML R&D | 8h | ✓ live experts, same VMs | ∼ | ✓ |
| PaperBench (Starace et al., 2025) | 20 | ML | 12 h | ∼ 8 ML PhDs on 4 papers | – | ∼ |
| MLRC-Bench (Zhang et al., 2025) | 7 | ML | 5–10 h | ∼ top entry, recorded or re-run | ✓ | ∼ |
| ALE-Bench (Imajuku et al., 2025) | 40 | Heuristic optimization | 4h | ∼ contestants, recorded | ✓ | ∼ |
| AIRS-Bench (Lupidi et al., 2026) | 20 | ML | 24 h | ∼ literature state of the art, quoted | ∼ | ∼ |
| NatureBench (Wang et al., 2026) | 90 | 6 science domains | 4 h | ∼ paper state of the art, quoted | ∼ | ∼ |
| Agent4Sci (Zhong et al., 2026) | 25 | 11 science domains | 12 h | ∼ published best, re-run as the start | ✓ | ∼ |
| FrontierCS 2 (Mang et al., 2026) | 48 | 13 CS domains | 5h | ✓ authors' code, same held-out suite | ✓ | ✓ |
| LHTB 2.0 (Li et al., 2026) | 77 | 13 domains | 3h | × | ✓ | ✓ |
| RSI-Exam (RSI-Exam Team, 2026) | 88 | 6 domains | 12 h | ∼ reference set to 0.6, where one exists | ✓ | ∼ |
| REE (ours) | 100 | 23 domains | 12 h | ✓ expert solution, comparable conditions | ✓ | ✓ |

## Headline results preview
**Covers:** four-agent evaluation preview in the chunk

- Agents: "we evaluate four frontier agents: Claude Opus 5.5, GPT-6.1 Sol, GLM-5.3, and Grok 4.7, each a language model running in an agent harness."
- Means: "The expert solutions score 24.4 on average, and the two leading agents, Claude Opus 5.5 and GPT-6.1 Sol, score 39.6 and 38.2."
- Win rates and breadth: "They outperform the expert solution on 86% and 81% of problems, and their mean score is above that of the expert solutions in each of the five scientific areas."
- Speed: "On average, both leading agents surpass the expert solutions within two hours and reach 87% of their final score within four hours."
- Method source: "Their best solution on each problem mostly builds on existing methods, tailoring the standard method of the field on 51% of problems and combining existing methods on 45%."
- Separation and headroom: "The other two agents, GLM-5.3 and Grok 4.7, score 28.6 and 25.3, close to the expert solutions, which shows that REE separates current agents." And "even the highest mean score, 39.6, is less than halfway to the upper bound of 100."

## Stated contributions
**Covers:** three contribution bullets

- "A Benchmark of Open-Ended Research Problems across the Sciences. REE extends the evaluation of iterative improvement to the sciences, with 100 open-ended research problems in five scientific areas and 23 domains, each reviewed by domain experts. We release all problems with their data, graders, and starter and expert solutions."
- "A Common Scale with a Human Reference. REE scores every agent on one scale shared by all problems and against an expert solution evaluated under comparable conditions, and it follows each run over time. Results are therefore comparable across fields, with human work, and over the course of a run."
- "Findings on Frontier Research Agents. The leading agents already outperform the expert solutions on most problems and in every scientific area. They do so early in a run and mostly by building on existing methods, and they remain far from the upper bound."

## Related-work framing inside the chunk
**Covers:** Section 2 opening and human-reference taxonomy

- ML-centered long-horizon work: "RE-Bench evaluates agents on seven open-ended machine-learning research engineering environments (Wijk et al., 2025), and MLE-bench draws its tasks from Kaggle competitions (Chan et al., 2025)."
- Extension: "Related benchmarks extend this setting to heuristic optimization and computer science (Imajuku et al., 2025; Mang et al., 2026), and a recent group frames the improvement of training data, training algorithms, or working methods as a step toward recursive self-improvement (Meng et al., 2026; Chi et al., 2026; RSI-Exam Team, 2026)."
- Science contrast: "Benchmarks on scientific problems, in contrast, have mostly checked an agent's output against a known answer or a pass criterion (Tian et al., 2024; Chen et al., 2025; Majumder et al., 2025; Center for AI Safety et al., 2026; Glazer et al., 2024)."
- New science move: "Agent4Sci covers 25 tasks in 11 scientific domains (Zhong et al., 2026), and NatureBench builds 90 tasks in six domains from Nature-family papers (Wang et al., 2026)." Claim: "REE extends this breadth further, to 100 problems in five areas and 23 domains, including language, society and culture."
- Three kinds of human reference: (1) "a recorded competition result, such as the Kaggle leaderboards in MLE-bench and the contest rankings in ALE-Bench"; (2) "a result quoted from the literature, such as the published state of the art in AIRS-Bench and NatureBench"; (3) "a human result produced under the agent's conditions, which removes this difference."
- Examples of kind 3: "RE-Bench runs human experts on the same machines (Wijk et al., 2025), and FrontierCS 2 evaluates the code released with a paper on the same held-out suite (Mang et al., 2026)." Caveat: "Agent4Sci also re-runs the published best model, but it uses this model as the agent's starting point rather than as a separate reference (Zhong et al., 2026)."
- REE placement: "REE belongs to the third kind and provides such a reference for every problem, as an established human-designed solution that is evaluated separately from the agent under comparable conditions."
