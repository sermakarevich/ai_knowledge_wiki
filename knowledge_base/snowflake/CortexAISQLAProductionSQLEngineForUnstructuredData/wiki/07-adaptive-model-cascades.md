> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Adaptive Model Cascades
**In one sentence:** The cascade narrows the uncertainty region so fewer rows need oracle evaluation, routing only the remaining uncertain rows to the oracle when budget permits (otherwise using the proxy prediction), operating transparently behind standard AI_FILTER queries with user-set budget and precision/recall targets plus per-query delegation-rate feedback.
## Key points
- Uncertainty region narrows as operation proceeds, so fewer rows require oracle evaluation.
- Rows remaining in the uncertainty region are routed to the oracle if budget permits; otherwise the proxy prediction serves as a fallback.
- In production the cascade operates transparently: users issue standard AI_FILTER queries and the engine automatically activates proxy-oracle routing.
- Users can optionally specify an oracle budget fraction and precision or recall targets to control the cost-quality tradeoff.
- After each query the system reports the observed delegation rate so users can adjust these parameters iteratively.
- Section 6.2 evaluates the cascade's speed-quality tradeoff across six benchmarks in Snowflake's production environment.
- Detailed treatment of SUPG-IT and a complementary calibration-based cascade algorithm, including formal guarantees and convergence analysis, is presented in [21].
---
## Uncertainty-region routing and fallback
**Covers:** tail of cascade section — uncertainty-region narrowing and oracle routing

> "uncertainty region narrows, and fewer rows require oracle evaluation. Rows remaining in the uncertainty region are routed to the oracle if budget permits; otherwise, the proxy prediction serves as a fallback."

No thresholds, model names, or delegation-rate numbers are stated in this chunk fragment.

## Transparent production operation and controls
**Covers:** production behavior, user controls, and per-query feedback

> "In production, the cascade operates transparently: users issue standard AI_FILTER queries and the engine automatically activates proxy-oracle routing."
> "Users can optionally specify an oracle budget fraction and precision or recall targets to control the cost-quality tradeoff."
> "After each query, the system reports the observed delegation rate so users can adjust these parameters iteratively."

## Evaluation pointer and formal treatment
**Covers:** pointer to Section 6.2 evaluation and [21] for algorithms/theory

> "Section 6.2 evaluates the cascade's speed-quality tradeoff across six benchmarks in Snowflake's production environment."
> "A detailed treatment of SUPG-IT and a complementary calibration-based cascade algorithm, including formal guarantees and convergence analysis, is presented in [21]."

Exact number present in chunk for this topic: six benchmarks.

**Covers:** cascade tail on uncertainty-region narrowing, oracle routing with proxy fallback, transparent AI_FILTER activation, oracle budget fraction plus precision/recall targets, per-query delegation rate, with pointers to Section 6.2 (six benchmarks) and [21] for SUPG-IT and calibration-based cascade guarantees.
