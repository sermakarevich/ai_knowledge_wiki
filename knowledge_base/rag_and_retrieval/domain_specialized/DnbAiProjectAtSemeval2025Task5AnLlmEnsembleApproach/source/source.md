# DNB-AI-Project at SemEval-2025 Task 5: An LLM-Ensemble Approach
Source: https://arxiv.org/abs/2504.21589
Kind: pdf
Fetched: 2026-10-17T05:16:18.059562+00:00
Tool: pdftotext
Research-Target: tags: the keyword-generate then embed-and-map-to-vocabulary pipeline, thresholds, numbers, what failed
Topic: rag_and_retrieval

                                          DNB-AI-Project at SemEval-2025 Task 5: An LLM-Ensemble Approach
                                                            for Automated Subject Indexing

                                                               Lisa Kluge                                Maximilian Kähler
                                                       Deutsche Nationalbibliothek                    Deutsche Nationalbibliothek
                                                       Frankfurt am Main, Germany                         Leipzig, Germany
                                                           l.kluge@dnb.de                              m.kaehler@dnb.de



                                                               Abstract                          main strategy of our system is to leverage the ex-
                                                                                                 isting capabilities of off-the-shelf foundational or
                                             This paper presents our system developed for        instruction-tuned open-weight LLMs. In contrast
                                             the SemEval-2025 Task 5: LLMs4Subjects:




arXiv:2504.21589v1 [cs.CL] 30 Apr 2025
                                                                                                 to our previous work, the key contribution of this
                                             LLM-based Automated Subject Tagging for
                                             a National Technical Library’s Open-Access          system is that it does not rely on only one LLM,
                                             Catalog. Our system relies on prompting a           but a combination of different language models
                                             selection of LLMs with varying examples of          along with varying prompts to generate the sub-
                                             intellectually annotated records and asking the     ject terms. We found this ensemble approach to
                                             LLMs to similarly suggest keywords for new          dramatically improve the performance of our sys-
                                             records. This few-shot prompting technique          tem. To handle the challenge of the controlled
                                             is combined with a series of post-processing
                                                                                                 vocabulary unknown to the LLMs, we first gener-
                                             steps that map the generated keywords to the
                                             target vocabulary, aggregate the resulting sub-     ate free keywords with generative LLMs and then
                                             ject terms to an ensemble vote and, finally, rank   map these onto the vocabulary with a smaller em-
                                             them as to their relevance to the record. Our       bedding model.
                                             system is fourth in the quantitative ranking in        The official quantitative results put us in fourth
                                             the all-subjects track, but achieves the best re-   place, the qualitative results even in first place. We
                                             sult in the qualitative ranking conducted by sub-   think that our approach provides valuable insights
                                             ject indexing experts.                              into the chances and bounds of the few-shot prompt-
                                                                                                 ing approach, showing that competitive results are
                                         1   Introduction
                                                                                                 possible without fine-tuning and large training cor-
                                         The LLMs4Subject task (D’Souza et al., 2025)            pora, simply by combining several LLMs into an
                                         aims at utilising large language models (LLMs)          ensemble.
                                         for the task of automated subject indexing on a            Our code is publicly available.1
                                         dataset of open-access publications. Automated
                                         subject indexing is a task that helps enabling ac-      2   Background
                                         cess to user-relevant publications by identifying       Outlining the field of automated subject index-
                                         and recording their most important themes and top-      ing, Golub (2021) presented important fundamen-
                                         ics in the tagged subject terms. The ever-growing       tals, approaches and best practices for the task.
                                         number especially of digital publications requires      Referring to it as index term assignment, Erbs
                                         reliable automated systems for this task, which has     et al. (2013) compared and combined two strate-
                                         become infeasible to achieve manually. In our pre-      gies to perform this task: multi-label classification
                                         vious work on automated subject indexing on a           (MLC) and keyword extraction. Detecting separate
                                         similar dataset (Kluge and Kähler, 2024), we found      strengths, their results aligned with Toepfer and
                                         that the performance of LLMs, while succesfully         Seifert (2020), who also found the combination of
                                         applied to a range of other tasks (Zhao et al., 2023;   approaches to be beneficial.
                                         Yang et al., 2024; Patil and Gudivada, 2024), was          Regarding frameworks for automated subject
                                         not yet on par with classical supervised machine        indexing, the Annif system (Suominen, 2019) is
                                         learning methods. Therefore, it is important to do      an important contribution. Annif has established
                                         further research on the capabilities of LLMs in this      1
                                                                                                     https://github.com/
                                         context.                                                deutsche-nationalbibliothek/semeval25_
                                            Rather than fine-tuning models ourselves, the        llmensemble
methods built in, like Omikuji2 , which is based
on partitioned-label-tree-method Bonsai (Khanda-
gale et al., 2020), or MLLM3 , a lexical approach
building on Medelyan (2009)’s Maui.
   In earlier work (Kluge and Kähler, 2024), we
presented experiments with a closed-source LLM
on automated subject indexing, but the two baseline
methods implemented in Annif mentioned above
were found to be as good as or even outperform our
LLM-based method.
   LLMs have also been utilised for MLC (Peskine
                                                       Figure 1: Illustration of our LLM-ensemble approach.
et al., 2023; D’Oosterlinck et al., 2024; Zhu and
Zamani, 2024) and keyword extraction (Maragheh
et al., 2023; Lee et al., 2023).                       and by introducing an LLM-powered ranking step
   Recently, building ensembles or fusioning (the      as in D’Oosterlinck et al. (2024).
results of) LLMs has been addressed as a promising     3.1    Complete
research direction. There are different works shar-
                                                       The first step in our subject indexing system, com-
ing the idea of exploiting the individual strengths
                                                       plete, is the generation of keywords following the
and diminishing the weaknesses in different LLMs
                                                       few-shot paradigm, similar to the procedure in Lee
