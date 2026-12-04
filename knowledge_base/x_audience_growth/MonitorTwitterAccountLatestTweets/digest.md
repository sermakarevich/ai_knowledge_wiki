> [[index|Wiki]] | [[summary|Summary]]
# 📌 How to Monitor a Twitter Account's Latest Tweets with Python (10-Minute Alerts) - DEV CommunityNavigation menuSearchSearchCloseMore...Copy link — Digest

## 1. [[wiki/01-why-this-matters|Why This Matters]]
**In one sentence:** Monitoring a Twitter account's latest tweets on 10-minute alerts using Python and the Twitter API Advanced Search endpoint enables brand monitoring, competitor analysis, hashtag tracking, and crisis management.
## Key points
- Tracks Twitter account activity for brand monitoring or competitor analysis using Python and the Twitter API Advanced Search endpoint.
- Tracks competitors' promotions as a core use case for 10-minute monitoring.
- Monitors brand mentions in real-time for timely awareness.
- Tracks event-specific hashtags to follow event activity.
- Gets alerts for crisis management from monitored account activity.
- Uses 10-minute time windows (`timedelta(minutes=10)`) converted to Unix timestamp (`since`) for fresh-data polling.
- Queries `https://api.twitterapi.io/twitter/tweet/advanced_search` with `from:target_username since_time:{since}`, `queryType: Latest`, and `include: nativeretweets`, paginating via `has_next_page` / `next_cursor`.

## The argument in five moves
1. Start from the monitoring need: brands, competitors, hashtags, and crises require timely awareness of a target account's latest tweets.
2. Fix a 10-minute polling window (`datetime.now()` minus `timedelta(minutes=10)`, converted to Unix `since`) to keep data fresh while staying API-compliant.
3. Query the Twitter API Advanced Search endpoint with `from:target_username since_time:{since}`, `queryType: Latest`, and native retweets included.
4. Paginate through all fresh results via `has_next_page` / `next_cursor` so no tweets in the window are missed.
5. Harden the loop with reply filtering, `sleep(590)` timing, CSV/SQLite storage, and rate-limit error handling for reliable ongoing alerts.
