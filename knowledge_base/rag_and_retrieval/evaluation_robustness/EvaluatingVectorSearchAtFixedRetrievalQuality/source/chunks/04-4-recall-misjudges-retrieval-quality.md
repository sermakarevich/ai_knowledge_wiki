# **4 Recall misjudges retrieval quality**

### **4 Recall misjudges retrieval quality**


In the main study and on each replication set, recall@10 and retrieval quality disagree in both directions
(Figure 1). Some configurations with low recall keep the retrieval quality, and some with high recall lose it.

Recall@10 here is the share of the exact top-10 vectors among a system’s top-10 retained vectors.

The two measures count different things. Recall counts how many exact neighbours a list keeps, and
retrieval quality depends only on where the relevant documents land. Proposition 2 shows that this alone
is enough for a recall gate to fail in both directions. Kuffo et al. [21] report the first direction on their sets:
recall charges a list for missing exact neighbours that are not relevant.


**Proposition** **2** (Recall does not decide the quality target) **.** _Let_ _each_ _document_ _have_ _one_ _vector,_ _let_ _each_ _query_
_have_ _a_ _single_ _relevant_ _document,_ _and_ _let_ _exact_ _search_ _rank_ _that_ _document_ _first._ _Let_ _k_ _≥_ 2 _,_ _let_ _the_ _collection_
_hold_ _at_ _least_ 2 _k_ _vectors,_ _and_ _let_ 0 _< f_ _≤_ 1 _._ _Then_ _there_ _are_ _top-k_ _lists_ _with_ _recall@k_ = 1 _/k_ _on_ _every_ _query_ _that_
_meet_ _f_ _,_ _and_ _top-k_ _lists_ _with_ _recall@k_ = ( _k −_ 1) _/k_ _on_ _every_ _query_ _that_ _miss_ _f_ _._ _Hence,_ _for_ _every_ _gate_ _g_ _with_
1 _/k_ _< g_ _≤_ ( _k −_ 1) _/k,_ _the_ _rule_ _“recall@k_ _≥_ _g”_ _rejects_ _a_ _configuration_ _that_ _meets_ _f_ _and_ _accepts_ _one_ _that_ _misses_
_it._


_Proof._ Let _Eq_ be the exact top- _k_ vectors of _q_, with the relevant vector _rq_ first. For the first list, keep _rq_ in
first place and fill the other _k −_ 1 places with vectors outside _Eq_ . Its recall@ _k_ is 1 _/k_, and _Q_ sys _,q_ = _Q_ exact _,q_ = 1


6

for MRR@10 and nDCG@10. For the second list, take the _k −_ 1 vectors of _Eq_ other than _rq_ and one vector
outside _Eq_ . Its recall@ _k_ is ( _k −_ 1) _/k_, and _Q_ sys _,q_ = 0. In both cases _dq_ is the same for every query, so every
bootstrap resample has the same mean and _L_ ( _d_ [¯] ) = _d_ [¯] . The first list gives _d_ [¯] = 1 _−_ _f_ _≥_ 0 and meets _f_ ; the
second gives _d_ [¯] = _−f_ _<_ 0 and misses it. A gate _g_ in the stated range rejects the first list, because 1 _/k_ _< g_,
and accepts the second, because ( _k −_ 1) _/k_ _≥_ _g_ .


With _k_ = 10, every gate from just above 0.1 up to 0.9 can fail in both directions. The proposition says
only what is possible; the measurements below show what happens on our sets.


**Code** **sets:** **low** **recall,** **full** **quality** **(exploratory).** Our result lists are byte-identical on every CPU, so
the 73 CPU–set–model cells of the main study hold 22 distinct operating points of ours. Of these, 9 have
recall@10 between 0.78 and 0.9, and all 9 keep at least 99% of exact retrieval quality on held-out queries by
the point estimate. A recall@10 gate at 0.9 would have rejected every one of them. All of them are code-set
points, so this result inherits the exploratory status of the code sets (Section 8.1). Document-level recall@10,
which compares the top-10 documents instead of the top-10 vectors, gives the same picture: 9 of 22 points fall
below 0.9, the lowest at 0.78 (Appendix H). Over the 58 distinct frozen points of ours and of the dev-fastest
libraries, 14 have recall@10 below 0.9 and keep 99%, and 6, all of libraries, have recall@10 of at least 0.9 and
miss 99% on held-out queries. In the headline cells, recall@10 of our points has a minimum of 0.78 and a
median of 0.92; for the libraries’ points the two values are 0.81 and 0.93.


**Fresh** **sets:** **the** **gap** **is** **smaller** **but** **runs** **both** **ways** **(post** **hoc).** The replication sets have one vector
per document and BEIR labels. We computed recall@10 for every dev configuration of every system on them:
240 on CQADupStack and 240 on MS MARCO. Of these configurations, 157 on CQADupStack and 133 on
MS MARCO meet _f_ = 0 _._ 99 by the bound. None of them has recall@10 below 0.9 (lowest 0.90 and 0.92), so
the large recall gaps of the code sets do not replicate on these two sets. A recall gate still misjudges quality in
both directions. A gate at 0.9 admits 32 configurations on CQADupStack and 60 on MS MARCO that miss
the quality target. A gate at 0.95 rejects 31 and 26 configurations that meet it.


**Consequence.** A recall target is not a reliable stand-in for a retrieval-quality target on these sets, in either
direction. Proposition 2 shows that the disagreement is possible by construction; we did not measure which
mechanism produces it on our sets, and we state no cause. The protocol of Section 3 therefore selects every
system at a share of exact retrieval quality, which the rest of the paper uses.
