# **8 Limitations, conclusion and availability**

### **8 Limitations, conclusion and availability**

**8.1** **Limitations**


**What** **the** **results** **cover.** We do not claim the fastest ANN method or equal quality. Every result holds
for the tested sets, models and CPUs, within the declared quality margin, and we make no claim beyond 1M
vectors. All vectors have 768 dimensions, and our codes use the sign of the first 512. A post hoc quality check
shows that 768-bit codes keep 99% of exact quality at smaller budgets in more cells, but we did not time
them (Section 6.3). The confirmatory parts are the 13 quality comparisons of the main study on Quora and
FiQA and the replication on two BEIR text sets with one model. No code set is in the replication, so no
confirmatory claim covers code retrieval.


**The** **code** **sets** **are** **exploratory.** Before this study, the production defaults of our system (stage-1 size,
graph pruning, early stopping) were tuned on GCSN-7k queries, including queries that are held-out here, with
the earlier speed ratio against other libraries as an acceptance check. Dev and held-out code queries also share
most source repositories; the bootstrap resamples repositories, which accounts for this inside a set but not
across sets. The BEIR sets were not used in that tuning.


**Machines** **and** **measurement.** Every Linux machine is a virtual machine, so page sizes, frequency and
neighbour load are not under our control. Instance-to-instance variation is inside the intervals but was not
separated, and results on bare metal can differ, in particular for the graph walks, whose cost depends on
TLB behaviour. The M3 Max runs unpinned, and the EPYC Milan VM and the M3 Max reuse operating
points and run fewer libraries, so their geometric means are not comparable with those of the AWS CPUs.
Every index was built once (seed 42), so variation between independent builds is not measured, and build
cost is indicative only. We time one query at a time on one core: batched search, multi-threaded search
and shared-index throughput are out of scope, and several libraries (FAISS flat scans, IVF) gain more from
batching than graph walks do.


**Interfaces** **and** **configurations.** Each library is used through the interface we wrapped: the C++ API, or
the Python binding for ScaNN. Another interface, another build of the same library, or parameters outside
the declared grids can be faster. We declared the grids before the dev runs and widened two (IVF probes
and ScaNN leaves) on dev, before the freeze, when those families did not reach the fractions. The refining
libraries rescore with float32 originals, while ours uses float16 vectors. A post hoc float16 refine of the refining
replication libraries changed their time by at most 2.8% (Section 6.3), and the rescoring USearch int8 variant
was not tested. The pipeline comparison ran FAISS binary flat with its default heap selection, which is
slower than its counting variant (Section 6.2). A FAISS setting we did not find could close part of the gap of
Section 6; the counting top- _k_ shows that defaults matter, and we will report any correction.


**Engines** **and** **our** **harness.** Search engines that ship binary quantisation with rescoring (Lucene and
Elasticsearch BBQ, Qdrant, Weaviate) are not compared (Section 2). Lucene BBQ could be called in process
through its Java API and is the closest production relative of our cascade; its absence is a limitation of
the comparison. Our system runs in Node.js with a native addon, so our timed call includes the language
boundary and the product’s orchestration.


**Post** **hoc** **rules.** The reporting scripts were written after the freeze, and two of their rules changed after the
held-out results were seen: the ratio statistic and the choice of the headline library (Appendices A.1 and A.3).
Several analyses that the plan asked for did not run (Appendix A.2).


**8.2** **Conclusion**


Held to a fixed share of exact-search retrieval quality, our binary cascade answered single queries on 0.5M
to 1M vectors, where it walks an HNSW graph over its codes, with one model on three cloud CPUs, faster
than the dev-fastest library in all six pre-registered tests. It stayed faster with the index preloaded (post
hoc). Faster and non-inferior together held in three of six tests, all on MS MARCO; on CQADupStack,
non-inferiority was not established, and neither our point nor the selected libraries kept 99% of exact quality
by the held-out bound. Separately, at equal settings on the same codes, FAISS and USearch binary HNSW
took longer than our walk on sets of 7k to 1M vectors, although on MS MARCO our walk computes slightly
more distances than FAISS. In the exploratory main study the advantage depended on corpus size and came
with higher memory use and build time, and a recall target misjudged retrieval quality in both directions
there and on the fresh sets. We therefore suggest comparing vector indexes at a fixed share of exact retrieval


