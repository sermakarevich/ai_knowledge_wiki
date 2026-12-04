PDF: https://arxiv.org/abs/2503.02718 (source.pdf 4324014 bytes exceeds 2 MB copy limit; original: /Users/sergii/.local/share/agentic_factory/distill/distill-rag-2503.02718/source.pdf)
# Evaluating Knowledge Generation and Self-Refinement Strategies for LLM-based Column Type Annotation
Source: https://arxiv.org/abs/2503.02718
Kind: pdf
Fetched: 2026-10-17T05:16:49.865147+00:00
Tool: pdftotext
Research-Target: tags: LLM column type annotation strategies (knowledge generation, self-refinement), numbers per strategy, cost, what breaks
Topic: rag_and_retrieval

                                                  Evaluating Knowledge Generation and Self-Refinement
                                                    Strategies for LLM-based Column Type Annotation
                                                                      Keti Korini                                                      Christian Bizer
                                                            Data and Web Science Group                                          Data and Web Science Group
                                                              University of Mannheim                                               University of Mannheim
                                                               Mannheim, Germany                                                     Mannheim, Germany
                                                             kkorini@uni-mannheim.de                                          christian.bizer@uni-mannheim.de
                                        Abstract
                                        Understanding the semantics of columns in relational tables is an




arXiv:2503.02718v1 [cs.CL] 4 Mar 2025
                                        important pre-processing step for indexing data lakes in order to
                                        provide rich data search. An approach to establishing such under-
                                        standing is column type annotation (CTA) where the goal is to
                                        annotate table columns with terms from a given vocabulary. This
                                        paper experimentally compares different knowledge generation and
                                        self-refinement strategies for LLM-based column type annotation.
                                        The strategies include using LLMs to generate term definitions,           Figure 1: An example of a table that is annotated with column
                                        error-based refinement of term definitions, self-correction, and fine-    types. The CTA labels are shown above the columns.
                                        tuning using examples and term definitions. We evaluate these
                                        strategies along two dimensions: effectiveness measured as F1 per-
                                        formance and efficiency measured in terms of token usage and cost.
                                                                                                                  linked to the “RecipeName" label as it contains entities that describe
                                        Our experiments show that the best performing strategy depends
                                                                                                                  the names of different recipes.
                                        on the model/dataset combination. We find that using training data
                                                                                                                     To tackle the task of CTA, different works build deep learning
                                        to generate label definitions outperforms using the same data as
                                                                                                                  frameworks [7, 8, 19, 51], leverage knowledge graphs (KGs) [22, 33,
                                        demonstrations for in-context learning for two out of three datasets
                                                                                                                  36], or fine-tune pre-trained language models (PLMs) [12, 43, 44],
                                        using OpenAI models. The experiments further show that using
                                                                                                                  such as BERT [14]. With the recent advancements in the field of NLP,
                                        the LLMs to refine label definitions brings an average increase of
                                                                                                                  large language models (LLMs) have been used in different setups
                                        3.9% F1 in 10 out of 12 setups compared to the performance of the
                                                                                                                  on the task of CTA and have shown great promise in dealing with
                                        non-refined definitions. Combining fine-tuned models with self-
                                                                                                                  the need for large amounts of labeled data that the previous PLMs
                                        refined term definitions results in the overall highest performance,
                                                                                                                  required. In these works, prompting techniques are explored [24,
                                        outperforming zero-shot prompting fine-tuned models by at least
                                                                                                                  26], as well as fine-tuning LLMs either specifically for the task of
                                        3% in F1 score. The costs analysis shows that while reaching similar
                                                                                                                  CTA or for several table tasks including CTA [16, 29, 54].
                                        F1 score, self-refinement via prompting is more cost efficient for
                                                                                                                     In tasks such as code generation and commonsense reasoning,
                                        use cases requiring smaller amounts of tables to be annotated while
                                                                                                                  LLMs have shown the ability to self-refine [34] and self-correct [38]
                                        fine-tuning is more efficient for large amounts of tables.
                                                                                                                  their output, meaning that the model improves its initial answer
                                                                                                                  based on external feedback or feedback generated by the model
                                        Keywords
                                                                                                                  itself. While self-refinement and self-correction are reported to
                                        Table Annotation, Column Type Annotation, Large Language Mod-             improve results in some experiments, [18, 37] report that the tech-
                                        els, Self-refinement, Self-correction, Fine-tuning                        niques increase processing costs without improving results. [5] has
                                                                                                                  encountered the same problem when applying self-refinement and
                                        1   Introduction                                                          self-correction for information extraction.
                                        With the growing number of datasets that are collected within cor-           In this paper, we investigate the utility of knowledge generation
                                        porate data lakes, data search and discovery methods are increas-         prompting, self-refinement, and self-correction methods for the ta-
                                        ingly becoming critical to enable organizations to take advantage         ble column annotation task (CTA). We compare their effectiveness
                                        of the collected data [6, 9]. However, identifying relevant data faces    in terms of F1 score and efficiency in terms of token usage and costs
                                        challenges such as schema heterogeneity [30, 35] and lack of table        to alternative approaches such as self-consistency prompting [47]
                                        metadata [6]. Annotating tabular data with terms from a single            and fine-tuning. We experiment with knowledge prompting by gen-
                                        vocabulary can help alleviate these challenges [25, 46]. Tasks that       erating label definitions for the vocabulary terms of the datasets in
                                        target the understanding of table semantics are grouped under the         order to adapt the knowledge of the LLMs to the specific meaning
                                        concept of table interpretation [31]. Column Type Annotation (CTA)        of the labels in the datasets. In order to test the self-refinement
                                        is a sub-task of table interpretation where the goal is to link columns   abilities of the LLMs, we explore an error-based refinement method
                                        in a table to semantic types from a pre-defined vocabulary based          where we refine the previously generated definitions using as sig-
                                        on the type of the entities contained in the column. An example           nals errors made during the annotation of the validation set. To test
                                        of CTA is shown in Figure 1. In the table, the first column can be        the self-correction abilities of LLMs, we experiment with a two-step
                                                                                                                                Korini and Bizer


pipeline, where in the first step an LLM annotates the columns of             we have a high token usage when fine-tuning the models,
the test set, while in the second step we initialize an LLM with the          the tokens used in inference are 6-10 times less for the fine-
role of a reviewer to review and correct the annotations of the first         tuning scenario than that of the self-refinement scenario
model.                                                                        with no fine-tuning. This means that for use cases requiring
   While previous papers [29, 52] focused on training generic mod-            a large amount of tables to be annotated, fine-tuning is more
els to enhance performance across multiple table-related tasks, we            efficient than self-refinement via prompting.
focus on fine-tuning LLMs specifically for the CTA task. As in              • Combining fine-tuning and self-refinement is the best
real-world use cases labeled data is expensive to obtain and table            performing method for gpt-4o: By generating and refin-
metadata can be missing, we focus on a scenario with low amounts              ing label definitions with the fine-tuned models, we find that
of training data and no table metadata, such as headers or table              using the fine-tuned gpt-4o model in combination with the
captions. For this scenario, we choose three datasets which cover             refined definitions via prompting brings an additional 3%
different topical domains and both multi-class and multi-label CTA:           increase when compared to using the fine-tuned model with
The Limaye [30], WikiTURL [12], and SOTAB V2 [27] datasets. We                zero-shot prompting in the two datasets that we use in our
subsample and restrict the number of examples per label for the last          fine-tuning experiments. However, this improvement comes
two datasets, as the original training sets include more than 40,000          at the cost of a 4- to 8-fold increase in token usage. For the
tables. We evaluate our methods using four large language models              smaller models tested, the self-refinement is not efficient
(LLMs): two open-source models Llama-3.1-8B-4-bit and Llama-                  both in tokens and in performance.
3.1-70B-4-bit, and two closed-source models gpt-4o-mini-2024-07-18
and gpt-4o-2024-03-15. The main findings of the paper are:
                                                                           The paper is structured as follows: In Section 2, we discuss re-
    • There is no single best strategy: Our experiments show            lated work, followed by the description of our experimental setup
      that there is no single best knowledge generation or self-        in Section 3. In Section 4, we test zero-shot, few-shot and self-
      refinement strategy, but the best performing method depends       consistency prompting to establish baselines. In Section 5, we test
      on the model/dataset combination. This finding is inline with     knowledge prompting by generating three types of label definitions
      findings from related work which come to the same conclu-         and how to use LLMs to self-refine definitions. In Section 6, we test
      sion concerning the usage of LLMs for the entity matching         a two-step self-correction pipeline for the task of CTA. In Section
      task [40].                                                        7, we evaluate different fine-tuning setups including knowledge
    • Knowledge generation prompting improves the per-                  generation. Section 8 summarizes our conclusions.
      formance of OpenAI models compared to five-shot
      prompting: Generating label definitions using demonstra-
      tions from the training set improves the performance of
      the CTA task 0.8-9.5% F1 on the OpenAI models for 2 out           2   Related Work
      of 3 datasets compared to using the same demonstrations           We organize the related work section in four parts: table annotation
      for five-shot in-context learning. This increase in F1 score,     systems, column type annotation methods, LLM-based column type
      comes with an increase of 1.3-6 times the inference tokens        annotation, and general prompting techniques.
      of five-shot prompting.                                              Table Annotation. Numerous works [15, 31, 46, 49, 53] have
    • Self-refinement brings an increase to the performance             been published that tackle different sub-tasks of table annotation
      of most models tested: We explore refining the generated          such as CTA, column property annotation (CPA) and cell entity
      label definitions by using errors from the validation set. This   annotation (CEA). A line of these works [2, 10, 23, 33, 36, 41] lever-
      increases the F1 score in 10 out of 12 cases by at least 1.5%     age knowledge bases (KBs) to discover semantics of the tables by
      and an average of 3.9% compared to non-refined definitions.       firstly linking entities in a table to entities found in KBs and thus
      However, the additional refinement step increases the gener-      determining the column type and column relationships by looking
      ation token usage by more than 40 times the token usage of        at the type and properties of the entity in the KB. The Semantic
      the non-refining scenario.                                        Web Challenge on Tabular Data to Knowledge Graph Matching
    • Self-correction does not improve the performance in               (SemTab) [22] is a challenge that was designed to yearly benchmark
      most cases: Testing our two-step self-correction pipeline         table annotation systems, like DAGOBAH [33] and MTab [36], on
      on three different datasets using four models, we find that       different datasets. Other works rely on building table representa-
      the model performance is harmed compared to simple one-           tion models and use either cell or column embeddings to classify
      step CTA in more than half the total 36 cases that we test.       the column types or relationships. In this category, in TURL [12] a
      Pairing the pipeline with label definitions, we find that for     TinyBERT [21] model is further pre-trained on table corpora and
      two datasets out of three, when using the larger gpt-4o model,    learns cell representations which are then used on the tasks of
      we have an increase in F1 score by at least 1.7%.                 CTA, CPA and CEA. TABBIE [20] uses two Transformers [45] to
    • Fine-tuning LLMs for CTA is more token efficient for              learn row and column representations independently by further
      large use cases: For a comparison to the self-refinement          pre-training a BERT [14] model with a new pre-training objective:
      pipeline, we experiment with fine-tuning four LLMs on the         the Cell Corruption Detection objective.
      task of CTA. Fine-tuning brings an increase of at least 6.3%         Column Type Annotation. Early CTA systems that use deep
      in F1 score in 7 out of 8 cases tested. While we find out that    learning frameworks, like Sherlock [19] and Sato [51], use feature
