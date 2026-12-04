---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: X Algorithm 2026: Every Question Answered From the Source Code | Tereza Tizkova | Tereza Tizkova

### Q1. What actually drives reach on X — follower counts, like counts, or impression counts?
> [!tip]- Answer
> None of those counts appear in the ranking formula, so they do not directly drive reach. The heavy ranker is a parallel MaskNet network that outputs a personalized probability between 0 and 1 that a specific user will take each engagement action on a specific tweet. Those probabilities are multiplied by fixed config weights and summed, so high-weight predicted conversation signals dominate the final score. See [[wiki/01-what-actually-matters-for-reach|What actually matters for reach? Likes? Followers? Impressions?]].

### Q2. How is the personalized ranking score computed from predicted probabilities and weights?
> [!tip]- Answer
> The heavy ranker predicts per user-tweet probabilities for each engagement type such as reply, bookmark, like, and report. Each probability is multiplied by a fixed config weight from the `scored_tweets_model_weight_*` variables and summed as score equals the sum of weight times probability. A small probability on a heavy signal can therefore outscore a large probability on a light signal. See [[wiki/01-what-actually-matters-for-reach|What actually matters for reach? Likes? Followers? Impressions?]].

### Q3. Why does a reply that gets an author reply-back outweigh likes and plain reposts so heavily?
> [!tip]- Answer
> An author-replied reply carries weight 75, which is 150 times the like baseline of 0.5, while plain replies and quote tweets sit near 13.5 and plain retweets at only 1. The worked example shows a 1 percent author-replied-reply chance contributing 0.75 to the score while a 40 percent like chance contributes only 0.20. Quote tweets therefore beat plain reposts about thirteenfold at equal probability because they create a new surface for replies and bookmarks. See [[wiki/01-what-actually-matters-for-reach|What actually matters for reach? Likes? Followers? Impressions?]].

### Q4. How do 30-minute velocity, time decay, and posting timing affect distribution?
> [!tip]- Answer
> The ranker ingests real-time aggregate engagement counts over 30-minute windows, so fast early replies compound into more For You distribution on the next pass. Time-decayed counts and time-since-creation erode the score as the tweet ages, with meaningful push fading within roughly a day. There is no morning boost variable, so what matters is posting when likely repliers are scrolling plus staying online to reply. See [[wiki/01-what-actually-matters-for-reach|What actually matters for reach? Likes? Followers? Impressions?]].

### Q5. How does posting too much dilute reach through author-diversity decay, and what spacing avoids it?
> [!tip]- Answer
> When several posts from one author land in the same candidate batch, each successive post is multiplied by a decay factor of 0.5 with a floor of 0.25, so scores fall from 100 to 50 to 25. A fourth post in the same refresh therefore needs about four times the engagement to rank equally. The fix is a mixed slate of around three to four posts per day rather than same-day announcement bursts, with wider gaps making batch collisions less likely. See [[wiki/01-what-actually-matters-for-reach|What actually matters for reach? Likes? Followers? Impressions?]].

### Q6. Do threads count as multiple posts that dilute reach through diversity decay?
> [!tip]- Answer
> Threads count as one content unit, so their tweets can be posted back-to-back without spacing and without triggering diversity decay against each other. The catch is that weak engagement on later tweets can de-rank the whole thread. Value should therefore be front-loaded so the first two or three tweets stand alone and earn replies. See [[wiki/02-do-threads-count-as-multiple-posts|Do threads count as multiple posts? Do they dilute?]].

### Q7. Should a time-constrained creator prioritize replying back to commenters for 30 to 60 minutes over publishing another announcement the same day?
> [!tip]- Answer
> Yes, replying back first is the better tradeoff because the author-replied-reply signal is the single heaviest positive weight while another same-day announcement self-cannibalizes through diversity decay. An extra post in the same batch keeps only half or quarter strength, whereas fast replies feed both the 30-minute velocity window and the top-weighted signal. Publish the next announcement on a separate day once the reply window is covered. See [[wiki/01-what-actually-matters-for-reach|What actually matters for reach? Likes? Followers? Impressions?]].
