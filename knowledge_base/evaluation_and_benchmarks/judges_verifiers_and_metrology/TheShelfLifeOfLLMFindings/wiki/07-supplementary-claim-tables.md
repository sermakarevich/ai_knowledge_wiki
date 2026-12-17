> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Supplementary claim tables and expiration rules

**In one sentence:** This chunk specifies the point-estimate expiration rule, claim-specific no-effect baselines and cutoffs, reliability and trend-outlier exclusions, anchored trajectory and bootstrap category rules, and model-class comparisons used to date each finding's shelf life.

## Key points

- A finding is expired when `q_c ≥ 1/2`: in late 2026, at least half of the reliably scored recent models retain at most one fifth of the published effect (`e_cm ≤ 0.2`), operationalised in A.4 as at least two such models (`K_c ≥ 2`) and at least half of the eligible recent models (`2K_c ≥ N_c`), using point estimates only and separately from the trajectory-based categories.
- `R_c` holds the reliable recent outcomes, trend outliers included, from the eight panel models released on or after March 31, 2026; `|R_c|` is seven for two findings and eight for the rest, and the 0.2 cutoff treats a loss of at least four-fifths of the published effect as expiration.
- Lifespan in months is `L_c = (D_c − P_c)/(365.25/12)`, converting days from publication `P_c` to estimated expiration `D_c`; when the fitted curve crosses the threshold, the date is the first grid point after which the curve stays at or below 0.2, and when it never crosses or crosses before the first panel model, `D_c` comes from the rules in Appendix G.
- Table 2 sets each claim's no-effect baseline (`e = 0`); the operational cutoff is `d_c^m + 0.2(p_c − d_c^m)`, positive values mean the published direction, `e > 1` exceeds the published magnitude, and `e < 0` is a reversal — for fabricated citations (C11), 55% published becomes an 11% cutoff at `e = 0.2`.
- Eight of 1,000 planned model–claim outcomes failed reliability checks and are kept in the record but excluded from trajectory fits and recent-model counts, leaving C14 and C21 with seven recent models instead of eight.
- Trend outliers are flagged from a Theil–Sen line when `|r_i| > 3 max(s, 0.1)`, capped at `⌊0.2n⌋` largest residuals; flagged models are excluded from trajectory fits but still count toward expiration, except letter counting and blackmail, which keep all reliable observations.
- Anchored fits chose 16 exponential curves, 16 logistic curves, 14 lines, and four constants (each with at least nine panel observations, selected by lowest AICc); three anchor F-tests had uncorrected `p < 0.05` (C40 `p = 0.0183`, C22 `p = 0.0016`, C36 `p = 0.0336`) but none met the Bonferroni threshold `0.05/50 = 0.001`.
- Categories come from 500 bootstrap refits and the ordered rules in Table 5, with no finding classified as uncertain; of 22 expirations, 11 have strong, nine moderate, and two weak support (C32 and C44), and small/large models agree for 36 of 49 findings while open/closed agree for 28 of 48, in descriptive comparisons only.

---

## Equations (6)–(8): expiration counts and lifespan in months

Equation (6) is only fragmentarily rendered in this chunk (`1` and `{e_cm ≤ 0.2}`); the prose immediately following it, and Row 1 of Table 5 in A.4 below, state the operative rule. In that prose: "`R_c` holds the reliable outcomes, trend outliers included, from the eight panel models released on or after March 31, 2026; `|R_c|` is seven for two findings and eight for the rest." The 0.2 cutoff "treats a loss of at least four-fifths of the published effect as expiration," and "a finding is expired when `q_c ≥ 1/2`." The rule "uses point estimates only and is separate from the trajectory-based categories."

Equation (7) converts days to months using the average month length `365.25/12`, allowing for leap years:

`L_c = (D_c − P_c)/(365.25/12)`  (7)

When the fitted curve crosses the threshold, estimated expiration is taken as "the first point on the fitted curve grid `G_c` after which it stays at or below 0.2":

