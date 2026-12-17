> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# E Examples of Trajectory Bottlenecks
**In one sentence:** The 38 examples from 36 runs show that coding agents often retrieved relevant material yet failed the actual output contract, a hard speed/quality/resource threshold, their own local measurement, or held-out generalization.
## Key points
- The appendix contains 36 runs spanning 22 tasks; two runs each illustrate two bottlenecks, giving 38 examples in total.
- In layout-page-search, agents returned nine or ten pages for nearly every hidden question even when keeping only the first page raised evidence-set F1 from about 0.24 to 0.53–0.58.
- Finding the right tables or files was not sufficient in several tasks: correct joins, complete evidence passages, and required code lines were frequently missing after successful retrieval.
- Under hard constraints, near-misses scored zero: for example, 18.72× speed with nDCG@10 0.8876 still fell below a 0.8900 minimum, and 18 top-three hits fell one short of a required 19.
- Several local experiments were misleading because of stale outputs, warm caches, leakage, repeated checkpoint selection on the same validation data, annotation-order artifacts, or reading the wrong scoring position.
- Public-to-hidden gaps could be extreme despite perfect public checks: biomedical-graph-retrieval went from exact sets on all 8 public questions to 0 exact matches on 20 hidden queries in one run.
- Timing/local success did not guarantee hidden success: filtered ANN returned all correct neighbors on all 30 hidden queries in two runs, yet most or all exceeded the 15 ms limit.
---
## E.1 Matching the Search Output to the Task

> "These systems found relevant pages, tables, or files. The verifier also checked which pages belonged in the answer, how tables joined, or which passages contained complete evidence."

| Task — agent (steps) | What happened | Exact result |
|---|---|---|
| layout-page-search — DeepSeek V4.1 Flash 1017 / Claude Code (Step 139) | The agent's own public check measured nDCG@10 and Recall@10 rather than set compactness. On 515 hidden questions it returned ten pages 511 times and nine pages four times, although 299 questions needed only one. | Keeping the rankings fixed and returning just the first page raised evidence-set F1 from 0.243 to 0.578. |
| layout-page-search — GPT-6 Luna / Codex CLI (Steps 62, 69) | The agent checked its page ranking and submitted up to ten pages per query. It returned nine or ten pages for every hidden question. | Keeping only its first page raised mean evidence-set F1 from 0.242 to 0.526. |
| layout-page-search — Kimi K3.1 Pro / Claude Code (Steps 128, 129) | Public Recall@10 reached 1.0. The system still returned nine or ten pages for all 515 hidden questions. | Truncating each list to one page raised F1 from 0.244 to 0.555. |
| join-aware-table-retrieval — GPT-6 Astra / Codex CLI (Step 30) | The system retrieved tables and proposed edges between them. | It found the exact table set for five of ten hidden questions, but only three answers also specified the correct joins. |
| join-aware-table-retrieval — Step 5 Preview / Claude Code (Steps 100, 101) | The agent scored tables and join edges separately. All ten hidden plans could be parsed. | Three contained exactly the right tables, but only one connected them correctly. |
| join-aware-table-retrieval — MiMo-V2.6-Pro / Claude Code (Step 81) | The implementation enumerated 3,498 connected five-table plans. | It found the correct set of tables six times on the ten hidden questions; in two of those six cases it joined the tables incorrectly. |
| financial-report-qa — Kimi K3 / Claude Code (Step 106) | The retriever first located a financial report, then selected text windows within it. | It found a correct report for 3,584 hidden queries, but for 1,138 of those the windows did not cover even one complete annotated fact. |
| financial-report-qa — GLM 5.3 / Claude Code (Steps 163, 170) | The agent tuned table-row selection and extended candidate snippets. | It found a correct report for 4,103 queries, yet covered no complete annotated fact on 993 of them; for 51 of those 993, a snippet covered at least half of a fact. |
| long-pdf-evidence-vectorless — DeepSeek V4.1 Flash 1017 / Claude Code (Steps 132, 142) | For a hidden question about a character's decision, the system returned five source sentences describing the decision. | All three grader passes found that they omitted the premise needed to explain why the character made it. |
| code-context-retrieval — Kimi K3 / Claude Code (Steps 79, 87) | The agent tried shortening code windows when local evidence was weak. | It found a correct file on 17 of 20 hidden queries, but for three of those 17 it returned none of the required lines. |

