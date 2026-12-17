> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# B Experiments with fresh validation batches
**In one sentence:** Appendix B documents the fresh-batch experiments showing that rotating, resampling, or drawing new validation batches sharply reduces the share of direct-fit gain and pool–test gaps compared with reusing a fixed batch, while synthetic feedback often matches real feedback and periodic real checks or a stronger proposer do not consistently improve independent test accuracy.

## Key points
- In the Transformer task, 48 paired runs with 64 examples each for _T_, _V_ and _B_ and 4,096 for _A_ compare selection on _V_, all of _T_, all of _B_, or 64 independent draws per round, with every search scoring the same number of examples per proposal.
- After 64 rounds with pools of 32-example batches, the fixed schedule retains a 35.3% share of the direct-fit gain on the first batch under every pool size (4, 8 and 16 batches), whereas rotating falls to 16.6%, 8.5% and 6.3%, resampling to 19.6%, 8.5% and 4.8%, and drawing new batches stays at 2.6%.
- With 8 batches of 64, the fixed share is 29.9%, rotating is 5.9%, resampling is 11.7% and new batches is 7.2%, and the pool–test gap for fixed reuse shrinks as the pool grows from 1.80 pp (4×32) to 0.79 pp (8×32) to 0.25 pp (16×32).
- Across seven tasks, fresh synthetic feedback differs from fresh real feedback by −0.41 to +1.03 pp (BANKING77 −0.01, AG News +1.03, SST-2 +0.01, CLINC150 Travel +0.98, TweetEval Emotion +0.92, WDBC −0.16, Wine −0.41), with fixed-vs-fresh real test accuracies that are close in every row of Table 18.
- In the WDBC decision-tree pilot over 96 splits, interpolated synthetic batches give the highest mean test accuracy (92.64% vs 91.97% fixed, 92.21% rotating, 92.05% hybrid-16 and 92.40% hybrid-32), and neither hybrid that spends part of the budget on periodic real checks improves on the synthetic mean.
- On BANKING77, synthetic batches rank classifiers with mean Kendall correlation 0.219 for straightforward prompts but only 0.089 for boundary prompts, a real check every 16 rounds changes mean test accuracy by +0.44 points with boundary prompts and −0.01 with straightforward prompts, and increasing generators from 1 to 8 lowers pairwise cosine similarity by 0.0755 and raises real test accuracy from 84.48% to 85.52%.
- Human audit of generated BANKING77 messages gives Krippendorff's α = 0.846 for nominal labels: both annotators match the prompted intent on 98 of 120 messages, one on 13, and neither on 9, with Transfer not received the lowest at 27 matches out of 40 ratings.
- With a fixed synthetic batch, Qwen proposers improve the first-batch score less than random proposers on both BANKING77 and AG News, try far fewer distinct configurations (2.56 and 4.22 vs 10.25 and 10.28 on average), and replacing random with Qwen reduces the synthetic gap by 6.17 pp on BANKING77 and 4.05 pp on AG News more under fixed than under fresh validation.

---
## B.1 Replacing a fixed set in the Transformer task

"We use the structured labels from Appendix A. In each of 48 paired runs, we draw 64 examples each for _T_, _V_ and _B_, and 4,096 for _A_ . The four searches select on _V_, on all of _T_, on all of _B_, or on 64 independent draws each round. Every search scores the same number of examples per proposal. We fit new configurations for 50 optimizer steps and reuse fitted models for repeat proposals. We count example evaluations, but we did not systematically measure generation time or training compute."

## B.2 Validation with different pool sizes

"We test pools of four, eight or sixteen batches of 32 examples, and a pool of eight batches of 64. Each setting has 48 paired runs of 64 rounds. The train set is the size of one batch, and the independent test set contains 4,096 examples. For the direct-fit reference, we train and select on the first batch and use its final score there to calculate the gain share (Section 3)."

| Batches in pool | Examples per batch | Fixed | Rotate | Resample | New batches |
|---|---|---|---|---|---|
| 4 | 32 | 35.3 | 16.6 | 19.6 | 2.6 |
| 8 | 32 | 35.3 | 8.5 | 8.5 | 2.6 |
| 16 | 32 | 35.3 | 6.3 | 4.8 | 2.6 |
| 8 | 64 | 29.9 | 5.9 | 11.7 | 7.2 |