(Jiang et al., 2023b; Lu et al., 2023; Wang et al.,
                                                       et al. (2023). The complete-step is repeated over a
2023; Fang et al., 2024; Wan et al., 2024). Explor-
                                                       range of diverse off-the-shelf open-weight LLMs
ing the goal of building ensembles, Tekin et al.
                                                       and prompts with varying few-shot examples. Our
(2024) aimed at maximising diversity and effi-
                                                       plan and intention of employing a broad variety of
ciency, whereas Chen et al. (2023) targeted the
                                                       models and prompts are twofold. In comparison to
reduction of inference cost. Not only LLMs have
                                                       a single-model single-prompt setting, we aim to:
been combined, but also prompts (Pitis et al., 2023;
Hou et al., 2023). Combining both prompts and             • Improve recall with an overall greater set of
models on the task of phishing detection, Trad and          generated subject terms in the ensemble.
Chehab (2024) contrasted prompt-based ensembles           • Improve precision by utilising the overlap of
(with one prompt and several LLMs), model-based             various model×prompt combinations.
ensembles and an ensemble consisting of a mixture      Each prompt consists of an instruction and a set
of prompts and models.                                 of 8-12 examples illustrating how to perform the
                                                       subject indexing task with example texts and their
3       System Overview                                gold-standard subject terms.
Our system is an enhancement from our previous            Details for LLM selection and the composition
LLM-based subject indexing approach, described         of the few-shot prompts will be discussed in Sec-
in Kluge and Kähler (2024). In total, it consists of   tions 4.3 and 4.4.
5 stages, complete, map, summarise, rank and com-      3.2    Map
bine, as depicted in the overview in Figure 1. At
its core, the system approaches the subject index-     Keywords generated in the first stage are mapped
ing task as a keyword generation problem which         to controlled subject terms in the target vocabu-
is solved by a few-shot prompting LLM procedure.       lary using a word embedding model as in Zhu and
As these generated keywords are a priori not re-       Zamani (2024).
stricted to the target vocabulary, a mapping stage        For our map-stage, we used Chen et al. (2024)’s
with a smaller word embedding model is needed as       BGE-M3-embeddings. Both generated keywords
a supplementary step. In comparison to our previ-      and target vocabulary are embedded with the same
ous approach, we have extended the system by com-      model.4 To perform nearest neighbour search, we
bining multiple LLMs and prompts to an ensemble        uploaded the embeddings to a Weaviate5 vector
                                                          4
                                                             We embedded the keywords and vocabulary entries with-
    2
    https://github.com/tomtung/omikuji                 out integrating them into a context sentence (which we did in
  3                                                    our previous approach).
    https://github.com/NatLibFi/Annif/
                                                           5
wiki/Backend:-MLLM                                           https://weaviate.io/
storage enabling efficient HNSW-Search (Malkov          average from the ensemble and relevance scores.
and Yashunin, 2016) in O(log L) complexity,
where L is the vocabulary size. One feature of                   sfin = α × sens + (1 − α) × srel         (1)
the vector storage is that it may be used in a hybrid
                                                        In our experiments, we learned setting α = 0.3
search mode (Cardenas, 2025), combining vector
                                                        in equation 1 resulted in the best ranking (refer to
search and traditional BM25 search (Robertson and
                                                        Appendix A.4 for more details). In other words, the
Zaragoza, 2009). Thus, each suggested keyword
                                                        ordering of the subject terms was best when relying
is mapped to the most similar subject term and the
                                                        more on the ranking than on the summarisation.
similarity score is stored for later use in the sum-
marise-step. Matches with a low similarity score        4     Experimental Setup
can be discarded at this stage with a tunable thresh-
old, eliminating keywords not represented in the        4.1    Data Handling
vocabulary.                                             We used two randomly sampled disjoint subsets
                                                        (n = 1000) taken from the union of the develop-
3.3   Summarise                                         ment sets given in the all-subjects and the tib-core
Each prompt and model outputs its own set of            collection for optimisation and results analysis. On
predicted subject terms per document after com-         the first subset, dev-opt, we tuned parameters like
plete and map. In the subsequent summarise-             the model×prompt selection (see Section 4.5) and
step, the subject terms are aggregated over all         combine-parameter α. The second one, dev-test,
model×prompt combinations by summing the sim-           comprises the data on which we conducted our own
ilarities obtained in the map-stage (3.2). This score   evaluation. In both subsets, we included both En-
is normalised to a value between 0 and 1 by di-         glish and German texts, as well as all five text types
viding it by the overall number of model×prompt         (Article, Book, Conference, Report, Thesis), while
combinations. Hence, we obtain an ensemble score        keeping the proportions of the overall development
sens for each suggested subject term. This ensemble     set through stratified sampling.
score acts as a confidence measure of the individ-         For both input texts and prompts, we used the
ual suggestions and will be included in the final       concatenation of title and abstract as text represen-
ranking score in the later combine-stage (3.5).         tation.

                                                        4.2    Vocabulary Adaptation
3.4   Rank
                                                        When inspecting early results of our system, we
In the rank-stage, that D’Oosterlinck et al. (2024)     found that the provided vocabulary, GND-Subjects-
also incorporated in their approach on MLC, an-         all, was insufficient to represent the free keywords
other LLM is employed to rank the subject terms         resulting from the complete-stage. One particu-
by their relevance. For each predicted subject term,    lar issue was the absence of named entities, that
we ask the model to assess its relevance to the test    do appear in the full GND but not in this collec-
record at hand on a scale from 0 (not relevant) to      tion. Plausible keyword candidates, such as country
10 (extremely relevant). Normalised to a value be-      names, are missing and therefore falsely mapped
tween 0 and 1, we obtain a relevance score srel for     to unrelated subject terms. Choosing a threshold
each suggested subject term. Including this addi-       for minimum similarity between keyword and sub-
tional rank-step has two reasons: Firstly, the rele-    ject terms was not enough to prevent this kind of
vance score may improve the ensemble score that         error. Thus, we extended the vocabulary to also
is, by now, purely based on frequency and mapping       include named entities. As the full GND would
similarity. Asking an LLM to rate the suggestions       comprise over 1.3 million concepts, we chose to
also takes into account the context of the text and     only include named entities that are actually used
can thus determine the relevance of the suggestions.    in the catalogue of the DNB. In total, our extended
Secondly, this step can be an additional control step   vocabulary includes 309,417 distinct concepts (in-
for the map-stage.                                      cluding 200,035 subject terms from the all subjects
                                                        collection as well as 109,382 named entities from
3.5   Combine
                                                        the DNB-catalogue). We found that our system pro-
