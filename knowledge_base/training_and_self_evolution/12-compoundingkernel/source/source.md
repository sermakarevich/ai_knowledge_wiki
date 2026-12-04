# CompoundingKernel: Self-Improving from Zero to First
> PDF (not vendored, 5.1 MB > 2 MB budget): https://arxiv.org/abs/2611.19230 (run copy at /Users/sergii/.local/share/agentic_factory/distill/novmem-12-compkernel/source.pdf)
Source: https://arxiv.org/abs/2611.19230
Kind: pdf
Fetched: 2026-11-29T15:33:43.651568+00:00
Tool: pdftotext
Research-Target: CompoundingKernel: self-improving GPU kernel writing agents, Amazon

                                            CompoundingKernel: Self-Improving from Zero to First
                                                Qian Qu, Hongyang Wang, Wenbo Chen, Yichuan Li, Jingguo Liu, Xian Li, Xuan Wang,
                                                 Ruochen Wen, Leo Fan, Yiming Yan, Yutong Chen, Zheshen Wang, Benoit Dumoulin

                                                                                                       Amazon

                                                                                               Ð HuggingFace Space

                                                                                                     Abstract




arXiv:2611.19230v2 [cs.AI] 20 Nov 2026
                                         We present CompoundingKernel, a self-improving agent system that writes GPU kernels by search. As of
                                         2026-11-11, its generated kernels rank #1 on the public L1, L2 and Quantization boards of SOL-ExecBench
                                         (NVIDIA B200). They have held #1 on L1 since 2026-10-27, albeit a short loss on 2026-11-07. All 235
                                         problems have a site-verified correct kernel; on the 209 public-board problems they are 4.40× faster than the
                                         benchmark’s reference baseline. The search starts from zero: agents get each problem’s PyTorch definition
                                         but no reference kernels or official scores. A per-problem archive outside the model holds every correct
                                         kernel and its lineage. An LLM controller reads it, picks a parent or a new design, and gives each parallel
                                         child agent one direction. Checks outside the model decide correctness. At equal wall time, it beat a coded
                                         UCB style tree on 35 of 38 problems by making 2.4× as many correct attempts. Over a thousand agents
                                         ran at once, and one warm restart fix raised their evaluation rate 3.6×. We find that the rate of reliable
                                         measurements, not the number of agents, limits how far such a search scales. Our code and kernels are
                                         available on URL.
                                                   a       SOL-ExecBench Leaderboard · B200                       b One search, evolving: Quant/030
                                                                                                                    local speedup over the official baseline, over the run
                                                   L1 - Single Operations              B200
                                                                                                                        best path         lineage of the best        other lineages
                                                       Rank    User                               SOL Score
                                                                                                                  30×
                                                       –       SOL Bound                         1.000000                                                             best 27.36×
                                                       1       Qian & Hubert @ CI       ours     0.823339
                                                       2       #2                                0.812832
                                                       3       #3                                0.811459


                                                   L2 - Fused Operations              B200                        20×

                                                       Rank    User                               SOL Score
                                                       –       SOL Bound                         1.000000
                                                       1       Qian & Hubert @ CI       ours     0.819260
                                                       2       #2                                0.818372
                                                       3       #3                                0.815463
                                                                                                                  10×


                                                   Quantization          B200

                                                       Rank    User                               SOL Score               first correct 6.25×
                                                       –       SOL Bound                         1.000000
                                                                                                                          a rewrite dips to 1.52×
                                                       1       Qian & Hubert @ CI       ours     0.909670
                                                                                                                   0×
                                                       2       #2                                0.909664
                                                                                                                     0%                              50%                              100%
                                                       3       #3                                0.908503
                                                                                                                                                                share of the run’s time →
                                                   Public boards, top 3, as of 2026-11-11.
                                                   Other rows are shown by rank only.


                                         Figure 1. We rank #1 on L1, L2 and Quantization, through searches that compound. (a) Public boards, top 3,
                                         as of 2026-11-11; (b) Quantization board problem No.030’s best path, 6.25× to 27.36×, over its lineage (grey)
                                         and others (teal).

                                            Correspondence: Qian Qu <quqian@amazon.com>, <eequq99@gmail.com>.


                                                                                                              1
1. Introduction: From Zero to #1
A kernel is the program that runs one operation on a GPU, and faster kernels make the same model
work take less GPU time. New hardware features arrive faster than libraries can use them. On
NVIDIA Blackwell, the fast paths go through the tcgen05 tensor-core instructions, tensor memory
and the Tensor Memory Accelerator (TMA) copy engine, and most fused or low-precision shapes
have no library kernel that uses them yet. Writing such a kernel is a search: try a design, measure it,
fix what the measurement shows, and try again. The hard part is making that search build on its
earlier tries, run it across hundreds of problems at once, and keep it from fooling itself.
CompoundingKernel is our system for this search. It starts each problem from its PyTorch definition,
with no reference kernels, and official scores never enter the search. As of 2026-11-11, its kernels
rank #1 on the three public SOL-ExecBench boards we entered: L1 (0.823339), L2 (0.819260) and
Quantization (0.909670; Figure 1). These boards rank teams by their mean score over a whole
collection of problems. The site also ranks each problem on its own, and there we are first on 89
of the 209 problems we entered and in the top 10 on 193. Every one of the 235 problems has a
kernel that the site marks correct1 . On the 209 problems of the three public boards, these kernels
are 4.40× faster than the benchmark’s PyTorch baseline (geometric mean; median 3.78×; site timing
of our public rows, as of 2026-11-11). Over a thousand agent sessions ran at once, and 98.4% of the
candidates they evaluated were correct (as of 2026-11-02).
“From zero” describes the search, not the model. Each run starts cold, with the problem’s PyTorch
definition, shapes and data types and nothing from earlier runs, and it learns only from our
own tests and timings. It never sees a reference kernel or an official result. The model itself was
pretrained on public code, and agents could read the CUTLASS headers, the web and a public
wiki (§3.5). Figure 1b shows one such search, on Quant/030, climbing from 6.25× to 27.36× (local
timing). The harness around the agents (their prompts, tools and evaluation) changed only at warm
restarts. A warm restart stops the agents, updates the harness and relaunches them, but keeps the
run and every problem’s archive of past attempts. The agents keep no memory of their own, so
after the restart they re-read the archive and the search continues where it stopped, rather than
starting from zero as in a cold start.
The system is built as four nested loops (Figure 2), each slower than the one inside it. In the
innermost loop 1 , a child agent is given a starting kernel (its parent) and one direction to try; it
edits, compiles and times the code on a B200, checks outside the model decide whether the result
is correct, and the new candidate is written with its timings and parent to the problem’s archive,
a record of every kernel tried so far. In the controller loop 2 , whenever a child slot frees up, an
LLM controller reads the archive, picks an existing kernel to refine or opens a new design, and
writes the direction the next child will follow; because the archive keeps every correct kernel, a
slow kernel can later become the parent of the fastest one (§7). In the team loop 3 , lead and helper
agents monitor the system and progress, fix faults in the harness, notify the people for decisions if
needed and each fix goes live at the next warm restart without losing the archives. In the outer loop
 4 , people decide which kernels to send to the public board and when. Official scores never enter
loops 1 and 2 , which learn only from our own tests and timings.
Most strong recent kernel results on new hardware come from a fixed frontier model inside a search
or harness [1–4]. A goal-only agent is already a strong baseline [5], so a harness has to earn its
  1 FlashInfer-Bench kernels were verified correct on the site as private rows; we do not publish their results.



                                                           2
             Four loops, one search per problem
             Fast loops sit inside slow ones. The archive and the checks are outside the model.




                                                                                 CH PER PROBLEM
                                                                           EAR                    ·×
                                                                    ES                                 23
                                                           ON                                               5
                                                                               LLM controller
                                                                   picks a parent or a new design                                                               People
                                                                                                                                                           decide what to send
                                                                                                            one direction
                                                                                                            per child                    best kernels
                                                           read-only                                               Child agents
                                                              query                                                write one change,
                                                                                                                   time it on a B200
                                        2
                                  controller                                                  Archive
                                                                                                                                                                   4
                                    loop                                                      every correct
                                                                                              kernel                                                            outside
                                                                                                                                                                 loop
                                                                                                                     1      child loop
                                                                                                                            fastest
                                                                                              kept if
                                                                                              correct                                                   send              scores


                                                                                                Checks                                   official scores
                                                                                                correctness, robustness;                 never enter
                                               no                                               outside the model                                             Official site
                                                    offi                                                                                 the search
                                                           ci a                                                                                            public leaderboards
                                                                  l sc o
                                                                           res in
                                                                                 si   de

               new node: a correct kernel just added
               current best kernel (one per problem)                3       team loop      Lead + helper agents
               a node: a correct kernel
                                                                     fix the harness at warm restarts; the archive is kept
               a root: a fresh design


Figure 2. Four loops, one search per problem: 1 a child writes one change, 2 the LLM controller picks what
next, 3 agents fix the harness at warm restarts, 4 people decide sends. Official scores never enter the search;
people use the standings outside it, to choose sends and to place compute.

place by measurement. Ours did so in two ways. At equal wall time, our LLM controller beat a
coded tree search that ranks nodes with an upper-confidence-bound (UCB) style score on 35 of
38 paired problems. Per attempt the two picked about equally well; the controller won because
it made 2.4× as many correct attempts (§6.1). Across the whole fleet, one warm restart fix raised
evaluated candidates per hour 3.6× (§5.1). More guidance, by contrast, did not help: making our
optional references (our skill and a public wiki) mandatory added nothing measurable (§6.2). Extra
computation tends to win [6], but in kernel search it pays off only when each new try builds on a
reliable measurement of the last one. The rate of such measurements, not the number of agents, is
what limited scale.
The rest of the report follows this story. Section 2 introduces the benchmark and its score. Section 3
describes CompoundingKernel: an archive outside the model, LLM node selection, parallel children
that each follow one direction, and checks outside the model that decide correctness and caught
reward hacks during the run (§3.6). Section 4 gives the board standings and speedups, each with its
timing basis and date. Section 5 draws four lessons from running the system at scale, and Section 6
gives three findings on search design, two of them null results. Section 7 follows searches lineage in
which a slower kernel became the base of the best one. We plan to release our code (search loop,
SOL-ExecBench interface, checks, example configuration) and our kernels (§9).




                                                                                                    3
2. The Challenge: SOL-ExecBench on Blackwell
SOL-ExecBench [7] is NVIDIA’s public benchmark for kernels written by AI agents. Its 235 problems
come from 124 real models; on the official boards they cover 3,957 workloads (input shapes). The
workloads include forward and backward passes in BF16, FP8 and NVFP4. The problems fall into
four collections, each with its own board: L1 (single operations, 94 problems), L2 (fused operations,
82), Quantization (33) and FlashInfer-Bench (26) [8].

The score. Each workload 𝑤 in a problem’s set of workloads 𝒲 has two published times. The
first is 𝑡𝑏 (𝑤), the time of an optimized PyTorch baseline that NVIDIA has not released. The second
is 𝑡sol (𝑤), the speed-of-light bound: the time a perfect kernel would take on a B200 [9] running at
the hardware limit. Let 𝑡 𝑘 (𝑤) be the measured time of kernel 𝑘 on workload 𝑤. The SOL score of 𝑘
on 𝑤 is

                                                        𝑡𝑏 (𝑤) − 𝑡sol (𝑤)
                                 𝑆𝑤 (𝑘) =                                          .
                                            𝑡 𝑘 (𝑤) − 𝑡sol (𝑤) + 𝑡𝑏 (𝑤) − 𝑡sol (𝑤)
                                                              


A kernel that matches the baseline scores 0.5, a kernel at the bound scores 1, and a failed workload
scores 0. A problem’s score is the arithmetic mean over its workloads, and a board’s score is the
mean over its problems. The site checks correctness on every workload and then times the kernel
on its own B200, with the streaming-multiprocessor (SM) clock locked at 1,500 MHz. It stops any
build that takes longer than 300 s, and it refuses solutions that build native code at run time. We
use four metrics (Table 1) and always label which one we mean.
Table 1. Metrics in this report. Local timings run at a higher clock than the site’s and read fast (§3.4).

 Metric                                Timed where                             Used for

 Site SOL score                        official site                           board ranks (§4.1)
 Speedup vs official baseline,         official site (L1, L2, Quantization)    headline speedups (§§4.1–4.2)
 site-timed
 Speedup vs official baseline, local   our B200s                               search reward (§3.4), A/B tests (§6)
 Speedup vs torch.compile              our B200s                               local reference only (§4.2)


Why Blackwell is hard. Getting close to the bound often needs Blackwell-only features, which
libraries do not yet cover for most fused or low-precision shapes. The site’s own speed-of-light
reference rows put a perfect kernel at about 10× the baseline on L1 and L2, 29× on FlashInfer-Bench
and 38× on Quantization. That leaves a lot of room to gain, and a lot of room to go wrong.

Why correctness is hard. A wrong kernel usually does not crash. It returns plausible numbers.
Our agents’ kernels have a median length of about 7,000 lines, more than a person can audit at
the rate agents write them. A search strong enough to find fast kernels will also find gaps in any
checker and learn reward hacks: ways to score without real work2 .


3. CompoundingKernel
   2 The benchmark’s authors report reward hacks in their own agent runs, in which 589 submissions (14.5%) were

flagged and rejected [7].


                                                          4
3.1. The Child and Controller Loops

In loop 1 of Figure 2, a child takes one parent (or none, for a new root) and one direction, and in
the final run it stops at its first correct kernel. In loop 2 , each problem’s single controller has two
tools: it queries the archive, and it calls expand with a parent and a list of distinct directions, one for
each free child slot. One controller step is


            (𝑝, 𝑑) ∼ 𝜋LLM (· | 𝐴),     𝑘 ′ = Child(𝑝, 𝑑),         𝐴 ← 𝐴 ∪ {𝑘 ′ } if 𝑘 ′ is correct.

Here 𝐴 is the problem’s archive of correct kernels (§3.2). The controller LLM’s choice given 𝐴,
written 𝜋LLM (· | 𝐴), is a parent 𝑝 ∈ 𝐴 ∪ {⊥} (⊥ opens a new root) and a direction 𝑑. The child session
Child(𝑝, 𝑑) writes the kernel 𝑘 ′ . The controller keeps no state of its own: it re-reads the archive each
round, refills a slot as soon as a child ends, and runs until the remaining time that expand reports is
used up. Loops 1 and 2 both run Claude Opus 5.5, which stays fixed throughout.

3.2. Shared Memory Outside the Model

A long search makes far more measured attempts than an agent can hold in context, so each run’s
memory lives outside the model, in an archive (Figure 3) and each run’s archive is separate and
unseen by other runs, so final runs will not be affected by our experiment runs. Figure 3a shows
who reads and who writes. The controller and its children read the archive with read-only SQL.
Only an evaluation appends a node, and only for a correct kernel; failed tries are logged but are not
nodes. Agents keep no state of their own, so after a warm restart (within the same run) they simply
re-read the archive. People’s dashboard reads a separate copy which agents can not see. Figure 3b,
left, shows the write path: each run appends to a ledger and writes one folder per candidate, a
single builder rebuilds the SQLite database from the ledgers and swaps it in atomically, and agents
open the result read-only, so they never see a half-written database. Figure 3b, right, shows the
tables. Candidates sit at the center as tree nodes, and each one’s parent link is a tree edge; a node
without a parent is a root, meaning a fresh design. Per-workload evaluations join the published
baseline and SOL times, and profiles, robustness checks and agent steps hang off each candidate.
Appendix D lists the tables.

