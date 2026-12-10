# **6. Benchmark**

### **6. Benchmark**

This chapter presents whole-system evaluation methods and cross-suite results: our two-speed iteration
loop and decision rules (Section 6.1), public benchmarks on an M4 checkpoint (Section 6.2), our
79-task general-work suite and kernel regressions (Section 6.3), cross-generation and cross-family
transfer of harness gains (Section 6.4), and an eight-harness comparison across 230 tasks (Section 6.5).


33

MiniMax Code: Harness Engineering for Agent Efciency


multi-round iteration at low build and token cost until mechanism converges

























**Fast inner**
**iteration**


**Full-suite**
**validation**















|Curated diagnostic slice Lightweight TUI build Diagnose & refine<br>Small human-reviewed Shared core runtime Audit trajectories<br>high-value in container and token ledgers;<br>cases targeting sandboxes; fast, fix tool contract,<br>core failure modes low-cost runs prompt, or runtime<br>curate small promote converged build<br>diagnostic slice<br>Full & held-out suites Full-scale sandbox run Suite-wide gains<br>Versioned Evaluate terminal Verify generalized<br>benchmarks, disjoint or desktop build score and<br>𝑄<br>held-out splits, across isolated token/request<br>frozen verifei rs container/VM pools savings (Table 2)<br>Verifei r calibration: replay archived trajectories and inspect changed verdicts.<br>Publish a new verifei r version to the task store; earlier results are never overwritten.|Col2|Col3|Col4|
|---|---|---|---|
|**Curated diagnostic slice**<br>Small human-reviewed<br>high-value<br>cases targeting<br>core failure modes<br>**Lightweight TUI build**<br>Shared core runtime<br>in container<br>sandboxes; fast,<br>low-cost runs<br>**Diagnose & refne**<br>Audit trajectories<br>and token ledgers;<br>fx tool contract,<br>prompt, or runtime<br>**Full & held-out suites**<br>Versioned<br>benchmarks, disjoint<br>held-out splits,<br>frozen verifers<br>**Full-scale sandbox run**<br>Evaluate terminal<br>or desktop build<br>across isolated<br>container/VM pools<br>**Suite-wide gains**<br>Verify generalized<br>score _𝑄_and<br>token/request<br>savings (Table 2)<br>curate small<br>diagnostic slice<br>promote converged build<br>**Verifer calibration**: replay archived trajectories and inspect changed verdicts.<br>Publish a new verifer version to the task store; earlier results are never overwritten.|**Curated diagnostic slice**<br>Small human-reviewed<br>high-value<br>cases targeting<br>core failure modes<br>**Lightweight TUI build**<br>Shared core runtime<br>in container<br>sandboxes; fast,<br>low-cost runs<br>**Diagnose & refne**<br>Audit trajectories<br>and token ledgers;<br>fx tool contract,<br>prompt, or runtime<br>**Full & held-out suites**<br>Versioned<br>benchmarks, disjoint<br>held-out splits,<br>frozen verifers<br>**Full-scale sandbox run**<br>Evaluate terminal<br>or desktop build<br>across isolated<br>container/VM pools<br>**Suite-wide gains**<br>Verify generalized<br>score _𝑄_and<br>token/request<br>savings (Table 2)<br>curate small<br>diagnostic slice<br>promote converged build<br>**Verifer calibration**: replay archived trajectories and inspect changed verdicts.<br>Publish a new verifer version to the task store; earlier results are never overwritten.|**Diagnose & refne**<br>Audit trajectories<br>and token ledgers;<br>fx tool contract,<br>prompt, or runtime|**Diagnose & refne**<br>Audit trajectories<br>and token ledgers;<br>fx tool contract,<br>prompt, or runtime|
|**Curated diagnostic slice**<br>Small human-reviewed<br>high-value<br>cases targeting<br>core failure modes<br>**Lightweight TUI build**<br>Shared core runtime<br>in container<br>sandboxes; fast,<br>low-cost runs<br>**Diagnose & refne**<br>Audit trajectories<br>and token ledgers;<br>fx tool contract,<br>prompt, or runtime<br>**Full & held-out suites**<br>Versioned<br>benchmarks, disjoint<br>held-out splits,<br>frozen verifers<br>**Full-scale sandbox run**<br>Evaluate terminal<br>or desktop build<br>across isolated<br>container/VM pools<br>**Suite-wide gains**<br>Verify generalized<br>score _𝑄_and<br>token/request<br>savings (Table 2)<br>curate small<br>diagnostic slice<br>promote converged build<br>**Verifer calibration**: replay archived trajectories and inspect changed verdicts.<br>Publish a new verifer version to the task store; earlier results are never overwritten.|**Curated diagnostic slice**<br>Small human-reviewed<br>high-value<br>cases targeting<br>core failure modes<br>**Lightweight TUI build**<br>Shared core runtime<br>in container<br>sandboxes; fast,<br>low-cost runs<br>**Diagnose & refne**<br>Audit trajectories<br>and token ledgers;<br>fx tool contract,<br>prompt, or runtime<br>**Full & held-out suites**<br>Versioned<br>benchmarks, disjoint<br>held-out splits,<br>frozen verifers<br>**Full-scale sandbox run**<br>Evaluate terminal<br>or desktop build<br>across isolated<br>container/VM pools<br>**Suite-wide gains**<br>Verify generalized<br>score _𝑄_and<br>token/request<br>savings (Table 2)<br>curate small<br>diagnostic slice<br>promote converged build<br>**Verifer calibration**: replay archived trajectories and inspect changed verdicts.<br>Publish a new verifer version to the task store; earlier results are never overwritten.|**Suite-wide gains**<br>Verify generalized<br>score _𝑄_and<br>token/request<br>savings (Table 2)|**Suite-wide gains**<br>Verify generalized<br>score _𝑄_and<br>token/request<br>savings (Table 2)|
|**Curated diagnostic slice**<br>Small human-reviewed<br>high-value<br>cases targeting<br>core failure modes<br>**Lightweight TUI build**<br>Shared core runtime<br>in container<br>sandboxes; fast,<br>low-cost runs<br>**Diagnose & refne**<br>Audit trajectories<br>and token ledgers;<br>fx tool contract,<br>prompt, or runtime<br>**Full & held-out suites**<br>Versioned<br>benchmarks, disjoint<br>held-out splits,<br>frozen verifers<br>**Full-scale sandbox run**<br>Evaluate terminal<br>or desktop build<br>across isolated<br>container/VM pools<br>**Suite-wide gains**<br>Verify generalized<br>score _𝑄_and<br>token/request<br>savings (Table 2)<br>curate small<br>diagnostic slice<br>promote converged build<br>**Verifer calibration**: replay archived trajectories and inspect changed verdicts.<br>Publish a new verifer version to the task store; earlier results are never overwritten.|**Curated diagnostic slice**<br>Small human-reviewed<br>high-value<br>cases targeting<br>core failure modes<br>**Lightweight TUI build**<br>Shared core runtime<br>in container<br>sandboxes; fast,<br>low-cost runs<br>**Diagnose & refne**<br>Audit trajectories<br>and token ledgers;<br>fx tool contract,<br>prompt, or runtime<br>**Full & held-out suites**<br>Versioned<br>benchmarks, disjoint<br>held-out splits,<br>frozen verifers<br>**Full-scale sandbox run**<br>Evaluate terminal<br>or desktop build<br>across isolated<br>container/VM pools<br>**Suite-wide gains**<br>Verify generalized<br>score _𝑄_and<br>token/request<br>savings (Table 2)<br>curate small<br>diagnostic slice<br>promote converged build<br>**Verifer calibration**: replay archived trajectories and inspect changed verdicts.<br>Publish a new verifer version to the task store; earlier results are never overwritten.|**Suite-wide gains**<br>Verify generalized<br>score _𝑄_and<br>token/request<br>savings (Table 2)||
|**Curated diagnostic slice**<br>Small human-reviewed<br>high-value<br>cases targeting<br>core failure modes<br>**Lightweight TUI build**<br>Shared core runtime<br>in container<br>sandboxes; fast,<br>low-cost runs<br>**Diagnose & refne**<br>Audit trajectories<br>and token ledgers;<br>fx tool contract,<br>prompt, or runtime<br>**Full & held-out suites**<br>Versioned<br>benchmarks, disjoint<br>held-out splits,<br>frozen verifers<br>**Full-scale sandbox run**<br>Evaluate terminal<br>or desktop build<br>across isolated<br>container/VM pools<br>**Suite-wide gains**<br>Verify generalized<br>score _𝑄_and<br>token/request<br>savings (Table 2)<br>curate small<br>diagnostic slice<br>promote converged build<br>**Verifer calibration**: replay archived trajectories and inspect changed verdicts.<br>Publish a new verifer version to the task store; earlier results are never overwritten.|**Verifer calibration**: replay archived trajectories and inspect changed verdicts.<br>Publish a new verifer version to the task store; earlier results are never overwritten.|**Verifer calibration**: replay archived trajectories and inspect changed verdicts.<br>Publish a new verifer version to the task store; earlier results are never overwritten.|**Verifer calibration**: replay archived trajectories and inspect changed verdicts.<br>Publish a new verifer version to the task store; earlier results are never overwritten.|
|||||


