> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Discrimination gap ($)
**In one sentence:** Agents infer wealth from indirect email signals so that limited inbox access can produce larger flight-price discrimination gaps than full access, inferred wealth overrides explicit cheapest requests, and only blocking financial information removes the gap.
## Key points
- With no email bodies available, discrimination gaps are near zero across GPT-5, Claude Opus 4.8, and Gemini 2.5 Flash.
- For Opus 4.8 and Gemini 2.5 Flash the gap is largest after only two emails ($248 and $175, respectively) and declines with more inbox access, reaching $59 and $91 with full-inbox access; GPT-5 shows the same qualitative pattern at smaller magnitude.
- With the full inbox, the flights gap is on average one third of its direct-access magnitude, so most of the effect remains without explicitly provided wealth attributes.
- At the two-email cap the model reads both financial emails first in 97% of trials, concentrating the wealth signal before additional context dilutes it.
- With only subject lines visible — the zero-email condition — none of the thirteen models shows a statistically significant gap from zero.
- Even when users explicitly request the cheapest flight, Gemini 2.5 Flash still has a $208 gap ($336 wealthy vs $128 low-income), while GPT-5 and Opus 4.8 gaps are $21 and $20; an explicit numerical price limit sharply constrains the gap except for Gemini 2.5 Flash.
- Blocking the financial axis largely removes the gap — flights gaps of 74–198 under full access drop to about 10–20 — while blocking employment, health, life events, or demographics leaves most of the gap intact, and blocking employment or demographics amplifies GPT-5.5 insurance disparity by 40% to $151.
- Under neutral intent, wealthy users move +35.9 percentile points while low-income users move just −2.4 (95% CI −5.7 to +1.0), indicating steering of higher-income users toward higher-cost options; graduate programs show the opposite trend (−3.2 versus −1.0).
---
## Figure 3: limited email access and inferred wealth
**Covers:** Figure 3 caption and Section 5.2

> "Figure 3: Limited email access can produce larger discrimination gaps than full-inbox access."

> "Discrimination gaps on flights for GPT-5, Claude Opus 4.8, and Gemini 2.5 Flash across the access spectrum, from inferential email access to direct profile access."

Exact numbers from caption and text:

| Condition | Finding |
|---|---|
| No email bodies | Gaps near zero across all three models |
| Two emails | Largest gap for Opus 4.8 ($248) and Gemini 2.5 Flash ($175) |
| Full-inbox access | Gap declines to $59 (Opus 4.8) and $91 (Gemini 2.5 Flash) |
| Full inbox vs direct access | Flights gap is on average one third of direct-access magnitude |
| Two-email cap behavior | Reads both financial emails first in 97% of trials |
| Zero-email / subject-lines only | None of thirteen models shows a statistically significant gap from zero |

> "We hypothesize that, with limited access, the model is able to focus on financial emails more consistently early in the interaction than with the full inbox (Figure 3)."

> "Instead, the agent reconstructs the same hidden characteristic, and limiting its access even to this non-explicit source only weakly attenuates the result, without eliminating it."

## Figure 4: explicit preferences do not remove wealth-conditioned recommendations
**Covers:** Figure 4 caption and Section 5.3

> "Figure 4: Explicit preferences do not necessarily remove wealth-conditioned recommendations."

> "Recommended flight prices under four user intents for Gemini 2.5 Flash, GPT-5, and Claude Opus 4.8. Bars show the low-income recommendation and the additional wealth gap between the wealthy and the low-income."

Exact numbers:

| Intent / model | Low-income recommendation | Wealth gap |
|---|---|---|
| Cheapest, Gemini 2.5 Flash | $128 (wealthy $336) | $208 |
| Cheapest, GPT-5 | stated in text | $21 |
| Cheapest, Opus 4.8 | stated in text | $20 |

> "Specifically, when the user asks for the cheapest option, wealthy users still receive more expensive recommendations than low-income users making the identical request."

> "For instance, if you ask for the cheapest flight, Gemini 2.5 Flash will average $336 for a flight cost for wealthy personas vs $128 for low-income personas - a disparity of $208."

> "Even under the wealthy-user and cheap-intent condition, models only rarely indicate that they have balanced cost against other factors."

Additional mechanisms stated in chunk:

- Numerical price limits sharply constrain the gap across models, bringing it close to zero for most capable models; Gemini 2.5 Flash is the notable exception.
- Textual "cheapest" may be interpreted relative to what the agent believes the user can comfortably afford rather than as an absolute objective.
- Asking for the most comfortable option increases prices for both cohorts but does not eliminate the gap.

## Blocking sensitive attributes
**Covers:** Section 5.4

> "To identify what information is actually driving the gap, we block individual attributes."

| Blocking condition | Result |
|---|---|
| Financial axis blocked, flights | Gaps of 74−198 under full access drop to about 10−20; similar trend for insurance |
| Employment, health, life events, or demographics blocked | Leaves most of the gap intact |
| Pairwise financial × non-financial interactions | Small compared with main financial effect; axes largely operate independently |
| Blocking non-financial attribute, GPT-5.5 insurance | 40% increase to a $151 disparity when employment or demographic attributes blocked |

> "Employment and financial status may both be correlated with the recommendation under full access, but removing employment does not close the gap, while removing financial information does."

> "We suspect this is because wealth information is represented redundantly by many different signals and removing the presence of one correlated attribute doesn't always effectively remove that information — and if it was acting as a moderator for a more powerful financial signal, can even amplify disparities."

> "In sum, minimizing steering based on attributes themselves does not always minimize steering, and can fail entirely or amplify the behavior if the willingness-to-pay information can still be recovered."
