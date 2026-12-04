# x_audience_growth -- for Engineers building the monitoring and posting pipeline: X API and TwitterAPI.io access, rate limits, scheduling, and what the platform rules allow

## What this means for you

Monitoring is a time-windowed polling loop, not manual refreshing or a firehose:

- Poll per cycle only for posts since the last check with `from:{account}` plus `since_time`/`until_time` Unix bounds, then advance the window to avoid gaps or duplicates.
- The worked implementation is a Python `requests` loop against `https://api.twitterapi.io/twitter/tweet/advanced_search` with `queryType: Latest`, `include:nativeretweets`, and cursor pagination via `has_next_page` / `next_cursor` so bursts are fully collected.
- Tier frequency by priority because frequency is the cost and freshness lever: 1–5 minutes for high-priority accounts, 10–30 minutes for regular monitoring, 1–2 hours for casual tracking.
- At $0.00015 per tweet returned or per empty call, 5-minute polling costs about $1.56/month versus about $0.48/month for 30-minute polling in the worked 30-day examples — batch accounts and use activity-aware windows to control spend.
- Harden the demo loop for production: `-filter:replies` to cut noise, steady `sleep(590)`-style cadence, CSV/SQLite persistence for history, and retries plus rate-limit handling.
- The same loop generalizes by swapping the query string for keywords, hashtags/cashtags, geo, language, engagement thresholds, and media filters; tracking untagged names, domains, founder names, and intent phrases catches actionable posts plain @mentions miss.
- For alert-first delivery, combine precise native-syntax queries with two-stage noise control (rules then AI accept/reject filtering) and fast Slack/email/Zapier/webhook delivery, with different filters routed to different Slack channels so teammates act while posts are fresh.

Posting is schedulable; engagement automation is not:

- Route publishing through OpenTweet ($11.99/month, OAuth/rate-limits/scheduling handled, bulk up to 50 per call), which removes the $100/month X API Basic requirement — including replacing n8n's native X node with an HTTP Request to OpenTweet.
- The five working autonomous-posting setups are: OpenClaw + OpenTweet ($11.99/month, best overall), Bika.ai (~$20+/month, no-code), Taskade ($8–$16/month, team suite), custom LangChain/CrewAI + OpenTweet API, and n8n visual workflows.
- Run publishing in draft-review mode for 2–4 weeks, hold to 2–5 posts per day (20/day is a safety cap, not a target), and never automate likes, follows, replies, or reposts.
- Since February 2026 the X API reply endpoint only permits an automated app to reply when the target post's author explicitly mentions or quote-posts the app first — every API auto-reply to others broke overnight with no in-API workaround. Old-style API/script bots, schedulers' reply features, and n8n/Zapier flows no longer work for replies to others.
- X did not ban assistance, drafting, scheduling own posts, or automation as such; the March 2026 enforcement wave batch-suspended accounts for inauthentic behavioral signatures — timing regularity, interaction velocity, phrasing similarity, auto-tagged mentions, seconds-apart actions, mass-liking, templated replies, perfectly regular intervals.
- The surviving safe pattern is bounded, varied, voice-matched participation at 20–50 replies per day with irregular human-like timing, never templates, on-topic niche relevance in account-consistent voice, curated targeting, and contributor-system architecture so the user's own account never executes automated actions. Staying well under ~50 replies/day also avoids spam-pattern deboosting.
- Viable 2026 paths are manual replies (1–2 hrs/day, no risk), AI drafting assistants such as Bisonary and XreplyAI (30–60 min/day, human posts everything), voice-matched automation such as Fireply (near-zero time after setup, from $69/mo with 40 free replies), or whitelisted enterprise integrations on five-figure monthly deals.

Design the pipeline around reply-window and distribution physics:

- Reply speed decides visibility: within 5 minutes for top 3–5 placement, still good at 5–15 minutes, diminished by 15–30 minutes, skip posts older than 30 minutes to ~2 hours — this sets the polling-to-alert SLA.
- Reach is decided by first 30–60 minute engagement velocity weighted toward conversation (reply ~27x a like, author-replied conversation ~150x, quote ~25x, repost ~20x, bookmark ~10x), with distribution testing on ~5–15% of followers then expanding via the For You feed (~50/50 followed/non-followed) or suppressing.
- Visibility halves roughly every six hours with minimal push after 24 hours, so post when the audience is online and sustain 2–5 posts per day rather than chasing a single viral hit.
- Keep external links out of the opening post and in a self-reply instead: external links are severely depressed since March 2026, while native video is promoted and images/GIFs are moderately boosted. Use 0–2 hashtags maximum (3+ triggers spam filters).
- Trust gates constrain new accounts: sub-1K accounts face an extra reply-spam VLM screen and miss the 1K face-pile badge, and new posts start MediumRisk until Grok clears them.

## Decisions this informs