In the combine-stage, a final ranking score for each    duces fewer false positives if we map the named
suggested subject term is obtained as a weighted        entities cleanly to the extended GND vocabulary
      HF user      Model Name                             the few-shot demonstrations and output German
      meta-llama   Llama-3.2-3B-Instruct
                                                          keywords.
                   Llama-3.1-70B-Instruct
      mistralai    Mistral-7B-v0.1                           You can view an overview of the prompt exam-
                   Mistral-7B-Instruct-v0.3               ple sampling in Appendix A.1. You can also see the
                   Mixtral-8x7B-Instruct-v0.1
      teknium      OpenHermes-2.5-Mistral-7B
                                                          instructions for the complete- and rank-stages there.
      openGPT-X    Teuken-7B-instruct-research-v0.4       The list of examples for each prompt is available
                                                          on our system’s Github7 . The templates we used
Table 1: LLMs used for the completion on the test set.    to build the final prompt are also on our system’s
                                                          Github8 .
and exclude subject terms not belonging to the
targeted GND-Subjects-all collection afterwards.          4.5    Ensemble Optimisation
Note that this is also why we only work with the          On the dev-opt subset we ran experiments with
broader GND-Subjects-all vocabulary and not with          9 models × 15 prompts, resulting in 135 sets of
the tib-core subset.                                      subject term suggestions. However, one cannot
                                                          expect ever increasing the number of models and
4.3     Language Models                                   prompts to unlimitedly lead to better performance.
We experimented with a range of different models          Naturally, there is a tipping-point where ensem-
for the complete-step. We used Llama 3 in 3B-             ble performance deteriorates when adding more
Instruct and 70B-Instruct variants (Grattafiori et al.,   models or prompts. Also, there is a trade-off be-
2024), a few versions of Mistral 7B (Jiang et al.,        tween the number of models and prompts and the
2023a), Mixtral of Experts (Jiang et al., 2024) and       computing effort at inference time involed in the
Teuken-7B-Instruct (Ali et al., 2024). The overview       complete-step. Therefore, we conducted an addi-
of models in our final selection is presented in Ta-      tional optimisation step to find the best subset of
ble 1. We used Llama-3.1-8B-Instruct (Grattafiori         models and prompts.
et al., 2024) as the ranking model.                          Our optimisation strategy was twofold: In a first
   For the complete-stage, the number of keywords         Monte-Carlo-like approach, we repeatedly sampled
generated by the LLMs was controlled by setting           model×prompt combinations and tested their joint
the minimum number of tokens to 24 and the maxi-          performance as an ensemble, yielding a subset of
mum tokens to 100. Find the rest of the hyperpa-          50 out of 135 combinations that achieve the best
rameters affecting the LLMs on our Github6 .              precision-recall (PR) balance in terms of area un-
                                                          der the precision-recall curve (PR-AUC) on the
4.4     Prompts
                                                          dev-opt set. In a second step, we used a chain strat-
We sampled different sets of prompt examples              egy, where we iteratively removed model×prompt
from the train splits of the all-subjects and tib-core    combinations that did not contribute to the overall
datasets. To account for the multilinguality of the       performance, narrowing down the selection to 20
data, we assembled prompts with only German,              combinations. See Appendix A.2 for further re-
only English and mixed-language texts. However,           sults comparing our ensemble strategy with other
the gold-standard subject terms that we show to           strategies as in Trad and Chehab (2024). Also, see
the LLMs are always in German. Additionally, we           the impact of α on the results on the dev-test set in
also created prompts with a restricted number of          Appendix A.4.
subject terms and lemma overlap. Lemma overlap
is a measure for similarity between the example           4.6    Implementation Details
text and its subject terms, which we also used in
                                                          We used vLLM (Kwon et al., 2023) to serve the
Kluge and Kähler (2024).
                                                          LLMs in the complete- and rank-stages. Embed-
   Note that we leave the handling of multilingual-
                                                          dings for the keywords and the vocabulary were
ity completely to the LLMs. Analysing the key-
                                                          generated using HuggingFace’s Text Embeddings
words resulting from the complete-stage on dev-
test, it wasn’t the case that the models tended to           7
                                                              https://github.com/
generate English terms, but instead they followed         deutsche-nationalbibliothek/semeval25_
                                                          llmensemble/tree/main/assets/prompts
  6                                                         8
    https://github.com/                                       https://github.com/
deutsche-nationalbibliothek/semeval25_                    deutsche-nationalbibliothek/semeval25_
llmensemble/blob/main/params.yaml                         llmensemble/tree/main/assets/templates
        Team        P5      R5     F15     R50     Ravg           Team         P5      R5     F15     R20     Ravg
        Annif      0.263   0.494   0.343   0.681   0.630          DUTIR831    0.488   0.316   0.384   0.611   0.485
        DUTIR831   0.256   0.484   0.335   0.640   0.605          RUC Team    0.481   0.287   0.359   0.618   0.465
        RUC        0.230   0.438   0.302   0.642   0.586          Annif       0.457   0.301   0.363   0.577   0.448
        icip       0.198   0.387   0.262   0.596   0.530          jim         0.404   0.287   0.335   0.545   0.426
        Ours       0.246   0.471   0.323   0.579   0.563          Ours        0.526   0.339   0.412   0.615   0.509