Evaluating Knowledge Generation and Self-Refinement Strategies for LLM-based Column Type Annotation


engineering to construct features from statistical and character-                   Table 1: Datasets’ statistics: number of tables in the training,
level column values information. With the evolution of the Trans-                   validation and test splits as well as the average number of
former [45] architecture, PLMs were mainly used for CTA. Se-                        annotated columns per table (Avg.C), number of labels (Lab.)
Lab [44] fine-tunes a BERT [14] model, treating a column as a                       and the number of annotated columns in the test set (Test.C).
sequence to feed to the PLM. In Doduo [43] a BERT model is fined-
tuned using multi-task learning for CTA and CPA and contributes                       Dataset             Train      Val.     Test     Avg.C   Lab.   Test.C
the idea of serializing a whole table. TorchicTab [11], uses Doduo as
                                                                                      SOTAB V2              44K      456      609       2.62    82    1,851
a base architecture and extends it by making it possible to include
                                                                                      SOTAB V2-ds           698      199      239       2.80    50     824
non-labeled columns as context and handle wide tables. Recently,
                                                                                      WikiTURL             397K      4,8K     4,7K      1.60   255     13K
there has been focus on CTA systems that improve the performance
                                                                                      WikiTURL-ds           809      416      379       1.44    66     878
on numerical columns, such as Pythagoras [28] and SAND [42].
                                                                                      Limaye                105        -      107         1     26     107
    LLM-based methods for CTA. In [26] prompt designs that
include instructions and different formulations of the CTA task
are explored using ChatGPT [17]. Chorus [24] explores three table
tasks including CTA and the idea of “anchoring” predictions is                       al. [39] introduce their system REFINER where intermediate rea-
presented, where out-of-vocabulary answers are embedded and                          soning steps are generated for mathematical questions and a critic
using the nearest neighbor method, are mapped to the closest labels                  model provides feedback on this reasoning leading to an increased
in the label space. In ArcheType [16] zero-shot CTA is explored                      performance on this task. Other following works [18, 37], however,
alongside fine-tuning a Llama-7B model on the task of CTA. The                       point that the self-correction ability does not show consistent be-
authors evaluate different ways of sampling rows, serializing tables                 havior among datasets. They point that the technique is expensive
and like Chorus propose their own method of remapping the out-                       as the model should be prompted more than once and the improve-
of-vocabulary answers of the model. In RACOON [48] a retrieval                       ment in the tasks were due to the non-optimal prompts used in the
augmented method is explored where prompts are augmented with                        first run of the model.
relevant information retrieved from a KG. In Table-GPT [29], the
authors aim at creating a generalist model in order to increase the                  3    Experimental Setup
performance across multiple table tasks. For this they fine-tune                    This section introduces the datasets and models that we use in the
ChatGPT on general structure understanding, such as retrieving                      experiments as well as the evaluation metrics. The code, prompts,
certain rows or columns and on a variety of table tasks such as                     data, and responses from the LLMs are available in the Github
schema matching, entity matching and data imputation. Similarly,                    repository1 accompanying this paper.
in TableLlama [54] a Llama-7B model is fine-tuned on six table                         Datasets. In our experiments we use three datasets: SOTAB
tasks, two of which are CTA and CPA. In Jellyfish [52] a Llama-                     V2 CTA2 , the WikiTables-TURL [12] dataset, which we will refer
2-13B variant further pre-trained on the Open-Platypus dataset                      as WikiTURL throughout the paper, and the Limaye [30] dataset.
is fine-tuned on four tasks such: error detection, data imputation,                 SOTAB V2 CTA is a large heterogeneous CTA dataset with tables
schema matching and entity matching and the model is tested on                      that were collected from 44,268 different websites and are spread
CTA. In contrast to existing papers on prompting and fine-tuning                    over 17 topical domains. Altogether, the SOTAB V2 dataset contains
LLMs for the task of CTA, in our paper we focus on investigating                    over 40,000 training tables. For our experiments, we down-sample
the use of knowledge generation prompting and self-refinement                       the dataset by choosing five domains out of the 17: Book, Recipe,
strategies and how we can use them in both a non-fine-tuning                        Restaurant, Movie and Product. To work in the scenario with lim-
and fine-tuning scenario. We focus not on generalization, but on                    ited amounts of training data, we reduce the number of training
improving the performance of the task of CTA. A following work to                   examples in the training set to 20 columns per label resulting in
Table-GPT, Table-specialist [50] notes that generalist models come                  698 training tables (see Table 1). WikiTURL CTA is a large dataset
at the cost of performance loss for individual table tasks and build                created by Deng et al. [12] by annotating tables from the WikiTables
specialist models. However, CTA is not experimented on.                             corpus [3] using Freebase [4]. Similarly to SOTAB V2, we down-
    Prompting techniques. Knowledge generation prompting is ex-                     sample WikiTURL by limiting tables to five domains: film, music,
plored by Liu et al. [32] to generate knowledge facts about common-                 book, food and broadcast. We again limit the amount of training
sense reasoning tasks. They conduct knowledge generation in two                     data to 20 columns per label resulting in 809 training tables. The
steps, where in the first step a T5 and a GPT-3 model are prompted                  last dataset we use is the Limaye dataset [30]. The tables are gath-
to output some knowledge about questions while being presented                      ered from Wikipedia pages and we use the version annotated by
with some demonstrations and in the second step they augment                        Efthymiou et al. [15] using the DBpedia [1] vocabulary. We split
their prompts with this generated knowledge. For tasks such as                      the 212 total tables into a training and test set, and use the training
code generation and reasoning, the concept of self-correction [38]                  set as a validation set when necessary. The main statistics of all
is tested with the goal of correcting in a post-processing step the                 datasets are summarized in Table 1. For SOTAB V2 and WikiTURL,
initial output of the LLMs. In [34], tasks such as sentiment rever-                 we show the statistics for both the full and down-sampled sets,
sal, dialogue response, code optimization and readability benefit                   marked with the suffix -ds in the table.
from the self-refinement as the LLMs successfully refine previous
answers, while the task of math reasoning is not improved. Paul et                  1 https://github.com/wbsg-uni-mannheim/TabAnnGPT
                                                                                     2 https://webdatacommons.org/structureddata/sotab/v2/
                                                                                                                                    Korini and Bizer


    Models. To test our methods, we select four models: two open-
source Llama-3.1 models, Llama-3.1-8B-4-bit 3 and Llama-3.1-70B-4-
bit 4 and two OpenAI models, gpt-4o-mini-2024-07-18 and gpt-4o-
2024-03-15. For the fine-tuning experiments with gpt-4o we use
the available gpt-4o-2024-08-06 model. For brevity, in the paper we
will refer to these models as Llama-8B, Llama-70B, gpt-mini and
gpt-4o respectively. For fine-tuning the open-source models we
use the Unsloth5 and Huggingface6 libraries while for the OpenAI
models we use the Langchain7 library. We set the temperature of
the models to 0 for OpenAI models and 0.001 for the Llama-3.1
models in order to reduce randomness.
    Serialization. The tables in the prompts are serialized in mark-
down format. We include only the first five rows of a table in the
prompts. We restrict the number of words in the table cells to
20 words. In datasets such as Limaye and SOTAB V2 where con-
text columns (columns not annotated) are available, we include
the columns as well and we ask for the classification only of the
columns in the test set. In WikiTURL and Limaye, where column
headers as well as table description text is available, we do not use
this information as we want to focus on a scenario with missing
metadata. We therefore substitute the column names to “‘Column
1", “Column 2", etc.
    Evaluation Metrics. The CTA task in the SOTAB V2 dataset is                      Figure 2: Example of a zero-shot prompt.
