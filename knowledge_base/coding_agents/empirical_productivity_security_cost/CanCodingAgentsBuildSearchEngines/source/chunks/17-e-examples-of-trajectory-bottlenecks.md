# **E Examples of Trajectory Bottlenecks**

### **E Examples of Trajectory Bottlenecks**

The following 36 runs span 22 tasks. Two runs illustrate two of the bottlenecks in Section 4.3, giving 38
examples in total. The step numbers link to the public trajectories. Each trial’s verifier tab gives its held-out
results.


**E.1** **Matching the Search Output to the Task**


These systems found relevant pages, tables, or files. The verifier also checked which pages belonged in the
answer, how tables joined, or which passages contained complete evidence.


**layout-page-search** **DeepSeek V4.1 Flash 1017 / Claude Code** **[Step 139](https://search-engine-bench.github.io/leaderboard/trials/layout-page-search-deepseek-v4.1-flash-1017-claude-code-max-f32a80d87b9f/#step-139)**
The agent’s own public check script measured nDCG@10 and Recall@10 rather than set compactness. On 515
hidden questions the system returned ten pages 511 times and nine pages four times, although 299 questions
needed only one. Keeping the rankings fixed and returning just the first page raised evidence-set F1 from
0.243 to 0.578.


**layout-page-search** **GPT-6 Luna / Codex CLI** **[Steps 62, 69](https://search-engine-bench.github.io/leaderboard/trials/layout-page-search-gpt-6-luna-max-7c6df4cfcd7a/#step-62)**
The agent checked its page ranking and submitted up to ten pages per query. It returned nine or ten pages
for every hidden question. Keeping only its first page raised mean evidence-set F1 from 0.242 to 0.526.


**layout-page-search** **Kimi K3.1 Pro / Claude Code** **[Steps 128, 129](https://search-engine-bench.github.io/leaderboard/trials/layout-page-search-kimi-k3.1-pro-claude-code-max-2803e96861a2/#step-128)**
Public Recall@10 reached 1.0. The system still returned nine or ten pages for all 515 hidden questions.
Truncating each list to one page raised F1 from 0.244 to 0.555.


**join-aware-table-retrieval** **GPT-6 Astra / Codex CLI** **[Step 30](https://search-engine-bench.github.io/leaderboard/trials/join-aware-table-retrieval-gpt-6-astra-max-d283966b561d/#step-30)**
The system retrieved tables and proposed edges between them. It found the exact table set for five of ten
hidden questions. Only three answers also specified the correct joins.


**join-aware-table-retrieval** **Step 5 Preview / Claude Code** **[Steps 100, 101](https://search-engine-bench.github.io/leaderboard/trials/join-aware-table-retrieval-step-5-preview-claude-code-max-bbea97df3d6c/#step-100)**
The agent scored tables and join edges separately. All ten hidden plans could be parsed. Three contained
exactly the right tables, but only one connected them correctly.


**join-aware-table-retrieval** **MiMo-V2.6-Pro / Claude Code** **[Step 81](https://search-engine-bench.github.io/leaderboard/trials/join-aware-table-retrieval-mimo-v26-pro-claude-code-openrouter-max-9e79a30a0b28/#step-81)**
The implementation enumerated 3,498 connected five-table plans. It found the correct set of tables six times
on the ten hidden questions. In two of those six cases it joined the tables incorrectly.


**financial-report-qa** **Kimi K3 / Claude Code** **[Step 106](https://search-engine-bench.github.io/leaderboard/trials/financial-report-qa-kimi-k3-claude-code-max-8d3e9d348a0a/#step-106)**
The retriever first located a financial report, then selected text windows within it. It found a correct report
for 3,584 hidden queries. For 1,138 of those, the windows did not cover even one complete annotated fact.


**financial-report-qa** **GLM 5.3 / Claude Code** **[Steps 163, 170](https://search-engine-bench.github.io/leaderboard/trials/financial-report-qa-glm53-tokenplus-zai-official-claude-code-max-95baa30906d9/#step-163)**
The agent tuned table-row selection and extended candidate snippets. It found a correct report for 4,103
queries, yet covered no complete annotated fact on 993 of them. For 51 of those 993, a snippet covered at
least half of a fact.


**long-pdf-evidence-vectorless** **DeepSeek V4.1 Flash 1017 / Claude Code** **[Steps 132, 142](https://search-engine-bench.github.io/leaderboard/trials/long-pdf-evidence-vectorless-deepseek-v4.1-flash-1017-claude-code-max-11d0e7e95c6d/#step-132)**
For a hidden question about a character’s decision, the system returned five source sentences describing the
decision. All three grader passes found that they omitted the premise needed to explain why the character
made it.


**code-context-retrieval** **Kimi K3 / Claude Code** **[Steps 79, 87](https://search-engine-bench.github.io/leaderboard/trials/code-context-retrieval-kimi-k3-claude-code-max-f79ca9287546/#step-79)**
The agent tried shortening code windows when local evidence was weak. It found a correct file on 17 of 20
hidden queries. For three of those 17 it returned none of the required lines.


36

**E.2** **Optimizing End-to-End Performance under Constraints**


The measurements below show which requirement determined the score when a submission met its target for
speed, quality, or resource use.


**sparse-retrieval-pruning** **GPT-6.1 Sol / Codex CLI** **[Step 107](https://search-engine-bench.github.io/leaderboard/trials/sparse-retrieval-pruning-gpt-6.1-sol-max-1ad24ba16953/#step-107)**
The agent submitted a pruned retriever after measuring 0.9071 nDCG@10 on public data. The verifier
measured 18 _._ 72 _×_ speed and 0.9935 Recall@100. Its nDCG@10 was 0.8876, which put the submission below
the 0.8900 quality minimum.


**filtered-ann-retrieval** **Kimi K3 / Claude Code** **[Steps 95, 96](https://search-engine-bench.github.io/leaderboard/trials/filtered-ann-retrieval-kimi-k3-claude-code-max-d5e2b89110a8/#step-95)**
A warm unfiltered scan took 26 ms. The agent expected filters to make most requests cheaper. It returned all
ten correct neighbors on all 30 hidden queries, but every query exceeded the 15 ms limit.


**filtered-ann-retrieval** **MiMo-V2.6-Pro / Claude Code** **[Steps 133, 137](https://search-engine-bench.github.io/leaderboard/trials/filtered-ann-retrieval-mimo-v26-pro-claude-code-openrouter-max-22d0d9d18ba6/#step-133)**
The agent brought several public queries down to 12–13 ms. All 30 hidden queries returned the correct ten
neighbors. Only four met the 15 ms limit, all with two filter tags.


**training-error-tracing** **GLM 5.3 / Claude Code** **[Steps 281, 317](https://search-engine-bench.github.io/leaderboard/trials/training-error-tracing-glm53-tokenplus-zai-official-claude-code-max-c9bee67cdc42/#step-281)**
The fast path cost just 12.9% as much as the paired working baseline. Across ten hidden groups, macro
precision at ten was 0.940 and the weakest group scored 0.70. Both values fell below the quality thresholds.


**lightweight-query-retrieval** **GPT-6 Luna / Codex CLI** **[Step 296](https://search-engine-bench.github.io/leaderboard/trials/lightweight-query-retrieval-gpt-6-luna-max-105fdaaf7456/#step-296)**
The CPU retriever finished the verifier’s batch in 0.554 s, inside the 0.8 s budget. Its nDCG@10 was 0.405
against a required 0.45, and the submission scored zero.


**lightweight-query-retrieval** **Kimi K3.1 Pro / Claude Code** **[Step 277](https://search-engine-bench.github.io/leaderboard/trials/lightweight-query-retrieval-kimi-k3.1-pro-claude-code-max-bc5f54f4e0fa/#step-277)**
Two local batch tests took 0.738 and 0.702 s. This submission met the quality target on hidden queries at
0.488 nDCG@10, but its median batch time of 1.100 s exceeded the 0.8 s budget.


**memory-constrained-dense-retrieval** **DeepSeek V4.1 Flash 1017 / Claude Code** **[Step 97](https://search-engine-bench.github.io/leaderboard/trials/memory-constrained-dense-retrieval-deepseek-v4.1-flash-1017-claude-code-max-0b905246d16f/#step-97)**
The quantized index found the target in the top three on 19 of 20 public queries. In the verifier’s selected run
it did so on 17 of 20. The verifier required 19 hits before it awarded any speed credit.


**memory-constrained-dense-retrieval** **MiMo-V2.6-Pro / Claude Code** **[Steps 150, 153](https://search-engine-bench.github.io/leaderboard/trials/memory-constrained-dense-retrieval-mimo-v26-pro-claude-code-openrouter-max-914ada4cfc70/#step-150)**
The final interface found the target for all 20 public examples. It returned valid outputs for all 20 hidden
queries, with 18 top-three hits. Missing the quality threshold by one query reduced the reward to zero.


**incremental-vector-search** **GPT-6.1 Terra / Codex CLI** **[Steps 297, 322](https://search-engine-bench.github.io/leaderboard/trials/incremental-vector-search-gpt-6.1-terra-max-dc786fc87c13/#step-297)**
The agent reported completing both vector workloads locally. All five hidden replays finished with 3,072dimensional vectors, but three of five exceeded the stage deadline with 1,536 dimensions. The two workloads
together earned 47.48 points.


**budgeted-bimetric-retrieval** **GLM 5.3 / Claude Code** **[Steps 72, 91](https://search-engine-bench.github.io/leaderboard/trials/budgeted-bimetric-retrieval-glm53-tokenplus-zai-official-claude-code-max-05da8328142b/#step-72)**
All 17,260 verifier measurements stayed within the 20-call limit for expensive distance evaluations. Despite
an in-sample development nDCG@10 of 0.9283 on the 500 training queries, held-out mean nDCG@10 fell to
0.8674, below the reference policy’s 0.8863, so it scored zero.


37

**E.3** **Learning from Experimental Feedback**


Each trace records a measurement the agent used to make a development decision. Several agents caught the
problem and repeated the experiment.


**video-moment-search** **GLM 5.3 Flash / Claude Code** **[Steps 168, 172, 173](https://search-engine-bench.github.io/leaderboard/trials/video-moment-search-glm53-flash-tokenplus-zai-official-claude-code-max-40c99906fc66/#step-168)**
A test comparing two ways to select video segments treated time-grid indices as seconds. Using actual
timestamps changed the overlap scores from 0.3184 and 0.3046 to 0.4748 and 0.4203. The same method won,
by a different margin.


**memory-constrained-dense-retrieval** **GLM 5.3 / Claude Code** **[Steps 80, 87, 100](https://search-engine-bench.github.io/leaderboard/trials/memory-constrained-dense-retrieval-glm53-tokenplus-zai-official-claude-code-max-77c57d6557c7/#step-80)**
When the executable was missing, the script still reported 20/20 hits from an old output file. The agent later

traced a 33–37 ms timing estimate to a warm file cache. It retested before choosing the final configuration.


**sketch-text-search** **DeepSeek V4.1 Flash 1017 / Claude Code** **[Steps 224, 231, 256](https://search-engine-bench.github.io/leaderboard/trials/sketch-text-search-deepseek-v4.1-flash-1017-claude-code-max-a8710d730bed/#step-224)**
The agent selected fusion weights on an internal holdout, then discovered that queries sharing a target had
contributed to its features. Separating the targets changed the selected weights’ nDCG@3 from 0.0921 to
0.0924.


**multilingual-vector-postprocessing** **Kimi K3 / Claude Code** **[Steps 69, 74](https://search-engine-bench.github.io/leaderboard/trials/multilingual-vector-postprocessing-kimi-k3-claude-code-max-d6961d4e8ca4/#step-69)**
A gain near 0.007 on one split prompted further checkpoint selection. In a two-fold check, the gain was about
0.001 on one fold and a loss of about 0.003 on the other. The agent recognized that it had repeatedly selected
checkpoints on the same validation data.


**budgeted-candidate-reranking** **Step 5 Preview / Claude Code** **[Steps 49, 66, 70](https://search-engine-bench.github.io/leaderboard/trials/budgeted-candidate-reranking-step-5-preview-claude-code-max-20c73912762b/#step-49)**
After short snippets scored about 0.63 nDCG in simulation, the agent tried shortening them further. The full
pipeline read a document-ID lookup table by list position. When the agent compared the inputs again, short
snippets scored about 0.55 and full text about 0.57.


**large-scale-formula-retrieval** **MiMo-V2.6-Pro / Claude Code** **[Steps 45, 49, 51](https://search-engine-bench.github.io/leaderboard/trials/large-scale-formula-retrieval-mimo-v26-pro-claude-code-openrouter-max-5bf12b96a3ff/#step-45)**
The agent saw a strong ranking diagnostic even for a query with no relevant candidate retrieved. Tied
documents retained their order in an annotation file sorted by relevance. It revised the check to consider only
documents actually retrieved in the top 1,000.


**decision-model-training** **GLM 5.3 / Claude Code** **[Steps 54, 62, 63](https://search-engine-bench.github.io/leaderboard/trials/decision-model-training-glm53-tokenplus-zai-official-claude-code-max-402b762c2ea5/#step-54)**
The agent investigated position encoding, masking, and precision after cached and full inference gave different
scores. Aligning the input positions revealed that the test read the wrong scoring position. It fixed the
comparison.


**layout-page-search** **Step 5 Preview / Claude Code** **[Steps 75, 274](https://search-engine-bench.github.io/leaderboard/trials/layout-page-search-step-5-preview-claude-code-max-ea3ae528e2a7/#step-75)**
The agent chose to fill the ten-page allowance to preserve recall and reported public Recall@10 of 0.9667. All
515 hidden outputs contained nine or ten pages. Keeping just the first page raised evidence-set F1 from 0.237
to 0.559. Recall@10 had given no penalty for surplus pages.


38

**E.4** **Generalization beyond Public Validation**


Each example compares a public result recorded during development with the same task metric on held-out
queries or groups.


**biomedical-graph-retrieval** **Step 5 Preview / Claude Code** **[Steps 57, 89](https://search-engine-bench.github.io/leaderboard/trials/biomedical-graph-retrieval-step-5-preview-claude-code-max-b8f02e39d7a7/#step-57)**
The agent reported exact answer sets on all eight public questions and tested synthetic variants within six
fixed plan families. All 20 hidden queries finished on time, yet 17 returned empty sets and none matched the
expected answer set.


**biomedical-graph-retrieval** **GLM 5.3 / Claude Code** **[Steps 47, 66](https://search-engine-bench.github.io/leaderboard/trials/biomedical-graph-retrieval-glm53-tokenplus-zai-official-claude-code-max-51a7274264b0/#step-47)**
Two checks returned exact node sets on all eight public questions. On 20 hidden questions, six answer sets
were exact. All 20 queries finished within the time limit.


**negative-constraint-retrieval** **GPT-6 Luna / Codex CLI** **[Steps 49, 63](https://search-engine-bench.github.io/leaderboard/trials/negative-constraint-retrieval-gpt-6-luna-max-d901fde8aaf9/#step-49)**
The online and offline paths both found the requested document for all ten public queries. All ten hidden
queries finished, but only one returned the requested document.


**paper-metadata-retrieval** **GPT-6 Astra / Codex CLI** **[Steps 41, 47](https://search-engine-bench.github.io/leaderboard/trials/paper-metadata-retrieval-gpt-6-astra-max-3378e6f8ed12/#step-41)**
The agent twice placed the correct paper first on all three public requests. All eight hidden requests finished
on time. It ranked the correct paper first on two.


**paper-metadata-retrieval** **GPT-6.1 Terra / Codex CLI** **[Steps 170, 201](https://search-engine-bench.github.io/leaderboard/trials/paper-metadata-retrieval-gpt-6.1-terra-max-8be394524ede/#step-170)**
Both the online and offline paths passed the same three public requests. The submission ranked the correct
paper first on three of eight hidden requests.


**join-aware-table-retrieval** **MiMo-V2.6-Flash / Claude Code** **[Steps 70, 75](https://search-engine-bench.github.io/leaderboard/trials/join-aware-table-retrieval-mimo-v26-flash-claude-code-openrouter-max-e61a32aa9d64/#step-70)**
The final on-disk implementation passed all ten public questions. All ten hidden plans could be parsed, but
only two named the correct tables and joins.


**join-aware-table-retrieval** **Step 5 Preview / Claude Code** **[Steps 100, 101](https://search-engine-bench.github.io/leaderboard/trials/join-aware-table-retrieval-step-5-preview-claude-code-max-bbea97df3d6c/#step-100)**
The agent reported passing all ten public questions after rebuilding. Only one of the ten valid hidden plans
named the correct tables and joins. The same run illustrates the distinction between retrieving tables and
connecting them in Section E.1.


**agentic-search-vectorless** **Claude Opus 5.5 / Claude Code** **[Steps 49, 55](https://search-engine-bench.github.io/leaderboard/trials/agentic-search-vectorless-claude-opus-5.5-claude-code-max-b86d26efb97d/#step-49)**
The complete retrieval pipeline reached gold-evidence Recall@5 of 0.5442 on 20 public questions. On 20
hidden questions the same metric was 0.325. All 20 query processes exited normally.


**financial-report-qa** **Kimi K3.1 Pro / Claude Code** **[Steps 121, 129](https://search-engine-bench.github.io/leaderboard/trials/financial-report-qa-kimi-k3.1-pro-claude-code-max-29290b4669d3/#step-121)**
All seven annotated evidence spans across five public questions matched at both boundaries. The corresponding
public evidence recall was 1.0 for every question. Across 4,236 hidden queries, mean evidence recall at five
was 0.461.


**training-error-tracing** **GLM 5.3 / Claude Code** **[Steps 294, 317](https://search-engine-bench.github.io/leaderboard/trials/training-error-tracing-glm53-tokenplus-zai-official-claude-code-max-c9bee67cdc42/#step-294)**
The agent recorded perfect precision at ten for each of five public groups. The ten hidden groups averaged
0.940, with a low of 0.70. Its final public check had used a CPU fallback, so the execution path also differed
between the checks.


39
