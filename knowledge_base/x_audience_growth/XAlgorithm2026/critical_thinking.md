> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: The X Algorithm in 2026: What xAI Just Open-Sourced, and How to Actually Grow on X | Postory
## Claims vs. evidence
- Claim: one Grok-architecture transformer (Phoenix Ranker) predicts ~15 actions per post, combined as Final Score = sum(weight_i x P(action_i)) + NEGATIVE_SCORES_OFFSET. Evidence: strong — grounded in named code (`weighted_scorer.rs`, `home-mixer/`, `phoenix/`, `thunder/`).
- Claim: follows-from-feed dominate; likes sit at the bottom. Evidence: moderate — sign ordering is in the open code, but exact weights live in unshipped `crate::params`, so magnitudes are inferred, not observed.
- Claim: viral ratios such as author-replied reply ~150x like, repost ~20x, bookmark ~10x. Evidence: weak — the digest itself flags these as external reverse-engineered estimates, directional only, not OSS values.
- Claim: six 2023-era tactics each map to a specific filter or decay. Evidence: mixed — diversity decay, `lte_1000` spam bucket, already-seen bloom filter, and no link penalty are code-grounded; the "pods don't translate because the transformer reads content" step is plausible inference, not a demonstrated causal test.
- Claim: this is the "full, runnable For You stack" (187 files, 18,000+ lines) versus the 2023 "partial photo." Evidence: moderate — it quotes the release scope and README ("eliminated every single hand-engineered feature"), but runnable code is not the same as production parity without params, training data, and serving config.
- Claim: ship video above `MIN_VIDEO_DURATION_MS`, conservatively ~60 seconds. Evidence: weak — the gate is real (VQV only fires above threshold) but the constant value is a guess until xAI ships it.
- Claim: new posts face a "prove you're safe" tax, starting at MediumRisk until Grok clears them. Evidence: moderate — the PTOS_CUTOFF_TWEET_ID rule and `brand_safety.rs` labels are named, but clearance latency and reach cost in the first minutes are not measured.
- Claim: burst-posting is crushed by author-diversity decay and self-reposts are no-ops via the already-seen bloom filter. Evidence: moderate — both mechanisms (`author_diversity_scorer.rs` decay formula, one-impression-ever filter) are code-grounded, but "halves the second, crushes the third" reads precise numbers off an undisclosed floor/decay pair.
- Claim: links do not tank reach because no link penalty ships in the open code. Evidence: moderate-as-absence — Click is a positive signal and no penalty path is shown, yet absence in this snapshot does not rule out downstream demotion or behavioral (not coded) underperformance.
- Claim: reply quality is judged on a Grok 0–3 scale with a separate large-account prompt, so "this" and emoji-only replies score near zero. Evidence: moderate — the rubric and prompt split are documented, but prompt text, calibration, and author-engagement pass-through rates are not.
## Genuinely new vs. repackaged
- Genuinely new: single Grok-1 ranker replacing hand-tuned features — no tweepcred scalar, no SimClusters, no explicit topic affinity per the 2026 release notes.
- Genuinely new: Grox as a Python VLM layer over every post for spam, safety, "banger" quality, and reply ranking (`banger_initial_screen.py`, `reply_ranking.py`, `task_spam_detection.py`).
- Genuinely new: the "banger" screen formalism — quality_score 0–1, slop_score, `is_image_editable_by_grok`, pass at >= 0.4 — and the reply 0–3 scale with a separate large-account prompt.
- Genuinely new: structural small-account mechanics — `lte_100/lte_500/lte_1000/gt_1000` reply buckets with dedicated logging/metrics, plus the 1K face-pile badge gate (`VIEWER_FOLLOWERS_THRESHOLD = 1000`).
- Genuinely new: Community Notes as a ranking input (NSFA_COMMUNITY_NOTE in MediumRisk), cold-start MediumRisk-until-cleared rule (PTOS_CUTOFF_TWEET_ID), out-of-network handicap factor, and multimodal v5 media embeddings.
- Repackaged: "follows and real replies beat likes," "don't burst-post," "don't spam replies," "video wins," and "write for shares, not vanity metrics" — familiar creator advice now re-anchored to file names rather than proven anew.
- Repackaged: the 3–5 posts/day cadence and "reply to 5–10 larger accounts" playbook — sensible pacing heuristics dressed as code-derived optima without disclosed ablations or creator experiments.
- Genuinely new: predicted negatives (Not Interested, block, mute, report) subtracted before sorting, with VFFilter hard-dropping `SafetyResult(action: Drop)` candidates silently.
- Genuinely new: stacked dwell (binary plus continuous) and split share intents (DM share vs. copy-link share vs. profile click vs. link click) as separately weighted first-class signals.
- Repackaged: "engage your replies in the first hour" — standard community-management advice, now justified through the author-engaged-reply scoring path rather than new data.
## Weaknesses and blind spots
- Missing weights are load-bearing: without `crate::params`, every prioritization (follows vs. replies vs. shares vs. profile clicks) is ordinal, and the headline 150x/20x/13.5x ratios cannot justify budget or effort splits.
- No causal growth evidence: the article shows scoring machinery, not randomized tests that posting cadence, reply volume, or video length caused reach gains for comparable accounts.
- Threshold opacity: banger >= 0.4, VQV duration floor, MediumRisk clearance latency, diversity-decay floor/decay constants, and OON_WEIGHT_FACTOR values are named but not quantified, so operators cannot compute trade-offs.
- Small-account gap is structural yet under-addressed: extra VLM screening plus badge gating below 1,000 followers is a headwind the playbook answers only with "higher effort per reply," with no timeline for crossing 1K.
- Grok-judge risk is unexamined: VLM-scored quality, slop, safety, and reply-rank prompts can drift with model updates every four weeks, making today's winning format tomorrow's screen-fodder.
- Single-vendor, single-reader bias: one commercial interpreter (Postory, with an audit-hook CTA) reads one xAI snapshot; no independent replication, no failure cases, no accounts for which the playbook failed.
- Serving gaps: Safe-Gap ads blender, new-user cold-start cluster, notification/push ranking, and Grok model-refresh cadence are mentioned as new but not connected to day-to-day posting decisions.
- No base rates or distributions: rarity is used to justify weight ordering (follows rarest, hence strongest), but the article supplies no action frequencies, so readers cannot estimate expected score per post format.
- Dwell gaming ignored: stacked dwell rewards watch/read time, yet the piece offers no guardrails against rage-bait, misleading hooks, or slow-burn video that earns dwell while inviting mutes and blocks.
- Reply-to-large-account asymmetry: a separate Grok prompt scores replies to large accounts, but the article never tests whether small-account replies are systematically down-weighted beyond the spam screen.
- Time-window vagueness: "spread across sessions," "first hour" engagement, and "within hours" reposts are never tied to session definitions or decay half-lives in the code, leaving scheduling advice unfalsifiable.
## Applicability
- Applies directly to individual creators and small teams posting original content and replies on X who can sustain daily cadence, video production, and first-hour reply engagement.
- Applies partially to brand and developer-relations accounts that already clear 1K followers and can instrument follows-from-feed, DM/copy-link shares, and profile clicks instead of likes.
- Does not apply as a paid-growth or cross-platform system: no ads-blender tactics, no impression-portability claims beyond the already-seen bloom filter, and no evidence the weights generalize off X.
- Applies to measurement design: replace like-count dashboards with follow-attributed, reply-depth, share-intent, and profile-click funnels segmented by follower bucket (sub-1K vs. post-1K).
- Applies with modification to teams that cannot post daily: the decay and bloom-filter logic still argues for spacing fewer posts across sessions rather than batching them.
- Limited applicability where content is regulated or sensitive: MediumRisk-by-default plus silent VFFilter drops raise the cost of edge-case topics, so compliance-heavy accounts need pre-flight review, not just punchier hooks.
- **Relevance to my work**
  - AI/ML engineering: useful reference design for collapsing hand-tuned features into one transformer with learned heads per action, plus explicit negative-head subtraction and diversity/OON down-weighting after scoring.
  - Agentic systems: the Grox pattern — a VLM sidecar judging quality, spam, safety, and reply depth on a 0–3 rubric before ranking — transfers to agent output moderation and reply-prioritization pipelines.
  - The Elisity data platform: adopt the KPI discipline (optimize for rare high-intent actions — follows, shares, profile clicks — over likes/views) and the anti-gaming controls (bloom-filter dedup, diversity decay, tiered spam buckets, MediumRisk-until-cleared) for feed and notification ranking.
