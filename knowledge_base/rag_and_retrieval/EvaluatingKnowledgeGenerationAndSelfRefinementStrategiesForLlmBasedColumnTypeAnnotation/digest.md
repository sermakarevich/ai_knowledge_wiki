> [[index|Wiki]] | [[summary|Summary]]
# Evaluating Knowledge Generation and Self-Refinement Strategies for LLM-based Column Type Annotation — Digest
## 1. [[wiki/01-overview-and-contributions|Overview and Contributions]]
**In one sentence:** This paper experimentally compares knowledge-generation and self-refinement strategies for LLM-based column type annotation, evaluating effectiveness (F1) versus efficiency (token usage and cost).
## Key points
- Column type annotation (CTA) means linking table columns to semantic types from a pre-defined vocabulary based on the entities contained in the column, as a pre-processing step for indexing data lakes for rich data search.
- The strategies compared include using LLMs to generate term definitions, error-based refinement of term definitions, self-correction, and fine-tuning using examples and term definitions.
- Evaluation is along two dimensions: effectiveness measured as F1 performance and efficiency measured in terms of token usage and cost.
- Using training data to generate label definitions outperforms using the same data as demonstrations for in-context learning for two out of three datasets using OpenAI models.
- Refining label definitions with LLMs brings an average increase of 3.9% F1 in 10 out of 12 setups compared to non-refined definitions.
- Combining fine-tuned models with self-refined term definitions gives the overall highest performance, outperforming zero-shot prompting fine-tuned models by at least 3% in F1 score.
- Cost analysis shows self-refinement via prompting is more cost efficient for use cases requiring smaller amounts of tables while fine-tuning is more efficient for large amounts of tables at similar F1 score.
## 2. [[wiki/02-cta-pipeline-first-step|CTA two-step pipeline and experimental scope]]
**In one sentence:** The paper tests a two-step CTA pipeline in which a first LLM annotates test-set columns and a second reviewer LLM corrects those annotations, evaluated under low-data, no-metadata conditions across three datasets and four LLMs.
## Key points
- First step annotates columns of the test set with an LLM; second step initializes an LLM as a reviewer to review and correct the first model's annotations.
- Focus is fine-tuning LLMs specifically for the CTA task, unlike prior work [29, 52] focused on generic models for multiple table-related tasks.
- Assumes low amounts of training data and no table metadata such as headers or table captions, motivated by expensive labeled data and missing metadata.
- Uses three datasets covering different topical domains and both multi-class and multi-label CTA: Limaye [30], WikiTURL [12], and SOTAB V2 [27].
- Subsamples and restricts examples per label for WikiTURL and SOTAB V2 because the original training sets include more than 40,000 tables.
- Evaluates four LLMs: Llama-3.1-8B-4-bit, Llama-3.1-70B-4-bit, gpt-4o-mini-2024-07-18, and gpt-4o-2024-03-15.
- Paper roadmap spans baselines (Section 4), knowledge/self-refine definitions (Section 5), two-step self-correction (Section 6), and fine-tuning setups (Section 7).
## 3. [[wiki/03-feature-engineering-from-statistics|Feature engineering to LLM-based CTA, prompting techniques, and experimental setup]]
**In one sentence:** The chunk surveys feature/PLM-based CTA (statistical and character-level features, BERT systems like SeLab, Doduo, TorchicTab, Pythagoras/SAND), LLM-based CTA systems (Chorus, ArcheType, RACOON, Table-GPT, TableLlama, Jellyfish), knowledge-generation and self-correction prompting findings, and the Section 3 experimental setup with three datasets (SOTAB V2, WikiTURL, Limaye) and Table 1 statistics.
## Key points
- Prior CTA work used engineering to construct features from statistical and character-level column values information before Transformer/PLM methods took over.
- SeLab [44] fine-tunes BERT [14] treating a column as a sequence, while Doduo [43] fine-tunes BERT with multi-task learning for CTA and CPA and serializes a whole table.
- TorchicTab [11] builds on Doduo to include non-labeled columns as context and handle wide tables, while Pythagoras [28] and SAND [42] focus CTA performance on numerical columns.
- LLM-based CTA spans Chorus [24] "anchoring" with nearest-neighbor remapping of out-of-vocabulary answers, ArcheType [16] zero-shot plus Llama-7B fine-tuning with its own OOV remapping, RACOON [48] KG retrieval augmentation, and generalist/specialist fine-tuning (Table-GPT [29], TableLlama [54], Jellyfish [52], Table-specialist [50]).
- Knowledge-generation prompting (Liu et al. [32]) uses two steps — T5/GPT-3 generate knowledge with demonstrations, then prompts are augmented — while self-correction/self-refinement results are mixed: gains on sentiment reversal, dialogue, code optimization/readability [34] and math via REFINER critic feedback [39], but no gain on math reasoning [34], inconsistency across datasets [18, 37], extra cost of multiple prompts, and suspicion that gains came from non-optimal first-run prompts.
- This paper differs by investigating knowledge generation prompting and self-refinement strategies in both non-fine-tuning and fine-tuning scenarios, focused on improving CTA rather than generalization.
- Experiments use SOTAB V2 CTA (44,268 websites, 17 domains, 40,000+ training tables), WikiTURL from WikiTables [3] annotated with Freebase [4], and Limaye [30] from Wikipedia annotated with DBpedia [1] by Efthymiou et al. [15], with down-sampled -ds variants at 20 columns per label (698 SOTAB V2-ds and 809 WikiTURL-ds training tables).
## 4. [[wiki/04-models-and-experimental-setup|Models and Experimental Setup]]
**In one sentence:** The study tests four LLMs (Llama-3.1-8B, Llama-3.1-70B, gpt-4o-mini, gpt-4o) under markdown-serialized prompts with fixed decoding temperatures and Micro-F1/Hamming evaluation, establishing zero-shot, few-shot, and self-consistency baselines.
## Key points
- Four models are tested: Llama-3.1-8B-4-bit, Llama-3.1-70B-4-bit, gpt-4o-mini-2024-07-18, and gpt-4o-2024-03-15, shortened to Llama-8B, Llama-70B, gpt-mini, and gpt-4o, with gpt-4o-2024-08-06 used for fine-tuning experiments.
- Open-source fine-tuning uses Unsloth and Huggingface libraries while OpenAI models use the Langchain library.
- Decoding randomness is minimized by setting temperature to 0 for OpenAI models and 0.001 for Llama-3.1 models.
- Prompts serialize tables in markdown format, include only the first five rows, cap table cells at 20 words, and replace column names with "Column 1", "Column 2", etc. in WikiTURL and Limaye to simulate missing metadata.
- Context (non-annotated) columns are included where available (Limaye, SOTAB V2), but classification is requested only for test-set columns.
- SOTAB V2 is treated as multi-class with class imbalance and evaluated with Micro-F1, while WikiTables-TURL and Limaye are multi-label with imbalance and add the Hamming score; out-of-vocabulary answers are counted as errors, not remapped.
- Open-source models are run 3 times (and fine-tuned with 3 seeds) with averaged metrics, and precision/recall for all experiments are reported in the GitHub repository.
- Baselines are zero-shot prompting, few-shot prompting with 5 demonstrations retrieved by text-embedding-3-small cosine similarity, and self-consistency via 3 runs at temperatures 0, 0.5, 0.7 with majority voting; Llama prompts omit task instructions because instructions harmed their performance.
## 5. [[wiki/05-label-hierarchy-and-manual-mapping|Label Hierarchy, Few-Shot Behavior, Errors, and Costs]]
**In one sentence:** Manually constructed label-hierarchy info substantially boosts zero-shot F1, five-shot demonstrations help mainly Limaye and the smaller Llama-8B model due to higher demonstration similarity, errors are long-tail with a Photograph/URL confusion limiting few-shot gains to 0.9% F1 on SOTAB V2, and self-consistency and 5-shot prompting multiply token usage and cost for little F1 improvement.
## Key points
- Adding manually constructed hierarchy information without using ground truth (denoted `-hier`) increases F1 by 3.3–16.8% in the zero-shot setting for all models, with larger increases (>10% F1) for Llama-8B and gpt-4o.
- In the few-shot case the hierarchy benefit shrinks to an additional 1.3–3.2% F1.
- In SOTAB V2 and WikiTURL, 5 demonstrations improve the smaller Llama-8B model over zero-shot, but for larger models F1 is either similar or less than zero-shot; in Limaye, 5-shot raises F1 to around 90% in all cases.
- The different few-shot behavior is attributed to demonstration similarity: average cosine similarity of test tables to the 5 selected demonstrations is 0.755 in Limaye versus 0.654 in SOTAB V2 and 0.648 in WikiTURL.
- Self-consistency prompting gives similar results to zero-shot prompting in most cases, but requires 3 runs so inference tokens are 3 times higher.
- Error analysis on SOTAB V2 for gpt-4o shows a long-tail distribution where 90% of labels have 5 or fewer errors; 10 of 50 labels have >5 errors in zero-shot, falling to 6 labels in few-shot, with 7 of 10 improved by five-shot prompting.
- The Photograph label increases from 1 to 14 errors (+13) in the five-shot scenario because embedding-based retrieval picked URL columns instead of Photograph columns, confusing URL-image columns with the URL label and leaving the final zero-shot vs few-shot gap at only 0.9% F1.
- For gpt-4o, 5-shot token usage rises by at least 1.3 times while F1 shows only small increases/decreases in two of three datasets for larger models, and self-consistency is inefficient in both cost and F1.
## 6. [[wiki/06-definition-generation-and-refinement|Definition Generation and Refinement]]
**In one sentence:** The paper generates three kinds of label definitions — initial (background knowledge), demonstration-based (3 training examples per label), and error-based comparative (tips to distinguish confused labels) — plus error-based self-refinement of demonstration definitions using validation-set false positives/negatives, generated with gpt-4o-2024-03-15 and injected into zero-shot CTA prompts.
## Key points
- Initial definitions are generated by prompting the LLM to define each label in the label set, capturing only pre-training background knowledge (e.g., prompt for "BookName" in Figure 3 first part, with system message task description + human message asking for the definition).
- Demonstration definitions fit labels to dataset-specific meaning by showing 3 random training-set demonstrations per label and asking for a definition based on them (Figure 3 second part, same system message + human message asking for definition from demonstrations).
- Error-based comparative definitions target semantically close labels via a 3-step process: (i) classify validation set with zero-shot prompting, (ii) extract wrongly annotated columns grouped under correct label, (iii) feed false positives/false negatives plus 3 random training demonstrations per label and ask for tips to distinguish the confused labels (e.g., Review vs RecipeDescription).
- Error-based refinement self-refines demonstration definitions in 3 steps: (i) classify validation set with prompts augmented with demonstration definitions, (ii) extract per-label errors, (iii) show the LLM false positives/negatives, 3 random training demonstrations, and the existing demonstration definition and ask it to update the definition (example for "BookDescription" in Figure 4).
- Generation and refinement use the gpt-4o-2024-03-15 model; testing adds definitions to zero-shot prompts in the task description after the label set.
- Prompt size handling differs by model family: OpenAI models include all definitions, while the two Llama models include only the 10 most similar definitions per test table by cosine similarity between text-embedding-3-small embeddings of definitions and test tables without ground truth, after initial experiments showed including all definitions damaged Llama CTA performance.
- On SOTAB V2 micro-F1, refined definitions are best for all four models (Ll-8B 59.8, Ll-70B 72.0, gpt-mini 75.1, gpt-4o 85.4) vs 0-shot baselines (56.0, 67.4, 69.4, 80.9); on Limaye refined is also best (79.1, 84.9, 80.2, 88.4) vs 0-shot (66.0, 76.7, 76.5, 82.6).
## 7. [[wiki/07-definition-examples-initial-vs-refined|Definition Examples: Initial vs Refined (Figure 5)]]
**In one sentence:** Figure 5 contrasts initial, refined, and comparative definitions for the label "Review", showing how refined definitions add mentions of other labels and demonstration definitions fit to SOTAB V2 domains, while early results show background-only definitions harm performance and demonstration/refined definitions improve F1.
## Key points
- Figure 5 compares initial, refined, and comparative definitions for the label "Review".
- Both initial and refined definitions contain a descriptive sentence about the term, while the comparative definition is based mostly on keywords and what column values should contain to be annotated with the label Review.
- Refined definitions mention other labels, as seen in the last sentence of the definition, while comparative definitions include a more detailed analysis of two labels.
- The initial definition gives a general overview of the meaning of the term review, while demonstration definitions are fitted to the training set, with mentioned domains books and products being domains in the SOTAB V2 dataset.
- All generated definitions are made available in the authors' repository.
- Definitions generated only from the model's background knowledge harm performance of all tested models in three datasets when compared to zero-shot.
- Including demonstration definitions increases F1 by an average of 2.4% in 11 out of 12 setups versus 0-shot (smallest: 0.1% for Limaye with Llama-8B; largest: 4.2% for gpt-4o Limaye), and refined definitions add an average 3.9% over demonstration definitions in 10 out of 12 cases, reaching the highest F1 in 10 out of 12 cases with at least 2.4% gain over zero-shot.
## 8. [[wiki/08-sotab-v2-label-results|SOTAB V2 Per-Label Results (Table 7)]]
**In one sentence:** For gpt-4o on SOTAB V2, error-based refined definitions lower errors in 8 of 10 high-error labels and raise F1 by 4.5% over zero-shot prompting.
## Key points
- In zero-shot prompting gpt-4o has 10 SOTAB V2 labels with more than 5 errors, and this count drops to 7 labels when refined definitions are added to the prompt.
- Refined definitions decrease errors in 8 out of 10 high-error labels, and these decreases contribute to a 4.5% F1 increase over zero-shot prompting.
- The largest error drops are Mass (25 to 11, Δ −14), ItemList (10 to 1, Δ −9), uniText (7 to 1, Δ −6), and QuantitativeValue (6 to 2, Δ −4).
- Two high-error labels get worse with refined definitions: Number (13 to 14, Δ +1) and Time (10 to 13, Δ +3).
- Smaller improvements are Distance (20 to 17, Δ −3), weight (11 to 10, Δ −1), Energy (9 to 8, Δ −1), and ProductModel (7 to 6, Δ −1).
- For SOTAB V2 and WikiTURL with larger models gpt-mini and gpt-4o, generating demonstration definitions from demonstrations is more beneficial than using those demonstrations in few-shot prompting, with +0.8–9.5% F1, while refined definitions add at least +3.6% over few-shot prompting (Δ5-shot).
- For WikiTURL, adding definitions makes the model more reluctant to predict multiple labels per column, raising precision and giving a 4.9% Hamming Score increase over zero-shot; 4 of the 5 highest-error labels improve by at least 8 errors with refined definitions.
## 9. [[wiki/09-comparative-definitions-analysis|Comparative Definitions and Self-Correction]]
**In one sentence:** A two-step self-correction pipeline feeds the first-step classification plus selected comparative definitions to a reviewer model, which does not improve Llama and gpt-mini but lifts gpt-4o by at least 1.7% F1 on Limaye and SOTAB when paired with demonstration definitions, at higher per-column cost than one-step zero-shot prompting.
## Key points
- The reviewer prompt passes the task description and format instructions in the system message, then the label set, the input test table, and the step-one classification response, and asks for a review in the following human message.
- Three reviewer scenarios are tested: (i) zero-shot with label set plus table plus zero-shot classification, (ii) knowledge prompting adding demonstration definitions plus that setup's classification, (iii) knowledge prompting adding selected comparative definitions instead.
- Selected comparative definitions are chosen from the first model's classification response, e.g. tips distinguishing "ProductDescription" from labels the first model could have confused it with.
- Self-correction generally does not improve one-step CTA on the Llama models and gpt-mini, but on gpt-4o it increases F1 by at least 1.7% on Limaye and SOTAB when paired with demonstration definitions.
- Token-wise, selective comparative definitions are cheaper than demonstration definitions: for gpt-4o self-correction the Cost/Column is $0.004 vs $0.012 on SOTAB V2, $0.005 vs $0.02 on WikiTURL, and $0.001 vs $0.009 on Limaye.
- Zero-shot self-correction costs more per column than one-step zero-shot prompting ($0.003 vs $0.004 on SOTAB V2, $0.004 vs $0.005 on WikiTURL, $0.001 vs $0.001 tied on Limaye) because the reviewer explains its changes, with similar F1 to self-consistency.
- Fine-tuning compares simple CTA-only tuning (target `{column_name: label}`) against tuning with definitions (target `{column_name: [label, explanation]}` with prefix "Label [label] is correct because the term [label definition]") and multi-task tuning (698 CTA tables + 50 definition generations = 748 examples for SOTAB V2).
## 10. [[wiki/10-model-comparison-sotab-wikiturl|Model Comparison across SOTAB V2 and WikiTURL (Llama-8B/70B, GPT-mini)]]
**In one sentence:** Fine-tuning brings large F1 gains on SOTAB V2 and WikiTURL (up to +32.3%), multi-task sets add ~2% for Llama models, and error-based comparative/refined definitions further lift the large gpt-4o model by at least 3% while mostly not helping smaller already fine-tuned models.
## Key points
- Fine-tuning all models and testing with zero-shot prompting raises F1 by +6.3% to +32.3% across both datasets, with the largest gains (>20%) on the Llama-8B model on both datasets.
- On WikiTURL with gpt-4o, fine-tuning improves F1 by only +1.1%, attributed in the chunk to the multi-label problem where training-set label combinations differ from the test set.
- For Llama models, multi-task fine-tuning adds on average ~2% F1 over simple fine-tuning on both datasets (e.g., SOTAB V2 Ll-70B 86.4 → 87.8; WikiTURL Ll-70B 64.3 → 66.4).
- Using definitions as explanations in the fine-tuning-with-definitions set hurts performance versus simple fine-tuning (e.g., SOTAB V2 Ll-8B 77.9 → 71.4; Ll-70B 86.4 → 85.4).
- Fine-tuning gpt-mini on the multi-task set does not improve and can harm performance, as seen on WikiTURL, so only simple fine-tuning is run with the large gpt-4o model.
- Knowledge prompting on the best fine-tuned model helps the large gpt-4o model by at least 3% F1 on both datasets with error-based comparative and refined definitions (SOTAB V2 87.8 → 90.0/91.8; WikiTURL 71.1 → 74.1/74.0).
- The same additional definitions mostly do not change smaller fine-tuned models, interpreted as the models having already gained vocabulary knowledge from fine-tuning — except small fine-tuned 8B on WikiTURL with comparative definitions (62.5 → 70.1 F1), matching simple fine-tuned gpt-4o performance.
## 11. [[wiki/11-detailed-label-results-table-12|Detailed Label Results (Table 12): SOTAB V2 Errors, Cost Analysis, and Conclusions]]
**In one sentence:** Refined definitions cut errors on the worst SOTAB V2 labels to reach 91.8% F1, and cost analysis shows refined knowledge prompting is cheaper in total for small datasets while fine-tuned 0-shot is cheaper per column and wins at scale.
## Key points
- Table 12 on fine-tuned gpt-4o shows Duration errors fall from 21 to 0 (Δ −21), the largest drop among labels with more than 5 errors.
- Identifier falls from 11 to 8 (Δ −4), weight from 13 to 11 (Δ −2), and unitCode from 9 to 8 (Δ −1), while QuantitativeValue is flat at 10 to 10 (Δ 0).
- The error reductions bring a 4% increase on SOTAB V2 to 91.8% F1, with fewer false positives because refined definitions make the model predict fewer labels per column.
- On WikiTURL the same pattern yields a 2.9% increase in Hamming Score and in F1 score, and all of the top-6 most-error labels improve with refined definitions.
- Table 13 Cost/Column is $0.002 for fine-tuned 0-shot on both datasets versus $0.007 (refined) and $0.009 (comparative) on SOTAB V2, and $0.020 (refined) and $0.023 (comparative) on WikiTURL.
- Knowledge prompting with refined definitions has lower total cost than the fine-tuning scenario for SOTAB V2 and WikiTURL, but fine-tuned 0-shot becomes cheaper when a dataset exceeds 94009 columns.
- The highest F1 in the fine-tuning scenario for both datasets comes from testing fine-tuned models with error-based definitions-augmented prompts, with refined definitions the most efficient token-wise and performance-wise versus comparative definitions.
## 12. [[wiki/12-artifacts-and-related-work|Artifacts and Related-Work Citations]]
**In one sentence:** This chunk releases the paper's code, prompts, data, and LLM-generated definitions/responses in a named GitHub folder and lists references [1]–[46] covering prior CTA, table-understanding, and LLM self-refinement work.
## Key points
- Section 9 states the authors make code, prompts, data, generated definitions, and LLM responses available in their GitHub repository.
- The repository footnote gives the base URL as `https://github.com/wbsg-uni-mannheim/TabAnnGPT`.
- The artifacts are located in the folder named "KnowledgeSelfRefinementForCTA".
- The chunk enumerates references [1] through [46], spanning DBpedia, Freebase, table annotation systems, and LLM methods.
- Cited CTA/table prior work includes Sherlock [19], TABBIE [20], TURL [12], Table-GPT [29], CHORUS [24], SANTOS [25], and SOTAB [27].
- Cited LLM/self-correction prior work includes Self-Refine [34], instruction induction [17], self-repair [37], self-correction surveys [38], and generated knowledge prompting [32].
## 13. [[wiki/13-references-tail|References Tail — Zhang, Suhara, and Remaining Citations [47]–[54]]]
**In one sentence:** This chunk is the paper's closing references tail listing entries [47]–[54] on self-consistency, RACOON, entity linking, table-LLM specialists, SATO, Jellyfish, web-table surveys, and TableLlama.
## Key points
- Entry [47] cites Xuezhi Wang, Jason Wei, Dale Schuurmans, Quoc V Le, et al. (2023) on self-consistency improving chain-of-thought reasoning, published at ICLR (The Eleventh International Conference on Learning Representations).
- Entry [48] cites Lindsey Linxi Wei, Guorui Xiao, and Magdalena Balazinska (2024) for RACOON, an LLM-based retrieval-augmented column type annotation framework with a knowledge graph, at the NeurIPS 2024 Third Table Representation Learning Workshop.
- Entry [49] cites Tianxing Wu, Shengjia Yan, Zhixin Piao, Liang Xu, Ruiming Wang, and Guilin Qi (2016) on entity linking in web tables with multiple linked knowledge bases, from JIST 2016 (Springer, pp. 239–253).
- Entry [50] cites Junjie Xing, Yeye He, Mengyu Zhou, Haoyu Dong, Shi Han, et al. (2024) for Table-LLM-Specialist using iterative generator-validator fine-tuning, as arXiv:2410.12164.
- Entry [51] cites Dan Zhang, Yoshihiko Suhara, Jinfeng Li, Madelon Hulsebos, Çağatay Demiralp, and Wang-Chiew Tan (2020) for SATO on contextual semantic type detection in tables, in VLDB vol. 13 no. 12 (July 2020), pp. 1835–1848.
- Entry [52] cites Haochen Zhang, Yuyang Dong, Chuan Xiao, and Masafumi Oyamada (2023) for Jellyfish, a large language model for data preprocessing, as arXiv:2312.01678.
- Entry [53] cites Shuo Zhang and Krisztian Balog (2020) for a survey on web table extraction, retrieval, and augmentation, in ACM TIST vol. 11 no. 2, pp. 1–35.
- Entry [54] cites Tianshu Zhang, Xiang Yue, Yifei Li, and Huan Sun (2024) for TableLlama toward open large generalist models for tables, in NAACL 2024 proceedings, pp. 6024–6044.
## The argument in five moves
1. CTA is framed as vocabulary-grounded pre-processing for data-lake search under low-data, no-metadata conditions, with a two-step annotate-then-review pipeline tested on Limaye, WikiTURL, and SOTAB V2 across Llama-8B/70B and gpt-mini/gpt-4o.
2. Baselines show zero-shot, few-shot with embedding-retrieved demonstrations, self-consistency, and manual hierarchy behave model- and dataset-dependently, with few-shot helping mainly Limaye and small models while multiplying tokens and cost.
3. Knowledge prompting replaces raw demonstrations with generated label definitions, where background-only definitions harm F1 but demonstration-grounded definitions gain ~2.4% and validation-error self-refinement adds ~3.9% to reach the best non-fine-tuned scores.
4. Two-step self-correction mostly fails except for large gpt-4o with demonstration definitions, while fine-tuning gives the largest single jump (+6.3% to +32.3%) and multi-task definition generation adds ~2% for Llama, with definitions-as-explanations hurting.
5. The peak is fine-tuned gpt-4o plus error-based refined definitions (91.8% F1 on SOTAB V2), and cost analysis splits the win: refined prompting is cheaper in total for small workloads, fine-tuned zero-shot wins per-column beyond ~94k columns.
6. No single strategy dominates; artifacts, definitions, and responses are released, and prior CTA, table-LLM, and self-refine literature is cited to situate the effectiveness-versus-efficiency trade-off.