*Table 16: Share of the direct-fit gain on the first batch (%) after 64 Transformer rounds. Fixed reuses the first batch, rotation cycles through the pool, and resampling draws a batch-sized subset from the pool each round. The new-batch search draws from the simulator outside the pool.*

| Pool | Schedule | Test (%) | Pool–test gap (pp) | Change in gap (pp) |
|---|---|---|---|---|
| 4 batches of 32 | Fixed | 72.43 | 1.80 | Reference |
|  | Rotate | 71.88 | 2.52 | 0.71 [−0.29, 1.71] |
|  | Resample | 72.13 | 3.42 | 1.62 [0.66, 2.57] |
| 8 batches of 32 | Fixed | 72.43 | 0.79 | Reference |
|  | Rotate | 71.80 | 0.93 | 0.14 [−0.59, 0.87] |
|  | Resample | 71.25 | 1.20 | 0.41 [−0.43, 1.24] |
| 16 batches of 32 | Fixed | 72.43 | 0.25 | Reference |
|  | Rotate | 71.31 | 0.27 | 0.02 [−0.52, 0.56] |
|  | Resample | 71.29 | 0.26 | 0.02 [−0.51, 0.54] |
| 8 batches of 64 | Fixed | 76.19 | 0.85 | Reference |
|  | Rotate | 76.35 | 0.67 | −0.18 [−0.72, 0.37] |
|  | Resample | 76.74 | 0.69 | −0.16 [−0.66, 0.34] |

*Table 17: Whole-pool and independent test results after 64 rounds, over 48 paired runs per setting. The pool–test gap is accuracy on the whole pool minus test accuracy. The last column gives the change from fixed reuse within the same pool, with paired 95% t-intervals. Both gaps are in percentage points (pp).*

## B.3 Fixed and fresh batches across tasks

"The text tasks use six intents from BANKING77 [23], four AG News topics [24], binary movie-review sentiment from the Stanford Sentiment Treebank [25], six travel intents from CLINC150 [26] and four emotions from TweetEval [27]. For each run, we draw disjoint, class-balanced samples from the development data for training and real feedback. We sample generated texts at temperature 0.90 and check for exact matches after normalization against the development examples and earlier generated examples in the same run. On BANKING77 and AG News, we add the fixed real run by replaying the proposal draws used in the original three searches."

"We generate a separate, label-balanced test set of 240 texts per task and check it against the development data and all generated feedback texts using the same exact-match check. For CLINC150, the generator ran out of retries one example short, so we used a new seed to finish the test set. Within each task, all runs share the real test examples. There are 240 for BANKING77, 800 for AG News, 1,816 for SST-2, 180 for CLINC150 Travel and 1,420 for TweetEval Emotion. For AG News we exclude 240 examples inspected in an earlier experiment, then draw 200 official test examples per class."

"For WDBC we use 256 training, 128 interpolation and 185 real test examples. For Wine the sizes are 72, 64 and 42. We split the interpolation pool into disjoint batches for real feedback. After selection, we draw 512 synthetic test examples using the same interpolation procedure and source pool as for synthetic validation."

| Task | Real Fixed | Real Fresh | Synthetic Fixed | Synthetic Fresh | Fresh synthetic minus fresh real (pp) |
|---|---|---|---|---|---|
| BANKING77 | 85.73 | 85.99 | 85.22 | 85.98 | −0.01 [−0.85, 0.82] |
| AG News | 71.62 | 71.60 | 71.14 | 72.63 | +1.03 [0.02, 2.05] |
| SST-2 | 61.26 | 61.57 | 61.26 | 61.58 | +0.01 [−0.46, 0.48] |
| CLINC150 Travel | 96.61 | 96.85 | 97.52 | 97.84 | +0.98 [0.60, 1.37] |
| TweetEval Emotion | 39.30 | 40.22 | 39.98 | 41.14 | +0.92 [−0.24, 2.07] |
| WDBC | 92.55 | 92.61 | 92.40 | 92.45 | −0.16 [−0.54, 0.22] |
| Wine | 87.87 | 88.26 | 87.85 | 87.85 | −0.41 [−1.36, 0.54] |

