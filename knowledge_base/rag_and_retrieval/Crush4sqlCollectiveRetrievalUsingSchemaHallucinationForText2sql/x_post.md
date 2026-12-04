> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# CRUSH4SQL: Collective Retrieval Using Schema Hallucination For Text2SQL — X post

## Post

Interesting read on Text-to-SQL from Kothyari at IIT Bombay, suggesting guess tables then map to real ones.
Guesses search alone, keep covering set.
Coverage beats embeddings: 71% vs 56% at 10 tables on BirdUnion, merged schemas.
Trust it on messy schemas?
https://arxiv.org/abs/2311.01173

## Long version

Interesting read on Text-to-SQL from Kothyari at IIT Bombay, suggesting guess tables then map to real ones.
Guesses search alone, keep covering set plus linked tables.
Coverage beats better embeddings, not a new embedder.
BirdUnion, merged schemas: 71% vs 56% recall at 10 tables.
SpiderUnion: 83% vs 77%. Gains hold to about 30 tables, then extra schema distracts the writer.
Mostly merged test schemas though, only 77 real warehouse questions. Still, would you trial this rerank on your retrieval?
https://arxiv.org/abs/2311.01173

## Reply

Kothyari et al., IIT Bombay, 2023

## Media

Table 10 retrieval comparison on a student-friends/likes question (Single Embedding vs CRUSH)

## Why this angle

Core idea: Text-to-SQL schema retrieval by hallucinating an ideal schema first, then collectively mapping probes to real tables — carried by the post's line "suggesting guess tables then map to real ones".
Chose the coverage-beats-embeddings take with BirdUnion 71% vs 56% at 10 tables because it is the largest low-budget gap and the ablations back set composition over token granularity.
Left out SocialDB, EM/EX and entropy details for length; the merged-benchmark caveat lives in the long version.
