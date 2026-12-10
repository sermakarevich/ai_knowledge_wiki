# **Appendix**

### **Appendix**

**A.** **Contributors**

The contributors to the report are listed in alphabetical order as follows:

Bowen Mao, Canyu Cai, Chenhao Zhang, Chunfu Zhou, Dian Li, Dongyang Lian, Fanjing Luo, Guang
Zheng, Hanyu Wang, Haotian Long, Hezijian Xiao, Honglin Wang, Hongyan Li, Jiachen Yu, Jiahao
Zheng, Jue Dong, Junjie Yan, Kewei Li, Li Xiong, Lirui Wang, Minlong Zhou, Peng Yu, Qihua Han,
Qiyue Sun, Shijie Xie, Shuangyuan Wang, Sijie Tong, Tao He, Wenhui Gu, Xiaojie Wu, Xiaoyu Que,
Xihao Song, Yan Zhang, Yixuan Diao, Yonghong Duan, Yuan He, Yuan Li, Yuping Guo, Yuting Tao,
Zhen Wang, Zhixuan Li, Zijie Han.

**B.** **Experimental Setup**

Table 17 summarizes the notation shared across Sections 2–8.

_**B.1.**_ _**Evaluation system (Section 6.1)**_

All experiments run on one internal evaluation platform holding versioned task stores, container/VM
sandbox images (Linux, Windows, macOS), and frozen verifiers. Over the same versioned task stores,
the platform decouples fast inner-loop runs—executing lightweight TUI builds on small curated
diagnostic slices in container sandboxes—from full-suite and multi-platform evaluations scheduled
across hundreds of concurrent sandboxes on identical task images after environment readiness checks.
Revised verifiers never overwrite historical verdicts and are validated by archive replay (one replay
across 1,687 trajectories changed two verdicts).

46

MiniMax Code: Harness Engineering for Agent Efciency

Symbol Meaning

_𝑠_ = ( _𝑚, ℎ_ ) _,_ ( **m** _, ℎ_ ) Single model _𝑚_ or multi-model policy **m** inside harness _ℎ_ ( _ℎ_ 0: reference harness)

_𝑥_ ∈X _,_ _𝑞_ ( _𝑥_ ; _𝑠_ ) _,_ _𝑎_ ( _𝑥_ ; _𝑠_ ) _,_ _𝑤_ ( _𝑥_ ) weight (Task in suite _𝑤_ ≡ X1 here), normalized score in [0 _,_ 1], binary acceptance in {0 _,_ 1}, and task

_𝑊_ ( _𝑠_ ) _,_ _𝐶𝑘_ ( _𝑠_ ) _,_ _𝜂𝑘_ ( _𝑠_ ) Accepted work [∑︁]

Accepted work [∑︁] _𝑥_ _[𝑤]_ [(] _[𝑥]_ [)] _[𝑎]_ [(] _[𝑥]_ [;] _[ 𝑠]_ [)][, total resource-] _[𝑘]_ [cost (incl. shared] _[𝑐]_ [sh] _𝑘_ [), and efficiency]

_𝑊_ / _𝐶𝑘_