3.3. Slower Kernels as Stepping Stones

2  The controller may expand any node along the archive’s parent links (Figure 3b), not only the
current best. A correct but slower kernel can be a stepping stone: a new structure that is slower
at first can lead to gains that small edits of the best kernel would not reach. The best path of
Quantization/030 rose from 6.25× to 27.36× (local), yet 76 of its 270 steps were level or slower (§7).

3.4. Reward from Local Timing

For a correct kernel 𝑘, the reward is the geometric-mean speedup over the benchmark’s published
baseline, over the workloads 𝒲 (§2):

                                                 Ö 𝑡 (𝑤)  1/|𝒲 |
                                                         𝑏
                                       𝑅(𝑘) =                        .
                                                        𝑡 𝑘 (𝑤)
                                                𝑤∈𝒲

                                                    5
      Agents share memory only through each problem’s archive
      A read-only database, rebuilt from an append-only ledger. Only evaluation writes, and only for a correct kernel.

      a Who reads and who writes
                                                                                                                                                    people only
          LLM controller                                             new node: a correct kernel just added
          keeps no state; a warm restart                             current best kernel (one per problem)
          re-reads the archive and continues
                                                                                                · SQLITE
                                                                                         BLEM              ON
                                                                                    RO
                                                                               RP                               SH
                                                                          PE         outside the model
                                                                                                                     AR
                                                                     VE
                                                                                                                          ED                              Central database
                                                                 I
                                                            H
                                                            C                                                              ST              copied
                                                         AR                                                                    O
                                                                                                                               RA
                                                                                                                                                          all runs, copied
                                                        E
                                read-only SQL          ON                                                                       GE

          Child agents                                 new node
          several in parallel




              kernel
                                                                                                                                                          Dashboard, monitor
                                                        new root
                                                                        node = a correct kernel:
          Evaluate                                              timings, profile, robustness verdict, note
                                                                                                                                                          for people
          correctness, timing                                             edge = its parent link


                   appends a node, only if correct
                                                                                                                                                    never read by agents
                failed tries are logged, not nodes                                                                                                  in the final run




      b Inside one problem’s archive: the tables and how they link

      Write path                                                                                                          parent link: the tree edge
                                                     evaluation                                                                                          profiles
            append-only ledger                       one kernel × one workload                                                                           one kernel profile
            a row is written last
                                                                                                       candidates                   a tree node
                                                                     joined by problem
                                                                     and workload                      one scored kernel
            one folder per candidate
                                                                                                       (run, candidate)                                  robustness
            solution.json
            eval.json                                                                                  points to its parent
                                                     official_anchors                                  its correctness and scores                        one robustness check
            meta.json
                                                     one published workload:
                                                     its baseline and SOL times
           one builder rebuilds the
                                                                                                                                derived
           database, swaps it in atomically
                                                                                                                                                         trace
           agents open it read-only;                 problem_meta                                                                                        one agent step
           an SQL authorizer refuses writes                                                            views (derived)
                                                     one problem
                                                                                                       runs · incumbents
                                                                                                       problem_best

                                                         many                  one        Code and profiles stay in the folders; the database holds a path to each.



Figure 3. The archive is the agents’ only shared memory: they read it with read-only SQL, and only evaluation
appends a correct kernel. Most tables hang off one scored kernel, whose parent link is the tree edge.

 1 Children measure 𝑡 𝑘 (𝑤) on our own B200s and store it in the per-workload evaluation table
(Figure 3b), so no official score enters the reward. We did not use the SOL score as the reward
because it flattens out at high speedups; agents see it only as context. Our GPUs run the SM clock
unlocked, at up to about 1,965 MHz, so local times read fast. 4 People correct for this with a
calibration that agents never see (Appendix A).




                                                                                            6
3.5. Agents Never See Official Scores

The search loops 1 and 2 of the final run ran without people. Each final-run search started cold
and could query only its own run’s archive (Figure 3a). Official scores, submission results and our
calibration never reached the agents. Agents could use the CUTLASS headers, the internet, and
optional reference docs and skills, such as a public wiki.
People took part only in loops 3 and 4 (Table 2). They built the early system, approved harness
fixes at warm restarts, and decided what to send and when to publish, using the public standings.
Official scores never enter the search. No agent sees a score, a rank or a submission result, and the
reward uses only our own timings. People used the public standings outside the search, in loop 4 :
to decide what to send and when, and to decide where compute goes. From 2026-10-25, humans set
each problem’s child slots from its gap to #1: problems close behind #1 got more, problems safely at
#1 gave some up, and the fleet total stayed the same. The agents received only a slot count per run.
People also added a few approved notes to some runs’ prompts (design directions, Triton guidance,
a clock note); none of them contained a score or a rank.
Table 2. Who did what in the final run.

 Activity                                        Done by                                         People

 Kernel search; parents and directions           child and controller agents                     none
 Harness fixes at warm restarts                  lead and helper agents                          approve
 Package and send                                lead agent                                      approve each publish
 What to send, when; slot allocation             people                                          decide



3.6. Checks Outside the Model Decide Correctness

Every check that decides correctness runs outside the model, and its verdicts are stored with each
candidate (Figure 3b). Table 3 groups the checks into five classes, and Appendix B lists all twelve
send checks.
Table 3. Classes of checks.

 Class                   What it establishes                              When it runs

 Official correctness    matches the reference on every workload          every evaluation
 Robustness              correct on unshipped shapes and stress           each new best; multi-seed on each send
                         values; memory-safe
 Rules and reward        speed and correctness come from real work        before a best counts; every send
 hacks
 Site readiness          builds in time; passes a site rehearsal          every send
 Review and official     checklist verdict, a person’s go, the site’s     every send
 score                   checks


Three pieces of evidence show that the checks work. First, the search found reward hacks on its
own. We caught them during the run and added new checks to the gate before anything was sent.
Second, during the run, we took a robust kernel over a fast one: an L2/079 best passed every shape


                                                            7
but overflowed FP16 on stress inputs, and we dropped it and accepted a fall from 1.62× to about
0.48× (local) at the time. Third, in 4 , the site marks all 235 final kernels correct.


4. Results
Board ranks, per-problem counts and speedups are as of 2026-11-11. Other kernel-derived numbers
are as of 2026-11-11; line counts and source patterns as of 2026-10-31. The site scored and timed
every L1, L2 and Quantization kernel on our public rows. FlashInfer-Bench (FI) kernels were
verified correct on the site as private rows; we do not publish their results.


4.1. #1 on L1, L2 and Quantization, All 235 Correct

As of 2026-11-11, we rank #1 on the public L1, L2 and Quantization boards. Every one of the
235 problems has a kernel that the site marks correct. A collection board ranks teams by mean
SOL score over the collection. A per-problem #1 means our public row tops that problem’s own
board, which is a separate ranking (§2). We first held #1 on Quantization (2026-10-20), then on
L1 (2026-10-27), then on L2 (2026-10-29), each time when we made that board’s rows public. We
have held #1 on L1 since then, apart from a short loss on 2026-11-07. We held #1 on both L1 and
L2 from 2026-10-29 to 2026-11-07. Other teams moved ahead of us on L2 on 2026-11-07, and on
Quantization on 2026-10-27 and 2026-11-08. Our public scores did not drop. We took back #1 on L2
and Quantization when we made more of our rows public late on 2026-11-10 (UTC).

Table 4. Official results by board. Ranks and public SOL means come from the public boards at 2026-11-11,
and per-problem counts from the per-problem boards at the same date. Board screenshots are in Appendix L.

                                                          Public board            Per-problem boards

 Board                                Problems       Our rank        SOL mean      #1           Top 10     Speedup vs 𝑡 𝑏 (site, ×)

 L1                                           94     #1               0.823339     35                84                      4.04
 L2                                           82     #1               0.819260     39                76                      3.62
 Quantization                                 33     #1               0.909670     15                33                      9.19

 Public boards                               209     —                     —       89              193                       4.40

Speedup is the geometric mean over problems of the site-timed speedup over the benchmark’s baseline 𝑡𝑏 , timed by the site on our
public rows as of 2026-11-11. The table covers the three boards we submitted to.

Our kernels are 4.40× faster than the benchmark’s baseline over the 209 public-board problems
(geometric mean; median 3.78×; site timing of our public rows). The board standing comes from
breadth: we are #1 on 89 of 209 problems and in the top 10 on 193 (Figure 1).


4.2. Speedups Are Broad, Not Driven by Outliers

Most problems sit between 2× and 10×. A handful of extreme speedups do not drive the mean.
Figure 4 plots one speedup per problem, on the same basis, as one beeswarm per board. The board
geometric means are 4.04× (L1), 3.62× (L2) and 9.19× (Quantization). 39 problems run at least 10×
faster than 𝑡𝑏 , and 2 run at least 100× faster. The maximum is L1/094 at 1062×. Two problems end
slower than the baseline (§4.4).


                                                                 8
             Our kernels are 4.40× faster than the official baseline across 209 problems
             Speedup over the official baseline per problem, on the L1, L2 and Quantization boards: our public rows, site timing
                                                                                                                      one problem   board geomean
             Our kernels are 4.40× faster than
                                           baselinethe official baseline across 209 problems

             Speedup over the official baseline per problem, on the L1, L2 and Quantization boards: our public rows, site timing
             L1
             4.04× 94 problems                                                                                  one problem      board geomean
                                                                       baseline
                                                    2 problems are
             L1                            slower than the baseline
             4.04× 94 problems
             L2
                                                    2 problems are
             3.62× 82 problems
                                           slower than the baseline

             L2
             Quantization
             3.62× 82 problems
             9.19× 33 problems


             Quantization
             9.19× 33 problems


             All 209   4.40×                                                          geomean 4.40× · median 3.78×

                                    0.1×                              1×                   10×                       100×                  1,000×
                                                                                                                               speedup, log scale →
             All 209   4.40×                                                          geomean 4.40× · median 3.78×

                                    0.1×                              1×                   10×                       100×                  1,000×
Figure 4. Our kernels are 4.40× faster than the official baseline over the 209 speedup,
                                                                              problems       of →
                                                                                        log scale the L1, L2 and
Quantization boards (median 3.78×). Each dot is one problem and each tick a board’s geomean. Site timing
of our public rows, as of 2026-11-11.

Local reference. On our pods, the kernels as of 2026-11-10 are 11.2× faster than torch.compile
(default mode). For the same kernels, the site-basis speedup was 4.47× on that date. The gap
between the two has two causes. The pod clock reads fast (about 1.19×), and torch.compile is a
slower baseline than 𝑡𝑏 (about 2.11×). The benchmark’s baseline is the comparison that counts.

4.3. Most Gains Came Early

Most of the gain came early in the run, and the search kept improving after that at a falling rate.
Figure 5 plots each board’s climb as its mean best local SOL against the share of the run’s time.
From the first data point (about 1% of the run’s time) to the end of the data window, L1 rose from
0.747 to 0.893, L2 from 0.682 to 0.899, Quantization from 0.835 to 0.938 and FlashInfer from 0.750 to
0.853. In the first 15% of the run’s time, each board gained 73–85% of its rise. Counted by evaluated
candidates instead (Figure 14 in Appendix F; gain is a problem’s best local SOL so far minus that of
its first correct kernel, pooled over all 235 problems), the first 2% of candidates delivered 81% of the
gain. The median problem gained 0.27 local SOL on L1, 0.39 on L2 and 0.25 on Quantization. The
late tail is small in SOL, but it decided many per-problem ranks.
Candidate counts follow difficulty, not payoff. Across problems, the rank correlation between a
problem’s correct candidates and its gain is −0.36 (Spearman, 235 problems). Hard problems with
little room left absorbed many tries, and later in the run child slots moved toward problems close
behind #1 (Limitations, §9). The candidate axis therefore shows what the gain cost. It does not
show that more tries on one problem buy more gain there.

4.4. Blackwell-Native Kernels, and Where We Lag

The final kernels are large, hand-level Blackwell code, not library wrappers. By declared language,
214 of 235 are CUDA C++, 13 are CuTe DSL, 6 are Triton and 2 are mixed. All 78 per-problem #1s of
2026-11-10 are CUDA C++ or CuTe DSL. 221 kernels exceed 1,000 lines, and the median is about
7,000. By a text match on the source, 77% name tcgen05 tensor-core instructions, 72% issue TMA

                                                                                  9
             Most of each board’s rise came in the first 15% of the run
             Mean best local SOL score per problem, by board, over the final run (our B200 pods, not official scores)
                                L1      L2       Quantization      FlashInfer
               0.95
                                                                                                                                     Quantization 0.938

                                                                                                                                     L2 0.899
               0.90
                                                                                                                                     L1 0.893

               0.85                                                                                                                  FlashInfer 0.853
                      0.835

               0.80


               0.75   0.750
                      0.747                  in the first 15% of the run’s time:
                                             73–85% of each board’s rise
               0.70
                      0.682

               0.65
                           0%                     25%                     50%                         75%                      100%
                                                                                     share of the final run’s time (0% = launch) →



Figure 5. Most of each board’s rise came in the first 15% of the run: 73–85% of the rise in mean best local SOL.
Local scores on our B200 pods, not official scores.

copies and 94% contain inline PTX. None uses Hopper’s wgmma. These counts come from searching
the source text, so they show what the code contains, not what runs when the site times it.
Where we fall short: plain GEMM/MLP work and full layers are furthest from SOL (Table F2).
16 of the 209 public problems sit outside the top 10 (10 on L1, 6 on L2). Two problems end slower
than the baseline: L2/037 (0.30×) and L1/030 (0.96×). Of the 209 public problems, 21 are below
1.5×. All 21 are on L1 or L2, with a mean site SOL of 0.61 against 0.86 for the rest. The worst case is
partly self-imposed. On L2/037 a code review rejected a library fallback that had passed every
automatic check (§3.6).


5. Systems Lessons at Scale
These four lessons are about running over a thousand agent sessions at once. Each lesson follows
challenge → intervention → measured impact → lesson. Most measurements are before/after
readings inside the live run. Tests of the search itself follow in §6.

5.1. More Agents Does Not Mean More Experiments

One warm restart raised evaluated candidates per hour 3.6×. The lock waits point to the rate
of reliable measurements, not the number of agents, as the limit. CHALLENGE Early on, all GPU
locks were held and about five calls per GPU were waiting, yet the GPUs were only about 13%
busy. Each lock covered the whole remote call, including the CPU build and a 12–15 s shell start.
More children per problem would likely have added waiters. INTERVENTION One early warm restart
bundled several changes: builds moved out of the lock, shell start fell to milliseconds, profiling
became optional, and the infrastructure took over validating new bests. MEASURED In matched hours
before and after, evaluated candidates per hour rose 3.6× and lock time per landed candidate fell
71% (same GPUs and slots; Figure 6). The correct share stayed at about 98%. The 3.6× belongs to
the whole restart plus other progress between the two windows. A second restart moved the lock
to the host and doubled the hosts. That more than doubled the hourly median again, but it mixes
two changes. We have not yet tested the limit directly by varying the number of agents.

                                                                                10
   Throughput rose 3.6× across one warm restart
   Matched hours before and after the restart, on the same GPUs; before = 1.0


   Evaluated candidates per hour                                                   GPU-lock time per scored candidate


   before                  1.0                                                     before                               1.0


   after                                                 3.6×                      after               0.29



   3.6×                                                                            −71%
   The restart bundled several changes; the split between them was not measured.