*Table 18: Mean independent real test accuracy (%) after selection. Real feedback comes from the development data. Synthetic feedback comes from Qwen for text and from interpolation for Wisconsin Diagnostic Breast Cancer (WDBC) and Wine. Fixed reuses the first batch and fresh uses a new batch each round. The last column compares the two fresh searches in percentage points (pp) before rounding, with pointwise paired 95% t-intervals.*

## B.4 Sampling synthetic feedback for the code-writing agent

"We pool the texts generated for the experiment in Appendix B.3, deduplicate them by normalized text and remove the real development texts and the 240 reserved synthetic test examples. Within each run, we draw 16 disjoint, class-balanced batches of 48 examples. The fixed search uses the first batch throughout. The fresh search uses each batch once. The same archive texts may appear in different runs."

"Both agents get the same prompt format. For each completed proposal we record the code, the real validation score and two scores on the current synthetic batch, one for the candidate and one for the starting model. After the search, we score the models chosen at rounds 4, 8 and 16 on both independent test sets. The pointwise intervals use paired differences across runs, given the archive and the two test sets."

## B.5 Tabular interpolation and real checks

"In the WDBC pilot [20], we edit decision-tree hyperparameters over 64 rounds. Each of the 96 paired splits has 256 training examples, a validation pool of 128 and an independent test set of 185. Each round scores both models on 16 examples. Following the interpolation principle of SMOTE [21], we pick an anchor uniformly and interpolate toward a same-class neighbor selected by distance in standardized feature space."

"We compare fixed and rotating real batches with fresh interpolated batches and two hybrids. The hybrids use one reserved real batch every 16 or 32 rounds and interpolate in the other rounds. Before generating any examples, they reserve 64 or 32 real examples, respectively, from the 128-example pool. Each reserved batch is used once. After selection we score the models on the independent test set and count accepted edits that reduced test accuracy. We also measure how far the selected model falls below the best model tried in the same run."

"Interpolated batches give the highest mean test accuracy in this pilot (92.64%). Neither hybrid improves on this mean, although both use part of the real validation budget for periodic checks. These results describe repeated splits of a single dataset. Across the 96 splits, the fixed search accepts 62 changes and the synthetic search accepts 657. The best-seen score in Table 19 depends on the models that each search tried. We compute it after selection."

| Schedule | Test accuracy (%) | Accepted with test loss (%) | Best-seen gap (pp) |
|---|---|---|---|
| Fixed | 91.97 | 45.2 | 2.48 |
| Rotating | 92.21 | 45.4 | 2.57 |
| Synthetic | 92.64 | 43.8 | 2.14 |
| Hybrid 16 | 92.05 | 46.4 | 2.75 |
| Hybrid 32 | 92.40 | 43.5 | 2.47 |

*Table 19: Decision-tree pilot after 64 rounds. Rotation cycles through eight real batches. Test accuracy is the mean on the independent real test set. The third column counts the percentage of accepted edits that reduce test accuracy. The last column gives the mean difference between the best test accuracy seen in each run and the final model's accuracy, in percentage points (pp).*

"For the follow-up, we use 128 paired splits per dataset. The train set, validation pool and validation batches contain 256, 128 and 16 examples for WDBC and 72, 64 and 8 for Wine. Four real checks at a 16-round interval leave 60 rounds for proposals. Two checks at a 32-round interval leave 62. The generator draws from the part of the pool that was not reserved for checks."

"To restrict its source, we split the records at the training median of the first feature. We keep each source record in the upper half with probability 0.15. The restriction applies only to the generator source."

"Scoring both models on the whole pool uses eight times as many examples per round. Table 10 therefore compares eight whole-pool rounds with 64 small-batch rounds. If we run all 64 rounds on the whole pool, test accuracy reaches 92.71% on WDBC and 91.09% on Wine."

"We also try using the reserved real batches for ordinary proposal rounds. In those rounds the search compares a new candidate with the current classifier. A periodic check compares the current model with the last one confirmed on real data. With the restricted generator, the best observed results for the ordinary-round hybrid are 92.74% on WDBC (one real batch every 32 rounds) and 88.76% on Wine (every 16 rounds). On the underrepresented subgroup, restricting the generator changes test accuracy under synthetic-only validation from 89.18% to 89.56% on WDBC and from 89.12% to 89.03% on Wine."

## B.6 Additional comparisons on BANKING77

