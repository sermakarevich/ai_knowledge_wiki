> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 8 Limitations, conclusion and availability
**In one sentence:** The results hold only for the tested sets, models and CPUs up to 1M × 768-dimensional vectors, within which the binary cascade was faster at fixed exact-quality share in all six pre-registered tests — but code retrieval, bare-metal hardware, batching, some engines and interfaces remain untested or exploratory, and all records and scripts are publicly released for reproduction without rerunning timing.
## Key points
- Every result holds only for the tested sets, models and CPUs, within the declared quality margin, with no claim beyond 1M vectors; all vectors have 768 dimensions and the codes use the sign of the first 512, while a post hoc check shows 768-bit codes keep 99% of exact quality at smaller budgets in more cells but were not timed (Section 6.3).
- The confirmatory parts are the 13 quality comparisons of the main study on Quora and FiQA and the replication on two BEIR text sets with one model; no code set is in the replication, so no confirmatory claim covers code retrieval, and the code sets are exploratory because production defaults were already tuned on GCSN-7k queries, including held-out ones, before this study.
- Every Linux machine is a virtual machine, the M3 Max runs unpinned, the EPYC Milan VM and the M3 Max reuse operating points and run fewer libraries so their geometric means are not comparable with the AWS CPUs, each index was built once with seed 42, and timing is one query at a time on one core — batching, multithreaded search and shared-index throughput are out of scope.
- Each library is used through the wrapped interface (C++ API, or the Python binding for ScaNN), grids were declared before the dev runs and widened only for IVF probes and ScaNN leaves, refining libraries rescore with float32 originals while this system uses float16 (a post hoc float16 refine changed their time by at most 2.8%), the USearch int8 rescoring variant was not tested, and FAISS binary flat ran with its slower default heap selection rather than the counting variant.
- Search engines shipping binary quantisation with rescoring — Lucene and Elasticsearch BBQ (Lucene BBQ), Qdrant and Weaviate — are not compared; Lucene BBQ is "the closest production relative of our cascade; its absence is a limitation of the comparison," and this system's timed call runs in Node.js with a native addon, so it includes the language boundary and product orchestration.
- At a fixed share of exact-search quality the binary cascade was faster than the dev-fastest library in all six pre-registered tests on 0.5M to 1M vectors and stayed faster with the index preloaded (post hoc), but faster and non-inferior together held in only three of six tests, all on MS MARCO; on CQADupStack non-inferiority was not established and neither this system nor the selected libraries kept 99% of exact quality by the held-out bound.
- At equal settings on the same codes, FAISS and USearch binary HNSW took longer than this walk on sets of 7k to 1M vectors, although on MS MARCO this walk computes slightly more distances than FAISS; in the exploratory main study the advantage depended on corpus size and came with higher memory use and build time, and a recall target misjudged retrieval quality in both directions.
- Everything is in the public `sweet-search` repository under `eval/benchmarks/hnsw-rivals/paper`, with `FREEZE.json` for the main study (tag `hnsw-rivals-freeze-2026-10-17-v2`), `REPFREEZE.json` for the replication (plan pushed at commit `32d04b0b` before its first timing job), and `reproduce.sh` rebuilds every number, table and figure from the released records without rerunning any timing; records are archived on Zenodo.

---
## 8.1 Limitations

### What the results cover

- "We do not claim the fastest ANN method or equal quality."
- Every result holds "for the tested sets, models and CPUs, within the declared quality margin," with "no claim beyond 1M vectors."
- All vectors have 768 dimensions; the codes use the sign of the first 512.
- Post hoc: 768-bit codes keep 99% of exact quality at smaller budgets in more cells, but they were not timed (Section 6.3).
- Confirmatory evidence: the 13 quality comparisons of the main study on Quora and FiQA, and the replication on two BEIR text sets with one model.
- "No code set is in the replication, so no confirmatory claim covers code retrieval."