Table 2: Official quantitative results for top five teams   Table 3: Official qualitative ranking of the top five teams
on the all-subjects task.                                   (case 2).


Inference9 . As previously stated, we used Weavi-           are by far the worst category for our system with
ate10 as vector storage. To create our pipeline and         F1@5=0.157. One reason for this could be the
to manage our experiments, we used DVC (Ku-                 absence of articles in most of our prompts. All
prieiev et al., 2025).                                      other text types achieve an F1@5 of at least 0.318.
                                                            Interestingly, Articles are the best record type for
5       Results                                             the other leading teams, F1@5-wise.

5.1      Quantitative Findings                              5.2   Qualitative Findings
Table 2 shows the quantitative results on the all-          Table 3 shows the overall results for the top five
subjects data of our system and the highest-ranking         teams in the qualitative ranking. Here, we see our
other teams sorted by averaged recall (Ravg ). In           system in the top position. In particular, the eval-
this metric, we are in fourth position. Note that           uation scenario (case 2) that eliminates those key-
our approach, in contrast to supervised MLC al-             words that are technically correct but irrelevant puts
gorithms, does not estimate a probability for each          a margin of 2.8% between our system and the sec-
subject term in the entire vocab, but rather posi-          ond best team w.r.t. F1@5. It is unsurprising that
tively suggests a set of subject terms for each docu-       the qualitative results are better than the quantita-
ment. Modifying the hyperparameters affecting the           tive ones, as our approach does not involve fine-
number of output tokens can slightly increase the           tuning to the gold-standard. Subject terms may be
number of different keywords, but our approach              helpful and specific in describing the text content,
doesn’t produce result lists of arbitrary length. For       but at the same time not follow the formal rules ap-
recall@k values with high k, the average length of          plied by TIB’s subject specialists when annotating
our submitted label lists of 18 makes these scores          the gold-standard.
less adequate to properly estimate our system’s per-           Table 8 in the Appendix shows the F1@5 scores
formance. Therefore, we also included the scores            for different subject categories. Our system was
precision@5 (P5 ), recall@5 (R5 ) and F1@5 (F15 )           rated particularly high in architecture, computer
in the table, as we find these metrics to be more           science and economics. Worst performance was in
insightful to our system’s performance. Figure 4 in         history, traffic engineering and mathematics.
the Appendix demonstrates how our system drops
                                                            5.3   Error Analysis
off early in recall, while showing competitive re-
sults for lower values of k.                                To get an understanding of the struggles our system
   Looking at the more detailed results for our sys-        faces, we put a small subset of the dev-test set un-
tem (depicted in Appendix 7), we learned that,              der manual inspection and compared our system’s
language-wise, one can observe better performance           suggested subject terms to the gold-standard. We
on the German than on the English documents                 also analysed the content of title and abstract for
(F1@5=0.332/F1@5=0.307). This could be at-                  these documents. The questions we had in mind
tributed to the facts that we use a German instruc-         while making this analysis were:
tion and that the vocabulary is presented in Ger-
                                                               • Are there groups of gold-standard subject
man. Potentially, using an English instruction and
                                                                 terms we completely miss?
translating the vocabulary to English - both for the
                                                               • Are there gold-standard subject terms that are
few-shot examples and the mapping stage - would
                                                                 difficult to infer from the given text content?
help decrease this gap. Record-type-wise, Articles
    9                                                       Upon this manual inspection, we noticed that our
     https://huggingface.co/docs/
text-embeddings-inference/index                             system benefits from two factors: specificity of a
  10
     https://weaviate.io/                                   term and its presence in the concatenated content
of title and abstract. Specific subject terms that are   to investigate more sophisticated methods for the
either directly present in the text or are paraphrased   ensemble combination.
in it seem to have the best chance of being cor-
rectly predicted. Generic subject terms are often        Acknowledgements
not found or falsely assigned (e.g. gold-standard:       We thank the anonymous reviewers for their helpful
law, found: international law, European law; gold-       feedback.
standard: agricultural policy, found: agriculture).         This work is a result of a research project at the
Still, in the list of the most frequent subjects as-     German National Library (DNB)11 . The project is
signed to the dev-test set, there are a lot of general   funded by the German Minister of State for Culture
terms, such as history, politics and culture.            and the Media as part of the national AI strategy.
   Especially when analysing results for the Article     With the AI strategy, the German federal govern-
text type, which our system performs worst on, we        ment is supporting the research, development and
noticed many gold-standard subject terms we sus-         application of innovative technologies.
pect to be difficult to directly infer from the given
text alone. For example, see the text and its as-
signed keywords in Appendix A.8. In this record, a       References
lot of words related to the keywords are mentioned       Mehdi Ali, Michael Fromm, Klaudia Thellmann, Jan
in the text (e.g. economic development/growth,            Ebert, Alexander Arno Weber, Richard Rutmann,
agriculture). The exact concepts are not in the text      Charvi Jain, Max Lübbering, Daniel Steinigen,
                                                          Johannes Leveling, Katrin Klug, Jasper Schulze
and are also not predicted by our LLM-ensemble.           Buschhoff, Lena Jurkschat, Hammam Abdelwa-
Our system relying only on the prompt examples            hab, Benny Jörg Stein, Karl-Heinz Sylla, Pavel
and the concatenation of title and abstract struggles     Denisov, Nicolo’ Brandizzi, Qasid Saleem, Anirban
with these types of more complex/abstract relation-       Bhowmick, Lennard Helmer, Chelsea John, Pedro Or-
                                                          tiz Suarez, Malte Ostendorff, Alex Jude, Lalith Man-
ships between text and subject terms. This is where       junath, Samuel Weinbach, Carolin Penke, Oleg Fila-
supervised learning approaches might have an ad-          tov, Shima Asaadi, Fabio Barth, Rafet Sifa, Fabian
vantage, as they can learn these relationships from       Küch, Andreas Herten, René Jäkel, Georg Rehm, Ste-
the training data.                                        fan Kesselheim, Joachim Köhler, and Nicolas Flores-
                                                          Herr. 2024. Teuken-7b-base & teuken-7b-instruct:
   Refer to Appendix A.8 for more details regard-         Towards european llms.
