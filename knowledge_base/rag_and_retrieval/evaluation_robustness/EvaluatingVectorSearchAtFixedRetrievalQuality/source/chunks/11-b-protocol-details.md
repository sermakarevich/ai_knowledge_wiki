# **B Protocol details**

### **B Protocol details**

This appendix holds the details of the protocol that Section 3 states in short form: the sets and the evaluation
unit, the selection rule and the margin, timing and rounds, the machines, the freeze and its repair history,
the build of our cascade and of the libraries, the two comparisons, the record of the replication plan and the
reproduction scripts.

**B.1** **Sets,** **models** **and** **ground** **truth**

Five of the seven main-study sets are code-search sets. Four are built from a six-language subset of the CodeSearchNet test splits [16] (Python, JavaScript, Go, Ruby, Java and PHP, loaded from the `semeru/code-text-*`
mirrors by `eval/download_data.py` ). GCSN is our internal name for this subset; it is not the GenCodeSearchNet benchmark of Diera et al. [6], and the generalisation splits of that benchmark are not used: GCSN-7k
(one vector per function or function chunk), GCSN-20k, GCSN-140k and GCSN-1M (the same queries over

larger corpora; the extra vectors are distractor functions). The fifth is AdvTest from CodeXGLUE [26].
The four sizes of the GCSN queries are scale conditions of one test, not four tests. Two are BEIR sets [39]:
Quora (questions) and FiQA-2018 (passages). Table 10 gives their sizes. Every set is embedded with three
768-dimensional models: CodeRankEmbed [37], jina-embeddings-v2-base-code [12] and bge-base-en-v1.5 [46].
We embedded every set again with every model for this paper, on one GPU, with pinned model revisions (the

model manifests in the release record the revision, prefixes, pooling and precision).

**Ground** **truth.** For every query, the exact ranking scores every stored float32 vector by cosine similarity in
float64. A document scores the maximum over its vectors. Ties go to the lower document id. For Quora,
the document that is the query itself is removed before the cut, for every system. The exact ranking defines
_Q_ exact _,q_, the per-query quality of exact search.

**Evaluation** **unit.** Every system returns its retained vector list with scores. One shared function maps
vectors to documents (maximum score per document, ties by document id), cuts at 10 and computes MRR@10
(code sets) or nDCG@10 (BEIR, graded judgements). Missing ranks count as non-relevant. On held-out

queries (round 0), our cascade returned fewer vectors than requested for 2.0% of its pipeline-comparison lists,
the libraries for none; in the generator comparison, 0.012% of library generator lists and none of ours were
short. We checked this function against `ir_measures` on every set (largest absolute difference _≤_ 10 _[−]_ [9] ).

**B.2** **Quality** **fractions,** **selection** **and** **the** **margin**

We compare systems at a retained retrieval quality: the fraction _f_ _∈{_ 0 _._ 98 _,_ 0 _._ 99 _,_ 0 _._ 995 _}_ of the quality of

exact search on the same queries. For one system and query, _dq_ = _Q_ sys _,q −_ _f Q_ exact _,q_ . A configuration _meets_
_f_ when the one-sided 97.5% lower bound of the mean of _d_ is at least 0. The bound comes from a cluster
bootstrap [9, 31]: 10,000 resamples of clusters (seed 42), one shared index matrix per set and split. On dev
queries only, for every system and fraction, the operating point is the fastest configuration of its declared grid
that meets _f_, judged by one timed round per configuration. Held-out results report each frozen point once,
with two tests of whether it still meets _f_ : the point estimate ( _d_ [¯] _≥_ 0) and the bound.

