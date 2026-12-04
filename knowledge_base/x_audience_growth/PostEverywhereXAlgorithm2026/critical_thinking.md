> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: How the Twitter/X Algorithm Works in 2026 (Source Code)

## Claims vs. evidence
- Pipeline claim: three stages narrow ~500M daily tweets to 1,500 candidates,
  then neural ranking plus heuristics, at ~5B decisions/day.
  Evidence: strong. Product Mixer, Real Graph, and SimClusters appear
  in both the 2023 release and the Jan 2026 xAI release.
- Weights claim: author-engaged reply +75 (150x a like at +0.5),
  reply +13.5, profile-click +12, bookmark/dwell +10, retweet +1.
  Evidence: moderate. Weights are code-grounded, but the digest cites two
  inconsistent formulas (probability × weight vs. Likes×1 + Retweets×20)
  without saying which ships in Phoenix/Grok.
- Sourcing claim: 50% in-network / 50% out-of-network, with SimClusters
  (145K clusters) driving ~85% of out-of-network.
  Evidence: moderate. Ratios trace to 2023 code; whether Grok/Phoenix
  preserved them after Musk's "delete all heuristics" pledge is untested.
- Premium claim: ~10x reach (600+ vs. <100 impressions), 4x in-network
  and 2x out-of-network boosts, TweepCred +4 to +16 points.
  Evidence: moderate. Multipliers are documented and Buffer's 18.8M-post
  study gives scale, but confounds (account size, niche, paid status)
  are uncontrolled and medians hide variance.
- Format claim: text beats video by 30%, links lose 30–50% (zero median
  for free since Mar 2025), one anecdote of +1,700% from removing a link.
  Evidence: weak-to-moderate. Direction of link suppression is plausible;
  exact magnitudes rest on single A/B anecdotes, not replicated trials.
- Grok claim: "reads every post, watches every video (100M+/day)",
  sentiment rewards constructive tone, promptable feeds, Phoenix model
  (256-dim, 4 heads, 2 layers, ~3GB, May 2026).
  Evidence: mixed. Repo, model card, and stars are checkable; universal
  coverage is marketing and tone→demotion causality is asserted, not measured.

## Genuinely new vs. repackaged
- New: Jan 2026 Rust codebase — Home Mixer, Thunder storage, Phoenix ranker,
  Candidate Pipeline — replacing the older Scala/48M-parameter stack.
- New: downloadable Phoenix weights via Git LFS with `run_pipeline.py`,
  plus exposed ads-blending module and Grox spam/policy classifiers.
- New: behaviour shifts — Grok-sorted Following feed (Nov 2025, toggleable),
  public Communities in For You (Feb 2026), long-form favoured over
  threads (Mar 2026), promptable natural-language feed control.
- Repackaged: the pipeline diagram, TweepCred PageRank gating (<65 → 3 tweets),
  and the +75/+13.5 weight table are 2023 material restated as 2026 insight.
- Repackaged: cadence lore (2–3 posts/day, Tue–Thu 9–3, 71–100 or 240–259
  chars, 4–8-tweet threads) is generic advice retrofitted onto the weights,
  not derived from a 2023→2026 code diff.
- Repackaged: platform-comparison table and myth-busting add framing only;
  the Pinterest cross-reference chunk is empty and should have been cut.

## Weaknesses and blind spots
- Single-vendor synthesis: one marketing blog blends code, Buffer stats,
  and Musk posts with no linked lines/commits and no independent replication.
- False precision: 30%, 40%, 10x, 150x quoted as constants across niches,
  languages, and follower bands, with no intervals or decay curves.
- Unresolved tension: "heuristics deleted in 4–6 weeks" vs. Stage 3
  heuristics still operating; sentiment demotion vs. engagement maximisation
  never formalised into one objective.
- Goodhart risk ignored: a +75 author-reply weight invites reply-bait and
  auto-reply farms; Grox precision/recall and appeal paths are unstated.
- Costs missing: Grok-per-tweet inference at 5B decisions/day, latency
  budget, Thunder memory footprint, and the Dec 2025 EU DSA €120M fine
  implications for "transparency" are unexplored.
- Skewed persona: advice assumes English B2B/tech creator with Premium;
  non-Premium, non-English, news-breaking, and cold-start cases get
  no calibrated guidance.

## Applicability
- Borrow the retrieval → neural rank → guardrail template for two-tower
  candidate generation plus LLM re-rank in our own recommenders.
- Optimise for reply depth, profile visits, and saves — not likes — when
  designing hooks; treat the weights as priors, not laws.
- Treat text-first and link-in-reply as X-specific exploits of a documented
  penalty; expect the ranking to invert on video-first surfaces.
- Price Premium as media spend: free median <100 impressions means X
  without Premium is a test lab, not a distribution channel.
- **Relevance to my work**
  - AI/ML engineering: reuse Real Graph + SimClusters + transformer-ranker
    pattern and TweepCred-style PageRank trust scores with explicit
    block/report/mute negatives.
  - Agentic systems: copy promptable-feed steering ("more tech, less politics")
    for user-controllable ranking; use Phoenix weights and `run_pipeline.py`
    as a local retrieval→rank experiment harness with Grox-like filters.
  - Elisity data platform: port dwell/bookmark-weighted quality and
    conversation-depth metrics to developer content; keep canonical docs
    on-site, post natively, and measure saves and dwell over likes.

## What this changes
- Moves X effort from broadcast volume to thread stewardship: fewer posts,
  disciplined first-hour reply duty, bookmark-grade artefacts.
- Forces a Premium go/no-go: free link posts near zero means pay up
  or use X only to seed conversations that convert elsewhere.
- Makes tone and brand-safety hygiene ranking factors alongside engagement,
  favouring coherent, model-legible, constructive text.
- Justifies one technical spike: run Phoenix locally to verify whether
  SimClusters ratios and weight tables still hold before adopting the playbook.

## Verdict
- A useful exploit map of a pay-to-play, conversation-weighted feed, but
  oversold as source-code truth: magnitudes are soft, 2026 deltas thin,
  and gaming incentives for the top signal unaddressed.
- Practical path: **trial** the reply-depth + text-first + link-in-reply loop
  on one Premium account for 2–4 weeks with holdouts, scoring bookmarks,
  profile clicks, and dwell — then keep or **skip**.
- Overall call: **trial**
