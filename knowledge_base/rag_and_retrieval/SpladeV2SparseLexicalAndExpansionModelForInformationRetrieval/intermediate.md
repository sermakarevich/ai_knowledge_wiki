> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# **SPLADE v2: Sparse Lexical and Expansion Model for** **Information Retrieval** — Intermediate

## The problem

First-stage retrieval has a different job from re-ranking. The re-ranker can read a small candidate
set carefully, while the first stage must score millions of passages cheaply and miss as few relevant
ones as possible. Classical bag-of-words retrieval with an inverted index does this efficiently and
preserves exact term matching, but it fails whenever a relevant document uses different words from
the query. That vocabulary mismatch is the central problem here, and the goal is to fix it without
giving up sparse inverted-index efficiency compared with dense vector search.

Dense retrieval was the fashionable alternative: encode query and document as single vectors and search
with approximate nearest neighbors. It handles paraphrase well but drops explicit term matching, and its
accuracy still benefits from bag-of-words signals compared with pure dense scoring. Token-level interaction
models recover fine-grained matching, yet they store an embedding per token occurrence, which raises index
size and serving cost compared with a sparse posting list. The engineer thus faces a three-way tension
between mismatch robustness, exact-match grounding, and index and latency cost.

Earlier learned-sparse methods each solved only part of the problem. Some re-weighted only terms already
present in the document, so they could not add missing synonyms compared with true expansion methods.
Generative expansion wrote new query-like terms into each document but needed repeated beam-search decoding
passes and indirect query-likelihood training compared with a single-encoder ranker trained on ranking loss.
Other interaction-matrix methods estimated per-token vocabulary importance but pooled those signals by
summation, which blurs strong single-token evidence compared with taking the strongest signal.

SPLADE v2 revisits pooling, index-time efficiency, and training signal inside the sparse lexical framework.
Everything still compiles to weighted vocabulary terms served by an inverted index and scored by dot product,
so deployment looks like classical retrieval compared with operating a vector index. The changes raise ranking
quality substantially while keeping sparsity controls that let one team serve a fast cheap index and another
a larger accurate one from the same architecture compared with maintaining two separate stacks.

## Main ideas

1. **Max-pooling aggregation (SPLADE-max):** replace the sum over input-token contributions with a max,
so each vocabulary term keeps its strongest supporting signal rather than accumulating weak ones, improving
ranking quality and the quality-versus-cost trade-off compared with the original sum-pooled SPLADE baseline.
2. **Document-only encoder without query expansion (SPLADE-doc):** drop query expansion and query weighting
and score by summing stored document weights for raw query terms, so the index builds fully offline with one
forward pass per document compared with generative expansion needing repeated decoding passes per document.
3. **Two-stage distillation on harder negatives (DistilSPLADE-max):** train a SPLADE retriever plus a
cross-encoder re-ranker, then mine harder negatives with the trained retriever and distill the re-ranker
margins into a fresh SPLADE model, giving the largest accuracy jump compared with sparse human labels alone.

## How it works

Each input token's contextual embedding is projected through the masked-language-model head to score every
vocabulary term — how strongly this token implies each dictionary word, including words never written in the
text. Negative scores are discarded by rectification, positives pass through log saturation that damps runaway
values, and the per-token vectors are pooled across the sequence into one sparse vector. Ranking is a dot
product of query and document vectors, exactly what an inverted index executes, compared with the brute-force
exact search often used to benchmark dense retrievers in published results.

The pooling change is small in code and large in behavior. Summation lets many weakly related tokens pile up
into a spuriously large weight, while maximization asks only whether any single token strongly supports the
term. Expanded terms then behave like confident paraphrases rather than accumulated noise, which explains the
consistent gain over sum pooling on in-domain and zero-shot tests compared with otherwise identical training.
Conceptually this aligns the model with contemporary max-interaction designs compared with the earlier
sum-based aggregation it replaces.

The document-only variant removes the query encoder entirely: the query is a plain token set and the score sums
precomputed document weights for those tokens. Since the score depends only on document-side weights, the whole
collection is encoded once offline and indexed like a classical term-weight index, with no neural work on the
query path compared with running a query encoder online per request. Training and reindexing need one forward
pass per document compared with multiple decoding passes for generative expansion, which matters when collections
change compared with a static benchmark snapshot.

Training pairs a contrastive ranking loss with sparsity control. Each step contrasts a positive passage against
a hard negative plus the positives of other queries in the batch, learning from mined confusable passages and a
large in-batch negative pool compared with isolated query-positive pairs alone. Separate sparsity regularizers
penalize dense queries and dense documents independently, pressing harder on queries because query density fans
out into posting-list traversal per request compared with document density, which mostly grows index size. The
penalty warms up gradually so the model learns useful expansions before sparsity bites, compared with full
pressure from step one, which would strangle expansion early.

Distillation upgrades the supervision. A cross-encoder teacher reads query-passage pairs jointly and emits margin
scores saying by how much one passage beats another, and the student SPLADE model learns to reproduce those margins
on triplets whose negatives came from an already-trained SPLADE retriever. Those retriever-mined negatives are
harder than the lexical negatives of round one, so the student sees more informative comparisons compared with
retraining from scratch on the original triplets. The full recipe — hard negatives plus in-batch negatives,
pretrained initialization, warmed-up sparsity control, margin-based distillation — is standard neural-retrieval
practice applied carefully rather than an exotic trick compared with one-off modifications.