**Text overlap.** "We lowercase the messages and compare their alphanumeric tokens with those in the official test set. One exact match occurs in the straightforward-prompt corpus and enters 41 of the 48 synthetic-only searches. In the online pilot we find one match in a paraphrase batch and another in the Qwen-generated audit set. We keep the original searches and rescore the selected models after removing the overlaps from the real test set. This leaves 239 test examples for both fixed-corpus comparisons and 238 for all four online schedules. The check finds no matches among the 9,216 messages from the generator-count experiment."

**Prompt wording.** "We use Qwen2.5-3B-Instruct to write two corpora of 1,536 messages for six BANKING77 intents. The straightforward prompt asks for messages that clearly express the target intent. The boundary prompt asks for wording close to a paired intent while keeping the target intent clear. We rank the same prespecified classifiers by their scores on synthetic and real examples. The mean Kendall rank correlation over 48 splits is 0.219 for straightforward prompts and 0.089 for boundary prompts."

| Validation feedback | Straightforward prompts (%) | Boundary prompts (%) |
|---|---|---|
| Generated batches only | 85.97 | 85.74 |
| Real check every 16 rounds | 85.97 | 86.18 |
| Real check every 32 rounds | 86.06 | 85.64 |
| Rotate through real batches | 85.97 | 85.97 |
| Whole real pool | 86.16 | 86.16 |

*Table 20: Accuracy on the 239 shared BANKING77 test examples after 64 rounds, over 48 splits. Within a split, synthetic batches are disjoint draws from a fixed corpus. At a real check, we use a reserved batch to compare the current model with the last model confirmed on real data. The whole-pool schedule uses all 120 real examples each round. The other schedules use batches of 18. Both prompt conditions share the two real-only runs.*

"Compared with synthetic batches alone, a real check every 16 rounds changes mean test accuracy by 0.44 points with boundary prompts (paired 95% interval from −0.10 to 0.97) and by −0.01 points with straightforward prompts. Both comparisons use the same number of example evaluations. Reusing the whole real pool takes more evaluations per round."

**Generating examples during the search.** "In this eight-run pilot, Qwen 3B writes 12 new validation examples before each of 16 rounds. It either paraphrases a development example or writes a message from an intent definition and a sampled context alone. We score saved models on separate Qwen and Mistral 7B test examples and on the common real test set after removing the overlaps. After two runs, the generator ran out of retries for one label. We raised the retry limit for the remaining six runs and kept the test sets fixed."

| Validation source | Qwen test (pp) | Mistral test (pp) | Real test (pp) |
|---|---|---|---|
| Qwen paraphrases | 0.07 | 0.13 | -0.21 |
| Qwen scenarios | 2.28 | 0.46 | -0.16 |
| Fixed real batch | 1.17 | 0.85 | 0.32 |
| New real batches | 0.20 | -0.78 | 0.42 |

*Table 21: Mean accuracy change from the starting model to round 16 over eight paired runs, in percentage points (pp). Scenarios start from an intent and a sampled context. Real validation uses the same 12 examples or 12 new ones each round. Qwen and Mistral write separate test sets. The real test uses the 238 BANKING77 examples left after the overlap check.*

"In a separate experiment with 12 paired runs, raising the sampling temperature from 0.90 to 1.15 changes final real test accuracy by 0.49 points (paired 95% interval from −0.20 to 1.17). We average the difference over the one- and two-generator settings."

**Generator mixtures and similarity.** "We start with Qwen2.5-3B-Instruct and add Mistral7B-Instruct-v0.3 to make the two-model panel. The four-model panel also includes SmolLM21.7B-Instruct and Phi-3.5-mini-instruct. For the eight-model panel, we add Qwen2.5-0.5B-Instruct, Qwen2.5-1.5B-Instruct, Qwen3-1.7B and TinyLlama-1.1B-Chat-v1.0. We sample at temperature 0.90 and retry at 1.05 after ten failed attempts. Nine of the 2,304 accepted messages in the eight-model panel came from the higher temperature."

"We represent all 9,216 messages with normalized dense BGE-M3 vectors [31]. For each run, panel and prompted intent, we average cosine similarity over distinct pairs. We also find each message's closest other message and average those similarities. We then average both measures over six intents and 12 paired runs. Going from one to eight generators lowers the pairwise mean by 0.0755 (paired 95% interval for the change from −0.0815 to −0.0695) and the closest-message mean by 0.0521 (−0.0567 to −0.0475)."

