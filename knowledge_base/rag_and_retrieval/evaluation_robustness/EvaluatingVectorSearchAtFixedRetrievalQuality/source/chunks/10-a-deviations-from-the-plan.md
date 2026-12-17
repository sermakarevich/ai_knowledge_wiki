# **A Deviations from the plan**

### **A Deviations from the plan**


Tables 8 and 9 list every departure from the pre-registered plans that we know of, with when it happened
relative to the freeze and to the held-out run, and where its effect is reported. Appendix A.1 gives the history
of the main-study ratio statistic, Appendix A.2 the planned analyses that did not run, and Appendix A.3 the
status of the reporting scripts.


**A.1** **The** **ratio** **statistic** **of** **the** **main** **study**


The plan named the ratio of median latencies as the main statistic but did not fix how rounds combine.
The first reporting script, written after the freeze, used the mean over rounds of the log round medians.
We replaced it with the median over rounds _after_ the held-out results showed slow rounds of our cascade
(Section 5.4). The choice is post hoc, so we report both, and every main-study latency ratio is exploratory.

With the mean of logs, the geometric means at _f_ = 0 _._ 99 become 1.33 on the large sets (ours faster by point

estimate in 14 of 21 cells), 0.96 on the middle sets, 0.77 on the small sets and 0.96 overall. With the median
over rounds they are 1.97, 0.96 and 0.77. The large-set advantage is smaller under the statistic we first used.
The difference comes from the slow rounds, which only our cascade has. The median over rounds absorbs a
single slow round, but in 29 of our points (all GCSN-1M, in the generator comparison) at least half of the
rounds are slow, and the reported median is then a slow value (Appendix F).


**A.2** **Planned** **analyses** **that** **did** **not** **run**


Native-only timing, the shipped default and stage clocks ran only after the freeze (Section 6.1, Appendix F).
Tail latencies and recall@10 are computed from the held-out records (Sections 4 and 7.4). The plan also asked
for variation between independent builds, isolated build-cost runs, the first 100 cold queries, the memory split
into anonymous and file-backed pages with the huge-page backing, and dTLB counters; these did not run. In
the main study no arm removes the int8 stage (the _H_ = _C_ arm still computes and sorts the int8 scores); the
post hoc bypass of Section 6.3 measures it on the replication sets.


**A.3** **Status** **of** **the** **reporting** **scripts**


The reporting scripts ( `analyze.py`, `merge_results.py`, `paperlib.py`, `mem_patch.py`, `mktex.py`,
`figures.py` ) were written after the freeze, and two of their rules changed after the held-out results were seen
(the ratio statistic and the choice of the headline library; Table 8). They call the frozen quality and statistics

code. We release them with the data so that every table can be checked against the raw records. The freeze
record covers the harness, plans and set definitions, but also files unrelated to this study, and it does not hold
binary hashes; those are in each machine’s build record.


20

Table 8: **Deviations** **of** **the** **main** **study.** “Before freeze” changes used dev data only.


Deviation When Effect and where reported



Our pipeline-comparison grid
widened ( _S_ 1 = 1500, 2000,
3000), because GCSN-1M
with bge reached 99% only at
the grid’s top

Warm page cache added
before each job; only our
pipeline-comparison and all
generator-comparison dev
jobs rerun

Our pipeline comparison runs
below the product’s stage-1
floor (a bench-only override)
and ties _ef_ to _S_ 1

Freeze record rewritten after
a run-script change

EPYC Milan VM and M3
Max: points borrowed from
the AMD and Graviton4
shortlists; _R_ from their own
A/A runs (10 and 4)

EPYC Milan VM GCSN-1M:
only DiskANN ran (disk full)

2,493 held-out jobs re-run
after a machine time limit
(AMD FiQA–jina, AMD
Quora–jina, Intel GCSN-140k–
bge, Intel GCSN-140k–jina,
Graviton4 GCSN-140k–jina,
Graviton4 FiQA–CRE)

Reporting code written after the freeze:
`analyze.py`, `merge_results.py`,
`paperlib.py`, `mem_patch.py`,
`mktex.py`, `figures.py`

Ratio statistic: median over
rounds with a bootstrap interval; the first reporting script
used the mean of log round
medians (Welch _t_ )

Headline library: first chosen
as the fastest library meeting
_f_ on held-out; now the library
fastest on dev

Memory on Linux read from
the right field; M3 Max memory not reported

Primary pairs with dev power
below 0.8 made descriptive
(the plan’s rule)


Generator comparison: the
shared screen and rescoring
are bit-identical in output but
run in our SIMD kernels for
ours and in a scalar C++
path for the libraries; library
graphs _M_ = 32, ours _M_ = 64

Pipeline comparison: library
refine is one harness routine,
not each library’s own; the library timer includes an unneeded query conversion

