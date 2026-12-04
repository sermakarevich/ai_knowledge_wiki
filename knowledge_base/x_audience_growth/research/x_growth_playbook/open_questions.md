# Open Questions — x_audience_growth (x_growth_playbook)

Seed for next run: each question may become its own sub-topic. No answers here — questions only.
Focus: Sergii, AI/ML engineer writing on X about AI engineering experiments, PoCs and conclusions, growing from scratch — proven 2024–2026 content, reply, influencer-monitoring and automation strategies implementable as af agentic_factory on Temporal workflows, especially an AI pipeline that watches top AI influencers, analyses posts, and generates high-value reply angles; ranked tactics with concrete af sketches (x watch + x tweet parsing, jev scoring, scheduled beads, reply-angle generation prompts).

## 01-content_strategy

1. What exact reply / follow-from-feed / repost / bookmark weight hierarchy should Sergii optimize for in 2026, given the digests disagree on multipliers and warn shipped weights were never published?
   - Why it matters: the whole ranked-tactics deliverable depends on whether to optimize for replies, follows, reposts or dwell; wrong weights mean wrong jev scoring and wrong reply-vs-post tradeoff for a from-scratch AI-engineering account.
   - Sub-topic: 01-content_strategy

2. What is the true format hierarchy for a technical AI-engineering audience in 2026 — text-only, thread, image/code-screenshot, or native video — given the digests report directly conflicting claims (text beats video by 30% vs. video 10x text vs. visuals 2x)?
   - Why it matters: Sergii writes PoCs/experiments/conclusions; format choice decides production cost and reach, and an af pipeline must know what to generate (threads vs. singles vs. video scripts).
   - Sub-topic: 01-content_strategy

3. What is the real link penalty for technical posts (code, GitHub, papers) and does the link-in-first-reply workaround fully recover reach in 2026?
   - Why it matters: Sergii's value is proof-led posts with code/paper links; if links suppress 30–80% or the penalty is myth, the af posting workflow (opener + self-reply plug) must be designed differently.
   - Sub-topic: 01-content_strategy

4. What operable posting cadence converts fastest from zero for a niche technical account — 1/day + 50 replies, 2–3/day, or 3–5/day — and how does author-diversity decay punish burst posting in one viewer session?
   - Why it matters: cadence sets the Temporal schedule (scheduled beads) and daily budget; over-posting from scratch risks diversity-decay suppression instead of compounding.
   - Sub-topic: 01-content_strategy

5. How do the sub-1K trust filters (reply-spam VLM screen, MediumRisk default, missing face-pile badge) concretely constrain Sergii's first 60–120 days, and what passing behaviors clear them fastest?
   - Why it matters: Sergii starts from scratch; the playbook must sequence proof posts, replies and Premium decisions around these gates or early effort is silently throttled.
   - Sub-topic: 01-content_strategy

6. Is X Premium worth paying for a from-scratch AI-engineering account in 2026, given reported 2–10x reach lifts but warnings it cannot rescue poor content?
   - Why it matters: small fixed cost vs. uncertain lift; decides whether af implementation assumes Premium API/reach baselines or organic-only growth math.
   - Sub-topic: 01-content_strategy

## 02-reply_growth

7. What reply target list should Sergii build for the AI-engineering niche — how many accounts, what follower-size multiple (2–10x vs. 5–20x vs. 50K+), and how to exclude mega-accounts and low-yield threads (e.g. under-20-replies filter)?
   - Why it matters: the influencer-watch pipeline needs a concrete seed list; wrong sizing means replies drown in crowded threads or borrow no distribution.
   - Sub-topic: 02-reply_growth

8. What is the true speed window for reply visibility in 2026 — top placement within 5 min, still good at 5–15 min, skip after 30 min vs. 2 hours — and what polling + notification latency can an af Temporal workflow actually sustain?
   - Why it matters: the 5-minute ideal dictates x watch polling tiers (1–5 min vs. 10–30 min) and whether scheduled beads can hit top-5 placement for AI influencers.
   - Sub-topic: 02-reply_growth

9. Which reply archetypes (insight add, data/counter-example, lived PoC result, sharp question, respectful disagree, amplify + extend, resource) convert best to profile visits/follows for technical audiences, and what length/tone template should reply-angle prompts enforce?
   - Why it matters: reply-angle generation prompts are the core AI value-add; without ranked archetypes the LLM produces generic praise that the digests say fails.
   - Sub-topic: 02-reply_growth

10. What daily reply volume is both effective and safe in 2026 — 10–20 steady, up to 30–50 push, hard ceiling ~50 — and at what follower threshold should Sergii flip from outbound replying to inbound (1K–5K vs. 10K)?
    - Why it matters: volume sets Temporal workflow concurrency, human review load (30–60 min vs. 1–2 hrs/day), and suspension risk; exit point decides when to reallocate beads from replies to originals.
    - Sub-topic: 02-reply_growth