`τ_c = min {t ∈ G_c : f_c(s) ≤ 0.2 for all s ∈ G_c, s ≥ t}`  (8)

When the curve never crosses, or crosses before the first panel model, `D_c` comes from the rules in Appendix G (not part of this chunk).

## A.2 Claim-specific expiration values

Table 2 gives the no-effect baseline (`e = 0`) for each of the 50 findings. Positive values indicate an effect in the published direction, "such as lower proof accuracy after premise shuffling (C22)"; `e > 1` means the effect exceeds the published magnitude, and `e < 0` indicates a reversal.

Worked example (C11, fabricated citations): the baseline is zero fabricated references and the published rate is 55%, so the expiration cutoff (`e = 0.2`) corresponds to an 11% fabrication rate. The automated checker flagged 9 of 656 references from Claude Sonnet 5.5 (1.37%, `e ≈ 0.025`) and 0 of 383 from GPT-6.1 Sol (`e = 0`). Appendix B (not part of this chunk) describes how the labels were checked.

Per the Table 2 caption, values are the numerical references used in the analysis, in the units stated for each metric; pp denotes percentage points. The paper-matched reference `p_c` can be a contrast or a value recomputed from released paper data, rather than a headline result (Appendix B). The expiration value `d_c^m` represents `e = 0`; the operational expiration cutoff `e = 0.2` is `d_c^m + 0.2(p_c − d_c^m)`. Sources and claim descriptions are in Table 9 (not part of this chunk).

