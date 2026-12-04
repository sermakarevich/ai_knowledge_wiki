> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Scaling Curves: Parallel Teams Keep Improving Where Parallel Agents Saturate
**In one sentence:** Parallel teams of ten beat parallel agents on 10 of 12 tasks at 100 agents and keep improving with budget, averaging 10% higher at 10 agents and 27% higher at 100 agents, because collaboration raises each sample's mean while keeping best-of-N sampling on its steep early part.
## Key points
- Figure 2 result: with Qwen3.8-27B, parallel teams of ten beat parallel agents on 10 of 12 tasks at 100 agents; brackets give the teams' gain at the largest budget both reach.
- Best-of-N over individual agents saturates quickly: 50 agents already reach 81% to 100% of the gain that 100 agents reach.
- Averaged over 12 tasks, parallel teams of ten score 10% higher than parallel agents at total budget 10 agents and 27% higher at total budget 100 agents.
- At 100 agents, ten teams of ten beat one team of 100 by 8% to 30%, and from 64 to 100 agents the one-big-team score drops on all four tasks where it was run.
- On two of those four tasks, one team of 100 even scores below the best of 100 independent agents; at fixed 100-agent budget the best team size lies in between, with ten teams of ten highest on three tasks and two teams of 50 on Graph Node Classification where both reached the maximum score.
- Statistical explanation: expected best-of-N is mean of one sample plus a variance gain growing with number of samples; parallel agents maximize variance gain but have low mean, one big team has high mean but is a single sample, parallel small teams balance both and stay on the steep early part of the best-of-N curve.
- At equal dollar cost, teams of the 27B model also beat the frontier model GPT-5.6-sol on 4 of 8 tasks.
---
## Figure 2: parallel teams beat parallel agents on 10 of 12 tasks
**Covers:** Figure 2 caption and surrounding text

Qwen3.8-27B parallel agents (blue) and parallel teams of ten (orange), plotted against Total agents (1, 25, 50, 75, 100).

> "Figure 2 Parallel teams beat parallel agents on 10 of 12 tasks at 100 agents. Qwen3.8-27B parallel agents (blue) and parallel teams of ten (orange). Brackets give the teams’ gain at the largest budget both reach."

## Why each baseline alone fails
**Covers:** Intro discussion of best-of-N and one big team

- Best-of-N sampling: "It runs N independent agents and keeps the one with the highest score." Cited as "one of the strongest methods when a verifier is available" but "best-of-N over individual agents saturates quickly. In our experiments, 50 agents already reach 81% to 100% of the gain that 100 agents reach."
- One big team: "Multi-agent systems split the work among agents with different roles", and "recent work grows such teams to hundreds or thousands of agents." But "A larger team does not give more samples to select from. It changes a single sample, and its score does not rise steadily with its size." Plus: "Large groups of people and of language models tend to converge on one solution and lose the diversity that exploration needs."
- Combination: "Each approach has one half of what we need. Best-of-N takes advantage of the variation across samples. A team lets its agents work together and reach better performance more efficiently. We introduce parallel agent teams, which combine the two by applying best-of-N to independent small teams of collaborating agents (Figure 1a)."

Verbatim headline result:

> "Each team is a small group of agents that share a forum. At the same budget of agents, parallel teams score higher than both parallel agents and one big team and keep improving as the budget grows (Figure 1b)."

Exact averaged numbers: "parallel teams of ten score 10% higher than parallel agents at a total budget of 10 agents and 27% higher at a total budget of 100 agents." And: "At 100 agents, ten teams of ten beat one team of 100 by 8% to 30%. At equal dollar cost, teams of a 27B model also beat the frontier model GPT-5.6-sol on 4 of 8 tasks."

## Statistical intuition: mean plus variance gain
**Covers:** Simple statistical model paragraph

> "A simple statistical model of best-of-N explains why parallel small teams win. The expected best of several samples is the mean score of one sample plus a gain from variance, which grows with the number of samples the budget buys."

- "Parallel agents collect the largest gain from variance because they draw the most samples, but each agent has a low mean."
- "One big team has a high mean, but it is a single sample and wastes the gain from variance, and a larger team does not guarantee a higher mean."
- "Parallel small teams balance the two. Each team has a much higher mean than an agent, and several teams still collect most of the gain from variance."
- Budget mechanism: "At a given budget they draw fewer samples than parallel agents because each team costs several agents, so their best-of-N curve is still on its steep early part, where each additional sample raises the best result the most."

> "Collaboration raises the mean score of each sample, and sampling turns the variance across samples into gains. Parallel agent teams get both and keep improving where best-of-N over individual agents has saturated, offering a simple way to scale test-time compute further."

## Definitions: best-of-N, agent teams, parallel agent teams
**Covers:** Section 2 Parallel Agent Teams