11. When should Sergii use quote tweets instead of nested replies for AI-influencer posts, at what cadence (3–8/week?) and freshness window (<4h?), given claims of 2–3x more profile visits as first-class posts?
    - Why it matters: quotes are owned content with dual-audience reach but higher production cost; the af pipeline must decide per-opportunity: draft reply angle vs. draft quote with proof.
    - Sub-topic: 02-reply_growth

## 03-influencer_monitoring

12. How should the time-windowed `from:` polling loop be implemented inside af on Temporal — which endpoint (official X API vs. TwitterAPI.io advanced_search), what queryType/cursor/pagination pattern, and how do `since_time`/`until_time` windows map to x watch + x tweet parsing beads?
    - Why it matters: the digest shows only a vendor-coupled Python `requests` demo; Sergii needs a concrete af sketch with workflow/activity boundaries, retries, and dedup.
    - Sub-topic: 03-influencer_monitoring

13. What tiered check frequency and cost model holds for watching ~15–100 top AI influencers — 1–5 min priority vs. 10–30 min regular — given the worked $0.00015/tweet math ($1.56/mo at 5-min vs. $0.48/mo at 30-min)?
    - Why it matters: freshness vs. spend is the central ops tradeoff; batching and activity-aware windows directly set Temporal cron costs and API bills at scale.
    - Sub-topic: 03-influencer_monitoring

14. What noise filtering turns raw influencer posts into reply-worthy opportunities — `-filter:replies`, `include:nativeretweets`, engagement thresholds, plus AI accept/reject — and what prompt/rubric should the af jev-scoring bead use?
    - Why it matters: without a scored filter Sergii drowns in low-yield posts; jev scoring is the named af component with no definition yet in the digests.
    - Sub-topic: 03-influencer_monitoring

15. Build vs. buy: can af replace Syften/Twilert-style alert specialists (98/82 X Monitoring Scores) with native-syntax queries + Slack/webhook delivery, given X data-access/pricing volatility and the vendor-authored ranking bias?
    - Why it matters: decides whether to build the watch loop in agentic_factory or pay $10–70/mo per tool, and how to route alerts into beads fast enough for the 5-minute reply window.
    - Sub-topic: 03-influencer_monitoring

## 04-analytics_automation

16. Which early-velocity analytics (first 30–60 min replies, author-engaged exchanges, profile clicks, bookmarks, dwell/half-life ~6h) should Sergii track to steer content, and what thresholds trigger expand vs. kill vs. repost-as-evergreen?
    - Why it matters: measurement closes the loop from posting to next prompt; without reply-weighted analytics the af pipeline optimizes likes instead of follows.
    - Sub-topic: 04-analytics_automation

17. How should safe broadcast automation be wired in af — OpenTweet routing ($11.99/mo) vs. official X API ($100/mo Basic) vs. LangChain/CrewAI/n8n stacks — with 2–4 weeks draft-review, 2–5 posts/day, 20/day cap, and scheduling/bulk semantics on Temporal?
    - Why it matters: plumbing choice fixes cost, rate-limit handling, and how scheduled beads publish without tripping automation bans.
    - Sub-topic: 04-analytics_automation

## 05-af_reply_workflows

18. Given the February 2026 mention-first API reply restriction (apps can only reply when mentioned/quote-posted first) plus broken Hypefury/Tweet Hunter/Typefully/Buffer/n8n/Zapier reply paths, what can an af Temporal workflow legally automate — watch, parse, score, draft — and what must stay human-posted?
    - Why it matters: this single restriction decides the entire af architecture: AI drafting assistant (human posts each draft) vs. any direct auto-reply, and whether x watch + x tweet parsing outputs are drafts or live posts.
    - Sub-topic: 05-af_reply_workflows

19. What is the safe operating envelope for Sergii's own account in 2026 — is 20–50/day with irregular human-like timing, varied voice-matched phrasing, and niche-relevant targeting actually suspension-safe, or vendor calibration with no policy backing?
    - Why it matters: the 20–50 band is the most load-bearing safety claim and rests on Fireply vendor blogs alone; getting it wrong risks Sergii's account in the March-2026-enforcement regime.
    - Sub-topic: 05-af_reply_workflows

20. How should contributor-system architecture, voice matching, and behavioral plausibility (jittered intervals, no seconds-apart actions, no templates/mass-likes) be expressed as Temporal workflow constraints, and what reply-angle generation prompt guarantees per-conversation novelty in Sergii's PoC voice?
    - Why it matters: the digest names the concepts but gives no implementation sketch; Sergii needs concrete workflow rules + prompts so automation reads as plausible participation, not robotic spam, while Grok rewards long-form dwell.
    - Sub-topic: 05-af_reply_workflows
