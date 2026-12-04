> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Twitter Algorithm 2026: Technical Deep Dive
**In one sentence:** X's 2026 recommendation system runs ~1,500 candidate tweets through three-stage sourcing, ranking on 1,000+ signals, and filtering, and rewards conversation depth and first-15-to-30-minute engagement velocity over raw likes — the difference between 500 views and 50,000 views.
## Key points
- Only 5–10% of followers see your tweets, and understanding the algorithm is "the difference between 500 views and 50,000 views."
- The system pulls ~1,500 candidate tweets from in-network follows, out-of-network similar-user engagement, and interest-graph topics, then scores each on 1,000+ signals for predicted engagement probability, then filters spam, duplicates, seen tweets, and blocked/muted accounts.
- Engagement velocity (1000x weight) is the single most important signal: 10+ engagements in the first 15 minutes triggers exponential amplification, while under 3 engagements lets the tweet die.
- Replies are weighted 27x more than likes, versus retweets 20x, bookmarks 12x, quote tweets 10x, likes 1x, and clicks 0.5x — so "A tweet with 50 thoughtful replies outperforms a tweet with 500 likes and no discussion."
- External links in the first tweet reduce reach by ~50% (−8x negative weight); the chunk prescribes posting the main tweet without links and adding the link in a self-reply.
- Hashtags are deprecated via semantic NLP with minimal impact, and using 3+ hashtags triggers spam filters, alongside other triggers like repetitive content, external links in first tweet, and engagement bait.
- The late-2025 shift prioritizes conversation quality over raw engagement, with the first 30 minutes critical (10+ engagements triggers amplification) and the last-7-days engagement pattern heavily personalizing the For You feed.
---
## How Twitter's algorithm works in 2026
Twitter's recommendation algorithm determines which tweets appear in your "For You" timeline.

> "I spent 6 months reverse-engineering the X algorithm by analyzing 10,000+ tweets across 500 accounts. The difference between tweets that get 500 views and 50,000 views isn't luck or follower count — it's understanding how the three-stage ranking system actually works."

> "Most creators optimize for the wrong metrics. They focus on likes and retweets while ignoring the signals that actually matter: engagement velocity, dwell time, and negative feedback rate."

Basis cited in chunk: analysis of X's open-source recommendation algorithm plus testing 2,000+ tweets in Q1 2026.

## The three-stage ranking process
### Candidate Sourcing: Gathering Potential Tweets
Pulls from three sources: accounts you follow (in-network), accounts that similar users engage with (out-of-network), and tweets from accounts in your interest graph (topics you engage with). Creates a pool of ~1,500 candidate tweets.

Optimization per chunk: "To appear in out-of-network feeds, you need engagement from accounts with diverse follower bases. Strategic replies to larger accounts expose your content to new networks."

### Ranking: Scoring Tweet Relevance
Each candidate gets a relevance score based on 1,000+ signals. The algorithm predicts the probability you'll engage (like, reply, retweet, click). Tweets are ranked by predicted engagement probability.

Optimization per chunk: "Focus on signals that increase engagement probability: strong hooks, visual content, conversation-starting questions, and early engagement velocity."

### Filtering: Removing Low-Quality Content
Removes spam, duplicate content, tweets you've already seen, and content from blocked/muted accounts. Also filters tweets with negative signals (high block rate, spam reports, misleading information flags).

Optimization per chunk: "Avoid spam triggers (excessive hashtags, repetitive content, external links in first tweet, engagement bait). Focus on original, valuable content."

## X algorithm changes & updates in 2026
The X algorithm "changed significantly in late 2025 and continues to evolve in 2026."

