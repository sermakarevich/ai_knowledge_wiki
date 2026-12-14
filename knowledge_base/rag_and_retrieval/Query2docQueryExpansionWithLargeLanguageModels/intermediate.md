> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]
# **Query2doc: Query Expansion with Large Language Models** — Intermediate
## The problem
Search queries are short, ambiguous, and missing the background that documents contain.
A user types a few words, while the relevant passage uses fuller names, synonyms,
and explanatory context, so exact term matching fails even when the answer exists
in the corpus.

Classical sparse retrieval such as BM25 is strong out of domain but suffers directly
from this lexical gap. Classic pseudo-relevance feedback such as RM3 tries to close
the gap by expanding the query with terms from the top-ranked first-pass documents.
That helps only slightly on MS-MARCO and TREC DL because the first pass is often
noisy, so expansion terms come from irrelevant passages.

Dense retrievers encode queries and documents into embeddings and match by similarity.
They do well when large amounts of labeled training data are available, yet most
strong dense systems use no query expansion at all. Document expansion such as
doc2query goes the other direction and enriches the index, but it requires training
a generator on all available labeled data.

Query2doc reframes expansion as knowledge supply rather than feedback filtering.
Large language models pretrained on web-scale text have memorized entities, relations,
and phrasing patterns. The paper asks whether prompting such a model to write a short
answering passage, then appending that passage to the query, can disambiguate the
intent and add the missing terms without changing the retriever architecture or
training pipeline.

## Main ideas
1. **Few-shot pseudo-document generation from LLM memory.** Given a query, the method
prompts an LLM with the instruction to write a passage that answers the query, plus
a small set of labeled query-passage pairs sampled from the training set for each
call. The main runs use a capable instruction-tuned model with sampling capped at a
short passage length and default sampling temperature, and the resulting generations
are released for reuse. Unlike feedback methods, the expansion text comes from model
memory rather than from potentially noisy first-pass retrieval.

2. **Sparse expansion by repeated-query concatenation.** Because the original query is
much shorter than the generated pseudo-document, the sparse query repeats the original
query several times before appending the pseudo-document. This preserves the weight
of the user's own terms against the longer generated text. The expanded string is
then used directly with standard BM25, so sparse retrieval gains require no retriever
fine-tuning, in contrast to RM3 which barely moves recall and to docT5query which
needs full supervised generator training.

3. **Dense expansion by query-plus-separator-plus-document input.** For dense retrieval
the new query concatenates the original query, a separator token, and the generated
pseudo-document, with the maximum query length raised to accommodate the longer input.
The paper tests this in two regimes: straightforward DPR training from a BERT base
with BM25 hard negatives under contrastive loss, and strong modern training with
hard-negative mining, intermediate pretraining, and distillation from a cross-encoder
teacher. The same concatenation format is used in both regimes.

4. **Expansion complementary to, not replacement for, the query.** Query2doc differs
from pseudo-relevance feedback by not depending on initial retrieval quality, and it
differs from embedding-only approaches such as HyDE by keeping both sides of the
signal. HyDE searches with pseudo-document embeddings alone under the assumption that
pseudo and true documents say the same thing in different words. Query2doc instead
shows that the original query and the pseudo-document are complementary and that their
concatenation substantially outperforms either input alone for sparse retrieval.

## How it works
The pipeline has two stages: generate, then retrieve. First the system builds a prompt
containing a brief answer-the-query instruction and a few randomly sampled training
examples, with fresh random examples selected for each call to increase prompt
diversity. It samples one short pseudo-document per query, on the order of a paragraph
rather than a full article. The released MS-MARCO generations follow this recipe.

For BM25, the system forms the expanded query by repeating the user query multiple
times and then appending the pseudo-document, using a fixed repeat count that is held
constant across datasets rather than tuned per collection. Retrieval then proceeds with
default BM25 settings. The repetition matters because otherwise the many generated
terms would drown out the few original query terms in term-frequency scoring.

