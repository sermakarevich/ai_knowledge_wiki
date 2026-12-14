> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Dense Passage Retrieval for Open-Domain Question Answering — Intermediate

## The problem

Open-domain question answering asks a system to answer a factoid question from all of Wikipedia rather than from a given paragraph.
The standard working design splits this into two stages. A retriever first narrows millions of passages down to a small candidate set,
and a reader then examines only that set to extract the answer span.

That split makes retrieval the bottleneck. Reading comprehension alone can score above 80% exact match on SQuAD,
when the gold paragraph is given, yet the same kind of reader falls below 40% exact match in the open setting, when it must rely on retrieved passages.
If the retriever misses the evidence, the reader never gets a chance.

Classical retrieval here is sparse TF-IDF or BM25 over an inverted index. It is fast and strong on exact words, but it fails when the question
and the evidence use different words for the same thing. The paper gives the memorable case of asking about the bad guy
in Lord of the Rings while the passage says villain Sauron. A term matcher sees little overlap, while a human sees the same meaning.

Dense retrieval is proposed as the complement. Questions and passages are encoded as low-dimensional learned vectors,
so paraphrases such as bad guy and villain can land near each other even with no shared tokens, and the encoding function itself can be trained.
Efficient maximum inner-product search then makes searching millions of such vectors practical.
The open question was whether dense vectors alone could beat sparse retrieval without costly extra pretraining.

Before DPR, that had not happened except in ORQA. The belief was that good dense vectors needed very many labeled pairs.
ORQA used an expensive inverse cloze pretraining task on raw text, predicting the block around a masked sentence, and it never fine-tuned
its passage encoder on question-answer pairs. DPR asks whether careful fine-tuning of both encoders on existing
question-passage pairs is enough, using BERT pretraining instead of a new pretraining task.

## Main ideas

1. **Dual-encoder retriever with decomposable dot-product score.**
Questions and passages each get their own BERT-base encoder, with the CLS token taken as a 768-dimensional representation.
Relevance is the dot product of the two vectors. The form is deliberately simple and decomposable, so every Wikipedia
passage can be encoded once offline and searched with maximum inner-product search, leaving only the question to encode at run time.

2. **In-batch negatives plus one BM25 hard negative.**
Positives are treated as given, while negatives must be mined. DPR reuses the gold passages of the other questions in the same mini-batch
as negatives, turning one batch of questions into a full matrix of question-passage pairs at almost no extra encoding cost.
It then adds one BM25 passage that matches question words but lacks the answer, a hard lexical distractor, and trains with negative
log-likelihood of the positive over all of these negatives.

3. **Fine-tuning on question-passage pairs alone, no extra pretraining.**
The central methodological claim is that this training recipe is sufficient. Both encoders are fine-tuned on pairs already available from QA data,
using gold contexts where they exist and the top BM25 passage containing the answer elsewhere.
No inverse cloze pretraining and no joint retriever-reader pretraining in the style of ORQA or REALM is required.

4. **Isolated retriever-plus-reader pipeline for end-to-end QA.**
DPR is plugged into a separate neural reader rather than trained jointly. The reader assigns each retrieved passage a selection score, extracts
candidate answer spans with span scores, and returns the best span from the highest-scoring passage.
Its cross-attention between question and passage is more expressive than the dual encoder but too costly for full-corpus search,
so it reranks only the top retrieved passages. The paper shows this simpler isolated training beats a comparable
joint retriever-reader update.

## How it works

At index time DPR splits English Wikipedia into disjoint 100-word blocks, each prepended with its article title, yielding a corpus of about
21 million passages. The passage encoder maps every block to a dense vector once,
and those vectors are stored in a FAISS index for fast inner-product search.

At query time the question encoder maps the input question to one vector, FAISS returns the closest passages, typically the top 20 to top 100,
and the reader examines only that small set. Retrieval accuracy is defined as the fraction of questions for which
this returned set contains an answer span.

Training frames ranking as metric learning. Each training instance has one question, one positive passage,
and a set of negatives, and the loss is the negative log-likelihood of the positive under a softmax over the positive plus negatives.
With in-batch negatives, a batch of questions yields a similarity matrix of all questions against all passages in the batch, so each question
sees every other question's positive as a negative. The main configuration uses a batch with 128 questions, one extra BM25
negative per question, Adam with learning rate 1e-5 plus linear warm-up, dropout 0.1, and tens of epochs depending on dataset size.

The reader is trained separately on passages the retriever returns. For each question it samples one positive and the remaining negatives
from the top 100 retrieved passages, with 24 passages per training instance, and maximizes the likelihood of correct spans in the positive passage
plus the likelihood of selecting that passage. For small datasets the reader starts from one trained on Natural Questions
and is then fine-tuned, which is the multi-dataset setup.

## Evidence

On retrieval, DPR beats a tuned Lucene BM25 baseline by 9 to 19 points absolute in top-20 accuracy across open QA datasets, with the gap largest
at small cutoffs where precision matters most. On Natural Questions test, DPR reaches 78.4% top-20 accuracy compared
with 59.1% for BM25, and 85.4% top-100 accuracy compared with 73.7% for BM25.
The headline small-k comparison is 65.2% for DPR versus 42.9% for BM25 in top-5 accuracy, which shows how much more often the very first
passages already contain the answer.

