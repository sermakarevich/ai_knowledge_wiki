> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# The X Algorithm in 2026: What Actually Makes Posts Go Viral (Real Data)
**In one sentence:** In January 2026 X replaced legacy engagement/graph ranking with a Grok-powered transformer that semantically matches posts to interest profiles and distributes via the For You feed based on engagement velocity and weighted actions, time decay, content type, Premium status, content quality, and account health.
## Key points
- The Grok-powered transformer model introduced in January 2026 reads tweet text and watches video to match content against user interest profiles, processing approximately five billion ranking decisions per day in under 1.5 seconds.
- Maximum reach requires optimizing for the For You feed (followed + non-followed, majority of user time) rather than the Following feed (chronological, follow-only, about 20-25% of user time).
- Engagement velocity in the first 30-60 minutes is the strongest signal: 10 replies in the first 15 minutes dramatically outperforms 10 replies spread over 24 hours.
- Engagement weights versus a Like at 1x are Bookmark 10x, Profile click from tweet 12x, Retweet/Repost 20x, Quote tweet 25x, Reply 27x, and Reply that gets a reply from the author 150x, so 50 replies + 10 likes beats 10 replies + 200 likes.
- Time decay halves a tweet's potential visibility score approximately every six hours, leaving minimal algorithmic push after 24 hours, so posting when the audience is online and posting consistently matters more than one viral hit.
- External links suffer severe algorithmic depression with near-zero median engagement for non-Premium accounts since March 2026, while native video is promoted heavily, images/GIFs give a moderate boost, and text-only has no penalty or format boost.
- X Premium subscribers start from a higher baseline reaching an audience that would require 4-8x the organic engagement for non-verified accounts, and distribution follows test to roughly 5-15% of followers, 30-60 minute scoring, expansion or suppression, continuous re-scoring, and a roughly 50/50 followed/non-followed For You mix.
---
## What Is the Twitter/X Algorithm?
**Covers:** How the Twitter/X Algorithm Works in 2026 (Complete Breakdown) — What Is the Twitter/X Algorithm?; The Two Feeds

> "The X algorithm is the system that decides whether your tweet reaches 50 people or 50,000."

- Recommendation system powered by artificial intelligence; processes approximately five billion ranking decisions every day, each completing in under 1.5 seconds.
- Before January 2026: legacy ranking based primarily on engagement metrics and social graph connections.
- New Grok-powered version: transformer model, same architecture behind large language models, that actually reads text and watches video content, then matches that understanding against user interest profiles.
- Semantic understanding example from source: a tweet about "bootstrapping a SaaS" will be shown to people who engaged with startup content even if none of your followers are in that space.

### The Two Feeds
| Feed | How it works |
|---|---|
| For You (algorithmic) | Selects tweets from people you follow AND people you don't follow based on predicted engagement; most users spend the majority of their time here; where discovery happens |
| Following (chronological) | Shows tweets only from accounts you follow, in reverse chronological order; no algorithmic ranking; about 20-25% of user time is spent here |

## The Ranking Factors (What Actually Matters)
**Covers:** The Ranking Factors — Engagement Velocity; Engagement Weights; Time Decay; Content Type; Premium Status; Content Quality Signals; Account Health Signals

### 1. Engagement Velocity
- Strongest signal; algorithm watches the first 30-60 minutes closely.
- "A tweet that gets 10 replies in the first 15 minutes will dramatically outperform a tweet that gets 10 replies spread over 24 hours."
- Practical consequence stated in source: posting time matters because most-engaged followers must be online at publish.

### 2. Engagement Weights (The Numbers That Matter)
- Based on the open-sourced ranking model and 2026 observations; approximate multipliers:

| Action | Weight (vs. a Like) |
|---|---|
| Like | 1x |
| Bookmark | 10x |
| Profile click from tweet | 12x |
| Retweet / Repost | 20x |
| Quote tweet | 25x |
| Reply | 27x |
| Reply that gets a reply from the author | 150x |
| Time spent reading | Variable (high) |

- Critical takeaway verbatim: "a reply is worth 27 times more than a like, and a conversation (reply + author reply) is worth 150 times more than a like."
- Source notes "reply with your link" engagement bait works algorithmically because flood of replies scores as extremely high-value; smarter play is questions, opinions, and practical tips that invite adding own experience.

### 3. Time Decay
- Steep decay: loses approximately half its potential visibility score every six hours; after 24 hours even high-performing tweets have minimal algorithmic push.
- Three practical implications from source:
  - Post when audience is online or decay kills amplification before it starts.
  - Consistency beats virality: one viral tweet fades in a day; daily good tweets compound over weeks.
  - Threads extend the window: adding to a thread bumps original tweet's score slightly.

