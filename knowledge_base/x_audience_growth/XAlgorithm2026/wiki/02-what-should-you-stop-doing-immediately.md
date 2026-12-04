[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# What should you stop doing immediately?
**In one sentence:** Stop six residue 2023-era behaviors — burst-posting, reply-guy spam, engagement pods, self-reposts, chasing likes, and fearing links — because each maps to a specific filter or decay function the 2026 ranker actively penalizes or ignores.
## Key points
- Stop burst-posting in a single hour: diversity decay halves the second post and crushes the third in the same viewer session.
- Stop reply-guy spam from a small account: the `lte_1000` bucket runs an extra VLM screen and tracks a metric counter every time it flags one of your replies.
- Stop using engagement pods: the transformer reads post content, not just early engagement, so old "first 30 minutes" pod boosts don't translate.
- Stop reposting your own content within hours: the already-seen bloom filter delivers one impression per user, ever, making mass-RTs a no-op.
- Stop chasing likes: likes are the lowest-tier positive — track follows, replies, DM shares, and profile clicks instead.
- Stop assuming links tank reach: nothing in the open code penalizes a link and Click is positive, so if link posts underperform, it's the post, not the URL.
---
## What should you stop doing immediately?
Each of these maps to a specific filter or decay function in the code — "not stylistic preferences, but things the ranker actively penalizes or ignores" — and most are "residue from old 2023-era growth advice."

| Stop doing | Mechanism in code |
|---|---|
| Burst-posting in a single hour | Diversity decay halves second post, crushes third in same viewer session |
| Reply-guy spam from a small account | `lte_1000` bucket, extra VLM screen, metric counter per flagged reply |
| Engagement pods | Transformer reads post content, not just early engagement; "first 30 minutes" boosts don't translate |
| Reposting own content within hours | Already-seen bloom filter: one impression per user, ever; mass-RTs are a no-op |
| Chasing likes | Likes are lowest-tier positive; follows, replies, DM shares, profile clicks matter instead |
| Assuming links tank reach | No link penalty in open code; Click is positive; underperformance is the post, not the URL |

**Covers:** Covers reach-killing behaviors to stop under the 2026 X algorithm.
