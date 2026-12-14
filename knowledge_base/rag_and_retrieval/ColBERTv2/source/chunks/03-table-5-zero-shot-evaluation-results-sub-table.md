# Table 5: Zero-shot evaluation results. Sub-table

Table 5: Zero-shot evaluation results. Sub-table (a) reports results on BEIR and sub-table (b) reports results on
the Wikipedia Open QA and the test sets of the LoTTE benchmark. On BEIR, we test ColBERTv2 and RocketQAv2 and copy the results for ANCE, TAS-B, and ColBERT from Thakur et al. (2021), for MoDIR and DPRMSMARCO (DPR-M) from Xin et al. (2021), and for SPLADEv2 from Formal et al. (2021a).

**5.2** **Out-of-Domain Retrieval Quality**

Next, we evaluate ColBERTv2 outside the training domain using BEIR (Thakur et al., 2021),
Wikipedia Open QA retrieval as in Khattab et al.
(2021b), and LoTTE. We compare against a wide
range of recent and state-of-the-art retrieval systems from the literature.

**BEIR.** We start with BEIR, reporting the quality
of models that do not incorporate distillation from
cross-encoders, namely, ColBERT (Khattab and
Zaharia, 2020), DPR-MARCO (Xin et al., 2021),
ANCE (Xiong et al., 2020), and MoDIR (Xin et al.,
2021), as well as models that do utilize distillation, namely, TAS-B (Hofstätter et al., 2021),
SPLADEv2 (Formal et al., 2021a), and also RocketQAv2, which we test ourselves using the official
checkpoint trained on MS MARCO. We divide
the table into “search” (i.e., natural queries and
questions) and “semantic relatednes” (e.g., citationrelatedness and claim verification) tasks to reflect
the nature of queries in each dataset. [5]

Table 5a reports results with the official
nDCG@10 metric. Among the models with

5Following Formal et al. (2021a), we conduct our evaluationg using the publicly-available datasets in BEIR. Refer
to §E for details.

out distillation, we see that the vanilla ColBERT
model outperforms the single-vector systems DPR,
ANCE, and MoDIR across all but three tasks. ColBERT often outpaces all three systems by large
margins and, in fact, outperforms the TAS-B model,
which utilizes distillation, on most datasets. Shifting our attention to models with distillation, we see
a similar pattern: while distillation-based models
are generally stronger than their vanilla counterparts, the models that decompose scoring into termlevel interactions, ColBERTv2 and SPLADEv2,
are almost always the strongest.

Looking more closely into the comparison between SPLADEv2 and ColBERTv2, we see that
ColBERTv2 has an advantage on six benchmarks
and ties SPLADEv2 on two, with the largest improvements attained on NQ, TREC-COVID, and
FiQA-2018, all of which feature natural search
queries. On the other hand, SPLADEv2 has the
lead on five benchmarks, displaying the largest
gains on Climate-FEVER (C-FEVER) and HotPotQA. In C-FEVER, the input queries are sentences making climate-related claims and, as a result, do not reflect the typical characteristics of
search queries. In HotPotQA, queries are written
by crowdworkers who have access to the target pas

sages. This is known to lead to artificial lexical
bias (Lee et al., 2019), where crowdworkers copy
terms from the passages into their questions as in
the Open-SQuAD benchmark.

**Wikipedia Open QA.** As a further test of outof-domain generalization, we evaluate the MS
MARCO-trained ColBERTv2, SPLADEv2, and
vanilla ColBERT on retrieval for open-domain
question answering, similar to the out-of-domain
setting of Khattab et al. (2021b). We report
Success@5 (sometimes referred to as Recall@5),
which is the percentage of questions whose short
answer string overlaps with one or more of the
top-5 passages. For the queries, we use the development set questions of the open-domain versions (Lee et al., 2019; Karpukhin et al., 2020) of
Natural Questions (NQ; Kwiatkowski et al. 2019),
TriviaQA (TQ; Joshi et al. 2017), and SQuAD (Rajpurkar et al., 2016) datasets in Table 5b. As a
baseline, we include the BM25 (Robertson et al.,
1995) results using the Anserini (Yang et al., 2018a)
toolkit. We observe that ColBERTv2 outperforms
BM25, vanilla ColBERT, and SPLADEv2 across
the three query sets, with improvements of up to
4.6 points over SPLADEv2.

**LoTTE.** Next, we analyze performance on the
LoTTE test benchmark, which focuses on natural
queries over long-tail topics and exhibits a different
annotation pattern to the datasets in the previous
OOD evaluations. In particular, LoTTE uses automatic Google rankings (for the “search” queries)
and organic StackExchange question–answer pairs
(for “forum” queries), complimenting the poolingbased annotation of datasets like TREC-COVID (in
BEIR) and the answer overlap metrics of Open-QA
retrieval. We report Success@5 for each corpus on
both search queries and forum queries.

Overall, we see that ANCE and vanilla ColBERT outperform BM25 on all topics, and that
the three methods using distillation are generally
the strongest. Similar to the Wikipedia-OpenQA
results, we find that ColBERTv2 outperforms the
baselines across all topics for both query types, improving upon SPLADEv2 and RocketQAv2 by up
to 3.7 and 8.1 points, respectively. Considering
the baselines, we observe that while RocketQAv2
tends to have a slight advantage over SPLADEv2
on the “search” queries, SPLADEv2 is considerably more effective on the “forum” tests. We hypothesize that the search queries, obtained from
Google (through GooAQ) are more similar to MS

