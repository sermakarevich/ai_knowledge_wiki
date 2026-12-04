[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Restarts, Efficiency Fixes, and Search-Design Findings
**In one sentence:** One bundled warm restart raised throughput 3.6× and cut GPU-lock time per scored candidate 71%, and three controlled search-design comparisons show the LLM controller wins by making 2.4× more correct attempts while mandatory guidance and structural steering give no measured lift.
## Key points
- Across one warm restart on matched hours and the same GPUs (before = 1.0), throughput rose 3.6× and GPU-lock time per scored candidate fell 71%, but the restart bundled several changes whose split was not measured.
- Warm restarts keep search memory (archive and ledger) outside the agents, so each controller re-reads its archive and continues from its best kernels; agents-only relaunches later cost a few minutes of agent downtime.
- Checking only new bests and sent rows cut robustness checks per landed candidate from 0.66 to 0.27; about 95% of new bests were still checked within minutes of landing and 95.9% of those were robust.
- Passing large parents as files instead of pasted text cut context written by first prompts 88–96%, while candidates per hour stayed about the same in matched before/after windows.
- At equal 24 h wall time on the Phase 1 harness, the LLM controller beat a coded UCB-style tree on 35 of 38 paired problems (34 at a strict 24 h cut) by making 2.4× as many correct attempts, not by better per-attempt picks.
- Making optional reference docs and skills mandatory raised their use 4.3× but gave no lift: geomean gated/control ratio 0.981 over 233 pairs (~23 h, Phase 2), with control ahead 126 vs 107.
- Across the 235 final-run problems, 41 best paths (17%) contain a step ≥10% slower than its parent, and on 75 paths (32%) the search extended a node below 0.9× the run's best at that moment, motivating keeping slower nodes.
---
## Bundled restart: 3.6× throughput, −71% GPU-lock time
**Covers:** Figure 6 (§5.1 context)

- Figure 6 caption: "Throughput rose 3.6× across one warm restart, and GPU-lock time per scored candidate fell 71%. Matched hours on the same GPUs, before = 1.0."
- "The restart bundled several changes; the split between them was not measured."
- LESSON: "Agent count measures demand. What made tries useful was reliable, fast feedback on each one: a correct measurement that the next attempt could build on. The same rate explains the controller's win in §6.1."

## 5.2. Warm Restarts Keep Progress
**Covers:** §5.2

- CHALLENGE: "A long run must absorb fixes, checks and hardware without losing progress."
- INTERVENTION: "Search memory lives outside the agents, in each run's archive and ledger. A warm restart applies one change and relaunches the agents on the same run. Each controller then re-reads its archive and continues from its best kernels."
- Process note: "The final run took its fixes through more than a dozen warm restarts and never started over."
- After one restart kept agents down for hours, the team "adopted a relaunch kit and a rule: one gate-able change per launch."
- MEASURED: "Agents-only relaunches later cost a few minutes of agent downtime."
- LESSON: "Memory outside the model makes the harness something you can iterate on. 'The method' then becomes an ordered sequence of versions, so we publish the sequence."

## 5.3. Verify What You Might Ship
**Covers:** §5.3

- Change: "Checking new bests and sent rows, instead of every candidate, cut robustness checks per landed candidate from 0.66 to 0.27."
- CHALLENGE: "When children ran the robustness check themselves, at about 0.77 checks per candidate, it took an estimated quarter of lock time while the lock was the bottleneck."
- INTERVENTION: "Plain code checks each run's new best automatically, and every sent row gets the full check. Other candidates still pass the local correctness test."
- MEASURED: "We compared before and after, inside the first warm restart. About 95% of new bests were still checked, within minutes of landing, and 95.9% of those were robust."
- LESSON: "Put verification where the decision is, and measure the coverage you give up."

## 5.4. Pass Parents as Files, Not Text
**Covers:** §5.4

- Change: "Passing large parents as files cut the context written by first prompts 88–96%."
- CHALLENGE: "Each child received its parent's full solution in its first prompt. Pasted parents made up most of the first prompt's context."
- INTERVENTION: "In a late restart, large parents arrive as files with only their paths in the prompt. Three smaller changes shipped in the same restart."
- MEASURED: "In matched windows before and after, candidates per hour stayed about the same."
- LESSON: "With over a thousand agents running, context size matters across the whole fleet. Measure what fills the context. Here the change kept the same throughput with far less context written by first prompts."

## 6. Search-Design Findings
**Covers:** §6 + Table 5

- "Three controlled comparisons test the search itself (Table 5): an LLM controller against a coded UCB style tree, mandatory against optional reference docs and skills, and structural steering of stuck runs."
- "All three ran on pre-final harness versions or as short screens, with one run per arm; we did not repeat them on the final harness. Appendix E gives each test in full."
- Table 5. "Design comparisons. All rows compare the official tb against local kernel timings. Phase 1 and Phase 2 are pre-final harness versions (Appendix E)."

| Comparison | n | Horizon | Effect | Verdict |
|---|---|---|---|---|
| LLM controller vs coded UCB style tree | 38 pairs | 24 h per arm, Phase 1 | better on 35 of 38 at equal time; better on 15 of 38 at equal count | wins by 2.4× correct attempts |
| Mandatory vs optional reference docs and skills | 233 pairs | ~23 h, Phase 2 | ratio 0.981; control ahead 126 vs 107 | no measured lift |
| Structural steering of stuck runs | 4 runs | 210 min, final run | −0.30% to +0.05% | screening null; not shipped |

- "Appendix E gives every test in full, with its p-values and confounds."

## 6.1. The Controller Wins by Making More Attempts
**Covers:** §6.1 + Figure 7

- "At equal wall time, the LLM controller beat a coded UCB style tree on 35 of 38 paired problems. It won by making 2.4× as many correct attempts, not by better picks."
- Setup: "Both arms used the same Claude child agents (the tree's children got no direction) and the same archive design, with one archive per arm. Each had a 24 h budget on the Phase 1 harness, with 40 problems across the four boards (Figure 7)."
- "The controller was better on 34 of 38 if both arms are cut exactly 24 h after launch."
- "At an equal candidate count, the arms are about even. Over its first candidates, as many as the tree made, the controller did better on 15 problems and worse on 23 (16 and 22 against a locally timed baseline)."
- "Per attempt, the controller picks about as well as the tree. The lead comes from making more attempts in the same time: full batches every round with LLM-chosen directions, and no width narrowing (Appendix E.1). This is the limit of §5.1 again."
- Figure 7: "At an equal wall-clock budget, the LLM controller beat the coded UCB style tree on 35 of 38 problems (34 at a strict 24 h cut). Each stem is one problem's best local speedup ratio, log scale." Geomean ratio 1.14×; example stem 5.04×; tree ahead on 3.

## 6.2. Added Guidance Gave No Measured Lift
**Covers:** §6.2 + Figure 8

- "Making the optional reference docs and skills mandatory raised their use 4.3× but not the final best speedups."
- Setup: "On the Phase 2 harness experiments, both arms ran all 235 problems at the same time, each on half of the fleet, for about 23 h. Over 233 pairs, the geomean ratio of gated to control was 0.981 (Figure 8)."
- Final-run optional use: "use in the final run fell from 13.6% of child sessions (our skill) in the first 5% of the run's time to under 2% after the first 10%. Over the whole final run, 1.19% of child sessions opened our skill and 0.83% the public wiki."
- "A structural-change instruction for stuck runs also showed no effect in a screening test, and we did not ship it."
- "The result agrees with goal-only prompting [5] and contrasts with reports that harness-supplied knowledge helps [10]. Two confounds worked against the gated arm (Appendix E.3)."
- Figure 8: "(a) Share of child sessions opening each reference, 13.6% at first and under 2% after the first 10%; (b) 233 A/B pairs, geomean ratio 0.981." Panel (b): mandatory ahead on 107, optional ahead on 126.
- LESSON: "Under these conditions, more reliable attempts per hour paid off measurably, and added guidance did not."

## 7. Case Studies: Slower Kernels Led to the Best (opening only)
**Covers:** §7 opening (Figure 9 caption partial; cases cut off in this chunk)

- "Many final kernels descend from tries that were slower than predecessors. Across the 235 final-run problems, 41 best paths (17%) contain a step that lost at least 10% of local speed against its parent, and on 75 (32%) paths, the search at least once extended a node that was below 0.9× the run's best at that moment (local timing, as of 2026-11-11; Figure 9)."
- Scope note for cases: "Four problems below show why keeping such nodes paid off; a fifth shows a fast local kernel that failed the site's build. We favoured cases whose sent kernel is robust, public and free of runtime timing."
- Archive caveat: "An archive edge records only the seed: a child may also copy code from other nodes, and three cases turn on such a graft."
- Figure 9 caption fragment in chunk: "A third of final-best kernels grew from a parent below 0.9× the best. Each dot is one of the 235 problems, by its path from the root to its final best kernel (local speedups, final run)." Dots: "Built at some step on a parent below 0.9× the problem's best at that moment" — 32%, 75 of 235; "Contains a step at least 10% slower than its parent" — 17%, 41 of 235.
