> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# See how your account scores on those signals
**In one sentence:** The May 15, 2026 xAI open-source release shows X ranking is one Grok-1 transformer predicting ~15 engagement actions per post — with follows strongest, author-engaged replies next, and likes lowest — plus explicit gates for video duration, "banger" quality, spam/safety, and small accounts.
## Key points
- One Grok-architecture transformer (Phoenix Ranker) predicts the probability of ~15 actions per candidate, combined as Final Score = Σ (weight_i × P(action_i)) + NEGATIVE_SCORES_OFFSET in `weighted_scorer.rs`.
- Follow-from-feed is the strongest single positive signal because it is the rarest action; likes are the lowest-tier positive, so likes without follows/replies/shares score near the floor.
- Replies the author engages with carry extra weight via Grok `reply_ranking.py` on a 0–3 scale, with a separate prompt for replies to large accounts; low-effort "this" or emoji-only replies score near zero.
- Video Quality View (VQV) only fires above `MIN_VIDEO_DURATION_MS`; sub-threshold video earns zero on that signal.
- Every post passes `banger_initial_screen.py` returning quality_score (0–1), slop_score, and is_image_editable_by_grok, with pass threshold score >= 0.4.
- Accounts under 1,000 followers face an extra spam screen in `task_spam_detection.py` (buckets lte_100, lte_500, lte_1000, gt_1000, logging "Reply Spam Found for lower than 1000 follower bucket") and cannot trigger the face-pile badge gated by `VIEWER_FOLLOWERS_THRESHOLD: i64 = 1000`.
- Every new post starts at MediumRisk until Grok safety-clears it per the PTOS_CUTOFF_TWEET_ID rule (brand_safety.rs L51–54), and exact weight values were not shipped (`crate::params` missing), so viral "reply = 150 likes" ratios are external reverse-engineered estimates, not OSS values.
---
## What did xAI actually ship on May 15, 2026?
**Covers:** X audit hook plus the 2026 Grok-1 ranker, scoring signals, and growth playbook.

xAI first open-sourced the Grok-powered X algorithm in January 2026, then promised updates every four weeks. On May 15, 2026 the largest update landed — 187 files and over 18,000 new lines — described as the full, runnable For You stack, versus the 2023 dump as "a partial photo of a dying system."

| Component | Path | Role |
|---|---|---|
| Thunder | `thunder/` | Serves recent posts from followed accounts via in-memory gRPC |
| Phoenix Retrieval | `phoenix/` | Two-tower model pulling out-of-network candidates by embedding similarity |
| Home Mixer | `home-mixer/` | Rust orchestrator that filters, hydrates context, and scores with Grok-architecture transformer predicting ~15 actions |
| Grox | `grox/` | Python service running Vision-Language Models over every post for spam, safety, "banger" quality, and reply ranking |

Verbatim README claim: "We have eliminated every single hand-engineered feature and most heuristics from the system."

Missing: exact weight values live in a `crate::params` module that wasn't shipped — signs and order are known, precise ratios are not.

## How does the For You feed score your post?
Formula in `weighted_scorer.rs`: Final Score = Σ (weight_i × P(action_i)) + NEGATIVE_SCORES_OFFSET. After weighting, the author diversity scorer attenuates repeat-author posts and the OON scorer down-weights out-of-network candidates. No separate tweepcred, no SimClusters bucket, no hand-tuned topic affinity.

| Signal | Sign | Notes |
|---|---|---|
| Follow author from feed | +++ | Strongest single positive — rarest action |
| Reply | ++ | Author-replied replies scored separately by Grok |
| Retweet / repost | ++ | — |
| Quote post | + | — |
| Profile click | + | Separate from link click |
| Share via DM | + | First-class signal |
| Share via copy link | + | Separate from DM share |
| Photo expand | + | — |
| Click (link) | + | No hard-coded link penalty in the OSS |
| Video Quality View (VQV) | + | Gated by MIN_VIDEO_DURATION_MS |
| Dwell binary + continuous | + | Stacked |
| Favorite / like | + | Lowest-tier positive |
| Not Interested | − | Predicted "Not Interested" actively subtracts |
| Block / mute / report | −− | Strongest negatives |