For dense retrieval, the system forms the expanded query by joining the original query
and the pseudo-document with a separator, truncating to an extended query budget that
is longer than the usual short-query budget. Training otherwise follows existing
recipes: contrastive learning over query and passage embeddings with hard negatives
in the simpler DPR setup, and KL-divergence distillation from cross-encoder teacher
scores plus a weighted contrastive term in the SimLM and E5 setups. Pooling is kept
consistent with pretraining, namely CLS-style pooling for the SimLM lineage and mean
pooling for the E5 lineage.

At inference time nothing changes except the query string. The same index, the same
scorer, and the same top-k cutoff are used. That is why the authors describe the method
as orthogonal to retriever progress: a better LLM gives better pseudo-documents and a
better retriever better exploits the expanded query.

## Evidence
Sparse retrieval without any fine-tuning shows the largest effect. On the MS-MARCO dev
set, BM25 plus query2doc rises from 18.4 for BM25 alone to 21.4 with expansion on
MRR at rank 10, from 58.5 for BM25 alone to 65.3 with expansion on recall at 50, and
from 85.7 for BM25 alone to 91.8 with expansion on recall at 1000. The TREC DL jumps
are even larger: from 51.2 for BM25 alone to 66.2 with expansion on TREC DL 2019
nDCG at 10, and from 47.7 for BM25 alone to 62.9 with expansion on TREC DL 2020
nDCG at 10. Manual inspection attributes the especially large TREC gains, compared
with the smaller MS-MARCO gain, to long-tailed entity-centric queries that benefit
strongly from exact lexical match on names added by the LLM.

The classic RM3 baseline, compared against the same BM25 starting point, barely moves
the needle: its recall at 1000 reaches only 86.4 compared with 91.8 for BM25 plus
query2doc on MS-MARCO dev, and its TREC scores stay near 52.2 compared with 66.2 and
near 47.4 compared with 62.9. DocT5query reaches higher MS-MARCO dev numbers than
BM25 plus query2doc, at 27.7 compared with 21.4 on MRR at 10, but unlike query2doc it
requires training a generator on all labeled data.

Dense retrievers improve on every in-domain metric, though by less than BM25 does
compared with its own baseline. DPR moves from 33.7 without expansion to 35.1 with
expansion on MS-MARCO MRR at 10, from 80.5 without expansion to 82.6 with expansion
on recall at 50, from 95.9 without expansion to 97.2 with expansion on recall at 1000,
from 64.7 without expansion to 68.7 with expansion on TREC 2019, and from 64.1 without
expansion to 67.1 with expansion on TREC 2020. SimLM moves from 41.1 without expansion
to 41.5 with expansion on MS-MARCO MRR at 10, from 71.4 without expansion to 72.9 with
expansion on TREC 2019, and from 69.7 without expansion to 71.6 with expansion on
TREC 2020. E5 with distillation moves from 40.7 without expansion to 41.5 with
expansion on MS-MARCO MRR at 10, from 74.3 without expansion to 74.9 with expansion
on TREC 2019, and from 70.7 without expansion to 72.5 with expansion on TREC 2020.
The pattern is consistent: gains shrink as the base retriever gets stronger through
intermediate pretraining and cross-encoder distillation, compared with the large
headroom available to plain BM25.

Zero-shot transfer with MS-MARCO prompts is largely positive for BM25 but mixed for
dense models. For BM25, DBpedia rises from 31.3 without expansion to 37.0 with
expansion, NFCorpus from 32.5 without expansion to 34.9 with expansion, Scifact from
66.5 without expansion to 68.6 with expansion, Trec-Covid from 65.6 without expansion
to 72.2 with expansion, and Touche2020 from 36.7 without expansion to 39.8 with
expansion, all on nDCG at 10. Entity-centric collections such as DBpedia gain most
compared with the rest, consistent with the TREC explanation. For SimLM and E5 the
same protocol gives small drops on NFCorpus and Scifact compared with their
unexpanded baselines, for example SimLM Scifact falls from 62.4 without expansion to
59.5 with expansion and E5 Scifact falls from 70.4 without expansion to 67.5 with
expansion, attributed to mismatch between the MS-MARCO prompt distribution and those
targets.