| Scope limit | Detail in the chunk |
|---|---|
| Scale | No claim beyond 1M vectors |
| Dimensions | 768-dimensional vectors; codes use the sign of the first 512 |
| Confirmatory sets | 13 quality comparisons (Quora, FiQA) plus replication on two BEIR text sets, one model |
| Code retrieval | Exploratory only; no code set in the replication |

### The code sets are exploratory

- Before this study, the production defaults of the system — stage-1 size, graph pruning, early stopping — were tuned on GCSN-7k queries, including queries that are held-out here, with the earlier speed ratio against other libraries as an acceptance check.
- Dev and held-out code queries also share most source repositories; the bootstrap resamples repositories, which accounts for this inside a set but not across sets.
- The BEIR sets were not used in that tuning.

### Machines and measurement

- Every Linux machine is a virtual machine, so page sizes, frequency and neighbour load are not under the authors' control.
- Instance-to-instance variation is inside the intervals but was not separated; results on bare metal can differ, "in particular for the graph walks, whose cost depends on TLB behaviour."
- The M3 Max runs unpinned. The EPYC Milan VM and the M3 Max reuse operating points and run fewer libraries, so their geometric means are not comparable with those of the AWS CPUs.
- Every index was built once (seed 42), so variation between independent builds is not measured, and build cost is indicative only.
- Timing is one query at a time on one core: "batched search, multi-threaded search and shared-index throughput are out of scope," and several libraries (FAISS flat scans, IVF) gain more from batching than graph walks do.

### Interfaces and configurations

- Each library is used through the interface the authors wrapped: the C++ API, or the Python binding for ScaNN. Another interface, another build of the same library, or parameters outside the declared grids can be faster.
- Grids were declared before the dev runs and widened for two of them (IVF probes and ScaNN leaves) on dev, before the freeze, when those families did not reach the fractions.
- The refining libraries rescore with float32 originals, while this system uses float16 vectors. A post hoc float16 refine of the refining replication libraries changed their time by at most 2.8% (Section 6.3); the rescoring USearch int8 variant was not tested.
- The pipeline comparison ran FAISS binary flat with its default heap selection, which is slower than its counting variant (Section 6.2). "A FAISS setting we did not find could close part of the gap of Section 6; the counting top-_k_ shows that defaults matter, and we will report any correction."

### Engines and our harness

- Search engines that ship binary quantisation with rescoring — Lucene and Elasticsearch BBQ, Qdrant, Weaviate — are not compared (Section 2).
- Lucene BBQ could be called in process through its Java API and is "the closest production relative of our cascade; its absence is a limitation of the comparison."
- This system runs in Node.js with a native addon, so its timed call includes the language boundary and the product's orchestration.

### Post hoc rules

- The reporting scripts were written after the freeze, and two of their rules changed after the held-out results were seen: the ratio statistic and the choice of the headline library (Appendices A.1 and A.3).
- Several analyses that the plan asked for did not run (Appendix A.2).

## 8.2 Conclusion

- Held to a fixed share of exact-search retrieval quality, the binary cascade answered single queries on 0.5M to 1M vectors, where it walks an HNSW graph over its codes, with one model on three cloud CPUs, faster than the dev-fastest library in all six pre-registered tests.
- It stayed faster with the index preloaded (post hoc).
- Faster and non-inferior together held in three of six tests, all on MS MARCO. On CQADupStack, non-inferiority was not established, and neither this system's point nor the selected libraries kept 99% of exact quality by the held-out bound.
- Separately, at equal settings on the same codes, FAISS and USearch binary HNSW took longer than this walk on sets of 7k to 1M vectors, although on MS MARCO this walk computes slightly more distances than FAISS.
- In the exploratory main study the advantage depended on corpus size and came with higher memory use and build time, and a recall target misjudged retrieval quality in both directions there and on the fresh sets.

> "We therefore suggest comparing vector indexes at a fixed share of exact retrieval quality, chosen on dev data and tested on fresh data, and implementations at equal distance counts before crediting the algorithm with a speed difference."