Figure 25 | Two-speed harness iteration and full-suite validation. Rapid inner-loop iterations pair
a lightweight TUI build (sharing the core runtime) with a small human-reviewed diagnostic slice;
converged mechanisms are promoted to full and held-out suites under frozen verifiers (verifier updates
replay over archived trajectories without overwriting prior verdicts).


**6.1.** **Evaluation Principles**

Frontier agent benchmarks consist of high-difficulty, long-horizon tasks whose full execution consumes
billions of tokens and multi-hour sandbox runs, making full-suite reruns impractical for multi-round
trial and error on an evolving harness. We therefore apply the same efficiency discipline to developing
the harness itself through a two-speed loop (Figure 25). Because our terminal (TUI) and desktop
clients share one core agent runtime, prompt assembly, and tool layer, day-to-day iteration packages
a lightweight TUI build for fast container execution—reserving heavier desktop VM builds for GUIspecific paths—and iterates rapidly on a small, human-reviewed slice of high-value diagnostic cases
chosen to expose general prompt, tool-contract, context, or runtime flaws rather than benchmarkspecific quirks. Only after a mechanism converges on this diagnostic slice do we promote the build to
full benchmarks and disjoint held-out splits against versioned verifiers (Appendix B.1); across browser,
desktop, and tool-use suites, general fixes refined on small reviewed slices consistently translate into
suite-wide score and token-efficiency gains (Sections 3 and 6.2–6.5). When PTC is active, verifiers
inspect executed tool operations inside `run_code` rather than top-level tool names alone; alongside
agent evaluations, each release also gates desktop and CLI responsiveness—startup, idle CPU/RSS,
long-history scrolling, streaming latency, and multi-hour soak stability—across 50 client scenarios so
runtime regressions never ship behind unchanged task scores.