External reverse-engineered ratios (not from OSS, directional only): author-replied reply ~150× like, repost ~20×, generic reply ~13.5× like, bookmark ~10×.

## What does the algorithm actually reward?
- Follows from the feed dominate: `FOLLOW_AUTHOR_WEIGHT` is the rarest positive — one new follow off a post outranks dozens of likes.
- Replies the author engages with: Grok `reply_ranking.py` 0–3 scale, separate prompt for large accounts.
- Video above duration threshold: `VQV_WEIGHT` only above `MIN_VIDEO_DURATION_MS`.
- The "banger" screen: `banger_initial_screen.py`, pass is score >= 0.4; below that treated as screen-fodder.
- Profile clicks, DM shares, copy-link shares each have their own weight; bio curiosity clicks are a ranking input.
- Face-pile 1K floor: `following_replied_users_hydrator.rs` gates the "people you follow replied to this" badge with `VIEWER_FOLLOWERS_THRESHOLD: i64 = 1000`.

## What kills your reach in the new algorithm?
- Predicted negatives subtract: "Not Interested," block, mute, report probabilities × negative weights before sorting.
- VFFilter: `vf_filter.rs` drops any candidate with `SafetyResult(action: Drop)` with no notification.
- Brand-safety MediumRisk labels (`brand_safety.rs`): NSFW_HIGH_PRECISION, NSFW_TEXT, NSFA_KEYWORDS_HIGH_PRECISION, NSFA_COMMUNITY_NOTE, GROK_NSFA, GORE_AND_VIOLENCE_HIGH_PRECISION, DO_NOT_AMPLIFY — keeps in-network reach, loses out-of-network distribution.
- Cold-start suppression: new posts default to MediumRisk until Grok safety-clears them (PTOS_CUTOFF_TWEET_ID rule, L51–54 of `brand_safety.rs`) — a "prove you're safe" tax in the first few minutes.
- Author diversity decay (`author_diversity_scorer.rs`): multiplier = (1-floor) * decay^position + floor (L36-38) — second post in a session attenuated, third crushed.
- Out-of-network handicap: OON candidates multiplied by OON_WEIGHT_FACTOR < 1.

## Why does the algorithm treat small accounts differently?
In `task_spam_detection.py`, reply-tree users are bucketed lte_100, lte_500, lte_1000, gt_1000; the spam VLM runs separately on the lte_1000 bucket with log "Reply Spam Found for lower than 1000 follower bucket" plus a dedicated metric counter. Combined with the 1K face-pile threshold, the sub-1K vs. post-1K reach gap is large. Fix per chunk: fewer high-effort, additive replies that earn author engagement beat mass drive-by replies under Grok's 0–3 scale.

## What's new in 2026 vs. the 2023 algorithm?
Single Grok-1 transformer replaces hand-engineered features — no tweepcred scalar, no SimClusters, no explicit topic affinity. All media (video, audio, image) gets multimodal embeddings (v5). Grox is new for VLM spam/safety/banger/reply ranking. Community Notes is now a ranking signal (NSFA_COMMUNITY_NOTE in MediumRisk). New "Safe Gap" ads blender, new-user cold-start cluster, and `is_image_editable_by_grok` flag. No hard-coded link penalty in the open code — "links kill reach" advice is unverified by this release.

## Your 2026 growth playbook for X
- Post 3–5 standalone posts per day, no more; spread across sessions to avoid author-diversity decay.
- Reply substantively to 5–10 larger accounts in your niche; aim for author like/reply-back under the 0–3 ranker.
- Ship one video per week longer than MIN_VIDEO_DURATION_MS (treat ~60 seconds as conservative guess until xAI ships the constant).
- Treat bio as ranking input for profile-click signal; promise something specific.
- Optimize for follow-from-feed: pin strongest post, make next step clear.
- Track DM shares and copy-link shares as KPIs, not likes.
- Engage with replies on your own posts in the first hour; author-replied replies get separate Grok scoring.