## What this changes
- KPI set: demote likes; promote follows-from-feed, author-engaged replies, DM and copy-link shares, profile clicks, photo expands, and qualified video views as the scoreboard.
- Cadence: cap at roughly 3–5 standalone posts per day spread across sessions so the second and third posts in one viewer session are not decayed away.
- Reply strategy: fewer, additive replies to in-niche larger accounts aimed at earning author likes or reply-backs under the 0–3 ranker, especially while under 1K followers and inside the extra VLM screen.
- Content bar: every post must clear the banger screen (>= 0.4) and safety clearance; low-effort text, emoji-only replies, and sub-threshold video earn near-zero on their respective signals.
- Packaging: treat bio, pinned post, video length, and first-hour reply engagement as ranking inputs, not cosmetics — profile-click and follow-from-feed weights reward curiosity and a clear next step.
- Link policy: stop avoiding links on reach superstition; since Click is positive and no link penalty ships in the open code, test links directly and blame the post, not the URL, when they underperform.
- Negative-signal hygiene: add mute/block/Not-Interested avoidance to the checklist — polarizing bait that buys dwell can subtract more than it earns once negative heads and silent drops apply.
- Reply operations: staff the first hour after posting to answer substantive replies and route promising threads toward author engagement, since author-replied replies score through a separate Grok path.
- Video gating: hold short clips to a higher creative bar or extend past the duration floor before counting on VQV weight; sub-threshold video contributes zero on that signal by construction.
## Verdict
- The code reading is substantive and the mechanism-to-tactic mapping is unusually concrete, but missing weights, guessed constants, absent causal tests, and a single commercial interpreter cap how literally to take the ratios and cadence rules.
- Treat sign ordering and gates as durable (follows/replies/shares/clicks over likes; diversity decay; spam/safety/banger screens; 1K structural threshold) and every numeric multiplier as provisional.
- Practical move: instrument the real KPIs, run a four-week trial of paced posting plus high-effort replies and one qualifying video per week, and keep the four-week xAI refresh cadence under review before committing team effort.
- Verdict: **trial**
