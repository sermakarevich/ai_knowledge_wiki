[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Introduction: Parallel Agent Teams
**In one sentence:** For tasks where a verifier can score every attempt and only the best solution matters, sampling many small teams of agents in parallel and keeping the best team's result beats both Best-of-N over individual agents and one large collaborating team.
## Key points
- Test-time scaling is studied for tasks where a verifier scores every attempt and only the best solution matters (e.g. fastest kernel or finished proof).
- Two common ways to spend compute are compared: Best-of-N over individual agents (run many independent agents, keep the best) and one big collaborating team.
- Best-of-N over individual agents saturates quickly, while one large team can score higher but stops improving as it grows.
- The proposed method, parallel agent teams, samples many small teams in parallel and keeps the best team's result.
- Tested on 12 long-horizon tasks spanning GPU kernels, formal proofs, and exploit development, with a 27B model and a budget of 100 agents.
- Parallel teams of ten beat parallel agents on 10 of 12 tasks and beat one team of 100 on all four tasks where such large teams were run.
- At equal dollar cost, the same parallel teams beat a frontier model on half the tasks.
- The stated statistical intuition is that individual agents lose from low mean across many samples, one large team loses because a single sample gets no gain from variance, and many small teams balance high mean with gain from variance.
---
## The two standard ways to spend test-time compute
**Covers:** Intro framing: Best-of-N vs one big team vs parallel small teams

> "Test-time scaling improves the performance of a fixed model by spending more computation at inference. There are two common ways to spend it on agents when a verifier can score every attempt. Best-of-N sampling runs many independent agents and keeps the best result but saturates quickly. One large team of collaborating agents can score higher but stops improving as it grows."

- Context given: "Test-time compute lets a fixed pre-trained model do better by spending more computation at inference" and "only the best solution matters."
- Examples given for why only the best matters: "only the fastest kernel or the finished proof matters" and "a scorer can check each attempt automatically."
- Figure 1(a) frames the three options as: "Best-of-N over individual agents", "One big team", and "Best-of-N over small teams (ours)", where "A verifier keeps the best solution."

## Parallel agent teams: the proposal
**Covers:** Intro framing: Best-of-N vs one big team vs parallel small teams

> "Can we get the best of both? Our method, parallel agent teams, does so by sampling many small teams in parallel and keeping the best team's result."

- Code link stated in chunk: https://github.com/modal-projects/parallel-agent-teams-scaling
- Authors listed: Junlin Wang, Haozhe Chen, Ang Li, Rahul Chalamala, Zhuang Liu (Duke University, Modal Labs, Princeton University, New York University; equal contribution noted for Wang and Chen).
- Paper identifier in chunk: arXiv:2611.09798v1 [cs.AI] 6 Nov 2026.

## Test setup and headline results
**Covers:** Intro framing: Best-of-N vs one big team vs parallel small teams

| Fact | Exact value from chunk |
|---|---|
| Tasks | 12 long-horizon tasks "from GPU kernels and formal proofs to exploit development" |
| Model | 27B model (Figure 1(b) labels it Qwen3.8-27B) |
| Budget | 100 agents |
| Team size highlighted | teams of ten |
| Parallel teams vs parallel agents | win on 10 of 12 tasks |
| Parallel teams vs one team of 100 | win on all four tasks where large teams were run |
| Parallel teams vs frontier model | win on half the tasks at equal dollar cost |

## Figure 1: sample small teams, not agents or one big team
**Covers:** Intro framing: Best-of-N vs one big team vs parallel small teams

> "Figure 1 Sample small teams, not agents or one big team. (a) Three ways to spend the same agents. A verifier keeps the best solution. (b) Qwen3.8-27B on four tasks. Parallel agents (blue) flatten quickly, one big team (green) rises and falls with its size, and parallel teams of ten (orange) keep improving. Brackets give the gain of parallel teams over each baseline at the largest budget both reach."

Figure 1(b) panels and bracket gains as printed in the chunk:

| Panel | Gain brackets shown |
|---|---|
| Geophysics (Dabic Gravity Inversion, EdgeBench) | +4% |
| Hydrogeology (Borden Source Inversion, EdgeBench) | +26%, +4%, +22% +30% |
| Machine learning (Graph Node Classification, EdgeBench) | +16%, +8% |
| GPU kernel optimization (KDA Chunk Forward, KernelBench) | +40%, +9% |

Curves plotted as Score vs Total agents from 1 to 100 for three series: "Parallel agents", "One big team", "Parallel teams".

## Statistical intuition
**Covers:** Intro framing: Best-of-N vs one big team vs parallel small teams

> "A simple statistical model shows that individual agents lose because their many samples have a low mean and that one large team loses because a single sample gets no gain from variance. Sampling many small teams in parallel balances a high mean with the gain from variance."

- Conclusion stated: "Parallel agent teams thus offer a more effective way to scale test-time compute."