| Generators | Distinct word trigrams (%) | Mean cosine | Closest-message cosine | Real test (%) |
|---|---|---|---|---|
| 1 | 60.24 | 0.806 | 0.918 | 84.48 |
| 2 | 66.27 | 0.777 | 0.893 | 84.62 |
| 4 | 67.52 | 0.768 | 0.883 | 84.86 |
| 8 | 72.77 | 0.730 | 0.866 | 85.52 |

*Table 22: Results over 12 paired runs as more generators are added. The trigram percentage divides the number of distinct word trigrams by their total occurrences. Both cosine measures compare messages with the same prompted intent. The last column gives final accuracy on the independent BANKING77 test set.*

## B.7 Human audit design and disagreements

"For each panel we sample five messages per intent, which gives 30 messages. Two annotators label each message independently. Each of the four annotators rates 15 messages per panel, and each pair shares 20 messages. All 240 ratings are complete. The ratings share messages and annotators, which matters when estimating uncertainty."

"Krippendorff's α for nominal labels is 0.846. Both annotators match the prompted intent on 98 messages, one matches on 13, and neither matches on nine. The lowest agreement with the prompt is for Transfer not received, with 27 matches out of 40 ratings. In five messages, one annotator chooses that intent and the other chooses Other, the most common disagreement."

## B.8 Qwen as the classifier editor

"We generate English support requests from templates for refund, cancellation, shipping and billing. Each request contains a target and a distractor intent. Each trial uses 256 training texts, a fixed benchmark of 32, independent fresh batches of 32 and a shared test set of 1,024. Across 12 paired trials of 16 rounds, Qwen2.5-0.5B-Instruct chooses edits to a TF–IDF and logistic regression pipeline. The menu lets it change the analyzer, n-gram range, regularization or term-frequency transform. With either fixed or fresh batches, Qwen sees recent aggregate results. In the example-visible version it also sees up to six current errors and their labels."

"When Qwen sees examples of errors, the fixed search scores 75.78% on _B_ and 69.26% on _A_ . The fresh search scores 74.74% and 72.21%, a test gain of 2.95 points (approximate paired 95% _t_ -interval from −1.68 to 7.58). All four searches score above the 69.79% achieved by fitting the default pipeline on _B_ . We report raw scores here because that reference fits a single configuration on a smaller set."

**Generated requests and a matched direct fit.** "We add a corpus of 1,024 support requests from Qwen2.5-3B-Instruct, 256 per intent. The prompts set the label and vary the context and writing style. We filter the texts by format and length and remove duplicates after normalization. The train set, fixed batch, fresh batches and test set are disjoint within each run. Runs can share texts because they draw from the same corpus. The template generator still assigns the distractor label with probability 12%. The two sources thus differ in wording, label noise and task difficulty."

"We run each text source with both Qwen editors (0.5B and 3B), using 16 paired runs per combination. Each run has 32 training examples, 32 examples per validation batch and 256 independent test examples. All schedules get 16 proposals. Direct fit both trains and selects on the fixed validation batch. We test each schedule with aggregate results and with examples of validation errors. For the gain share we use the final direct-fit score for the same editor and type of feedback."

| Text source | Editor | Share of direct-fit gain (%) Fixed | Share Fresh | Test accuracy (%) Fixed | Test Fresh | Test Direct |
|---|---|---|---|---|---|---|
| Generated | 0.5B | 35.6 | 36.7 | 68.70 | 70.90 | 62.35 |
| Generated | 3B | 39.7 | 38.2 | 71.39 | 72.34 | 60.45 |
| Template | 0.5B | 15.7 | 7.7 | 35.11 | 35.45 | 36.91 |
| Template | 3B | 16.6 | 9.5 | 35.86 | 36.79 | 37.89 |

*Table 23: Text classification after 16 proposals with aggregate validation feedback. Qwen proposes edits to classifiers of generated or template-based requests. Fixed and fresh train on _T_ and select on the same batch or on new batches. Direct trains and selects on the fixed batch. The gain share divides the improvement on the fixed batch by the gain from direct fit. Test accuracy uses the independent test set.*

