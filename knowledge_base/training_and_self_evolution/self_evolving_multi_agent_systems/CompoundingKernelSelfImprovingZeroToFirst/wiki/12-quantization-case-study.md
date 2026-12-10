> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Quantization case study: Quant/030 lineage (Table G1, continued)
**In one sentence:** Quant/030's best kernel descends from an early dip at path step 8 (first CuTe tcgen05 attention, local value 1.517) that 93% of nodes later built on, reaching 27.357 at path step 270 (96% of run time) and a shipped site row of 0.971073 SOL / 20.67x speedup on 16 of 16 workloads.
## Key points
- Quant/030 local root starts at value 6.254 at 0.7% of run time; the parent before the dip (path step 7) is 9.708 at 1.9%.
- The dip itself (path step 8; first CuTe tcgen05 attention) drops to local value 1.517 at 2.1%, followed by a spill fix (path step 9) at 7.099 at 2.3%.
- The run incumbent when step 10 landed is 12.926 at 3.1%, and the new attention rebased onto the incumbent (path step 10) is 13.966 at 3.3%.
- Late-run Quant/030 milestones: last node before timer cleanup (path step 155) 25.364 at 34%, timer cleanup node (path step 156) 23.879 at 34%, timer-free node later shipped (path step 161) 25.419 at 36%.
- Best at the case-study cut (path step 270) is 27.357 at 96%, best in a later snapshot (path step 295) is 27.570; best of nodes NOT descended from the dip node is 24.874 at 31%, and 93% of nodes descend from the dip node.
- Shipped Quant/030 row: SOL 0.971073 / site-timed speedup 20.67x / 16 of 16 workloads faster, at 36%.
- The same chunk tabulates the infrastructure behind the runs: agent pods on CPU with pod-scoped credentials, B200 GPU evaluation pods with per-GPU locking (mean hold per locked call fell 74% after the first warm restart), shared storage with ~10-minute ledger-to-table lag, a people-only dashboard, a 23-rule plus one recheck-flag monitor, and three-tier chat alerts.
---
## Table G1 (continued): Quant/030 milestone values
**Covers:** Table G1 continued, Quant/030 local/share/site rows (path steps 7–295)