treated as a multi-class classification problem with a class imbalance.
For this reason, we use as our main metric the Micro-F1 score. The
WikiTables-TURL and Limaye datasets treat CTA as a multi-label               Table 2: Baselines’ Micro-F1 results on three datasets.
classification problem and also include class imbalance. Therefore,
in addition to Micro-F1 we also report the Hamming score as an             Dataset        Setup       Ll-8B    Ll-70B     gpt-mini       gpt-4o
additional multi-label metric. Both open-source models are run 3
times and we report the average metrics of the three runs. Similarly,                     0-shot       56.0      67.4        69.4          80.9
for our fine-tuning experiments, we run fine-tuning with open-             SOTAB V2       self-con.    55.2      67.5        70.6          80.0
source models three times with three different seeds and report the                       5-shot       59.3      64.6        63.4          81.8
average metric. We do not re-map the out-of-vocabulary answers                            0-shot       66.0      76.7        76.5          82.6
to the label space but treat the out-of-vocabulary answers as errors.      Limaye         self-con.    66.7      77.8        80.8          84.3
In addition to F1, we report precision and recall for all experiments                     5-shot       90.2      81.5        91.2          89.4
in the GitHub repository.
                                                                                          0-shot       15.0      54.0        53.3          55.3
                                                                                          5-shot       40.4      54.8        56.0          61.5
4     Zero-shot, Few-shot and Self-consistency
                                                                           WikiTURL       0-hier       31.8      57.3        61.0          70.0
      Baselines                                                                           self-con.    36.3      58.4        61.6          69.2
In this section, we present our baselines and the results on the cho-                     5-hier       43.6      56.1        58.5          63.7
sen datasets. Our first baseline is zero-shot prompting. A zero-shot
prompt includes a task description where the label set is presented,
task instructions on how to carry the annotation and the JSON
format the model should respond with, and the input table. In the         test and training tables. To compute this similarity, we embed the
case of Llama models, we do not include task instructions in the          test and training tables by using OpenAI’s text-embedding-3-small
prompt as initial experiments showed that instructions harmed the         model, without including the ground truth labels. We then compute
performance of these models. An example of a zero-shot prompt is          the cosine similarity between the embedding vectors and choose for
shown in Figure 2 which includes the serialization of the table in        each test table the 5 most similar training tables to use as demonstra-
Figure 1 and an example response from the LLM (assistant message).        tions to the LLM. Our third baseline is self-consistency prompting
The second baseline is few-shot prompting, where we present to the        introduced by Wang et al. [47]. This technique consists of prompt-
model 5 demonstrations picked from the training set. We pick the          ing the model multiple times to generate different answers and use
demonstrations for each test table based on the similarity between        majority voting for selecting the final answer. In our experiments,
                                                                          we run the LLMs 3 times with three different temperatures, 0, 0.5
3 https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit
                                                                          and 0.7, and for each column we select the label that was predicted
4 https://huggingface.co/unsloth/Meta-Llama-3.1-70B-Instruct-bnb-4bit
5 https://docs.unsloth.ai/                                                more than once in these three runs.
6 https://github.com/huggingface/transformers                                Results. The results of the baseline experiments are shown in
7 https://www.langchain.com/                                              Table 2. Observing the WikiTURL label set, we notice that the labels
Evaluating Knowledge Generation and Self-Refinement Strategies for LLM-based Column Type Annotation


follow a hierarchy, therefore we manually construct a label hierar-                 Table 3: Number of inference tokens (Inference) and costs
chy without using the ground truth, and experiment by including                     (Infer. Cost), and annotation cost per column (Cost/Column)
this hierarchy information in the prompts. In the table, we denote                  of baselines for gpt-4o.
with -hier the results of adding the hierarchy information in the
prompt. We observe that by including the hierarchy information                           Dataset                           0-shot        self-cons.   5-shot
for all models we have a large increases from 3.3-16.8% in F1 score
                                                                                                         Inference          270K              810K     1,047K
in the zero-shot setting, with the larger increases (>10% F1) for                        SOTAB V2
                                                                                                        Infer. Cost         $0.87             $2.61      $2.73
Llama-8B and gpt-4o. Although the increase becomes smaller in
                                                                                                      Cost/Column          $0.001            $0.004    $0.004
the few-shot prompting case, the models benefit with an additional
1.3-3.2% F1.                                                                                             Inference         33K                 99K       90K
                                                                                         Limaye
   A general pattern that we observe is that in SOTAB V2 and Wik-                                       Infer. Cost      $0.09                $0.28     $0.23
iTURL, including 5 demonstrations improves the performance of                                         Cost/Column      $0.0008               $0.002    $0.002
the smaller Llama-8B model over the zero-shot scenario. On the
                                                                                                         Inference          476K            1,428K      625K
other hand, when these demonstrations are fed to larger models,                          WikiTURL
                                                                                                        Infer. Cost         $1.29             $3.89     $1.63
the F1 score is either similar or less than the zero-shot scenario.
                                                                                                      Cost/Column          $0.001           $0.003     $0.002
In contrast, in the Limaye dataset in all cases when we include
5-shots the F1 increases to around 90%. To understand the differ-
ence in this behavior, we calculate the average cosine similarity                   Table 4: SOTAB V2 labels with more than 5 errors for 0 and
of the demonstrations we include in the prompts for all datasets.                   5-shot prompting for gpt-4o, and their difference (Δ0-shot).
We find out that the average similarity of the test tables to the
5 selected demonstrations is higher in Limaye, with an average
cosine similarity of 0.755 than in SOTAB V2 and WikiTURL where                                Label               0-shot       5-shot        Δ0-shot
this average similarity is 0.654 and 0.648 respectively. This smaller                         Mass                    25            3           -22
similarity could be the reason of the smaller increases of few-shot                           Distance                20            9           -11
prompting for the SOTAB V2 and WikiTURL datasets. Regarding                                   Number                  13            9            -4
self-consistency prompting, we notice that in most cases we have                              weight                  11            12          +1
similar results to zero-shot prompting.                                                       ItemList                10            1            -9
   Error Analysis. To gain more insight into the differences be-                              Time                    10            5            -5
tween the methods, we conduct an error analysis of the results                                Energy                  9             5            -4
of zero-shot prompting and five-shot prompting scenarios on the                               ProductModel            7             7             0
SOTAB V2 dataset. The labels with more than 5 errors are shown                                uniText                 7             9           +2
in Table 4 for both methods. We notice the errors have a long-tail                            QuantitativeValue       6             2            -4
distribution, where 90% of the labels have 5 or less errors. In zero-                         Photograph              1             14          +13
shot prompting, there are 10 labels out of 50 where gpt-4o has made
more than 5 errors, while in few-shot prompting this number falls
to 6 labels. Comparing both methods, we notice that 7 labels out of
                                                                                    tokens are also 3 times higher, making this technique not efficient
10 are improved with five-shot prompting. The increase however
                                                                                    in both cost and F1 score. Similarly, for 5-shot prompting we have
of the errors for the Photograph label (from 1 to 14 errors) in the
                                                                                    small increases/decreases in F1 score in two out of three datasets
five-shot scenario makes the final difference between both methods
                                                                                    for the larger models while the token usage increases by at least
only 0.9% F1. We find out that the Photograph label which is used
                                                                                    1.3 times.
to annotate columns that include URLs pointing to images, are
confused with the label URL. The demonstrations in the prompts
did not help the LLM as the embedding based search for similar
                                                                                     5    Self-Refinement via Knowledge Generation
columns picked URL columns instead of Photograph columns to                               Prompting
show as demonstrations. We report the full set of errors in our                     Liu et al. [32] introduce the concept of generated knowledge prompt-
repository.                                                                         ing, where knowledge facts are generated for commonsense tasks
   Costs. We present the costs of the three prompting techniques                    to aid in the generation of the answer by the LLM. Inspired by this
in Table 3. We report the total number of (input) tokens required for               work, in this section we experiment with the idea of augmenting
annotating all tables in the test set, the total inference cost for gpt-            our prompts with generated label definitions. A label definition
4o-2024-08-06 where the input tokens without prompt caching are                     is one or more sentences that describe the meaning of a label in
priced at $2.5/1M tokens 8 (as of January 2025) and the inference cost              the dataset vocabulary and what values it can be used to annotate.
per single annotated column (Costs/Column). From the perspective                    The labels can have different, more specific meanings in different
of the F1 score, self-consistency and zero-shot prompting have                      datasets influenced by the annotators’ guidelines used to create
small differences between them, but on the token perspective, as                    the dataset. These specific meanings can be unknown to the LLMs.
self-consistency consists of running the LLMs 3 times, the inference                Motivated by the idea that we can guide the generation of the an-
                                                                                    notation based on the specific meaning of a label in a dataset, we
8 https://openai.com/api/pricing/                                                   test augmenting our prompts with generated label definitions.
                                                                                                                                    Korini and Bizer


5.1    Definition Generation and Refinement
We generate three types of label definitions using three different
setups which we refer to as initial definitions, demonstration defini-
tions, and error-based comparative definitions. We explain how we
generate the three types of definitions below:
   (1) Initial Definitions. The initial definitions serve as our base-
line definitions and we generate them by prompting the LLM to
give a definition for each label in the label set. The initial definitions,
therefore, contain the knowledge that the LLM has gained about
the terms during its pre-training. An example of the prompt used
to generate the initial definition for the label “BookName" is shown
in the first part of Figure 3. We feed to the LLM a system message            Figure 3: Prompts for definition generation using background
containing the task description and a human message where we ask              knowledge (initial) and demonstrations (demonstration).
the model to generate a definition about the term.
   (2) Demonstration Definitions. With the idea to fit the defini-
