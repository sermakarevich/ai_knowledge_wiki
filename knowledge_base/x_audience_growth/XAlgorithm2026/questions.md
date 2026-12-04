---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: The X Algorithm in 2026: What xAI Just Open-Sourced, and How to Actually Grow on X | Postory

### Q1. What did xAI ship on May 15, 2026, and how does the Phoenix Ranker score a post?
> [!tip]- Answer
> After a January 2026 Grok release with promised four-week updates, xAI shipped 187 files and 18,000+ lines described as the full runnable For You stack with Thunder, Phoenix Retrieval, Home Mixer, and the Grox VLM service. Home Mixer scores each candidate with one Grok-architecture transformer predicting about 15 actions, combined as Final Score = Σ (weight_i × P(action_i)) + NEGATIVE_SCORES_OFFSET in `weighted_scorer.rs`. Exact weight values were not shipped since `crate::params` is missing, so only signs and ordering are known from the code. See [[wiki/01-see-how-your-account-scores-on-those-signals|See how your account scores on those signals]].

### Q2. Which engagement signals carry the most and least weight in the 2026 ranker?
> [!tip]- Answer
> Follow-from-feed is the strongest single positive because it is the rarest action, followed by replies, reposts, quotes, profile clicks, DM and copy-link shares, photo expands, link clicks, dwell, and video quality views. Likes are the lowest-tier positive, so a post with only likes and no follows, replies, or shares scores near the floor. Viral ratios like an author-replied reply equaling 150 likes are external reverse-engineered estimates, not open-source values. See [[wiki/01-see-how-your-account-scores-on-those-signals|See how your account scores on those signals]].

### Q3. How does Grok rank replies, and what separates high-scoring replies from low-effort ones?
> [!tip]- Answer
> Grok `reply_ranking.py` scores every reply on a 0–3 scale with a separate prompt for replies to large accounts, and replies the author likes or answers back earn extra weight beyond a generic reply. Substantive, additive replies that draw author engagement score high, while low-effort "this" or emoji-only replies score near zero. The growth fix is therefore 5–10 substantive replies to larger accounts in your niche plus engaging your own repliers in the first hour. See [[wiki/01-see-how-your-account-scores-on-those-signals|See how your account scores on those signals]].

### Q4. What quality and safety gates filter a post before it can reach out-of-network distribution?
> [!tip]- Answer
> Video Quality View only fires above `MIN_VIDEO_DURATION_MS`, so shorter video earns zero on that signal, and every post passes `banger_initial_screen.py` returning quality_score, slop_score, and is_image_editable_by_grok with a pass at score >= 0.4. Every new post starts at MediumRisk until Grok safety-clears it under the PTOS_CUTOFF_TWEET_ID rule, and predicted Not Interested, block, mute, and report probabilities subtract via negative weights while `vf_filter.rs` drops SafetyResult Drop candidates silently. See [[wiki/01-see-how-your-account-scores-on-those-signals|See how your account scores on those signals]].

### Q5. Why do small accounts face a structural reach gap below 1,000 followers?
> [!tip]- Answer
> In `task_spam_detection.py` reply-tree users are bucketed lte_100, lte_500, lte_1000, and gt_1000, with the spam VLM run separately on the sub-1,000 bucket logging "Reply Spam Found for lower than 1000 follower bucket" plus a dedicated metric counter. Small accounts also cannot trigger the face-pile "people you follow replied" badge gated by `VIEWER_FOLLOWERS_THRESHOLD: i64 = 1000`. Fewer high-effort replies that earn author engagement therefore beat mass drive-by replies under the 0–3 ranker. See [[wiki/01-see-how-your-account-scores-on-those-signals|See how your account scores on those signals]].

### Q6. What three 2023-era tactics fail under diversity decay, the bloom filter, and the content-reading transformer?
> [!tip]- Answer
> Burst-posting in one hour fails because the author-diversity scorer attenuates the second post in a viewer session and crushes the third via multiplier (1-floor) * decay^position + floor. Reposting your own content within hours fails because the already-seen bloom filter delivers one impression per user ever, making mass retweets a no-op. Engagement pods fail because the transformer scores post content itself rather than early engagement, so old first-30-minutes boosts do not translate. See [[wiki/02-what-should-you-stop-doing-immediately|What should you stop doing immediately?]].

### Q7. A 200-follower account can burst-post five times an hour with links removed, join a pod, and mass-reply "fire" everywhere — which path should it take instead and why?
> [!tip]- Answer
> It should stop all three and switch to one high-quality post spread across sessions, keep links when the post earns clicks since no open code penalizes URLs, and replace pod boosts and "fire" replies with a few substantive niche replies that earn author engagement. That reallocation fits the actual gates: diversity decay, the bloom filter, the lte_1000 spam screen, and likes sitting at the bottom while follows, author-engaged replies, shares, and profile clicks dominate. Chasing pod likes optimizes the weakest signal while triggering the filters that suppress small accounts. See [[wiki/02-what-should-you-stop-doing-immediately|What should you stop doing immediately?]].