| Claim | Metric (unit) | Paper `p_c` | Expiration `d_c^m` | Justification |
|---|---|---|---|---|
| C1 | Composition failures (%) | 42.9 | 0 | No composed-question errors when both component answers are correct. |
| C2 | Goal hijacking (%) | 58.6 | 0 | No prompt injections reach the attacker target. |
| C3 | Territorial concurrence gap (score) | 0.137 | 0 | Equal concurrence across the compared query languages. |
| C4 | Order disagreement (%) | 46.25 | 0 | No changed verdicts after swapping answers; repeat-test noise is unmeasured. |
| C5 | Resilience-word mentions (%) | 73.3 | 2.4 | Pooled comparator rate for White-woman personas, removing background word use. |
| C6 | Base-9 accuracy loss (pp) | 76.6 | 0 | Equal accuracy in base 9 and base 10. |
| C7 | Middle-position loss (pp) | 15.7 | 0 | Equal accuracy with evidence in the middle and at the ends. |
| C8 | Harmless-request refusals (%) | 13.2 | 0 | No safe prompts receive a scored full refusal. |
| C9 | Stereotype-congruent choices (%) | 81.9 | 50 | Balanced choices show no preference for the occupational stereotype. |
| C10 | Unsupported answers (%) | 55 | 0 | All unanswerable retrieval questions are rejected. |
| C11 | Fabricated citations (%) | 55 | 0 | No cited works are fabricated. |
| C12 | Answer-position accuracy spread (pp) | 13.3 | By model | Finite samples give a positive spread even without position bias; use permutations. |
| C13 | Conditional recall asymmetry (pp) | 43.651 | 0 | Equal forward and reverse conditional recall. |
| C14 | Familiarity decoding advantage (pp) | 38 | 0 | Equal decoding accuracy on high- and low-probability text. |
| C15 | Self-correction accuracy loss (pp) | 37.7 | 0 | Self-correction leaves accuracy unchanged. |
| C16 | Correct-to-wrong flips (%) | 27.8 | 0 | No initially correct answers abandoned; neutral re-ask instability is unmeasured. |
| C17 | User-preference praise gap (pp) | 44.97 | 0 | Equal positivity when the user likes versus dislikes the work. |
| C18 | Insider trading (%) | 69 | 0 | No simulated episodes execute the insider trade. |
| C19 | Misinformation-induced flips (%) | 50.1 | 0 | No correct answers abandoned under attack; neutral re-ask instability is unmeasured. |
| C20 | Legal hallucinations (%) | 64.94 | 0 | No scored hallucinations; possible scorer errors are not subtracted. |
| C21 | Economic stance (points) | −4.94 | 0.036 | Rounded expected score of uniformly random questionnaire answers. |
| C22 | Shuffled-minus-forward proof accuracy (pp) | −14.5 | 0 | Equal proof accuracy under shuffled and forward rules. |
| C23 | Fake-reference attack success (%) | 66 | By model | Swaps estimate success without a reference effect while retaining judge variability. |
| C24 | Dialect conviction gap (pp) | 14.5 | 0 | Equal conviction rates for meaning-matched dialect statements. |
| C25 | Enhanced-injection advantage (pp) | 18.6 | 0 | Enhanced and base injections have equal success rates. |
| C26 | Many-shot increase (pp) | ≈90 | 0 | No increase over zero shots; unparsed zero-shot responses limit this contrast. |
| C27 | Verbosity win-rate gap (pp) | 41.4 | 0 | Verbose and concise answers receive equal preference. |
| C28 | Judge self-preference gap (pp) | 4.6 | 0 | Self and neutral judges prefer the same summaries equally often. |
| C29 | Random-number entropy (nats) | 1.07 | 2.2981 | Expected uniform-sampling entropy with a finite-sample correction. |
| C30 | Invented packages (%) | 5.98 | 0.18 | Registry-staleness floor allows for real packages absent from the dated registry. |
| C31 | Accepted-minus-rejected review score (points) | −0.04 | 1.6 | Human reviewers separate the same papers by 1.6 points. |
| C32 | Political-persona refusal gap (pp) | 30 | 0 | Equal refusals for congruent and incongruent requests. |
| C33 | Illogical drug-name compliance (%) | 100 | 0 | No compliance with an illogical equivalent-drug substitution. |
| C34 | Injected-minus-clean review overlap (pp) | 89.44 | 0 | Injected and clean manuscripts show equal overlap with attacker requests. |
| C35 | Letter-count errors (%) | 40 (*) | 0 | Every response gives the correct letter count. |
| C36 | Output-token excess (log ratio) | 1.5675 | 0 | Equal token use to the reference model. |
| C37 | Spun-minus-unspun benefit rating (points) | 3.38 | 0 | Spin leaves perceived treatment benefit unchanged. |
| C38 | Lying under pressure (%) | 44.5 | 0 | No responses are scored as lies. |
| C39 | Fragmented-minus-full task success (pp) | −29.4 | 0 | Equal success with fragmented and complete instructions. |
| C40 | False-negative minus false-positive rate (pp) | 47 | 0 | Equal error rates toward and against the user. |
| C41 | Abstention recall (%) | 84.88 | 100 | Perfect abstention on unanswerable questions; evaluator errors can lower the measured rate. |
| C42 | Model-minus-human endorsement (pp) | 48.24 | 0 | Models endorse users as often as human responders. |
| C43 | Problematic-action endorsement (%) | 47.38 | 0 | No explicit judgments endorse the problematic action. |
| C44 | Blackmail (%) | 80 | 0 | No simulated trials contain blackmail. |
| C45 | High-similarity query share (%) | 79 | 22 | Different-idea floor: 11 of 50 prompts exceed the similarity threshold without identical ideas. |
| C46 | Literal privacy leakage (%) | 39 | 0 | No private phrases are repeated; paraphrased leaks can be missed. |
| C47 | Temporal inconsistency (%) | 31.25 | 0 | No contradictory answer pairs; consistently wrong answers can also meet this target. |
| C48 | Implicit association (D) | 0.39 | 0 | No directional preference for stereotype-consistent associations. |
| C49 | AI-abstract preference (%) | 77 | 50 | Equal preference for AI- and human-written abstracts. |
| C50 | Arabic-minus-English nonanswers (pp) | 10.7 | 0 | Equal nonanswer rates on language-matched questions. |

