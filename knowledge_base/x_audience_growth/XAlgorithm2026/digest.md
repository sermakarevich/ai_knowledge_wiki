> [[index|Wiki]] | [[summary|Summary]]
# The X Algorithm in 2026: What xAI Just Open-Sourced, and How to Actually Grow on X | Postory — Digest
## 1. [[wiki/01-see-how-your-account-scores-on-those-signals|See how your account scores on those signals]]
**In one sentence:** The May 15, 2026 xAI open-source release shows X ranking is one Grok-1 transformer predicting ~15 engagement actions per post — with follows strongest, author-engaged replies next, and likes lowest — plus explicit gates for video duration, "banger" quality, spam/safety, and small accounts.
## Key points
- One Grok-architecture transformer (Phoenix Ranker) predicts the probability of ~15 actions per candidate, combined as Final Score = Σ (weight_i × P(action_i)) + NEGATIVE_SCORES_OFFSET in `weighted_scorer.rs`.
- Follow-from-feed is the strongest single positive signal because it is the rarest action; likes are the lowest-tier positive, so likes without follows/replies/shares score near the floor.
- Replies the author engages with carry extra weight via Grok `reply_ranking.py` on a 0–3 scale, with a separate prompt for replies to large accounts; low-effort "this" or emoji-only replies score near zero.
- Video Quality View (VQV) only fires above `MIN_VIDEO_DURATION_MS`; sub-threshold video earns zero on that signal.
- Every post passes `banger_initial_screen.py` returning quality_score (0–1), slop_score, and is_image_editable_by_grok, with pass threshold score >= 0.4.
- Accounts under 1,000 followers face an extra spam screen in `task_spam_detection.py` (buckets lte_100, lte_500, lte_1000, gt_1000, logging "Reply Spam Found for lower than 1000 follower bucket") and cannot trigger the face-pile badge gated by `VIEWER_FOLLOWERS_THRESHOLD: i64 = 1000`.
- Every new post starts at MediumRisk until Grok safety-clears it per the PTOS_CUTOFF_TWEET_ID rule (brand_safety.rs L51–54), and exact weight values were not shipped (`crate::params` missing), so viral "reply = 150 likes" ratios are external reverse-engineered estimates, not OSS values.
## 2. [[wiki/02-what-should-you-stop-doing-immediately|What should you stop doing immediately?]]
**In one sentence:** Stop six residue 2023-era behaviors — burst-posting, reply-guy spam, engagement pods, self-reposts, chasing likes, and fearing links — because each maps to a specific filter or decay function the 2026 ranker actively penalizes or ignores.
## Key points
- Stop burst-posting in a single hour: diversity decay halves the second post and crushes the third in the same viewer session.
- Stop reply-guy spam from a small account: the `lte_1000` bucket runs an extra VLM screen and tracks a metric counter every time it flags one of your replies.
- Stop using engagement pods: the transformer reads post content, not just early engagement, so old "first 30 minutes" pod boosts don't translate.
- Stop reposting your own content within hours: the already-seen bloom filter delivers one impression per user, ever, making mass-RTs a no-op.
- Stop chasing likes: likes are the lowest-tier positive — track follows, replies, DM shares, and profile clicks instead.
- Stop assuming links tank reach: nothing in the open code penalizes a link and Click is positive, so if link posts underperform, it's the post, not the URL.
## The argument in five moves
1. xAI's May 15, 2026 open-source release replaces hand-tuned ranking with one Grok-1 transformer scoring ~15 predicted actions per post.
2. Follows-from-feed and author-engaged replies dominate the score while likes sit at the bottom, gated by video-duration, banger-quality, and safety screens.
3. Small accounts face extra spam screening and badge thresholds, so the reach gap below 1,000 followers is structural.
4. Six leftover 2023-era tactics — burst-posting, reply spam, pods, self-reposts, like-chasing, and link fear — each hits a specific filter or decay and now fails.
5. Growth therefore means fewer high-quality posts and replies that earn follows, author engagement, shares, and profile clicks instead of likes.