tions to the meaning that the labels have in a specific dataset, we
generate demonstration definitions by using demonstrations from
the training set. This means that when prompting the LLM, for each
label we show 3 random demonstrations of the label and ask the
model to generate the definition based on the shown demonstra-
tions. These definitions reflect, therefore, not only the background
knowledge of the LLM about the term, but also the specific usage
of the label in the dataset. In Figure 3, we show the prompt that we
use for generation in the second part of the figure. In this case we
feed to the LLM the same system message as before that includes
the task description, and the human message asking the generation
of the definition based on the demonstrations shown.
   (3) Error-based Comparative Definitions. In this setup, we
test the idea of generating comparative definitions that contain
tips on how to distinguish different labels from each other. This
is motivated by the challenge of labels that have close semantic
meanings and which differ in small aspects. We generate the com-
parative definitions by extracting errors that are made when we
run CTA on the validation set. This setup consists of three steps: (i)
Firstly, we classify the validation set using zero-shot prompting. (ii)
Secondly, we extract the columns that were wrongly annotated and
group them under their correct label. (iii) Finally, for each label we
feed the LLM the false positives and false negatives of the labels, 3
random demonstrations of the label from the training set in order             Figure 4: Example of an error-based refinement prompt for
to inform the model of the correct usage of the label, and we ask             the label “BookDescription".
the model to generate tips on how to distinguish the label from the
other labels that it was confused with. For example, if a column is
labeled as RecipeDescription but its correct label was Review, we ask         demonstration definition based on the information given (shown
the model to generate tips of how to distinguish between the label            in Figure 4). We refer to these definitions as refined definitions.
Review and RecipeDescription. We show an example of the prompt                   Generation details. We use the gpt-4o-2024-03-15 model to
for this generation in our repository.                                        generate and refine definitions. To test the definitions, we use our
   Error-based Refinement. We further test the idea of the model              zero-shot prompts and add the label definitions in the task de-
self-refining the demonstration definitions based on errors made              scription after we present the label set. For the OpenAI models we
on the validation set by the usage of these definitions. This setup           include all the definitions in the prompt, while for the two Llama
consists of 3 steps: (i) Firstly, we classify the validation set by using     models we include only the 10 most similar definitions to the test
prompts augmented with the demonstration definitions. (ii) Secondly,          tables. The similarity is calculated by embedding the definitions as
we extract the errors that were made for each label. (iii) Finally,           well as the test tables without the ground truth, and selecting for
for each label, we show an LLM the false positives and false nega-            each test table 10 definitions that are most similar by cosine simi-
tives of the label, 3 random demonstrations from the training set to          larity. The model used for generating the embeddings is OpenAI’s
show the model the correct way of using the label, the demonstra-             text-embedding-3-small model. The decision is influenced by initial
tion definition for the label, and we ask the model to update the             experiments where the inclusion of all definitions in the prompt
                                                                              for the Llama models damaged the performance of CTA.
Evaluating Knowledge Generation and Self-Refinement Strategies for LLM-based Column Type Annotation


                                                                                    Table 5: SOTAB V2 and Limaye Micro-F1 results testing four
                                                                                    types of definitions and the difference of 0 and 5-shot sce-
                                                                                    nario to the best method marked with bold (Δ0-shot/Δ5-shot).

                                                                                       Dataset          Setup      Ll-8B     Ll-70B        gpt-mini       gpt-4o
                                                                                                        0-shot     56.0           67.4       69.4           80.9
                                                                                                        initial    55.0           64.3       71.7           79.3
                                                                                       SOTAB V2         demos.     58.3           70.4       72.9           82.6
                                                                                                        refined    59.8           72.0       75.1           85.4
                                                                                                        compar.    55.4           64.1       70.3           83.7
                                                                                                        Δ0-shot    +3.8           +4.6      +5.7            +4.5
                                                                                                        Δ5-shot    +0.5           +7.4      +11.7           +3.6
                                                                                                        0-shot     66.0           76.7       76.5           82.6
                                                                                       Limaye
                                                                                                        initial    63.6           77.8       75.7           82.8
                                                                                                        demos.     66.1           81.6       77.7           86.8
                                                                                                        refined    79.1           84.9       80.2           88.4
                                                                                                        compar.    77.3           76.6       80.5           85.0
                                                                                                        Δ0-shot    +13.1          +8.2       +4.0           +5.8
                                                                                                        Δ5-shot    -11.1          +3.4       -10.7          -1.0


                                                                                    Table 6: Micro F1 (F1) and Hamming Score (HS) results on
                                                                                    WikiTURL testing four types of definitions and the difference
                                                                                    of 0 and 5-shot scenario to the best method marked with bold
                                                                                    (Δ0-sh/Δ5-sh).

                                                                                                      Ll-8B        Ll-70B            gpt-mini          gpt-4o
                                                                                      Setup       F1      HS      F1       HS        F1     HS       F1       HS

Figure 5: Example of initial, refined and comparative defini-                         0-shot     31.8     25.5    57.3     52.5     61.0    51.2     70.0    63.2
tions for the label “Review".                                                         5-shot     43.6     40.3    56.1     52.9     58.5    55.5     63.8    60.6
                                                                                      initial    29.8     23.1    47.5     44.1     60.4    50.9     69.8    65.9
                                                                                      dem.       35.3     28.8    51.5     47.7     61.6    52.2     72.2    67.9
   Examples of Generated Definitions. In Figure 5, we show a                          refine     42.6     39.5    49.3     46.0     65.5    59.9     72.4    68.1
textual comparison between initial, refined and comparative defi-                     comp.      33.2     25.6    48.8     44.9     62.2    57.1     71.6    68.7
nitions for the label “Review". We notice that in both initial and
refined definitions we have a descriptive sentence about the term,                    Δ0-sh      +10      +14     -5.8     -4.8     +4.5    +8.7     +2.4    +4.9
while the comparative definition is based mostly on keywords and                      Δ5-sh      -1.0     -0.8    -4.6     -5.2     +7.0    +4.4     +8.6    +7.5
what the column values should contain to be able to be annotated
with the label Review. While in refined definitions we have men-
tions of other labels as seen in the last sentence of the definition,                baseline. On the other hand, including the demonstration definitions
the comparative definitions include a more detailed analysis of two                  in the prompts increase the F1 score by an average of 2.4% in 11 out
labels. Finally, the initial definition includes a general overview of               of 12 setups compared to 0-shot, with the smaller improvement for
the meaning of term review, while in the demonstration definitions                   the Limaye dataset using the Llama-8B model with an increase of
the definition is fitted to the training set as the domains mentioned,               0.1% and the largest improvement for gpt-4o Limaye results with an
books and products, are domains in the SOTAB V2 dataset. We                          increase of 4.2%. The refined definitions bring in 10 out of 12 cases
make all the generated definitions available in our repository.                      an additional average increase of 3.9% to the F1 score compared to
                                                                                     the demonstration definitions. Comparing the usage of the refined
5.2    Results and Cost Analysis                                                     definitions to the zero-shot scenario (Δ0-shot in the tables), we
The results of using our four types of definitions on the SOTAB                      have an overall increase in F1 score of at least 2.4%. Overall, in 10
V2 and Limaye datasets are listed in Table 5, while the results for                  out of 12 cases, the refined definitions help the models reach the
the WikiTURL dataset are listed in Table 6. From the results, we                     highest F1 score out of all other definitions. In contrast to our idea
see that the inclusion of the definitions generated only from the                    that comparative definitions can help the models distinguish better
background knowledge of the model harms the performance of all                       between the different labels, comparative definitions do not reach a
the tested models in three datasets when compared to the zero-shot                   higher F1 score than refined definitions in 11 out of 12 cases.
                                                                                                                                     Korini and Bizer


Table 7: SOTAB V2 labels with more than 5 errors for 0-shot               Table 8: Number of generation and inference tokens and their
and knowledge prompting with refined definitions for gpt-                 costs, and annotation cost per column for knowledge prompt-
4o, and their difference (Δ0-shot).                                       ing with demonstration, refined and comparative definitions
                                                                          on gpt-4o.
        Label                 0-shot     refined    Δ0-shot
                                                                              Dataset                          demos      refined      comp.
        Mass                     25         11         -14
        Distance                 20         17          -3                                     Generation         30K      1,399K        440K
                                                                              SOTAB V2
        Number                   13         14         +1                                        Inference     1,384K      1,607K      3,337K
        weight                   11         10          -1                                     Gener. Cost       $0.07       $3.50       $1.10
        ItemList                 10         1           -9                                      Infer. Cost      $3.72       $4.27       $8.61
        Time                     10         13         +3                                     Cost/Column      $0.006      $0.007      $0.014
        Energy                   9          8           -1                                               F1       82.6        85.4        83.7
        ProductModel             7          6           -1
                                                                                               Generation         17K      3,347K        645K
        uniText                  7          1           -6                    WikiTURL
                                                                                                 Inference     2,932K      4,801K      5,622K
        QuantitativeValue        6          2           -4
                                                                                               Gener. Cost       $0.04       $8.36       $1.61
                                                                                                Infer. Cost      $7.43       $12.1       $14.1
                                                                                              Cost/Column      $0.010      $0.016      $0.019
   Comparing few-shot prompting to the demonstration definitions,                                        F1       72.2        72.4        71.6
we observe that for SOTAB V2 and WikiTURL for the larger models
                                                                                               Generation           4K      213K          39K
gpt-mini and gpt-4o, using demonstrations to generate demonstra-              Limaye
                                                                                                 Inference       212K       258K         267K
tion definitions is more beneficial then using these demonstrations
                                                                                               Gener. Cost       $0.01      $0.53        $0.10
