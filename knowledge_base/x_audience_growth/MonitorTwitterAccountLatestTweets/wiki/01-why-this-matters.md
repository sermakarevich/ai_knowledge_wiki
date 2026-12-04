[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Why This Matters
**In one sentence:** Monitoring a Twitter account's latest tweets on 10-minute alerts using Python and the Twitter API Advanced Search endpoint enables brand monitoring, competitor analysis, hashtag tracking, and crisis management.
## Key points
- Tracks Twitter account activity for brand monitoring or competitor analysis using Python and the Twitter API Advanced Search endpoint.
- Tracks competitors' promotions as a core use case for 10-minute monitoring.
- Monitors brand mentions in real-time for timely awareness.
- Tracks event-specific hashtags to follow event activity.
- Gets alerts for crisis management from monitored account activity.
- Uses 10-minute time windows (`timedelta(minutes=10)`) converted to Unix timestamp (`since`) for fresh-data polling.
- Queries `https://api.twitterapi.io/twitter/tweet/advanced_search` with `from:target_username since_time:{since}`, `queryType: Latest`, and `include: nativeretweets`, paginating via `has_next_page` / `next_cursor`.
---
## Why This Matters
**Covers:** Why 10-minute Twitter monitoring matters: brand, competitor, and crisis use cases

- Perfect for tracking competitors' promotions
- Monitor brand mentions in real-time
- Track event-specific hashtags
- Get alerts for crisis management

## Step-by-Step Implementation
**Covers:** Set Up Time Windows; Configure API Request; Handle Pagination

| Step | Mechanism / exact value |
|---|---|
| Set Up Time Windows | `now = datetime.now()`; `ten_mins_ago = now - timedelta(minutes=10)`; `since = int(ten_mins_ago.timestamp())` |
| Configure API Request | `url = "https://api.twitterapi.io/twitter/tweet/advanced_search"`, `headers = {"X-API-Key": "YOUR_API_KEY"}`, `params = {"query": f"from:target_username since_time:{since}", "queryType": "Latest", "include": "nativeretweets"}` |
| Handle Pagination | Loop `while has_next_page:` with `requests.get(url, headers=headers, params=params)`, `tweets = data.get('tweets', [])`, `has_next_page = data.get('has_next_page', False)`, `params['cursor'] = data.get('next_cursor')` |

## Pro Tips
**Covers:** Filtering, interval timing, storage, and error handling tips

- Add `-filter:replies` to exclude replies
- Use `sleep(590)` for precise 10-minute intervals
- Store results in CSV/SQLite for historical analysis
- Implement error handling for API rate limits

## Why TwitterAPI.io?
**Covers:** Endpoint benefits and 10-minute interval rationale

- ✅ Native retweet inclusion
- ✅ Precise time window filtering
- ✅ Pagination support
- ✅ High request limits
- Verbatim: "This solution helps developers build reliable Twitter monitoring tools without platform rate limit issues. The 10-minute interval ensures fresh data while maintaining API compliance."