ing this error analysis.
                                                         Erika Cardenas.     Hybrid search explained [online].
                                                           2025.
6   Conclusion
                                                         Jianlv Chen, Shitao Xiao, Peitian Zhang, Kun Luo, Defu
To sum up, we have demonstrated that our ensem-             Lian, and Zheng Liu. 2024. Bge m3-embedding:
                                                            Multi-lingual, multi-functionality, multi-granularity
ble appoach is a promising way to combine the
                                                            text embeddings through self-knowledge distillation.
strengths of different models and prompts, achiev-          arXiv e-prints, page arXiv:2402.03216.
ing competitive results in the LLMs4Subjects task.
                                                         Lingjiao Chen, Matei Zaharia, and James Zou. 2023.
As we have covered a wide range of prompts and
                                                           Frugalgpt: How to use large language models while
LLMs, we expect our system to provide a good es-           reducing cost and improving performance. arXiv
timate of the results possible by prompting LLMs           e-prints, page arXiv:2305.05176.
even without fine-tuning. While our system comes
                                                         Karel D’Oosterlinck, Omar Khattab, François Remy,
with no extra training costs, a significant drawback       Thomas Demeester, Chris Develder, and Christo-
is the high cost involved in prompting multiple            pher Potts. 2024.    In-context learning for ex-
LLMs at inference time. Appendix A.9 demon-                treme multi-label classification. arXiv preprint
strates the costs of processing the documents with         arXiv:2401.12178.
each of the LLMs used in our ensemble. Particu-          Jennifer D’Souza, Sameer Sadruddin, Holger Israel,
larly larger models use up an enourmous amount of          Mathias Begoin, and Diana Slawig. 2025. Semeval-
GPU-ressources that may be infeasible in produc-           2025 task 5: Llms4subjects - llm-based automated
                                                           subject tagging for a national technical library’s open-
tive settings. In future work, we would like to fur-       access catalog. In Proceedings of the 19th Interna-
ther investigate techniques for automated prompt           tional Workshop on Semantic Evaluation (SemEval-
optimisation, such as DSPy (Khattab et al., 2023),         2025), pages 1082–1095, Vienna, Austria. Associa-
or methods belonging to the family of Parameter-           tion for Computational Linguistics.
                                                           11
Efficient-Fine-tuning (PEFT). Also we would like                https://www.dnb.de/ki-projekt
Nicolai Erbs, Iryna Gurevych, and Marc Rittberger.         Omar Khattab, Arnav Singhvi, Paridhi Maheshwari,
  2013. Bringing order to digital libraries: From           Zhiyuan Zhang, Keshav Santhanam, Sri Vard-
  keyphrase extraction to index term assignment. D-         hamanan, Saiful Haq, Ashutosh Sharma, Thomas T.
  Lib Magazine, 19(9/10):1–16.                              Joshi, Hanna Moazam, Heather Miller, Matei Za-
                                                            haria, and Christopher Potts. 2023. Dspy: Compiling
Chenhao Fang, Xiaohan Li, Zezhong Fan, Jianpeng Xu,         declarative language model calls into self-improving
  Kaushiki Nag, Evren Korpeoglu, Sushant Kumar, and         pipelines. arXiv e-prints, page arXiv:2310.03714.
  Kannan Achan. 2024. Llm-ensemble: Optimal large
  language model ensemble method for e-commerce            Lisa Kluge and Maximilian Kähler. 2024. Few-shot
  product attribute value extraction. In Proceedings         prompting for subject indexing of German medi-
  of the 47th International ACM SIGIR Conference on          cal book titles. In Proceedings of the 20th Confer-
  Research and Development in Information Retrieval,         ence on Natural Language Processing (KONVENS
  SIGIR ’24, page 2910–2914, New York, NY, USA.              2024), pages 141–148, Vienna, Austria. Association
  Association for Computing Machinery.                       for Computational Linguistics.

Koraljka Golub. 2021. Automated subject indexing: An       Ruslan Kuprieiev, skshetry, Peter Rowlands, Dmitry
  overview. Cataloging & Classification Quarterly,           Petrov, Paweł Redzyński, Casper da Costa-Luis,
  59(8):702–719.                                             David de la Iglesia Castro, Alexander Schepanovski,
                                                             Ivan Shcheklein, Gao, Batuhan Taskaya, Jorge Or-
Aaron Grattafiori, Abhimanyu Dubey, Abhinav Jauhri,          pinel, Fábio Santos, Daniele, Ronan Lamy, Aman
  Abhinav Pandey, Abhishek Kadian, Ahmad Al-                 Sharma, Zhanibek Kaimuldenov, Dani Hodovic,
  Dahle, Aiesha Letman, Akhil Mathur, Alan Schelten,         Nikita Kodenko, Andrew Grigorev, Earl, Nabanita
  Alex Vaughan, et al. 2024. The llama 3 herd of mod-        Dash, George Vyshnya, Dave Berenbaum, maykulka-
  els.                                                       rni, Max Hora, Vera, and Sanidhya Mangal. 2025.
                                                             Dvc: Data version control - git for data & models.
Bairu Hou, Joe O’Connor, Jacob Andreas, Shiyu Chang,
                                                           Woosuk Kwon, Zhuohan Li, Siyuan Zhuang, Ying
  and Yang Zhang. 2023. Promptboosting: Black-box
                                                            Sheng, Lianmin Zheng, Cody Hao Yu, Joseph E.
  text classification with ten forward passes. In Inter-
                                                            Gonzalez, Hao Zhang, and Ion Stoica. 2023. Effi-
  national Conference on Machine Learning, pages
                                                            cient memory management for large language model
  13309–13324. PMLR.
                                                            serving with pagedattention. In Proceedings of the
                                                            ACM SIGOPS 29th Symposium on Operating Systems