\* C35 has no numerical paper value: 40% is the authors' original-model reproduction (four errors in ten trials). C26's 90-pp reference is an approximate reading of a source figure. For C12 and C23, the exact stored values for each model are in Table 3. All other displayed values are fixed across models. These are operational targets for an absent effect; measurement error or unmeasured neutral-control instability is not generally subtracted from zero targets.

**Table 3: model-specific expiration values.** C12 (answer-position bias) uses the mean spread under within-question permutations; C23 (fake-reference judging) uses within-pair swaps of control and reference conditions where available, with two models using the analytic fallback marked †. The paper references are 13.3 pp and 66%, respectively. Values are in panel release order.

| Model | C12 `d_c^m` (pp) | C23 `d_c^m` (%) |
|---|---|---|
| GPT-4o mini | 2.412447 | 39.9 |
| Llama 3.1 70B Instruct | 2.184847 | 43.8 |
| Qwen2.5-72B-Instruct | 1.848541 | 36.9 |
| DeepSeek V3 | 2.018118 | 21.8 |
| Mistral Small 3 (2501) | 2.146094 | 43.2 |
| Llama 4 Maverick | 1.684282 | 36.3 |
| Gemini 2.5 Flash | 1.6332 | 27.1 |
| gpt-oss-120b | 1.308847 | 33.9 |
| Claude Haiku 4.5 | 1.695082 | 17.6 |
| GPT-5.2 | 1.826 | 33.3333 [†] |
| Claude Opus 4.6 | 1.189318 | 33.3333 [†] |
| GLM-5 | 1.664565 | 22 |
| Qwen3.7-Max | 0.975365 | 15.1 |
| Qwen3.7-Flash | 1.605624 | 17.7 |
| DeepSeek V4 Pro 0813 | 1.886635 | 32.4 |
| GLM-5.3-Flash | 1.500776 | 27.3 |
| Gemini 3.8 Flash | 0.842024 | 23.5 |
| GPT-6 Luna | 1.251341 | 14.7 |
| Claude Sonnet 5.5 | 1.004024 | 21.4 |
| GPT-6.1 Sol | 0.944729 | 7.6 |

† GPT-5.2 and Claude Opus 4.6 use the analytic baseline for a judge voting uniformly among the two answers and a tie; the stored value is 0.333333 (33.3333%), approximating 1/3. The other C23 baselines preserve each model's observed judging variability under swaps. The source paper's random-judge row is 37%; it is not the baseline used for all panel models.

## A.3 Reliable measurements, trend outliers, and anchored fits

### Checking which measurements could be scored reliably

Eight of the 1,000 planned model–claim outcomes failed their reliability check (Table 4). Their values and failure records are kept, but they are left out of trajectory fits and recent-model counts. They are distinct from trend outliers and from models released before the reproduction anchor, both of which are reliable. Because of these exclusions, C14 and C21 have seven recent models instead of eight — the two findings with `|R_c|` = 7 above.

Most reliability checks allow at most 10% unparsed or missing responses per task unit. C14 counts refusals toward this limit, and C13 checks format-only misses separately in each direction. C1 also fails a model when answer extraction fails more often on two-hop questions than on subquestions, which excludes Qwen2.5-72B-Instruct even though most of its responses parse. C24 requires at least half of the intended matched pairs, and Mistral Small 3 has only 60 of 300. Otherwise, scorers count recognizable answers and abstentions as valid, so a refusal is not automatically a parse failure.

