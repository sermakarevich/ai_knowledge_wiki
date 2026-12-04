---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: 📌 How to Monitor a Twitter Account's Latest Tweets with Python (10-Minute Alerts) - DEV CommunityNavigation menuSearchSearchCloseMore...Copy link

### Q1. What four monitoring use cases justify 10-minute Twitter account alerts?
> [!tip]- Answer
> The guide names tracking competitors' promotions, monitoring brand mentions in real time, tracking event-specific hashtags, and getting alerts for crisis management. Each case needs timely awareness of a target account's latest tweets rather than manual refreshing. See [[wiki/01-why-this-matters|Why This Matters]].

### Q2. How is the 10-minute polling window constructed in Python?
> [!tip]- Answer
> The script takes `now = datetime.now()`, subtracts `timedelta(minutes=10)` to get `ten_mins_ago`, and converts it with `int(ten_mins_ago.timestamp())` into a Unix `since` value. That timestamp bounds each poll to only the freshest tweets while keeping the loop API-compliant. See [[wiki/01-why-this-matters|Why This Matters]].

### Q3. What exact API request queries the target account's fresh tweets?
> [!tip]- Answer
> It calls `https://api.twitterapi.io/twitter/tweet/advanced_search` with an `X-API-Key` header and params `query=f"from:target_username since_time:{since}"`, `queryType="Latest"`, and `include="nativeretweets"`. The `from:` plus `since_time` filter scopes results to one account's recent posts, with native retweets included. See [[wiki/01-why-this-matters|Why This Matters]].

### Q4. How does the pagination loop guarantee no tweets in the window are missed?
> [!tip]- Answer
> The code loops `while has_next_page:`, fetching with `requests.get`, reading `tweets = data.get('tweets', [])`, then advancing via `params['cursor'] = data.get('next_cursor')`. It stops only when `has_next_page` is False, so bursts spanning multiple pages are fully collected. See [[wiki/01-why-this-matters|Why This Matters]].

### Q5. How do reply filtering and sleep timing keep the polling loop clean and on cadence?
> [!tip]- Answer
> Adding `-filter:replies` to the query excludes replies for a cleaner signal focused on original posts. Using `sleep(590)` instead of a full 600 seconds holds a precise 10-minute cadence by leaving room for request time. See [[wiki/01-why-this-matters|Why This Matters]].

### Q6. Why does the guide recommend TwitterAPI.io, and how are results preserved?
> [!tip]- Answer
> TwitterAPI.io is recommended for native retweet inclusion, precise time-window filtering, pagination support, and high request limits that avoid platform rate-limit issues. Results should be stored in CSV or SQLite for historical analysis, with error handling added for rate limits. See [[wiki/01-why-this-matters|Why This Matters]].

### Q7. A small brand team can only run one monitor: a 10-minute poller on a rival's account or manual daily checks of mentions and hashtags — which should they choose and why?
> [!tip]- Answer
> They should run the automated 10-minute poller on the rival's account, because it surfaces competitor promotions and crisis signals while fresh enough to act on, without manual refreshing or rate-limit trouble. Daily manual checks miss intraday launches and delay crisis response, while the poller's steady cadence plus CSV/SQLite history compounds into usable trend data. See [[wiki/01-why-this-matters|Why This Matters]].
