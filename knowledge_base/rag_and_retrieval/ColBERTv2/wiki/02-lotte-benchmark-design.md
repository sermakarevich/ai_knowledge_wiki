> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# LoTTE Benchmark Design: Topics, Search vs Forum Queries, and Evaluation
**In one sentence:** LoTTE builds long-tail retrieval evaluation from StackExchange forums across five domains with paired Search (GooAQ) and Forum (post-title) queries, scored by Success@5 on answer posts, and this chunk also previews ColBERTv2's in-domain MS MARCO results.
## Key points
- LoTTE covers five overarching StackExchange domains — writing, recreation, science, technology, and lifestyle — with Search and Forum query sets plus pooled datasets that combine questions and passages from each subtopic.
- Search queries are Google search-autocomplete queries from GooAQ filtered to answers linking to a specific StackExchange post, testing retrieval using only free text of answer posts without hyperlinks, clicks, titles, or question bodies.
- Forum queries are StackExchange post titles used as queries with their answer posts as targets, selected by popularity and sampled by proportional community contribution, and tend to be more varied and open-ended than brief, knowledge-based Search queries.
- Both Search and Forum topics are chosen to exceed the scope of a general-purpose repository such as Wikipedia, with Table 2 and Table 3 giving shortened answer snippets and random query samples for each type.
- Retrieval quality on LoTTE is Success@5 (S@5): one point per query if an accepted or upvoted (score ≥ 1) answer from the target page appears in the top-5 hits.
- For in-domain context the chunk reports MS MARCO Passage Ranking training, with ColBERTv2 at b = 2 bits per dimension achieving 39.7% MRR@10 on official dev and 40.8% MRR@10 on the 5k Local Eval set, the highest among listed systems.
- With denoised supervision and residual compression, ColBERTv2 surpasses vanilla ColBERT and distilled single-vector systems (SPLADEv2, PAIR, RocketQAv2) while keeping a footprint competitive with single-vector models and much lower than vanilla ColBERT.
---
## LoTTE composition (Table 1)
**Covers:** LoTTE topics, question sets, subtopics, and pooled datasets

Table 1 as given in the chunk:

> Search 497 ESL, Linguistics, Writing 277k
> Search 497 ESL, Linguistics, 1071 277k 200k English
> Forum 2003 Worldbuilding 2000 Worldbuilding
> Search 563 Sci-Fi, RPGs, Recreation 263k
> Search 563 Sci-Fi, RPGs, 924 Gaming, 263k 167k
> Forum 2002 Photography 2002 Anime, Movies Photography
> Search 538 Chemistry, 617 Math, Science 344k 1.694M
> Forum 2013 Statistics, Academia 2017 Physics, Biology
> Search 916 Web Apps, Technology 1.276M
> Forum 2003 Ubuntu, SysAdmin
> 596 Apple, Android, 639k
> Forum 2003 Ubuntu, SysAdmin 2004 UNIX, Security
> Search 417 DIY, Music, Bicycles, Lifestyle 269k
> Search 417 DIY, Music, Bicycles, 661 Cooking, 269k 119k
> Forum 2076 Car Maintenance 2002 Sports, Travel Car Maintenance
> Search 2931 3869 Pooled 2.4M All of the above 2.8M All of the above Forum 10097 10025

Verbatim caption:

> Table 1: Composition of LoTTE showing topics, question sets, and a sample of corresponding subtopics. Search Queries are taken from GooAQ, while Forum Queries are taken directly from the StackExchange archive. The pooled datasets combine the questions and passages from each of the subtopics.

Context from the chunk:

> StackExchange is a set of question-and-answer communities that target individual topics (e.g., "physics" or "bicycling"). We gather forums from five overarching domains: writing, recreation, science, technology, and lifestyle. To evaluate retrievers, we collect _Search_ and _Forum_ queries, each of which is associated with one or more target answer posts in its corpus.

## Search queries
**Covers:** GooAQ source, filtering, and retrieval challenge

- Collected from GooAQ (Khashabi et al., 2021), described as a recent dataset of Google search-autocomplete queries and their answer boxes, filtered for queries whose answers link to a specific StackExchange post.
- Verbatim rationale and challenge:

> As Khashabi et al. (2021) hypothesize, Google Search likely maps these natural queries to their answers by relying on a wide variety of signals for relevance, including expert annotations, user clicks, and hyperlinks as well as specialized QA components for various question types _with access to the post title and question body_. Using those annotations as ground truth, we evaluate the models on their capacity for retrieval using _only_ free text of the answer posts (i.e., no hyperlinks or user clicks, question title or body, etc.), posing a significant challenge for IR and NLP systems trained only on public datasets.

