# Agreements — x_growth_playbook

Scope: claims supported by **two or more independent sources** among the
`topics/*/digest.md` digests and the `[[<folder>/summary|...]]` summaries they link.
Same-publisher pairs (Conbersa + Conbersa, OpenTweet + OpenTweet,
Fireply + Fireply) are **not** counted as two sources.
Exact numbers, causal magnitudes, and mechanisms the digests flag as contested
are reported only as ranges/orderings, not as agreed values.
Ordered strongest → weakest.

## Replies and author-engaged conversation outweigh likes by an order of magnitude

Backed by:
[[research_topics/x_audience_growth/HowToGrowYourFollowersOnXTwitterWhatsActuallyWorkingIn2026/summary|Mann 2026]],
[[research_topics/x_audience_growth/ConbersaXGrowthFromZero/summary|Conbersa Zero]],
[[research_topics/x_audience_growth/XAlgorithm2026/summary|Postory Algorithm]],
[[research_topics/x_audience_growth/TeractXAlgorithm2026/summary|Teract]],
[[research_topics/x_audience_growth/PostEverywhereXAlgorithm2026/summary|PostEverywhere]],
[[research_topics/x_audience_growth/XTwitterAlgorithmRankingFactorsGrowthTips/summary|SocialPilot]],
[[research_topics/x_audience_growth/OpenTweetXAlgorithm2026/summary|X Algorithm 2026]],
[[research_topics/x_audience_growth/TwitterXReplyStrategyRepliesGrowAccountsFaster/summary|Postory Reply]],
[[research_topics/x_audience_growth/ReplyGuyStrategy2026/summary|Teract 2026]].

Strength: strongest joint evidence in the set. Three independent code-grounded
audits (Postory May-2026 xAI release: Phoenix Ranker, `weighted_scorer.rs`,
`reply_ranking.py` 0–3 scale, follow > author-engaged reply > like floor;
PostEverywhere Product-Mixer/TweepCred audit; OpenTweet Grok-pipeline writeup),
two large-sample reverse-engineering analyses (Teract 10K tweets / 500 accounts;
PostEverywhere/Buffer 18.8M posts), one stability check (SocialPilot Sep 2026),
plus convergent practitioner playbooks (Mann, Conbersa). All measure the same
ordering question — which action predicts distribution — and agree on sign and
order: follow-from-feed first, then author-engaged replies / replies / reposts /
profile and conversation clicks / shares / bookmarks / dwell, with likes at the floor.

Condition: agreement holds on **ordering and sign only**. Exact multipliers are
explicitly contested (replies 13.5x vs 27x, retweet 20x vs 1.0, bookmark 10–12x,
author-engaged +75) and Postory warns shipped weights were absent
(`crate::params` missing), so no single ratio is agreed.

## Cold-start growth is reply-led: borrow attention, don't broadcast into the void

Backed by:
[[research_topics/x_audience_growth/HowToGrowOnXFromZeroFollowers/summary|Conbersa Learn]],
[[research_topics/x_audience_growth/ConbersaXGrowthFromZero/summary|Conbersa Zero]],
[[research_topics/x_audience_growth/CompleteGuideGrowingTo100KFollowersX2024/summary|Yang 2024]],
[[research_topics/x_audience_growth/HowToGrowAViralXTwitterBrand/summary|Viral Brand Video]],
[[research_topics/x_audience_growth/TwitterXReplyStrategyRepliesGrowAccountsFaster/summary|Postory Reply]],
[[research_topics/x_audience_growth/ReplyGuyStrategy2026/summary|Teract 2026]],
[[research_topics/x_audience_growth/ReplyGuyMethod/summary|IndieRadar]],
[[research_topics/x_audience_growth/XReplyGuyStrategy/summary|Startup Spells]],
[[research_topics/x_audience_growth/HowToGrowYourFollowersOnXTwitterWhatsActuallyWorkingIn2026/summary|Mann 2026]].

Strength: very strong by convergence across eras, publishers, and settings:
2024 time-spent/video model (Yang 0→129K), 2024 viral-brand blueprint
(Dream-100 + lead magnets), 2026 Grok-era playbooks (Mann, Conbersa, Postory,
Teract), and four reply-method guides with account-tracking claims (500+
accounts dose-response; 84% of 300 sub-1K→10K+ accounts reply-primary; 50
replies/day → 550K impressions/4 weeks; 500→3,000 in 2 months; 800→15,000 in
4 months). All frame the same problem — zero-follower posts get ~10 views —
and the same solution: more replies than posts until inbound arrives.

