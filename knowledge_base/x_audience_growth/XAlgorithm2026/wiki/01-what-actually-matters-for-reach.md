[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# What actually matters for reach? Likes? Followers? Impressions?
**In one sentence:** Reach is not driven by follower, like, or impression counts — which do not appear in the ranking formula — but by a personalized score = sum(weight_i × predicted probability_i) where high-weight predicted engagements (author-replied replies, replies, quote tweets, bookmarks, dwell, profile-click engagement) outweigh likes, amplified by 30-minute velocity and reduced by time decay and author-diversity decay.
## Key points
- Follower count, impression count, and like count do not appear in the ranking formula; the heavy ranker scores each user-tweet pair from predicted engagement probabilities.
- The model is a parallel MaskNet neural network that outputs per user-tweet personalized probabilities between 0 and 1 for each engagement type (e.g. reply, bookmark, like, report).
- Each probability is multiplied by a fixed config weight and summed as `score = sum_i { weight_i * probability_i }`; weights come from `scored_tweets_model_weight_*` variables read from `ScoredTweetsParam.scala` line 84, confirmed in both the 2023 and 2026 xAI releases.
- A reply that gets author reply-back (weight +75, 150x a like) and plain replies / quote tweets (weight ~13.5, ~27x a like) structurally outweigh likes (weight +0.5 baseline), bookmarks / 2-min dwell (weight +10 / ~20x), profile click + engagement (+12 / 24x), and plain retweets (+1 / 2x), while mute/block/show-less (−74) and report (−369) are catastrophic.
- Worked example in the source: (13.5 × 0.05) + (75 × 0.01) + (0.5 × 0.40) + (10 × 0.02) = 1.825, where the 1% author-replied-reply probability (0.75) contributes more than the 40% like probability (0.20).
- Quote tweets (~13.5 weight, reply-class) contribute ~13x more than plain retweets (1.0 weight) at equal predicted probability (e.g. 13.5 × 0.1 = 1.35 vs 1.0 × 0.1 = 0.1).
- Real-time aggregate features over 30-minute windows (e.g. `user_author ... timelines.engagement.is_replied 30.minutes.count`) plus time-decayed counts (`timelines.earlybird.decayed_favorite_count`, `decayed_retweet_count`, `time_features.time_since_tweet_creation`, ~7-day Earlybird realtime cluster, ~24-hour meaningful push) create a velocity feedback loop with per-user day/hour patterns (`user_request_context_aggregate`); author-diversity decay (`decay_factor = 0.5`, `floor = 0.25`) halves successive same-author posts in one candidate batch (100 → 50 → 25, floor 0.25).
---
## How the score is computed
The heavy ranker takes features about a tweet and about the viewing user, then outputs predicted probabilities that THIS specific user will engage with THIS specific tweet in each way — e.g. "12% chance this user will reply, 3% chance they'll bookmark, 45% chance they'll like, 0.1% chance they'll report it." A Rust tweet might score 30% reply probability for a developer follower but 0.1% for a sports-only user.

> "Each predicted probability is then multiplied by a fixed weight (set in the config, not learned) and summed into a final score."

Formula from the README:

`score = sum_i { weight_i * probability_i }`

## Engagement weights (vs. a Like)
| Signal | Weight | vs. a Like |
|---|---|---|
| Reply that gets author reply back | +75 | 150x |
| Reply | +13.5 | 27x |
| Quote tweet (RT with comment) | ~13.5 | ~27x |
| Profile click + engagement | +12 | 24x |
| Dwell time (click in, stay 2+ min) | +10 | 20x |
| Bookmark | +10 | 20x |
| Retweet (plain, no comment) | +1 | 2x |
| Like | +0.5 | baseline |
| Mute / Block / "Show less" | −74 | catastrophic |
| Report | −369 | nuclear |

Source variables: `scored_tweets_model_weight_*` in the heavy ranker README, read by the serving stack from `ScoredTweetsParam.scala` line 84.

## Worked example: small high-weight beats large low-weight
> "(13.5 × 0.05) + (75 × 0.01) + (0.5 × 0.40) + (10 × 0.02) = 0.675 + 0.75 + 0.20 + 0.20 = 1.825. Notice that the 1% reply_engaged_by_author probability contributes more to the final score than the 40% like probability, because 75 × 0.01 = 0.75 while 0.5 × 0.40 = 0.20."

Assumed predictions: 5% reply (0.05), 1% author-engaged reply (0.01), 40% like (0.40), 2% bookmark/dwell (0.02).

## Does it matter if I quote tweet or just repost?
Plain retweet uses `scored_tweets_model_weight_retweet` at weight 1.0; quote tweet is treated like a reply at reply-class weights ~13.5. At 10% predicted probability: retweet contributes 1.0 × 0.1 = 0.1, quote tweet contributes 13.5 × 0.1 = 1.35 — same probability, 13x more ranking impact. Reason given: plain retweet is passive redistribution, while a quote tweet creates a new engagement surface for replies, bookmarks, and click-throughs.

## How fast do I need to react to comments?
The heavy ranker uses real-time aggregate features over 30-minute windows (e.g. `user_author ... timelines.engagement.is_replied 30.minutes.count`) counting replies, favorites, retweets and other engagements in the last 30 minutes as model inputs; 15 replies in 30 minutes scores fundamentally higher than 2 replies, gets into more For You feeds, and compounds on the next pass. Separately, `scored_tweets_model_weight_reply_engaged_by_author` at +75 fires when someone replies and the author replies back — 150x a like (0.5). Prescription in source:

> "Post only when you can actively reply for at least 30–60 minutes afterward. Walking away for 2 hours means you miss both the 30-minute velocity window and the 75-weight reply_engaged_by_author signal."

## Does it matter if I post in the morning vs evening?
Inputs include time-decayed counts (`timelines.earlybird.decayed_favorite_count`, `timelines.earlybird.decayed_retweet_count`) and `time_features.time_since_tweet_creation`; Earlybird indexes the realtime cluster of ~last 7 days with decay, losing meaningful push within ~roughly 24 hours (exact half-life not published). There is no "morning boost" or "evening penalty" variable; what matters is velocity interaction — posting when the audience is asleep keeps 30-minute counts low and age penalty accrues by wake-up. The algorithm also tracks per-user temporal patterns via `user_request_context_aggregate` by day-of-week and hour-of-day. Framing in source: the question is not "morning or evening" but "when are the people who would reply to my posts actively scrolling."

## Do the first few seconds after posting matter?
Same mechanism as comment velocity: `FEATURES.md` 30-minute real-time aggregates feed the heavy ranker directly, creating a feedback loop (fast counts → higher score → more distribution → more engagement) or decay via `timelines.earlybird.decayed_favorite_count` when counts are low. Posting at 2am lets the 30-minute window pass with low counts and time decay erodes score before the audience wakes.

## Am I posting too much? Does posting more dilute my reach?
Yes — provable from `ScoredTweetsParam.scala` diversity parameters:

- `scored_tweets_author_diversity_decay_factor = 0.5`
- `scored_tweets_author_diversity_floor = 0.25`

When assembling a feed with multiple posts from the same author, each subsequent post's engagement-earned score is multiplied: 1st keeps 100, 2nd 100 → 50, 3rd 100 → 25, floor 0.25 thereafter — so a 4th post needs 4x the engagement to rank equally. Guidance in source: 3–4 posts/day is fine as a mix (1 substantial + 2–3 replies/takes/engagement posts); 3–4 big announcements same day is self-cannibalizing; beyond 4 posts in the same refresh you operate at quarter strength. Not in the code: how often feeds reassemble / candidate-window size / trigger frequency — decay exists with exact values but refresh cadence is unpublished.

## How much time should I leave between posts?
No published "minimum gap" variable — decay triggers on multiple same-author posts in the same candidate batch during feed assembly, not a time threshold. Architecture context: Earlybird realtime cluster ~last 7 days, ~1,500 candidates per refresh; posts ~15–20 minutes apart almost certainly share a batch (second gets 0.5×), posts 4+ hours apart increasingly unlikely to compete. Exact refresh cadence is unpublished — inference from design, not a named variable.

**Covers:** Covers what drives reach per the ranking formula (predicted-engagement weights, not follower/like counts).
