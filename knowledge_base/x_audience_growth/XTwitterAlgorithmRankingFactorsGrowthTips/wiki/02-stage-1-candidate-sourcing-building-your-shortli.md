> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Stage 1: Candidate Sourcing — Building Your Shortlist
**In one sentence:** The algorithm pulls roughly 1,500 potentially relevant posts split roughly 50/50 between in-network (followed accounts ranked by Thunder on past engagement) and out-of-network (found via SimClusters and graph traversal) candidates, with Grok semantically evaluating 100M+ daily posts so even zero-follower niche creators can reach the right audience.
## Key points
- The algorithm starts by pulling together roughly 1,500 posts it thinks might be relevant to the user.
- The candidate pool is split roughly 50/50 between in-network and out-of-network sources.
- In-network candidates come from accounts the user follows and are ranked by the Thunder component on past engagement history with each creator.
- Regular replies to a creator's posts push that creator's new posts toward the front of the candidate pool.
- Out-of-network candidates come from accounts the user has never interacted with and are found via SimClusters, which groups users into interest communities and surfaces popular posts from those communities.
- Out-of-network candidates are also found via graph traversal, which maps who interacts with whom to find posts that similar users are engaging with.
- Grok evaluates all 100M+ daily posts semantically, understanding meaning and context rather than just matching keywords, so a small creator posting about niche topics can reach the right audience even with zero existing following.
---
## In-network candidates
**Covers:** Stage 1 candidate sourcing — how the shortlist of eligible posts is built.

In-network candidates come from accounts you follow. X uses a component called Thunder to rank these by your past engagement history with each creator. If you regularly reply to someone's posts, their new posts jump toward the front of your candidate pool.

## Out-of-network candidates

Out-of-network candidates come from accounts you've never interacted with. X uses two methods to find them:

| Method | Mechanism |
|---|---|
| SimClusters | Grouping users into interest communities (e.g., "indie music fans" or "startup founders") and surfacing popular posts from those communities. |
| Graph traversal | Mapping who interacts with whom to find posts that people similar to you are engaging with. |

## Grok semantic evaluation

Grok now evaluates all 100M+ daily posts semantically, understanding meaning and context rather than just matching keywords. A small creator posting about niche topics has a real shot at reaching the right audience — even with zero existing following.

**Covers:** Stage 1 candidate sourcing — how the shortlist of eligible posts is built.