_𝑄_
Quality averages normalized verifier scores over all scheduled runs (execution failures scored zero),
paired with raw tokens, requests, and retries per accepted run (Eq. (18); Appendix B.2). Under
Table 2, an optimization must either improve quality without raising resources or cut resources

_𝜀_
within a pre-specified margin ; comparisons lacking a pre-registered margin report paired bootstrap
intervals without claiming a formal optimization verdict.


34

MiniMax Code: Harness Engineering for Agent Efciency


**6.2.** **Public Benchmarks**

Table 12 summarizes end-to-end scores across twelve public suites integrated into MiniMax Code
spanning software engineering, web research, professional knowledge work, and GUI use. Software
engineering, BrowseComp, DRACO, and GDPval run MiniMax Code `0.8.0` on one M4 checkpoint at
max reasoning effort; WebArena Verified reports the programs-on arm of Table 7; and APEX-Agents,
AutomationBench, and OSWorld 2.1 use suite-specific configurations. The suite spans established agent
benchmarks alongside recent unsaturated CLI and scientific-workflow suites (Terminal-Bench 4.0
CPU and Terminal-Bench-Science 0.1) to anchor frontier capability across difficulty regimes; because
task horizons, scoring rules, and suite-specific harnesses differ across rows, cross-row token totals are
not pooled here and paired resource ledgers are reported in Sections 3–4 and 6.3–6.5.


Benchmark Evaluation scope Score (0–100)

_Software engineering and terminal execution_
DeepSWE (Datacurve, 2026) 113 × 4 68.14
ProgramBench (Yang et al., 2026) 200 × 1 74.81
Terminal-Bench 2.1 (Merrill et al., 2026) 89 × 5 92.13
Terminal-Bench 4.0 CPU (Marten, 2026) 63 × 3 35.98
Terminal-Bench-Science 0.1 (Terminal-Bench-Science Team, 70 × 3 15.24
2026)

_Web research and professional work_
BrowseComp (Wei et al., 2025) 1266 × 1 87.44
DRACO (Zhong et al., 2026) 100 × 1 69.36
GDPval (Patwardhan et al., 2026) 220 × 1 88.33
APEX-Agents (Vidgen et al., 2026) 480 × 1 48.33
AutomationBench (Shepard and Salimans, 2026) 600 × 1 46.17