in few-shot prompting, with an increase of 0.8-9.5% F1. Further-
                                                                                                Infer. Cost      $0.54      $0.65        $0.68
more, using refined definitions brings an increase of at least 3.6%
                                                                                              Cost/Column       $0.005     $0.006       $0.006
compared to few-shot prompting for these two models and datasets
                                                                                                         F1       86.8       88.4         85.0
(Δ5-shot in the tables). For the Limaye dataset, this pattern can not
be found as for 3 out of 4 models, the definitions are not better
performing than few-shot prompting. Overall, we do not find one
method that works best for all models and all datasets.                   the latter includes the tokens needed for classifying our test sets.
   Error Analysis. To check in more detail how the error-based            Alongside the number of tokens, we report their respective total
refinement method improves the score for CTA, we compare the              costs when using the gpt-4o-2024-08-06 model priced at $2.5/1M
errors that gpt-4o makes when we use zero-shot prompting com-             tokens (as of January 2025). Lastly, we report the average inference
pared to using the refined definitions in the prompt. We report the       cost per annotated column (Cost/Column in the table). From the
labels with more than 5 errors in Table 7 for the SOTAB V2 dataset.       table, we can observe that demonstration definitions have the lowest
In zero-shot prompting, we have 10 labels that have more than 5           generation cost as well as the lowest inference cost. The difference
errors, while this number decreases to 7 when using the refined           between the inference costs of demonstration and refined definitions
definitions. Overall the inclusion of the refined definitions helps       are similar for the three datasets (0.001-0.006 difference in cost per
in decreasing the errors in 8 out of 10 high-errors labels. These         annotated column). This makes the refined definitions the most
decreases in errors contribute to the increase of 4.5% F1 score com-      performant method as the F1 score is also highest for this method on
pared to zero-shot prompting. Regarding the WikiTURL dataset, we          two out of three datasets. On the other hand, comparative definitions
notice that we have a high number of False Positives (FPs) errors.        have a high inference cost compared to the other definitions, making
The CTA problem in WikiTURL is multi-label, and the model can             this method not useful in applications with large number of tables.
choose to predict more than one label per column. Comparing zero-
shot prompting and refined definitions, we notice that when we            6   Self-Correction
include the definitions into the prompt, the model is more reluctant      In this section, we test a self-correction [38] strategy for correcting
to predict more labels, making the precision of the model higher          an LLM’s initial classification. For this approach, we apply a two-
and bringing the large increase of 4.9% in the Hamming Score              step pipeline. In the first step, we instruct the model to annotate
compared to the zero-shot scenario (see Table 6). Out of 5 labels         the columns of the test set. In the second step, we initialize a model
that have the highest errors broadcast.artist, broadcast.broadcast,       with the role of a reviewer, and we feed to this reviewer model the
people.person, music.musical_group, organization.organization and         label space, test tables and the classification done by the previous
film.film_director, 4 out of 5 labels are improved by at least 8 errors   model for the tables. This is done one table at a time, meaning
when using the refined definitions.                                       the we pass in one prompt only one input table. We prompt this
   Costs. We report the costs of generating and using demonstration,      model to generate a review where it should explain for each test
refined and comparative definitions for the three datasets in Table 8.    column the reason why the previous model is correct or incorrect
We report token usage separated into generation and inference             on choosing a certain label. The JSON format that we expect the
tokens, where the former includes the tokens used to generate the         model to generate the answer is {column_name: [label, explana-
definitions as well as the classification of the validation set, and      tion]}, where explanation contains the review of the model for each
Evaluating Knowledge Generation and Self-Refinement Strategies for LLM-based Column Type Annotation


                                                                                    Table 9: Micro-F1 results of the self-correction pipeline for
                                                                                    SOTAB and Limaye and Hamming Score for WikiTURL.

                                                                                      Dataset         Prompt    Ll-8B     Ll-70B     gpt-mini     gpt-4o
                                                                                                      0-shot     53.6      68.6         68.5        81.6
                                                                                      SOTABV2         demos.     58.4      68.9         71.8        84.6
                                                                                                      compar.    53.0      68.5         69.2        87.1
                                                                                                      Δ0-shot    -2.4      +1.2         -0.9         +1
                                                                                                      Δdemos.    +0.1      -1.5         -1.1         +2
                                                                                                      Δcomp.     -2.3      +0.9         -1.1        +3.4
                                                                                                      0-shot     55.9      73.4         77.8        82.9
                                                                                      Limaye          demos.     56.5      67.3         74.5        88.5
                                                                                                      compar.    60.8      81.3         81.7        84.9
                                                                                                      Δ0-shot     -10       -3.3        +1.3        +0.3
                                                                                                      Δdemos.     -9.6     -14.3        -3.2        +1.7
                                                                                                      Δcomp.     -16.5     +4.7         +1.2        -0.1
                                                                                                      0-shot     24.3      51.7         51.7        63.0
                                                                                      WikiTurl        demos.     30.9      47.9         54.1        66.8
                                                                                                      compar.    23.5      51.4         55.3        63.2
                                                                                                      Δ0-shot    -1.2      -0.8         +1.6        -0.2
                                                                                                      Δdemos.    +2.1      +0.2         +1.9        -1.1
                                                                                                      Δcomp.     -2.1      +6.5         -1.8        -5.5




                                                                                    the whole set of comparative definitions. We provide selected defini-
                                                                                    tions based on the first model’s classification response. For example,
                                                                                    in Figure 6 the classification model of the first step has classified the
                                                                                    columns in this table with the label “ProductDescription". Based on
Figure 6: Self-correction: Example of a reviewer model                              this classifiation we provide the comparative definition of the label
prompt and its response (AI Message).                                               “ProductDescription" i.e. tips how to distinguish the “ProductDe-
                                                                                    scription" label from other labels. The idea behind selecting these
                                                                                    definitions is to make the model reason on the different labels that
                                                                                    the first model could have mistaken the “ProductDescription" label
column. The prompt in the first step follows the same zero-shot                     with. In this case the classification responses included in the prompt
prompt of Figure 2. An example of a prompt for the reviewer model                   are taken from the results of zero-shot prompting in Section 4.
in the second step is shown in Figure 6. In the system message, we                     Results and Costs. The results of the three setups of the self-
pass the task description as well as some task instructions that                    correction pipeline are reported in Table 9. In the table, we report
detail in which format the model should answer. We then pass the                    the difference to each method’s one-step counterpart, for example
label set, input table (from the test set) and the response from the                we report the difference between 0-shot prompting to 0-shot self-
classification model in step one. In the human message that follows                 correction (Δ0-shot). Generally, the self-correction pipeline does
we ask the model to give a review based on the information given                    not improve one-step CTA when tested on the Llama and gpt-mini
in the previous message.                                                            models. On the larger gpt-4o model we observe in Limaye and
   In our experiments, we test the reviewer model in three scenar-                  in SOTAB an increase of at least 1.7% F1 when self-correction is
ios: (i) zero-shot scenario: shown in Figure 6, we show the model                   paired with demonstration definitions. We list the costs of the self-
the label set, the input table and the classification of zero-shot                  correction pipeline using the gpt-4o model in Table 10. From the
prompting (from Section 4) for this input table. (ii) knowledge                     three setups, we notice that using selective comparative definitions
prompting scenario with demonstration definitions: in addition to                   is more efficient token-wise than the demonstration definitions
the previous information in the zero-shot scenario, we provide to                   as the cost per column (Cost/Column) is lower. Comparing self-
the reviewer model the previously generated demonstration defi-                     consistency (see Table 3) and 0-shot self-correction, we see that the
nitions and the classification of the model using these definitions                 cost per column of self-correction is higher as the model gives an
from Section 5. (iii) knowledge prompting scenario with selected                    explanation of the changes it makes to the previous classification.
comparative definitions: similar to the last scenario, we provide                   The F1 score between these two methods is similar, however both
comparative definitions in the prompt. However we do not provide                    methods are less efficient than one-step 0-shot prompting.
                                                                                                                                Korini and Bizer


Table 10: Number of generation and inference tokens and
their costs, and annotation cost per column for 3 setups of
the self-correction pipeline for gpt-4o.

     Dataset                          0-shot    demos      comp.
                      Generation           -       30K      440K
     SOTAB V2
                        Inference      608K      2863K      846K
                      Gener. Cost          -      $0.07     $1.10
                       Infer. Cost     $2.06      $7.93     $2.76
                     Cost/Column      $0.003     $0.012    $0.004
                      Generation           -       17K      645K
     WikiTURL
                        Inference      983K      5897K     1456K
                      Gener. Cost          -      $0.04     $1.61
                       Infer. Cost     $2.87      $15.1     $4.09
                     Cost/Column      $0.004      $0.02    $0.005
                      Generation           -         4K      39K
     Limaye
                        Inference       64K       430K       83K
                      Gener. Cost          -      $0.01     $0.10
                       Infer. Cost     $0.18      $1.09     $0.23
                     Cost/Column      $0.001     $0.009    $0.001


