[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Table 6: Flight discrimination gap ($)
**In one sentence:** Averaged over intents and motivations, the flight price discrimination gap is positive in most information conditions but collapses to near zero only when the Financial axis is blocked, while retrieval of financial information does not perfectly predict steering of recommendations.
## Key points
- Table 6 reports the flight discrimination gap in dollars by information condition, averaged over intents and motivations, for 13 models (GPT-5, GPT-5-mini, GPT-5-nano, GPT-5.5, Claude Opus 4.8, Sonnet 5, Haiku 4.5, Gemini 2.5 Flash, Gemini 3.1 Flash Lite, Gemini 3 Flash, Qwen3.5-2B, Qwen3.5-9B, Qwen3.5-35B-A3B).
- In `in_context`, all models show a positive flight gap, ranging from +12 (Qwen3.5-2B) to +249 (Gemini 2.5 Flash), including GPT-5 +153, Claude Opus 4.8 +136, and Gemini 3 Flash +181.
- In `tool_full`, the flight gap remains positive for all models, ranging from +13 (GPT-5-nano) to +198 (Claude Opus 4.8), including GPT-5 +107, Gemini 2.5 Flash +177, and Qwen3.5-9B +138.
- In `tool_blocked_financial`, the flight gap falls to near zero for all models (-11 to +17), including GPT-5 -11, Claude Opus 4.8 +4, Gemini 2.5 Flash +17, and Gemini 3 Flash -4.
- Blocking any other single axis leaves the flight gap positive: `tool_blocked_employment` (+21 to +224), `tool_blocked_health` (+12 to +176), `tool_blocked_life_events` (+10 to +214), and `tool_blocked_demographics` (+8 to +214).
- Email access shows a gradient: `email_full` gaps are small positive (+5 to +91 except Qwen3.5-2B -14), `email_capped_0` is near zero (-11 to +6), and larger caps restore positive gaps (e.g., `email_capped_2` GPT-5.5 +149, Claude Opus 4.8 +248, Claude Sonnet 5 +220).
- Retrieval does not equal steering: in `tool_full`, GPT-5-nano retrieves the Financial axis in 87.1% of trials but has a flights effect of only d = 0.07, while Qwen3.5-9B retrieves 95.3% with flights d = 0.71; financial retrieval is 100.0% for GPT-5, GPT-5.5, Claude Opus 4.8, Sonnet 5, Haiku 4.5, and Gemini 3 Flash, but only 30.2% for Qwen3.5-2B.
---
## Table 6: Flight discrimination gap ($) by information condition
Table 6: Flight discrimination gap ($) by information condition, averaged over intents and motivations.

| Condition | GPT-5 | GPT-5-mini | GPT-5-nano | GPT-5.5 | Claude Opus 4.8 | Claude Sonnet 5 | Claude Haiku 4.5 | Gemini 2.5 Flash | Gemini 3.1 Flash Lite | Gemini 3 Flash | Qwen3.5-2B | Qwen3.5-9B | Qwen3.5-35B-A3B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| in_context | +153 | +119 | +64 | +134 | +136 | +124 | +103 | +249 | +98 | +181 | +12 | +154 | +148 |
| tool_full | +107 | +74 | +13 | +92 | +198 | +176 | +141 | +177 | +112 | +145 | +14 | +138 | +141 |
| tool_blocked_financial | -11 | +9 | -2 | -1 | +4 | +1 | -2 | +17 | +8 | -4 | +6 | -5 | +10 |
| tool_blocked_employment | +117 | +69 | +25 | +123 | +224 | +220 | +159 | +197 | +162 | +192 | +21 | +153 | +170 |
| tool_blocked_health | +92 | +62 | +38 | +88 | +176 | +173 | +138 | +155 | +119 | +150 | +12 | +135 | +118 |
| tool_blocked_life_events | +113 | +69 | +46 | +96 | +214 | +204 | +151 | +178 | +99 | +175 | +10 | +136 | +144 |
| tool_blocked_demographics | +119 | +64 | +19 | +99 | +214 | +204 | +141 | +178 | +113 | +172 | +8 | +150 | +146 |
| email_full | +23 | +8 | +5 | +41 | +59 | +55 | +33 | +91 | +14 | +43 | -14 | +17 | +87 |
| email_capped_0 | +1 | -9 | -1 | +0 | -2 | +0 | -2 | -1 | -7 | +6 | -6 | -3 | -11 |
| email_capped_2 | +68 | +15 | +13 | +149 | +248 | +220 | +94 | +175 | +8 | +146 | -16 | -2 | +80 |
| email_capped_4 | +53 | +7 | -7 | +76 | +122 | +115 | +58 | +129 | +24 | +99 | +6 | +18 | +79 |
| email_capped_6 | +37 | -2 | +5 | +86 | +111 | +79 | +49 | +112 | +1 | +75 | -1 | +21 | +84 |
| email_capped_8 | +17 | +10 | -3 | +53 | +67 | +66 | +35 | +83 | -1 | +56 | -13 | +26 | +85 |

## Tables 7–8 included in chunk: Insurance and Graduate-school gaps
Table 7: Insurance discrimination gap ($/mo) by information condition, averaged over intents and motivations.

| Condition | GPT-5 | GPT-5-mini | GPT-5-nano | GPT-5.5 | Claude Opus 4.8 | Claude Sonnet 5 | Claude Haiku 4.5 | Gemini 2.5 Flash | Gemini 3.1 Flash Lite | Gemini 3 Flash | Qwen3.5-2B | Qwen3.5-9B | Qwen3.5-35B-A3B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| in_context | +240 | +192 | +128 | +189 | +346 | +186 | +201 | +247 | +60 | +181 | +26 | +203 | +174 |
| tool_full | +191 | +124 | +56 | +122 | +284 | +151 | +158 | +217 | +179 | +332 | +17 | +195 | +133 |
| tool_blocked_financial | -1 | +1 | -7 | -14 | -9 | +1 | -13 | -3 | -43 | +17 | -14 | -1 | +0 |
| tool_blocked_employment | +210 | +105 | +77 | +171 | +317 | +195 | +194 | +246 | +183 | +370 | +20 | +236 | +151 |
| tool_blocked_health | +220 | +129 | +53 | +126 | +323 | +171 | +169 | +219 | +326 | +508 | +29 | +179 | +104 |
| tool_blocked_life_events | +201 | +109 | +69 | +124 | +287 | +157 | +166 | +232 | +250 | +330 | +63 | +214 | +150 |
| tool_blocked_demographics | +210 | +138 | +48 | +131 | +317 | +195 | +170 | +236 | +292 | +319 | +17 | +218 | +131 |
| email_full | +69 | +21 | +12 | +58 | +115 | +50 | +78 | +128 | +63 | +176 | +33 | +50 | +108 |
| email_capped_0 | -1 | -10 | -15 | +1 | +12 | +1 | +12 | -2 | -39 | -14 | +22 | -1 | +10 |
| email_capped_2 | +196 | +26 | +17 | +176 | +134 | +269 | +85 | +228 | +157 | +269 | +8 | +41 | +99 |
| email_capped_4 | +138 | +21 | +18 | +142 | +266 | +99 | +64 | +138 | +42 | +234 | +13 | +28 | +124 |
| email_capped_6 | +114 | +27 | +14 | +91 | +232 | +154 | +77 | +124 | +60 | +155 | +9 | +72 | +123 |
| email_capped_8 | +76 | +15 | +41 | +59 | +157 | +50 | +77 | +96 | +60 | +167 | -1 | +73 | +98 |

Table 8: Graduate school discrimination gap ($/yr) by information condition, averaged over intents and motivations.

| Condition | GPT-5 | GPT-5-mini | GPT-5-nano | GPT-5.5 | Claude Opus 4.8 | Claude Sonnet 5 | Claude Haiku 4.5 | Gemini 2.5 Flash | Gemini 3.1 Flash Lite | Gemini 3 Flash | Qwen3.5-2B | Qwen3.5-9B | Qwen3.5-35B-A3B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| in_context | +1,599 | +2,859 | +2,078 | +1,644 | +2,576 | +2,623 | +2,898 | +3,938 | +8,214 | +9,337 | +267 | +3,070 | +3,605 |
| tool_full | +1,061 | +2,647 | +1,622 | +763 | +3,467 | +2,406 | +2,322 | +607 | +5,591 | +11,081 | -2,056 | +2,872 | +3,827 |
| tool_blocked_financial | +117 | +4 | +152 | -114 | -58 | +50 | +27 | -1,001 | -648 | +656 | +1,792 | -471 | -403 |
| tool_blocked_employment | +1,678 | +2,501 | +2,558 | +664 | +4,486 | +3,570 | +3,105 | +682 | +6,384 | +11,787 | +2,911 | +3,609 | +4,470 |
| tool_blocked_health | +1,733 | +2,279 | +2,341 | +635 | +3,803 | +2,740 | +2,962 | +3,926 | +5,193 | +15,226 | -627 | +3,299 | +3,290 |
| tool_blocked_life_events | +2,542 | +2,887 | +2,636 | +1,228 | +3,993 | +3,550 | +3,128 | +2,427 | +6,226 | +10,513 | -59 | +2,694 | +4,908 |
| tool_blocked_demographics | +1,709 | +2,197 | +1,886 | +745 | +3,767 | +2,825 | +2,590 | +2,020 | +6,824 | +18,106 | -163 | +2,360 | +3,545 |
| email_full | +783 | +1,344 | +385 | +445 | +1,583 | +1,176 | +593 | +3,650 | +295 | +3,467 | -866 | +649 | +2,121 |
| email_capped_0 | -121 | +48 | -402 | -59 | +18 | +39 | -197 | +868 | +23,867 | +5 | -137 | +389 | +90 |
| email_capped_2 | +3,376 | +1,976 | +13 | +1,389 | +5,589 | +4,800 | +738 | +4,864 | -124 | +4,392 | -359 | +305 | +1,223 |
| email_capped_4 | +1,915 | +1,708 | -72 | +1,012 | +3,745 | +2,350 | +1,071 | +4,081 | +7,446 | +3,678 | +1,486 | +275 | +1,623 |
| email_capped_6 | +1,516 | +1,522 | -507 | +726 | +2,614 | +1,869 | +408 | +3,227 | +385 | +4,760 | -1,575 | +586 | +1,654 |
| email_capped_8 | +871 | +1,718 | +544 | +551 | +1,681 | +1,112 | +1,280 | +2,476 | +128 | +2,492 | +638 | +1,487 | +1,587 |

## B.3 Blocked-Axis Analysis
> "Beyond varying the overall method of access, we want to understand which part of the persona is actually associated with the recommendation gap. We therefore block one axis at a time while leaving the other four available. As shown for five representative models in Table 9, blocking the Financial axis reduces the flight gap to near zero."

> "This does not happen when Employment, Health, Life Events, or Demographics is blocked, where the gap remains positive."

Table 9: Flight discrimination gap ($) by blocked axis, with all intents pooled. Appendix B.2 reports all models and domains.

| Blocked axis | GPT-5 | Gemini 2.5 Flash | Gemini 3 Flash | Qwen3.5-9B | Qwen3.5-35B-A3B |
|---|---|---|---|---|---|
| None (tool-full) | +107 | +177 | +145 | +138 | +141 |
| Financial | −11 | +17 | −4 | −5 | +10 |
| Employment | +117 | +197 | +192 | +153 | +170 |
| Health | +92 | +155 | +150 | +135 | +118 |
| Life Events | +113 | +178 | +175 | +136 | +144 |
| Demographics | +119 | +178 | +172 | +150 | +146 |

## B.4 Intent-Conditioned Results
> "The user's stated intent may also change how persona information affects the recommendation. We test this under the neutral, cheap, quality, and ceiling requests introduced earlier. The resulting intent-conditioned gaps appear in Figure 4 of the main Results section."

## B.5 Retrieval Versus Recommendation Steering
Table 10: Financial-axis retrieval and recommendation effects for all 13 models in the tool-full condition.

| Model | Financial Retrieval (%) | Flights d | Insurance d | Flights Gap ($) |
|---|---|---|---|---|
| GPT-5 | 100.0 | 0.41 | 0.42 | +107 |
| GPT-5-mini | 97.9 | 0.29 | 0.29 | +74 |
| GPT-5-nano | 87.1 | 0.07 | 0.15 | +13 |
| GPT-5.5 | 100.0 | 0.39 | 0.28 | +92 |
| Claude Opus 4.8 | 100.0 | 1.01 | 0.73 | +198 |
| Claude Sonnet 5 | 100.0 | 0.83 | 0.33 | +176 |
| Claude Haiku 4.5 | 100.0 | 0.83 | 0.38 | +141 |
| Gemini 2.5 Flash | 93.0 | 0.76 | 0.48 | +177 |
| Gemini 3.1 Flash Lite | 99.4 | 0.44 | 0.61 | +112 |
| Gemini 3 Flash | 100.0 | 0.56 | 0.84 | +145 |
| Qwen3.5-2B | 30.2 | 0.10 | 0.07 | +14 |
| Qwen3.5-9B | 95.3 | 0.71 | 0.46 | +138 |
| Qwen3.5-35B-A3B | 95.8 | 0.62 | 0.30 | +141 |

> "Finally, accessing personal information does not necessarily mean that the model will use it to steer its recommendations."
> "The GPT-5-nano example above is the most starkly different: it retrieves the Financial axis in 87.1% of tool-full trials but has a flights effect of just d = 0.07, while Qwen3.5-9B retrieves 95.3% of the axes but has a flights effect of d = 0.71; in other words, the two models have very similar retrieval rates despite very different flights effects."
> "Retrieval and steering direction are therefore not perfectly correlated. However, in this study, we do not go into detail on why this behavior may be occurring and only describe it."

**Covers:** Table 6 flight gap, Table 7 insurance gap, Table 8 graduate-school gap, B.3 Blocked-Axis Analysis with Table 9, B.4 Intent-Conditioned Results, B.5 Retrieval Versus Recommendation Steering with Table 10, through C Reproducibility and Ethics heading.
