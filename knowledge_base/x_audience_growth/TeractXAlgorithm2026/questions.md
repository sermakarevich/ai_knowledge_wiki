---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: X (Twitter) Algorithm 2026: How It Works, Latest Changes & What Makes Tweets Go Viral

### Q1. What are the three stages of the X 2026 ranking system and what happens in each?
> [!tip]- Answer
> The system first sources ~1,500 candidate tweets from in-network follows, out-of-network similar-user engagement, and interest-graph topics, then ranks each on 1,000+ signals for predicted engagement probability. It finally filters out spam, duplicates, already-seen tweets, blocked/muted accounts, and content with negative signals such as high block rates. See [[wiki/01-twitter-algorithm-2026-technical-deep-dive|Twitter Algorithm 2026: Technical Deep Dive]].

### Q2. What engagement-velocity thresholds determine whether a tweet dies or amplifies?
> [!tip]- Answer
> Under 3 engagements in the first 15 minutes lets the tweet die, while 3+ engagements in 0–5 minutes triggers an initial boost and 10+ engagements by 5–15 minutes triggers out-of-network amplification. Reaching 50+ engagements by 15–30 minutes triggers viral amplification, with momentum slowing after 30 minutes unless engagement is sustained. See [[wiki/01-twitter-algorithm-2026-technical-deep-dive|Twitter Algorithm 2026: Technical Deep Dive]].

### Q3. How does X weight different engagement types in 2026?
> [!tip]- Answer
> Replies carry the highest weight at 27x, followed by retweets at 20x, bookmarks at 12x, and quote tweets at 10x, with likes as the 1x baseline and clicks at 0.5x. The chunk states the consequence directly: a tweet with 50 thoughtful replies outperforms one with 500 likes and no discussion. See [[wiki/01-twitter-algorithm-2026-technical-deep-dive|Twitter Algorithm 2026: Technical Deep Dive]].

### Q4. What does the chunk prescribe for external links and spam triggers?
> [!tip]- Answer
> An external link in the first tweet carries a −8x negative weight and reduces reach by ~50%, so the prescribed tactic is to post the main tweet without the link and add it in a self-reply or second tweet in the thread. Spam filtering is also triggered by 3+ hashtags, repetitive content, and engagement bait, so the chunk prescribes original, valuable content without those triggers. See [[wiki/01-twitter-algorithm-2026-technical-deep-dive|Twitter Algorithm 2026: Technical Deep Dive]].

### Q5. Do hashtags still work on X in 2026 and what are the usage limits?
> [!tip]- Answer
> No — hashtags have minimal impact on reach in 2026 because semantic NLP categorizes content from the actual tweet text, so a tweet about "AI tools for founders" is categorized correctly with or without tags. The rule is 0–1 hashtags maximum with no benefit beyond 1, since 3+ hashtags triggers spam filters and actively reduces reach. See [[wiki/02-do-hashtags-still-work-on-x-in-2026|Do Hashtags Still Work on X in 2026?]].

### Q6. What substantive guidance does the covered chunk provide on X growth for content creators?
> [!tip]- Answer
> The chunk provides no substantive creator-growth playbook beyond the algorithm mechanics and hashtag rules covered elsewhere. It contains only section headings, pointers to adjacent guides, and Teract product promo copy for that topic. See [[wiki/03-x-growth-for-content-creators|X Growth for Content Creators]].

### Q7. A founder launching on ProductHunt can post either (A) a tweet with 3 hashtags plus a ProductHunt link in the first tweet, or (B) a hook-first tweet with at most one relevant hashtag, the link in a self-reply, and replies to early commenters within 5 minutes — which option would you recommend and why?
> [!tip]- Answer
> Recommend option B, because engagement velocity and conversation depth dominate ranking: replies at 27x and early velocity at 1000x weight drive amplification, while option A combines two reach penalties. Option A wastes characters on hashtags with minimal impact, triggers the 3+ hashtag spam filter, and incurs the ~50% first-tweet link penalty, whereas a single genuinely relevant tag such as #ProductHunt plus reply-driven depth fits the late-2025 conversation-quality shift. See [[wiki/02-do-hashtags-still-work-on-x-in-2026|Do Hashtags Still Work on X in 2026?]].