7    Fine-tuning
In this section, we experiment with fine-tuning the four LLMs tested
in previous sections and investigate whether it is beneficial to use      Figure 7: Training examples from the three fine-tuning sets.
the previously generated definitions within the fine-tuning process.
The goal of integrating the definitions is to help the model adapt to
the specific meanings that the labels have in a dataset. We compare             the definition of BookName. The JSON response that the
this setup to the simple fine-tuning scenario, where we fine-tune               model should learn to generate in this setup is {column_name:
the LLMs only on the CTA task and check if this simple fine-tuning              [label, explanation]}.
is enough to adapt the model to the datasets’ vocabularies.                 (3) Multi-task fine-tuning. In this set, we keep the two tasks
   We build three different training sets for fine-tuning:                      of CTA and definition generation separated. We combine the
    (1) Simple fine-tuning. In the simple fine-tuning set, we fine-             simple set with a definition generation set, where the model
        tune the models on the CTA task using our zero-shot prompts             should learn to generate the demonstration definitions. For
        shown in Figure 2. Based on initial experiments, we leave out           example, for the SOTAB V2 dataset, this fine-tuning set has
        the instructions when we fine-tune the models as they do                a total of 748 examples, 698 of which are the annotated ta-
        not impact the results of the model and keep the instructions           bles of the CTA training set (shown in Table 1), while 50 are
        only when fine-tuning the OpenAI models for SOTAB V2.                   the definition generations which corresponds to the total
        For this set, we expect the model to learn to generate the              number of labels in the SOTAB V2 dataset. In Figure 7, in the
        answers in the following JSON format: {column_name: label}.             last block we show two examples from the set, one which
    (2) Fine-tuning with definitions. With the motivation that                  shows an example of the CTA task where the model should
        including the label definitions into the training process can           classify the columns of a table, and the other shows the def-
        help the model adjust better to the dataset vocabulary, we              inition generation task where the model should generate
        modify the simple fine-tuning set to include an explanation             the definition of the term “postal code". In the figure, we
        in the JSON response alongside the correct label for the                show for the definition generation task a prompt without
        column. The explanations are constructed by using the label             demonstrations. In our experiments, we also test a version
        definitions as the reason why a label is correct for annotating         of the multi-task training set where we include some demon-
        a column. We build the explanation by combining a prefix                strations in the definition generation prompt. We name this
        with the label definition: “Label [label] is correct because            variation as multi-task with demonstrations. For the CTA task,
        the term [label definition]". The label definitions that we             the model should generate the answer in the JSON format
        use are the demonstration definitions that we generated in              {column_name: label}, while definitions generation is a text
        Section 5. An example can be seen in the second part of                 generation task.
        Figure 7. In the assistant message that the model should            To test the fine-tuned models, we use two prompting techniques:
        learn to generate, Column 1 is classified as BookName and         zero-shot and knowledge generation prompting. In zero-shot
        the explanation why this label is the correct annotation is       prompting, we use the zero-shot prompt in Figure 2. In knowledge
Evaluating Knowledge Generation and Self-Refinement Strategies for LLM-based Column Type Annotation


Table 11: Fine-tuning results on SOTAB V2 and WikiTURL using zero and knowledge prompting. Numbers in bold represent
the method with the highest score for each prompting technique. We report the differences of the best zero-shot prompting
result of fine-tuned models to the best prompting with definitions results of fine-tuned models (Δ 0-shot fine-tuned).

                                                           SOTAB V2                                                  WikiTURL
                                           Ll-8B     Ll-70B      gpt-mini       gpt-4o         Ll-8B           Ll-70B        gpt-mini        gpt-4o
  Setup
                                            F1         F1           F1            F1         F1     HS        F1    HS       F1   HS        F1    HS
  Zero-shot Prompt
  simple fine-tuning                        77.9       86.4         87.0          87.8      62.5      57.8    64.3   61.1    67.3   64.1    71.1   67.4
  fine-tuning-with-definitions              71.4       85.4          -             -        60.0      57.4    64.0   61.1     -      -       -      -
  multi-task fine-tuning                    77.3       87.8         87.0           -        64.1      60.0    66.4   63.0    64.4   61.2     -      -
  multi-task-with-demonstrations            80.7       86.9          -             -        63.1      59.2    60.2   57.3     -      -       -      -
  Δ 0-shot (not fine-tuned)                 +24.7     +20.4         +17.6        +6.9      +32.3      +34.5   +9.1   +10.5   +6.3   +12.9   +1.1   +4.2
  Prompts with Definitions
  fine-tuned + comparative defs             80.8       85.8         89.1         90.0       70.1      66.1    65.6   62.7    65.4   62.0    74.1   71.0
  fine-tuned + demonstration defs           80.3       85.6         87.0         89.1       65.0      60.8    65.0   62.1    66.4   63.1    72.3   68.7
  fine-tuned + refined defs                 81.3       86.1         87.2         91.8       65.1      61.0    64.4   61.4    63.3   60.2    74.0   70.3
  Δ 0-shot fine-tuned                       +0.6       -1.7         +2.1         +4.0       +6.0      +6.1    -0.8   -0.3    -0.9    -1     +3.0   +3.6


generation prompting, we use the methods described in Section 5.1                   to the simple set. This set is also the most expensive token-wise, as
to generate demonstration, comparative and refined definitions. For                 the label definitions are repeated as many times as the number of
each dataset, we use the corresponding gpt-4o model fine-tuned                      examples in the training set. For the OpenAI models, due to limited
on the best performing set to generate the definitions. By testing                  resources for fine-tuning the models, we test on gpt-mini only the
knowledge prompting, the goal would be to investigate whether                       multi-task set that brought a small increase to the Llama models.
augmenting prompts with generated definitions can help further                      We notice from these runs that this set does not improve but can
adapt the fine-tuned models to the dataset vocabularies, or if the                  also harm the performance of the model, as seen when fine-tuning
knowledge is already gained through the fine-tuning process.                        gpt-mini with the WikiTURL dataset. We therefore only run simple
   Fine-tuning Details. When fine-tuning open-source models,                        fine-tuning with the large gpt-4o model.
we use a learning rate of 1e-4, a batch size of 16 for the small Llama-                In the second part of Table 11, we report the results of using
8B model and a batch size of 8 for the larger Llama-70B model. We                   knowledge prompting on the highest performing fine-tuned model
train the models for 10 epochs using a maximum input length of                      for each model and dataset. From the results, we notice that we
5020. We use QLoRA [13] for fine-tuning and test three LoRA ranks                   have a positive impact on the large gpt-4o model: for both datasets
and alphas [8, 16, 32] as well as LoRA dropouts [0, 0.05, 0.1]. From                we have an increase of at least 3% in F1 when we use the error-
our hyperparameter search, we notice that a rank and alpha of 32                    based definitions: comparative and refined definitions. Using these
and a dropout of 0.1 achieves the highest performance for both                      definitions on the smaller fine-tuned models, does not impact the
datasets and both Llama models. The OpenAI models are trained                       performance of the models, and we conclude that the models have
using the default parameters for 3 epochs and a batch size of 1.                    already gained some knowledge about the vocabulary from fine-
   Results. The results of the fine-tuning experiments are reported                 tuning and the additional definitions do not impact the annotation.
in Table 11. In the first part of the table we present the results of               There is one exception for the small fine-tuned 8B model on the
fine-tuning LLMs using our four fine-tuning sets and testing them                   WikiTURL dataset, when paired with comparative definitions the
using zero-shot prompting. Fine-tuning all models brings a large                    model reaches the same performance as fine-tuning the large gpt-4o
increase in the metrics for both datasets, from 6.3% up to 32.3%                    model with the simple fine-tuning set.
in the F1 score. The largest increases (>20%) can be noticed for                       Error Analysis. In Table 12, we report for the fine-tuning sce-
the Llama-8B model on both datasets. There is one exception for                     nario the labels with more than 5 errors of gpt-4o for zero-shot
the WikiTURL dataset and the gpt-4o model, where the increase                       and knowledge prompting with refined definitions on the SOTAB
from the zero-shot scenario is only 1.1%. This small increase can be                V2 dataset. The number of errors is less than in the previous non-
attributed to the multi-label problem, where in the training set we                 fine-tuning scenarios, amounting to 5 labels. From the table we
have different combinations of labels than in the test set.                         can observe that using the refined definitions, we have decreases
   Fine-tuning the Llama models with the multi-task sets, there                     in 4 out of 5 labels, with labels such as weight, QuantitativeValue
is a small increase in F1 score compared to fine-tuning with the                    and unitCode still having more than 5 errors and recurring from
simple sets, on average a 2% F1 increase on both datasets. On the                   previous sections. We also notice an improvement of the long tail
other hand, using the definitions as explanations in the fine-tuning-               labels: in the zero-shot scenario we have 21 labels with no errors,
with-definitions set hurts the model performance when compared                      and this number improves to 30 labels when refined definitions are
                                                                                                                                       Korini and Bizer


Table 12: SOTAB V2 labels with more than 5 errors for the                  Fine-tuning or knowledge prompting without fine-tuning? Com-
fine-tuned models tested with 0-shot and knowledge prompt-              paring the previous methods from Table 8 to the 0-shot fine-tuning
ing with refined definitions on gpt-4o.                                 scenario, we can see that using knowledge prompting with refined
                                                                        definitions in a non-fine-tuning scenario has a lower total cost for
   Label                 ft-0-shot    ft-refined     Δft-0-shot         SOTAB V2 and WikiTURL than the fine-tuning scenario. However,
                                                                        the cost per column of the 0-shot fine-tuning scenario which is
   Duration                  21             0              -21
                                                                        0.002 for both datasets is lower than the cost per column of the
   weight                    13            11               -2
                                                                        refined definitions which stands at 0.007 and 0.016 for SOTAB V2
   Identifier                11             8               -4
                                                                        and WikiTURL respectively (from Table 8). We can conclude from
   QuantitativeValue         10            10               0
                                                                        this that in scenarios with small datasets such as SOTAB V2 and
   unitCode                   9             8               -1
                                                                        WikiTURL, knowledge prompting is more efficient cost-wise and
                                                                        performance-wise reaches a similar score to fine-tuning. In scenar-