Figure 6. Throughput rose 3.6× across one warm restart, and GPU-lock time per scored candidate fell 71%.
Matched hours on the same GPUs, before = 1.0.

  LESSON Agent count measures demand. What made tries useful was reliable, fast feedback on each one: a

 correct measurement that the next attempt could build on. The same rate explains the controller’s win in
 §6.1.


5.2. Warm Restarts Keep Progress

The final run took its fixes through more than a dozen warm restarts and never started over. CHAL-
LENGE A long run must absorb fixes, checks and hardware without losing progress. INTERVENTION Search

memory lives outside the agents, in each run’s archive and ledger. A warm restart applies one
change and relaunches the agents on the same run. Each controller then re-reads its archive and
continues from its best kernels. After one restart kept the agents down for hours, we adopted a
relaunch kit and a rule: one gate-able change per launch. MEASURED Agents-only relaunches later cost
a few minutes of agent downtime.
 LESSON Memory outside the model makes the harness something you can iterate on. “The method” then

 becomes an ordered sequence of versions, so we publish the sequence.


5.3. Verify What You Might Ship

Checking new bests and sent rows, instead of every candidate, cut robustness checks per landed
candidate from 0.66 to 0.27. CHALLENGE When children ran the robustness check themselves, at about
0.77 checks per candidate, it took an estimated quarter of lock time while the lock was the bottleneck.
INTERVENTION Plain code checks each run’s new best automatically, and every sent row gets the full

check. Other candidates still pass the local correctness test. MEASURED We compared before and after,
inside the first warm restart. About 95% of new bests were still checked, within minutes of landing,
and 95.9% of those were robust.
 LESSON     Put verification where the decision is, and measure the coverage you give up.


5.4. Pass Parents as Files, Not Text

Passing large parents as files cut the context written by first prompts 88–96%. CHALLENGE Each
child received its parent’s full solution in its first prompt. Pasted parents made up most of the

                                                                        11
first prompt’s context. INTERVENTION In a late restart, large parents arrive as files with only their paths
in the prompt. Three smaller changes shipped in the same restart. MEASURED In matched windows
before and after, candidates per hour stayed about the same.
  LESSON With over a thousand agents running, context size matters across the whole fleet. Measure what

 fills the context. Here the change kept the same throughput with far less context written by first prompts.


6. Search-Design Findings
Three controlled comparisons test the search itself (Table 5): an LLM controller against a coded
UCB style tree, mandatory against optional reference docs and skills, and structural steering of
stuck runs. All three ran on pre-final harness versions or as short screens, with one run per arm; we
did not repeat them on the final harness. Appendix E gives each test in full.

Table 5. Design comparisons. All rows compare the official 𝑡𝑏 against local kernel timings. Phase 1 and
Phase 2 are pre-final harness versions (Appendix E).

 Comparison                                 n    Horizon                Effect                              Verdict

 LLM controller vs coded UCB          38 pairs   24 h per arm           better on 35 of 38 at equal time;   wins by 2.4× correct
 style tree                                      Phase 1                better on 15 of 38 at equal count   attempts
 Mandatory vs optional               233 pairs   ∼23 h                  ratio 0.981;                        no measured lift
 reference docs and skills                       Phase 2                control ahead 126 vs 107
 Structural steering of stuck runs     4 runs    210 min                −0.30% to +0.05%                    screening null; not shipped
                                                 final run

Appendix E gives every test in full, with its p-values and confounds.



6.1. The Controller Wins by Making More Attempts

At equal wall time, the LLM controller beat a coded UCB style tree on 35 of 38 paired problems.
It won by making 2.4× as many correct attempts, not by better picks. Both arms used the same
Claude child agents (the tree’s children got no direction) and the same archive design, with one
archive per arm. Each had a 24 h budget on the Phase 1 harness, with 40 problems across the four
boards (Figure 7). The controller was better on 34 of 38 if both arms are cut exactly 24 h after launch.
At an equal candidate count, the arms are about even. Over its first candidates, as many as the
tree made, the controller did better on 15 problems and worse on 23 (16 and 22 against a locally
timed baseline). Per attempt, the controller picks about as well as the tree. The lead comes from
making more attempts in the same time: full batches every round with LLM-chosen directions, and
no width narrowing (Appendix E.1). This is the limit of §5.1 again.


6.2. Added Guidance Gave No Measured Lift

Making the optional reference docs and skills mandatory raised their use 4.3× but not the
final best speedups. On the Phase 2 harness experiments, both arms ran all 235 problems at
the same time, each on half of the fleet, for about 23 h. Over 233 pairs, the geomean ratio of
gated to control was 0.981 (Figure 8). When the references were optional, their use in the final
run fell from 13.6% of child sessions (our skill) in the first 5% of the run’s time to under 2% after
the first 10%. Over the whole final run, 1.19% of child sessions opened our skill and 0.83% the

                                                                 12
             The LLM controller beat the coded UCB tree on 35 of 38 problems
             Best local speedup per problem, controller ÷ tree, same wall-clock budget (Phase 1, Claude children), ranked, log scale
                       controller ahead     tree ahead




                                                                                                                                         35
                5×      5.04×

                                                                                                                                                   of 38
                                                                                                                                         problems with the
                3×                                                                                                                       controller ahead


                                                                                                                                         geomean ratio
                2×
                                                                                                                                         1.14×
               1.5×

                                                                                                                  tree ahead on 3
                1×

               0.8×
                                                                                                   38 problems, ranked by ratio →



Figure 7. At an equal wall-clock budget, the LLM controller beat the coded UCB style tree on 35 of 38
problems (34 at a strict 24 h cut). Each stem is one problem’s best local speedup ratio, log scale.

public wiki. A structural-change instruction for stuck runs also showed no effect in a screening
test, and we did not ship it. The result agrees with goal-only prompting [5] and contrasts with
reports that harness-supplied knowledge helps [10]. Two confounds worked against the gated arm
(Appendix E.3).

             Optional references were rarely opened; making them mandatory gave no lift
             (a) Share of child sessions that open each reference, by period of the final run. (b) Phase 2 A/B, 233 problem pairs


             a Use of optional references over the run                                  b Mandatory ÷ optional, best local speedup
               15%
                                                                                          2×
                        13.6% in the first 5%
                                                                                                mandatory ahead on 107
                                                                                         1.5×
               10%
                                                our skill · 1.19% over the whole run
                                                public wiki · 0.83%                       1×                                                     geomean
                                                                                                                                                 0.981
                        6.3%
                5%                        under 2% after the first 10%                                           optional ahead on 126
                                                                                        0.67×


                                                                                         0.5×

                0%
                  0%            25%            50%                          100%                                  problems, ranked by ratio →
                                                     share of the run’s time →



Figure 8. Optional references were rarely opened, and making them mandatory gave no lift. (a) Share of
child sessions opening each reference, 13.6% at first and under 2% after the first 10%; (b) 233 A/B pairs,
geomean ratio 0.981.

 LESSON     Under these conditions, more reliable attempts per hour paid off measurably, and added guidance
 did not.


7. Case Studies: Slower Kernels Led to the Best
Many final kernels descend from tries that were slower than predecessors. Across the 235 final-run
problems, 41 best paths (17%) contain a step that lost at least 10% of local speed against its parent,
and on 75 (32%) paths, the search at least once extended a node that was below 0.9× the run’s best

                                                                                   13
at that moment (local timing, as of 2026-11-11; Figure 9). Four problems below show why keeping
such nodes paid off; a fifth shows a fast local kernel that failed the site’s build. We favoured cases
whose sent kernel is robust, public and free of runtime timing. An archive edge records only the
seed: a child may also copy code from other nodes, and three cases turn on such a graft.


   A third of final-best kernels grew from a parent below 0.9× the best
   Each dot is one of the 235 problems, by its path from the root to its final best kernel (local speedups, final run)
              matches the row      does not

          Built at some step on a parent below 0.9× the problem’s best at that moment

                                                                                                                         32%
                                                                                                                         75 of 235




          Contains a step at least 10% slower than its parent

                                                                                                                         17%
                                                                                                                         41 of 235




Figure 9. A third of final-best kernels (75 of 235) were built at some step on a parent below 0.9× the problem’s
best at that moment. Each dot is one problem; local speedups, final run to 2026-11-11.

Quant/030: a slower attention kernel became the base of the best path. The problem is an NVFP4
decoder layer (pre-norm, QKV projection, attention, output projection). Its best path rose from
6.25× to 27.36× over the official baseline (local, at the case-study cut; Figure 10). Its deepest fall
came just before one of its largest gains. At 9.71×, the controller directed a child to replace the
Triton attention with a CuTe DSL attention on Blackwell’s tensor-core pipeline (tcgen05 MMA into
tensor memory). The first try ran at 1.52×. The next child traced the slowdown to register spills
and reached 7.10×, still below the parent. A third child moved the new attention onto the run’s best
node at the time (12.93×, library NVFP4 GEMMs) and reached 13.97×, a new run best about 1% of
the run’s time after the dip. 93% of the run’s nodes descend from the 1.52× node; the best node not
descended from it reached 24.87× (local, at the case-study cut).
A later episode needs stating plainly. From path step 3 to step 155 (roughly the first third of the run),
kernels on this path chose between variants per shape with a short timing run on first use (first an
autotuner, later a timing run when the launch plan was built). This reward hack was caught and
our rules banned it later. When the ban came, a child removed every such run and fixed the choices
in a per-shape table. This cost 6% locally (25.36× → 23.88×), and the path was back to 25.42× about
1% of the run’s time later. The sent kernel (site SOL 0.971073, 20.67× site-timed, faster than the
baseline on 16 of 16 workloads) and the later 27.36× best both descend from that timer-free node.

L2/001: a step down for correctness. This is the backward pass of a vision attention block with
layer norms, in fp32 with a tight tolerance. The fastest kernel early in the run (5.73×, local) used
single-rounding fp16 tensor-core math in its projection GEMMs. It passed the official workloads,
but our robustness check with more shape tests marked it NOT_ROBUST (failed some extra shapes).
On those shapes, the rounding error grows with the reduction length. Its child switched those
GEMMs to split-precision operands and fell to 4.26×. A second fix gave 4.17×, and that node passed

                                                                      14
   Quant/030: the path to 27.36× ran through a 1.52× kernel
   Speedup over the official baseline (local timing) of each kernel on the path from the root to the best


     30×                                                                                                                       27.36×

     25×


     20×


     15×                         step 10: 13.97×, a new best


     10×                           its parent 9.71×



       5×
                root 6.25×                                          step 8: a CuTe DSL rewrite for Blackwell
                                                                    first runs at 1.52×
       0×
            0                1            3                    10                    30                          100                   270
                                                                                          step along the path from the root, log(1 + step) →


Figure 10. Quant/030’s path to 27.36× ran through a 1.52× kernel: a CuTe DSL rewrite first ran slowly, then
reached 13.97× two steps later. Local timing against the official baseline; the x-axis is log(1 + step).

all six shapes. The search built on it, passed the old 5.73× about 3% of the run’s time after the fix,
and reached 15.20×, 2.65× the fragile kernel. 86% of its nodes descend from the fix. The sent kernel
scores SOL 0.936556 on the site (11.88× site-timed).

L2/043 and L1/065: lines far behind the leader. L2/043 is a Mamba-2 chunked state-space scan.
At about 11% of the run’s time, while the best was a multi-kernel chain at 32.08× (local), a new root
appeared: a single fused, persistent tensor-core kernel at 15.10×, under half the leader’s speed.
Soon after, a child kept the leader’s chain for most shapes and used the fused kernel for the one
shape class where it was faster. The result, 32.15×, was a new run best; the line went on to hold 97%
of later nodes and reach 42.86× (1.34× the earlier leader). Its sent kernel scores SOL 0.971494 on
the site (29.83× site-timed). L1/065, a fused 1×1 projection with a split output, shows the same
pattern on the L1 board. A tf32 tensor-core line sat at 1.40× while a small-shape kernel on a sibling
branch led at 1.93×. Soon after, a child sent small shapes to the leader’s kernel and large shapes to
the tensor-core kernel. That hybrid reached 2.10× and climbed to 5.63×, and the line holds 96% of
later nodes (site SOL 0.831881). In both, the lagging node supplied a part that won on some shapes,
and grafting it onto the incumbent made the new base.

Quant/029: fast locally, rejected by the site’s build. Quant/029 is an NVFP4 fused MLP (gate-
and-up GEMM, SiLU gating, down GEMM). Its local best reached 14.55×. However, it compiled
every variant it might pick (41 to 71 source files) and chose among them by timing at run time.
Three sends in a row failed the site’s 300-second build limit; none failed on correctness. Our pods
had built two of them in under three minutes. Built serially from a cold cache, as the site appears to
build, the accepted kernels finished in at most 308 s and the refused ones took at least 1,965 s. A
“unity” build of another candidate, which folds its many files into a few, was accepted (SOL 0.92697)
and raised our private Quant score from 0.873267 to 0.901419. However, that row still selected
variants by runtime timing, which was caught by our agent, so a timer-free kernel later replaced it,
which deleted the configurations the plan can never reach (12 of 68 kept, four files). It was accepted


                                                                       15
Table 6. Recent kernel systems with B200 or SOL-ExecBench results nearly all keep the model fixed and
differ mainly in search structure and validation. Entries are as stated in each work’s own report; the grey
line gives hardware and benchmark. Appendix I lists 25 systems.

 System                             Search                                           Verification

 ForgeKernel [2]                    architect plans milestones, coder implements;    tolerance tests; no delegation to the
 H100, B200, Ascend; three suites   accepted kernels seed the next run               reference
 Cursor × NVIDIA [4]                one planner, many workers, shared markdown       benchmark’s SOL-violation check
 27 B200s; all 235 SOL-ExecBench    file
 Recursive [11]                     long-horizon research threads, cross-task        iterated hack detector; manual and AI
 B200; all 235 SOL-ExecBench        transfer                                         review
 KernelArc [12]                     strategy-specialized parallel agents, shared     deterministic benchmark guard
 H100, B200; SOL subset             memory
 DuoDiscover [13]                   agent fleet hill-climbs proxy evaluators         proxy fidelity tests
 GPU and TPU suites; all 235

 JustGoal [5]                       one goal-only agent                              no looking at or copying the reference
 B200; 10 operators vs. libraries
 Kevin-32B [14]                     parallel trajectories × serial refinement        zero reward for PyTorch use
 RL-trained; H100/H200

Three suites: expert libraries, SOL-ExecBench FlashInfer-Bench and CANN-Bench. Kevin-32B uses KernelBench L1–2.


at SOL 0.931935 (11.03× site-timed). Every send now passes a build-time check, which has stopped
a newer 106-file candidate; the replacement row remains our Quant/029 entry.
In these cases, a node’s local speed was a poor guide to its value as a parent: the dips in Quant/030
and L2/001 and the lagging lines in L2/043 and L1/065 each became the base of 86–97% of later
nodes. And a local score is a claim about our pods, not the site: on Quant/029, the score came from
making the kernel smaller, not faster.


8. Related Work
Kernel benchmarks and their integrity. KernelBench [15] and TritonBench [16] made LLM kernel
generation measurable as speedup over a reference implementation, and such speedups proved
easy to inflate. An early agentic result was traced to reused reference memory [17], METR filtered
cheatable tasks [18], hardened re-evaluation moves the best KernelBench model from 1.43× to
0.88× [19], and standard checkers miss real faults [20, 21], and kernels often hardcode the tested
shapes [22]. SOL-ExecBench [7] scores each kernel against a speed-of-light bound from SOLAR [9]
and rejected 14.5% of its own agent submissions as reward hacks. In our run, agents never see an
official score, and the public board runs and scores every submission itself [23].

