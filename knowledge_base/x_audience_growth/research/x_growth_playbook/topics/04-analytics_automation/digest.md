> [[../../index|Research]] | [[../../overview|Overview]] | [[../../digest|Digest]]

# Post Analytics and Posting Automation

**In one sentence:** X reach in 2026 is earned by conversation velocity and consistent native posting measured through early-reply analytics, and OpenTweet-routed AI agents make that 2–5-posts-per-day cadence automatable if run in draft review without automating engagement.

## Key points
- Reach is decided by first 30–60 minute engagement velocity weighted toward conversation — reply 27x a like, author-replied conversation 150x, quote 25x, repost 20x, bookmark 10x — so reply-heavy posts beat like-heavy posts by large multiples [[research_topics/x_audience_growth/OpenTweetXAlgorithm2026/summary|X Algorithm 2026]].
- Visibility halves roughly every six hours with minimal push after 24 hours, so posting when the audience is online and sustaining 2–5 posts per day beats any single viral hit [[research_topics/x_audience_growth/OpenTweetXAlgorithm2026/summary|X Algorithm 2026]].
- Distribution runs test on ~5–15% of followers, then expands to topical non-followers via the For You feed (~50/50 followed/non-followed) or suppresses, with native video promoted, images/GIFs moderately boosted, external links severely depressed since March 2026, and Premium giving a 4–8x baseline advantage [[research_topics/x_audience_growth/OpenTweetXAlgorithm2026/summary|X Algorithm 2026]].
- Threads earn ~3x the engagement of singles via dwell time and cumulative replies, and replying to every comment in the first 15 minutes plus 10–15 minutes of niche engagement before posting warms distribution [[research_topics/x_audience_growth/OpenTweetXAlgorithm2026/summary|X Algorithm 2026]].
- Five working autonomous-posting setups cover the space: OpenClaw + OpenTweet ($11.99/month, best overall), Bika.ai (~$20+/month, no-code), Taskade ($8–$16/month, team suite), custom LangChain/CrewAI + OpenTweet API, and n8n visual workflows [[research_topics/x_audience_growth/AiAgentsThatPostToTwitter/summary|AI Agents Posting]].
- Routing publishing through OpenTweet ($11.99/month, OAuth/rate-limits/scheduling handled, bulk up to 50 per call) removes the $100/month X API Basic requirement, including replacing n8n's native X node with an HTTP Request to OpenTweet [[research_topics/x_audience_growth/AiAgentsThatPostToTwitter/summary|AI Agents Posting]].
- Safe automation converges with the algorithm's cadence: start in draft-review mode for 2–4 weeks, hold to 2–5 posts per day (20/day is a safety cap, not a target), and never automate likes, follows, replies, or reposts to avoid suspension [[research_topics/x_audience_growth/AiAgentsThatPostToTwitter/summary|AI Agents Posting]] [[research_topics/x_audience_growth/OpenTweetXAlgorithm2026/summary|X Algorithm 2026]].

---
## What the sources agree on
Both sources converge on 2–5 posts per day as the sustainable growth cadence, sustained by batch creation plus scheduling, with threads and genuine replies as the compounding mechanism. Both treat broadcast-only or link-first posting as wasteful and position native value plus conversation as what the ranker and the audience reward.

## Where they differ
The algorithm source explains what to optimize for measurement (velocity, weighted actions, decay, format, Premium, health) but offers no automation implementation; the agents source explains how to publish hands-free (five stacks, API routing, draft workflow) but adds no ranking analytics of its own. They operate at different layers — measurement versus plumbing — so there is no direct contradiction, only complementary scope.

## Evidence quality
Both are single-publisher vendor guides (OpenTweet Blog, 2026) with practical specificity — explicit weight multiples, decay rates, fee/test-slice figures, API endpoints, and setup steps — but no independent dataset, methodology, or third-party replication is shown in the filed notes. Treat weights, half-life, Premium multiples, and cost comparisons as vendor-reported heuristics to validate against own analytics, not as audited measurements. No already-in-the-KB sources supplement this sub-topic.

## Sources in this sub-topic
| source | kind | what it contributes |
|---|---|---|
| [[research_topics/x_audience_growth/OpenTweetXAlgorithm2026/summary\|The X Algorithm in 2026: What Actually Makes Posts Go Viral (Real Data)]] (src-13) | article | Ranking model, velocity weights, decay, For You test-and-expand pipeline, format/Premium effects, and the 2–5/day conversational playbook |
| [[research_topics/x_audience_growth/AiAgentsThatPostToTwitter/summary\|AI Agents That Post to Twitter: 5 That Actually Work in 2026]] (src-23) | article | Five autonomous posting setups, OpenTweet cost/routing advantage, and draft-mode plus no-engagement-automation safety rules |
