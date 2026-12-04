> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: X Algorithm 2026: Every Question Answered From the Source Code | Tereza Tizkova | Tereza Tizkova

## Claims vs. evidence
- Claim: follower, like, and impression counts do not appear in the ranking formula. Evidence: strong — digest cites heavy-ranker formula `score = sum(weight_i * probability_i)` over predicted per-user engagement probabilities, with no count variable named.
- Claim: exact config weights (author-replied reply +75, reply/quote ~13.5, profile-click +12, bookmark/dwell +10, retweet +1, like +0.5, mute/block −74, report −369). Evidence: strong — attributed to `scored_tweets_model_weight_*` via `ScoredTweetsParam.scala` line 84, confirmed across 2023 and 2026 releases.
- Claim: MaskNet parallel network outputs per user-tweet probabilities in [0,1]. Evidence: moderate — architecture named but digest gives no layer, training, or evaluation detail to independently verify.
- Claim: 30-minute velocity window compounds reach (`is_replied 30.minutes.count`) with ~7-day Earlybird cluster and ~24-hour meaningful push. Evidence: moderate — feature names and windows are cited, but half-life, refresh cadence, and candidate-batch size (~1,500) are admitted as unpublished or inferred.
- Claim: author-diversity decay halves successive same-author posts (1.0, 0.5, 0.25 floor). Evidence: strong — exact params cited (`decay_factor = 0.5`, `floor = 0.25`) with worked 100 → 50 → 25 example.
- Claim: threads rank as one content unit and escape diversity decay, but weak later tweets de-rank the whole thread. Evidence: weak — digest states the rule and prescription (front-load first 2–3 tweets) without any cited variable, threshold, or aggregation formula.
- Claim: quote tweets outweigh plain retweets ~13x at equal probability. Evidence: strong as arithmetic (13.5 × 0.1 vs 1.0 × 0.1) conditional on the weight table holding; weak as behavioral prediction since equal-probability assumption rarely holds.
- Claim: dwell/bookmark (+10) and profile-click engagement (+12) beat likes ~20–24x. Evidence: moderate — weights cited but no dwell-threshold validation or click-quality definition in digest.
- Claim: posting cadence guidance (mix of 1 substantial + 2–3 lighter posts; ~15–20 min apart shares a batch, 4+ hours apart escapes it). Evidence: weak — spacing inference explicitly flagged as design reading, not a named variable.
- Claim: personalized per-user scoring (Rust tweet scores differently per viewer). Evidence: moderate — consistent with MaskNet user-tweet pair framing, but no user-feature list or calibration data shown.

## Genuinely new vs. repackaged
- Genuinely new: quantified weight ladder with worked example (1% author-replied reply at 0.75 beats 40% like at 0.20) — turns vague "engagement matters" advice into allocatable arithmetic.
- Genuinely new: diversity-decay math as a spacing rule — 3–4 mixed posts/day is fine, same-day announcement bursts self-cannibalize at quarter strength beyond post three.
- Genuinely new: velocity operationalized as "post only when you can reply 30–60 min" — replaces generic best-time-to-post tables with audience-awake plus author-present logic.
- Repackaged: "conversation over likes," "reply fast," "front-load threads," and "don't post at 2am" are familiar creator maxims now backfilled with config numbers.
- Repackaged: time-decay and per-user day/hour patterns (`user_request_context_aggregate`, `time_since_tweet_creation`) restate standard recency-plus-personalization decay found in every feed ranker.
- Genuinely new: bookmark/dwell parity (+10 each) reframes saves and 2-minute reads as first-class ranking assets, not vanity extras — justifies explicit save/read CTA design.
- Genuinely new: catastrophic-negative framing (−74 mute/block, −369 report) quantifies why polarizing bait is negative-EV even when it earns replies.
- Repackaged: quote-over-repost distinction echoes long-standing "add commentary" advice, now with a 13x multiplier attached.