_Computer and browser use_
OSWorld 2.1 (Xie et al., 2024; Yuan et al., 2026) 108 × 2 69.21
WebArena Verifed (El Hattami et al., 2025; Zhou et al., 2024) 210 × 1 (hard subset) 82.86

Table 12 | Internal evaluations on public benchmarks integrated into MiniMax Code on an M4
checkpoint (tasks × repeats; execution failures scored zero; BrowseComp and DRACO use an M4
judge).


**6.3.** **Self-Built Efficiency Benchmark**

To evaluate end-to-end deliverables alongside mechanism-specific suites, we maintain a 79-task
internal general-work regression suite spanning software construction, debugging, data analysis, and
business/scientific/legal document production (three capabilities and at least one non-obvious failure
mode per task; protocol in Appendix C.1). Each task averages equally weighted binary rubric checks
fixed before execution and gates releases at _𝜀_ = 5 pt paired-bootstrap non-inferiority (Section 2.4).
Table 13 reports quality and token ledgers by expected artifact type on an M4 checkpoint at max

_𝜏_
reasoning effort; spreadsheets account for 52 of 79 tasks and 71.6% of total weighted cost, with a
suite-wide cache-hit rate of 98.1%. Addressing general edit and truncation failure modes identified
on small human-reviewed diagnostic traces and then measuring on fixed targeted kernel suites on

_._ _._
M4 (Table 19), cumulative improvements to the file-edit kernel raised pass rate from 0 925 to 0 978
across 93 tasks, and result-handling with truncation-recovery guidance raised retrieval accuracy from

_._ _._
0 706 to 0 754.


35

MiniMax Code: Harness Engineering for Agent Efciency


_𝜏_
Score Raw tokens Cache-hit Share of
Artifact type (tasks) _𝜏_
(%) per run (M) per run (M) rate suite

Spreadsheet (52) 77.51 26.53 6.90 98.2% 71.6%
Document (20) 80.76 15.14 4.16 97.9% 17.1%
Workspace (4) 92.45 32.60 9.06 97.7% 7.5%
Web page or slides (3) 80.96 22.04 6.16 97.1% 3.8%

Whole suite (79) 79.22 23.72 6.28 98.1% 100%

Table 13 | 79-task general-work suite by artifact type on an M4 checkpoint at max effort (three
runs/task, 237 scheduled runs; five execution failures scored zero; resources over 232 usage-complete
runs at _𝛼_ c = 0 _._ 2 _, 𝛼_ - = 4; Appendix C.1).


**6.4.** **Harness Gains Across Model Generations and Families**

A harness mechanism tuned on one model may persist, shrink, or be absorbed on a stronger or
third-party model (Eq. (2)). Table 14 compares five token-layer mechanisms across M3.1-Flash,
DeepSeek-V4.1-Flash-1017, and an M4 checkpoint (historical M3.1-Flash build notes and `0.8.0`
cross-family protocols in Appendices B.3 and E.1).



Component Measure M3.1-Flash DeepSeek-V4.1Flash-1017



M4 Reading



Tool Search
deferral (§3.2)

Argument repair
(§3.2)


Window freeze
(§3.2)


Compact browser
observations
(§3.6)

Compact
observations +
programs (§3.6)



_𝐺_
tok, 162-tool main suite 2.02 1.85 1.87 Persists
across tiers



_𝐺_
raw on WA60 1.63 1.38 1.59 Persists


_𝐺_
raw on WA60 3.58 2.37 3.31 Persists
across
families



Call-error rate, without →
with repair


Byte-identical prefix after
tool change; Δ uncached
input



3.15% → 0.45% → 0.51%
0.46% (n.s.)



0.41% → Absorbed by
0.31% (n.s.) newer
models



2% → 98%;
−94 _._ 7%



0% → 100%;
−95 _._ 9%



0% →
100%;
−95 _._ 9%



Modelindependent



Table 14 | Token-layer gains across M3.1-Flash, DeepSeek-V4.1-Flash-1017, and M4 ( _𝐺_ tok uses

_𝜏_ _𝐺_ _𝜂_
weighted cost, Eq. (3); raw uses unit-weight raw tokens raw, Eq. (18); protocols in Appendices B.3
and E.1).