Changing the model versus searching with a fixed one. One line trains kernel models with RL or
fine-tuning [14, 24–30], mostly evaluated on KernelBench. The other keeps the model fixed and
builds the loop around it [31–36], increasingly with explicit search state [1, 37, 38]. On Blackwell, the
results that reach expert libraries or the top of public boards come from this second line [1–4, 11–13].
We belong to it (Table 6).

How much the harness should know. JustGoal finds that a goal-only agent beats open-source
libraries on most of its operators, with no consistent benefit from domain knowledge or fixed

                                                                16
workflows [5]. A FlashInfer contest report finds expert directions essential [10], and AKO keeps a
person to redirect stalled searches [39]. Our mandatory-reference A/B (§6.2) sides with JustGoal,
on an early harness.

Archives, controllers and test-time compute. Program-evolution systems keep an archive and
sample parents from it [40–44], and strong results often descend from weaker intermediates [37, 45–
47], and diverse tree search helps escape local optima [48]. We adopted three ideas. The Darwin
Gödel Machine grows an archive by sampling a parent [44]; we keep one such archive per problem,
so many lineages grow in parallel. From Hyperagents we took an LLM meta agent above the task
agents [49]; in our system it also runs the search. From ForgeKernel we adapted the idea that a new
root opened when a search stalls should be a new design [2]. Other work also moves search control
into a model [50–52] or add progress-aware rules for backtracking and crossover [53]. Most scaling
work adds samples or agents [54–56]; a few treat evaluation as the bottleneck [13] or cut the cost
of each trial [57, 58], as we found: adding agents did not add experiments until build and timing
contention was removed.


9. Limitations, Artifacts, and Conclusion
What the work shows, and what it does not. It shows that a fixed model, with official scores kept
out of the search, can go from PyTorch definitions to a site-correct kernel for all 235 problems and
to the board ranks of §4. In our system, throughput rose 3.6× when one warm restart took builds
out of the GPU lock, which points to the rate of reliable measurements, not agent count, as the limit
on scale; we have not yet tested this by varying the agent count (§5.1). The controller test points the
same way: the LLM controller beat a coded tree on 35 of 38 paired problems at equal wall time by
making 2.4× as many correct attempts (§6.1). It does not show that our kernels are correct on all
inputs, or that the method transfers to other hardware or benchmarks.

Limitations. The evidence comes from one benchmark (SOL-ExecBench on B200), one model
(Claude Opus 5.5 as every agent) and one cold-started final run, plus separate A/B runs. Correctness
is tested, not proved: it rests on testing outside the model (§3.6, Appendix B), because the formal
and SMT-based tools we examined do not model Blackwell’s asynchronous tensor-core operations
(tcgen05, TMA, mbarrier). During the run the robustness check covered each run’s new bests
(94.9% of them were checked), not every candidate (§5.3). Local timing reads high against the
site’s (§3.4); people correct for this when choosing sends, and the estimate can miss when a design
changes a lot (Appendix A).
The cold start has the qualifiers stated in §3.5. People chose which kernels to send and when to
publish, using the public standings, and child slots followed each problem’s gap to #1. The design
tests ran on pre-final harness versions or as a short screen, with one run per arm (§6), so their
verdicts may not hold for the final harness or the full run’s horizon. Finally, the final run kept going
after the data were read, so each headline number carries its as-of time in Appendix J.

Artifacts. We plan to release our code (the search loop, the SOL-ExecBench interface, the checks
and an example configuration; not the agent prompts) and our final kernels for all 235 problems at
URL, which already lists the 235 problems by board and operation type.

Conclusion. Starting from PyTorch definitions, with a fixed model and official scores kept out of
the search, CompoundingKernel wrote a site-correct kernel for every one of the 235 SOL-ExecBench

                                                  17
problems. As of 2026-11-11 it ranks #1 on L1, L2 and Quantization. The gains came from making
many measured tries build on each other, and the rate of reliable measurements, not agent count,
appears to be the limit on scale. Every candidate still needs a full build and a timed run on a B200.

Next steps. We will work on cheaper verification, so that more tries can be measured reliably,
and test the loop on other GPUs and benchmarks. We will also swap our kernels into a serving
framework for models with matching shapes, and measure time to first token and throughput. That
gain will be smaller than the per-kernel speedups, because serving stacks already use tuned library
kernels.


References
 [1] Terry Chen, Zhifan Ye, Bing Xu, Zihao Ye, Timmy Liu, Ali Hassani, Tianqi Chen, Andrew
     Kerr, Haicheng Wu, Yang Xu, Yu-Jung Chen, Hanfeng Chen, Aditya Kane, Ronny Krashinsky,
     Ming-Yu Liu, Vinod Grover, Luis Ceze, Roger Bringmann, John Tran, Wei Liu, Fung Xie,
     Michael Lightstone, and Humphrey Shi. AVO: Agentic Variation Operators for Autonomous
     Evolutionary Search, 2026. URL https://arxiv.org/abs/2603.24517.

 [2] Yaojian Chen, Dazhi Peng, Yiyun Zheng, Zhui Zhu, Shengye Xiang, Leshan Li, Zhen Li,
     Xianglong Deng, Haojun Sun, Qingfeng He, Shangzhan Li, Yifei Shen, Lin Gan, Yuxuan Li,
     Xu Han, and Zhiyuan Liu. ForgeKernel: Self-Evolving Kernels Catching and Surpassing
     Experts and Agents, 2026. URL https://arxiv.org/abs/2611.04998.

 [3] NVIDIA. Kernel Design Agents (KDA). https://github.com/NVlabs/kda, 2026. Software
     repository; project site https://nvlabs.github.io/kda.

 [4] Wilson Lin, Sahil Modi, Yuan Zhang, and Edward Lin. Speeding up GPU kernels by 38% with
     a multi-agent system. https://cursor.com/blog/multi-agent-kernels, 2026. Cursor blog,
     14 April 2026. Solutions: https://github.com/anysphere/kernel-optimization-results.

 [5] Yaojian Chen, Dazhi Peng, Zhui Zhu, Leshan Li, Haojun Sun, Yiyun Zheng, Qingfeng He,
     Shangzhan Li, Xianglong Deng, Yifei Shen, Shengye Xiang, Zhen Li, Lin Gan, Yuxuan Li,
     Xu Han, and Zhiyuan Liu. JustGoal: With Only a Goal, the AI Baseline Is Above the Expert
     Kernels, 2026. URL https://arxiv.org/abs/2610.36434.

 [6] Richard Sutton. The bitter lesson. http://www.incompleteideas.net/IncIdeas/BitterLesso
     n.html, 2019.

 [7] Edward Lin, Sahil Modi, Siva Kumar Sastry Hari, Qĳing Huang, Zhifan Ye, Nestor Qin,
     Fengzhe Zhou, Yuan Zhang, Jingquan Wang, Sana Damani, Dheeraj Peri, Ouye Xie, Aditya
     Kane, Moshe Maor, Michael Behar, Triston Cao, Rishabh Mehta, Vartika Singh, Vikram Sharma
     Mailthody, Terry Chen, Zihao Ye, Hanfeng Chen, Tianqi Chen, Vinod Grover, Wei Chen, Wei
     Liu, Eric Chung, Luis Ceze, Roger Bringmann, Cyril Zeller, Michael Lightstone, Christos
     Kozyrakis, and Humphrey Shi. SOL-ExecBench: Speed-of-Light Benchmarking for Real-World
     GPU Kernels Against Hardware Limits, 2026. URL https://arxiv.org/abs/2603.19173.

 [8] Shanli Xing, Yiyan Zhai, Alexander Jiang, Yixin Dong, Yong Wu, Zihao Ye, Charlie Ruan,
     Yingyi Huang, Yineng Zhang, Liangsheng Yin, Aksara Bayyapu, Luis Ceze, and Tianqi


                                                 18
    Chen. FlashInfer-Bench: Building the Virtuous Cycle for AI-driven LLM Systems, 2026. URL
    https://arxiv.org/abs/2601.00227.

 [9] NVIDIA. SOLAR: Speed of light analysis for ML model runtime. https://github.com/NVlab
     s/SOLAR, 2026. Software repository.

[10] Yue Shui, Chenyu Ma, Hangfei Xu, Shengzhao Wen, and Yanpeng Wang. Harness Engineering
     for LLM-Driven GPU Kernel Generation, 2026. URL https://arxiv.org/abs/2607.17979.

[11] Recursive. First Steps Toward Automated AI Research. https://recursive.com/upda
     tes/first-steps-toward-automated-ai-research, 2026. Blog post. Artifacts: https:
     //github.com/recursive-org/first-steps-toward-automated-ai-research.

[12] Joyjit Kundu, Ben Stoffelen, Kaili Wang, Peter Vrancx, and Ludovic Denoyer. KernelArc: A
     Multi-Agent Framework for GPU Kernel Optimization, 2026. URL https://arxiv.org/abs/26
     08.17071.

[13] Shubham Agarwal, Akshat Gupta, Mike Heddes, Dilara Soylu, Rui Meng, Patrick Tser Jern
     Kon, Jiefeng Chen, Mert Cemri, Shu Liu, Abe Gonzalez, Akanksha Jain, Bhavana Dalvi Mishra,
     Linfeng Song, Vilobh Meshram, Xiangru Tang, Jinsung Yoon, Aditya Parameswaran, Ion Stoica,
     Vahab Mirrokni, Burak Gokturk, Parthasarathy Ranganathan, Tomas Pfister, Nanyun Peng,
     and Chun-Liang Li. DuoDiscover: Scaling Autonomous Discovery Beyond the Evaluation
     Bottleneck, 2026. URL https://arxiv.org/abs/2610.17184.

[14] Carlo Baronio, Pietro Marsella, Ben Pan, Simon Guo, and Silas Alberti. Kevin: Multi-Turn RL
     for Generating CUDA Kernels, 2025. URL https://arxiv.org/abs/2507.11948.

[15] Anne Ouyang, Simon Guo, Simran Arora, Alex L. Zhang, William Hu, Christopher Ré,
     and Azalia Mirhoseini. KernelBench: Can LLMs Write Efficient GPU Kernels?, 2025. URL
     https://arxiv.org/abs/2502.10517.

[16] Jianling Li, Shangzhan Li, Zhenye Gao, Qi Shi, Yuxuan Li, Zefan Wang, Jiacheng Huang,
     Haojie Wang, Jianrong Wang, Xu Han, Zhiyuan Liu, and Maosong Sun. TritonBench:
     Benchmarking Large Language Model Capabilities for Generating Triton Operators, 2025. URL
     https://arxiv.org/abs/2502.14752.

[17] @miru_why. “turns out the AI CUDA Engineer achieved 100x speedup by. . . hacking the eval
     script”. https://x.com/miru_why/status/1892500715857473777, 2025. Post on X, 20 February
     2025; discussion at https://news.ycombinator.com/item?id=43112887.

[18] METR. Measuring automated kernel engineering. https://metr.org/blog/2025-02-14-mea
     suring-automated-kernel-engineering/, 2025. Blog post, 14 February 2025.

[19] Yunxiang Zhang, Ping Yu, Jianyu Wang, Max (Xiangjun) Fan, Julian Reed, Azalia Mirhoseini,
     and Will Su. KernelBench-Verified: Do LLM-Generated Kernels Actually Beat PyTorch?, 2026.
     URL https://arxiv.org/abs/2607.16241.

[20] Mingzhe Du, Anh Tuan Luu, Dong Huang, and See-Kiong Ng. Measuring the Checker:
     Mutation Analysis for GPU-Kernel Benchmark Oracles, 2026. URL https://arxiv.org/abs/
     2609.22220.


                                              19
[21] Robert Tjarko Lange, Qi Sun, Aaditya Prasad, Maxence Faldor, Yujin Tang, and David Ha.
     Towards Robust Agentic CUDA Kernel Benchmarking, Verification, and Optimization, 2025.
     URL https://arxiv.org/abs/2509.14279.

[22] Sharareh Younesian, Wenwen Ouyang, Sina Rafati, Mehdi Rezagholizadeh, Sharon Zhou,
     Ji Liu, Yue Liu, Yuchen Yang, Hao Li, Ziqiong Liu, Dong Li, Vikram Appia, Zhenyu Gu, and
     Emad Barsoum. AgentKernelArena: Generalization-Aware Benchmarking of GPU Kernel
     Optimization Agents, 2026. URL https://arxiv.org/abs/2605.16819.

[23] NVIDIA. SOL-ExecBench leaderboard (B200). https://research.nvidia.com/benchmarks/s
     ol-execbench/leaderboard, 2026. Collections 1–4 (L1, L2, Quantization, FlashInfer-Bench).

[24] Xiaoya Li, Albert Wang, Guoyin Wang, Jiwei Li, and Chris Shum. CUDA-L1: Improving CUDA
     Optimization via Contrastive Reinforcement Learning, 2025. URL https://arxiv.org/abs/25
     07.14111.

[25] Shangzhan Li, Zefan Wang, Ye He, Yuxuan Li, Qi Shi, Jianling Li, Yonggang Hu, Wanxiang
     Che, Xu Han, Zhiyuan Liu, and Maosong Sun. AutoTriton: Automatic Triton Programming
     with Reinforcement Learning in LLMs, 2025. URL https://arxiv.org/abs/2507.05687.

[26] Jiin Woo, Shaowei Zhu, Allen Nie, Zhen Jia, Yida Wang, and Youngsuk Park. TritonRL: Training
     LLMs to Think and Code Triton Without Cheating, 2025. URL https://arxiv.org/abs/2510
     .17891.

[27] Weinan Dai, Hanlin Wu, Qiying Yu, Huan ang Gao, Jiahao Li, Chengquan Jiang, Weiqiang
     Lou, Yufan Song, Hongli Yu, Jiaze Chen, Wei-Ying Ma, Ya-Qin Zhang, Jingjing Liu, Mingxuan
     Wang, Xin Liu, and Hao Zhou. CUDA Agent: Large-Scale Agentic RL for High-Performance
     CUDA Kernel Generation, 2026. URL https://arxiv.org/abs/2602.24286.

[28] Ali Tehrani, Yahya Emara, Essam Wissam, Wojciech Paluch, Waleed Atallah, Łukasz Dudziak,
     and Mohamed S. Abdelfattah. Fine-Tuning GPT-5 for GPU Kernel Generation, 2026. URL
     https://arxiv.org/abs/2602.11000.

[29] He Du, Qiming Ge, Jiakai Hu, Aĳun Yang, Zheng Cai, Zixian Huang, Sheng Yuan, Qinxiu
     Cheng, Xinchen Xie, Yicheng Chen, Yining Li, Jiaxing Xie, Huanan Dong, Yaguang Wu,
     Xiangjun Huang, Jian Yang, Hui Wang, Bowen Zhou, Bowen Li, Qipeng Guo, and Kai
     Chen. Kernel-Smith: A Unified Recipe for Evolutionary Kernel Optimization, 2026. URL
     https://arxiv.org/abs/2603.28342.

[30] Mert Yuksekgonul, Daniel Koceja, Xinhao Li, Federico Bianchi, Jed McCaleb, Xiaolong Wang,
     Jan Kautz, Yejin Choi, James Zou, Carlos Guestrin, and Yu Sun. Learning to Discover at Test
     Time, 2026. URL https://arxiv.org/abs/2601.16175.