That retrieval gain carries into final answers. With the same style of reader, DPR reaches 41.5% exact match on Natural
Questions compared with 32.6% for the BM25-fed reader and 33.3% for ORQA, and DPR-based systems take the state of the art on four of five datasets
by 1 to 12 points absolute over the prior best, depending on the dataset. Higher retrieval accuracy generally means higher exact match, except on
SQuAD, discussed below. A hybrid that reranks the union of BM25 and DPR top-2000 passages can help
further in some settings, but dense-only retrieval already wins outright.

Training ablations show why the recipe works. In standard training with 7 negatives and no in-batch sharing, the negative
source matters little at cutoff 20 and above, scoring 64.3% top-20 accuracy with random negatives compared with 63.3% with BM25 negatives and 63.1%
with gold negatives on Natural Questions development data. Switching the same 7 gold negatives to in-batch training jumps to 69.1%
top-20 accuracy compared with 63.1% without in-batch sharing, because the batch reuses computation to create many more pairs.
Growing the batch then helps steadily, from 69.1% top-20 accuracy with 7 in-batch negatives compared with 70.8% with 31 negatives and 73.0% with 127
negatives, with parallel gains at top-5 and top-100.

Hard negatives add the next large jump. Adding one BM25 negative to 31 in-batch negatives raises accuracy to 77.3%
top-20 accuracy compared with 70.8% without that hard negative, and to 65.0% top-5 accuracy compared with 52.1% without it.
The full setting with 127 in-batch negatives plus 128 BM25 negatives reaches 78.0% top-20 accuracy compared with 73.0% with in-batch negatives alone,
while adding a second BM25 negative does not help further, scoring 76.4% top-20 accuracy compared with 77.3% with one BM25 negative.
Distant supervision is cheap: using the top BM25 passage containing the answer as the positive costs only about one point, scoring 77.1% top-20 accuracy
compared with 78.1% with gold-matched positives on Natural Questions development data.
For scoring and loss, dot product with negative log-likelihood remains best at 78.1% top-20 accuracy compared with 76.1% for L2 with the same loss
and 77.2% for dot product with triplet loss, while cosine is worse than both.

DPR is also sample efficient and transferable. On Natural Questions development data, training on only 1,000 examples already
beats BM25, and accuracy rises consistently as data grow from 1,000 to 59,000 examples.
A model trained only on Natural Questions loses just 3 to 5 points when tested directly on WebQuestions and TREC, scoring 69.9% top-20 accuracy compared
with 75.0% for the fine-tuned model on WebQuestions and 86.3% compared with 89.1% on TREC, while still far above BM25 at 55.0% on WebQuestions
compared with BM25 and 70.9% on TREC compared with BM25. Multi-dataset training helps the smallest sets most, lifting TREC retrieval
to 89.1% top-20 accuracy compared with 79.8% single-dataset and WebQuestions to 75.0% compared with 73.2% single-dataset.

SQuAD is the informative exception. There BM25 reaches 68.8% top-20 accuracy compared with 63.2% for DPR,
because annotators wrote questions after seeing the passage, creating high word overlap that favors term matching, and because training covers only
about 500 articles. Qualitatively the two systems fail differently: BM25 is sensitive to rare
selective phrases such as Thoros of Myr where DPR can miss them, while DPR captures semantic matches such as body of water to sea and channel with no
shared words where BM25 misses them.

On cost, FAISS serves 995 questions per second for top-100 search compared with 23.7 questions per second per CPU thread for Lucene BM25, but building
the dense index costs about 8.8 hours on 8 GPUs for embeddings plus 8.5 hours for the index compared with about 30 minutes for the Lucene inverted index.
The reader fits 100 passages in one batch on a single 32GB GPU at about 20ms latency, and on Natural Questions 50 passages is optimal while 10 passages
loses little at 40.8% exact match compared with 41.5% with more passages. Joint retriever-reader training reaches only 39.8% exact match compared
with 41.5% for the isolated pipeline on Natural Questions, supporting the simpler design.

## How to apply it

Use DPR when questions are real user queries and wording varies. That is the Natural Questions, TriviaQA, WebQuestions, and TREC regime,
where semantic matches matter more than exact overlap. Do not expect the same win on SQuAD-style data collected by writing questions
from a visible paragraph, where BM25 keeps an edge from lexical overlap and a hybrid is safer.

Build the corpus as short fixed blocks, not natural paragraphs. Split cleaned Wikipedia into disjoint 100-word passages, prepend each title,
encode all passages once with the passage encoder, and index with FAISS for inner-product search.
At run time encode only the question, retrieve the top 50 to 100 passages, and let a cross-attention reader select the passage and span.
Tune that cutoff on development data, since fewer passages cost little accuracy and save reader compute.

Train both encoders with in-batch negatives plus one BM25 hard negative under negative log-likelihood, starting from BERT-base rather than adding
a new pretraining task. Use a large batch if memory allows, since accuracy rises with batch size,
and keep one hard negative because the second adds nothing. Where only answers exist, use the top BM25 passage containing the answer
as the positive, accepting about one point of retrieval loss compared with gold-matched positives.
For a small target set, train jointly on larger sets or fine-tune a Natural Questions retriever and reader rather than training from scratch,
since that transfer loses only a few points compared with full fine-tuning while remaining far above BM25.

In production, treat the dense index build as an offline batch cost and retrieval as the online win.
Dense search serves far more queries per second than per-thread Lucene once built, so re-encode the corpus infrequently and keep BM25 around
for rare-entity queries or as a hybrid rerank signal where exact phrases such as names decide the answer.
Monitor top-k containment alongside exact match, because retrieval gains are what drive the final QA gains in this architecture.
