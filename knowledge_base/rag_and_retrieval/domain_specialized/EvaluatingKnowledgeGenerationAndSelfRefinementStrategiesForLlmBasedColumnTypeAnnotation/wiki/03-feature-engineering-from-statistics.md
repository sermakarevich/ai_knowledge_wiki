> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Feature engineering to LLM-based CTA, prompting techniques, and experimental setup
**In one sentence:** The chunk surveys feature/PLM-based CTA (statistical and character-level features, BERT systems like SeLab, Doduo, TorchicTab, Pythagoras/SAND), LLM-based CTA systems (Chorus, ArcheType, RACOON, Table-GPT, TableLlama, Jellyfish), knowledge-generation and self-correction prompting findings, and the Section 3 experimental setup with three datasets (SOTAB V2, WikiTURL, Limaye) and Table 1 statistics.
## Key points
- Prior CTA work used engineering to construct features from statistical and character-level column values information before Transformer/PLM methods took over.
- SeLab [44] fine-tunes BERT [14] treating a column as a sequence, while Doduo [43] fine-tunes BERT with multi-task learning for CTA and CPA and serializes a whole table.
- TorchicTab [11] builds on Doduo to include non-labeled columns as context and handle wide tables, while Pythagoras [28] and SAND [42] focus CTA performance on numerical columns.
- LLM-based CTA spans Chorus [24] "anchoring" with nearest-neighbor remapping of out-of-vocabulary answers, ArcheType [16] zero-shot plus Llama-7B fine-tuning with its own OOV remapping, RACOON [48] KG retrieval augmentation, and generalist/specialist fine-tuning (Table-GPT [29], TableLlama [54], Jellyfish [52], Table-specialist [50]).
- Knowledge-generation prompting (Liu et al. [32]) uses two steps — T5/GPT-3 generate knowledge with demonstrations, then prompts are augmented — while self-correction/self-refinement results are mixed: gains on sentiment reversal, dialogue, code optimization/readability [34] and math via REFINER critic feedback [39], but no gain on math reasoning [34], inconsistency across datasets [18, 37], extra cost of multiple prompts, and suspicion that gains came from non-optimal first-run prompts.
- This paper differs by investigating knowledge generation prompting and self-refinement strategies in both non-fine-tuning and fine-tuning scenarios, focused on improving CTA rather than generalization.
- Experiments use SOTAB V2 CTA (44,268 websites, 17 domains, 40,000+ training tables), WikiTURL from WikiTables [3] annotated with Freebase [4], and Limaye [30] from Wikipedia annotated with DBpedia [1] by Efthymiou et al. [15], with down-sampled -ds variants at 20 columns per label (698 SOTAB V2-ds and 809 WikiTURL-ds training tables).
---
## PLM-based CTA after feature engineering
> "engineering to construct features from statistical and character-level column values information. With the evolution of the Transformer [45] architecture, PLMs were mainly used for CTA."

- "SeLab [44] fine-tunes a BERT [14] model, treating a column as a sequence to feed to the PLM."
- "In Doduo [43] a BERT model is fine-tuned using multi-task learning for CTA and CPA and contributes the idea of serializing a whole table."
- "TorchicTab [11], uses Doduo as a base architecture and extends it by making it possible to include non-labeled columns as context and handle wide tables."
- "there has been focus on CTA systems that improve the performance on numerical columns, such as Pythagoras [28] and SAND [42]."

**Covers:** chunk 03-engineering-to-construct-features-from-statistic (feature engineering fragment through numerical-column systems)
## LLM-based methods for CTA
- "[26] prompt designs that include instructions and different formulations of the CTA task are explored using ChatGPT [17]."
- "Chorus [24] explores three table tasks including CTA and the idea of "anchoring" predictions is presented, where out-of-vocabulary answers are embedded and using the nearest neighbor method, are mapped to the closest labels in the label space."
- "In ArcheType [16] zero-shot CTA is explored alongside fine-tuning a Llama-7B model on the task of CTA. The authors evaluate different ways of sampling rows, serializing tables and like Chorus propose their own method of remapping the out-of-vocabulary answers of the model."
- "In RACOON [48] a retrieval augmented method is explored where prompts are augmented with relevant information retrieved from a KG."
- "In Table-GPT [29], the authors aim at creating a generalist model in order to increase the performance across multiple table tasks. For this they fine-tune ChatGPT on general structure understanding, such as retrieving certain rows or columns and on a variety of table tasks such as schema matching, entity matching and data imputation."
- "in TableLlama [54] a Llama-7B model is fine-tuned on six table tasks, two of which are CTA and CPA."
- "In Jellyfish [52] a Llama 2-13B variant further pre-trained on the Open-Platypus dataset is fine-tuned on four tasks such: error detection, data imputation, schema matching and entity matching and the model is tested on CTA."
- Paper contrast: "in contrast to existing papers on prompting and fine-tuning LLMs for the task of CTA, in our paper we focus on investigating the use of knowledge generation prompting and self-refinement strategies and how we can use them in both a non-fine-tuning and fine-tuning scenario. We focus not on generalization, but on improving the performance of the task of CTA."
- "A following work to Table-GPT, Table-specialist [50] notes that generalist models come at the cost of performance loss for individual table tasks and build specialist models. However, CTA is not experimented on."