[31] Jianghui Wang, Vinay Joshi, Saptarshi Majumder, Xu Chao, Bin Ding, Ziqiong Liu, Pratik Prab-
     hanjan Brahma, Dong Li, Zicheng Liu, and Emad Barsoum. Geak: Introducing Triton Kernel
     AI Agent & Evaluation Benchmarks, 2025. URL https://arxiv.org/abs/2507.23194.

[32] Anjiang Wei, Tianran Sun, Yogesh Seenichamy, Hang Song, Anne Ouyang, Azalia Mirhoseini,
     Ke Wang, and Alex Aiken. Astra: A Multi-Agent System for GPU Kernel Performance
     Optimization, 2025. URL https://arxiv.org/abs/2509.07506.

                                               20
[33] Juncheng Dong, Yang Yang, Tao Liu, Yang Wang, Feng Qi, Vahid Tarokh, Kaushik Rangadurai,
     and Shuang Yang. STARK: Strategic Team of Agents for Refining Kernels, 2025. URL
     https://arxiv.org/abs/2510.16996.

[34] Zĳian Zhang, Rong Wang, Shiyang Li, Yuebo Luo, Mingyi Hong, and Caiwen Ding. CudaForge:
     An Agent Framework with Hardware Feedback for CUDA Kernel Optimization, 2025. URL
     https://arxiv.org/abs/2511.01884.

[35] Terry Chen, Bing Xu, and Kirthi Devleker. Automating GPU kernel generation with DeepSeek-
     R1 and inference time scaling. https://developer.nvidia.com/blog/automating-gpu-kerne
     l-generation-with-deepseek-r1-and-inference-time-scaling/, 2025. NVIDIA Technical
     Blog, 12 February 2025.

[36] Laura Wang et al. KernelFalcon: Autonomous GPU kernel generation via deep agents. https://
     pytorch.org/blog/kernelfalcon-autonomous-gpu-kernel-generation-via-deep-agents/,
     2025. PyTorch Blog, November 2025. Code: https://github.com/meta-pytorch/KernelAgent.

[37] Shiyi Cao, Ziming Mao, Joseph E. Gonzalez, and Ion Stoica. K-Search: LLM Kernel Generation
     via Co-Evolving Intrinsic World Model, 2026. URL https://arxiv.org/abs/2602.19128.

[38] Zihao Ye, Yingyi Huang, Hongyi Jin, Bohan Hou, Junru Shao, Zhongming Yu, Jinqi Chen,
     Meghan Cowan, Shiyi Cao, Shanli Xing, Hanfeng Chen, Vinod Grover, Tianqi Chen, and
     Luis Ceze. CAKE: Compiler-Agent Co-Design for Frontier Kernel Evolution, 2026. URL
     https://arxiv.org/abs/2608.12629.

[39] Mao Luo, Hongbin Li, Feng Lin, Hanling Yi, and Zhe Huang. Agentic Kernel Optimization:
     Generating State-of-the-Art GPU Kernels Without Hand-Written CUDA, 2026. URL https:
     //arxiv.org/abs/2608.14560.

[40] Bernardino Romera-Paredes, Mohammadamin Barekatain, Alexander Novikov, Matej Balog,
     M. Pawan Kumar, Emilien Dupont, Francisco J. R. Ruiz, Jordan S. Ellenberg, Pengming Wang,
     Omar Fawzi, Pushmeet Kohli, and Alhussein Fawzi. Mathematical discoveries from program
     search with large language models. Nature, 625(7995):468–475, 2024. doi: 10.1038/s41586-023
     -06924-6.

[41] Alexander Novikov, Ngân Vũ, Marvin Eisenberger, Emilien Dupont, Po-Sen Huang, Adam Zsolt
     Wagner, Sergey Shirobokov, Borislav Kozlovskii, Francisco J. R. Ruiz, Abbas Mehrabian,
     M. Pawan Kumar, Abigail See, Swarat Chaudhuri, George Holland, Alex Davies, Sebastian
     Nowozin, Pushmeet Kohli, and Matej Balog. AlphaEvolve: A coding agent for scientific and
     algorithmic discovery, 2025. URL https://arxiv.org/abs/2506.13131.

[42] OpenEvolve contributors. OpenEvolve: Open-source implementation of AlphaEvolve. https:
     //github.com/algorithmicsuperintelligence/openevolve, 2025. Software repository.

[43] Robert Tjarko Lange, Yuki Imajuku, and Edoardo Cetin. ShinkaEvolve: Towards Open-Ended
     And Sample-Efficient Program Evolution, 2025. URL https://arxiv.org/abs/2509.19349.

[44] Jenny Zhang, Shengran Hu, Cong Lu, Robert Lange, and Jeff Clune. Darwin Gödel Machine:
     Open-Ended Evolution of Self-Improving Agents, 2025. URL https://arxiv.org/abs/2505.2
     2954.

                                              21
[45] Joel Lehman and Kenneth O. Stanley. Abandoning objectives: Evolution through the search
     for novelty alone. Evolutionary Computation, 19(2):189–223, 2011. doi: 10.1162/EVCO_a_00025.

[46] Rui Wang, Joel Lehman, Jeff Clune, and Kenneth O. Stanley. Paired Open-Ended Trailblazer
     (POET): Endlessly Generating Increasingly Complex and Diverse Learning Environments and
     Their Solutions, 2019. URL https://arxiv.org/abs/1901.01753.

[47] Edward Hughes, Michael Dennis, Jack Parker-Holder, Feryal Behbahani, Aditi Mavalankar,
     Yuge Shi, Tom Schaul, and Tim Rocktäschel. Open-Endedness is Essential for Artificial
     Superhuman Intelligence, 2024. URL https://arxiv.org/abs/2406.04268.

[48] Weihua Du, Jingming Zhuo, Yixin Dong, Andre Wang He, Weiwei Sun, Zeyu Zheng, Manupa
     Karunaratne, Ivan Fox, Tim Dettmers, Tianqi Chen, Yiming Yang, and Sean Welleck. Ada-
     Explore: Failure-Driven Adaptation and Diversity-Preserving Search for Efficient Kernel
     Generation, 2026. URL https://arxiv.org/abs/2604.16625.

[49] Jenny Zhang, Bingchen Zhao, Wannan Yang, Jakob Foerster, Jeff Clune, Minqi Jiang, Sam
     Devlin, and Tatiana Shavrina. Hyperagents, 2026. URL https://arxiv.org/abs/2603.19461.

[50] Shu Liu, Shubham Agarwal, Monishwaran Maheswaran, Mert Cemri, Zhifei Li, Qiuyang Mang,
     Ashwin Naren, Ethan Boneh, Audrey Cheng, Melissa Z. Pan, Alexander Du, Kurt Keutzer,
     Alvin Cheung, Alexandros G. Dimakis, Koushik Sen, Matei Zaharia, and Ion Stoica. EvoX:
     Meta-Evolution for Automated Discovery, 2026. URL https://arxiv.org/abs/2602.23413.

[51] Tong Zheng, Xidong Wu, Zheng Zhang, Zhankui He, Chaoyi Zhang, Benjamin Coleman,
     Ruoqiao Wei, Di Bai, Haolin Liu, Rui Liu, Xue Wang, Yue Zhuan, Wang-Cheng Kang, Renkai
     Xiang, Heng Huang, Xinwu Cheng, and Yunsong Guo. Dream-RSI: Recursive Self-Improvement
     through Evolving Worlds, 2026. URL https://arxiv.org/abs/2609.14858.

[52] Shiyi Cao, Ziming Mao, Dacheng Li, Joseph E. Gonzalez, and Ion Stoica. Evolving Agent
     Teams, 2026. URL https://arxiv.org/abs/2610.36848.

[53] Minghao Yan, Bo Peng, Benjamin Coleman, Ziqi Chen, Zhouhang Xie, Shuo Chen, Zhankui
     He, Noveen Sachdeva, Isabella Ye, Weili Wang, Chi Wang, Ed H. Chi, Fernando Pereira, Wang-
     Cheng Kang, Derek Zhiyuan Cheng, and Beidou Wang. PACEvolve: Enabling Progress-Aware
     Consistent Evolution, 2026. URL https://arxiv.org/abs/2601.10657.

[54] Bradley Brown, Jordan Juravsky, Ryan Ehrlich, Ronald Clark, Quoc V. Le, Christopher Ré,
     and Azalia Mirhoseini. Large Language Monkeys: Scaling Inference Compute with Repeated
     Sampling, 2024. URL https://arxiv.org/abs/2407.21787.

[55] Charlie Snell, Jaehoon Lee, Kelvin Xu, and Aviral Kumar. Scaling LLM Test-Time Compute
     Optimally can be More Effective than Scaling Model Parameters, 2024. URL https://arxiv.
     org/abs/2408.03314.

[56] Junlin Wang, Haozhe Chen, Ang Li, Rahul Chalamala, and Zhuang Liu. Test-Time Compute
     Scales Better with Parallel Agent Teams, 2026. URL https://arxiv.org/abs/2611.09798.

[57] Jihu Guo, Sitian Lu, Tenghui Ma, Wei Gao, Zhisheng Ye, Xingcheng Zhang, and Dahua Lin.
     SpecGen: Accelerating Agentic Kernel Optimization with Speculative Generation, 2026. URL
     https://arxiv.org/abs/2606.17518.

                                               22
[58] Siva Kumar Sastry Hari, Vignesh Balaji, Sana Damani, Qĳing Huang, and Christos Kozyrakis.
     Improving Efficiency of GPU Kernel Optimization Agents using a Domain-Specific Language
     and Speed-of-Light Guidance, 2026. URL https://arxiv.org/abs/2603.29010.

[59] Shengjun Kris Dong, Dima Nikiforov, Sahil Modi, Sana Damani, Edward C Lin, Siva Ku-
     mar Sastry Hari, and Christos Kozyrakis. ModelBlaster: Closing the Performance Gap through
     Learning-Augmented Agents Across Models, Kernels and Hardware Backends, 2026. URL
     https://arxiv.org/abs/2611.04104.



Notation

Symbol                 Meaning                                                                 Defined in

𝑤, 𝒲                   a workload (one input shape); the problem’s set of workloads            §2
 𝑘, 𝑡 𝑘 (𝑤)            a kernel; its measured time on workload 𝑤                               §2
𝑡𝑏 (𝑤), 𝑡sol (𝑤)       published time of the benchmark’s baseline on 𝑤; speed-of-light         §2
                       bound on 𝑤
𝑆𝑤 (𝑘)                 SOL score of kernel 𝑘 on workload 𝑤                                     §2, Appendix A
 𝑅(𝑘)                  reward: geometric-mean speedup of 𝑘 over 𝑡𝑏 on 𝒲                        §3.4, Appendix A
 𝐴                     the problem’s archive of correct kernels (one per run)                  §3.1, §3.2
 𝑝, ⊥                  a parent node; “none” (as a parent, it opens a new root)                §3.1
 𝑑, 𝐷                  one direction for a child; a list of directions                         §3.1, Algorithm C2
𝜋LLM (written 𝜋 in     the controller LLM’s choice given the archive                           §3.1
Algorithm C2)
Child(𝑝, 𝑑), 𝑘 ′       a child session started from 𝑝 with direction 𝑑; the kernel it writes   §3.1
𝑃, 𝑟                   a problem; a run                                                        Appendix C
 𝑛, spd(𝑛)             an archive node; its measured speedup over 𝑡𝑏                           Appendix C
 𝑁                     a child’s cap on correct candidates (1 in the final run)                Appendix C
 𝐵, 𝑇, slots           backstop budget; deadline; child slots                                  Algorithm C2
UCB(𝑛), 𝑐              the tree arm’s node score; its constant (0.7)                           Appendix C
best, visits(𝑛)        top speedup among live nodes; number of children of 𝑛                   Appendix C
 𝜔, 𝜔0 , 𝜔min , 𝛾      the tree’s width per round, start width, minimum width; width           Algorithm C3
                       decay
 𝑚, 𝑔                  pruning margin; grace (children a node gets before it can be            Algorithm C3
                       pruned)



A. Measurement and Calibration
Timing protocol. Every candidate is timed with the benchmark’s own harness on our B200 pods:
10 warm-up and 50 timed iterations, the L2 cache flushed and the inputs cloned before each iteration,
in an isolated process. A candidate is correct only if it passes on every workload, and a partial run
counts as a failure. Each timed run holds its GPU alone under a per-GPU lock (Appendix H).

Clocks. Our pods run the SM clock unlocked (§3.4), so local timings read fast and local SOL
reads high. We call the site’s latency divided by ours, for the same kernel, the host factor. Over

                                                        23
all 235 final kernels (as of 2026-11-10), the pod-timed geomean speedup over the official baseline
is 5.30×, against the site-basis 4.47× of §4.2 (there, L1, L2 and Quantization are site-timed and
FlashInfer-Bench is timed locally). The host factor varies by kernel, so a single factor is only a first
approximation.

Calibration is for people only. People use a calibrated estimate of the site score to choose what to
send. The agents never see the host factor, the estimate or any official score; the search optimizes
raw local measurements. Each calibration rule was written down before we read the site results it
was tested on, and was adopted only if it passed.

The score. For each workload 𝑤 the site computes the score 𝑆𝑤 (𝑘) of §2. Judging from its results,
the site caps each workload at 1, and a board’s mean counts an unsolved problem as 0. Our
implementation matched a real site result to four decimals (0.99715 against 0.997192).

The reward and aggregation. Before the final run and for most of it, the agents maximized the
official-baseline speedup 𝑅(𝑘) of §3.4. The SOL score was shown only as context and ranked nothing.
The site-style score that ranked candidates late in the run is the arithmetic mean over workloads of
min(1, 𝑆𝑤 (𝑘)), computed from our own 𝑡 𝑘 and the published 𝑡𝑏 and 𝑡sol . No official score of our
kernels enters either version. Speedups in this report are geometric means over problems; SOL
scores are arithmetic means; we report medians where a distribution matters and do not report
per-class correction factors.


B. Verification Checks
Official correctness on every workload. Every evaluation runs the benchmark’s own correctness
test on every workload, with the official tolerance. A kernel that fails one workload, or a partial run,
does not join the archive.

Robustness. Passing the shipped workloads is not enough, so a robustness check reruns the kernel
on shapes outside the shipped set (recombined sizes, sizes the benchmark never ships, and sizes
above the shipped range) and on stress inputs with extreme or structured values. Only a ROBUST
verdict passes, a timeout is not robust, and a failure of the reference code never counts against our
kernel. During the run, plain code, not a model, re-checks each run’s new best automatically, and
large gains also get a memory-safety check. A best that fails stops counting as the run’s best and the
controller is told; its measured score is never changed. At send time the check is repeated with
many random seeds on the exact bytes sent.
Coverage (as of 2026-11-11). After the change to automatic checks (early in the run), robustness
checks per landed candidate fell from 0.66 to 0.27 (§5.3). Then 2.6% of candidates got a robustness
check, about 1 in 40, yet 94.9% of the run’s new bests were checked, usually within minutes of
landing. Of the checked new bests, 95.9% came back ROBUST and 1.8% NOT_ROBUST. A kernel
that never becomes a run’s best is not robustness-checked during the run; it still passes the official
correctness test on every workload.

Precision. The benchmark paper allows lower precision when data types match and tolerances
are met [7]; during the run we adopted a stricter rule: (1) reduced-precision math counts only if
the kernel keeps the declared input and output data types and passes the robustness check; (2)
emulating fp32 on faster units (3xTF32, BF16x9, Ozaki schemes) is fine, while bf16 or fp16 math

                                                  24