| Test outcome | Result |
|---|---|
| Faster than dev-fastest, pre-registered | 6 of 6 tests (0.5M–1M vectors) |
| Faster and non-inferior together | 3 of 6 tests, all on MS MARCO |
| CQADupStack non-inferiority | Not established; neither this system nor selected libraries kept 99% of exact quality by the held-out bound |
| Equal-settings walk vs FAISS/USearch binary HNSW | FAISS and USearch took longer on 7k–1M vectors; on MS MARCO this walk computes slightly more distances than FAISS |

## 8.3 Availability

Everything is in the public repository of sweet-search (`https://github.com/mrsladoje/sweet-search`) under `eval/benchmarks/hnsw-rivals/paper`:

- the harness, the adapters, the declared grids, the plans, the frozen operating points, the analysis scripts and five freeze records;
- vectors of every set and model whose source licence allows it (identifiers and the rebuild script for the others, such as the CodeSearchNet functions, whose licences differ per repository), the splits, the ground truth, every held-out record with its retained lists, and the per-job timing files.

| Freeze record | Content |
|---|---|
| `FREEZE.json` | Main study (tag `hnsw-rivals-freeze-2026-10-17-v2`) |
| `REPFREEZE.json` | Replication; plan pushed at commit `32d04b0b` before its first timing job |
| `POSTFREEZE.json`, `MECHFREEZE.json`, `POSTHOCFREEZE.json` | Later diagnostics |

- "Pre-registered" here means a plan fixed with file hashes and pushed before any of its data existed; the push time comes from the authors' own repository log, with no external timestamp.
- One script, `reproduce.sh`, checks each freeze record and rebuilds every number, table and figure of the paper from the released records without rerunning any timing (Appendix B.11).
- The harness, adapters and analysis scripts were written with the help of AI coding assistants (see Acknowledgments); the authors reviewed them, and the adapter tests, quality fixtures and bit-identity checks in the release check them.
- The analysis scripts that produced every number are at commit `789cbd53`; the records are archived on Zenodo (`https://doi.org/10.5281/zenodo.24983322`).

## Declarations

**Author contributions.** Conceptualization, M.S.; methodology, M.S.; software, M.S.; validation, M.S.; formal analysis, M.S.; investigation, M.S.; data curation, M.S.; writing—original draft preparation, M.S.; writing—review and editing, M.S. and M.A.; visualization, M.S.; supervision, M.A. Marko Sladojević performed the full software development and benchmark experiments under the academic supervision of Marko Arsenović.

**Funding.** This research received in-kind and expense support from PanonIT d.o.o., Novi Sad, Serbia, in the form of computing hardware and payment of coding-agent and API usage expenses incurred in software development and benchmark evaluations.

**Acknowledgments.** The authors thank PanonIT d.o.o., Novi Sad, Serbia, for supplying computing hardware and covering the costs of AI-agent use during development and benchmarking. During the preparation of this study they used AI coding assistants (Anthropic Claude Code with Claude Opus models, and OpenAI Codex) to help write the software and the analysis scripts, and Anthropic Claude Opus, OpenAI ChatGPT (GPT-6) and Google Gemini to help draft, review and format the text; all tools were used in their 2026 versions. Every number in the paper is computed from the released raw records by the released scripts. The authors reviewed and edited all output and take full responsibility for the content of this publication.

**Conflicts of interest.** M.S. wrote sweet-ANN, one of the tested systems (Section 1); both authors therefore have an interest in its reported performance. To limit this bias, every system's configuration was selected on dev queries only and frozen with file hashes before any held-out query ran, and the replication was pre-registered before any of its data existed. These steps reduce the bias but cannot remove it. PanonIT d.o.o. provided material and expense support, as disclosed under Funding and Acknowledgments. M.A. holds a management position at PanonIT d.o.o., and M.S. is the son of its founder. The authors declare no other conflicts of interest.

**Covers:** Section 8 Limitations, conclusion and availability (8.1 Limitations, 8.2 Conclusion, 8.3 Availability) and Declarations
