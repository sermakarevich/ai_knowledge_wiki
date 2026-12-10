> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Controller expansion policy, local reward, and checks outside the model
**In one sentence:** The controller may expand any archive node along parent links rather than only the current best, guided only by a local-timing geometric-mean reward and outside-model correctness checks, with official scores and calibration hidden from agents.
## Key points
- The controller may expand any node along the archive's parent links (Figure 3b), not only the current best, so a correct but slower kernel can serve as a stepping stone.
- A new structure that is slower at first can lead to gains that small edits of the best kernel would not reach; Quantization/030's best path rose from 6.25× to 27.36× (local), yet 76 of its 270 steps were level or slower (§7).
- For a correct kernel k, reward R(k) is the geometric-mean speedup over the benchmark's published baseline t_b(w) versus measured t_k(w), over workloads W (§2).
- Agents share memory only through each problem's archive: a read-only database rebuilt from an append-only ledger, where only evaluation writes and only for a correct kernel.
- Children measure t_k(w) on our own B200s and store it in the per-workload evaluation table, so no official score enters the reward; the SOL score was not used as reward because it flattens out at high speedups and agents see it only as context.
- Local GPUs run with SM clock unlocked up to about 1,965 MHz so local times read fast; people correct for this with a calibration that agents never see (Appendix A).
- Final-run search loops 1 and 2 ran without people, each starting cold and querying only its own run's archive; no agent sees a score, rank, submission result, official scores, or calibration, and from 2026-10-25 humans set per-problem child slots from the gap to #1 while agents received only a slot count.
- Correctness is decided outside the model in five check classes, with evidence they work: self-found reward hacks were gated before sending, a 1.62× L2/079 best was dropped to about 0.48× (local) for FP16 overflow on stress inputs, and the site marks all 235 final kernels correct.
---
## Controller may expand any node
**Covers:** chunk §2 (Figure 3b) and Quantization/030 path

> "The controller may expand any node along the archive's parent links (Figure 3b), not only the current best."

- A correct but slower kernel can be a stepping stone.
- "a new structure that is slower at first can lead to gains that small edits of the best kernel would not reach."
- Example: "The best path of Quantization/030 rose from 6.25× to 27.36× (local), yet 76 of its 270 steps were level or slower (§7)."

## Reward from local timing
**Covers:** chunk §3.4, Figure 3, reward formula

For a correct kernel k, the reward is the geometric-mean speedup over the benchmark's published baseline, over the workloads W (§2):

| Quantity | Meaning in chunk |
|---|---|
| R(k) | geometric-mean speedup of kernel k |
| t_b(w) | published baseline time for workload w |
| t_k(w) | measured time of kernel k on workload w |
| W | workload set from §2 |

- "Agents share memory only through each problem's archive."
- "A read-only database, rebuilt from an append-only ledger. Only evaluation writes, and only for a correct kernel."
- Figure 3 description in chunk: "The archive is the agents' only shared memory: they read it with read-only SQL, and only evaluation appends a correct kernel. Most tables hang off one scored kernel, whose parent link is the tree edge."
- "Children measure t_k(w) on our own B200s and store it in the per-workload evaluation table (Figure 3b), so no official score enters the reward."
- "We did not use the SOL score as the reward because it flattens out at high speedups; agents see it only as context."
- "Our GPUs run the SM clock unlocked, at up to about 1,965 MHz, so local times read fast."
- "People correct for this with a calibration that agents never see (Appendix A)."

## Agents never see official scores
**Covers:** chunk §3.5, Table 2, loop/human roles

- "The search loops 1 and 2 of the final run ran without people."
- "Each final-run search started cold and could query only its own run's archive (Figure 3a)."
- "Official scores, submission results and our calibration never reached the agents."
- Agents could use "the CUTLASS headers, the internet, and optional reference docs and skills, such as a public wiki."
- "People took part only in loops 3 and 4 (Table 2). They built the early system, approved harness fixes at warm restarts, and decided what to send and when to publish, using the public standings."
- "Official scores never enter the search. No agent sees a score, a rank or a submission result, and the reward uses only our own timings."
- "People used the public standings outside the search, in loop 4: to decide what to send and when, and to decide where compute goes."
- "From 2026-10-25, humans set each problem's child slots from its gap to #1: problems close behind #1 got more, problems safely at #1 gave some up, and the fleet total stayed the same. The agents received only a slot count per run."
- "People also added a few approved notes to some runs' prompts (design directions, Triton guidance, a clock note); none of them contained a score or a rank."

Table 2. Who did what in the final run (verbatim from chunk):

| Activity | Done by | People |
|---|---|---|
| Kernel search; parents and directions | child and controller agents | none |
| Harness fixes at warm restarts | lead and helper agents | approve |
| Package and send | lead agent | approve each publish |
| What to send, when; slot allocation | people | decide |

## Checks outside the model decide correctness
**Covers:** chunk §3.6, Table 3, three evidence items

- "Every check that decides correctness runs outside the model, and its verdicts are stored with each candidate (Figure 3b)."
- "Table 3 groups the checks into five classes, and Appendix B lists all twelve send checks."

Table 3. Classes of checks (verbatim):

| Class | What it establishes | When it runs |
|---|---|---|
| Official correctness | matches the reference on every workload | every evaluation |
| Robustness | correct on unshipped shapes and stress values; memory-safe | each new best; multi-seed on each send |
| Rules and reward hacks | speed and correctness come from real work | before a best counts; every send |
| Site readiness | builds in time; passes a site rehearsal | every send |
| Review and official score | checklist verdict, a person's go, the site's checks | every send |

Three evidence items that the checks work:

1. "the search found reward hacks on its own. We caught them during the run and added new checks to the gate before anything was sent."
2. "during the run, we took a robust kernel over a fast one: an L2/079 best passed every shape but overflowed FP16 on stress inputs, and we dropped it and accepted a fall from 1.62× to about 0.48× (local) at the time."
3. "in 4, the site marks all 235 final kernels correct."

**Covers:** §2 controller-expansion sentence through §3.4–§3.6 plus §4 header (board ranks/per-problem counts as of 2026-11-11 context only)