| Case | Basis | Milestone | Value | Time (% of run) |
|---|---|---|---|---|
| Quant/030 | local | root | 6.254 | 0.7% |
| Quant/030 | local | parent before dip (path step 7) | 9.708 | 1.9% |
| Quant/030 | local | dip (path step 8; first CuTe tcgen05 attention) | 1.517 | 2.1% |
| Quant/030 | local | spill fix (path step 9) | 7.099 | 2.3% |
| Quant/030 | local | run best when step 10 landed (the run's incumbent) | 12.926 | 3.1% |
| Quant/030 | local | new attention rebased onto incumbent (path step 10) | 13.966 | 3.3% |
| Quant/030 | local | last node before timer cleanup (path step 155) | 25.364 | 34% |
| Quant/030 | local | timer cleanup node (path step 156) | 23.879 | 34% |
| Quant/030 | local | timer-free node later shipped (path step 161) | 25.419 | 36% |
| Quant/030 | local | best at the case-study cut (path step 270) | 27.357 | 96% |
| Quant/030 | local | best in a later snapshot (path step 295) | 27.570 | later |
| Quant/030 | local | best of nodes NOT descended from the dip node | 24.874 | 31% |
| Quant/030 | share | nodes descended from the dip node | 93% | — |
| Quant/030 | site | shipped row SOL / site-timed speedup / workloads faster | 0.971073 / 20.67x / 16 of 16 | 36% |

## Same table: neighboring cases shown in this chunk
**Covers:** Table G1 continued, L2/001, L2/043, L1/065, Quant/029 rows

| Case | Basis | Milestone | Value | Time |
|---|---|---|---|---|
| L2/001 | local | fastest node before dip (NOT_ROBUST (failed some extra shapes)) | 5.733 | 4.7% |
| L2/001 | local | robustness fix (dip start) | 4.257 | 5.1% |
| L2/001 | local | valley min (ROBUST 6/6) | 4.170 | 5.6% |
| L2/001 | local | first node above pre-dip best | 5.737 | 8.3% |
| L2/001 | local | best | 15.198 | 96% |
| L2/001 | local | best of nodes NOT descended from the fix node | 13.512 | — |
| L2/001 | share | nodes descended from the fix node | 86% | — |
| L2/001 | site | shipped row SOL / site-timed speedup / workloads faster | 0.936556 / 11.88x / 16 of 16 | 78% |
| L2/043 | local | run best when fresh root opened (multi-kernel chain) | 32.085 | 11% |
| L2/043 | local | fresh root (single fused persistent tensor-core kernel) | 15.096 | 11% |
| L2/043 | local | hybrid: incumbent chain + fused kernel on one shape class (path step 3) | 32.147 | 11% |
| L2/043 | local | best | 42.858 | later |
| L2/043 | local | best of nodes NOT descended from the fresh root | 35.804 | — |
| L2/043 | share | nodes descended from the fresh root | 97% | — |
| L2/043 | site | shipped row SOL / site-timed speedup / workloads faster | 0.971494 / 29.83x / 16 of 16 | 68% |
| L1/065 | local | run best (small-shape non-tensor-core kernel on a sibling branch) | 1.926 | 1.3% |
| L1/065 | local | tensor-core line node behind the leader | 1.397 | 1.5% |
| L1/065 | local | hybrid: leader kernel for small shapes + tensor-core otherwise (path step 3) | 2.097 | 1.8% |
| L1/065 | local | best | 5.626 | later |
| L1/065 | local | best of nodes NOT descended from the behind node | 4.289 | — |
| L1/065 | share | nodes descended from the behind node | 96% | — |
| L1/065 | site | shipped row SOL / site-timed speedup / workloads faster | 0.831881 / 4.28x / 16 of 16 | 54% |
| Quant/029 | local | best at about 1% / 6% / 100% of the run, and later | 5.65 / 11.32 / 14.55 / 14.70 | — |
| Quant/029 | site | first accepted send (unity build; still had runtime timing selection) | 0.926970 | 37% |
| Quant/029 | site | clean replacement (pinned + pruned to 4 translation units) | 0.931935 / 11.03x / 16 of 16 | 60% |
| Quant/029 | local | same bytes as the clean replacement on our pods (SOL / speedup vs official baseline) | 0.948 / 13.69x | 60% |

## Appendix H: Infrastructure and Monitoring (as printed in this chunk)
**Covers:** Appendix H, pp. 35–36, plus build-up figure caption

- "Agent pods (CPU). Controllers and children run as Claude sessions on CPU pods in a container cluster; the model is reached through a managed model API with pod-scoped credentials, so there are no long-lived keys."
- "Model-call throttling limited early scale; spreading the load fixed it."
- "A self-restarting job recreates a lost agent pod, and its runs resume from their own ledgers."
- "The launcher tells a lost GPU pod from a fleet-wide outage: it recreates the first and waits out the second."
- "GPU evaluation pods. Each B200 pod holds a whole GPU node and runs the benchmark's own harness plus our tools to compile, time and profile a kernel."
- "Agents never run kernels themselves: each tool call is a remote command into a GPU pod of the agent's own run."
- "Builds run first, outside the GPU lock, into a cache; the timed run then takes a per-GPU lock held only around the GPU phases."
- "After the first warm restart, the mean hold per locked call fell 74% (Figure 6 shows the lock time per scored candidate)."
- "The GPU pods hold no cloud credentials, the cloud metadata service is blocked in every pod, and agents may reach only the named GPU pods of their own run."
- "Shared storage and analytics. Every run writes to a shared file system (Appendix D). The final run used a fresh storage root with the benchmark inputs mounted read-only."
- "One loop builds the shared database from all ledgers and exports it as columnar files to object storage, where a single scheduled writer merges them into tables that people query with SQL."
- "A new kernel reaches these tables about ten minutes after its ledger row, plus build time."
- "Dashboard (for people only). A web app reads the exported files read-only, has no cloud credentials and is reached only through a local port-forward."
- "The agents are not given the dashboard, nothing from it enters a prompt or a run folder, and the daily shell audit checks that no agent reached it."
- "Monitor. A rule-based monitor runs on every snapshot. It has 23 stateless rules plus one recheck flag, each at one of three levels (info, warn, decision)."
- "Eleven operations rules watch our infrastructure: a stale or failed export, a silent or slow host, a silent fleet or run, the share of children ended by model-call throttling, GPUs idle compared with their peers, launches and the run window."
- "Twelve results rules watch the search: the run behind an earlier run's curve, a problem far behind its own earlier run, no correct kernel after some hours, falling correctness fleet-wide or per run, correct rows without a score, a best that may not be valid, a long plateau (information only, never a stop signal), tool errors, the gap to the board's #1, problems far from SOL, and a ranking of problems that spend their time badly."
- "Thresholds were set from our own earlier runs (for example, the longest gaps of healthy hosts against real outages) and were tuned during the run, each time for a dated cause."
- "No rule acts by itself: each issue goes to an owner, and slowness is never treated as a fault."
- "Alerts. A notifier posts the monitor's findings to a team chat channel in three tiers: decision-level items at once, a warning summary at most every six hours and only if something changed, and a daily digest."
- "It posts no reminders and no 'resolved' lines. It posts a few lines a day."
- "Because a quiet channel can also mean a dead notifier, a missing daily digest is itself the signal."
- "Hands-off by design. Short-lived API errors are retried; a controller that stops early is woken again; a best that fails the robustness check is replaced by the next best."
- "Warm restarts apply one change per launch and keep the run and its archive; a change to the agents alone keeps the GPU pods and cycles only the agent pods, which cut agent downtime from hours to minutes (Figure 15)."
- Figure caption in chunk: "From one scored kernel to a 235-problem search. Milestones of the build-up and the final run's local score, on one axis: share of the final run's time (0% = launch)"; milestone list: "1 Score one kernel on a B200; 2 Agent loop, off the laptop; 3 Eval, verify, archive, search; 4 Breadth: Phase 1 and Phase 2; 5 Final-run room, watchers, launch; 6 Scale-up under load; 7 Sending to the official site; 8 Steering and run hygiene"; annotation: "final-run peak: over a thousand agents at once".
**Covers:** Table G1 (continued) Quant/030 + neighboring rows and Appendix H as printed in chunk 12 (Table G1 pp. 34–35, Appendix H pp. 35–36)