**Covers:** chunk 03-engineering-to-construct-features-from-statistic (LLM-based methods for CTA through Table-specialist)
## Prompting techniques: knowledge generation and self-correction
- "Knowledge generation prompting is explored by Liu et al. [32] to generate knowledge facts about commonsense reasoning tasks. They conduct knowledge generation in two steps, where in the first step a T5 and a GPT-3 model are prompted to output some knowledge about questions while being presented with some demonstrations and in the second step they augment their prompts with this generated knowledge."
- "For tasks such as code generation and reasoning, the concept of self-correction [38] is tested with the goal of correcting in a post-processing step the initial output of the LLMs."
- "In [34], tasks such as sentiment reversal, dialogue response, code optimization and readability benefit from the self-refinement as the LLMs successfully refine previous answers, while the task of math reasoning is not improved."
- "[39] introduce their system REFINER where intermediate reasoning steps are generated for mathematical questions and a critic model provides feedback on this reasoning leading to an increased performance on this task."
- "Other following works [18, 37], however, point that the self-correction ability does not show consistent behavior among datasets. They point that the technique is expensive as the model should be prompted more than once and the improvement in the tasks were due to the non-optimal prompts used in the first run of the model."

**Covers:** chunk 03-engineering-to-construct-features-from-statistic (Prompting techniques paragraph)
## Experimental setup and datasets (Section 3)
> "This section introduces the datasets and models that we use in the experiments as well as the evaluation metrics. The code, prompts, data, and responses from the LLMs are available in the Github repository1 accompanying this paper."

| Item | Detail from chunk |
|---|---|
| SOTAB V2 CTA | Tables collected from 44,268 different websites, spread over 17 topical domains; altogether over 40,000 training tables; source link https://webdatacommons.org/structureddata/sotab/v2/ |
| SOTAB V2 down-sample | Five domains out of 17: Book, Recipe, Restaurant, Movie and Product; limited-data scenario with 20 columns per label, resulting in 698 training tables |
| WikiTURL CTA | Large dataset created by Deng et al. [12] by annotating tables from the WikiTables corpus [3] using Freebase [4] |
| WikiTURL down-sample | Five domains: film, music, book, food and broadcast; 20 columns per label, resulting in 809 training tables |
| Limaye | Tables gathered from Wikipedia pages; version annotated by Efthymiou et al. [15] using the DBpedia [1] vocabulary; 212 total tables split into training and test; training set used as validation set when necessary |
| Code | https://github.com/wbsg-uni-mannheim/TabAnnGPT |

**Covers:** chunk 03-engineering-to-construct-features-from-statistic (Section 3 Experimental Setup text)
## Table 1: dataset statistics (verbatim)
> "Table 1: Datasets' statistics: number of tables in the training, validation and test splits as well as the average number of annotated columns per table (Avg.C), number of labels (Lab.) and the number of annotated columns in the test set (Test.C)."

| Dataset | Train | Val. | Test | Avg.C | Lab. | Test.C |
|---|---|---|---|---|---|---|
| SOTAB V2 | 44K | 456 | 609 | 2.62 | 82 | 1,851 |
| SOTAB V2-ds | 698 | 199 | 239 | 2.80 | 50 | 824 |
| WikiTURL | 397K | 4,8K | 4,7K | 1.60 | 255 | 13K |
| WikiTURL-ds | 809 | 416 | 379 | 1.44 | 66 | 878 |
| Limaye | 105 | - | 107 | 1 | 26 | 107 |

- "For SOTAB V2 and WikiTURL, we show the statistics for both the full and down-sampled sets, marked with the suffix -ds in the table."
- "The main statistics of all datasets are summarized in Table 1."

**Covers:** chunk 03-engineering-to-construct-features-from-statistic (Table 1 and -ds note)