## E.2 Optimizing End-to-End Performance under Constraints

> "The measurements below show which requirement determined the score when a submission met its target for speed, quality, or resource use."

| Task — agent (steps) | What happened | Exact result |
|---|---|---|
| sparse-retrieval-pruning — GPT-6.1 Sol / Codex CLI (Step 107) | The agent submitted a pruned retriever after measuring 0.9071 nDCG@10 on public data. | The verifier measured 18.72× speed and 0.9935 Recall@100, but nDCG@10 was 0.8876, below the 0.8900 quality minimum. |
| filtered-ann-retrieval — Kimi K3 / Claude Code (Steps 95, 96) | A warm unfiltered scan took 26 ms; the agent expected filters to make most requests cheaper. | It returned all ten correct neighbors on all 30 hidden queries, but every query exceeded the 15 ms limit. |
| filtered-ann-retrieval — MiMo-V2.6-Pro / Claude Code (Steps 133, 137) | The agent brought several public queries down to 12–13 ms. | All 30 hidden queries returned the correct ten neighbors, but only four met the 15 ms limit, all with two filter tags. |
| training-error-tracing — GLM 5.3 / Claude Code (Steps 281, 317) | The fast path cost just 12.9% as much as the paired working baseline. Across ten hidden groups, macro precision at ten was 0.940 and the weakest group scored 0.70. | Both values fell below the quality thresholds. |
| lightweight-query-retrieval — GPT-6 Luna / Codex CLI (Step 296) | The CPU retriever finished the verifier's batch in 0.554 s, inside the 0.8 s budget. | Its nDCG@10 was 0.405 against a required 0.45, and the submission scored zero. |
| lightweight-query-retrieval — Kimi K3.1 Pro / Claude Code (Step 277) | Two local batch tests took 0.738 s and 0.702 s. | The submission met the hidden quality target at 0.488 nDCG@10, but its median batch time of 1.100 s exceeded the 0.8 s budget. |
| memory-constrained-dense-retrieval — DeepSeek V4.1 Flash 1017 / Claude Code (Step 97) | The quantized index found the target in the top three on 19 of 20 public queries; in the verifier's selected run it did so on 17 of 20. | The verifier required 19 hits before awarding any speed credit. |
| memory-constrained-dense-retrieval — MiMo-V2.6-Pro / Claude Code (Steps 150, 153) | The final interface found the target for all 20 public examples and returned valid outputs for all 20 hidden queries, with 18 top-three hits. | Missing the quality threshold by one query reduced the reward to zero. |
| incremental-vector-search — GPT-6.1 Terra / Codex CLI (Steps 297, 322) | The agent reported completing both vector workloads locally. All five hidden replays finished with 3,072-dimensional vectors, but three of five exceeded the stage deadline with 1,536 dimensions. | The two workloads together earned 47.48 points. |
| budgeted-bimetric-retrieval — GLM 5.3 / Claude Code (Steps 72, 91) | All 17,260 verifier measurements stayed within the 20-call limit for expensive distance evaluations. In-sample development nDCG@10 was 0.9283 on the 500 training queries. | Held-out mean nDCG@10 fell to 0.8674, below the reference policy's 0.8863, so it scored zero. |

## E.3 Learning from Experimental Feedback

> "Each trace records a measurement the agent used to make a development decision. Several agents caught the problem and repeated the experiment."

