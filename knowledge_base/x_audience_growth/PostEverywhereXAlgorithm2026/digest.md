> [[index|Wiki]] | [[summary|Summary]]
# How the Twitter/X Algorithm Works in 2026 (Source Code) — Digest

## 1. [[wiki/01-tl-dr|TL;DR — How the Twitter/X Algorithm Works in 2026 (Source Code)]]
**In one sentence:** X's 2026 Grok-powered three-stage ranking pipeline (1,500 candidates from 500M daily tweets → neural ranking → heuristics) rewards conversation depth above all — a reply engaged by the author (+75) is worth 150x a like (+0.5) — while text-only posts beat video by 30%, external links lose 30-50% reach, and Premium accounts get ~10x the reach of free accounts.
## Key points
- X runs a three-stage pipeline on its Product Mixer framework: Candidate Sourcing (1,500 candidates from ~500M daily tweets) → Neural Network Ranking → Heuristics & Filtering, making ~5 billion ranking decisions per day.
- Conversation depth dominates scoring: reply engaged by author +75 vs. like +0.5 (150x), with reply +13.5, profile click + engagement +12.0, conversation click + engagement +11.0, dwell 2+ min +10.0, bookmark +10.0, retweet +1.0.
- Sourcing is split 50% in-network (Real Graph model) and 50% out-of-network, where SimClusters (145,000 topic clusters) account for ~85% of out-of-network recommendations.
- Grok powers 2026 ranking: announced October 2025 ("read every post and watch every video (100M+ per day)"), released January 2026, with sentiment analysis rewarding constructive tone and promptable feeds; May 15, 2026 added a downloadable Phoenix model (256-dim embeddings, 4 heads, 2 layers, ~3GB).
- Premium vs. free is the largest pay-to-play gap of any platform: median <100 impressions free vs. 600+ (10x) Premium and ~15x Premium+, with documented 4x in-network and 2x out-of-network boosts, plus TweepCred +4 to +16 points.
- Text-only is rank 1 on X (30% more engagement than video, 37% more than images), the only major platform where text beats video; links get zero median engagement for free accounts since March 2025 and 30-50% reach reduction.
- TweepCred reputation (0-100, weighted PageRank) gates distribution: below 65 (0.65) only 3 tweets are considered; blocks, reports (-15 to -35), mutes, and unfollows penalize it.

## 2. [[wiki/02-posting-strategy|Posting Strategy]]
**In one sentence:** Post 2–3 text-first posts daily spaced 30–60 minutes apart on Tue–Thu 9 AM–3 PM, spark reply depth with author replies in the first hour plus bookmark-worthy content, and avoid external links, multiple hashtags, and combative tone because the 2026 X algorithm rewards conversations (+75 author reply, 150x a like) and penalizes links 30–50% and multiple hashtags 40%.
## Key points
- Post 2–3 times daily including replies and threads, wait 30–60 min between tweets, with best days Tuesday–Thursday and best times 9 AM–3 PM weekdays (Monday 8 AM is a strong single slot).
- Follow format priority Text > Video > Images > Links, since text-only posts see 30% more engagement than video on X.
- Use 71–100 characters for quick engagement and 240–259 characters for maximum likes; run threads of 4–8 tweets with visuals, 1–2 per week.
- Reply to every genuine reply within the first hour because the author engaging with replies is worth +75, the single most powerful signal and 150x more valuable than a like.
- Create bookmark-worthy reference material, data, frameworks, and checklists because bookmarks are 10x more valuable than likes; spark conversations not broadcasts since the algorithm rewards reply depth, not broadcast reach.
- Avoid external links in the main tweet (30–50% reach reduction; post the link in a reply instead) and use maximum 1–2 niche hashtags (multiple hashtags penalized by 40%, though 1–2 relevant ones can increase engagement by 21%).
- Maintain a positive/constructive tone because Grok's sentiment analysis reduces distribution for combative content even if engagement is high.

## 3. [[wiki/03-how-the-pinterest-algorithm-works-in-2026-smart|How the Pinterest Algorithm Works in 2026 (Smart Feed, Fresh Pins & Search Intent)]]
**In one sentence:** The provided chunk contains no substantive claims about the Pinterest algorithm beyond a framing sentence, so no Smart Feed ranking detail can be extracted from it.

## The argument in five moves
1. X ranks the For You feed through a three-stage pipeline that narrows ~500M daily tweets to 1,500 candidates split 50/50 in-network and out-of-network via Real Graph and SimClusters, then neural ranking and heuristics.
2. Ranking scores conversation depth far above passive signals, with an author-engaged reply at +75 worth 150x a like and high weights for replies, profile and conversation clicks, long dwell, and bookmarks.
3. Distribution is gated by reputation and tier: TweepCred below 65 sharply limits eligibility while blocks, reports, mutes, and unfollows penalize it, and Premium buys ~10x reach with documented in-network and out-of-network boosts plus TweepCred points.
4. Grok now powers understanding and sorting, rewarding constructive tone and promptable interests while favoring coherent text-first content, with text beating video by 30% and external links losing 30–50% reach.
5. The operational playbook is therefore 2–3 text-first posts daily on Tue–Thu mornings with short or near-max lengths and occasional threads, replies in the first hour, bookmark-worthy substance, links in replies, max 1–2 hashtags, and constructive tone.
6. A Pinterest cross-reference chunk contributes no usable Smart Feed claims, so the digest's arc rests entirely on the X pipeline and posting-strategy pages.
