# Questions # Passages Subtopics # Questions # Passages Subtopics

# Questions # Passages Subtopics # Questions # Passages Subtopics

Search 497 ESL, Linguistics,
Writing 277k

Search 497 ESL, Linguistics, 1071
277k 200k English

Forum 2003 Worldbuilding 2000

Worldbuilding

Search 563 Sci-Fi, RPGs,
Recreation 263k

Search 563 Sci-Fi, RPGs, 924 Gaming,
263k 167k

Forum 2002 Photography 2002 Anime, Movies

Photography

Search 538 Chemistry, 617 Math,
Science 344k 1.694M

Forum 2013 Statistics, Academia 2017 Physics, Biology

Search 916 Web Apps,
Technology 1.276M

Forum 2003 Ubuntu, SysAdmin

596 Apple, Android,
639k

Forum 2003 Ubuntu, SysAdmin 2004 UNIX, Security

Search 417 DIY, Music, Bicycles,
Lifestyle 269k

Search 417 DIY, Music, Bicycles, 661 Cooking,
269k 119k

Forum 2076 Car Maintenance 2002 Sports, Travel

Car Maintenance

Search 2931 3869
Pooled 2.4M All of the above 2.8M All of the above
Forum 10097 10025

Table 1: Composition of LoTTE showing topics, question sets, and a sample of corresponding subtopics. Search
Queries are taken from GooAQ, while Forum Queries are taken directly from the StackExchange archive. The
pooled datasets combine the questions and passages from each of the subtopics.

rums. StackExchange is a set of question-andanswer communities that target individual topics
(e.g., “physics” or “bicycling”). We gather forums
from five overarching domains: writing, recreation,
science, technology, and lifestyle. To evaluate retrievers, we collect _Search_ and _Forum_ queries, each
of which is associated with one or more target answer posts in its corpus. Example queries, and
short snippets from posts that answer them in the
corpora, are shown in Table 2.

**Search Queries.** We collect search queries from
GooAQ (Khashabi et al., 2021), a recent dataset
of Google search-autocomplete queries and their
answer boxes, which we filter for queries whose
answers link to a specific StackExchange post. As
Khashabi et al. (2021) hypothesize, Google Search
likely maps these natural queries to their answers
by relying on a wide variety of signals for relevance, including expert annotations, user clicks,
and hyperlinks as well as specialized QA components for various question types _with access to the_
_post title and question body_ . Using those annotations as ground truth, we evaluate the models on
their capacity for retrieval using _only_ free text of
the answer posts (i.e., no hyperlinks or user clicks,
question title or body, etc.), posing a significant
challenge for IR and NLP systems trained only on
public datasets.

**Forum Queries.** We collect the forum queries
by extracting post titles from the StackExchange
communities to use as queries and collect their
corresponding answer posts as targets. We select
questions in order of their popularity and sample
questions according to the proportional contribution of individual communities within each topic.

**Q:** _what is the difference between root and stem in lin-_
_guistics?_ **A:** A root is **the form to which derivational**
**affixes are added** to form a stem. A stem is **the form**
**to which inflectional affixes are added** to form a word.

**Q:** _are_ _there_ _any_ _airbenders_ _left?_ **A:** the Fire Nation
had wiped out all Airbenders while Aang was frozen.
**Tenzin and his 3 children are the only Airbenders left**
**in Korra’s time.**

**Q:** _Why_ _are_ _there_ _two_ _Hydrogen_ _atoms_ _on_ _some_ _peri-_
_odic tables?_ **A:** some periodic tables show hydrogen in
both places **to emphasize that hydrogen isn’t really a**
**member of the first group or the seventh group.**

**Q:** _How can cache be that fast?_ **A:** the cache memory
sits right next to the CPU on the same die (chip), **it** **is**
**made using SRAM which is much, much faster than**
**the DRAM.**

Table 2: Examples of queries and shortened snippets of
answer passages from LoTTE. The first two examples
show “search” queries, whereas the last two are “forum” queries. Snippets are shortened for presentation.

These queries tend to have a wider variety than
the “search” queries, while the search queries may
exhibit more natural patterns. Table 3 compares a
random samples of search and forum queries. It
can be seen that search queries tend to be brief,
knowledge-based questions with direct answers,
whereas forum queries tend to reflect more openended questions. Both query sets target topics that
exceed the scope of a general-purpose knowledge
repository such as Wikipedia.

