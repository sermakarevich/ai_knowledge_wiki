> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Evaluating Chunking Strategies for Retrieval-Augmented Generation on Academic Texts — X post

## Post
Interesting read on RAG chunking from Kreileder et al., Deggendorf CS, suggesting recursive beats semantic chunks.
13 theses: recursive 0.5 vs 0.3 fixed Context F1, cluster poor.
I keep recursive, clean first; judges failed 44%.
Clean first, tune chunkers?
https://arxiv.org/abs/2607.01852

## Long version
Interesting read on RAG chunking from Kreileder et al., Deggendorf CS, suggesting recursive beats semantic chunks.
They compared 150-word fixed chunks, recursive splits on paragraphs and sentences, and clustering similar sentences, on 13 theses of 10-27k words. The gap is clear.
On thesis-specific questions recursive reached 0.5 Context F1, a retrieval score, vs 0.3 fixed, cluster poor. General questions scored 0 for all, front-matter dot leaders polluting retrieval.
I keep recursive, clean first; judges failed 44% on faithfulness, so answer scores need care.
Clean first, tune chunkers?

## Reply
Kreileder, Reisinger and Fischer, Deggendorf Institute of Technology, 2026.

## Media
Fig. 5 Context-F1 boxplots (fixed vs free questions by chunker).

## Why this angle
Core idea: on long structured theses recursive structure-aware chunking beats cluster-based semantic chunking despite its extra compute, carried by "suggesting recursive beats semantic chunks".
Chose recursive 0.5 vs 0.3 fixed Context F1 with cluster poor as the one comparison carrying the keep-recursive take, plus the 44% faithfulness failure as the caveat that forces caution on answer scores; left out the AQS formula, TF-IDF similarity and document-dependent variance.
