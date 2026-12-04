> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Scaling Results and Emergent Self-Organized Cooperation
**In one sentence:** Beyond test-pass gains, worker trajectories show new forms of self-organized cooperation emerging as the organization grows from 8 to 1,024 agents, broadening from peer coordination to integration management, standardized workflows, and organization-scale role specialization.
## Key points
- All workers follow the same loop and receive the same prompt except for worker IDs, yet new self-organized cooperation progressively emerges as the organization grows.
- At 8 agents, workers coordinate implementation with peers: agreeing on a concrete technical interface and independently implementing conforming components (gromacs), and discovering and resolving overlapping claims themselves (FFmpeg).
- At 32 agents, workers manage integration across multiple workers: joint work on one contribution with peer approval withdrawn after a concrete counterexample, author fix, re-review, and merge (PHP-src), plus broader peer participation in integration communication.
- At 128 agents, self-organized specialization and workflow standardization emerge: choosing reviewers by relevant prior experience and reusing review relationships, transferring integration responsibility to a peer who resolves conflicts, validates, and merges, and negotiating and reusing standardized integration protocols (pandoc).
- At 1,024 agents, role specialization reaches organization scale: multiple workers serve as integrators or share technical-area expertise, enabling selection among candidate integrators and takeover after a failed attempt, strengthening robustness by avoiding dependence on any individual worker.
- Scaling experiments use the same agent model GPT-5.6-sol (high) with a 6h budget: 1 to 128 agents on the five hardest ProgramBench tasks raises mean final test-pass rate from 19.31% to 28.78% (about 49% relative improvement), and in pandoc 1,024 agents raises the final rate from 33.89% with 1 agent to 55.06%.
- Larger organizations generally achieve higher test-pass rates earlier, reducing latency to a given performance level, as shown over the first 2h of the 6h runs in Figure 6.
---
## Reference repositories and scaling trajectory
| Task | Commit | Files | Lines of code | Code size (MB) |
|---|---|---|---|---|
| FFmpeg [17] | 360a402 | 10,090 | 1,549,005 | 75.51 |
| gromacs [18] | 665ea4c | 8,982 | 815,539 | 47.30 |
| pandoc [1] | 5caad90 | 2,767 | 104,336 | 4.86 |
| PHP-src [19] | c891263 | 26,266 | 2,812,757 | 119.76 |
| ctags [20] | 243595e | 7,313 | 246,228 | 9.15 |

Table 1: Reference repository size of the five hardest tasks in ProgramBench.

Figure 6: Test-pass rates over time with 1 to 128 agents on the five hardest ProgramBench tasks during the first 2h of the 6h runs. Larger organizations generally achieve higher test-pass rates earlier.

Scaling headline numbers from the chunk: with GPT-5.6-sol (high) and 6h budget, 1 to 128 agents raises mean final test-pass rate from 19.31% to 28.78%, an approximately 49% relative improvement; in pandoc, scaling to 1,024 agents raises the final test-pass rate from 33.89% with 1 agent to 55.06%.

## 8 agents: coordinating implementation with peers
In gromacs, workers announced a module interface and independently implemented command modules that followed it. In FFmpeg, one worker changed its scope and took on complementary work after discussing the overlap issue with a peer.

## 32 agents: managing integration across multiple workers
In PHP-src, several peers initially approved a contribution; another worker found a concrete counterexample, so the earlier approval was withdrawn, the author fixed the problem, peers reviewed again, and a peer merged it. Workers also became more active in managing integration, with a broader set of peers participating in the communication.

## 128 agents: specialization and workflow standardization
Workers choose reviewers based on relevant prior experience and reuse these review relationships over time. They can transfer responsibility for integrating a contribution to a peer who resolves conflicts, validates the combined work, and merges it. In pandoc, two workers established a standardized integration protocol: the author updated and tested a branch, then sent its commit hash for peer validation and merge; this protocol was later reused by other workers. After some failures, workers revised the protocol: they agreed to give the peer permission to perform the entire update, test, check, and merge cycle, and peers explicitly accepted and carried out this revised procedure for new pull requests.

## 1,024 agents: role specialization at organization scale
In pandoc, multiple workers served as integrators: a worker could contact several candidate integrators, select the first valid responder, cancel the other requests, and hand over the code to be integrated only after this selection. Workers specializing in the same technical area can recover and take over work after another worker's attempt fails, strengthening robustness by avoiding dependence on any individual worker.

The chunk summarizes: "As the organization grows, cooperation becomes broader in scope, extending from coordinating implementation to managing integration, standardizing workflows, and developing specialized roles at organization scale." It adds that "these forms of cooperation are entirely self-organized: workers themselves choose collaborators, divide responsibilities, and establish and revise their workflows through peer interactions."

**Covers:** Table 1 (five hardest ProgramBench tasks) through Conclusion scaling numbers; emergent-cooperation observations at 8 / 32 / 128 / 1,024 agents.