_𝑥_ _[𝑤]_ [(] _[𝑥]_ [)] _[𝑎]_ [(] _[𝑥]_ [;] _[ 𝑠]_ [)][, total resource-] _[𝑘]_ [cost (incl. shared] _[𝑐]_ [sh] _𝑘_

_𝑁_ tot _,_ _𝑁,_ _𝐿_ _𝑗,_ _𝜅_ _𝑗,_ _𝑜_ _𝑗_ Suite-total and per-run model requests; total input, cached input, and output tokens _𝑗_
of request

_𝜏,_ _𝐶_ cost Suite-total single-model weighted tokens, Eq. (cost, Eq. (4) 3), and multi-model price-weighted

_𝑛_
_𝐴_ read _,𝑖,_ _𝐴_ write _,𝑖,_ _𝐴_ recap _,_ _𝐴_ On-task reading/writing minutes, between-task recap minutes (with _𝑛_ int
interventions, sw switches), and total attention, Eqs. (6), (10)

_𝛾,_ _𝑌,_ _𝐸,_ _𝐸_ hr _,_ _𝐺_ att On-task share 1 _𝐸_ - _𝐴_ recap/ _𝐴_, on-task return, attention efficiency _𝛾𝑌_ (tasks/min),
hourly 60 (tasks/h), and gain ratio, Eq. (7)

_𝐵𝑐,_ _𝑀𝑐,_ Δ _𝑐,𝑖,_ Λ _𝑐_ Same-unit capability build cost, upkeep ( _𝑀𝑐_ [upkeep]

_𝐵𝑐,_ _𝑀𝑐,_ Δ _𝑐,𝑖,_ Λ _𝑐_ per-reuse saving, and dimensionless leverage, Eqs. (Same-unit capability build cost, upkeep ( _𝑀𝑐_ [upkeep] + _𝛼_ 8c), ( _ℎ𝑐_ _𝑁_ 15 _𝑃_ on token ledger),)

_𝑄_ ( _𝑠_ ) _,_ _𝜀_ Suite quality score and pre-specifed non-inferiority margin ( _𝜀_ = 0 _._ 05 default)

Table 17 | Notation summary across Sections 2–8.

_**B.2.**_ _**Metrics, statistics, and reporting (Section 6.1)**_

For run _𝑖_ ∈P with normalized score _𝑞𝑖_ ( _ℎ_ ) ∈[0 _,_ 1], binary acceptance _𝑧𝑖_ ( _ℎ_ ) ∈{0 _,_ 1} ( _𝑧𝑖_ = **1** [ _𝑞𝑖_ = 1] on
partial-credit suites), raw tokens _𝜏_ raw _,𝑖_ ( _ℎ_ ), requests _𝑁𝑖_ ( _ℎ_ ), and retries _𝑟𝑖_ ( _ℎ_ ):

_𝑄_ ( _ℎ_ ) = [1]

|P|

∑︁

_𝑖_ ∈P

_[ℎ]_
raw _[,𝑖]_ _,_ RPS( _ℎ_ ) =

_𝑖_ _[𝑧][𝑖]_ [(] _[ℎ]_ [)]

_[𝑁][𝑖]_ _[ℎ]_

_𝑖_ _[𝑧][𝑖]_ [(] _[ℎ]_ [)] _[,]_ RtPS( _ℎ_ ) =

∑

∑

_𝑖_ _[𝑁][𝑖]_ [(] _[ℎ]_ [)]

∑

∑

∑

_𝑖_ _[𝑟][𝑖]_ [(] _[ℎ]_ [)]

∑

_𝑖_ _[𝑟][𝑖]_ _[ℎ]_

_𝑖_ _[𝑧][𝑖]_ [(] _[ℎ]_ [)] _[.]_ (18)

∑

_𝑖_ _[𝜏]_ raw _[,𝑖]_ [(] _[ℎ]_ [)]
∑

_𝑞𝑖_ ( _ℎ_ ) _,_ TPS( _ℎ_ ) =

At _𝑤_ ≡ 1, the unit-weight raw-token gain is _𝐺_ raw = _𝜂_ raw( _ℎ_ 1)/ _𝜂_ raw( _ℎ_ 0) = TPS( _ℎ_ 0)/TPS( _ℎ_ 1) ( _𝛼_ u = _𝛼_ c =
_𝛼_ - = 1), whereas _𝐺_ tok in Eq. (2) uses weighted cost _𝜏_ from Eq. (3). Quality averages all scheduled runs
(execution failures scored zero); resource means cover runs with complete usage across compared

arms (judge and simulated-user calls excluded). Confidence intervals use 95% task-cluster bootstrap
percentiles (Efron, 1979). Pre-specified non-inferiority margins are _𝜀_ = 0 _._ 05 (5 pt; −3 pt on the Tool
Search threshold suite) and are never reconstructed post hoc.

_**B.3.**_ _**Tool Search evaluation (Section 3.2)**_

Main, threshold, and freeze evaluations used an M4 checkpoint (1M window, Anthropic-compatible
API, direct tool calls, web search disabled) in MCP-Atlas sandboxes (Bandi et al., 2026), with all
M4 arms executed concurrently and graded by an M4 rubric judge (claims scored 1/0 _._ 5/0, pass at
≥ 0 _._ 5; exact file match on the freeze suite). Argument repair and window freeze pair the shipped
build against builds immediately preceding each feature; other arms toggle configuration only (inline
cap 10 [9] vs. deferred cap 1). Weighted cost uses _𝛼_ u = 1 _, 𝛼_ c = 0 _._ 2 _, 𝛼_ - = 4 over 10,000 task-bootstrap
replicates. Excluding two main-suite tasks with unobtainable sandbox Bitcoin prices leaves 40 tasks
(200 pairs across five epochs; 36 full 162-tool tasks and 4 medium-pool tasks); all 2,439 M4 sessions

finished and all 2,295 judged sessions received valid first-attempt verdicts. For Table 14, eight crossfamily arms (2,094 scheduled sessions, 2,089 terminal: 207 and 209 of 210 on M3.1-Flash deferral

[196 pairs], all 210 in both arms on DeepSeek-V4.1-Flash-1017 deferral [200 pairs], 554 and 555 of
555 on DeepSeek-V4.1-Flash-1017 argument repair [554 pairs], and all 72 in both arms on DeepSeekV4.1-Flash-1017 window freeze [54 changed-tool and 18 unchanged-tool pairs]; 1,945/1,945 valid

M4-judge verdicts) ran in MiniMax Code `0.8.0` at 1M context on M3.1-Flash and DeepSeek-V4.1Flash-1017 (high effort, 128k output cap); earlier M3.1-Flash threshold/repair/freeze figures come
from 512k-window development rounds.

47

MiniMax Code: Harness Engineering for Agent Efciency

_**B.4.**_ _**Skill-catalog replay and BEAM memory setup (Sections 3.4–3.5)**_

The skill-catalog replay runs the production local configuration builder and window hooks against
a stub provider across 61 real skills (17 built-in, 44 user; 512k window, three turns per mutation)
and 25–2,000 synthetic skills (128k and 1M windows), counting four ASCII characters per estimated
token. The memory sweep uses M3.1-Flash on 8 conversations (144 questions) from BEAM’s 1M
tier (Tavakoli et al., 2025) after auditing ∼20% of reference rubrics; scripted assistant replays bound
cache-hit rates from above, retrieval tools are toggled during post-replay probing in coordinator arms,
and shadow-billed main-request costs cover 3 conversations excluding background compaction and
idle memory-extraction calls (Section 3.5).

_**B.5.**_ _**Benchmark cohorts and historical rounds**_

_Computer-use_ _and_ _browser-use_ _cohorts._ OSWorld 2.1 schedules 108 × 2 runs on an M4 checkpoint
(800-step cap, 16 h timeout): completed/failed runs are 191/25 (original) vs. 204/12 (optimized),

yielding 175 usage-complete final-trajectory pairs across 93 tasks (64 _._ 56M → 31 _._ 45M tokens/run,
−51%, 95% CI [−57 _._ 9 _,_ −43 _._ 7]%, 20,000 task-bootstrap draws). WebArena Verified schedules all 210
hard-subset tasks with complete final ledgers in both arms, passing 170 vs. 174 tasks (+1 _._ 9 pp, 95%
CI [−2 _._ 4 _,_ 6 _._ 7]).

_PTC historical M3.1-Flash round and summary aggregates._ Table 18 records the matched-build M3.1Flash PTC evaluation referenced in Section 3.3 (reported, like BEAM and the kernel suites, from
evaluation summaries; Table 4 uses 10,000 paired task-cluster bootstrap resamples over per-run
records).

Benchmark Score (0–100) Tokens/run (M) Requests/run

Internal coding benchmark (150 tasks × 3) 45.1 → 46.0 10.96 → 9.54 (−13%) 104.3 → 92.6 (−11%)
GDPval (63 tasks × 3) 70.5 → 69.2 12.55 → 8.18 (−35%) 101.8 → 70.1 (−31%)

Table 18 | Historical PTC off → on round with M3.1-Flash on a fixed harness build (scores over all
450 and 189 runs; resource means over 448 and 114 matched completed first-attempt runs, verifier
excluded).

**C.** **Evaluation Task Sets**

Table 19 indexes the task suites not detailed in Table 12.

_**C.1.**_ _**Tool Search, perception holdout, and 79-task general-work suites**_

_Tool Search suites._ The 42-task bilingual main suite spans seven groups over 32 MCP-Atlas servers (162
tools, ∼48k tokens incl. core tools); the 16-task threshold suite crosses seven nested pools (25k–44k
tokens, ≤ 64 tools, 111 records × 5 epochs); the 24-record three-turn freeze suite mutates local stub
servers between turns 2 and 3; and the 120-query offline retrieval set splits English and Chinese
exact/keyword queries equally.

_Perception development vs. held-out splits._ In WebArena Verified (210 tasks), 92 tasks share templates
with WA60 and 118 use disjoint held-out templates; in OSWorld 2.1 (108 tasks), 24 diagnostic tasks
informed iteration and 84 were held out from selection. Table 20 confirms substantial request and
token reductions on both held-out subsets with no statistically significant score drop.

_79-task_ _general-work_ _protocol._ Tasks span eleven workflow families and nine capability tags, with

48

MiniMax Code: Harness Engineering for Agent Efciency

Task set Size Source Used in

Internal coding
150 tasks Internal §3.3
benchmark

63 / 8 / 25 / 220 Public (Patwardhan et al., §3.3, §4.3, §4.4,
GDPval
tasks 2026) §6.2

BEAM (1M-tier 8 conv., 144 Adapted BEAM (Tavakoli

§3.5

subset) questions et al., 2025)

63 / 8 / 25 / 220
GDPval
tasks

Adapted BEAM (Tavakoli
§3.5
et al., 2025)

8 conv., 144
questions

WA60 / WebArena Public (El Hattami et al.,
60 / 210 tasks §3.6, §6.2
Verified 2025; Zhou et al., 2024)

OSWorld 2.1 / diag. Public (Xie et al., 2024; Yuan
108 / 24 tasks §3.6, §6.2
subset et al., 2026)

Eight-group
attention suite

24 tasks (16 bin. +
8 GDPval)

Public (BIRD Team, 2025;
Chowdhury et al., 2024;
Merrill et al., 2026;
Opsahl-Ong et al., 2026;
Patwardhan et al., 2026)

§4.3

Product coordination
59 tasks Internal rubric §4.4
suite

Coordinator–worker
111 tasks 9 suites (App. F.2) §4.4
suite

File-edit / retrieval
93 / internal tasks Internal §6.3
suites

230-task benchmark 230 tasks Curated from public suites §6.5

Table 19 | Summary of evaluation task suites used across Sections 3–6.

Set Tasks Requests Tokens Score (diference)

_Browser use, 210-task set (M3.1-Flash)_
All tasks 210 0.54 [0.51, 0.58] 0.38 [0.34, 0.41] 170 → 166 (−1 _._ 9 [−7 _._ 1, 3.3])
Shared WA60 92 0.57 [0.52, 0.62] 0.41 [0.36, 0.47] 74 → 76 (+2 _._ 2 [−6 _._ 5, 10.9])
templates

92 0.57 [0.52, 0.62] 0.41 [0.36, 0.47] 74 → 76 (+2 _._ 2 [−6 _._ 5, 10.9])

Held-out templates 118 0.53 [0.48, 0.58] 0.35 [0.31, 0.41] 96 → 90 (−5 _._ 1 [−11 _._ 0, 0.8])

_Computer use, OSWorld 2.1 (M4, tasks / runs)_
All tasks 101 (189) 0.57 [0.51, 0.64] 0.51 [0.44, 0.58] 70.8 → 73.7 (+2 _._ 9 [−1 _._ 1, 7.3])
Diagnostic set 24 (45) 0.46 [0.37, 0.56] 0.36 [0.28, 0.47] 77.4 → 81.7 (+4 _._ 2 [−6 _._ 4, 15.8])
Held-out tasks 77 (144) 0.61 [0.53, 0.69] 0.56 [0.47, 0.65] 68.6 → 71.2 (+2 _._ 5 [−1 _._ 5, 7.0])

Table 20 | Optimized-over-reference request and token ratios ( _<_ 1 saves resources) with 95% taskcluster bootstrap intervals on development-overlap versus held-out subsets (202 usage-complete
M3.1-Flash browser-use tasks; 189 complete per-request M4 computer-use runs, distinct from the
175 pairs of Appendix B.5).

goals, inputs, deliverable contracts, and executable/rubric binary items ( _𝑞𝑖_ = [∑︁] _[𝑚]_ _𝑗_ = _[𝑖]_ 1 _[𝑏][𝑖𝑗]_ [/] _[𝑚][𝑖]_ [) locked prior]

to agent execution; evaluator-script faults are separated from agent execution failures. The baseline
snapshot in Table 13 was recorded in MiniMax Code `0.8.0` on the M4 checkpoint (max effort).

49
