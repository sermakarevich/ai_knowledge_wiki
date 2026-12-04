# X (Twitter) Algorithm 2026: How It Works, Latest Changes & What Makes Tweets Go Viral

**Article:** [X (Twitter) Algorithm 2026: How It Works, Latest Changes & What Makes Tweets Go Viral](https://www.teract.ai/resources/twitter-algorithm-2026) — Teract, 2026

## Human Readable TL;DR

Think of the X feed like a talent show where 1,500 acts audition but only a few make it on stage, and the judges decide in the first 15 minutes based on how loudly the early crowd cheers. A thoughtful reply is like a standing ovation worth 27 polite claps (likes), so starting a real conversation beats collecting silent nods. Hashtags are like old paper labels on boxes when the warehouse now has a smart scanner that reads what's inside automatically, and pasting an outside link in your opening post is like asking the audience to leave the theater early, so the bouncers show you to fewer people.

## TL;DR

X's 2026 recommendation system pulls about 1,500 candidate tweets from followed accounts, similar-user engagement, and interest-graph topics, scores each on more than 1,000 signals for predicted engagement probability, and then filters spam, duplicates, seen content, and muted or blocked sources. The late-2025 shift rewards depth of conversation over passive engagement, with engagement velocity in the first 15 to 30 minutes acting as the dominant gate for amplification and replies weighted far above likes. Hashtags are largely obsolete because semantic NLP categorizes content from the text itself, and external links in the opening tweet sharply cut reach, so the playbook centers on hooks, visuals, conversation starters, and fast early replies.

---

## Problem & Motivation

Most creators reach only 5–10% of their own followers, and the article frames understanding the ranking system as the difference between 500 views and 50,000 views rather than luck or follower count. The motivation comes from six months of reverse-engineering work across more than 10,000 tweets and 500 accounts plus testing of over 2,000 tweets in early 2026, grounded in X's open-source recommendation code. A central frustration is that creators optimize for the wrong metrics by chasing likes and retweets while ignoring the signals that actually decide distribution, namely engagement velocity, dwell time, and negative feedback rate.

## Main Original Ideas

1. **Three-stage ranking pipeline:** the system first sources roughly 1,500 candidates from in-network follows, out-of-network accounts that similar users engage with, and interest-graph topics, then ranks them by predicted engagement probability across 1,000-plus signals, and finally filters spam, duplicates, already-seen tweets, blocked or muted accounts, and content with high block, spam-report, or misinformation rates.

2. **Engagement velocity as the master switch:** early momentum carries roughly 1000x weight, with about 3 or more engagements in 0–5 minutes earning an initial boost to two to three times more followers, 10 or more in 5–15 minutes opening out-of-network distribution, and 50 or more in 15–30 minutes triggering broad viral amplification, while under 3 early engagements lets the tweet die and momentum fades after 30 minutes without sustained interaction.

3. **Conversation-weighted engagement hierarchy:** not all engagement counts equally, with replies at about 27x, retweets at 20x, bookmarks at 12x, quote tweets at 10x, likes at 1x, and clicks near 0.5x, so a tweet with 50 thoughtful replies can outperform one with 500 likes because replies signal quality discussion that keeps users on the platform longer.

4. **2026 quality, recency, and relevance reset:** the late-2025 evolution prioritizes conversation quality and depth over raw counts, keeps recency and timeline freshness central with decay over minutes, personalizes the For You feed heavily from the last seven days of behavior, and elevates author authority, relationship strength, visual content, concise length, and multi-participant thread depth as supporting signals.

5. **Hashtag deprecation and link penalty:** semantic understanding replaces hashtag labels for categorization, so zero to one hashtag is the maximum useful amount and three or more triggers spam filters, while an external link in the first tweet carries a strong negative weight and cuts reach by roughly half, which leads to the workaround of posting the hook first and adding the link in a self-reply.

## Key Findings

The strongest signals are ordered as engagement velocity first, followed by author authority from follower count, engagement rate, account age, and verification, then per-user engagement probability, recency, relationship strength from prior interaction frequency, engagement-type mix, visual content, tweet length, conversation depth, and the negative effect of external links. Visuals such as images, video, and GIFs earn roughly twice the engagement of text-only posts when they add real value like data visualizations or before-and-after comparisons rather than generic stock, while staying under 280 characters helps initial reach even though longer posts and threads can earn higher dwell time. Conversation depth matters through multi-level threads with three or more participants, and replying to early engagers within about five minutes helps sustain the velocity window. Only branded or event hashtags that are genuinely relevant, such as a launch tag, are worth keeping, since a post about AI tools for founders is categorized correctly with or without explicit tags, and effort spent on hooks and early momentum is described as roughly a hundred times more valuable than hashtag tweaking.

## Suggestions & Future Directions

The article's practical direction is to post during peak hours, lead with strong hooks and conversation-starting questions or reasoned contrarian takes, attach meaningful visuals, and design posts to earn replies, retweets, bookmarks, and quote tweets rather than passive likes. Creators should aim for more than ten engagements in the first fifteen minutes, respond quickly to seed multi-participant threads, use strategic replies to larger accounts to reach diverse out-of-network audiences, and avoid spam triggers including excessive hashtags, repetitive content, engagement bait, and links in the opening tweet. For links, the recommended pattern is a clean opening tweet followed by the link in a reply or second thread post, alongside keeping hashtags to zero or one and saving characters for better hooks.

## Authors & Institutions

The wiki excerpts do not name individual authors or separate research institutions, so attribution rests with the publisher of the source article, Teract, drawing on X's open recommendation algorithm and the author's multi-month tweet testing program described in the piece.