## Forum queries
**Covers:** Post-title queries, popularity ordering, and proportional sampling

Verbatim construction:

> **Forum Queries.** We collect the forum queries by extracting post titles from the StackExchange communities to use as queries and collect their corresponding answer posts as targets. We select questions in order of their popularity and sample questions according to the proportional contribution of individual communities within each topic.

## Example queries and answer snippets (Table 2)
**Covers:** Table 2 — two Search and two Forum examples

Verbatim examples (snippets shortened for presentation in the source):

- **Q:** _what is the difference between root and stem in linguistics?_ **A:** A root is **the form to which derivational affixes are added** to form a stem. A stem is **the form to which inflectional affixes are added** to form a word.
- **Q:** _are there any airbenders left?_ **A:** the Fire Nation had wiped out all Airbenders while Aang was frozen. **Tenzin and his 3 children are the only Airbenders left in Korra's time.**
- **Q:** _Why are there two Hydrogen atoms on some periodic tables?_ **A:** some periodic tables show hydrogen in both places **to emphasize that hydrogen isn't really a member of the first group or the seventh group.**
- **Q:** _How can cache be that fast?_ **A:** the cache memory sits right next to the CPU on the same die (chip), **it is made using SRAM which is much, much faster than the DRAM.**

Verbatim caption:

> Table 2: Examples of queries and shortened snippets of answer passages from LoTTE. The first two examples show "search" queries, whereas the last two are "forum" queries. Snippets are shortened for presentation.

The chunk states that example queries and short snippets from posts that answer them in the corpora are shown in Table 2.

## Search vs Forum query style (Table 3)
**Covers:** Random-sample comparison and Wikipedia-scope claim

Verbatim comparison claim:

> These queries tend to have a wider variety than the "search" queries, while the search queries may exhibit more natural patterns. Table 3 compares a random samples of search and forum queries. It can be seen that search queries tend to be brief, knowledge-based questions with direct answers, whereas forum queries tend to reflect more open-ended questions. Both query sets target topics that exceed the scope of a general-purpose knowledge repository such as Wikipedia.

Random sample of search queries (top, verbatim):

> **Q:** _what is xerror in rpart?_ **Q:** _is sub question one word?_ **Q:** _how to open a garage door without making noise?_ **Q:** _is docx and dotx the same?_ **Q:** _are upvotes and downvotes anonymous?_ **Q:** _what is the difference between descriptive essay and narrative essay?_ **Q:** _how to change default user profile in chrome?_ **Q:** _does autohotkey need to be installed?_ **Q:** _how do you tag someone on facebook with a youtube video?_ **Q:** _has mjolnir ever been broken?_

Random sample of forum queries (bottom, verbatim):

> **Q:** _Snoopy can balance on an edge atop his doghouse. Is any reason given for this?_ **Q:** _How many Ents were at the Entmoot?_ **Q:** _What does a hexagonal sun tell us about the camera lens/sensor?_ **Q:** _Should I simply ignore it if authors assume that Im male in their response to my review of their article?_ **Q:** _Why is the 2s orbital lower in energy than the 2p orbital when the electrons in 2s are usually farther from the nucleus?_ **Q:** _Are there reasons to use colour filters with digital cameras?_ **Q:** _How does the current know how much to flow, before having seen the resistor?_ **Q:** _What is the difference between Fact and Truth?_ **Q:** _hAs a DM, how can I handle my Druid spying on everything with Wild shape as a spider?_ **Q:** _What does 1x1 convolution mean in a neural network?_

Verbatim caption:

> Table 3: Comparison of a random sample of search queries (top) vs. forum queries (bottom).

## Evaluation set and Success@5 metric
**Covers:** Query–target construction, Open-QA precedent, and S@5 definition

- For search as well as forum queries, the resulting evaluation set consists of a query and a target set of StackExchange answer posts (in particular, the answer posts from the target StackExchange page).
- Similar to evaluation in the Open-QA literature (Karpukhin et al., 2020; Khattab et al., 2021b), retrieval quality is computed with the success@5 (S@5) metric.
- Verbatim scoring rule:

> Specifically, we award a point to the system for each query where it finds an accepted or upvoted (score _≥_ 1) answer from the target page in the top-5 hits.