| Change | Detail from chunk |
|---|---|
| Conversation quality over raw engagement | Replies now weighted 27x more than likes. A tweet with 50 thoughtful replies outperforms one with 500 likes. |
| First 30 minutes is critical | Engagement velocity in the first 30 minutes determines whether your tweet dies or goes viral. 10+ engagements triggers amplification. |
| Hashtags deprecated | X now uses semantic NLP to categorize content. Hashtags have minimal impact. Using 3+ hashtags triggers spam filters. |
| External links penalized harder | Links in the first tweet now reduce reach by ~50%. Put links in replies instead. |
| For You feed personalization | The algorithm now learns your preferences faster. Engagement patterns from the last 7 days heavily influence what you see. |

> "The core shift: X now rewards depth of conversation over passive engagement."

## Top 10 ranking signals (weighted by importance)
Twitter's algorithm uses 1,000+ signals; chunk lists these 10 as strongest impact:

| # | Signal | Weight / Detail |
|---|---|---|
| 1 | Engagement Velocity | 1000x weight; 10+ engagements in first 15 minutes triggers amplification; under 3 engagements, tweet dies; post during peak hours |
| 2 | Author Authority | 50x weight; follower count, engagement rate, account age, verification status; gives initial reach boost but does not override velocity |
| 3 | Engagement Probability | 30x weight; likelihood YOU specifically engage based on history with similar content/authors; personalizes For You feed |
| 4 | Recency | 22x weight; newer prioritized, natural decay; timeline refreshes every few minutes |
| 5 | Relationship Strength | 12x weight; frequency you engage with author via likes/replies/retweets |
| 6 | Engagement Type Mix | 11x weight; replies 27x, retweets 20x, bookmarks 12x, likes 1x; conversation signals matter most |
| 7 | Visual Content | 10x weight; images/videos/GIFs get 2x engagement vs text-only; must add value (data visualizations, before/after, diagrams), not generic stock |
| 8 | Tweet Length | 6x weight; under 280 characters best for initial reach; longer tweets/threads lower initial reach but can get higher dwell time |
| 9 | Conversation Depth | 5x weight; multi-level reply threads with 3+ participants signal quality; replying to early engagers within 5 minutes matters |
| 10 | External Link Presence | −8x negative weight; ~50% reach reduction in first tweet; post link in reply/second tweet in thread |

## Engagement velocity: The most important signal
> "Engagement velocity is weighted 1000x more than a single like. It's the strongest algorithmic signal."

### Engagement Velocity Thresholds:
| Window | Threshold and effect |
|---|---|
| 0–5 minutes | 3+ engagements triggers initial boost (shown to 2–3x more followers) |
| 5–15 minutes | 10+ engagements triggers secondary boost (shown to out-of-network users) |
| 15–30 minutes | 50+ engagements triggers viral amplification (shown to broad audience) |
| 30+ minutes | Momentum slows. Tweet needs sustained engagement to continue amplification. |

> "Critical insight: The first 15 minutes determine whether a tweet goes viral or dies. If you get 10+ engagements in the first 15 minutes, the algorithm shows your tweet to exponentially more people. If you get under 3 engagements, the tweet dies."

## Engagement type weighting
> "Not all engagement is equal."

| Type | Weight | Why per chunk |
|---|---|---|
| Replies | 27x | Highest weight; signals conversation/quality; keeps users on platform longer |
| Retweets | 20x | Strong endorsement; puts reputation behind content; exposes content to new networks |
| Bookmarks | 12x | Save-for-later intent; actionable insights/data/frameworks worth revisiting |
| Quote tweets | 10x | Adds commentary/strong opinion; often sparks conversation and debate |
| Likes | 1x | Baseline, low-effort; "worth 27x less than replies algorithmically" |
| Clicks | 0.5x | Tweet-detail/link clicks; interest but lower commitment; contributes to dwell time |

> "One reply is worth 27 likes algorithmically."

> "Focus on creating tweets that generate replies, not just passive engagement. Ask questions, share controversial opinions backed by reasoning, or post incomplete thoughts that invite discussion."

**Covers:** Covers the Twitter Algorithm 2026 technical deep dive.