## Weaknesses and blind spots
- Two-question scope: digest covers only reach formula and threads, so filtering, trust/safety demotion, ads-vs-organic mixing, video/graph signals, and Grok-era changes are absent.
- No uncertainty on weights: fixed config values are presented as durable truth, yet configs are the easiest thing for X to tune without changing code structure.
- Missing base rates: weights without predicted-probability distributions mislead — a 150x weight on a 0.001-probability event may still lose to a common like in practice.
- Unpublished mechanics treated as guidance: refresh cadence, candidate-window overlap, and "4+ hours apart avoids same batch" are inference, not code, but read like rules.
- Thread de-ranking is underspecified: no formula for how later-tweet engagement aggregates to thread score, nor what "significantly less" means quantitatively.
- Negative-signal asymmetry unexamined: −74 and −369 dwarf positive weights, yet there is no guidance on false-positive risk, borderline content, or recovery after a mute/report spike.
- No counterfactual or experiment: all evidence is code-reading, with no A/B test, account-level before/after, or holdout showing the prescriptions actually move reach.
- Personalization gap: per-user probabilities mean the same post scores differently per viewer, yet all prescriptions are written as if one global score applies to the author.
- Gaming risk ignored: reply-bait and author-reply loops that the weights reward are exactly what spam/abuse classifiers punish, but the digest never reconciles the two forces.
- Cold-start silence: no treatment of new or small accounts with thin 30-minute velocity history — the feedback-loop framing implies rich-get-richer without a stated escape path.
- Format blindness: text, image, video, and link posts likely carry different dwell/report priors, but weights are discussed as format-neutral.

## Applicability
- Directly applicable to anyone growing a technical audience on X: prioritize reply-bait structure, 30-minute reply staffing, quote-tweetable takes, and front-loaded threads over like-chasing or burst announcements.
- Partially applicable as a recommender-systems case study: weighted multi-objective scoring, velocity features, and diversity decay are transferable patterns for any feed or agent-curated surface.
- Not applicable as a general growth playbook beyond X: weights, windows, and decay constants are platform-specific and do not transfer to LinkedIn, newsletters, or SEO.
- **Relevance to my work**
  - AI/ML engineering: useful reference design for multi-head engagement prediction (MaskNet) with fixed business-rule weights on top — separates learned probabilities from tunable policy, a pattern worth copying in ranking prototypes.
  - Agentic systems: velocity-plus-decay loop is a template for agent attention scheduling — boost items with fast early interaction, decay stale candidates, and enforce author/source diversity so one producer cannot flood a batch.
  - Elisity data platform: thread-as-one-unit plus diversity floor suggests how to group related telemetry/alerts into a single rankable unit while capping same-source dominance in operator feeds and digest surfaces.
  - AI/ML engineering: Earlybird (~7-day realtime index) plus decayed-count features is a cheap velocity-signal pattern for prototypes before building full streaming infra.
  - Agentic systems: author-reply-back (+75) models human-in-the-loop confirmation as the strongest quality signal — agents should similarly uprank threads where the originator re-engages.
  - Elisity data platform: 30-minute aggregation windows plus per-user hour/day patterns argue for time-aware notification ranking (alert when the operator acts, not fixed morning digests).

## What this changes
- Stops optimizing follower count and like totals as goals; they are outputs, not inputs, under this model.
- Reallocates effort from polishing standalone posts to engineering the first 30 minutes: audience-awake timing plus guaranteed author reply presence.
- Replaces volume bursts with paced slates: one substantial post plus 2–3 reply/quote interactions beats four announcements in one batch at 0.25 strength.
- Elevates quote-tweet and reply-back design as the highest-leverage unit of work, demotes plain reposts and passive likes to near-noise.
- Treats threads as exempt from spacing penalties but stricter on quality control: ship only threads whose first 2–3 posts stand alone.
- Adds a do-no-harm constraint: anything likely to earn mute, block, show-less, or report is mathematically worse than posting nothing.
- Changes thread QA bar: every thread needs a standalone hook in tweet one and a second payoff by tweet three, or it risks dragging the unit down.
- Changes measurement: track replies-per-post, author-replied rate, bookmarks, and profile-click-through rather than likes and follower deltas.
- Changes scheduling: calendar slots matter less than staffing the reply window — a good post at a staffed hour beats a great post at an unstaffed one.

## Verdict
- The weight table and decay math are the strongest code-grounded creator guidance available in this digest, but the narrow two-topic scope, missing distributions, and tunable-config risk cap how literally to take the numbers.
- Use it as a directional betting guide (conversation first, velocity staffed, volume spaced, threads front-loaded) rather than a precise scoring calculator.
- Biggest open question is durability: if X retunes the six cited weights or the 30-minute window, the tactics survive but the arithmetic does not — recheck against the next code release before hard-coding anything.
- Trial protocol: pick one content pillar, post at audience-awake hours with 60-minute reply coverage, space announcements across days, and compare reply/bookmark rate vs. baseline before scaling.
- Verdict: **trial** — run the reply-velocity, spacing, and thread front-loading playbook as a 30-day experiment with reach-per-post tracked, without rebuilding wider strategy around the exact constants.