Post-freeze experiments:
stage clocks in the generator
comparison, _M_ = 64 library
graphs, our walk with fixed
_ef_, page-fault counts, pipeline
rerun on Quora and GCSN1M with native-only clocks
and the shipped default;
harness changes add clocks
and switches only (record
`POSTFREEZE.json` )



before freeze, after the first dev
sweep



frozen points at these values: GCSN-1M–bge at _f_ = 0 _._ 99 on all AWS CPUs,
GCSN-140k–bge at 0.995, one FiQA point; library effort grids were not widened
(IVF probes and ScaNN leaves were, for coverage)



before freeze library dev selection in the pipeline comparison uses the first sweep; held-out
uses the warm protocol for every system



declared before
freeze


before any heldout job



52 of our 73 frozen points at _f_ = 0 _._ 99 (counted per CPU, set and model) are
configurations the product does not run (Appendix B.6)


file hashes unchanged (commit f9e04955); record at ab48ad61



after freeze secondary rows; not comparable with the AWS geometric means (Section 8.1)


held-out run EPYC Milan VM GCSN-1M left out of all tables



held-out run,
same frozen code


after the held-out
run


changed after the
held-out results
were seen (slow
rounds of ours)


changed after the
held-out results


after the held-out
results


after the held-out
results (the rule
was not applied
at first)

design, before
freeze


design, before
freeze


after the held-out
run



complete records for every planned job (Appendix B.5)


see the next three rows


both reported (Appendix A.1)


dev rule is the plan’s; held-out rule not reported


Appendix I


2 pairs descriptive


ratios with the rescoring difference removed by estimate (Appendix E); measured
in Section 6


Appendix B.9; not measured separately


Sections 5.4 and 6.1, Appendix F, reported apart


21

Table 9: **Deviations** **of** **the** **replication,** **and** **the** **post** **hoc** **analyses.** Continued from Table 8.


Deviation When Effect and where reported



Replication: CQADupStack
files taken from the MTEB
copy on Hugging Face (revisions recorded), because the
BEIR server was too slow

Replication: plan amended after two pre-run reviews (instance as the unit, equal effort grids, fault rule on the
timed pass, joint quality bootstrap, stratified CQADupStack split)

Replication: the first Intel
and Graviton4 dev runs hit a
150-minute machine stop and
were lost; the same dev jobs
ran again in chunks; Intel and
Graviton4 were selected and
frozen after AMD

Replication: the first freeze
commit for Intel and Graviton4 ( `397d2ba4` ) left out the
held-out plan files; machines
started on empty plans (and,
after a cloud API error was
read as “no machines running”, on a second launch) ran
no job and were stopped

Replication: the plan’s selfmatch rule (meant for Quora)
also applies to MS MARCO,
whose query and passage ids
share one number range; for
814 of 6,980 queries one passage is removed for every system and for exact search

Replication: on CQADupStack every dev-fastest library
was frozen at the lowest effort
of the shared grid (50); a plan
issue, not a departure

Replication: retained-share
bounds, the sensitivity with
the dropped block and
the dev quality–latency
curves ( `rep_describe.py`,
`rep_pareto.py` )

Main study: equal-settings ratios split by distance type; recall counted per distinct operating point

Post hoc, after the replication: MS MARCO selfmatch check, document-level
and replication recall, code
ablation (768-bit codes, rotation; quality only), mechanism check on the M3 Max
(bucket queues against heaps,

FAISS counting top- _k_ ; new
search-only FAISS parameter, record `MECHFREEZE.json` ),
CQADupStack dev sweep below the effort grid, laptop example

Post hoc, after the replication
(second set): the six replication tests with the index
preloaded, the generator
comparison with common
SIMD kernels and a true
int8 bypass, float16 refine
for the libraries, `perf` profiles
(record `POSTHOCFREEZE.json` );
new product option
`SS_HNSW_PRELOAD` and benchonly switches

Not run: two build seeds, isolated build-cost runs, first-100
cold queries, page-policy arms,
dTLB counters



before any replication data


before any replication timing


dev phase, before any Intel or
Graviton4 heldout job


before any Intel or Graviton4
held-out job




- Appendix A.2


22



same BEIR data; Section 5


`REPLICATION_PLAN.md` history


Section 5


freeze record completed at `08678b52` ; every held-out job ran from it



in the plan none of the removed passages is relevant to its query; with the rule off no top-10
list, selection or test result changes (Appendix H)


in the plan post hoc sweep below the grid: effort 40 qualifies for two of them, about 1.2 _×_
faster (Section 5)



after the held-out
run


after the replication


after the replication


after the replication



descriptive; the pre-registered tests are unchanged (Section 5)


descriptive (Sections 4 and 6.1)


descriptive (Sections 4, 5, 6.2 and 6.3, Appendix B.11)


descriptive (Sections 5.4, 6.2 and 6.3)