### 4. Content Type
- Native video: promoted heavily as X competes with TikTok and YouTube Shorts; source states X does not publish a multiplier, so measure lift on own account rather than budgeting against a number from a blog post.
- Images and GIFs: moderate boost; visual content stops scroll and increases dwell time.
- Text-only tweets: no penalty, but no format boost; text must be compelling on its own.
- External links: severe algorithmic depression; since March 2026, non-Premium accounts posting links receive near-zero median engagement because X wants users to stay on platform.

### 5. Premium Status
- X Premium subscribers receive significant distribution boost: reach an audience that would require 4-8x the organic engagement for non-verified accounts.
- Source claim: "If you are serious about growing on X, the $8/month Premium subscription is the highest-ROI investment you can make."
- Non-Premium accounts can still grow but start from lower baseline.

### 6. Content Quality Signals
- Grok-powered evaluation beyond engagement:
  - Originality: new or unique perspective scores higher than generic content.
  - Completeness: substantive versus filler; "Good morning!" gets lower content score than tactical tip.
  - Relevance: match to viewers' interests; more niche and specific matches better.

### 7. Account Health Signals
- Posting consistency: regular posters get better distribution than quiet-then-burst accounts.
- Engagement ratio: create + engage (replies, conversations) scores higher than broadcast-only.
- Follower engagement rate: consistent engagement from existing followers expands distribution to more non-followers.

## How the Algorithm Decides What Shows in "For You"
**Covers:** How the Algorithm Decides What Shows in "For You" — Steps 1-5

### Step 1: Candidate Generation
- Shows tweet to small subset of followers, roughly 5-15% of follower base, as "test audience."

### Step 2: Initial Scoring
- Calculates initial engagement score from test audience reaction in first 30-60 minutes using weights above; high reply velocity and bookmarks especially strong at this stage.

### Step 3: Expansion or Suppression
- Above threshold: expands first to more followers, then to non-followers matching topic interest profile; below threshold: distribution slows and eventually stops.

### Step 4: Continuous Re-Scoring
- Continues re-scoring after expansion; slowing engagement tapers distribution via time decay; late burst (e.g. large-following retweet) can re-expand distribution.

### Step 5: Feed Mixing
- For You mixes roughly 50% followed accounts with 50% non-followed accounts; appearing in non-follower half requires strong engagement signals AND topical relevance.

## What the Algorithm Penalizes and Strategies That Work
**Covers:** What the Algorithm Penalizes — External Links; Low-Effort Content; Engagement Farming; Hashtag Overuse; Rapid-Fire Posting; Strategy 1-5

### External Links
- Biggest 2026 change: algorithmically suppressed, near-zero distribution especially from non-Premium accounts.
- Workarounds that work per source:
  - Post valuable content directly in tweet, then add link in a reply.
  - Use text-only tweet explaining linked content, then link in follow-up.
  - For blog posts, extract key points into thread and link at end.
  - Use OpenTweet's thread scheduling to structure link-containing content properly.

### Low-Effort Content
- Generic "good morning" tweets, single emoji responses, and no-engagement-signal content are deprioritized; algorithm learns quickly if content consistently underperforms.

### Engagement Farming
- Replies weighted heavily but obvious farming detected; "Like if you agree, RT if you disagree" recognized as low-quality and may be actively suppressed.

### Hashtag Overuse
- More than 1-2 hashtags signals spam; zero hashtags fine, one targeted hashtag fine, five hashtags penalized.

### Rapid-Fire Posting
- Posting 10 tweets in 5 minutes looks like spam; space content out with natural-looking intervals, including when batch-scheduling with OpenTweet.

### Strategy 1: Optimize for Replies, Not Likes
- End with questions, share agree/disagree opinions, post discussion-sparking hot takes; source math: "A tweet that gets 50 replies and 10 likes will outperform a tweet that gets 10 replies and 200 likes."

### Strategy 2: Reply to Your Own Replies
- Author reply to a reply scored at 150x a like, the single highest-weighted signal; dedicate 15 minutes after posting to reply to every comment.

### Strategy 3: Post at Peak Times
- Need maximum first-hour velocity due to steep decay:
  - Weekdays 8-10 AM (audience's time zone)
  - Weekdays 12-1 PM (lunch browsing)
  - Wednesday at 9 AM is the single highest-engagement window across all data
- Use OpenTweet scheduling to hit windows consistently.

### Strategy 4: Lead with Value, Link Later
- "Never put a link in your main tweet. Write the valuable content natively, then drop the link in the first reply."

### Strategy 5: Use Video When Possible
- "Even a 30-second screen recording or talking-head clip dramatically boosts distribution. You do not need production quality. Authenticity outperforms polish on X."