| Task — agent (steps) | Flawed or revised measurement | Exact result |
|---|---|---|
| video-moment-search — GLM 5.3 Flash / Claude Code (Steps 168, 172, 173) | A test comparing two ways to select video segments treated time-grid indices as seconds. | Using actual timestamps changed the overlap scores from 0.3184 and 0.3046 to 0.4748 and 0.4203; the same method won, by a different margin. |
| memory-constrained-dense-retrieval — GLM 5.3 / Claude Code (Steps 80, 87, 100) | When the executable was missing, the script still reported 20/20 hits from an old output file. The agent later traced a 33–37 ms timing estimate to a warm file cache. | It retested before choosing the final configuration. |
| sketch-text-search — DeepSeek V4.1 Flash 1017 / Claude Code (Steps 224, 231, 256) | The agent selected fusion weights on an internal holdout, then discovered that queries sharing a target had contributed to its features. | Separating the targets changed the selected weights' nDCG@3 from 0.0921 to 0.0924. |
| multilingual-vector-postprocessing — Kimi K3 / Claude Code (Steps 69, 74) | A gain near 0.007 on one split prompted further checkpoint selection. In a two-fold check, the gain was about 0.001 on one fold and a loss of about 0.003 on the other. | The agent recognized that it had repeatedly selected checkpoints on the same validation data. |
| budgeted-candidate-reranking — Step 5 Preview / Claude Code (Steps 49, 66, 70) | After short snippets scored about 0.63 nDCG in simulation, the agent tried shortening them further. The full pipeline read a document-ID lookup table by list position. | When the agent compared the inputs again, short snippets scored about 0.55 and full text about 0.57. |
| large-scale-formula-retrieval — MiMo-V2.6-Pro / Claude Code (Steps 45, 49, 51) | The agent saw a strong ranking diagnostic even for a query with no relevant candidate retrieved, because tied documents retained their order in an annotation file sorted by relevance. | It revised the check to consider only documents actually retrieved in the top 1,000. |
| decision-model-training — GLM 5.3 / Claude Code (Steps 54, 62, 63) | The agent investigated position encoding, masking, and precision after cached and full inference gave different scores. Aligning the input positions revealed that the test read the wrong scoring position. | It fixed the comparison. |
| layout-page-search — Step 5 Preview / Claude Code (Steps 75, 274) | The agent chose to fill the ten-page allowance to preserve recall and reported public Recall@10 of 0.9667. All 515 hidden outputs contained nine or ten pages. | Keeping just the first page raised evidence-set F1 from 0.237 to 0.559; Recall@10 had given no penalty for surplus pages. |

## E.4 Generalization beyond Public Validation

> "Each example compares a public result recorded during development with the same task metric on held-out queries or groups."

| Task — agent (steps) | Public result | Held-out result |
|---|---|---|
| biomedical-graph-retrieval — Step 5 Preview / Claude Code (Steps 57, 89) | Exact answer sets on all eight public questions; synthetic variants tested within six fixed plan families. | All 20 hidden queries finished on time, yet 17 returned empty sets and none matched the expected answer set. |
| biomedical-graph-retrieval — GLM 5.3 / Claude Code (Steps 47, 66) | Two checks returned exact node sets on all eight public questions. | On 20 hidden questions, six answer sets were exact; all 20 finished within the time limit. |
| negative-constraint-retrieval — GPT-6 Luna / Codex CLI (Steps 49, 63) | Both online and offline paths found the requested document for all ten public queries. | All ten hidden queries finished, but only one returned the requested document. |
| paper-metadata-retrieval — GPT-6 Astra / Codex CLI (Steps 41, 47) | The correct paper was placed first on all three public requests, twice. | All eight hidden requests finished on time; the correct paper was ranked first on two. |
| paper-metadata-retrieval — GPT-6.1 Terra / Codex CLI (Steps 170, 201) | Both online and offline paths passed the same three public requests. | The submission ranked the correct paper first on three of eight hidden requests. |
| join-aware-table-retrieval — MiMo-V2.6-Flash / Claude Code (Steps 70, 75) | The final on-disk implementation passed all ten public questions. | All ten hidden plans could be parsed, but only two named the correct tables and joins. |
| join-aware-table-retrieval — Step 5 Preview / Claude Code (Steps 100, 101) | The agent reported passing all ten public questions after rebuilding. | Only one of the ten valid hidden plans named the correct tables and joins; the same run also illustrates E.1. |
| agentic-search-vectorless — Claude Opus 5.5 / Claude Code (Steps 49, 55) | Gold-evidence Recall@5 was 0.5442 on 20 public questions. | On 20 hidden questions the same metric was 0.325; all 20 query processes exited normally. |
| financial-report-qa — Kimi K3.1 Pro / Claude Code (Steps 121, 129) | All seven annotated evidence spans across five public questions matched at both boundaries; public evidence recall was 1.0 for every question. | Across 4,236 hidden queries, mean evidence recall at five was 0.461. |
| training-error-tracing — GLM 5.3 / Claude Code (Steps 294, 317) | Perfect precision at ten for each of five public groups. | The ten hidden groups averaged 0.940, with a low of 0.70; the final public check had also used a CPU fallback, so the execution path differed between checks. |

**Covers:** Appendix E, Sections E.1–E.4 (chunk pages 36–39): matching search output to the task, optimizing end-to-end performance under constraints, learning from experimental feedback, and generalization beyond public validation.