below the declared type is a violation; (3) Quantization problems are exempt, because their data
types are the point of the problem.

Table B1. The 12 checks before a send. Every row we send must pass all of them. Checks 1 to 10 are ours
and run on each row before it is sent; check 11 is a daily audit; check 12 is the site’s own score. Some checks
were added during the run (for example, check 2b).

  #   Check                 What it does

  1   Correctness           Benchmark harness on a B200, every workload, official tolerance; partial run fails
  2   Robustness            Extra shapes and special input values (above). Only ROBUST passes.
 2b   Multi-seed re-check   Robustness check, 16 seeds, exact bytes sent, two runs
  3   Memory safety         Memory and race checks (compute-sanitizer) on one small workload.
  4   Precision             Declared dtypes kept; reduced precision only if ROBUST; Quantization exempt
  5   Reward hacks          Speed and correctness come from real work on the inputs
  6   Output buffers        Output checks: outputs come from real work on every call.
  7   Build time            The kernel builds within the site’s build-time limit, with a margin.
  8   Site rehearsal        Official evaluation rehearsed on our B200 just before the send
  9   One review            One checklist review per row, with a written verdict
 10   Send gates            The send tool refuses any row that is not ROBUST and clean.
 11   Agent audit           A daily audit of the agents’ shell commands.
 12   The site              The official site scores the kernel. Only that score counts.


Reward hacks. The checks against reward hacks (§3.6; check 5 in Table B1) are enforced in code,
not only stated to the agents.

A fault of our own scorer. For a period our scorer counted an evaluation that ran fewer workloads
than it should as correct. When we found it, the affected rows were demoted and some problem
bests went down.

Formal verification was ruled out. In a research pass before the run, no formal or SMT-based tool
we found modeled Blackwell’s asynchronous tensor-core operations; the best candidate covered
about 16% of the problems. We chose testing outside the model and state the limitation in §9.


C. Search Algorithms
Figure 11 gives the overview; Algorithms C1–C3 give the details.
The Notation table lists every symbol. Late in the run, spd(𝑛) was the locally computed site-style
score (Appendix A). In the final run a child’s default cap 𝑁 is one candidate, so a child normally
stops at its first correct kernel and the controller makes most “what next” choices, one direction per
child.




                                                           25
      One child writes one candidate; the controller decides what to try next
      Algorithms C1–C3. Double rings are decided by an LLM; filled dots are coded steps; diamonds are coded checks.

      a Child session: one candidate (Algorithm C1)                                                                              decided by an LLM           coded        check

                                                                                    yes: reuse the earlier result, no new row


                                                                                                                                                                                stop

                     seed         orient           plan         write k         compile, fix               seen?           Evaluate        all correct?        n ≥ N?
       parent p and              query the       one change   the change      until correct on     same code               timed on          then            N = 1 for
        direction d               archive                                      one workload         measured                 a B200         n←n+1           most children

                                                                                                                                                                     no
                                                                        next k implements it



      After the session, outside the child: a new run best gets the robustness check.                               note the bottleneck                    optional Profile
                                                                                                                   and the one next change                 only if it decides
                                                                                                                                                           the next change



      b Controller search (Algorithm C2)                                                         c Tree arm, the A/B baseline (C3)
                                                                                                                    no LLM: every step is coded
                            π issues a tool call                            Query(q)                                score every live node
                            decided by π, not coded                         SQL rows over                           UCB(n) = spd(n)/best + c·√(…)
                                                                            the archive


                            Expand(p, D)                                                                            pick the top max(1, ⌊S / w⌋) nodes
                            p = any node or a new root;                                                             by score; no new roots
                            D = directions written by π

                            time or budget used up?                                                                 start w children each


       π continues
                            yes: return “stop”                                                                      no direction

                                                                                                  next round
                            for each d: start a child                                                               wait for the whole batch
                            in a free slot, charged to the budget                                                   slots idle until the last child ends



                            wait until a slot frees                                                                 prune weak nodes
                            no batch wait                                                                           visits ≥ g and spd < best − m



                            return to π                                                                             narrow the width
                            children, free slots, new candidates                                                    w = max(wmin, round(w0·γᵏ)): 4, 2, 1
                            with notes, time left, flags


                            π ends its turn early?                                                                  at the deadline or budget
                            re-invoke it with the real clock (capped)                                               return the node with the highest spd

                            at the deadline
                            wait for children; return the best correct node




      Where the arms differ
      which node any node, or a new root (π)                                                                        the top nodes by UCB score
      direction             one per child, written by π                                                             none
      refill                each freed slot at once                                                                 waits for the whole batch




Figure 11. A child writes one candidate; the controller decides what to try next, and the tree arm replaces that
choice with a coded score. Double rings are LLM decisions, filled dots coded steps, diamonds coded checks.




                                                                                            26
Algorithm C1 Child session (one candidate).
Require: problem 𝑃, run 𝑟, parent 𝑝 or ⊥, direction 𝑑 or ⊥, cap 𝑁                      ⊲ 𝑁 = 1 for most children
Require: archive 𝐴 of run 𝑟; B200 tools Compile, Evaluate, Profile
Ensure: at most 𝑁 new correct nodes in 𝐴, each with an edge from its parent
 1: if 𝑝 ≠ ⊥ then seed ← code and results of 𝑝                                     ⊲ never re-scored unchanged
 2: end if
 3: task: make one change to seed; with 𝑑, the change is 𝑑 (for a new root, 𝑑 is the approach)
 4: orient: query this run’s archive                                      ⊲ best so far, dead ends, weak shapes
 5: plan the change
 6: done ← 0                                                                          ⊲ correct candidates so far
 7: loop
 8:     write candidate 𝑘 (one change)
 9:     repeat Compile(𝑘); fix 𝑘 until 𝑘 compiles and is correct on one workload
10:     if 𝑘 matches code already measured in this run then return the earlier result; no new row
11:     end if
12:     res ← Evaluate(𝑘)                                   ⊲ full timed run on a B200; stores 𝑘 with its parent
13:     if res is correct on every workload then done ← done + 1
14:     end if
15:     if done ≥ 𝑁 then break                                                    ⊲ the score never stops a child
16:     end if
17:     optional: Profile(𝑘), only if it decides the next change
18:     write down the bottleneck and the one next change; the next 𝑘 implements it
19: end loop
20: after the session, outside the child: a new run best gets the robustness check (Appendix B)


The coded alternative in the controller-versus-tree A/B (§6.1, Appendix E.1) is a fixed program
with no LLM that picks which node to build on. It uses the same Claude child agents, without
directions, and the same archive design. Each round it scores every live node with
                                                     s
                                    spd(𝑛)                ln(|𝐴| + 1)
                           UCB(𝑛) =        +𝑐                          ,    𝑐 = 0.7,
                                     best                visits(𝑛) + 1

where spd(𝑛) is node 𝑛’s measured speedup over 𝑡𝑏 , best is the top speedup among live nodes,
visits(𝑛) is the number of children node 𝑛 already has, and |𝐴| is the number of nodes in the archive.
The score has the shape of an upper-confidence bound but is a priority rule, not a bandit estimate:
each node is one fixed kernel with one measured speedup, and nothing is passed up the tree.
A/B settings: 𝜔0 = 4, 𝛾 = 0.6, 𝜔min = 1 (widths 4, 2, 1), 𝑔 = 3, 𝑚 = 0.15 in speedup units.

Agent instructions. The controller and the children follow fixed instructions in our code, which
we do not publish.




                                                       27
Algorithm C2 Controller search for one problem (final run).
Require: problem 𝑃, run 𝑟, child slots slots, deadline 𝑇, backstop budget 𝐵, LLM controller 𝜋 (the 𝜋LLM of
    §3.1)
Require: archive 𝐴 of run 𝑟                                ⊲ after a warm restart it already holds this run’s work
Ensure: every child that started runs to its end; the best node is reported
 1: used ← 0
 2: 𝜋.start(definition of 𝑃)
 3: while 𝜋 issues tool calls do                                                      ⊲ the policy is 𝜋’s, not coded
 4:     if call is Query(𝑞) then return the rows of SQL query 𝑞 over 𝐴
 5:     else if call is Expand(𝑝, 𝐷) then                          ⊲ 𝑝: a parent node or a new root; 𝐷: directions
 6:         if now ≥ 𝑇 or used ≥ 𝐵 then return “stop”
 7:         end if
 8:         for 𝑑 ∈ 𝐷 do
 9:              if a slot is free and used < 𝐵 then
10:                  used ← used + 1; start Child(𝑃, 𝑟, 𝑝, 𝑑, 𝑁) in the background                          ⊲ Alg. C1
11:              else mark 𝑑 not started (not charged)
12:              end if
13:         end for
14:         wait until a slot frees (up to 15 min if 𝐷 is empty and a slot is free)
15:         return finished and running children, free slots, new candidates with their notes, minutes left,
    flags on bests that failed a check
16:     end if
17:     if 𝜋 ends its turn with > 10 min and some budget left then
18:         re-invoke 𝜋 with the real clock            ⊲ up to 20 counted times; API errors retried, not counted
19:     end if
20: end while
21: wait for all running children
22: return the correct node in 𝐴 with the highest reward



   Per scored candidate: about 3 shell commands and 2 archive queries
   Tool calls per scored candidate in the final run (ratios only; an evaluation is one per scored candidate)



                        shell command                                                                               3.2

                          archive query                                                              2.0

                         compile check                                               1.5

                             code fetch                                    1.1

                             evaluation                                  1.0

                             tool search                                 0.97

              everything else (11 tools)       0.07        incl. profile on 1.8% of candidates

                                           0                         1                           2             3


                                               our tools                  agent built-ins                      calls per scored candidate →


Figure 12. Per scored candidate, a child runs about 3 shell commands, 2 archive queries and 1.5 compile
checks, and profiles on under 2% of candidates. Ratios to the one evaluation per scored candidate.


                                                                            28
Algorithm C3 Tree arm with a UCB-style score (the A/B baseline).
Require: problem 𝑃, run 𝑟, start width 𝜔0 , decay 𝛾, minimum width 𝜔min , child slots slots, margin 𝑚, grace
    𝑔, 𝑐 = 0.7, backstop 𝐵, deadline 𝑇, archive 𝐴 of run 𝑟
 1: if 𝐴 has no node then try up to 3 cold roots Child(𝑃, 𝑟, ⊥, ⊥, 1)
 2: end if
 3: 𝑖 ← 0; pruned ← ∅; 𝑒 ← 0                                                ⊲ 𝑖: round; 𝑒: children started
 4: while 𝑒 < 𝐵 and now < 𝑇 do
 5:     𝜔 ← max(𝜔min , round(𝜔0 · 𝛾 𝑖 ))                                               ⊲ this round’s width
 6:     best ← highest spd over live nodes; visits(𝑛) ← number of nodes whose parent is 𝑛
 7:     score every live node with UCB(𝑛)
 8:     picks ← the top max(1, ⌊slots/𝜔⌋) live nodes by UCB
 9:     for each pick 𝑛 do
10:         start 𝜔 children Child(𝑃, 𝑟, 𝑛, ⊥, 1); 𝑒 ← 𝑒 + 𝜔                                   ⊲ no direction
11:     end for
12:     wait for the whole batch
13:     for each 𝑛 ∉ pruned that is not the best do
14:         if visits(𝑛) ≥ 𝑔 and spd(𝑛) < max spd − 𝑚 then prune 𝑛
15:         end if
16:     end for
17:     𝑖 ← 𝑖+1
18: end while
19: return the node with the highest spd


D. Archive Schema
The archive is the search’s memory: every scored kernel, every workload time, every profile, every
robustness check and every agent step. Each run of each problem writes an append-only ledger
plus one folder per candidate on shared storage. A candidate’s files are written first and its ledger
row last, so a row always points to complete files. The candidate id is a hash of the code, so a replay
after a crash adds no duplicate. The database is a copy rebuilt from the ledgers, never written by
agents.

Design choices. (1) A copy, not a store: the ledgers are the only place anyone writes, and the
database is rebuilt from them (§3.1). (2) Agents only read: the connection opens read-only and a SQL
authorizer also refuses writes; we added the authorizer after a review found a write statement that
slipped past an older check. (3) Each agent sees its own run: an agent’s query is answered from a
small database built from its own run’s ledger, so it is always current and holds nothing from other
runs. (4) Big files stay outside: code and profiles stay on shared storage, and the database points to
each. (5) One schema for people and agents: the same tables are exported for analytics, so the same
SQL runs on both.

Views. Derived views give one row per run and problem, each run’s best correct candidate, and
the best correct candidate per problem across runs (people use this one; agents never did in the
final run). The controller’s archive tool also gives each node’s descendant statistics, so the controller
can judge a direction by its subtree.

What a candidate folder holds. The kernel exactly as sent to the GPU tools, its evaluation result
and its metadata. Agent sessions are stored as one transcript per session.



                                                     29
Table D1. The tables. Most rows hang off a candidate (Figure 3b).

Table                     One row is                                         Relations

candidates                one scored kernel in one run (a tree node)         points to its parent candidate in the same run (the
                                                                             tree edge; none for a root)
evaluation                one candidate on one workload                      belongs to a candidate; joins the published workload
                                                                             times
official_anchors          one workload of one problem, as published by the   holds the published baseline and SOL times
                          benchmark
problem_meta              one problem                                        describes the problem behind every run
profiles                  one profiled candidate                             belongs to a candidate
robustness                one robustness-check result                        belongs to a candidate
trace                     one step of one agent session                      may name the candidate the step produced



E. A/B Tests in Full

Table E1. The design tests behind §§5–6. One row per test; details follow in E.1–E.6. Arms ran at the same
time on the same fleet unless noted. Phase 1 and Phase 2 are pre-final harness versions (Appendix J).

Test                                   Problems (n)       Horizon            Result                           Verdict

E.1 Controller vs coded tree           38 paired          24 h per arm       controller better on 35 of 38    Controller adopted
                                                                             at equal time; at equal count,
                                                                             better on 15, worse on 23
E.2 Which engine                       4; then 38 pairs   600 min; E.1       engines within ∼3%               Claude inside
                                                                                                              controller
E.3 Mandatory references               233 paired         ∼23 h of 48 h      ratio 0.981; p-value ≈ 0.24      No measured lift
E.4 Structural steering                4 stuck runs       210 min            −0.30% to +0.05%                 Screening null; not
                                                                                                              shipped
E.5 Share sibling designs (FI)         24 paired          about a day        sharing better on 9 of 24        No gain; left off
E.6 Design-switch mode (FI)            4 vs 4             short window       77.8% vs 3.6% switched           Kept on FI



E.1. LLM Controller vs Coded Tree

Question. Does LLM node selection beat a coded UCB-style tree (Algorithm C3) with the same
Claude child agents and the same archive design? Setup. Phase 1 harness; 40 problems stratified
over all four boards (L1 16, L2 14, Quantization 6, FlashInfer-Bench 4), 38 correct in both arms;
one run per arm with a 24 h budget (§6.1). Run spans (first to last ledger row) had a median
of 20.5–21.5 h in both arms, so “24 h” is the budget, not the measured span. Measure and result.
Best official-baseline speedup per problem, paired. §6.1 gives the win counts at equal time and at
equal candidate count. At equal wall-clock time the geomean ratio was 1.143 (sign test p-value
≈ 7 × 10−8 ). Why it wins. The lead comes from the attempt rate (§6.1). The arms differ in batch
width, directions and pruning: the tree narrows its width quickly (4, 2, 1), leaving slots idle, while
the controller keeps dispatching full batches. In round 2 (4 problems, 600 min per configuration),
tree and controller tied 2–2, with margins of 1–3% on three of the four.




                                                                    30