Albert Q. Jiang, Alexandre Sablayrolles, Arthur Men-        Principles.
  sch, Chris Bamford, Devendra Singh Chaplot, Diego
  de las Casas, Florian Bressand, Gianna Lengyel, Guil-    Wanhae Lee, Minki Chun, Hyeonhak Jeong, and
  laume Lample, Lucile Saulnier, Lélio Renard Lavaud,       Hyunggu Jung. 2023. Toward keyword generation
  Marie-Anne Lachaux, Pierre Stock, Teven Le Scao,          through large language models. In Companion Pro-
  Thibaut Lavril, Thomas Wang, Timothée Lacroix,            ceedings of the 28th International Conference on
  and William El Sayed. 2023a. Mistral 7b.                  Intelligent User Interfaces, IUI ’23 Companion, page
                                                            37–40, New York, NY, USA. Association for Com-
Albert Q. Jiang, Alexandre Sablayrolles, Antoine            puting Machinery.
  Roux, Arthur Mensch, Blanche Savary, Chris
  Bamford, Devendra Singh Chaplot, Diego de las            Keming Lu, Hongyi Yuan, Runji Lin, Junyang Lin,
  Casas, Emma Bou Hanna, Florian Bressand, Gi-               Zheng Yuan, Chang Zhou, and Jingren Zhou. 2023.
  anna Lengyel, Guillaume Bour, Guillaume Lam-               Routing to the expert: Efficient reward-guided en-
  ple, Lélio Renard Lavaud, Lucile Saulnier, Marie-          semble of large language models.
  Anne Lachaux, Pierre Stock, Sandeep Subramanian,
  Sophia Yang, Szymon Antoniak, Teven Le Scao,             Yu A. Malkov and D. A. Yashunin. 2016. Efficient
  Théophile Gervet, Thibaut Lavril, Thomas Wang,             and robust approximate nearest neighbor search us-
  Timothée Lacroix, and William El Sayed. 2024. Mix-         ing hierarchical navigable small world graphs. IEEE
  tral of experts.                                           Transactions on Pattern Analysis and Machine Intel-
                                                             ligence, 42:824–836.
Dongfu Jiang, Xiang Ren, and Bill Yuchen Lin. 2023b.
  LLM-blender: Ensembling large language models            Reza Yousefi Maragheh, Chenhao Fang, Charan Chand
  with pairwise ranking and generative fusion. In Pro-       Irugu, Parth Parikh, Jason Cho, Jianpeng Xu,
  ceedings of the 61st Annual Meeting of the Associa-        Saranyan Sukumar, Malay Patel, Evren Korpeoglu,
  tion for Computational Linguistics (Volume 1: Long         Sushant Kumar, and Kannan Achan. 2023. Llm-
  Papers), pages 14165–14178, Toronto, Canada. As-           take: Theme-aware keyword extraction using large
  sociation for Computational Linguistics.                   language models. In 2023 IEEE International Con-
                                                             ference on Big Data (BigData), pages 4318–4324.
Sujay Khandagale, Han Xiao, and Rohit Babbar.
  2020. Bonsai: diverse and shallow trees for ex-          Olena Medelyan. 2009. Human-competitive automatic
  treme multi-label classification. Machine Learning,        topic indexing. Ph.D. thesis, The University of
  109(11):2099–2119.                                         Waikato, New Zealand.
Rajvardhan Patil and Venkat Gudivada. 2024. A review        Yaxin Zhu and Hamed Zamani. 2024. Icxml: An
  of current trends, techniques, and challenges in large      in-context learning framework for zero-shot ex-
  language models (llms). Applied Sciences, 14(5).            treme multi-label classification. arXiv preprint
                                                              arXiv:2311.09649.
Youri Peskine, Damir Korenčić, Ivan Grubisic, Paolo Pa-
  potti, Raphael Troncy, and Paolo Rosso. 2023. Def-
  initions matter: Guiding gpt for multi-label classifi-
  cation. In Findings of the Association for Computa-
  tional Linguistics: EMNLP 2023, pages 4054–4063,
  Singapore. Association for Computational Linguis-
  tics.

Silviu Pitis, Michael R. Zhang, Andrew Wang, and
   Jimmy Ba. 2023. Boosted prompt ensembles
   for large language models. arXiv e-prints, page
   arXiv:2304.05970.

Stephen Robertson and Hugo Zaragoza. 2009. The prob-
   abilistic relevance framework: Bm25 and beyond.
  Foundations and Trends® in Information Retrieval,
   3(4):333–389.

Osma Suominen. 2019. Annif: Diy automated subject
  indexing using multiple algorithms. LIBER Quar-
  terly: The Journal of the Association of European
  Research Libraries, 29(1):1–25.

Selim Furkan Tekin, Fatih Ilhan, Tiansheng Huang, Si-
  hao Hu, and Ling Liu. 2024. Llm-topla: Efficient llm
  ensemble by maximising diversity.

Martin Toepfer and Christin Seifert. 2020. Fusion ar-
 chitectures for automatic subject indexing under con-
 cept drift: Analysis and empirical results on short
 texts. International Journal on Digital Libraries,
 21(2):169–189.

Fouad Trad and Ali Chehab. 2024. To ensemble or
  not: Assessing majority voting strategies for phishing
  detection with large language models. arXiv e-prints,
  page arXiv:2412.00166.

Fanqi Wan, Xinting Huang, Deng Cai, Xiaojun Quan,
  Wei Bi, and Shuming Shi. 2024. Knowledge fu-
  sion of large language models. arXiv e-prints, page
  arXiv:2401.10491.

Hongyi Wang, Felipe Maia Polo, Yuekai Sun, Souvik
  Kundu, Eric Xing, and Mikhail Yurochkin. 2023.
  Fusing models with complementary expertise. arXiv
  e-prints, page arXiv:2310.01542.