## Evidence

Max pooling lifts quality by nearly two points compared with the SPLADE baseline under the same protocol:
SPLADE-max reaches an MRR at ten of about zero point three four zero on the development set compared with about
zero point three two two for the baseline, with recall at one thousand of about zero point nine six five compared
with about zero point nine five five. On the deeply judged set it reaches an NDCG at ten of about zero point six
eight four compared with about zero point six six five for the baseline, with recall of about zero point eight
five one compared with about zero point eight one three. That puts it near the token-level interaction model at
about zero point three four one and ahead of the impact-learned index at about zero point three two six on
development MRR compared with those sparse references, and its quality-versus-cost curve dominates the
sum-pooled curve across operating points compared with the earlier aggregation.

The document-only encoder keeps surprising quality for its simplicity. It matches the original full SPLADE at about
zero point three two two development MRR compared with the same baseline value, and reaches about zero point six
six seven judged NDCG compared with about zero point six six five for the baseline, while beating generative
expansion at about zero point two seven seven development MRR and about zero point six four two judged NDCG
compared with those lower references. Development recall of about zero point nine four six compares closely with
about zero point nine five five for the baseline, while judged recall of about zero point seven four seven trails
about zero point eight one three, the expected price of skipping query expansion compared with query-expanding kin.
At high sparsity it holds MRR near twenty-nine point six with only about nineteen stored weights per document on
average compared with the multi-pass decoding cost of generative expansion at similar quality.

Distillation gives the largest gain. The distilled max-pooled model reaches about zero point three six eight
development MRR compared with about zero point three four zero for the undistilled max-pooled model and about
zero point three two two for the original baseline, with recall at one thousand of about zero point nine seven
nine compared with about zero point nine six five and zero point nine five five for those references. On the
judged set it reaches about zero point seven two nine NDCG compared with about zero point six eight four for the
undistilled model, described as more than nine percent over the earlier generation on that metric, with recall of
about zero point eight six five compared with about zero point eight five one. That matches strong dense systems
at about zero point three five nine and zero point three four seven development MRR compared with those dense
references, sits just under the optimized dense system at about zero point three seven zero, and far exceeds the
lexical baseline at about zero point one eight four development MRR and about zero point five zero six judged
NDCG compared with those much lower values.

Efficiency behaves like a dial, not a cliff. The study reports about zero point three six eight development MRR
near four expected scoring operations per pair compared with about zero point three five at only about zero point
three operations, so cutting expected work by more than an order of magnitude costs only a few points of quality
compared with the high-accuracy operating point. The practical reading is to pick regularization strength for a
latency or index budget and stay on a competitive frontier compared with an unregularized expansion model whose
index would be far denser for little extra accuracy.

Zero-shot generalization is the strongest claim. Averaged over the available heterogeneous collections, the
distilled model reaches about zero point five zero zero overall NDCG at ten compared with about zero point four
six zero for the next-closest sparse reference and mid-zero point four averages for lexical and dense baselines,
and about zero point five zero six on the strict zero-shot average compared with about zero point four six four
for the runner-up. It is best on eleven collections compared with about two each for the strongest lexical and
dense references and none for the rest. The authors frame this as near state-of-the-art in-domain plus clearer
leadership out-of-domain compared with recent dense models under the same protocol, noting several collections
were unavailable in their subset compared with the full benchmark.

## How to apply it

Treat the three variants as quality and latency tiers. Pick the distilled max-pooled model when quality dominates
and a query encoder is affordable, the undistilled max-pooled model as a strong default with both query and
document expansion, and the document-only encoder when query-time inference must go away or the index must rebuild
cheaply, accepting lower judged recall compared with the query-expanding variants. In a generation stack, any tier
serves as a first-stage candidate generator whose posting lists expose matched and expanded terms for debugging
compared with an opaque dense candidate list.

Control cost through the two sparsity strengths rather than post-hoc truncation. Press the query side when
per-request latency binds, since query density fans out into posting-list traversal compared with document density,
which mainly grows index size. Warm the penalty gradually, validate checkpoints by quality at fixed cost rather
than loss alone, and trace the quality-versus-cost curve before committing to an index compared with tuning raw
accuracy and hoping the index stays servable.

Adopt distillation when labels are thin. Reuse or train a strong cross-encoder teacher, mine negatives with the
current sparse retriever rather than lexical negatives only, and supervise margin differences rather than binary
labels, since margins carry teacher confidence compared with zero-or-one targets. Expect the biggest wins on deeply
judged and out-of-domain queries, and confirm with recall at large depth plus a zero-shot suite compared with
stopping at a single in-domain cutoff.

Monitor expansion as observable behavior. Inspect which query terms gain synonyms and which document terms the model
invents, track average stored weights per document alongside recall, and watch posting lists of over-frequent
expanded terms, since skewed term frequencies concentrate cost in a few lists compared with evenly spread dense
dimensions. Carry this conclusion into practice: max pooling plus distillation rivals strong dense systems in-domain
and leads them out-of-domain, while document-only encoding offers a cheaper serving shape at small quality loss
compared with the full query-and-document model.