**Primary** **comparisons** **and** **their** **power.** For each AWS CPU and each confirmatory set (Quora, FiQA)
and model, at _f_ = 0 _._ 99 in the pipeline comparison, we compare ours against the library that was fastest at
that point on dev. The test is quality non-inferiority: _H_ 0: mean(ours _−_ library) _≤−δ_ with _δ_ = 0 _._ 005 in
absolute MRR@10 or nDCG@10, one-sided _α_ = 0 _._ 025, cluster bootstrap. With _B_ = 10 _,_ 000 cluster-bootstrap
means _m_ 1 _, . . ., mB_ of the per-query difference, a pair passes when the 2.5th percentile of the _mb_ exceeds _−δ_,
and the _p_ -value used for the Holm correction is _p_ = (1 + # _{b_ : _mb_ _≤−δ}_ ) _/_ ( _B_ + 1), the share of resamples
at or below the margin. This _p_ is read from the uncentred bootstrap distribution; it is not a null-centred
bootstrap test. _δ_ was fixed before any output-changing work. It is 0.6–4.0% of the exact quality of the set and
model, so it is strictest where exact quality is high. FiQA with CodeRankEmbed has no primary comparison:
on dev, our cascade did not reach _f_ = 0 _._ 99 there. Power at a true difference of 0 was estimated from dev
differences scaled to the held-out cluster count, and checked by simulation; it is 0.59 to 1.00 (analytic; 0.62
lowest by simulation; Appendix C). As the plan requires, a pair with power below 0.8 is reported descriptively.
Holm correction [15] runs over the remaining 13 confirmatory pairs. In the main study only this quality test is
confirmatory; latency ratios are reported with intervals but are descriptive. Code-set results are exploratory:
their queries were examined in earlier work on the same system, and dev and held-out code queries share
repositories.

23

Table 10: **Sets,** **full** **description.** Queries are split once into dev (60%) and held-out (40%), seed 42, stratified by
language for the GCSN sets and by forum for CQADupStack. Clusters are the unit of the bootstrap: the source
repository for the GCSN sets, the query for AdvTest and the BEIR sets.

Set Kind Vectors Documents Dev queries Held-out queries Metric

GCSN-7k code 6,918 6,000 3,600 2,400 MRR@10
GCSN-20k code 20,000 19,082 3,600 2,400 MRR@10
AdvTest code 21,731 19,210 1,800 1,200 MRR@10
GCSN-140k code 140,449 139,531 3,600 2,400 MRR@10
GCSN-1M code 1,004,739 1,003,821 3,600 2,400 MRR@10
FiQA BEIR 57,638 57,638 389 259 nDCG@10
Quora BEIR 522,931 522,931 6,000 4,000 nDCG@10

CQADupStack BEIR 457,199 457,199 7,887 5,258 nDCG@10
MS MARCO BEIR 1,000,000 1,000,000 4,188 2,792 nDCG@10

**B.3** **Timing** **and** **rounds**

One process runs one (system, build, round). It loads the serialised index (no build in the timed process),
warms up on 500 dev queries, then times every held-out query once, in a permuted order (seed 42 + round).
The timer covers the query float vector in memory to the retained vector list: query conversion, candidate
generation, transfer between stages, screens and rescoring. The mapping from vectors to documents runs
afterwards, outside the timer, in the shared evaluation code. In the pipeline comparison, our timed call is the
production search entry point, which also runs its JavaScript orchestration and reads result metadata from its
SQLite store; the libraries return ids and scores only. Text embedding is outside the timer for every system.
Every system runs single-threaded. On the Linux machines each process is pinned to one core. macOS has no
core pinning, so M3 Max jobs run unpinned on an otherwise idle machine. Before each job, the index files
are read once so that the page cache is warm for every system. Transparent huge pages stay at the machine
default ( `madvise` ). Every Linux timing machine recorded its pinning and tuning state with each run.

**Rounds.** Each CPU repeats every held-out job in _R_ rounds. The rounds run in separate plan files in a
shared queue, so one round of a point usually runs on a different machine instance from the next. _R_ comes
from an A/A run on each machine (the same build as two arms, 5 rounds): we chose the smallest _R_ that
gives a 95% half-width of 2% or less for the latency ratio, between 3 and 10. This gave _R_ = 5 (Intel), 10
(AMD), 6 (Graviton4), 10 (EPYC Milan VM) and 4 (M3 Max); the EPYC Milan VM and M3 Max values

come from A/A runs after the freeze. The A/A runs used our cascade only, with both arms in one plan and
so usually on one instance, so they do not include the variation between instances. On AMD the cap of 10
rounds left an expected half-width of about 2.3%, above the 2% target. The reported latency of a point is
the median over rounds of the per-round median per-query time. A ratio is the median over rounds of one
system divided by that of the other. Its 95% interval is the 2.5th–97.5th percentile over 10,000 bootstrap
resamples of the rounds of each system (seed 42). With 4 to 10 rounds the interval is coarse, and one slow
round widens it (Section 5.4). Some intervals span almost two orders of magnitude; such an interval carries
no information about the ratio. The plan named the ratio of median latencies as the main statistic but did
not fix how rounds combine; Appendix A.1 gives the history of that choice.

**B.4** **Machines**

Table 11 lists the five CPUs. The three AWS types run the full grid. The EPYC Milan VM and the
M3 Max are _secondary_ _platforms_ _with_ _a_ _reduced_ _grid_ : the pipeline comparison for one model per set kind
(CodeRankEmbed for code, bge-base-en-v1.5 for BEIR), the generator comparison at one budget ( _C_ = 400,

_H_ = 100), memory and cold start. Their operating points are not selected on these machines: the EPYC
Milan VM uses the frozen points of the AMD type and the M3 Max those of Graviton4. The M3 Max runs
no ScaNN (no macOS wheel), DiskANN or SVS; the EPYC Milan VM runs no SVS LVQ or LeanVec (Intel
only). The EPYC Milan VM has no GCSN-1M results except DiskANN, because its disk cannot hold the
other 1M builds.

**B.5** **Freeze,** **held-out** **discipline** **and** **repair**

Before the freeze we used dev queries only. At the freeze we recorded, in `FREEZE.json`, the SHA-256 of every
harness file, adapter, build script, set definition, split and operating-point file (from the git blobs of the
frozen commit), together with _δ_, the fractions, the bootstrap settings and _R_ . The hashes are those of commit
`f9e04955` . The freeze record was written again at commit `ab48ad61` after a change to the cloud run script

24

Table 11: **Five** **CPUs,** **three** **of** **them** **on** **AWS.** All Linux machines are virtual machines; the M3 Max is a laptop
on mains power. _R_ : rounds per held-out job in the main study.

Name CPU Instance ISA used _R_

Intel Intel Xeon 6975P-C (Granite Rapids) AWS c8i.4xlarge AVX-512 (VPOPCNTDQ) 5
AMD AMD EPYC 9R45 (Zen 5) AWS c8a.4xlarge AVX-512 (VPOPCNTDQ) 10
Graviton4 AWS Graviton4 (Neoverse V2) AWS c8g.4xlarge NEON 6
EPYC Milan VM AMD EPYC Milan (Zen 3) 8-vCPU cloud VM AVX2 10
M3 Max Apple M3 Max laptop, 128 GB NEON 4

(how each machine fetches its builds), before any held-out job ran. Every held-out number in this paper

comes from binaries built from that commit. 2,493 held-out jobs (2.4% of 103,392) were lost when the first
held-out machines reached their hard time limit. We ran them again from the same frozen commit on new
machines, with no change to any plan except the selection of the missing jobs. The script that selects them
( `make_repair.py` ) gained two options after the freeze. It is the only frozen file that differs ( `freeze_check.py` :

1,517 of 1,518 files match), and it does not run on the timing machines, whose code bundle is byte-identical to
the frozen commit plus the repair plans. The reporting script ( `analyze.py` ) was written after the freeze. It
calls the frozen quality and statistics code and applies the rules above; it does not choose any point.

**B.6** **Our** **cascade:** **build,** **kernel** **tuning** **and** **the** **stage-1** **floor**