Jingfeng Yang, Hongye Jin, Ruixiang Tang, Xiao-
   tian Han, Qizhang Feng, Haoming Jiang, Shaochen
   Zhong, Bing Yin, and Xia Hu. 2024. Harnessing the
   power of llms in practice: A survey on chatgpt and
   beyond. ACM Trans. Knowl. Discov. Data, 18(6).

Wayne Xin Zhao, Kun Zhou, Junyi Li, Tianyi Tang,
 Xiaolei Wang, Yupeng Hou, Yingqian Min, Beichen
 Zhang, Junjie Zhang, Zican Dong, Yifan Du, Chen
 Yang, Yushuo Chen, Zhipeng Chen, Jinhao Jiang,
 Ruiyang Ren, Yifan Li, Xinyu Tang, Zikang Liu,
 Peiyu Liu, Jian-Yun Nie, and Ji-Rong Wen. 2023.
 A survey of large language models. arXiv preprint
 arXiv: 2303.18223.
A     Appendix                                                  • one-prompt-one-model: A best per-
                                                                  forming single model-prompt combination is
A.1     Prompt Examples and Instructions
                                                                  used.
A.1.1     Prompt Examples Sampling
                                                             All strategies include the rank step and the final
              Language    Nexamples    Nlabels   Simlemma    combination step as in our overall system descrip-
        1      German         8       random      random
        2      German         8       random      random
                                                             tion. Figure 2 shows the PR-curves for the different
        3      German         8       random      random     strategies on the dev-test set. Table 5 shows the
        4      German         8       random      random
        5      German         8       random      random     values of recall, precision and F1-score that could
        6      English        8       random      random
        7      English        8       random      random
                                                             be obtained with an (F1-)optimal calibration of
        8      English       12       random      random     the system, also marked with a cross in Figure 2.
        9      Mixed          8       random      random
        10     Mixed          8       random      random     Note, unlike the PR-curves in Figure 4, the curves
        11     Mixed         12       random      random
        12     German         8          1-2       0.7-1
                                                             in Figure 2 are not built only on the rank of the
        13     German         8          1-2       0-0.3     suggested subject terms, but also their confidence
        14     German         8         5-10       0.7-1
        15     German         8         5-10       0-0.3     scores sfin , as in Equation 1. Therefore, the curves
                                                             achieve higher precision values in comparision to
          Table 4: Prompt sampling overview.
                                                             the curves that are built on rank only.

A.1.2 Instruction for complete
The instruction we used for the complete-stage:
      Dies ist eine Unterhaltung zwischen einem intelli-
      genten, hilfsbereitem KI-Assistenten und einem
      Nutzer. Der Assistent antwortet mit Schlag-
      wörtern auf den Text des Nutzers.
      This is a conversation between an intelligent, help-
      ful AI-assistant and a user. The assistant replies
      with keywords to the text entered by the user.

A.1.3 Instruction for rank
This is the instruction we used for the rank-stage:
      Du erhälst einen Text und ein Schlagwort. Be-
      werte auf einer Skala von 1 bis 10, wie gut das
      Schlagwort zu dem Text passt. Nenne keine Be-
      gründungen. Gib nur die Zahl zwischen 1 und 10
      zurück.
      You receive a text and a keyword. On a scale from
      1 to 10, estimate how well the keyword fits to the
      text. Do not give reasons. Only reply with the
      number between 1 and 10.
                                                             Figure 2: Precision-Recall curves for different model
A.2     Ablation Study Ensemble Strategy                     and prompt combinations, evaluated as doc-averages
An interesting insight into our system is to evaluate        over our dev-test set.
the additional value of our ensembling approach.
As in Trad and Chehab (2024), we complemented                    Ensemble Strategy         Precision   Recall     F1
the top-20-set of models×prompt combinations                     top-20-ensemble              0.488    0.459    0.420
                                                                 one-model-all-prompts        0.481    0.407    0.393
with other strategies:                                           one-prompt-all-models        0.492    0.414    0.407
                                                                 one-prompt-one-model         0.461    0.385    0.380
    • top-20-ensemble: with varying models
      and prompts that generate candidates in the            Table 5: Precision, recall, F1-score for F1-optimal cali-
                                                             bration of the system w.r.t. thresholding on confidence
      complete stage.
                                                             scores and limiting on rank, computed on dev-test set.
    • one-model-all-prompts: All prompts
      are used with a single model.                             Comparing the precision-recall curves in Fig-
                                                             ure 2 , we can see that the top-20-ensemble
    • one-prompt-all-models: All models                      is well above the other strategies in the high preci-
      are used with a single prompt.                         sion as well as the high recall domain. However, in
the part of the curve where the F1-score is optimal,    combination may have low performance individ-
the ensembling strategies are quite close so that the   ually, it may still add value to an ensemble, as it
added value of the ensemble is not as pronounced        may provide a different suggestion set than other
compared to the other strategies. This may indi-        models. Indeed, for overall ensemble performance
cate that the selection of models and prompts is        we still found the Teuken model useful, probably
good (yielding high precision and high recall in        due to its unique tokenizer.
the extreme), but the weighting mechanism of the
model-prompt combinations might be improved.            A.4   Influence of α on PR-AUC
Furthermore, we may conclude that varying the                  α     1M-1P    1M-AP      1P-AM     top20
LLMs adds more value to the ensemble in contrast               0     0.239    0.285      0.297     0.301
to varying the prompts.                                        0.1   0.235    0.344      0.373     0.402
                                                               0.2   0.235    0.345      0.377     0.411
                                                               0.3   0.235    0.344      0.375     0.411
A.3   Ablation Study: Single Model                             0.4   0.234    0.340      0.369     0.408
      Performances                                             0.5   0.232    0.335      0.366     0.405
                                                               0.6   0.232    0.333      0.363     0.402
