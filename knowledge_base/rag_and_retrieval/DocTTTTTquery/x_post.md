> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# castorini/docTTTTTquery — X post
## Post
Interesting read on retrieval from Castorini, search group: T5 writes questions docs answer, indexed with them.
BM25, word match, 18.6 to 27.2 MRR@10 on MS MARCO, a search test, 64 vs 55ms.
Pay once, stay fast. First stage, not stack. Retry for RAG recall?
https://github.com/castorini/docTTTTTquery
## Long version
Interesting read on retrieval from Castorini, search group: T5 writes questions docs answer, indexed with them.
BM25, word match, 18.6 to 27.2 MRR@10 on MS MARCO, a search test, 64 vs 55ms.
Pay once, stay fast. First stage, not stack. Prior work got 21.8; best non-BERT 27.7.
How it works: sample 80 questions per passage with T5, keep 40, append to the text, index as before. T5-large did not beat T5-base.
Shown on one 2019 test of 6,980 queries only, so weigh it as a baseline bet.
I would trial it as a filtered BM25 recall boost for RAG, not blind concat. Worth retrying for RAG recall?
https://github.com/castorini/docTTTTTquery
## Reply
Castorini docTTTTTquery repo, 2019, MS MARCO passage ranking.
## Media
none
## Why this angle
Core idea: T5-predicted questions appended to docs make plain BM25 much better at near-same speed, carried by the line "T5 writes questions docs answer, indexed with them."
Chose the index-time-cost take ("Pay once, stay fast. First stage, not stack.") over pipeline detail because critical_thinking.md judges it a better first stage, not a full stack, verdict trial.
Evidence kept to the one paired lift, 18.6 to 27.2 MRR@10 at 64 vs 55ms with 21.8/27.7 context, dropping toolchain and bloat detail to the long version.
