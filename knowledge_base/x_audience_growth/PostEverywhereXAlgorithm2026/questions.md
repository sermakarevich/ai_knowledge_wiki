---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: How the Twitter/X Algorithm Works in 2026 (Source Code)

### Q1. How does X narrow ~500M daily tweets to a For You feed, and what is the in-network/out-of-network split?
> [!tip]- Answer
> X runs a Product Mixer three-stage pipeline: Candidate Sourcing of ~1,500 candidates from ~500M daily tweets, then Neural Network Ranking, then Heuristics & Filtering, making ~5 billion ranking decisions per day. Sourcing splits 50% in-network via the Real Graph model and 50% out-of-network via SimClusters plus social-graph signals, with SimClusters (145,000 topic clusters) supplying ~85% of out-of-network recommendations. The filtered output blends ranked tweets with ads, Spaces, trends, and who-to-follow suggestions. See [[wiki/01-tl-dr|TL;DR — How the Twitter/X Algorithm Works in 2026 (Source Code)]].

### Q2. Which engagement signals carry the highest and lowest weights in the open-sourced X ranking code?
> [!tip]- Answer
> A reply engaged by the author (+75) is the single most powerful signal, worth 150x a like (+0.5), which is the lowest-value positive signal. In between sit reply (+13.5), profile click plus engagement (+12.0), conversation click plus engagement (+11.0), 2-plus-minute dwell (+10.0), bookmark (+10.0), and retweet (+1.0). The pattern is that conversation depth dominates passive signals such as likes. See [[wiki/01-tl-dr|TL;DR — How the Twitter/X Algorithm Works in 2026 (Source Code)]].

### Q3. What is TweepCred and how does Premium change reach?
> [!tip]- Answer
> TweepCred is a hidden 0–100 weighted-PageRank reputation score, and below the 65 (0.65) threshold only 3 tweets are considered for distribution, while blocks, reports (−15 to −35), mutes, and unfollows penalize it. Premium buys the largest pay-to-play gap of any major platform: median reach under 100 impressions free versus 600-plus Premium (~10x) and ~15x Premium+, with documented 4x in-network and 2x out-of-network boosts plus 4–16 TweepCred points. The boost is multiplicative on quality, so low-quality Premium content still underperforms. See [[wiki/01-tl-dr|TL;DR — How the Twitter/X Algorithm Works in 2026 (Source Code)]].

### Q4. How did Grok change X ranking in 2025–2026, including sentiment, feeds, and the Phoenix model?
> [!tip]- Answer
> Musk announced in October 2025 that Grok would read every post and watch every video (100M-plus per day), and the January 2026 xAI release shipped a Rust codebase with Home Mixer, Thunder, Phoenix, and Candidate Pipeline components. Grok added sentiment analysis that widens constructive-tone distribution and shrinks combative content even when engagement is high, plus promptable feeds such as "more tech, less politics." The May 15, 2026 update shipped a downloadable Phoenix model (256-dim embeddings, 4 heads, 2 layers, ~3GB) with single-command retrieval-to-ranking, an ads-blending module, and Grox spam/policy/brand-safety classifiers. See [[wiki/01-tl-dr|TL;DR — How the Twitter/X Algorithm Works in 2026 (Source Code)]].

### Q5. What posting cadence, format priority, lengths, and first-hour tactics does the 2026 playbook describe?
> [!tip]- Answer
> The playbook describes 2–3 posts daily including replies and threads, spaced 30–60 minutes apart, on Tuesday–Thursday 9 AM–3 PM, with 4–8-tweet threads with visuals 1–2 times per week. Format priority is Text > Video > Images > Links, with text-only posts seeing 30% more engagement than video, 71–100 characters for quick engagement and 240–259 characters for maximum likes. It describes replying to every genuine reply in the first hour (author-engaged reply +75) and creating bookmark-worthy reference material such as data, frameworks, and checklists (bookmark +10 versus like +0.5). See [[wiki/02-posting-strategy|Posting Strategy]].

### Q6. What does the Pinterest-algorithm wiki page contain about the 2026 Smart Feed?
> [!tip]- Answer
> The page contains no substantive claims about Smart Feed ranking, fresh pins, or search intent beyond a framing sentence. No ranking factors, weights, or tactics can be extracted from its chunk. The digest therefore rests entirely on the X pipeline and posting-strategy pages. See [[wiki/03-how-the-pinterest-algorithm-works-in-2026-smart|How the Pinterest Algorithm Works in 2026 (Smart Feed, Fresh Pins & Search Intent)]].

### Q7. A small business can only afford one change — buying Premium, posting daily bare links, or adding 4–5 hashtags per post — which should it choose and why?
> [!tip]- Answer
> It should buy Premium if it is serious about organic reach, because the documented ~10x reach gap (under 100 versus 600-plus median impressions) makes the paid tier functionally necessary, while the other two options actively hurt distribution. It should post links in a reply rather than the main tweet, since external links carry a 30–50% reach penalty with zero median engagement for free accounts, and cap hashtags at 1–2 niche tags, since multiple hashtags cost ~40% reach while 1–2 relevant ones can add ~21% engagement. It should reinvest the saved effort into text-first conversation starters with first-hour author replies and constructive tone, since reply depth (+75) and sentiment drive 2026 distribution. See [[wiki/02-posting-strategy|Posting Strategy]].