Another interesting insight into our system is                 0.7   0.231    0.330      0.359     0.397
how each different LLM combined with various                   0.8   0.230    0.327      0.355     0.394
                                                               0.9   0.229    0.324      0.350     0.391
prompts performs on its own. To illustrate the                 1.0   0.170    0.312      0.328     0.384
spread of precision and recall for the different
model×prompt combinations, see Figure 3. These          Table 6: PR-AUC scores on the dev-test set for dif-
results are computed on the bare candidate sets sug-    ferent values of α, which determines if the final rank-
                                                        ing relies more on the relevance score (α<0.5) or the
gested by the llm and mapped to the vocabulary. In
                                                        ensemble score (α>0.5). The ensembles are abbrevi-
this figure, no ranking stage has been applied.         ated: one-model-one-prompt (1M-1P), one-prompt-all-
                                                        models (1M-AP), one-prompt-all-models (1P-AM) and
                                                        top-20-ensemble (top20).


                                                        A.5   Comparing Precision-Recall Balance
                                                              among Top Five Teams
                                                        Figure 4 shows the PR curves for the top five teams
                                                        on the all-subjects task, plotting the values of preci-
                                                        sion@k and recall@k along the increasing values
                                                        of k as reported in the shared task’s leaderboard.




Figure 3: Precision-Recall Balance of single prompt-
model combinations on the dev-test sample.
                                                        Figure 4: Precision-Recall curves for the top five teams
   We can see that the most resource-intense model      on the all-subjects task.
Llama-3.1-70B achieves highest recall with all
prompts. However, precision is not as high as
with the results stemming from the Mistral fam-
ily. The Teuken model performs generally worst.
Note, however, that even though a model-prompt
A.6   Results by Language and Record Type                  tem with the text type Article:
                                                                 Chapter 29 Agriculture and economic develop-
       Record Type       P5         R5         F15
                                                                 ment "This chapter takes an analytical look at
       Article           0.1108     0.2685     0.1569
                                                                 the potential role of agriculture in contributing to
       Book              0.2396     0.4898     0.3218
                                                                 economic growth, and develops a framework for
       Conference        0.2603     0.4561     0.3314
                                                                 understanding and quantifying this contribution.
       Report            0.2385     0.4784     0.3183
                                                                 The framework points to the key areas where pos-
       Thesis            0.2912     0.3932     0.3346
                                                                 itive linkages, not necessarily well-mediated by
       Language          P5         R5         F15               markets, might exist, and it highlights the empir-
       de                0.2545     0.4787     0.3323            ical difficulties in establishing their quantitative
       en                0.2307     0.4566     0.3065            magnitude and direction of impact. Evidence on
                                                                 the impact of investments in rural education and
Table 7: Metrics precision@5, recall@5 and F1@5 on               of nutrition on economic growth is reviewed. The
the test set grouped by record type and language.                policy discussion focuses especially on the role
                                                                 of agricultural growth in poverty alleviation and
                                                                 the nature of the market environment that will
                                                                 stimulate that growth.
A.7   Qualitative Ratings by Subject Category                    Keywords: Landwirtschaftliche Betriebslehre
Table 8 shows the F1@5-score in the qualitative                  (Agricultural economics), Agrarpolitik (Agri-
                                                                 cultural policy), Landwirtschaft (Agriculture),
rating for each individual subject category.                     Wirtschaftstheorie (Economic theory)

              Subject Category           F1@5              A.9    Hardware and Ressources
              Architecture               0.502
              Chemistry                  0.428             All our computations were run on our internal hard-
              Electrical Engineering     0.389             ware consisting of 2 x Intel(R) Xeon(R)
              Material Science           0.435
              History                    0.322             Gold 6338T CPU @ 2.10GHz processors
              Computer Science           0.531             with two NVIDIA A100 GPUs (each 80GB
              Linguistics                0.421             RAM) attached. Table 10 shows GPU-hours
              Literature Studies         0.356
              Mathematics                0.343             consumed by generating suggestions for the
              Economics                  0.486             all-subjects test set of 27.987 documents.
              Physics                    0.357
              Social Sciences            0.409              Model Name                          Size       GPUh          it/s
              Engineering                0.352              Llama-3.2-3B-Instruct                3B    2× 02:44 h       2.84
              Traffic Engineering        0.343              Llama-3.1-70B-Instruct              70B    2× 17:36 h       0.44
                                                            Mistral-7B-v0.1                      7B    2× 04:16 h       1.82
                                                            Mistral-7B-Instruct-v0.3             7B    2× 03:50 h       2.03
Table 8: F1@5 scores in the qualitative ranking for         Mixtral-8x7B-Instruct-v0.1          56B    2× 06:28 h       1.20
different subject categories.                               OpenHermes-2.5-Mistral-7B            7B    2× 03:36 h       2.16
                                                            Teuken-7B-instruct-
                                                                                                 7B    2× 02:59 h       2.61
                                                             research-v0.4
A.8   Ablation Study: Error Analysis
                                                           Table 10: Number of model parameters, GPU hours and
In addition to the quantitative results, we had a          iterations per second for different models generating
look at n = 50 random items from the dev-test              keywords in the complete stage. Times measured for
split. The results are in Table 9.                         generating suggestions for all-subjects test set.
                              Not found
       Gold     Found     Close      Distant   Difficult
       140        86        20          34        44
               (61.4%)   (14.3%)     (24.3%)   (31.4%)
        26        10        6          10         17
               (38.5%)   (23.1%)    (38.5%)    (64.4%)


Table 9: Overview of how many of the gold subject
terms in the ablation set are found, not found but have
one or more close suggestions, not found with only
distant suggestions found and difficult. Bottom row is
Article-only.

  Sample text12 to illustrate difficulties of our sys-
  12
     Source:          https://github.com/
jd-coderepos/llms4subjects/blob/
main/shared-task-datasets/TIBKAT/
all-subjects/data/dev/Article/en/
3A1831638150.jsonld