For search as well as forum queries, the resulting evaluation set consists of a query and a target
set of StackExchange answer posts (in particular,
the answer posts from the target StackExchange
page). Similar to evaluation in the Open-QA literature (Karpukhin et al., 2020; Khattab et al.,

**Q:** _what is xerror in rpart?_ **Q:** _is sub question one word?_
**Q:** _how to open a garage door without making noise?_ **Q:**
_is docx and dotx the same?_ **Q:** _are upvotes and downvotes_
_anonymous?_ **Q:** _what is the difference between descriptive_
_essay_ _and_ _narrative_ _essay?_ **Q:** _how_ _to_ _change_ _default_
_user profile in chrome?_ **Q:** _does autohotkey need to be_
_installed?_ **Q:** _how do you tag someone on facebook with_
_a youtube video?_ **Q:** _has mjolnir ever been broken?_

**Q:** _Snoopy can balance on an edge atop his doghouse._ _Is any_
_reason_ _given_ _for_ _this?_ **Q:** _How_ _many_ _Ents_ _were_ _at_ _the_
_Entmoot?_ **Q:** _What does a hexagonal sun tell us about_
_the camera lens/sensor?_ **Q:** _Should I simply ignore it if_
_authors assume that Im male in their response to my review of_
_their article?_ **Q:** _Why is the 2s orbital lower in energy than_
_the 2p orbital when the electrons in 2s are usually farther from_
_the nucleus?_ **Q:** _Are there reasons to use colour filters_
_with digital cameras?_ **Q:** _How does the current know how_
_much to flow, before having seen the resistor?_ **Q:** _What_
_is the difference between Fact and Truth?_ **Q:** _hAs a DM,_
_how can I handle my Druid spying on everything with Wild_
_shape as a spider?_ **Q:** _What does 1x1 convolution mean_
_in a neural network?_

Table 3: Comparison of a random sample of search
queries (top) vs. forum queries (bottom).

2021b), we evaluate retrieval quality by computing the success@5 (S@5) metric. Specifically, we
award a point to the system for each query where
it finds an accepted or upvoted (score _≥_ 1) answer
from the target page in the top-5 hits.

Appendix D reports on the breakdown of constituent communities per topic, the construction
procedure of LoTTE as well as licensing considerations, and relevant statistics. Figures 5 and 6 quantitatively compare the search and forum queries.

**5** **Evaluation**

We now evaluate ColBERTv2 on passage retrieval

tasks, testing its quality within the training domain
(§5.1) as well as outside the training domain in
zero-shot settings (§5.2). Unless otherwise stated,
we compress ColBERTv2 embeddings to _b_ = 2
bits per dimension in our evaluation.

**5.1** **In-Domain Retrieval Quality**

Similar to related work, we train for IR tasks on MS
MARCO Passage Ranking (Nguyen et al., 2016).
Within the training domain, our development-set re
sults are shown in Table 4, comparing ColBERTv2
with vanilla ColBERT as well as state-of-the-art
single-vector systems.

While ColBERT outperforms single-vector systems like RepBERT, ANCE, and even TAS-B, improvements in supervision such as distillation from
cross-encoders enable systems like SPLADEv2,

Official Dev (7k) Local Eval (5k)
Method
MRR@10 R@50 R@1k MRR@10 R@50 R@1k

Models without Distillation or Special Pretraining

RepBERT 30.4 - 94.3 - - DPR 31.1 - 95.2 - - ANCE 33.0 - 95.9 - - LTRe 34.1 - 96.2 - - ColBERT 36.0 82.9 96.8 36.7 - 

Models with Distillation or Special Pretraining

TAS-B 34.7 - 97.8 - - SPLADEv2 36.8 - 97.9 37.9 84.9 98.0
PAIR 37.9 86.4 98.2 - - coCondenser 38.2 - **98.4** - - RocketQAv2 38.8 86.2 98.1 39.8 85.8 97.9
ColBERTv2 **39.7** **86.8** **98.4** **40.8** **86.3** **98.3**

Table 4: In-domain performance on the development
set of MS MARCO Passage Ranking as well the “Local
Eval” test set described by Khattab and Zaharia (2020).
Dev-set results for baseline systems are from their respective papers: Zhan et al. (2020b), Xiong et al. (2020)
for DPR and ANCE, Zhan et al. (2020a), Khattab and
Zaharia (2020), Hofstätter et al. (2021), Gao and Callan
(2021), Ren et al. (2021a), Formal et al. (2021a), and
Ren et al. (2021b).