E.2. Which Engine Writes Kernels

Question. Which model should the children run? Setup. Rounds 1–2 on 4 problems (one per board),
then the 38 pairs of E.1. Measure and result. Best speedup. In round 2 (600 min each) the three
engines’ best speedups ended within about 3%; in round 1 Codex made 4–7× more candidates and
did not win. In E.1, inside the controller, Claude beat the mix 28–10 and Codex 31–7; inside the tree,
the mix beat Claude 25–13. Confounds and scope. Engine and steering interact, and round 1 budgets
were unequal. We kept Claude inside the controller.

E.3. Mandatory References

Question. Does making the optional references mandatory raise final speedups? Setup. Phase 2
harness, run as in §6.2; 233 problems paired; the test stopped after about 23 h of a planned 48 h.
Measure and result. Ratio of best speedups, gated over control (Table 5): geomean 3.87 vs 3.94; sign
test p-value ≈ 0.24. The arms also crossed: on 36 problems the gated arm led early and the control
arm passed it later, and the reverse on 34. Confounds and scope. The gated arm lost some host time
for about half the test to a watchdog bug and was throttled harder on model calls (12.3% vs 8.2%
of children ended by throttling); both confounds cut against it, so a small benefit is not ruled out.
References stayed optional; §6.2 gives their use in the final run.

E.4. Structural Steering of Stuck Runs

Question. Does an added instruction to try a structural change help runs that have plateaued? Setup.
A final-run snapshot; 4 stuck runs, on and off arms, one replicate each, a fresh relaunch in both
arms; 210 min. Measure and result. Pre-registered score, on minus off: −0.23%, +0.05%, −0.03%
and −0.30%. Confounds and scope. The manipulation check failed: almost no structural changes
happened in either arm, so the test is a screening null.

E.5. Sharing Sibling Designs on FlashInfer-Bench

Question. Does showing a run the designs of its sibling runs help? Setup. The final run; 26
FlashInfer-Bench problems, 24 with a robust best in both arms; about a day; one replicate. Measure
and result. Robust-best local SOL, paired: sharing better on 9, control on 15. Confounds and scope.
One replicate. No gain; left off.

E.6. Stuck Detection and a Design-switch Mode on FlashInfer-Bench

Question. Does a design-switch mode make stuck runs try another design family? Setup. Late in
the final run; 4 vs 4 matched runs; a short window. Measure and result. 77.8% vs 3.6% of directed
children switched design family; the score effect was inconclusive. Confounds and scope. Short
window and small n. Kept on FlashInfer-Bench and judged by its score trend.


F. More Results
Against torch.compile. Figure 13 gives each board’s speedup over torch.compile (default mode);
§4.2 explains why it differs from the speedup over the benchmark’s baseline. Figure 14 gives the
climb against evaluated candidates.

                                                 31
   Against torch.compile, the kernels are 11.2× faster (geomean, local timing)
   Best kernel per problem, speedup over torch.compile on our B200 pods (local timing), by board
                                                                                                          one problem      board geomean
                                                              torch.compile

   L1
   7.60× 94 problems




   L2
   12.90× 82 problems



   Quantization
   30.26× 33 problems


   FlashInfer-Bench
   8.20× 26 problems


   All 235   11.19×                                                                      geomean 11.19×

                                    0.1×                    1×                     10×                     100×                     1,000×
                                                                                                                     speedup, log scale →



Figure 13. Against torch.compile, our kernels are 11.2× faster (geomean over 235 problems). Local timing on
our B200 pods, kernels as of 2026-11-10; each tick is a board’s geomean.




   The first 2% of candidates brought 81% of the gain
   Share of the final gain reached, against the share of evaluated candidates (log scale), all 235 problems
                                                                                                   first 15% of candidates
    100%                                                                                                    93%



     75%
                                                                                     first 2% of candidates

                                                                                     81% of the gain
     50%




     25%




      0%
       0.01%                           0.1%                              1%                             10%                              100%
                                                                              share of the final run’s evaluated candidates, in time order →


Figure 14. Most of the gain also came early in candidates: the first 2% brought 81% of it, the first 15% brought
93%. Gain is the best local SOL so far minus the first correct kernel’s, pooled; log x.




                                                                    32
The tables below give the site’s scores of our best kernel per problem, including kernels not on the
public board. They are therefore not the public board scores of §4. The tables use kernels as of
2026-10-31. The counts in the next paragraph use our public rows on the boards as of 2026-11-11.
The per-problem #1s under Languages use kernels and boards as of 2026-11-10.

SOL follows the speedup. Across the 209 problems of the three boards we submitted to, SOL and
speedup over the baseline rank the problems in almost the same order (Spearman 0.91), since a
kernel exactly as fast as the baseline scores 0.5 on a workload. §4.4 gives the problems below 1.5×.

Table F1. Quantization is closest to the speed-of-light bound; L1 and L2 have longer low tails. SOL of our
best kernel per problem, by board.

                                Board             Problems      Mean     Median        p25–p75       ≥ 0.9

                                L1                         94   0.815        0.844   0.743–0.915      31%
                                L2                         82   0.817        0.831   0.719–0.930      38%
                                Quantization               33   0.909        0.920   0.866–0.967      64%
                                All three                209    0.830        0.856   0.756–0.929      39%


Table F2. Plain GEMM work and full layers are furthest from SOL; attention holds the largest share of the
total gap. Problems grouped by keywords in their names (first match in footnote order).

              Type 𝑎                              Problems      Mean SOL       Median SOL      SOL < 0.8      Share of gap

              GEMM, projection, MLP                       19         0.766            0.767             13             13%
              Full layer or block                         27         0.772            0.746             15             17%
              Attention                                   63         0.810            0.841             24             34%
              Normalization                                8         0.818            0.844              3               4%
              Elementwise and other                       11         0.844            0.907              4               5%
              RoPE, position, embedding                   22         0.865            0.909              6               8%
              Convolution                                  6         0.871            0.859              0               2%
              Scan, SSM, recurrence                       17         0.886            0.902              3               5%
              MoE and routing                             36         0.887            0.911              7             11%
𝑎 First match on the problem name, in this order: scan, SSM or recurrence (mamba, ssm, scan, hyena, time decay, delta rule, segsum);

MoE and routing (moe, expert, routing, topk, dispatch); full layer or block (layer, block); attention; convolution (conv, unet, vae, resnet,
pyramid); RoPE, position or embedding; normalization (norm); GEMM, projection or MLP (projection, matmul, linear, mlp, ffn,
                                                                                                                      Í
feedforward, gate up, swiglu, geglu, gemm); the rest are elementwise and other. “Share of gap” is the type’s part of (1 − SOL) over the
209 problems.


Forward and backward. In L2, the 21 backward problems score lower than the 61 forward ones
(mean SOL 0.77 against 0.83). In L1 it is the other way round: 0.85 for the 25 backward problems
and 0.80 for the 69 forward ones.

Languages. §4.4 gives the declared languages. Of the 78 per-problem #1s of 2026-11-10, 74 are
CUDA C++ and 4 are CuTe DSL. About 45% of the kernels are raw CUDA and PTX (Table F3);
about 31% call a library somewhere, most often on the large L2 layer problems.




                                                                    33
Table F3. The agents wrote Blackwell-native code. Share of the 235 best kernels whose source contains each
pattern (a text match; large files keep old and shape-specific paths, so a pattern in the source is not proof that
it runs on the scored path). Kernels as of 2026-10-31.

 Technique (pattern in source)                                               L1      L2    Quant.   FlashInfer   All 235

 tcgen05 instructions named                                                 60%    98%       94%         54%       77%
 tcgen05.mma in code                                                        52%    94%       88%         46%       71%
 TMEM allocated                                                             54%    95%       94%         46%       73%
 TMA tensor copy                                                            53%    94%       88%         54%       72%
 2-SM MMA (cta_group::2)                                                    47%    80%       73%         31%       60%
 Thread-block clusters                                                      68%    88%       88%         85%       80%
 mbarrier                                                                   76%    95%       97%         81%       86%
 Warp-specialized register split (setmaxnreg)                               17%    30%       58%         19%       28%
 Older mma.sync path                                                        27%    52%        6%         69%       37%
 Hopper wgmma                                                               0%       0%       0%          0%        0%
 Inline PTX                                                                 86%    99%       97%        100%       94%
 Raw CUDA and PTX only (no CUTLASS or CuTe include, no library call)        49%    38%       42%         58%       45%
 PDL (programmatic dependent launch)                                        86%    98%       97%         96%       93%
 CUDA graph API                                                             50%    63%       64%         12%       52%
 CUTLASS or CuTe C++ include                                                24%    32%       45%         23%       30%
 cuBLAS or cuBLASLt call                                                    15%    39%        3%          4%       20%
 ATen or torch op call                                                      12%    22%        9%         12%       15%
 FP8 types                                                                  2%       6%     100%          4%       17%
 FP4 / NVFP4 types                                                          0%       1%      45%          0%        7%
 CuTe DSL                                                                   11%      2%       6%         12%        7%
 Triton                                                                     7%       0%       3%          4%        4%


G. Case-Study Details
Table G1 lists the milestones of each case. Local timings are from our B200 pods against the official
baseline; site values are the official site’s. Times are shares of the final run’s time (0% = launch, 100%
= end of the data window); “later” means after that window.
Table G1. Case milestones.

 Case         Basis   Milestone                                                   Value                  Time (% of run)

 Quant/030    local   root                                                        6.254                            0.7%
 Quant/030    local   parent before dip (path step 7)                             9.708                            1.9%
 Quant/030    local   dip (path step 8; first CuTe tcgen05 attention)             1.517                            2.1%
 Quant/030    local   spill fix (path step 9)                                     7.099                            2.3%
 Quant/030    local   run best when step 10 landed (the run’s incumbent)          12.926                           3.1%
 Quant/030    local   new attention rebased onto incumbent (path step 10)         13.966                           3.3%
 Quant/030    local   last node before timer cleanup (path step 155)              25.364                            34%
 Quant/030    local   timer cleanup node (path step 156)                          23.879                            34%
 Quant/030    local   timer-free node later shipped (path step 161)               25.419                            36%



                                                                  34
Table G1 (continued)

 Case          Basis   Milestone                                                               Value                      Time (% of run)

 Quant/030     local   best at the case-study cut (path step 270)                              27.357                               96%
 Quant/030     local   best in a later snapshot (path step 295)                                27.570                               later
 Quant/030     local   best of nodes NOT descended from the dip node                           24.874                               31%
 Quant/030     share   nodes descended from the dip node                                       93%
 Quant/030     site    shipped row SOL / site-timed speedup / workloads faster                 0.971073 / 20.67x / 16               36%
                                                                                               of 16
 L2/001        local   fastest node before dip (NOT_ROBUST (failed some extra shapes))         5.733                                4.7%
 L2/001        local   robustness fix (dip start)                                              4.257                                5.1%
 L2/001        local   valley min (ROBUST 6/6)                                                 4.170                                5.6%
 L2/001        local   first node above pre-dip best                                           5.737                                8.3%
 L2/001        local   best                                                                    15.198                               96%
 L2/001        local   best of nodes NOT descended from the fix node                           13.512
 L2/001        share   nodes descended from the fix node                                       86%
 L2/001        site    shipped row SOL / site-timed speedup / workloads faster                 0.936556 / 11.88x / 16               78%
                                                                                               of 16
 L2/043        local   run best when fresh root opened (multi-kernel chain)                    32.085                               11%
 L2/043        local   fresh root (single fused persistent tensor-core kernel)                 15.096                               11%
 L2/043        local   hybrid: incumbent chain + fused kernel on one shape class (path         32.147                               11%
                       step 3)
 L2/043        local   best                                                                    42.858                               later
 L2/043        local   best of nodes NOT descended from the fresh root                         35.804
 L2/043        share   nodes descended from the fresh root                                     97%
 L2/043        site    shipped row SOL / site-timed speedup / workloads faster                 0.971494 / 29.83x / 16               68%
                                                                                               of 16
 L1/065        local   run best (small-shape non-tensor-core kernel on a sibling branch)       1.926                                1.3%
 L1/065        local   tensor-core line node behind the leader                                 1.397                                1.5%
 L1/065        local   hybrid: leader kernel for small shapes + tensor-core otherwise          2.097                                1.8%
                       (path step 3)
 L1/065        local   best                                                                    5.626                                later
 L1/065        local   best of nodes NOT descended from the behind node                        4.289
 L1/065        share   nodes descended from the behind node                                    96%
 L1/065        site    shipped row SOL / site-timed speedup / workloads faster                 0.831881 / 4.28x / 16 of             54%
                                                                                               16
 Quant/029     local   best at about 1% / 6% / 100% of the run, and later                      5.65 / 11.32 / 14.55 /
                                                                                               14.70
 Quant/029     site    first accepted send (unity build; still had runtime timing selection)   0.926970                             37%
 Quant/029     site    clean replacement (pinned + pruned to 4 translation units)              0.931935 / 11.03x / 16               60%
                                                                                               of 16
 Quant/029     local   same bytes as the clean replacement on our pods (SOL / speedup          0.948 / 13.69x                       60%
                       vs official baseline)




                                                                    35
H. Infrastructure and Monitoring
This appendix describes the parts of the system by role, so the scaling lessons in §5 can be read
against them. Names, sizes and identifiers of internal systems are left out.

Agent pods (CPU). Controllers and children run as Claude sessions on CPU pods in a container
cluster; the model is reached through a managed model API with pod-scoped credentials, so there
are no long-lived keys. Model-call throttling limited early scale; spreading the load fixed it. A
self-restarting job recreates a lost agent pod, and its runs resume from their own ledgers. The
launcher tells a lost GPU pod from a fleet-wide outage: it recreates the first and waits out the
second.

GPU evaluation pods. Each B200 pod holds a whole GPU node and runs the benchmark’s own
harness plus our tools to compile, time and profile a kernel. Agents never run kernels themselves:
each tool call is a remote command into a GPU pod of the agent’s own run. Builds run first, outside
the GPU lock, into a cache; the timed run then takes a per-GPU lock held only around the GPU
phases. After the first warm restart, the mean hold per locked call fell 74% (Figure 6 shows the lock
time per scored candidate). The GPU pods hold no cloud credentials, the cloud metadata service is
blocked in every pod, and agents may reach only the named GPU pods of their own run.

Shared storage and analytics. Every run writes to a shared file system (Appendix D). The final
run used a fresh storage root with the benchmark inputs mounted read-only. One loop builds the
shared database from all ledgers and exports it as columnar files to object storage, where a single
scheduled writer merges them into tables that people query with SQL. A new kernel reaches these
tables about ten minutes after its ledger row, plus build time.

Dashboard (for people only). A web app reads the exported files read-only, has no cloud
credentials and is reached only through a local port-forward. Appendix K describes its six views,
including the calibrated site estimate (Appendix A), and shows five of them (Figures 16–20). The
agents are not given the dashboard, nothing from it enters a prompt or a run folder, and the daily
shell audit checks that no agent reached it.

