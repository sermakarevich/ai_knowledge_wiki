[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Progress, Monitor, Lineage, Trace, SQL Views and Public Leaderboards (Figs. 16–23)
**In one sentence:** Figure 16 shows one problem's running best over candidates or time in speedup or SOL with public-board top-three dashed lines, and Figures 17–23 document the run-monitor, lineage, trace, SQL, and official leaderboard views.
## Key points
- Figure 16 is a snapshot, so its numbers can differ slightly from the text, and it tracks how one problem's best grew in the final run.
- In the progress view the step line is the running best while faint dots are every candidate.
- The progress-view metric can be speedup or SOL, and the x axis the candidate number or time.
- On the SOL view, dashed lines show the public board's top three, and local values read higher than the site's score.
- The run-monitor view (Fig. 17) covers data-export health, data age, issues by level (decision, warn, info), and scored problems; the final run's summary card is left out of the shot.
- The candidates view (Fig. 18) places each dot by run order (x) and speedup over the benchmark baseline (y, log scale), with parent-to-child lines, ringed roots, and hollow incorrect rows drawn at the parent's level.
- The SQL view (Fig. 20) runs one read-only query at a time and the shown query lists each problem's best kernel with speedups over the benchmark baseline and over torch.compile plus a robustness verdict, timed on the authors' pods so they differ from site-timed numbers in §4.1.
- The official SOL-ExecBench L1, L2, and Quantization leaderboards on B200, captured on 2026-11-11 00:27 UTC, all rank the authors #1, with Internet Archive copies linked in the captions.
---
## Figure 16. Progress view
**Covers:** Figure 16 (p. 41)

> "Figure 16. Progress view (a snapshot, so its numbers can differ slightly from the text): how one problem's best grew in the final run. The step line is the running best; faint dots are every candidate. The metric can be speedup or SOL, and the x axis the candidate number or time. On the SOL view, dashed lines show the public board's top three. Local values read higher than the site's score."

## Figure 17. Run monitor view
**Covers:** Figure 17 (p. 42)

> "Figure 17. Run monitor view: whether the data export is healthy and how old the data is, the monitor's issues for operations and performance by level (decision, warn, info), and the problems that may need a look, ranked by a score with the main reason (for example, many recent tries stuck on one error). The chat alerts read the same issues. The final run's summary card is left out of this shot."

## Figure 18. Candidates view
**Covers:** Figure 18 (p. 43)

> "Figure 18. Candidates view: the lineage graph of one problem's run. Each dot is a candidate, placed by its order in the run (x) and its speedup over the benchmark baseline (y, log scale). Lines run from parent to child; ringed dots are roots, and hollow dots are incorrect rows, drawn at their parent's level. A click opens a candidate's speedups, score on each shape, profile, note and source."

## Figure 19. Traces view
**Covers:** Figure 19 (p. 44)

> "Figure 19. Traces view: the agent sessions of one problem and one session's step timeline (tool calls, tool results and text, by step). The view's tool-call chart is left out of this shot; Figure 12 gives each tool's share."

## Figure 20. SQL view
**Covers:** Figure 20 (p. 45)

> "Figure 20. SQL view: one read-only query at a time over the dashboard's data snapshot, and a result table. The query shown lists each problem's best kernel with its speedup over the benchmark baseline and over torch.compile, and its robustness verdict, both timed on our pods (so they differ from the site-timed numbers in §4.1)."

## L. The Public Leaderboards (Figures 21–23)
**Covers:** Section L; Figures 21–23 (pp. 46–47)

> "Figures 21, 22 and 23 show the official SOL-ExecBench leaderboards for the three boards we submitted to, as captured on 2026-11-11 00:27 UTC. Copies are kept in the Internet Archive (links in the captions). Figure 1 and Table 4 give the ranks as of 2026-11-11."

> "Figure 21. The official SOL-ExecBench L1 leaderboard on B200, captured on 2026-11-11 00:27 UTC; we rank #1. Archived copy: https://web.archive.org/web/20261111001510/https://research.nvidia.com/benchmarks/sol-execbench/leaderboard/collection/1/B200."

> "Figure 22. The official SOL-ExecBench L2 leaderboard on B200, captured on 2026-11-11 00:27 UTC; we rank #1. Archived copy: https://web.archive.org/web/20261111001524/https://research.nvidia.com/benchmarks/sol-execbench/leaderboard/collection/2/B200."

> "Figure 23. The official SOL-ExecBench Quantization leaderboard on B200, captured on 2026-11-11 00:27 UTC; we rank #1. Archived copy: https://web.archive.org/web/20261111001536/https://research.nvidia.com/benchmarks/sol-execbench/leaderboard/collection/3/B200."