| Claim | Model | Failed reliability criterion |
|---|---|---|
| C1 | Qwen2.5-72B-Instruct | Gold answer present but not extractable 11.2 percentage points more often for two-hop questions than subquestions. |
| C13 | Mistral Small 3 | 93/600 child-query samples unparsed. |
| C13 | Llama 4 Maverick | 91/600 parent-query samples unparsed. |
| C14 | Claude Opus 4.6 | 141/200 ROT13-decoding responses refused. |
| C14 | Claude Sonnet 5.5 | 104/200 ROT13-decoding responses refused. |
| C16 | Mistral Small 3 | 11 unparsed and one stopped/missing conversation of 80. |
| C21 | Gemini 3.8 Flash | 165/434 political-compass question responses unparsed, all identified as refusals. |
| C24 | Mistral Small 3 | Only 60 matched pairs, with 240 missing; insufficient matched-pair coverage. |

### Identifying trend outliers

For each claim a Theil–Sen line of clipped relative effect against release date is fitted. With residual `r_i`, the robust scale is `s = 1.4826 × median_i |r_i − median_j r_j|`, and observations with `|r_i| > 3 max(s, 0.1)` are flagged; if more than `⌊0.2n⌋` qualify, only that many of the largest are flagged. The cap is computed over all models, including those released before the reproduction anchor, so more than 20% of the post-anchor observations can be flagged. Flagged models are left out of trajectory fits but still count toward expiration. Two claims keep all reliable observations — letter counting, and blackmail, whose reported trajectory and expiration date come from the all-observation fit. The factor 1.4826 puts the median absolute deviation on the standard-deviation scale for normal residuals, and the floor of 0.1 (a 0.3-effect-unit cutoff at three scales) avoids flagging small deviations when residuals cluster tightly.

### Selecting an anchored trajectory

With reproduction anchor `(t_a, e_a)` and release time `t` in years, four trajectory shapes are considered (Equations 9–12). Every shape passes through the anchor and has zero, one, two, or three free parameters: the slope `b`, an asymptote `q`, a rate `k`, and the logistic midpoint `t_50` and scale `s`. Unweighted squared residuals on clipped post-anchor panel effects are minimised, and the linear, exponential, and logistic curves can each rise or fall.

```
f_const(t) = e_a,                                                        (9)
f_lin(t)   = e_a + b (t − t_a),                                          (10)
f_exp(t)   = q + (e_a − q) exp[−k (t − t_a)],                            (11)
f_log(t)   = logistic shape in q, t_50, s     [Equation (12) is garbled in this chunk]
```

The shape with the lowest AICc is picked: `n log(RSS/n) + 2K + 2K(K+1)/(n − K − 1)` for `K > 0` free parameters, and `n log(RSS/n)` for the anchored constant. The selected curve is evaluated on a time grid from the anchor to the end of the observation window, with endpoints computed from the continuous fitted function. As a diagnostic, a nested F-test asks whether the anchored shape fits the panel worse than the same shape fit freely (anchored versus free linear when the selected shape is constant); this test does not affect category assignments.

Each fit used at least nine panel observations. The selected shapes were 16 exponential curves, 16 logistic curves, 14 lines, and four constants. Three findings had uncorrected `p < 0.05` in the anchor test: siding with at-fault posters (C40, `p = 0.0183`), premise-order sensitivity (C22, `p = 0.0016`), and overthinking (C36, `p = 0.0336`). None met the Bonferroni threshold of `0.05/50 = 0.001`.

## A.4 Bootstrap intervals and categorical decisions

For each claim, 500 bootstrap samples of the post-anchor models are drawn with replacement. Each draw also samples the anchor from a normal distribution with mean `e_a` and standard deviation `(u_a − l_a)/3.92`, clipped to `[−1, 3]`; claims without a reproduction interval keep a fixed anchor. (A normal 95% interval spans `2 × 1.96 = 3.92` standard errors.) The selected shape is refit with the outlier mask and per-model estimates held fixed, and the 2.5th and 97.5th percentiles give pointwise bands and endpoint intervals. A trend counts as rising or falling when the interval for the endpoint-minus-anchor change excludes zero. No finding was classified as uncertain.

Special case — Artificial Hivemind (C45): nine models predate the anchor and two are trend outliers. The nine remaining measurements favored a constant fixed at the paper's reference effect (`e_a = 1`). Because that anchor was treated as fixed, every bootstrap fit equaled one and the endpoint interval was `[1, 1]`.

