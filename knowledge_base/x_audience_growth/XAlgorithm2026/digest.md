> [[index|Wiki]] | [[summary|Summary]]
# X Algorithm 2026: Every Question Answered From the Source Code | Tereza Tizkova | Tereza Tizkova — Digest

## 1. [[wiki/01-what-actually-matters-for-reach|What actually matters for reach? Likes? Followers? Impressions?]]
**In one sentence:** Reach is not driven by follower, like, or impression counts — which do not appear in the ranking formula — but by a personalized score = sum(weight_i × predicted probability_i) where high-weight predicted engagements (author-replied replies, replies, quote tweets, bookmarks, dwell, profile-click engagement) outweigh likes, amplified by 30-minute velocity and reduced by time decay and author-diversity decay.
## Key points
- Follower count, impression count, and like count do not appear in the ranking formula; the heavy ranker scores each user-tweet pair from predicted engagement probabilities.
- The model is a parallel MaskNet neural network that outputs per user-tweet personalized probabilities between 0 and 1 for each engagement type (e.g. reply, bookmark, like, report).
- Each probability is multiplied by a fixed config weight and summed as `score = sum_i { weight_i * probability_i }`; weights come from `scored_tweets_model_weight_*` variables read from `ScoredTweetsParam.scala` line 84, confirmed in both the 2023 and 2026 xAI releases.
- A reply that gets author reply-back (weight +75, 150x a like) and plain replies / quote tweets (weight ~13.5, ~27x a like) structurally outweigh likes (weight +0.5 baseline), bookmarks / 2-min dwell (weight +10 / ~20x), profile click + engagement (+12 / 24x), and plain retweets (+1 / 2x), while mute/block/show-less (−74) and report (−369) are catastrophic.
- Worked example in the source: (13.5 × 0.05) + (75 × 0.01) + (0.5 × 0.40) + (10 × 0.02) = 1.825, where the 1% author-replied-reply probability (0.75) contributes more than the 40% like probability (0.20).
- Quote tweets (~13.5 weight, reply-class) contribute ~13x more than plain retweets (1.0 weight) at equal predicted probability (e.g. 13.5 × 0.1 = 1.35 vs 1.0 × 0.1 = 0.1).
- Real-time aggregate features over 30-minute windows (e.g. `user_author ... timelines.engagement.is_replied 30.minutes.count`) plus time-decayed counts (`timelines.earlybird.decayed_favorite_count`, `decayed_retweet_count`, `time_features.time_since_tweet_creation`, ~7-day Earlybird realtime cluster, ~24-hour meaningful push) create a velocity feedback loop with per-user day/hour patterns (`user_request_context_aggregate`); author-diversity decay (`decay_factor = 0.5`, `floor = 0.25`) halves successive same-author posts in one candidate batch (100 → 50 → 25, floor 0.25).

## 2. [[wiki/02-do-threads-count-as-multiple-posts|Do threads count as multiple posts? Do they dilute?]]
**In one sentence:** Threads count as one content unit so they can be posted back-to-back without triggering diversity decay against each other, but weak engagement on later tweets can de-rank the whole thread, so front-load value in the first 2–3 tweets.
## Key points
- Threads count as one content unit in the ranking system, not as multiple separate posts.
- Thread tweets can be posted immediately back-to-back without spacing.
- Thread tweets won't trigger the diversity decay against each other.
- If later tweets in a thread get significantly less engagement than the first, the algorithm can de-rank the thread as a whole.
- Value should be front-loaded rather than burying the best stuff in tweet 7.
- The first 2–3 tweets should be self-contained and strong enough to generate replies on their own.

## The argument in five moves
1. Reach is a per-user predicted-engagement score, not a reward for follower, like, or impression counts.
2. That score weights conversation-creating predictions — author-replied replies, replies, quote tweets — orders of magnitude above likes and plain retweets, with heavy penalties for mute, block, and report signals.
3. The score compounds through 30-minute velocity and decays with tweet age, so posting when repliers are active and replying back fast matters more than time-of-day rules.
4. Posting volume self-cannibalizes through author-diversity decay, which halves successive same-author posts in one batch, so spacing and a mixed daily slate beat same-day announcement bursts.
5. Threads escape that volume penalty by ranking as one content unit, but only if the first 2–3 tweets carry self-contained value that sustains engagement across the whole thread.