Condition: holds **from zero to roughly the first 1K followers** (exit-point
estimates differ: ~1K–5K vs ~10K), in an active niche with larger accounts to
orbit, with bio + pinned post ready to convert. Magnitudes are directional
ceilings under good execution, not guarantees; cases lack controls.

## Winning replies are early, short, specific, and additive — no generic praise or self-promo links

Backed by:
[[research_topics/x_audience_growth/TwitterXReplyStrategyRepliesGrowAccountsFaster/summary|Postory Reply]],
[[research_topics/x_audience_growth/ReplyGuyStrategy2026/summary|Teract 2026]],
[[research_topics/x_audience_growth/ReplyGuyMethod/summary|IndieRadar]],
[[research_topics/x_audience_growth/XReplyGuyStrategy/summary|Startup Spells]],
[[research_topics/x_audience_growth/UltimateReplyGuyStrategyForX/summary|Onchain Freedom]],
[[research_topics/x_audience_growth/HowToGrowOnXFromZeroFollowers/summary|Conbersa Learn]],
[[research_topics/x_audience_growth/CompleteGuideGrowingTo100KFollowersX2024/summary|Yang 2024]].

Strength: strong operational convergence. Six reply guides plus two
content-strategy playbooks independently list the same reply menu (data point,
lived experience, sharp question, insight, respectful counterpoint,
amplification, resource) at 1–3 sentences, the same bans (emoji-only, "great
post", bait-y self-promo/product links except when directly relevant), the same
notification setup (private X List + bell + push), and the same timing rule
(reply in the first 5–15 minutes; skip posts older than ~30 min–2 h). This is
the most directly actionable agreement; numbers disagree but the craft rules do not.

Condition: holds **for replies to substantive niche posts with unsaturated
reply sections** (e.g. mid-tier accounts, under ~20 replies), where earliness
earns top-of-thread placement. Exact cutoffs (5 vs 15 vs 30 min; 2–10x vs
5–20x vs 50K+ target sizing; 10–20/day vs up to 30–50/day) are contested and
not part of this agreement.

## First-30-minute engagement velocity gates expansion

Backed by:
[[research_topics/x_audience_growth/HowToGrowYourFollowersOnXTwitterWhatsActuallyWorkingIn2026/summary|Mann 2026]],
[[research_topics/x_audience_growth/ConbersaXGrowthFromZero/summary|Conbersa Zero]],
[[research_topics/x_audience_growth/TeractXAlgorithm2026/summary|Teract]],
[[research_topics/x_audience_growth/XAlgorithm2026/summary|Postory Algorithm]],
[[research_topics/x_audience_growth/OpenTweetXAlgorithm2026/summary|X Algorithm 2026]],
[[research_topics/x_audience_growth/XTwitterAlgorithmRankingFactorsGrowthTips/summary|SocialPilot]].

Strength: strong multi-publisher agreement across code audit (Postory),
reverse-engineering with tweet testing (Teract thresholds ~3+ / 10+ / 50+;
OpenTweet 5–15% follower test slice then For You expand-or-suppress), and
playbooks (Mann, Conbersa). All measure the same gate — early reply-heavy
engagement deciding out-of-network expansion — and agree velocity plus replying
to early engagers within minutes/first hour sustains it.

Condition: holds **in the first 15–60 minutes under Grok-era ranking, for
conversation-sparking posts**. Threshold counts and the "1000x master switch"
framing are contested; Postory notes transformer content-reading shrinks the
old pod-driven early-boost premium, so velocity is necessary but not
sufficient and pod/burst gaming no longer translates.

## Links belong in a self-reply, hashtags at most 0–2

Backed by:
[[research_topics/x_audience_growth/TeractXAlgorithm2026/summary|Teract]],
[[research_topics/x_audience_growth/PostEverywhereXAlgorithm2026/summary|PostEverywhere]],
[[research_topics/x_audience_growth/XTwitterAlgorithmRankingFactorsGrowthTips/summary|SocialPilot]],
[[research_topics/x_audience_growth/HowToGrowYourFollowersOnXTwitterWhatsActuallyWorkingIn2026/summary|Mann 2026]],
[[research_topics/x_audience_growth/OpenTweetXAlgorithm2026/summary|X Algorithm 2026]],
[[research_topics/x_audience_growth/CompleteGuideGrowingTo100KFollowersX2024/summary|Yang 2024]].

Strength: moderately strong practice convergence across algorithm explainers
and playbooks: 0–1 hashtags normally (2 only for live event/brand tags; 3+
spam-filtered), external links out of the opener into the first reply or second
thread post, short Hook-Value-CTA skimmable packaging. Publishers measured
different things (Teract tests, Buffer 18.8M-post benchmarks, SocialPilot
stability notes, practitioner rules), but converge on the same packaging rule.

Condition: agreement is on the **practice only, for standard posts**. Penalty
magnitude (−50% vs −80% vs 30–50%) and mechanism are contested — Postory finds
no hard-coded link penalty in the open code (Click scored positively) — so no
suppression figure is agreed. Native-video/image/thread preferences layered on
top of this rule also conflict and are excluded here.

## Profiles must convert visits in seconds around 2–3 niche topics

Backed by:
[[research_topics/x_audience_growth/HowToGrowOnXFromZeroFollowers/summary|Conbersa Learn]],
[[research_topics/x_audience_growth/CompleteGuideGrowingTo100KFollowersX2024/summary|Yang 2024]],
[[research_topics/x_audience_growth/HowToGrowAViralXTwitterBrand/summary|Viral Brand Video]],
[[research_topics/x_audience_growth/XAlgorithm2026/summary|Postory Algorithm]],
[[research_topics/x_audience_growth/PostEverywhereXAlgorithm2026/summary|PostEverywhere]].

Strength: moderate, practitioner-grade but highly convergent: face headshot
(not logo), offer-led 1500x500 banner, 160-char niche bio (who helped + follow
value), pinned best post, website link; commit to 1–3 topics of genuine
expertise; profile-view-to-follower conversion as the steering metric. Yang
(time-spent model, 0→129K), Conbersa Learn (storefront checklist), the viral
video (trust storefront + avatar reverse-engineering), and the code-grounded
guides (bio/pinned as ranking inputs for profile-click and follow-from-feed)
arrive at the same checklist from different settings.

Condition: holds **as the landing page for reply-borrowed traffic** — i.e.
once early replies send profile clicks. No source measures conversion
lift experimentally; timelines tied to it are directional.

## Sustainable cadence is a few spaced posts per day plus threads, proof, and build-in-public

Backed by:
[[research_topics/x_audience_growth/HowToGrowYourFollowersOnXTwitterWhatsActuallyWorkingIn2026/summary|Mann 2026]],
[[research_topics/x_audience_growth/HowToGrowOnXFromZeroFollowers/summary|Conbersa Learn]],
[[research_topics/x_audience_growth/XAlgorithm2026/summary|Postory Algorithm]],
[[research_topics/x_audience_growth/PostEverywhereXAlgorithm2026/summary|PostEverywhere]],
[[research_topics/x_audience_growth/OpenTweetXAlgorithm2026/summary|X Algorithm 2026]],
[[research_topics/x_audience_growth/HowToGrowAViralXTwitterBrand/summary|Viral Brand Video]],
[[research_topics/x_audience_growth/ConbersaXGrowthFromZero/summary|Conbersa Zero]].

Strength: moderate. Independent publishers converge on 2–5 spaced posts/day
(2–3/day PostEverywhere; 3–5/day Mann, Conbersa Learn, Postory; 2–5/day
OpenTweet and the viral video), batch creation + scheduling, 4–10-tweet
hook-led threads, weekly proof posts (dashboards, small honest numbers,
demos), and build-in-public updates as the highest-leverage formats, with
replying to own comments in the first 15–60 min. They measure different
outcomes (engagement multiples, impression timelines, case growth), but the
cadence band overlaps.

Condition: holds **as a steady spaced routine (30–60+ min apart, across
sessions to avoid author-diversity decay), not bursts**; from zero the agreed
variant is ~1 exceptional post/day + heavy replies, scaling to 3–5/day after
~1K followers. Pure volume without per-post engagement is penalized; exact
posts/day optima and format hierarchies (video vs text) are contested.

## Constructive tone is distributed wider than outrage bait under Grok sentiment scoring

Backed by:
[[research_topics/x_audience_growth/HowToGrowYourFollowersOnXTwitterWhatsActuallyWorkingIn2026/summary|Mann 2026]],
[[research_topics/x_audience_growth/ConbersaXGrowthFromZero/summary|Conbersa Zero]],
[[research_topics/x_audience_growth/PostEverywhereXAlgorithm2026/summary|PostEverywhere]],
[[research_topics/x_audience_growth/OpenTweetXAlgorithm2026/summary|X Algorithm 2026]].

Strength: moderate-weak. Four independent publishers (one practitioner guide,
one startup playbook, two code-synthesis explainers) describe the same January
2026 mechanism — Grok sentiment-scores every post and throttles
combative/rage-bait even when it earns clicks — and prescribe the same
alternative: constructive framing plus principled-but-honest disagreement.
None shows the classifier or an experimental lift; evidence is reported
behavior plus playbook inference, not a shared measurement.

Condition: holds **for distribution breadth under Grok-era ranking**; it does
not claim outrage never gets clicks, only that it is throttled relative to
constructive conversation. Principled disagreement and strong opinions that
invite discussion still count as constructive in these sources.

## Quote tweets complement replies for standalone, longer value

Backed by:
[[research_topics/x_audience_growth/XQuoteTweetStrategyThatOutranksReplying/summary|Postory Quote]],
[[research_topics/x_audience_growth/ReplyGuyStrategy2026/summary|Teract 2026]],
[[research_topics/x_audience_growth/CompleteGuideGrowingTo100KFollowersX2024/summary|Yang 2024]],
[[research_topics/x_audience_growth/HowToGrowOnXFromZeroFollowers/summary|Conbersa Learn]].

Strength: weak-moderate, practitioner-grade with no shared experiment.
Postory Quote (dual-audience owned-media logic, five formats: Add Value,
Respectful Disagree, Translate, Proof, Evolved Take, 3–8/week on fresh
<4 h posts) and Teract Reply (quotes for 200+-word additions instead of thread
replies) agree quotes are the overflow format for full standalone perspective
while plain replies stay for short conversational points; Yang (quote-tweet
top creators with added perspective) and Conbersa Learn (~1 quote/week with
commentary) corroborate the cadence and use case.

Condition: holds **only when the quote adds concrete substance usable without
the original, on fresh posts, a few times per week** — not as a replacement
for conversational replies. The 2–3x profile-visit claim is single-source
(Postory via Teract) and not agreed.

## Monitoring works as automated narrow polling with noise control and fast team delivery

Backed by:
[[research_topics/x_audience_growth/HowToMonitorTwitterAccountsForNewTweetsInRealTime/summary|Real-Time Monitor]],
[[research_topics/x_audience_growth/MonitorTwitterAccountLatestTweets/summary|10-Minute Alerts]],
[[research_topics/x_audience_growth/TwitterMonitoringTools/summary|Monitoring Tools]].

Strength: weakest included — usable but vendor-coupled. Two hands-on
implementation guides (TwitterAPI.io team blog; independent DEV author building
on TwitterAPI.io) give the identical loop — `from:{account}` (+
`include:nativeretweets`) bounded by `since_time`/`until_time`, `queryType:
Latest`, `has_next_page`/`next_cursor` pagination, tiered frequency (1–5 min
high-priority, 10–30 min regular, 1–2 h casual), `-filter:replies`, steady
sleep cadence, CSV/SQLite persistence, retries — with worked cost arithmetic
($0.00015/tweet or empty call; ~$1.56/mo at 5-min vs ~$0.48/mo at 30-min in the
worked examples). The Syften buyer's guide corroborates only the principle
from a different setting (13-tool ranking): precise native-syntax queries,
rules-then-AI accept/reject filtering, and fast Slack/email/webhook routing to
per-topic channels beat broad suites for alert-first jobs.

Condition: holds **for time-sensitive account/keyword alerting where freshness
and noise control matter** (competitor launches, influencer posts,
brand/support triage, events, crisis). The loop shape is TwitterAPI.io-specific
and not independently replicated on another API; Syften's league table is
self-ranked (Syften 98, Twilert 82) and must be rechecked on pricing/access.
