# X Algorithm 2026: Every Question Answered From the Source Code | Tereza Tizkova | Tereza Tizkova

**Article:** [X Algorithm 2026: Every Question Answered From the Source Code](https://www.terezatizkova.com/writing/x-algorithm) — terezatizkova.com, 2026

## Human Readable TL;DR

Think of the X For You feed like a talent contest where the judges do not count how many fans you already have or how many polite claps (likes) you got, but predict who will jump out of their seat, shout back, and pull friends into the conversation. A single real back-and-forth conversation with a replier is like a standing ovation worth 150 polite claps, while getting reported or blocked is like being booed off the stage entirely. Speed matters like a snowball rolling downhill, because lots of replies in the first 30 minutes rolls you into more feeds, while posting four big announcements at once is like entering four songs in the same contest where each later song is played at half volume.

## TL;DR

Reach on X is determined by a per-user, per-tweet predicted-engagement score computed as score = sum(weight_i × probability_i) from a parallel MaskNet heavy ranker, not by follower, like, or impression counts, which do not appear in the ranking formula. High-weight conversation signals dominate, with author-replied replies at +75, plain replies and quote tweets at ~13.5, profile-click engagement at +12, dwell and bookmarks at +10, plain retweets at +1, and likes at only +0.5, while mute, block, and show-less at −74 and reports at −369 are severely punitive. Distribution is amplified by 30-minute real-time engagement velocity with time-decayed Earlybird counts and per-user temporal patterns, and throttled by author-diversity decay that halves successive same-author posts in one batch, while threads are treated as a single content unit exempt from that self-competition but vulnerable to whole-thread de-ranking on weak later engagement.

---

## Problem & Motivation

Creators constantly ask the same anxious questions about what actually drives reach on X: do followers, likes, or impressions matter, does posting time or frequency dilute distribution, should reactions be chased in the first seconds, and do threads count as multiple posts. The motivation of the article is to replace folklore and guru advice with answers grounded directly in the published X / xAI ranking source code from the 2023 and 2026 releases, walking through the heavy-ranker formula, its config weights, its real-time features, and its feed-assembly penalties. By showing the exact variables, weights, and decay parameters, it aims to give posters a mechanistic mental model they can act on rather than superstitions about the algorithm.

## Main Original Ideas

1. **Predicted-probability weighted score, not vanity counts:** reach comes from a personalized sum of weight times predicted probability for each engagement type from a MaskNet model, so follower count, impression count, and raw like totals do not directly enter ranking and only predicted future engagement for that viewer matters.

2. **Conversation-weight hierarchy with worked proof:** the fixed config weights make an author-replied reply worth 150 likes, plain replies and quote tweets worth about 27 likes each, and bookmarks, long dwell, and profile-click engagement worth 20-plus likes, which is demonstrated with a worked example where a 1% chance of an author-engaged reply contributes more than a 40% chance of a like.

3. **Thirty-minute velocity feedback loop with time decay:** real-time aggregate counts over 30-minute windows feed the ranker directly while Earlybird decayed favorite and retweet counts plus time-since-creation erode older posts, creating a compounding loop where fast early replies earn more distribution that earns more replies, and posting to a sleeping audience wastes the window.

4. **Author-diversity decay as quantified self-competition:** multiple posts from the same author in one candidate batch are multiplied by a 0.5 decay factor down to a 0.25 floor, so the second post keeps half strength and the third quarter strength, which formalizes why a few mixed posts per day are fine but stacked big announcements cannibalize each other.

5. **Threads as one exempt content unit with front-load caveat:** thread tweets can be posted back-to-back without triggering diversity decay against each other because they rank as one unit, yet weak engagement on later tweets can drag down the whole thread, so value must be front-loaded in the first two to three self-contained tweets.

## Key Findings

The central quantitative finding is the stark hierarchy of engagement weights read from scored_tweets_model_weight variables via ScoredTweetsParam.scala, where reply-engaged-by-author at +75 and replies and quote tweets at ~13.5 structurally dwarf bookmarks and two-minute dwell at +10, profile-click engagement at +12, plain retweets at +1.0, and likes at +0.5, while mute, block, and show-less at −74 and reports at −369 can erase large positive scores. A quote tweet therefore carries roughly thirteen times the ranking impact of a plain retweet at equal probability because it creates a new engagement surface for replies and bookmarks rather than passive redistribution. Velocity and recency operate alongside weights through 30-minute real-time aggregates, seven-day Earlybird decayed counts with roughly day-scale meaningful push, and per-user day and hour patterns, with no explicit morning boost or evening penalty variable, so timing matters only through audience wakefulness and its effect on early counts. Frequency is governed by author-diversity parameters of 0.5 decay and 0.25 floor rather than any published minimum gap, meaning posts minutes apart almost certainly share a batch and penalize each other while posts hours apart increasingly do not, though exact refresh cadence and candidate window sizing remain unpublished.

## Suggestions & Future Directions

The practical prescription emerging from the code is to post only when able to actively reply for thirty to sixty minutes afterward in order to capture both the velocity window and the high-value author-reply signal, to schedule posts for when likely repliers are scrolling rather than by clock superstition, and to prefer quote tweets over plain reposts when amplifying. Authors should hold to roughly three to four posts per day as a mix of one substantial piece plus replies and takes rather than stacking multiple announcements, space competing posts by hours where possible, and design threads so the opening tweets stand alone and invite replies instead of burying payoff deep in the thread. Open directions flagged as not in the code include pinning down feed reassembly cadence and candidate batch size, measuring the exact Earlybird half-life and push lifetime, and testing per-audience temporal patterns empirically since the algorithm tracks them but publishes no universal best time.

## Authors & Institutions

The article is written by Tereza Tizkova and published on her personal site as an independent explainer of the open-sourced X ranking code, with the underlying ranking system attributed to X and xAI whose 2023 and 2026 code releases provide the formulas, weights, and parameters analyzed.