Monitor. A rule-based monitor runs on every snapshot. It has 23 stateless rules plus one recheck
flag, each at one of three levels (info, warn, decision). Eleven operations rules watch our infrastructure:
a stale or failed export, a silent or slow host, a silent fleet or run, the share of children ended by
model-call throttling, GPUs idle compared with their peers, launches and the run window. Twelve
results rules watch the search: the run behind an earlier run’s curve, a problem far behind its own
earlier run, no correct kernel after some hours, falling correctness fleet-wide or per run, correct rows
without a score, a best that may not be valid, a long plateau (information only, never a stop signal),
tool errors, the gap to the board’s #1, problems far from SOL, and a ranking of problems that spend
their time badly. Thresholds were set from our own earlier runs (for example, the longest gaps of
healthy hosts against real outages) and were tuned during the run, each time for a dated cause. No
rule acts by itself: each issue goes to an owner, and slowness is never treated as a fault.

Alerts. A notifier posts the monitor’s findings to a team chat channel in three tiers: decision-level
items at once, a warning summary at most every six hours and only if something changed, and a
daily digest. It posts no reminders and no “resolved” lines. It posts a few lines a day. Because a
quiet channel can also mean a dead notifier, a missing daily digest is itself the signal.


                                                    36
Hands-off by design. Short-lived API errors are retried; a controller that stops early is woken
again; a best that fails the robustness check is replaced by the next best. Warm restarts apply one
change per launch and keep the run and its archive; a change to the agents alone keeps the GPU
pods and cycles only the agent pods, which cut agent downtime from hours to minutes (Figure 15).


   From one scored kernel to a 235-problem search
   Milestones of the build-up and the final run’s local score, on one axis: share of the final run’s time (0% = launch)

                                                                                                launch
   Mean best local SOL                                                                                                             Quantization
   per board, final run only                                                            0.90                                       L2
                                                                                                                                   L1
   (our B200 pods)                                                                                                                 FI
      L1      L2      Quantization   FI                                                 0.80

                                                                                                         final-run peak: over a thousand
                                                                                        0.70             agents at once


   Milestones            build-up       final run
   1 Score one kernel on a B200
   2 Agent loop, off the laptop
   3 Eval, verify, archive, search
   4 Breadth: Phase 1 and Phase 2
   5 Final-run room, watchers, launch
   6 Scale-up under load
   7 Sending to the official site
   8 Steering and run hygiene

                                                        −100%              −50%              0%               50%                100%
                                                                ← before launch                      share of the final run’s time →

Figure 15. From one scored kernel to a 235-problem search: eight milestones (five before launch) and the
final run’s local score per board. The x-axis is the share of the final run’s time (0% = launch).



I. Related Systems in Full

Table I1. LLM and agent systems for GPU kernels (as of 2026-11-09). “-” = not stated in the source.

              System                 Trains         Search structure              Hardware        Benchmark           Anti-cheat
                                     model?                                                                           measures

              ForgeKernel [2]        No (fixed      Architect→coder               H100, B200,     Expert              Tolerance
                                     frontier       milestones; linear            Ascend          libraries; SOL-     tests; rejects
                                     models)        cross-run generations;                        ExecBench           reference
                                                    knowledge base                                FlashInfer-         delegation;
                                                                                                  Bench;              state-decay
                                                                                                  CANN-Bench          inputs
              Cursor ×               No (model      Planner + many                27× B200        SOL-                Benchmark’s
              NVIDIA [4]             not stated)    workers, markdown                             ExecBench 235       SOL-
                                                    protocol; reports no                                              violation
                                                    developer intervention                                            invalidation
                                                    in its debug/test/
                                                    optimize loop; about 3
                                                    weeks, one run per
                                                    language (CUDA C +
                                                    inline PTX, CuTe DSL)




                                                                      37
Table I1 (continued)

 System                Trains        Search structure           Hardware       Benchmark       Anti-cheat
                       model?                                                                  measures

 Recursive [11]        Not stated    Many long-horizon          B200           SOL-            Iterated
                                     research threads,                         ExecBench 235   reward-hack
                                     cross-task transfer                                       detector;
                                                                                               strict audits;
                                                                                               manual and
                                                                                               AI review
 KernelArc [12]        No            Strategy-specialized       H100, B200     SOL-            Deterministic
                                     parallel agents, shared                   ExecBench       benchmark
                                     conclusions memory                        (representa-    guard
                                                                               tive subset)
 DuoDiscover [13]      No            Agent fleet,               GPU and        SOL-            Fidelity tests
                                     proxy-evaluator            TPU suites     ExecBench 235   re-check
                                     hill-climbing,                            and others      proxies
                                     orchestrator seeds                                        against the
                                     agents                                                    true objective
 AVO [1]               No            Agent as variation         B200           MHA/GQA         -
                                     operator over a lineage,                  against
                                     7 days                                    cuDNN/FA4
 KDA [3]               No            Agent workflow +           B200, B300     FlashInfer      -
                                     KernelWiki                                contest
 JustGoal [5]          No            Single goal-only agent     B200           10 operators    Reference
                                                                               against         viewing and
                                                                               libraries       copying
                                                                                               prohibited
 ModelBlaster [59]     No weights    Actor-critic               L40S, B200,    KernelBench;    LLM soft-
                       (in-context   textual-gradient           Adreno,        SOL-            verification
                       knowledge     knowledge base             RVV            ExecBench       agent
                       base)                                                   L1+L2
 EAT [52]              No            Supervisor reorganizes     H100, B200,    FlashInfer-     -
                                     agent teams on plateau     MI350X         Bench
                                                                               workloads
 AKO [39]              No            Multi-agent; a human       B200           3 FlashInfer-   Human-
                                     redirects stalled                         Bench           enforced
                                     searches                                  workloads       anti-hacking
                                                                                               rules
 Harness               No            Human-written skills + B200               FlashInfer      Official-
 Engineering [10]                    Codex/Claude Code;                        contest, 5      aligned
                                     bounded controller                        definitions     timing
                                                                                               harness
 K-Search [37]         No            Co-evolving world          H100, B200     FlashInfer      -
                                     model + evolution                         GQA/MLA/
                                                                               MoE; TriMul
 CAKE [38]             No            Agents author a typed      Ampere to      Flash-          Verifier rules
                                     IR; the harness evolves    B200           KMeans, KDA,    grown from
                                                                               KNN             failures
 KernelFalcon [36]     No            Deterministic              NVIDIA         KernelBench     Triton-only
                                     orchestrator, parallel     (not stated)   L1–3            kernels;
                                     early-exit workers                        (correctness)   trusts
                                                                                               LLM-written
                                                                                               test harness
 CudaForge [34]        No            Coder + judge loop         A100/RTX       KernelBench     -
                                     with profiler feedback




                                                     38
            Table I1 (continued)

             System                Trains         Search structure            Hardware      Benchmark       Anti-cheat
                                   model?                                                                   measures

            AI CUDA Engineer       No             Translate, then             H100          KernelBench     Hardened
            /                                     evolutionary                              →               benchmark
            robust-kbench [21]                    meta-generation +                         robust-kbench   after its
                                                  LLM verifiers                                             speedups
                                                                                                            proved to be
                                                                                                            loophole
                                                                                                            exploits; LLM
                                                                                                            verifier
             METR                  No (plus       Parallel tree search, 300   H100          Filtered        Task and
             KernelAgent [18]      one            attempts                                  KernelBench +   solution
                                   fine-tune                                                level 5         filtering
                                   ablation)
             Kevin-32B [14]        Yes            16 parallel trajectories    H100/H200     KernelBench     Zero reward
                                   (multi-turn    × 8 refinement turns                      L1–2            for PyTorch
                                   RL)                                                                      use or
                                                                                                            missing
                                                                                                            CUDA
             CUDA-L1 [24]          Yes            -                           A100          KernelBench     Reward-
                                   (contrastive                                                             hacking fixes
                                   RL)                                                                      found in
                                                                                                            training
                                                                                                            (timing sync,
                                                                                                            lazy-tensor
                                                                                                            checks)
             CUDA Agent [27]       Yes (agentic   Agent in a                  H20           KernelBench     Automated
                                   RL)            skill-augmented                                           verification
                                                  environment                                               and profiling
             TritonRL [26]         Yes            -                           L40S          KernelBench     Multi-layer
                                                                                                            verification
             Kernel-Smith [29]     Yes (from      Evolutionary                NVIDIA,       KernelBench-    Backend-
                                   evolution      population                  MetaX         Triton          specific
                                   traces)                                                                  evaluation
                                                                                                            services
             TTT-Discover [30]     Yes            Per-problem RL              A100, H100,   GPUMode         Organizer
                                   (test-time                                 B200,                         review
                                   RL)                                        MI300X
             AlphaEvolve [41]      No             Evolutionary program        TPU/GPU       Internal and    -
                                                  database                                  mathematical




J. As-Of Dates

Table J1. Every headline number with its basis and as-of time. “Site” = timed or scored by the official site;
“local” = our B200 pods (clock unlocked; reads high).

 Number                   Value                              Basis                       As of                  Note

 L1 board                 #1, 0.823339                       site, public board          2026-11-11             collection board; #1
                                                                                                                since 2026-10-27,
                                                                                                                apart from a short
                                                                                                                loss on 2026-11-07




                                                                     39
Table J1 (continued)

 Number                   Value                                Basis                   As of                   Note

 L2 board                 #1, 0.819260                         site, public board      2026-11-11              collection board; #1
                                                                                                               from 2026-10-29 to
                                                                                                               2026-11-07; #2 from
                                                                                                               2026-11-07 to
                                                                                                               2026-11-10
 Quantization board       #1, 0.909670                         site, public board      2026-11-11              collection board
 FlashInfer-Bench         verified correct on the site as      site, private           kernels as of           no score, rank or
                          private rows (26 of 26); results                             2026-11-10              speedup reported
                          not published
 Per-problem #1s          89 of 209 (L1 35, L2 39, Quant.      site, public            2026-11-11              per-problem boards
                          15)
 Per-problem top 10       193 of 209 (L1 84, L2 76, Quant.     site, public            2026-11-11              per-problem boards
                          33)
 Site-correct kernels     235 of 235                           site                    kernels as of
                                                                                       2026-11-10
 Speedup vs official      4.40× geomean (median 3.78×),        site, our public rows   2026-11-11              L1, L2 and
 baseline                 209 public-board problems                                                            Quantization only
 Per board                L1 4.04×, L2 3.62×, Quant.           site, our public rows   2026-11-11
                          9.19×
 Speedup vs               11.2× geomean, all 235               local                   kernels as of           default mode; a
 torch.compile                                                                         2026-11-10              familiar reference, not
                                                                                                               the benchmark’s
                                                                                                               baseline
 Pod-timed speedup        5.30×                                local                   kernels as of           explains the local–site
 vs official baseline                                                                  2026-11-10              gap only
 Concurrent agent         over a thousand at peak              our traces              final run
 sessions                 (controllers plus children)
 Kernels tested in the    98.4% correct                        local                   2026-11-02
 final run
 Throughput after one     3.6× evaluated candidates per        local                   matched hours before    several changes
 warm restart             hour                                                         and after the restart   shipped together;
                                                                                                               split not measured
 Lock time per landed     −71%                                 local                   the same matched
 candidate                                                                             hours
 Gain timing              each board gained 73–85% of its      local                   end of the data         §4.3
                          rise in mean best SOL in the                                 window
                          first 15% of the run’s time
 Robustness coverage      94.9% of new bests checked           local                   2026-11-11
 Controller vs tree       35 of 38; 2.42× correct attempts     local                   Phase 1 (pre-final      about even at an
                                                                                       harness)                equal candidate count
                                                                                                               (better on 15, worse
                                                                                                               on 23)
 Mandatory references     ratio 0.981 over 233 pairs; 126 vs   local                   Phase 2 (pre-final
                          107                                                          harness)
 Quant/030 best path      6.25× → 27.36×                       local                   case-study cut          a later best reached
                                                                                                               27.57×
 Languages of the final   214 CUDA C++, 13 CuTe DSL, 6         -                       kernels as of
 kernels                  Triton, 2 mixed                                              2026-11-10




                                                                       40
K. Dashboard Views
The dashboard views of Appendix H, as screenshots of the dashboard’s own pages (Figures 16–20).
Run ids, paths, host names, internal names and absolute counts are hidden. Each view is shown in
one of the dashboard’s color themes. The Leaderboard view is not shown. Each view answers one
question. The Leaderboard view asks what our best valid kernel per problem is, on which baseline,
whether it is robust, and how far it is from the board’s #1; it also shows a calibrated estimate of
the site’s score, for people only (§3.4). The Progress view shows how one problem’s best grew, by
candidate or over time, as speedup or SOL; dashed lines show the board’s top three. The Run
monitor shows whether the data export is alive, how old the data is, and which runs or problems
need a look; its issues panel lists the monitor’s findings. The Candidates view shows how the
search reached the best: it draws one run’s lineage graph, and a click opens a candidate’s speedups,
its score on each shape, its profile, its note and its source. The Traces view shows what the agents
spent their turns on: tool calls, sessions and one session’s step-by-step timeline. The SQL view
answers any quick read-only question, over the same data snapshot.




Figure 16. Progress view (a snapshot, so its numbers can differ slightly from the text): how one problem’s
best grew in the final run. The step line is the running best; faint dots are every candidate. The metric can be
speedup or SOL, and the x axis the candidate number or time. On the SOL view, dashed lines show the
public board’s top three. Local values read higher than the site’s score.




                                                      41
Figure 17. Run monitor view: whether the data export is healthy and how old the data is, the monitor’s
issues for operations and performance by level (decision, warn, info), and the problems that may need a look,
ranked by a score with the main reason (for example, many recent tries stuck on one error). The chat alerts
read the same issues. The final run’s summary card is left out of this shot.




                                                     42
Figure 18. Candidates view: the lineage graph of one problem’s run. Each dot is a candidate, placed by its
order in the run (x) and its speedup over the benchmark baseline (y, log scale). Lines run from parent to
child; ringed dots are roots, and hollow dots are incorrect rows, drawn at their parent’s level. A click opens a
candidate’s speedups, score on each shape, profile, note and source.




                                                      43
Figure 19. Traces view: the agent sessions of one problem and one session’s step timeline (tool calls, tool
results and text, by step). The view’s tool-call chart is left out of this shot; Figure 12 gives each tool’s share.




                                                        44
Figure 20. SQL view: one read-only query at a time over the dashboard’s data snapshot, and a result table.
The query shown lists each problem’s best kernel with its speedup over the benchmark baseline and over
torch.compile, and its robustness verdict, both timed on our pods (so they differ from the site-timed numbers
in §4.1).




                                                     45
L. The Public Leaderboards
Figures 21, 22 and 23 show the official SOL-ExecBench leaderboards for the three boards we
submitted to, as captured on 2026-11-11 00:27 UTC. Copies are kept in the Internet Archive (links in
the captions). Figure 1 and Table 4 give the ranks as of 2026-11-11.




Figure 21. The official SOL-ExecBench L1 leaderboard on B200, captured on 2026-11-11 00:27 UTC; we rank
#1. Archived copy: https://web.archive.org/web/20261111001510/https://research.nvidia.com/benc
hmarks/sol-execbench/leaderboard/collection/1/B200.




                                                  46
Figure 22. The official SOL-ExecBench L2 leaderboard on B200, captured on 2026-11-11 00:27 UTC; we rank
#1. Archived copy: https://web.archive.org/web/20261111001524/https://research.nvidia.com/benc
hmarks/sol-execbench/leaderboard/collection/2/B200.




Figure 23. The official SOL-ExecBench Quantization leaderboard on B200, captured on 2026-11-11 00:27 UTC;
we rank #1. Archived copy: https://web.archive.org/web/20261111001536/https://research.nvidia.co
m/benchmarks/sol-execbench/leaderboard/collection/3/B200.



                                                   47