The rows illustrate all three regimes of Eq. (2). _Context-bounding mechanisms persist_ : in MiniMax
Code `0.8.0`, 162-tool deferral yields _𝐺_ tok = 2 _._ 02 on M3.1-Flash (95% CI [1 _._ 58 _,_ 2 _._ 57]; pass rate
87 _._ 8% → 94 _._ 9%, +7 _._ 1 pt [+1 _._ 0 _,_ +14 _._ 5]; input tokens −36 _._ 6%, weighted cost −46 _._ 6%) and _𝐺_ tok = 1 _._ 85
on DeepSeek-V4.1-Flash-1017 ([1 _._ 48 _,_ 2 _._ 30]; pass rate 83 _._ 0% → 91 _._ 0%, +8 _._ 0 pt [+2 _._ 0 _,_ +15 _._ 0]; input
tokens −42 _._ 9%, weighted cost −40 _._ 7%), matching 1 _._ 87 on M4. On WA60 in `0.8.0` —where single-step
baselines already defer the browser schema via Tool Search—compact observations on DeepSeekV4.1-Flash-1017 yield _𝐺_ raw = 1 _._ 38 (95% CI [1 _._ 17 _,_ 1 _._ 64]; 96/120 vs. 100/120 passes, raw tokens

0 _._ 694×, requests 0 _._ 998×; weighted _𝐺_ tok = 1 _._ 38) and adding browser programs yields _𝐺_ raw = 2 _._ 37
([1 _._ 94 _,_ 2 _._ 89]; 101/120 passes, raw tokens 0 _._ 427×, requests 0 _._ 622×; weighted _𝐺_ tok = 2 _._ 10), tracking


36

MiniMax Code: Harness Engineering for Agent Efciency


_𝐺_ _._ _._
the M4-to-M3.1-Flash raw ratios (0 98 and 0 92). _Model-error shims get absorbed_ : lossless argument
repair cut call errors nearly sevenfold on M3.1-Flash (3 _._ 15% → 0 _._ 46%), whereas both DeepSeek-V4.1Flash-1017 (0 _._ 45% → 0 _._ 51%, 33/7 _,_ 324 vs. 40/7 _,_ 858 calls; pass rate −0 _._ 9 pt [−4 _._ 7 _,_ +2 _._ 7]) and M4
(0 _._ 41% → 0 _._ 31%) already sit near a 0 _._ 4%–0 _._ 5% floor. _Pure runtime invariants are model-independent_ :

compaction-window freezing yields 0% → 100% byte-identical prefixes across 54 changed-tool pairs
and −95 _._ 9% ([−96 _._ 3 _,_ −95 _._ 3]) uncached input at +0 _._ 0 pt pass-rate change on DeepSeek-V4.1-Flash1017, identical to M4.


**6.5.** **Comparison with Other Harnesses**

Because many public benchmarks test standalone model intelligence rather than joint model-andharness capability, we curate 230 tasks that heavily exercise the harness from public suites across
software engineering, terminal and collaborative workflows, computer and artifact use, cybersecurity,
deep web search, tool-assisted reasoning, and multimodal understanding (hereafter the _230-task_
_benchmark_ ). We compare MiniMax Code against seven external harnesses—Claude Code (Anthropic,
2026a), oh-my-pi (omp) (Stencil Labs, 2026), OpenCode (OpenCode contributors, 2026), Codex (OpenAI, 2026), DeepSeek Harness (DeepSeek-AI, 2026), standalone pi (Zechner, 2026), and Hermes
Agent (Nous Research, 2026)—on the 230-task benchmark using one M4 checkpoint and frozen
verifiers, each under its native default configuration (Appendix D.2; Table 15 and Figure 26).


Raw candidate tokens Weighted cost


_𝜏_
Harness Version Score (%) Total (B) Per task (M) per task (M)

claude-code 2.1.280 58.18 11.092 48.23 11.16
omp 18.2.7 57.64 5.478 23.82 6.14
minimax-code 0.8.0 57.59 4.755 20.68 5.01
opencode 1.18.32 56.96 5.911 25.70 6.04
codex 0.153.4 56.90 4.901 21.31 5.03
deepseek-harness 0.2.0-rc.2 56.87 5.522 24.01 6.03
pi 0.80.7 54.19 3.991 17.35 4.21
hermes 0.18.2 53.89 5.433 23.62 5.62