Best-of-N sampling: tasks have "a verifier that scores any candidate solution so that the best of several candidates can be found without human judgment." For a fixed model, "drawing more independent responses and keeping the best steadily improves performance." Let X be score of one sample, "such as one agent, defined as the score of its best verified submission." Reported metric:

E max Xi, 1≤i≤N  (1)

Estimated "from a pool of L runs by taking every subset of N runs and averaging its best score over all (N L) subsets." With sorted scores v(1) ≤ ... ≤ v(L), "this average is sum_i v(i) (i-1 choose N-1)/(L choose N)." Worked example from chunk: "Take five runs that score 2, 4, 5, 7 and 9. Their expected best is 5.4 for one run (the mean), 7.1 for two and 9 for all five."

Agent teams: "Instead of working alone, agents can work together as a team on the same task." Mainly flat teams, "in which peers share progress through a common log or memory." Each agent "has its own sandbox and context but shares a forum where any agent can post and read notes at any time. There are no roles, no manager and no assigned work." Team score "is the best verified submission of any member (Appendix E)." Section 6 studies a manager-assigned alternative.

Parallel agent teams: "combine the two by applying best-of-N to independent teams (Figure 1a), so a sample is one team." Compute measured "as a budget of B agents that each run for the same fixed time. It buys N = B/k teams of size k." The family spans "Parallel agents (k = 1) and one big team (k = B) are the two ends of this family, and parallel teams lie in between." Default: "We use teams of ten unless stated otherwise and study the team size in Section 3.1."

## Setup and tasks behind the curves
**Covers:** Section 3 setup + Table 1

- 12 long-horizon optimization tasks from six benchmarks, spanning "nine domains from GPU kernels to formal mathematics (Table 1)."
- Per task: "an agent gets a description, a working environment and a scorer it can call and then improves its submission for 12 hours."
- Harness: "Each agent runs in the Codex harness inside its own sandbox."
- Models: "Our main model is Qwen3.8-27B. Section 5 repeats the comparison with a stronger model, DeepSeek V4.1 Flash, and Section 3.4 compares against GPT-5.6-sol."
- Sample sizes: "Each task has about 100 independent runs and 10 teams of ten, and four tasks also have single teams of 16 to 100 agents (Appendix D)."

Table 1 — The 12 tasks. Higher is better for every metric.

| Task | Benchmark | Domain | Metric |
|---|---|---|---|
| Dabic Gravity Inversion | EdgeBench | Geophysics | points 0–100 |
| Borden Source Inversion | EdgeBench | Hydrogeology | points 0–100 |
| Graph Node Classification | EdgeBench | Machine learning | points 0–100 |
| Ad Placement Optimization | EdgeBench | Heuristic optimization | points 0–100 |
| Carleson Formalization | EdgeBench | Math formalization | points 0–100 |
| MoE Load Balance | MLS-Bench | ML systems | reward 0–1 |
| Active Learning | MLS-Bench | Machine learning | reward 0–1 |
| Browser Exploit | ExploitBench | Cybersecurity | ladder 0–16 |
| KDA Chunk Forward | KernelBench | GPU kernel optimization | 1/latency |
| Kimi-Linear Decode | KernelBench | GPU kernel optimization | 1/latency |
| SwinMLP BF16 | KernelBench-Verified | GPU kernel optimization | speedup |
| Multiscale Cantilever | TopOpt | Structural design | Cref / C |

## Figure 3: average keeps improving for longer
**Covers:** Figure 3 caption and description

> "Figure 3 Averaged over 12 tasks, parallel teams score higher and keep improving for longer. Qwen3.8-27B parallel agents (blue) and parallel teams of ten (orange). (a) Expected best score normalized by that of ten agents. The gap widens with the budget. (b) Parallel teams gain more from each added agent."

Axes as given in chunk: (a) best score from 1.0 to 1.4 vs Total agents 10–100; (b) Score improvement per added agent (%) from 0.0 to 1.2 vs Total agents 20–100.

## Better than one big team at 100 agents
**Covers:** Section 3.1 Better than one big team

- "Figure 1b adds one team of B agents on the four tasks where we ran one big team. Its score rises at first but not steadily. From 64 to 100 agents it drops on all four tasks."
- "At 100 agents, ten teams of ten beat one team of 100 on all four tasks by 8% to 30%, and on two tasks one team of 100 even scores below the best of 100 independent agents."
- "Figure 4 holds the budget at 100 agents and varies the team size. The best size lies in between on every task. Ten teams of ten score highest on three tasks, and two teams of 50 on Graph Node Classification, where both reached the maximum score."
- Pointer: "Section 4 explains why both ends lose."

**Covers:** Figures 1b, 2, 3, 4; Sections 2 to 3.1; Table 1 (chunk 02-1-4-8-1-25-50)