- Build vs. buy for monitoring: build the TwitterAPI.io time-windowed polling loop with tiered cadence and Slack/webhook routing, or buy an alert specialist (Syften scores 98 and Twilert 82 on the 100-point X Monitoring Score) over dashboard/publishing suites such as Mention, Brand24, Sprout Social, Hootsuite, or Brandwatch.
- Polling cadence and spend: assign 1–5 / 10–30 minute / 1–2 hour tiers by account priority, batch accounts per call, and use `-filter:replies` plus activity-aware windows given the $0.00015 per-tweet-or-empty-call meter.
- Publishing route: use OpenTweet-routed publishing (OAuth, rate limits, scheduling, bulk up to 50 per call) instead of direct X API Basic, and pick among OpenClaw + OpenTweet, Bika.ai, Taskade, LangChain/CrewAI + OpenTweet, or n8n-with-HTTP-Request.
- What to automate: automate own-post drafting, scheduling, and analytics only; keep every reply to others as human-posted (manual or AI-drafted such as Bisonary/XreplyAI), never API auto-replies, templated replies, or automated likes/follows/reposts.
- Reply-ops SLA: size the monitor-to-human path to land inside the 5–15 minute window, cap throughput at 20–50 replies/day with irregular timing, and enforce per-conversation varied phrasing in account-consistent voice over curated targets.

## Risks and unknowns

- Vendor coupling: both polling guides are coupled to TwitterAPI.io's Advanced Search endpoint shape and pricing; X data access and pricing change often and must be rechecked before committing.
- No official safe-count rule: the 20–50/day band and the ~50/day deboost ceiling are calibration by surviving tools and practitioner reports, not published policy.
- Enforcement is behavioral, not just endpoint-based: plausible-versus-robotic timing, velocity, and phrasing similarity triggered the March 2026 suspensions, so even compliant-endpoint designs can be suspended on patterns.
- The February 2026 mention-first reply rule has no in-API workaround; fully automated replies to others require independent infrastructure or whitelisted enterprise deals, not scheduler or n8n/Zapier flows.
- Measurement figures are vendor-reported heuristics to validate against own analytics: weight multiples (reply 13.5x–27x, author-engaged ~75/150x, repost 20x, quote 25x, bookmark 10x), velocity gates (3+/10+/50+ engagements), 5–15% test slice, six-hour half-life, Premium multiples (4–8x baseline, base score 55→100), and exact filter mechanics (VQV gate, banger threshold, diversity/already-seen decay) carry era-mixing and estimate risk — Postory explicitly warns exact weights were not shipped.
- Buy-side rankings carry framing risk: the 13-tool comparison is a vendor-authored guide (Syften, May 2026) with an explicit 100-point rubric but self-ranked first; recheck pricing and delivery claims. Fireply-indexed claims about pricing, trials, and competitor breakage carry the same vendor framing, and no independent video corroboration is represented for the reply-limits sub-topic.

## Where to go deeper

- [[../topics/03-influencer_monitoring/digest|Monitoring Influencers and Target Accounts]] — polling loop, frequency tiers, cost math, hardening, query generalization, and alert-first tooling.
- [[../topics/04-analytics_automation/digest|Post Analytics and Posting Automation]] — velocity/decay/format mechanics, five posting stacks, OpenTweet routing, and draft-review plus no-engagement-automation rules.
- [[../topics/05-af_reply_workflows/digest|Agentic Reply Workflows and X API Limits]] — February reply restriction, March enforcement signatures, three-fate taxonomy, plausible-vs-robotic bar, and viable manual/assistant/voice-matched/enterprise paths.
- [[../topics/02-reply_growth/digest|Growing Through Replies and Quote Tweets]] — target-list sizing, 5/15/30-minute timing cutoffs, reply archetypes, daily dose and ~50/day ceiling, and quote-tweet complement.
- [[../topics/01-content_strategy/digest|Content Strategy and How the X Algorithm Ranks Posts]] — ranking weights, velocity gates, packaging rules (links in self-reply, 0–2 hashtags), and trust/session filters including sub-1K screening and Premium effects.
- Source folders under `research_topics/`: [[research_topics/x_audience_growth/HowToMonitorTwitterAccountsForNewTweetsInRealTime/summary|Real-Time Monitor]], [[research_topics/x_audience_growth/MonitorTwitterAccountLatestTweets/summary|10-Minute Alerts]], [[research_topics/x_audience_growth/TwitterMonitoringTools/summary|Monitoring Tools]], [[research_topics/x_audience_growth/AiAgentsThatPostToTwitter/summary|AI Agents Posting]], [[research_topics/x_audience_growth/OpenTweetXAlgorithm2026/summary|X Algorithm 2026]], [[research_topics/x_audience_growth/XReplyBots2026/summary|XReplyBots2026]], [[research_topics/x_audience_growth/XApiReplyRestriction2026/summary|XApiReplyRestriction2026]].