PAIR, and RocketQAv2 to achieve higher quality than vanilla ColBERT. These supervision gains
challenge the value of fine-grained late interaction,
and it is not inherently clear whether the stronger
inductive biases of ColBERT-like models permit it
to accept similar gains under distillation, especially
when using compressed representations. Despite
this, we find that with denoised supervision and
residual compression, ColBERTv2 achieves the
highest quality across all systems. As we discuss
in §5.3, it exhibits space footprint competitive with
these single-vector models and much lower than
vanilla ColBERT.

Besides the official dev set, we evaluated ColBERTv2, SPLADEv2, and RocketQAv2 on the
“Local Eval” test set described by Khattab and Za
haria (2020) for MS MARCO, which consists of
5000 queries disjoint with the training and the official dev sets. These queries are obtained from
labeled 50k queries that are provided in the official
MS MARCO Passage Ranking task as additional
validation data. [4] On this test set, ColBERTv2 obtains 40.8% MRR@10, considerably outperforming the baselines, including RocketQAv2 which
makes use of document titles in addition to the
passage text unlike the other systems.

4These are sampled from delta between qrels.dev.tsv
and qrels.dev.small.tsv on [https://microsoft.](https://microsoft.github.io/msmarco/Datasets)
[github.io/msmarco/Datasets.](https://microsoft.github.io/msmarco/Datasets) We refer to Khattab and
Zaharia (2020) for details. All our query IDs will be made
public to aid reproducibility.

Models without Distillation Models with Distillation
Corpus

BEIR Search Tasks (nDCG@10)

**DBPedia** 39.2 23.6 28.1 28.4 38.4 35.6 43.5 **44.6**
**FiQA** 31.7 27.5 29.5 29.6 30.0 30.2 33.6 **35.6**
**NQ** 52.4 39.8 44.6 44.2 46.3 50.5 52.1 **56.2**
**HotpotQA** 59.3 37.1 45.6 46.2 58.4 53.3 **68.4** 66.7
**NFCorpus** 30.5 20.8 23.7 24.4 31.9 29.3 33.4 **33.8**
**T-COVID** 67.7 56.1 65.4 67.6 48.1 67.5 71.0 **73.8**
**Touché (v2)** - - - - - 24.7 **27.2** 26.3

BEIR Semantic Relatedness Tasks (nDCG@10)

**ArguAna** 23.3 41.4 41.5 41.8 42.7 45.1 **47.9** 46.3
**C-FEVER** 18.4 17.6 19.8 20.6 22.8 18.0 **23.5** 17.6
**FEVER** 77.1 58.9 66.9 68.0 70.0 67.6 **78.6** **78.5**
**Quora** 85.4 84.2 85.2 **85.6** 83.5 74.9 83.8 85.2
**SCIDOCS** 14.5 10.8 12.2 12.4 14.9 13.1 **15.8** 15.4
**SciFact** 67.1 47.8 50.7 50.2 64.3 56.8 **69.3** **69.3**

Corpus

OOD Wikipedia Open QA (Success@5)

**NQ** -dev 65.7 44.6 - - 65.6 **68.9**
**TQ** -dev 72.6 67.6 - - 74.7 **76.7**
**SQuAD** -dev 60.0 50.6 - - 60.4 **65.0**

LoTTE Search Test Queries (Success@5)

**Writing** 74.7 60.3 74.4 78.0 77.1 **80.1**
**Recreation** 68.5 56.5 64.7 72.1 69.0 **72.3**
**Science** 53.6 32.7 53.6 55.3 55.4 **56.7**
**Technology** 61.9 41.8 59.6 63.4 62.4 **66.1**
**Lifestyle** 80.2 63.8 82.3 82.1 82.3 **84.7**
**Pooled** 67.3 48.3 66.4 69.8 68.9 **71.6**

LoTTE Forum Test Queries (Success@5)

**Writing** 71.0 64.0 68.8 71.5 73.0 **76.3**
**Recreation** 65.6 55.4 63.8 65.7 67.1 **70.8**
**Science** 41.8 37.1 36.5 38.0 43.7 **46.1**
**Technology** 48.5 39.4 46.8 47.3 50.8 **53.6**
**Lifestyle** 73.0 60.6 73.1 73.7 74.0 **76.9**
**Pooled** 58.2 47.2 55.7 57.7 60.1 **63.4**

(a) (b)
