[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# TL;DR — How the Twitter/X Algorithm Works in 2026 (Source Code)
**In one sentence:** X's 2026 Grok-powered three-stage ranking pipeline (1,500 candidates from 500M daily tweets → neural ranking → heuristics) rewards conversation depth above all — a reply engaged by the author (+75) is worth 150x a like (+0.5) — while text-only posts beat video by 30%, external links lose 30-50% reach, and Premium accounts get ~10x the reach of free accounts.
## Key points
- X runs a three-stage pipeline on its Product Mixer framework: Candidate Sourcing (1,500 candidates from ~500M daily tweets) → Neural Network Ranking → Heuristics & Filtering, making ~5 billion ranking decisions per day.
- Conversation depth dominates scoring: reply engaged by author +75 vs. like +0.5 (150x), with reply +13.5, profile click + engagement +12.0, conversation click + engagement +11.0, dwell 2+ min +10.0, bookmark +10.0, retweet +1.0.
- Sourcing is split 50% in-network (Real Graph model) and 50% out-of-network, where SimClusters (145,000 topic clusters) account for ~85% of out-of-network recommendations.
- Grok powers 2026 ranking: announced October 2025 ("read every post and watch every video (100M+ per day)"), released January 2026, with sentiment analysis rewarding constructive tone and promptable feeds; May 15, 2026 added a downloadable Phoenix model (256-dim embeddings, 4 heads, 2 layers, ~3GB).
- Premium vs. free is the largest pay-to-play gap of any platform: median <100 impressions free vs. 600+ (10x) Premium and ~15x Premium+, with documented 4x in-network and 2x out-of-network boosts, plus TweepCred +4 to +16 points.
- Text-only is rank 1 on X (30% more engagement than video, 37% more than images), the only major platform where text beats video; links get zero median engagement for free accounts since March 2025 and 30-50% reach reduction.
- TweepCred reputation (0-100, weighted PageRank) gates distribution: below 65 (0.65) only 3 tweets are considered; blocks, reports (-15 to -35), mutes, and unfollows penalize it.
---
## TL;DR
**Covers:** Covers TL;DR summary of the 2026 X algorithm: pipeline, weights, and reach gap.

- X uses a three-stage pipeline: Candidate Sourcing (1,500 candidates from 500M tweets) → Neural Network Ranking → Heuristics & Filtering
- Conversation depth is king: a reply that gets a reply from the author is weighted +75 (vs +0.5 for a like) — 150x more powerful
- Text-only posts outperform video by 30% on X, the only major platform where text beats video
- External links are heavily penalized: 30-50% reach reduction, with zero median engagement for free accounts since March 2025
- Premium accounts get ~10x more reach per post than free accounts
- Grok AI now powers ranking: reading every post and watching every video, with sentiment analysis that rewards constructive tone
- Post 2-3 times daily, prioritize Tuesday-Thursday mornings

## How X (Twitter)'s Algorithm Actually Works
Every time you open the For You timeline, X executes a three-stage process built on its custom Scala framework called Product Mixer.

### Stage 1: Candidate Sourcing
The system scans approximately 500 million daily tweets and narrows them to ~1,500 candidates per user, from two sources:

| Source | Share | Mechanism |
|---|---|---|
| In-network | 50% | Posts from followed accounts, ranked by Real Graph model predicting engagement likelihood from interaction history |
| Out-of-network | 50% | SimClusters (145,000 topic clusters) plus social graph signals; SimClusters account for ~85% of out-of-network recommendations |

### Stage 2: Neural Network Ranking
A transformer model (now Grok-powered, replacing the original 48-million-parameter neural network) predicts likelihood to: like, retweet, reply, click, engage with media, spend time reading, or react negatively.

> Each tweet receives a Final Score = probability of action × weighted importance factor.

### Stage 3: Heuristics & Filtering
Diversity mechanisms prevent single-account/topic domination; blocked/muted users removed, NSFW filtering, already-seen content deprioritized; final feed blends ranked tweets with ads, Spaces, trending topics, and who-to-follow suggestions.

### The Three Feed Tabs
| Tab | Behavior |
|---|---|
| For You | Algorithm-curated, in-network + out-of-network blend; the default experience |
| Following | Was chronological until November 2025, when X began using Grok to sort by predicted engagement; toggle to chronological still available |
| Explore | Trending content and breaking news, organized by categories |

## The Engagement Weights (From Open-Sourced Code)
Confirmed in both the 2023 release and the January 2026 xAI release:

| Signal | Weight | Real-world meaning |
|---|---|---|
| Reply engaged by author | +75 | You reply AND the author engages back; the single most powerful signal |
| Reply | +13.5 | You reply to the tweet |
| Profile click + engagement | +12.0 | You visit the author's profile and like/reply to something |
| Conversation click + engagement | +11.0 | You click into the thread and interact |
| Dwell time (2+ min) | +10.0 | You read/view for 2+ minutes |
| Bookmark | +10.0 | You save the tweet (5x multiplier, highest save signal) |
| Retweet | +1.0 | You share to your timeline |
| Like | +0.5 | The lowest-value positive signal |

> The simplified scoring formula (widely cited from the code): Likes × 1 + Retweets × 20 + Replies × 13.5 + Profile Clicks × 12 + Link Clicks × 11 + Bookmarks × 10.

> The key insight: conversation depth dominates everything. One genuine reply chain where the author engages back is worth more than hundreds of likes.

### Negative Signals
| Signal | Impact |
|---|---|
| Block | Strong penalty; accumulates and affects TweepCred reputation score |
| Report | Major penalty (-15 to -35 on reputation) |
| Mute | Significant negative signal |
| "Not interested" | Reduces distribution for that content type |
| Unfollow | Negative signal on relationship score |

### TweepCred: The Hidden Reputation Score
Every account carries a TweepCred score from 0-100, calculated using a weighted PageRank approach (account age, follower-to-following ratio, engagement quality, interaction patterns with high-quality users).

> Critical threshold: 65. Below 0.65, only 3 of your tweets are considered for distribution. Above it, all tweets are eligible. Premium subscribers get a +4 to +16 point boost.

## The Grok-Powered Ranking Shift
> In October 2025, Elon Musk announced that Grok would replace the legacy recommendation system entirely: "Grok will literally read every post and watch every video (100M+ per day) to match users with content they're most likely to find interesting."

January 2026 release (github.com/xai-org/x-algorithm):

- Architecture: Rust-based codebase with four components — Home Mixer (orchestration), Thunder (in-memory post storage), Phoenix (Grok-based ranking), Candidate Pipeline
- Sentiment analysis: positive/constructive messaging gets wider distribution; negative/combative tones get reduced visibility even if engagement is high
- Promptable feeds: e.g. "Show me more tech innovations, less politics"
- Transparency pledge: update the open-source repo every 4 weeks
- The repo gained 1,600 GitHub stars in 6 hours

### The May 2026 update: fully AI, and fully downloadable
On May 15, 2026, xAI shipped the largest update yet:

- Downloadable pre-trained "Phoenix" model (256-dimension embeddings, 4 attention heads, 2 transformer layers) as ~3GB archive via Git LFS, out-of-the-box inference
- Single `run_pipeline.py` running retrieval → ranking end to end
- Ads-blending module (`home-mixer/ads/`) exposing ad injection and positioning
- "Grox" content-understanding classifiers for spam, policy enforcement, and brand-safety signals

> What compounds is coherent, genuinely interesting content the model can "understand," and clean brand-safety signals, since the new Grox classifiers now filter low-quality and policy-risky posts earlier in the pipeline.

## Premium vs. Free: The Reach Gap
Buffer's analysis of 18.8 million posts:

| Metric | Free | Premium | Premium+ |
|---|---|---|---|
| Median reach per post | <100 impressions | 600+ impressions (10x) | ~15x free |
| Median engagement rate | 0% (at least half see zero) | Measurable | Highest |
| Reply visibility | Baseline | Small boost | Top of conversations |
| In-network algorithm boost | None | 4x | Highest |
| Out-of-network boost | None | 2x | Highest |
| Character limit | 280 | 4,000 | 25,000 |
| Video upload | 140s / 512MB | Extended | 4 hours / 16GB |
| Link post suppression | Severe | Reduced | Least suppressed |

Documented boosts: 4x in-network and 2x out-of-network for Premium; multiplicative on existing engagement potential, so low-quality Premium content still underperforms.

## Content Formats: What Performs Best
| Rank | Format | Performance vs. next |
|---|---|---|
| 1 | Text-only | 30% more engagement than video, 37% more than images |
| 2 | Video | 5.4% more than images, 18% more than links |
| 3 | Images | 12% more than links |
| 4 | Links | Zero median engagement for free accounts since March 2025 |
| 5 | Retweets | Lowest engagement of all formats |

> X is the only major platform where text outperforms video.

### Optimal Character Count
- Short tweets (71-100 characters): 17% higher engagement than longer tweets
- Near-max tweets (240-259 characters): most likes
- Threads (4-8 tweets): best for complex insights; 1-2 threads per week recommended

### Video Best Practices
- Keep under 2 minutes 20 seconds for algorithmic preference
- Native video only: shared YouTube links get the external link penalty
- 10+ seconds of watch time is a positive signal
- Always upload natively; never post external video links

### Bookmarks
Bookmarks carry a 5x multiplier, weighted at +10 vs. +0.5 for likes; reference material, data, and frameworks boost distribution.

### Communities
Topic-based groups (hybrid of Facebook Groups and Reddit subreddits); as of February 2026 community posts are visible to everyone and surface in For You by topic interest.

### Spaces
Live audio in For You from followed accounts or engaged topics; real-time content about Spaces gets strong algorithmic treatment.

### Promptable Feeds (New 2026)
Grok-powered natural-language customization of the For You feed.

### Long-Form Posts
Premium up to 25,000 characters; dwell 2+ minutes is +10, with no specific long-form bonus beyond dwell time.