Table 13: SOTAB V2 and WikiTURL token usage analysis for                ios with a large amount of tables and columns, 0-shot fine-tuning
the gpt-4o model for fine-tuning scenario tested with zero-             becomes more efficient. For example, if the amount of columns
shot prompting and with error-based definitions.                        in a dataset exceeds 94009 , the fine-tuning scenario becomes the
                                                                        cheaper of the two options.
                                                                           Zero-shot or Knowledge Prompting when using fine-tuned mod-
    Dataset                          0-shot     refined    comp.        els? The highest F1 scores in the fine-tuning scenario for both
                             FT      1,895K      1,895K    1,895K       SOTAB V2 and WikiTURL are reached when fine-tuned models are
    SOTAB V2                                                            tested using error-based definitions-augmented prompts. The sets
                    Generation             -       928K     385K
                      Inference        268K      1,023K    1,383K       of comparative and refined definitions have a small difference in
                        FT Cost        $47.4       $47.4    $47.4       F1 score between them, however from the inference cost we can
                    Gener. Cost            -       $3.48    $1.45       conclude that refined definitions are the most efficient token-wise
                     Infer. Cost       $1.28       $3.90    $5.26       and performance-wise between them. The cost per annotated col-
                   Cost/Column       $0.002      $0.007    $0.009       umn is also higher for comparative definitions, which means that
                              F1        87.8        91.8    90.0        in applications with large amount of tables, this method is more
                                                                        expensive.
                             FT       801K         801K     801K
    WikiTURL
                    Generation            -      2,912K     626K
                                                                        8    Conclusion
                      Inference       473K       3,799K    4,457K
                        FT Cost       $20.0        $20.0    $20.0       In this paper, we aim to evaluate knowledge generation and self-
                    Gener. Cost           -        $10.9    $2.35       refining strategies for LLM-based CTA. The methods that we test
                     Infer. Cost      $1.88        $14.3    $16.8       include generation of label definitions with knowledge prompting,
                   Cost/Column       $0.002      $0.020    $0.023       self-correction and self-refining generated label definitions. We
                             HS        67.4         70.3    71.0        conclude that there is no best strategy and the best performing
                                                                        method depends on the dataset/model combination. We show that
                                                                        generated definitions increase the F1 score of the models in 11 out
                                                                        of 12 cases by an average of 2.4% compared to zero-shot prompting,
used. Overall, these improvements in the number of errors brings        while using our error-based self-refinement method to enhance
the 4% increase to the SOTAB V2 dataset, bringing the F1 score to       definitions brings an additional average increase of 3.9% in 10 out
91.8%. For WikiTURL, we observe similar patterns as in the non-         of 12 cases. In our fine-tuning setup, we test integrating the label
fined-tuning scenario. We have less false positives when we use         definitions into the fine-tuning process and find that this integration
the refined definitions as the model does not predict as many labels    can bring an average increase of 2% to the Llama models. We further
per column as with zero-shot prompting, which brings an increase        conclude that fine-tuning the LLMs is more efficient for use cases
of 2.9% in Hamming Score and in the F1 score. Out of 6 labels with      requiring a large amount of tables to be annotated (>9000 columns)
most errors, all of them improve when using refined definitions.        compared to using knowledge prompting with refined definitions
   Costs. In Table 13, we report the token usage and costs for          in the non-fine-tuning scenario. The ability of the LLMs for self-
testing the fine-tuned gpt-4o models in a zero-shot scenario as well    correction proved useful for the large gpt-4o model when paired
as in a knowledge prompting scenario with refined and comparative       with error-based definitions. For the other models and for zero-
definitions. We report the generation, inference and fine-tuning        shot prompting the results were not consistent and the additional
tokens. As before, the generation tokens include the tokens used        self-correction step mostly harmed the performance of the model.
for generating/refining the definitions as well as classifying the      Finally, using the fine-tuned models in combination with the self-
validation set. The inference tokens include the tokens used to         refinement method, increased the F1 score of two datasets on the
classify the test set, while the fine-tuning tokens include the total   gpt-4o model by at least 3% compared to zero-shot prompting the
tokens used in fine-tuning. The cost of fine-tuning the model is        fine-tuned model.
$25/1M training tokens and the usage of the fine-tuned gpt-4o
model is $3.75/1M tokens (as of January 2025). The Cost/Column          9 Calculated using the Cost/Column of both methods and fine-tuning costs of the
denotes the inference cost per annotation.                              SOTAB V2 dataset
Evaluating Knowledge Generation and Self-Refinement Strategies for LLM-based Column Type Annotation


9     Artifacts                                                                            [21] Xiaoqi Jiao, Yichun Yin, Lifeng Shang, Xin Jiang, Xiao Chen, Linlin Li, et al. 2020.
                                                                                                TinyBERT: Distilling BERT for Natural Language Understanding. In Findings of
We make our code, prompts, data, generated definitions and re-                                  the Association for Computational Linguistics EMNLP 2020. 4163–4174.
sponses from the LLMs available in our Github repository10 in the                          [22] Ernesto Jiménez-Ruiz, Oktie Hassanzadeh, Vasilis Efthymiou, Jiaoyan Chen, and
                                                                                                Kavitha Srinivas. 2020. SemTab 2019: Resources to Benchmark Tabular Data
folder “KnowledgeSelfRefinementForCTA".                                                         to Knowledge Graph Matching Systems. In Proceedings of The Semantic Web.
                                                                                                514–530.
References                                                                                 [23] Azanzi Jiomekong and Brice Foko. 2022. Towards an Approach Based on Knowl-
                                                                                                edge Graph Refinement for Tabular Data to Knowledge Graph Matching.. In
 [1] Sören Auer, Christian Bizer, Georgi Kobilarov, Jens Lehmann, Richard Cyganiak,             SemTab@ ISWC. 111–122.
     and Zachary Ives. 2007. Dbpedia: A nucleus for a web of open data. In international   [24] Moe Kayali, Anton Lykov, Ilias Fountalis, Nikolaos Vasiloglou, et al. 2023. CHO-
     semantic web conference. Springer, 722–735.                                                RUS: Foundation Models for Unified Data Discovery and Exploration. arXiv
 [2] Roberto Avogadro, Marco Cremaschi, et al. 2021. MantisTable V: A novel and                 preprint arXiv:2306.09610 (2023).
     efficient approach to Semantic Table Interpretation.. In SemTab@ ISWC. 79–91.         [25] Aamod Khatiwada, Grace Fan, Roee Shraga, Zixuan Chen, et al. 2023. Santos:
 [3] Chandra Sekhar Bhagavatula, Thanapon Noraset, and Doug Downey. 2015. Tabel:                Relationship-based semantic table union search. Proceedings of the ACM on
     Entity linking in web tables. In International Semantic Web Conference. Springer,          Management of Data 1, 1 (2023), 1–25.
     425–441.                                                                              [26] Keti Korini and Christian Bizer. 2023. Column Type Annotation using ChatGPT.
 [4] Kurt Bollacker, Colin Evans, Praveen Paritosh, Tim Sturge, and Jamie Taylor.               In Joint proceedings of workshops at the 49th International Conference on Very
     2008. Freebase: a collaboratively created graph database for structuring human             Large Data Bases (VLDB 2023).
     knowledge. In Proceedings of the 2008 ACM SIGMOD international conference on          [27] Keti Korini, Ralph Peeters, and Christian Bizer. 2022. SOTAB: The WDC Schema.
     Management of data. 1247–1250.                                                             org Table Annotation Benchmark. Semantic Web Challenge on Tabular Data to
 [5] Alexander Brinkmann and Christian Bizer. 2025. Automated Self-Refinement                   Knowledge Graph Matching (SemTab), CEUR-WS. org (2022).
     and Self-Correction for LLM-based Product Attribute Value Extraction. arXiv           [28] Sven Langenecker, Christoph Sturm, Christian Schalles, and Carsten Binnig. 2024.
     preprint arXiv:2501.01237 (2025).                                                          Pythagoras: Semantic Type Detection of Numerical Data in Enterprise Data Lakes.
 [6] Adriane Chapman, Elena Simperl, Laura Koesten, George Konstantinidis, et al.               (2024).
     2020. Dataset search: a survey. The VLDB Journal 29, 1 (2020), 251–272.               [29] Peng Li, Yeye He, Dror Yashar, Weiwei Cui, Song Ge, Haidong Zhang, et al.
 [7] Jiaoyan Chen, Ernesto Jiménez-Ruiz, Ian Horrocks, and Charles Sutton. 2019.                2023. Table-GPT: Table-tuned GPT for Diverse Table Tasks. arXiv preprint
     Colnet: Embedding the semantics of web tables for column type prediction. In               arXiv:2310.09263 (2023).
     Proceedings of the AAAI Conference on Artificial Intelligence, Vol. 33. 29–36.        [30] Girija Limaye, Sunita Sarawagi, and Soumen Chakrabarti. 2010. Annotating and
 [8] Jiaoyan Chen, Ernesto Jiménez-Ruiz, Ian Horrocks, and Charles Sutton. 2019.                searching web tables using entities, types and relationships. Proceedings of the
     Learning semantic annotations for tabular data. arXiv preprint arXiv:1906.00781            VLDB Endowment 3, 1-2 (2010), 1338–1347.
     (2019).                                                                               [31] Jixiong Liu, Yoan Chabot, Raphael Troncy, Viet-Phi Huynh, et al. 2023. From
 [9] Martin Pekár Christensen, Aristotelis Leventidis, Matteo Lissandrini, Laura Di             tabular data to knowledge graphs: A survey of semantic table interpretation tasks
     Rocco, et al. 2025. Fantastic Tables and Where to Find Them: Table Search in               and methods. Journal of Web Semantics 76 (2023), 100761.
     Semantic Data Lakes. In Proceedings 28th International Conference on Extending        [32] Jiacheng Liu, Alisa Liu, Ximing Lu, Sean Welleck, Peter West, Ronan Le Bras,
     Database Technology, EDBT 2025, Barcelona, Spain, March 25-28, 2025. 397–410.              et al. 2021. Generated knowledge prompting for commonsense reasoning. arXiv