- The chunk notes that Appendix D reports the breakdown of constituent communities per topic, the construction procedure of LoTTE as well as licensing considerations, and relevant statistics, and that Figures 5 and 6 quantitatively compare the search and forum queries.

## Evaluation setup and in-domain results preview (§5–§5.1, Table 4)
**Covers:** §5 Evaluation framing through §5.1 MS MARCO Passage Ranking dev and Local Eval results

- Framing (verbatim in substance): evaluate ColBERTv2 on passage retrieval tasks, testing quality within the training domain (§5.1) as well as outside the training domain in zero-shot settings (§5.2). Unless otherwise stated, compress ColBERTv2 embeddings to _b_ = 2 bits per dimension.
- Training data: train for IR tasks on MS MARCO Passage Ranking (Nguyen et al., 2016). Within-training-domain development-set results are shown in Table 4, comparing ColBERTv2 with vanilla ColBERT and state-of-the-art single-vector systems.
- Table 4 as given in the chunk (Official Dev 7k and Local Eval 5k; MRR@10 / R@50 / R@1k; "-" means not reported in the chunk):

| Method | Official Dev MRR@10 | Official Dev R@50 | Official Dev R@1k | Local Eval MRR@10 | Local Eval R@50 | Local Eval R@1k |
|---|---|---|---|---|---|---|
| Models without Distillation or Special Pretraining |||||||
| RepBERT | 30.4 | - | 94.3 | - | - | - |
| DPR | 31.1 | - | 95.2 | - | - | - |
| ANCE | 33.0 | - | 95.9 | - | - | - |
| LTRe | 34.1 | - | 96.2 | - | - | - |
| ColBERT | 36.0 | 82.9 | 96.8 | 36.7 | - | - |
| Models with Distillation or Special Pretraining |||||||
| TAS-B | 34.7 | - | 97.8 | - | - | - |
| SPLADEv2 | 36.8 | - | 97.9 | 37.9 | 84.9 | 98.0 |
| PAIR | 37.9 | 86.4 | 98.2 | - | - | - |
| coCondenser | 38.2 | - | **98.4** | - | - | - |
| RocketQAv2 | 38.8 | 86.2 | 98.1 | 39.8 | 85.8 | 97.9 |
| ColBERTv2 | **39.7** | **86.8** | **98.4** | **40.8** | **86.3** | **98.3** |

- Verbatim caption/context: Table 4 reports in-domain performance on the development set of MS MARCO Passage Ranking as well the "Local Eval" test set described by Khattab and Zaharia (2020). Dev-set results for baseline systems are from their respective papers: Zhan et al. (2020b), Xiong et al. (2020) for DPR and ANCE, Zhan et al. (2020a), Khattab and Zaharia (2020), Hofstätter et al. (2021), Gao and Callan (2021), Ren et al. (2021a), Formal et al. (2021a), and Ren et al. (2021b).
- Interpretation given in the chunk:

> While ColBERT outperforms single-vector systems like RepBERT, ANCE, and even TAS-B, improvements in supervision such as distillation from cross-encoders enable systems like SPLADEv2, PAIR, and RocketQAv2 to achieve higher quality than vanilla ColBERT. These supervision gains challenge the value of fine-grained late interaction, and it is not inherently clear whether the stronger inductive biases of ColBERT-like models permit it to accept similar gains under distillation, especially when using compressed representations. Despite this, we find that with denoised supervision and residual compression, ColBERTv2 achieves the highest quality across all systems. As we discuss in §5.3, it exhibits space footprint competitive with these single-vector models and much lower than vanilla ColBERT.

- Local Eval detail: besides the official dev set, ColBERTv2, SPLADEv2, and RocketQAv2 were evaluated on the "Local Eval" test set described by Khattab and Zaharia (2020), consisting of 5000 queries disjoint with the training and official dev sets, obtained from labeled 50k queries provided as additional validation data. On this test set, ColBERTv2 obtains 40.8% MRR@10, considerably outperforming the baselines, including RocketQAv2 which makes use of document titles in addition to the passage text unlike the other systems.
- Footnote in the chunk: these are sampled from delta between qrels.dev.tsv and qrels.dev.small.tsv; see Khattab and Zaharia (2020) for details; all query IDs will be made public to aid reproducibility.
- The chunk ends with a truncated fragment of a large zero-shot table labeled (a) (b), including BEIR Search and Semantic Relatedness nDCG@10 rows, OOD Wikipedia Open-QA Success@5 rows, and LoTTE Search/Forum Test Success@5 rows; the fragment is incomplete in this chunk so it is not interpreted here beyond noting its presence.