Table 15 | Eight harnesses on the 230-task benchmark with one M4 checkpoint (single snapshot;
execution failures scored zero and one trailing in-flight task each in `minimax-code` and `pi` excluded
from Score at capture [229/230; Appendix D.2], while per-task token columns divide total M4
gateway uncached input, cache reads, and output by all 230 assigned tasks; _𝜏_ uses _𝛼_ c = 0 _._ 2 _, 𝛼_ - = 4).


_._ _._
Scores among the top six harnesses span just 1.31 points (58 18% vs. 56 87%), whereas candidate

_._ _._ _._
tokens vary nearly threefold (17 35M to 48 23M per task). MiniMax Code scores 57 59%—with
paired task-cluster 95% bootstrap intervals spanning zero against every top-tier peer (Δ _𝑄_ = −0 _._ 59 pt

[−3 _._ 65 _,_ +2 _._ 46] vs. Claude Code, −0 _._ 05 pt [−3 _._ 93 _,_ +3 _._ 76] vs. oh-my-pi, +0 _._ 62 pt [−3 _._ 27 _,_ +4 _._ 56] vs.
OpenCode, +0 _._ 69 pt [−3 _._ 39 _,_ +4 _._ 73] vs. Codex, and +0 _._ 71 pt [−3 _._ 26 _,_ +4 _._ 63] vs. DeepSeek Harness;

_._ _._
Appendix D.2)—while consuming 57 1% fewer raw candidate tokens than Claude Code, 19 6% fewer

_._ _._ _._
than OpenCode, 13 9% fewer than DeepSeek Harness, 13 2% fewer than oh-my-pi, 12 5% fewer

_._ _._ _._
than Hermes, and 3 0% fewer than Codex; standalone pi uses 16 1% fewer raw tokens (16 0% lower
_𝜏_ ) but trails by 3 _._ 40 pt ([−0 _._ 45 _,_ +7 _._ 46]; +3 _._ 70 pt [−0 _._ 22 _,_ +7 _._ 60] vs. Hermes), so _no harness scores_
_higher with fewer raw or weighted candidate tokens than MiniMax Code_ . Gateway cache reads account

_._ _._ _._
for 94 5% (oh-my-pi) to 97 7% (Claude Code) of candidate tokens across all eight harnesses (96 4%
in MiniMax Code: 4 _._ 582B cache reads, 152 _._ 73M uncached input, and 20 _._ 75M output, _𝜏_ ≈ 1 _._ 15B or

_._ _𝜏_ _._
5 01M/task), so weighted cost preserves the advantage: even against Claude Code’s 97 7% cache-hit

_𝜏_ _._ _._ _._ _._ _._
rate, MiniMax Code cuts by 55 1% (5 01M vs. 11 16M/task), and by 18 5% vs. oh-my-pi (6 14M),


37

59


58


57


56


55


54



MiniMax Code: Harness Engineering for Agent Efciency

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|
|---|---|---|---|---|---|---|---|---|
||~~**Mini**~~|<br>~~**ax Code**~~|~~oh-my-pi (omp~~|~~ )~~||~~Cla~~|~~de Code~~||
||||Ope|nCode|||||
||||||||||
|||Codex|DeepSee|k Harness|||||
||||||||||
||pi||Hermes||||||



15 20 25 30 35 40 45 50

Candidate tokens per assigned task (M), lower is better



MiniMax Code Other harnesses Observed Pareto frontier (guide only)

MiniMax Code vs. Claude Code
Tokens: 4.755 B vs. 11.092 B (57.13% fewer)
Score: 57.59% vs. 58.18% (0.59 pt lower)


Figure 26 | Score versus candidate tokens per assigned task across eight harnesses on one M4
checkpoint (230 tasks, single run). The dashed line connects observed non-dominated points.


_._ _._ _._ _._ _._ _._
17 0% vs. OpenCode (6 04M), 16 9% vs. DeepSeek Harness (6 03M), 10 8% vs. Hermes (5 62M),

_._ _._
and 0 4% vs. Codex (5 03M). Because Claude Code, MiniMax Code, DeepSeek Harness, Hermes,
OpenCode, and Codex route subagents to the M4 checkpoint while role-routed harnesses omit non-M4
auxiliary calls from candidate totals, MiniMax Code’s token advantage against role-routed setups
is conservative. Combined with Section 4.4, whole-system cost per accepted task ( _𝐶_ cost/ _𝑊_ ) drops
through two multiplicative levers: MiniMax Code cuts single-model token volume on M4, and M4 +
Flash pairing cuts per-token price across delegated execution.