Generator scale matters monotonically. Starting from 51.2 on TREC 2019 and 47.7 on
TREC 2020 for BM25 alone, expansion with a small 1.3B model reaches only 52.0 on
TREC 2019 and 50.2 on TREC 2020, while a mid-size 6.7B model reaches 55.1 on TREC 2019
and 50.1 on TREC 2020. A 175B first-generation instruction model jumps to 63.5 on
TREC 2019 and 58.2 on TREC 2020, the improved 175B instruction model used in the main
runs reaches 66.2 on TREC 2019 and 62.9 on TREC 2020, and GPT-4 reaches 69.2 on
TREC 2019 and 64.5 on TREC 2020 compared with all weaker generators. Smaller models
generate shorter and more error-prone text compared with larger ones, and the newer
175B model beats its predecessor through better data and instruction tuning rather
than size alone. GPT-4 was excluded from the main runs because of quota limits
compared with the models used throughout.

How the pseudo-document is used matters as much as its quality. On TREC 2019,
query-only scoring at 51.2 compared with the combined 66.2 and pseudo-document-only
scoring at 48.7 compared with the combined 66.2 both fall far short of concatenation.
On TREC 2020 the same pattern holds: query-only at 47.7 compared with the combined
62.9 and pseudo-document-only at 44.5 compared with the combined 62.9 lose badly to
the combination. The two inputs are complementary rather than redundant.

Two robustness checks round out the picture. Across labeled-data scales from a small
fraction to the full training set, DPR plus query2doc stays about one MRR point above
DPR alone on MS-MARCO dev, compared with a baseline that rises with more data, which
suggests the expansion contribution is orthogonal to supervision scale. Across three
random runs, sparse query2doc averages 64.8 on TREC 2019 and 60.9 on TREC 2020,
compared with single-run headline numbers near 66.2 and 62.9, with standard deviations
near 1.14 on TREC 2019 and 1.63 on TREC 2020 from few-shot selection and sampling
randomness.

Case studies make the mechanism concrete while flagging the failure mode. For a query
about who killed Nicholas II, the pseudo-document adds overlapping details about the
last Tsar, Bolshevik execution, and Lenin that directly reduce term mismatch against
the ground-truth passage. For a query about who sings the Monk theme song, the
pseudo-document correctly adds the song title and artist compared with the bare query,
but dates its use to the 2002 premiere rather than season two in 2003 as in the
ground truth. Iterative GPT-4 self-rewriting barely changes results, moving from 69.2
without rewriting to 68.6 with rewriting on TREC 2019 and from 64.5 without rewriting
to 64.8 with rewriting on TREC 2020, which suggests first-round text is already useful
but its subtle errors resist self-correction.

The main cost is latency. Retrieving the top 100 MS-MARCO dev results takes about
16 ms of index search for plain BM25 compared with over 2000 ms of LLM call plus
about 177 ms of index search with query2doc, because of token-by-token autoregressive
decoding plus a longer expanded query against the inverted index.

## How to apply it
Use query2doc when queries are short and entity-heavy and when retrieval quality
matters more than per-query latency. The cheapest win is BM25: generate one short
passage per query with a few in-context examples, repeat the original query several
times, append the passage, and search as usual. No retriever retraining is needed,
which makes this a practical drop-in upgrade for an existing lexical stack.

For dense retrieval, extend the query encoder budget to fit the extra passage,
join query and passage with a separator, and retrain or fine-tune with the expanded
inputs so the encoder learns the new distribution. Reuse the released MS-MARCO
generations when working in that domain, and resample few-shot examples per call
rather than fixing one prompt. Expect smaller incremental gains on top of already
distilled retrievers compared with the large jump on plain BM25, so measure
whether the extra point is worth the inference cost.

Budget for scale and errors. Reproducing the paper took on the order of 550k API
calls at a cost near 5k dollars compared with zero generation cost for plain retrieval,
mostly for training queries, while dense training itself stayed under 10 hours on
multiple GPUs compared with much longer pretraining efforts. In production, cache
expansions for head queries, use the most capable generator you can afford because
larger models expand better compared with smaller ones, keep the original query in the
expanded form because concatenation beats either side alone, and treat generated facts
as useful search terms rather than trusted answers.
