> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Question-Based Retrieval using Atomic Units for Enterprise RAG — In Plain Language

## What is this about?
This paper is about fixing search inside company assistants.

Many companies build a helper that answers questions from their own documents.
The helper works in three steps: split documents into chunks,
find the few chunks that answer the question, then ask a language
model to write the answer from those chunks.

The weak link is the middle step: finding the right chunk.
If the wrong chunk is found, the final answer is wrong too.

The authors propose a simple idea done before anyone asks a question:
break each chunk into tiny facts, then invent the questions
each tiny fact could answer. At search time, match the user's
question against those invented questions instead of against
big blurry chunks.

It needs no extra training. It uses an off-the-shelf embedder
plus a chat model to do the breaking and question-writing once,
up front.

## Why does it matter?
Normal search compares a short question with a long paragraph.

A paragraph mixes many topics, so its average meaning can look
far away from the question even when it holds the answer.
The question asks for missing information, while the paragraph
states information. They live in different shapes.

That mismatch is worse for private company data.
The language model does not already know internal policies,
tickets, manuals, or fictional product stories, so it cannot
guess its way out. It must retrieve correctly or it will invent.

Older fixes rewrite the user's question at query time, for example
by guessing a hypothetical answer first. That helps on public
Wikipedia-style facts the model already knows, but fails on private
or fictional text where the guess is useless.

This work fixes the other side: prepare the document store so
real user questions have something shaped like a question to land on.

The reported effect is large: on Wikipedia-style SQuAD data recall
at rank 1 rises from about 65% to about 76% with the small
all-mpnet-base-v2 embedder, and on fictional BiPaR stories question
matching adds roughly 14 points of rank-1 recall with e5-base-v2,
where query-rewriting alone hurts.

## How does it work?
Think of a library where each shelf holds a thick folder.

Old way: write one summary card per folder, then match your
question to those cards. Often you pick the wrong folder because
the card averages too much together.

New way, in three passes:

1. Split folders into slips.
Each chunk becomes a set of atoms. A structured atom is just
one sentence. An unstructured atom is a standalone fact rewritten
by a chat model, so one sentence with two facts becomes two slips.

2. Write practice questions for each slip.
For every atom, generate up to 15 closed-answer questions that this
atom could answer, using the surrounding chunk for context.
Now each folder is represented by a cloud of questions probing
its different corners.

3. Match question to questions.
Embed the user's question and all synthetic questions with the same
sentence embedder. Pick the closest synthetic question by cosine
distance, then return its parent chunk to the answer-writer.
Only the parent chunk counts for scoring; the helper atom and
question IDs are thrown away after pointing to it.

Why questions beat statements: a statement says "Paris is the
capital of France," while a user asks "What is the capital of
France?" Two questions share shape and vocabulary, so their
vectors sit closer together than a question and an answer do.

The catch is storage. SQuAD needs 2,067 chunk vectors in the old
way, but 13,630 sentences or 16,793 generated atoms times up to 15
questions each in the new way. The good news is most questions repeat
each other. Keeping a diverse half holds peak recall, and even
keeping only 20% costs just a little recall.

## Where can this be used?
Any place where answers must come from private documents, not
from the model's memory:

- Internal helpdesks over policies, runbooks, tickets, and wikis.
- Customer support that must cite the exact manual paragraph.
- Legal, finance, or medical search where a wrong chunk means a
wrong answer and no guessing is allowed.
- On-premise assistants whose data changes often, so retraining
is too costly and a one-time indexing pass is cheaper.
- Fictional or brand-new domains — product lore, unreleased specs,
novels — where hypothetical-answer tricks fail because the model
has never seen the facts.

It pairs well with existing tricks. Because it changes what is
stored before indexing, it can still be combined with query
rewriting at query time and with re-ranking or filtering after
retrieval.

The limits: it was tested only on small SQuAD and BiPaR setups with
one correct chunk per question. Multi-step questions that need two
atoms together and large BEIR-style benchmarks are left for later.

## Conclusions & takeaways
- Retrieval, not answer-writing, is the bottleneck to fix first.
- Small pieces beat big averages: atoms match questions better
than whole chunks do.
- Same shape matches best: synthetic questions beat atomic
statements because question-to-question distance is smaller.
- Unstructured facts beat raw sentences, reaching the top rank-1
scores in the tests.
- Query-guessing helps only when the model already knows the world;
on private or fictional stores it stalls, while question-indexing
still gains.
- You can throw away over half the synthetic questions and keep
peak recall — keep a diverse subset to control cost.
- Watch diversity pruning: pushing for maximum variety can surface
odd unanswerable questions, so validate the kept set.

In short: do extra homework once at indexing time — split, rewrite
as facts, invent questions — so everyday lookup becomes easy,
accurate, and training-free.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| RAG | Helper that finds documents first, then writes an answer from them. |
| Chunk | One paragraph-sized slice of a document stored for search. |
| Dense retrieval | Search by meaning vectors instead of exact keywords. |
| Embedding | A list of numbers that places a text's meaning in space. |
| Cosine distance | How far apart two meaning vectors point; smaller means closer. |
| Atom | One tiny standalone fact taken from a chunk. |
| Structured atom | An atom that is simply one original sentence. |
| Unstructured atom | An atom rewritten by a model as one clean fact. |
| Atomic question | A practice question invented to be answered by one atom. |
| HyDE / GAR | Trick that rewrites the user's question into a fake answer before searching. |
| Recall at K | Share of questions whose true chunk lands in the top K results. |
| Synthesizer | The language model that writes the final answer from found chunks. |
