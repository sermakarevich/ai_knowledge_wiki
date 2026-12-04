> [[index|Wiki]] | [[summary|Summary]]
# How to Monitor Twitter Accounts for New Tweets in Real-Time | TwitterAPI.io — Digest
## 1. [[wiki/01-why-monitor-specific-twitter-accounts|Why Monitor Specific Twitter Accounts?]]
**In one sentence:** Real-time monitoring of specific Twitter accounts with TwitterAPI.io's Advanced Search API polling loop delivers competitor, influencer, brand-mention, support, and trend signals for about $0.48–$1.56/month depending on check frequency.
## Key points
- Real-time monitoring tracks competitors' product announcements without manual checking.
- Monitoring industry influencers surfaces breaking news in your niche early.
- Key-stakeholder brand mentions trigger instant alerts for fast response.
- Customer-service tweets can feed automated responses from the monitoring loop.
- Identifying trending topics within your niche comes from continuous account polling.
- Implementation uses the `https://api.twitterapi.io/twitter/tweet/advanced_search` endpoint with a `from:{TARGET_ACCOUNT} include:nativeretweets since_time:N until_time:N` query and `queryType: Latest`, polled every 5 minutes by default.
- Pricing is $0.00015 per tweet returned when tweets are found and $0.00015 per API call when no tweets are found, so 5-minute checks cost $1.5552/month versus $0.4752/month for 30-minute checks in the worked examples.
## The argument in five moves
1. Monitoring specific accounts delivers competitor, influencer, brand-mention, support, and trend signals without manual checking.
2. A Python polling loop against the Advanced Search API with `from:` plus `since_time`/`until_time` bounds and `queryType: Latest` implements the monitor.
3. The same loop generalizes beyond accounts by swapping the query string for keyword, hashtag, geo, language, engagement, and media operators.
4. Check frequency should match priority, from 1–5 minutes for high-priority accounts down to 1–2 hours for casual tracking.
5. Per-tweet versus per-call pricing makes frequency the cost lever, with 5-minute polling at $1.5552/month versus 30-minute polling at $0.4752/month in the worked examples.