"On generated requests, the 3B editor with aggregate feedback recovers 37.1% of the direct-fit gain with fixed batches and 34.8% with fresh batches by round eight. At round 16, their scores on the fixed batch are 68.55% and 67.77%. Direct fit scores 100% on that batch and 60.45% on the independent test. Fresh validation improves test accuracy over fixed validation by 0.95 points (approximate paired 95% _t_ -interval from −1.01 to 2.91, conditional on this corpus). With examples of errors, the test scores are 70.85% for fixed, 71.41% for fresh and 61.57% for direct fit."

"In a separate template experiment, the 0.5B editor gets 24 rounds and we run 24 paired trials per set size. With 64 training and validation examples and aggregate feedback, the fixed and fresh searches recover 21.3% and 16.6% of the direct-fit gain. Their test accuracies are 47.35% and 47.20%, and direct fit scores 47.88%. With 128 examples the gain shares are 34.1% and 32.0%, and the test scores are 62.07%, 62.91% and 61.49% for fixed, fresh and direct fit. When the editor sees examples of its errors, the gain shares for fixed and fresh are 21.7% and 17.7% at size 64 and 33.9% and 30.8% at size 128. The test differences are about one point or less."

## B.9 Qwen and random proposals from the same menu

"We repeat the BANKING77 and AG News comparison with Qwen and random proposals, using fixed and fresh synthetic batches with each proposer. We reuse the validation batches from the earlier experiment. In each of 32 paired runs per task, all four searches share the train set, starting classifier and budget of 32 rounds."

"Both proposers use the same menu. Qwen2.5-3B-Instruct sees the task, the current classifier settings and its last eight comparisons. For each comparison we show the proposed settings and the net change in correct predictions out of 12. We take the menu letter with the highest next-token score."

"After selection, we score the saved models on the first synthetic batch, the separate synthetic test set and the independent real test set. We reuse the real test examples on BANKING77. For AG News we draw 200 official test examples per class after excluding the two earlier evaluation samples."

![Figure 10](images/source-p29-1.png)

![Figure 10](images/source-p29-2.png)

*Figure 10: Accuracy changes from the shared starting model, over 32 paired runs per task. Fixed reuses the first synthetic batch. Fresh uses a new synthetic batch each round. The column headings name the sets used to score all four searches. Changes are in percentage points (pp).*

| Task | Validation | First batch (pp) | Synthetic test (pp) | Real test (pp) |
|---|---|---|---|---|
| BANKING77 | Fixed | −4.43 [−6.44, −2.41] | +0.01 [−0.73, 0.75] | +0.08 [−0.37, 0.53] |
| BANKING77 | Fresh | +0.78 [−2.31, 3.87] | −0.95 [−2.11, 0.21] | −0.69 [−1.41, 0.03] |
| AG News | Fixed | −7.29 [−10.77, −3.82] | −2.88 [−4.53, −1.23] | −1.38 [−2.12, −0.64] |
| AG News | Fresh | −4.69 [−8.86, −0.51] | −4.32 [−5.70, −2.95] | −2.14 [−2.73, −1.55] |

*Table 24: Round-32 accuracy with Qwen proposals minus accuracy with random proposals. Both models are scored on the shared first batch and on separate synthetic and real test sets. Values are in percentage points (pp) with pointwise paired 95% t-intervals.*

"With fixed validation, Qwen improves the first-batch score less than random proposals on both tasks. After eight rounds it trails by 2.86 points on BANKING77 and 4.69 on AG News. On the fixed searches, it tries 2.56 and 4.22 distinct configurations on average, compared with 10.25 and 10.28 for random proposals. With fresh batches, Qwen also tries fewer configurations. Replacing random proposals with Qwen reduces the synthetic gap more with fixed batches than with fresh ones. The difference is 6.17 points on BANKING77 (paired 95% interval from 2.86 to 9.48) and 4.05 on AG News (0.10 to 8.00). On the independent real test, the intervals for the effect of replacing the proposer include zero on BANKING77, and accuracy falls on AG News under both validation schedules. Here, the smaller gap comes together with fewer distinct configurations tried. An agent that can design new experiments may behave differently."

**Covers:** Appendix B (B.1–B.9): "B Experiments with fresh validation batches" — Transformer pool-size experiments, fixed-vs-fresh across text/tabular tasks, code-writing-agent synthetic sampling, tabular interpolation and real checks, BANKING77 overlap/prompt/generator-mixture/human-audit details, Qwen as classifier editor, and Qwen vs random proposals from the same menu (Tables 16–24, Figure 10).