MARCO than the forum queries and, as a result,
the latter stresses generalization more heavily, rewarding term-decomposed models like SPLADEv2
and ColBERTv2.

**5.3** **Efficiency**

ColBERTv2’s residual compression approach significantly reduces index sizes compared to vanilla
ColBERT. Whereas ColBERT requires 154 GiB
to store the index for MS MARCO, ColBERTv2
only requires 16 GiB or 25 GiB when compressing
embeddings to 1 or 2 bit(s) per dimension, respectively, resulting in compression ratios of 6–10 _×_ .
This storage figure includes 4.5 GiB for storing the
inverted list.

This matches the storage for a typical singlevector model on MS MARCO, with 4-byte lossless
floating-point storage for one 768-dimensional vector for each of the 9M passages amounting to a little
over 25 GiBs. In practice, the storage for a singlevector model could be even larger when using a
nearest-neighbor index like HNSW for fast search.
Conversely, single-vector representations could be
themselves compressed very aggressively (Zhan
et al., 2021a, 2022), though often exacerbating the
loss in quality relative to late interaction methods
like ColBERTv2.

We discuss the impact of our compression
method on search quality in Appendix B and
present query latency results on the order of 50–
250 milliseconds per query in Appendix C.

**6** **Conclusion**

We introduced ColBERTv2, a retriever that advances the quality and space efficiency of multivector representations. We hypothesized that cluster centroids capture context-aware semantics of
the token-level representations and proposed a
residual representation that leverages these patterns
to dramatically reduce the footprint of multi-vector
systems _off-the-shelf_ . We then explored improved
supervision for multi-vector retrieval and found
that their quality improves considerably upon distillation from a cross-encoder system. The proposed
ColBERTv2 considerably outperforms existing retrievers in within-domain and out-of-domain evaluations, which we conducted extensively across 28
datasets, establishing state-of-the-art quality while
exhibiting competitive space footprint.

**Acknowledgements**

This research was supported in part by affiliate
members and other supporters of the Stanford
DAWN project—Ant Financial, Facebook, Google,
and VMware—as well as Cisco, SAP, Virtusa, and
the NSF under CAREER grant CNS-1651570. Any
opinions, findings, and conclusions or recommendations expressed in this material are those of the
authors and do not necessarily reflect the views of
the National Science Foundation.

**Broader Impact & Ethical Considerations**

This work is primarily an effort toward retrieval
models that generalize better while performing
reasonably efficiently in terms of space consumption. Strong out-of-the-box generalization to small
domain-specific applications can serve many users
in practice, particularly where training data is not
available. Moreover, retrieval holds significant
promise for many downstream NLP tasks, as it
can help make language models smaller and thus
more efficient (i.e., by decoupling knowledge from
computation), more transparent (i.e., by allowing
users to check the sources the model relied on when
making a claim or prediction), and easier to update
(i.e., by allowing developers to replace or add documents to the corpus without retraining the model)
(Guu et al., 2020; Borgeaud et al., 2021; Khattab
et al., 2021a). Nonetheless, such work poses risks
in terms of misuse, particularly toward misinformation, as retrieval can surface results that are relevant
yet inaccurate, depending on the contents of a corpus. Moreover, generalization from training on
a large-scale dataset can propagate the biases of
that dataset well beyond its typical reach to new
domains and applications.

While our contributions have made ColBERT’s
late interaction more efficient at storage costs, largescale distillation with hard negatives increases system complexity and accordingly increases training cost, when compared with the straightforward
training paradigm of the original ColBERT model.
While ColBERTv2 is efficient in terms of latency

and storage at inference time, we suspect that under extreme resource constraints, simpler model designs like SPLADEv2 or RocketQAv2 could lend
themselves to easier-to-optimize environments. We
leave low-level systems optimizations of all systems to future work. Another worthwhile dimension for future exploration of tradeoffs is reranking architectures over various systems with

cross-encoders, which are known to be expensive
yet precise due to their highly expressive capacity.

**Research Limitations**

While we evaluate ColBERTv2 on a wide range of

tests, all of our benchmarks are in English and, in
line with related work, our out-of-domain tests evaluate models that are trained on MS MARCO. We
expect our approach to work effectively for other
languages and when all models are trained using
other, smaller training set (e.g., NaturalQuestions),
but we leave such tests to future work.

We have observed consistent gains for ColBERTv2 against existing state-of-the-art systems
across many diverse settings. Despite this, almost
all IR datasets contain false negatives (i.e., relevant but unlabeled passages) and thus some caution is needed in interpreting any individual result.
Nonetheless, we intentionally sought out benchmarks with dissimilar annotation biases: for instance, TREC-COVID (in BEIR) annotates the
pool of documents retrieved by the systems submitted at the time of the competition, LoTTE uses automatic Google rankings (for “search” queries) and
StackExchange question–answer pairs (for “forum”
queries), and the Open-QA tests rely on passageanswer overlap for factoid questions. ColBERTv2
performed well in all of these settings. We discuss
other issues pertinent to LoTTE in Appendix §D.

We have compared with a wide range of strong
baselines—including sparse retrieval and singlevector models—and found reliable patterns across
tests. However, we caution that empirical trends
can change as innovations are introduced to each of
these families of models and that it can be difficult
to ensure exact apple-to-apple comparisons across
families of models, since each of them calls for
different sophisticated tuning strategies. We thus
primarily used results and models from the rich
recent literature on these problems, with models
like RocketQAv2 and SPLADEv2.
