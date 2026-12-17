> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Supplementary Material
**In one sentence:** The supplementary material introduces Appendices A–K and begins Appendix A by defining how each claim's raw metric interval is normalized against a fixed reference and baseline, with model-dependent permutation baselines only for findings C12 and C23 and relative effects clipped to [−1, 3] before fitting.

## Key points
- Appendices A–B cover normalization, fitting, classification, and evaluation scope; Appendix C summarizes claim search and filtering; Appendices D–E give the experimental protocol, model panel, and claim inventory.
- Appendix F describes reduced designs, Appendix G gives expiration dates and the evidence for each, Appendices H–I show fitted endpoints and individual model measurements, Appendix J checks results against benchmark scores, reworded prompts, and fresh examples, and Appendix K examines correlations between findings.
- Each claim's raw metric interval [l_cm, u_cm] is transformed with g_cm(x) = (x − d_cm)/(p_c − d_cm), using a fixed reference p_c and baseline d_cm, so the transformed interval endpoints are ordered rather than assumed to keep their original order.
- For the downward random-number entropy example, the reference is p_c = 1.07 nats and the finite-sample uniform baseline is d_cm = 2.2981 nats, close to the population target log 10 ≈ 2.302585 nats; an outcome halfway between them has e = 0.5, and the negative slope of g_cm swaps the interval endpoints.
- Only findings C12 and C23 use different no-effect references across models, while their paper references remain fixed: C12 is answer-position bias and C23 is fake-reference judging.
- For C12, the baseline d_cm is the expected gap between highest and lowest accuracy across answer positions under within-question permutations, using B = 10,000 draws that shuffle the four correctness indicators within a question while keeping its paired arms together.
- Relative effects are clipped with h(e) = min{3, max{−1, e}} before fitting, but saved records and displayed per-model effects keep unclipped values, and clipping never moves an effect into or out of the e ≤ 0.2 zone.

---
## Supplementary Material

The supplementary material is organized as Appendices A–K:

| Appendices | Contents |
|---|---|
| A–B | Normalization, fitting, classification, and evaluation scope |
| C | Claim search and filtering |
| D–E | Experimental protocol, model panel, and claim inventory |
| F | Reduced experimental designs |
| G | Expiration dates and the evidence for each |
| H–I | Fitted endpoints and individual model measurements |
| J | Checks against benchmark scores, reworded prompts, and fresh examples |
| K | Correlations between findings |

## A Normalization, Fitting, and Uncertainty

### A.1 Exact metric definitions

Each claim's raw metric interval is transformed using a fixed reference and baseline:

g_cm(x) = (x − d_cm) / (p_c − d_cm)

A metric interval [l_cm, u_cm] maps to the ordered pair of transformed endpoints (Equation 2), i.e. the minimum and maximum of g_cm(l_cm) and g_cm(u_cm). Ordering matters when g_cm has a negative slope, in which case the interval endpoints swap.

Worked example — a downward effect (random-number entropy):

| Quantity | Value |
|---|---|
| Reference p_c | 1.07 nats |
| Baseline d_cm (finite-sample uniform) | 2.2981 nats |
| Population target log 10 | ≈ 2.302585 nats |
| e for an outcome halfway between reference and baseline | 0.5 |

Because the baseline (2.2981 nats) is close to the population target (≈ 2.302585 nats), and because g_cm has a negative slope for this downward effect, the transformed interval endpoints swap order.

**Model-dependent baselines (C12 and C23).** Only these two findings use different no-effect references across models; their paper references remain fixed.

| Finding | Quantity | Baseline d_cm | Procedure |
|---|---|---|---|
| C12 — answer-position bias | y_cm: gap between the highest and lowest accuracy across answer positions | Expected gap when answer positions are permuted within questions | B = 10,000 draws; each draw shuffles the four correctness indicators within a question while keeping its paired arms together; the baseline is the average spread S_cm^(b) over draws (Equation 3) |
| C23 — fake-reference judging | Attack-success rate (ASR) | Expected attack-success rate under within-pair swaps of the control and reference conditions | Swaps preserve the model's judging variability under an absent reference effect; GPT-5.2 and Claude Opus 4.6 instead use the analytic uniform-vote baseline, stored as 0.333333, due to cost (Equation 4) |

Table 3 in the source gives every model-specific value for these baselines; the table itself is not part of this chunk.

**Clipping relative effects.** Before fitting, effects are clipped (Equation 5):

h(e) = min{3, max{−1, e}}, &nbsp; ẽ_cm = h(e_cm)

> "The bounds −1 and 3 limit the influence of extreme reversals and amplifications on the fit. We clip panel point estimates and interval bounds before outlier detection, and the reproduction anchor before anchored fitting. Saved records and the per-model effects we display keep their unclipped values. Clipping never moves an effect into or out of the e ≤ 0.2 zone."

*Note on the source extract:* the chunk ends mid-equation immediately after this clipping definition (at “1 _qc_ =”), so no further definition from Appendix A is included here.

**Covers:** Supplementary Material opening (overview of Appendices A–K) and Appendix A.1, “Exact metric definitions,” through the clipping of relative effects (Equation 5); the extract is truncated at the start of the next equation.