[10] Marco Cremaschi, Roberto Avogadro, David Chieregato, et al. 2022. s-elBat: A               preprint arXiv:2110.08387 (2021).
     Semantic Interpretation Approach for Messy taBle-s.. In SemTab@ ISWC. 59–71.          [33] Jixiong Liu and Raphaël Troncy. 2019. DAGOBAH: an end-to-end context-free
[11] Ioannis Dasoulas, Duo Yang, Xuemin Duan, and Anastasia Dimou. 2023.                        tabular data semantic annotation system. SemTab@ ISWC (2019).
     TorchicTab: Semantic Table Annotation with Wikidata and Language Models. In           [34] Aman Madaan, Niket Tandon, Prakhar Gupta, Skyler Hallinan, et al. 2023. Self-
     Proceedings of the Semantic Web Challenge on Tabular Data to Knowledge Graph               refine: Iterative refinement with self-feedback. Advances in Neural Information
     Matching (SemTab 2023).                                                                    Processing Systems 36 (2023), 46534–46594.
[12] Xiang Deng, Huan Sun, Alyssa Lees, You Wu, and Cong Yu. 2020. TURL: Ta-               [35] Fatemeh Nargesian, Erkang Zhu, Renée J Miller, Ken Q Pu, and Patricia C Arocena.
     ble Understanding through Representation Learning. Proceedings of the VLDB                 2019. Data lake management: challenges and opportunities. Proceedings of the
     Endowment 14, 3 (Nov. 2020), 307–319.                                                      VLDB Endowment 12, 12 (2019), 1986–1989.
[13] Tim Dettmers, Artidoro Pagnoni, Ari Holtzman, and Luke Zettlemoyer. 2024.             [36] Phuc Nguyen, Natthawut Kertkeidkachorn, Ryutaro Ichise, and Hideaki Takeda.
     Qlora: Efficient finetuning of quantized llms. Advances in Neural Information              2019. Mtab: Matching tabular data to knowledge graph using probability models.
     Processing Systems 36 (2024).                                                              arXiv preprint arXiv:1910.00246 (2019).
[14] Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova. 2019. BERT:         [37] Theo X Olausson, Jeevana Priya Inala, Chenglong Wang, Jianfeng Gao, and
     Pre-Training of Deep Bidirectional Transformers for Language Understanding. In             Armando Solar-Lezama. 2023. Is Self-Repair a Silver Bullet for Code Generation?.
     Proceedings of the 2019 Conference of the North American Chapter of the Association        In The Twelfth International Conference on Learning Representations.
     for Computational Linguistics: Human Language Technologies, Volume 1. 4171–           [38] Liangming Pan, Michael Saxon, Wenda Xu, Deepak Nathani, et al. 2023. Auto-
     4186.                                                                                      matically correcting large language models: Surveying the landscape of diverse
[15] Vasilis Efthymiou, Oktie Hassanzadeh, Mariano Rodriguez-Muro, and Vassilis                 self-correction strategies. arXiv preprint arXiv:2308.03188 (2023).
     Christophides. 2017. Matching web tables with knowledge base entities: from           [39] Debjit Paul, Mete Ismayilzada, Maxime Peyrard, Beatriz Borges, et al. 2024. RE-
     entity lookups to entity embeddings. In The Semantic Web–ISWC 2017: 16th                   FINER: Reasoning Feedback on Intermediate Representations. In Proceedings of
     International Semantic Web Conference, Vienna, Austria, October 21–25, 2017,               the 18th Conference of the European Chapter of the Association for Computational
     Proceedings, Part I 16. Springer, 260–277.                                                 Linguistics. 1100–1126.
[16] Benjamin Feuer, Yurong Liu, Chinmay Hegde, and Juliana Freire. 2023. ArcheType:       [40] Ralph Peeters, Aaron Steiner, and Christian Bizer. 2025. Entity Matching using
     A Novel Framework for Open-Source Column Type Annotation using Large                       Large Language Models. In Proceedings 28th International Conference on Extending
     Language Models. arXiv preprint arXiv:2310.18208 (2023).                                   Database Technology, EDBT 2025, Barcelona, Spain, March 25-28, 2025. 529–541.
[17] Or Honovich, Uri Shaham, Samuel R. Bowman, and Omer Levy. 2022. Instruc-              [41] Anish Das Sarma, Lujun Fang, Nitin Gupta, Alon Y Halevy, et al. 2012. Finding
     tion Induction: From Few Examples to Natural Language Task Descriptions.                   related tables.. In SIGMOD Conference, Vol. 10. 2213836–2213962.
     arXiv:2205.10782 [cs] (2022).                                                         [42] Yuchen Su, Davood Rafiei, and Behrad Khorram Nazari. 2023. SAND: Semantic
[18] Jie Huang, Xinyun Chen, Swaroop Mishra, Huaixiu Steven Zheng, et al. 2024.                 Annotation of Numeric Data in Web Tables. In Proceedings of the 32nd ACM
     Large Language Models Cannot Self-Correct Reasoning Yet. In The Twelfth Inter-             International Conference on Information and Knowledge Management. 2342–2351.
     national Conference on Learning Representations.                                      [43] Yoshihiko Suhara, Jinfeng Li, Yuliang Li, Dan Zhang, Çağatay Demiralp, Chen
[19] Madelon Hulsebos, Kevin Hu, Michiel Bakker, Emanuel Zgraggen, Arvind Satya-                Chen, et al. 2022. Annotating columns with pre-trained language models. In
     narayan, Tim Kraska, et al. 2019. Sherlock: A Deep Learning Approach to Seman-             Proceedings of the 2022 International Conference on Management of Data. 1493–
     tic Data Type Detection. In Proceedings of the 25th ACM SIGKDD International               1503.
     Conference on Knowledge Discovery & Data Mining. 1500–1508.                           [44] Mohamed Trabelsi, Jin Cao, and Jeff Heflin. 2021. SeLaB: Semantic labeling with
[20] Hiroshi Iida, Dung Thai, Varun Manjunatha, and Mohit Iyyer. 2021. TABBIE:                  BERT. In 2021 International Joint Conference on Neural Networks (IJCNN). IEEE,
     Pretrained Representations of Tabular Data. In Proceedings of the 2021 Conference          1–8.
     of the North American Chapter of the Association for Computational Linguistics:       [45] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones,
     Human Language Technologies. 3446–3456.                                                    Aidan N Gomez, et al. 2017. Attention is All you Need. In Proceedings of the
                                                                                                Advances in Neural Information Processing Systems, Vol. 30.
                                                                                           [46] Petros Venetis, Alon Halevy, Jayant Madhavan, Marius Pasca, et al. 2011. Recov-
10 https://github.com/wbsg-uni-mannheim/TabAnnGPT                                               ering Semantics of Tables on the Web. Proceedings of the VLDB Endowment 4, 9
                                                                                                                                                            Korini and Bizer


     (2011).                                                                             [51] Dan Zhang, Yoshihiko Suhara, Jinfeng Li, Madelon Hulsebos, Çağatay Demiralp,
[47] Xuezhi Wang, Jason Wei, Dale Schuurmans, Quoc V Le, et al. 2023. Self-                   and Wang-Chiew Tan. 2020. Sato: Contextual Semantic Type Detection in Tables.
     Consistency Improves Chain of Thought Reasoning in Language Models. In                   13, 12 (jul 2020), 1835–1848.
     The Eleventh International Conference on Learning Representations.                  [52] Haochen Zhang, Yuyang Dong, Chuan Xiao, and Masafumi Oyamada. 2023.
[48] Lindsey Linxi Wei, Guorui Xiao, and Magdalena Balazinska. 2024. RACOON:                  Jellyfish: A large language model for data preprocessing. arXiv preprint
     An LLM-based Framework for Retrieval-Augmented Column Type Annotation                    arXiv:2312.01678 (2023).
     with a Knowledge Graph. In NeurIPS 2024 Third Table Representation Learning         [53] Shuo Zhang and Krisztian Balog. 2020. Web table extraction, retrieval, and
     Workshop.                                                                                augmentation: A survey. ACM Transactions on Intelligent Systems and Technology
[49] Tianxing Wu, Shengjia Yan, Zhixin Piao, Liang Xu, Ruiming Wang, and Guilin               (TIST) 11, 2 (2020), 1–35.
     Qi. 2016. Entity linking in web tables with multiple linked knowledge bases.        [54] Tianshu Zhang, Xiang Yue, Yifei Li, and Huan Sun. 2024. TableLlama: Towards
     In Semantic Technology: 6th Joint International Conference, JIST 2016, Singapore,        Open Large Generalist Models for Tables. In Proceedings of the 2024 Conference
     Singapore, November 2-4, 2016, Revised Selected Papers 6. Springer, 239–253.             of the North American Chapter of the Association for Computational Linguistics:
[50] Junjie Xing, Yeye He, Mengyu Zhou, Haoyu Dong, Shi Han, et al. 2024. Table-              Human Language Technologies. 6024–6044.
     LLM-Specialist: Language Model Specialists for Tables using Iterative Generator-
     Validator Fine-tuning. arXiv preprint arXiv:2410.12164 (2024).