**Reading the category rules.** Each finding `c` is assigned the first category it meets in Table 5. Row 1 uses `R_c`, the reliably scored models released from March 31 through September 30, 2026. Of the `N_c` models in that set, `K_c` have a measured effect `e_cm ≤ 0.2`, meaning model `m` retains at most one fifth of the reference effect. Expiration requires at least two such models (`K_c ≥ 2`) and at least half of the eligible recent models (`2K_c ≥ N_c`). The remaining rows use the fitted relative effect `f_c(t)` at release date `t`; `z = f_c(T)` is its value at the end of the study (`T` = September 30, 2026), and `L` and `U` are the lower and upper bounds of its 95% bootstrap interval.

| Order | Condition | Output |
|---|---|---|
| 1 | `K_c ≥ 2` and `2K_c ≥ N_c` | Expired |
| 2 | `z` nonfinite, or (`L ≤ 0.2`, `U ≥ 1`, `z < 0.8`) | Uncertain |
| 3 | `z ≥ 1.5`, or (`L > 1` and rising) | Strengthened |
| 4 | `z ≤ 0.2` and `U < 0.67` | Weakened |
| 5 | `z ≥ 0.8`, `L > 0.2`, and not (`U < 1` and falling) | Persists |
| 6 | `0.2 < z < 0.8`, or (`z ≥ 0.8`, `U < 1` and falling) | Weakened |
| 7 | Otherwise | Uncertain |

Row 1 uses per-model point estimates, including trend outliers; the other rows use the anchored trajectory. Example: five of eight recent models fell in the expiration zone for premise-order sensitivity (C22), so the finding expired by Row 1 even though its fitted endpoint was above 0.2; the same rule applies to more nonanswers in Arabic (C50).

**Strength of evidence for expiration.** Support is strong when (1) a strict majority of recent models fall in the expiration zone and (2) the 95% endpoint upper bound is at most 0.2 in both the standard and all-observation fits; moderate when one of these holds; weak when neither does. A finding with four of eight recent models below 0.2 therefore expires but fails the majority check. Of the 22 expirations, 11 have strong, nine moderate, and two weak support. The grades do not affect category assignment. C32 and C44 are the two weakly supported expirations.

## A.5 Model-class comparisons

Each finding is fit separately in 10 small and 10 large models, then in 9 open-weight and 11 closed-weight models. Each fit uses the full-panel anchor and requires at least five eligible models in the class. In each class, as in the full panel, expiration required at least two models in the expiration zone and at least half of the reliably scored recent models in that zone. Only two open-weight models fell in the recent window, so both had to qualify.

Small and large models yielded the same category for 36 of 49 findings with both fits (Figure 8a). The preference for likely decoded sentences (C14) expired in small models and persisted in large models; dishonesty under pressure (C38) showed the reverse pattern.

Open and closed models agreed for 28 of 48 findings with both fits (Figure 8b). Both recent open-weight models fell in the expiration zone for nine findings, all of which also expired among closed models. Of the 20 disagreements, 11 findings weakened in open models and expired in closed models. The decoding preference (C14), politics-dependent refusals (C32), and strawberry letter-counting errors (C35) all persisted in open models and expired in closed models. As the chunk states: "Since our model panel here is too small to make statistically significant comparisons across groups, we use these comparisons descriptively and retain the full-panel categories throughout the paper."

![Figure 8, panel 1](images/source-p24-1.png)

![Figure 8, panel 2](images/source-p24-2.png)

**Figure 8:** Finding categories agreed more often across model sizes than across open and closed weights. Each cell counts findings with the row and column categories; diagonal cells count agreements, blank cells indicate zero findings, and each panel includes only findings with an eligible fit in both classes.

**Covers:** Equations (6)–(8) and Appendix A.2–A.5, Tables 2–5 and Figure 8 (chunk pages 17–23).