15

quality, chosen on dev data and tested on fresh data, and implementations at equal distance counts before
crediting the algorithm with a speed difference.


**8.3** **Availability**


Everything is in the public repository of sweet-search ( `[https://github.com/mrsladoje/sweet-search](https://github.com/mrsladoje/sweet-search)` ) [35],
under `eval/benchmarks/hnsw-rivals/paper` : the harness, the adapters, the declared grids, the plans, the
frozen operating points, the analysis scripts and five freeze records. `FREEZE.json` holds the main study
(tag `hnsw-rivals-freeze-2026-10-17-v2` ) and `REPFREEZE.json` the replication, whose plan was pushed to

the public repository at commit `32d04b0b` before its first timing job (the push time comes from our own
repository log; we have no external timestamp, so “pre-registered” here means a plan fixed with file hashes
and pushed before any of its data existed); `POSTFREEZE.json`, `MECHFREEZE.json` and `POSTHOCFREEZE.json`
hold the later diagnostics. The release adds the vectors of every set and model whose source licence allows it
(identifiers and the rebuild script for the others, such as the CodeSearchNet functions, whose licences differ

per repository), the splits, the ground truth, every held-out record with its retained lists, and the per-job
timing files. One script, `reproduce.sh`, checks each freeze record and rebuilds every number, table and figure
of this paper from the released records without rerunning any timing (Appendix B.11). The harness, the
adapters and the analysis scripts were written with the help of AI coding assistants (Acknowledgments); the
authors reviewed them, and the adapter tests, quality fixtures and bit-identity checks in the release check
them. The analysis scripts that produced every number are at commit `789cbd53`, and the records are archived
on Zenodo ( `[https://doi.org/10.5281/zenodo.24983322](https://doi.org/10.5281/zenodo.24983322)` ).





### **Declarations**


**Author** **contributions.** Conceptualization, M.S.; methodology, M.S.; software, M.S.; validation, M.S.;
formal analysis, M.S.; investigation, M.S.; data curation, M.S.; writing—original draft preparation, M.S.;
writing—review and editing, M.S. and M.A.; visualization, M.S.; supervision, M.A. Marko Sladojević performed
the full software development and benchmark experiments under the academic supervision of Marko Arsenović.


**Funding.** This research received in-kind and expense support from PanonIT d.o.o., Novi Sad, Serbia, in
the form of computing hardware and payment of coding-agent and API usage expenses incurred in software
development and benchmark evaluations.


**Acknowledgments.** The authors thank PanonIT d.o.o., Novi Sad, Serbia, for supplying computing hardware
and covering the costs of AI-agent use during development and benchmarking. During the preparation of
this study, the authors used AI coding assistants (Anthropic Claude Code with Claude Opus models, and
OpenAI Codex) to help write the software and the analysis scripts, and Anthropic Claude Opus, OpenAI
ChatGPT (GPT-6) and Google Gemini to help draft, review and format the text; all tools were used in their
2026 versions. Every number in the paper is computed from the released raw records by the released scripts.
The authors reviewed and edited all output and take full responsibility for the content of this publication.


**Conflicts** **of** **interest.** M.S. wrote sweet-ANN, one of the tested systems (Section 1); both authors therefore
have an interest in its reported performance. To limit this bias, every system’s configuration was selected
on dev queries only and frozen with file hashes before any held-out query ran, and the replication was
pre-registered before any of its data existed. These steps reduce the bias but cannot remove it. PanonIT d.o.o.
provided material and expense support, as disclosed under Funding and Acknowledgments. M.A. holds a
management position at PanonIT d.o.o., and M.S. is the son of its founder. The authors declare no other
conflicts of interest.
