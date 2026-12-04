> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: Steering thinking - Claude Platform Docs

This is vendor documentation. It tells you how to use a product, not whether the product is efficient. Read it as a user manual with a few measured facts, not as research.

## Claims vs. evidence

| Claim | Evidence in the source | Assessment |
|---|---|---|
| Claude decides per request whether to think | Described, no measurement of how often or how well | Plausible, unquantified |
| Effort is the primary lever, prompt wording second | Stated as advice; no comparison of the two | Opinion, not tested |
| "Thinking per request tends to decrease as a conversation grows" | One sentence, no data | Unsupported |
| Changing effort invalidates the prompt cache | One demo: 3546 tokens read became 3546 tokens created, 0 read | Well supported (one run, one model, "numbers may vary") |
| Thinking is billed as output tokens, same for summarized and omitted | Billing table; `thinking_tokens` field shown | Well supported, checkable in your own usage data |
| Prompt steering is "sensitive to exact wording" | Admitted, with advice to measure | Honest, but no numbers on how sensitive |
| `max_tokens` is a hard cap, effort is soft | Stated | Consistent with the API, but "soft" is never defined |

Pattern: the mechanical and billing claims are solid. The behavioral claims (how often, how deeply Claude thinks at each level) have no data at all. There is no table of average thinking tokens per effort level, no quality-versus-cost curve.

## Genuinely new vs. repackaged

**New or newly useful:**
- Effort sits in `output_config`, not inside `thinking`, and no level guarantees a thinking block. This breaks older "thinking on/off" mental models.
- No thinking budget exists. Cost is bounded only by `max_tokens` (hard) and effort (soft). This is a real change from `budget_tokens`.
- Effort is rendered into the prompt, so changing it breaks the cache. The demo makes this concrete.
- Per-message phrases as a cache-safe way to vary thinking: appended text to the newest message leaves earlier breakpoints intact.
- Relaxed turn validation: assistant turns no longer need to start with a thinking block.

**Repackaged:**
- "Measure prompt changes on representative traffic" is standard prompt-engineering advice.
- "Keep configuration stable to preserve the cache" is the existing prompt-caching rule, applied to one more parameter.
- Thinking billed as output tokens is already stated on the Pricing page.

## Weaknesses and blind spots

- **No quantitative guidance.** Nothing says how many thinking tokens medium versus high typically costs, or how quality changes. You must build that measurement yourself.
- **Cache tradeoff left unresolved.** Per-message steering is cache-safe, but the page never compares the cost of a cache miss with the saving from lower effort. Switching effort could still pay off on long outputs; the page gives no break-even.
- **Single-run demo.** One model (Opus 5.5), one 3.5k-token prompt. Cache minimums, larger prompts and other models are not shown.
- **Runaway cost in tool loops is only half addressed.** The page says `max_tokens` is per request, so it does not bound a whole turn. It offers no turn-level or session-level cap. You need your own budget guard.
- **"Soft guidance" is unfalsifiable.** If Claude over-thinks at medium, the docs have no contract to point to.
- **Display setting.** Omitted thinking costs the same as summarized. The page does not note the observability loss: you pay for reasoning you cannot audit.
- **Vendor incentive.** More thinking means more billed output tokens. The advice leans toward "measure and tune", which is fair, but the default levels are chosen by the vendor.
- **Model-dependent details are deferred** ("availability varies by model", keep-all versus last-turn preservation), so the real cost of kept thinking blocks depends on a table elsewhere.

## Applicability

The guidance applies to any workload on current Claude models with adaptive thinking, and especially to long tool loops and cache-heavy prompts. It does not apply to other providers, or to legacy `budget_tokens` models except as a contrast.

**Relevance to my work**
- **AI/ML engineering:** Treat effort as a tunable hyperparameter. Run an A/B with fixed prompts at low/medium/high and log `thinking_tokens`, output tokens, latency and quality. Use the `jev` judge for cheap quality scoring.
- **Agentic systems:** Reasoning is front-loaded in the first request after user input, so a loop's cost depends on that step. Add a per-turn token ledger because `max_tokens` is per request. Use per-message phrases for planning steps versus routine confirmations.
- **Agentic systems (caching):** Never change effort mid-conversation. Pin one effort per session and treat any change as a cache flush.
- **Elisity data platform:** For Athena-backed Q&A and investigation agents, simple lookups can run at low effort while root-cause analysis runs at high. Route by request type at session start, not mid-session. Log `thinking_tokens` in the existing observability data so cost per investigation can be queried.
- **Cost reporting:** Sanity-check billing by comparing `output_tokens` totals with `thinking_tokens` share, since omitted display hides the reasoning.

## What this changes

- Stop looking for a thinking budget knob; design around `max_tokens` headroom plus effort.
- Size `max_tokens` for reasoning plus answer. A no-thinking sizing will truncate hard requests (`stop_reason: "max_tokens"`).
- Move effort selection to session start, and make "effort changed" a cache-miss warning in code review.
- Add `thinking_tokens` to dashboards and alerts.
- Do not assume every assistant turn has a thinking block in parsing code.
- Add a knowledge-base note on the cache-versus-effort interaction; it is easy to rediscover the hard way.

## Verdict

A short, accurate, mostly mechanical page. Its billing and cache facts are verified by its own demo and are directly actionable. Its claims about thinking behavior are unmeasured, so the value lies in the measurement you do afterward. The cheap actions are pinning effort per session, sizing `max_tokens` properly, and logging `thinking_tokens`. The deeper tuning (effort routing, per-message steering) needs your own A/B data.

**trial**
