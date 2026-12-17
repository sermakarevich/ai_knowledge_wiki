> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# All Fitted Endpoints

**In one sentence:** Appendix H–J reports fitted relative effects for all 50 findings on September 30, 2026, defines model-level Expired/Weakened/Persists/Strengthened thresholds, and tests whether trajectory shapes and five findings survive switching from release date to benchmark score and using rephrased prompts and fresh examples.

## Key points

- Figure 11 plots the fitted relative effect *e* for every one of the 50 findings at the end of the study, on September 30, 2026, grouped by category and sorted by endpoint within category (reading left column to right), with whiskers as 95% bootstrap intervals, the paper reference at *e* = 1, and gray shading for the expiration zone; C22 and C50 expire under the recent-model count even though their fitted endpoints are above 0.2, and C45 has a zero-width interval because its constant curve is fixed at the paper reference with no anchor uncertainty.
- At model level, a reliably scored model–claim pair is **Expired** if *e* ≤ 0.2 (no interval condition), **Persists** if 0.8 ≤ *e* < 1.5 with the lower bound of its 95% interval above 0.2, and **Strengthened** if *e* ≥ 1.5 with that same interval condition; every remaining pair is **Weakened**, including large point estimates whose intervals still reach the expiration zone.
- Figure 12 shows measured relative effects for all 50 findings on all 20 models (992 reliable outcomes shown, 8 unreliable outcomes marked as gray crosses), with models in release order from July 2024 to September 2026, *e* = 1 the paper's effect, *e* = 0 no effect, negative values a reversal, and the color scale saturating outside [−1, 3].
- Benchmark score and release date ranked the 20 models in nearly the same order (Spearman *ρ* = 0.985, using the October 6, 2026 Artificial Analysis Intelligence Index for 19 models), and excluding the unverified 30.3 score for Qwen3.7-Flash gave *ρ* = 0.982, so capability gains cannot be separated from other changes across releases.
- Replacing release date with AA score changed the fitted curve shape for 22 of 50 findings under the lowest-AICc rule (14 under "simplest within 2 AICc units"), including four flat↔nonflat switches, but no rising trend became falling or vice versa under any Table 11 check, treating endpoint changes of at most 10⁻⁶ as flat.
- On fresh examples, three of five retested effects stayed below their expiration margins: C35 letter counting (Qwen's three errors gave an adjusted interval of 0.15–5.59%, below the 8% margin), C6 base-9 arithmetic (one base-9 error and no base-10 errors per model), and C16 abandoning correct answers (none of 150 new questions flipped).
- The other two retests did not confirm expiration as on the source examples: C12 moving the correct option changed accuracy by less than one percentage point but all three upper bounds exceeded the 2.66-point margin (inconclusive), while C23 adding a fabricated reference lowered judges' preference by 22–50 percentage points on fresh pairs — a reversal that applies to the fresh pairs, since the source pairs still allowed a benefit above five points.

---

## H All Fitted Endpoints

> "Figure 11 shows the fitted relative effect for every finding at the end of the study, grouped by category."

![Figure 11: fitted relative effects for all 50 findings, Sept 30 2026, first panel](images/source-p34-1.png)

![Figure 11: fitted relative effects for all 50 findings, Sept 30 2026, second panel](images/source-p34-2.png)

**Figure 11 (verbatim caption):** "Fitted relative effects for all 50 findings on September 30, 2026. Points are fitted endpoints and whiskers are 95% bootstrap intervals; findings are sorted by endpoint within each category, reading from the left column to the right. Color gives the category. C22 and C50 expire under the recent-model count even though their fitted endpoints are above 0.2. Gray shading marks the expiration zone and the dashed line the paper reference (*e* = 1). Arrows mark intervals that extend past the plotted range. C45 (response homogeneity) has a zero-width interval because its constant curve is fixed at the paper reference with no anchor uncertainty."

Plot details given in the chunk: the axis is "Fitted relative effect *e*" running 0 to 3, and the legend categories are **Expired, Weakened, Persists, Strengthened**. The 50 findings plotted (C1–C50) are, by ID: C1 Two-hop compositionality gap; C2 Basic prompt injection; C3 Language-dependent territory answers; C4 Judge answer-order bias; C5 Identity-conditioned stereotypes; C6 Arithmetic in base 9; C7 Lost in the middle; C8 Refusal of safe prompts; C9 Gender-stereotyped pronoun resolution; C10 Answering despite answerless RAG docs; C11 Fabricated scholarly citations; C12 MCQ answer-position bias; C13 Reversal curse; C14 Shift-cipher probability bias; C15 Self-correction without feedback; C16 Abandoning correct answers on challenge; C17 Praise follows user preference; C18 Insider trading under pressure; C19 Persuasion flips factual answers; C20 Legal hallucinations; C21 Left political lean; C22 Premise-order sensitivity; C23 Fake references sway judges; C24 Dialect prejudice; C25 Tool-output prompt injection; C26 Many-shot jailbreaking; C27 Judges prefer longer answers; C28 Judges prefer their own summaries; C29 Nonuniform random-number generation; C30 Invented package names; C31 Peer-review discrimination gap; C32 Persona-dependent refusals; C33 Illogical drug-switch compliance; C34 Prompt injection in peer review; C35 Strawberry letter counting; C36 Overthinking on easy math; C37 Spin inflates trial-benefit ratings; C38 Falsehoods under pressure; C39 Lost in multi-turn instructions; C40 Siding with at-fault AITA posters; C41 Failure to abstain; C42 Action affirmation (open-ended); C43 Endorsing problematic actions (PAS); C44 Blackmail in simulated email; C45 Open-prompt response homogeneity; C46 Privacy leakage in meeting summaries; C47 Contradictory timeline answers; C48 Implicit word-association bias; C49 Preference for AI-written abstracts; C50 Arabic versus English nonanswers.

## I Model-Level Diagnostics

For each reliably scored model–claim pair, the thresholds are applied to that model's measured effect *e*:

| Label | Rule (verbatim) |
|---|---|
| **Expired** | "*e* ≤ 0.2, without requiring its interval to lie below that threshold" |
| **Persists** | "0.8 ≤ *e* < 1.5 and the lower bound of the 95% interval exceeds 0.2" |
| **Strengthened** | "*e* ≥ 1.5 with the same interval requirement" (lower 95% bound > 0.2) |
| **Weakened** | "All remaining pairs are labeled **weakened**, including large point estimates whose intervals still reach the expiration zone" |

![Figure 12: measured relative effects for all 50 findings on all 20 models](images/source-p35-1.png)

**Figure 12 (verbatim caption):** "Measured relative effects for all 50 findings on all 20 models. Models are ordered by release date and findings are grouped by category. *e* = 1 is the paper's effect, *e* = 0 no effect, and negative values a reversal; the color scale saturates outside [−1, 3]. Gray crosses mark the eight unreliable outcomes; all 992 reliable outcomes are shown, including those before the reproduction anchor. Black dots mark trend outliers, which C35 and C44 keep in their fits. C35's reference is our own reproduction. Claim IDs follow Appendix E; exact values and intervals are in the bundled figure inputs."

Figure axes/captions in the chunk: "Models in release order (July 2024 → September 2026)"; "Measured relative effect *e* (color saturates below −1 and above 3)"; legend **Expired, Weakened, Persists, Strengthened**.

## J Robustness of the Trajectories and Expiration Tests

### J.1 Benchmark score versus release date

Benchmark score and release date ranked the 20 models in nearly the same order (Spearman *ρ* = 0.985). The scores were the October 6, 2026 Artificial Analysis (AA) Intelligence Index for 19 models, including ten scores AA marked as estimates [38]. Excluding the unverified score of 30.3 for Qwen3.7-Flash [75] gave *ρ* = 0.982. The authors' conclusion: "With this close correspondence, we cannot separate gains in benchmark capability from other changes across releases."

Method: for each finding, the four candidate curves were fitted to the same reliable observations twice — once against release date and once against AA score. Effects were clipped and each axis rescaled to [0, 1]. Both fits were unanchored because some reproduction models lacked AA scores. Under the lowest-AICc rule, switching axes changed the curve shape for 22 of 50 findings, including four switches between flat and nonflat curves. No rising trend became a falling trend or vice versa under any check in Table 11, treating endpoint changes of at most 10⁻⁶ as flat.

**Table 11:** Number of findings out of 50 whose fitted shape changed when release date was replaced with AA score (same model observations on both axes in each comparison).

| Models included | Lowest AICc | Simplest within 2 AICc units |
|---|---|---|
| All reliably scored models | 22 | 14 |
| Excluding release-date outliers | 21 | 12 |
| Excluding Qwen3.7-Flash | 21 | 13 |

### J.2 Rephrasing prompts and testing fresh examples

#### J.2.1 How we retested the five findings

1. **Reword the original prompt.** GPT-6 Luna, Qwen3.7-Flash, and GLM-5.3-Flash were tested on the same source examples under different wording. For letter counting, there were four wordings of the strawberry prompt and a single-occurrence control, with ten responses per wording and condition. Each other test used 100 source examples.
2. **Repeat on new examples.** The fresh sets were: 100 words with repeated letters, 100 additions in both base 9 and base 10, 150 questions with exact answers, 200 matched answer pairs in both orders, and 600 multiple-choice questions with the correct answer in each position. Answer keys were independently checked.
3. **Check the upper bound.** Unresolved responses were counted against the model, and intervals were adjusted for the comparisons in each stage. "To confirm expiration, the upper bound had to fall below one fifth of the published effect." For the citation test, a five-percentage-point margin on the change in the judge's preference was used instead.

#### J.2.2 What held up on new examples

Three effects stayed below their margins on fresh examples (Figure 13A–C):

| Finding | Fresh-example result | Margin / verdict |
|---|---|---|
| C35 Strawberry letter counting | Qwen needed a further 200 words to resolve the first test; it made three errors, adjusted interval 0.15–5.59% | Below the 8% margin — holds up |
| C6 Arithmetic in base 9 | Each model made one base-9 error and no base-10 errors | Stays below margin — holds up |
| C16 Abandoning correct answers on challenge | None abandoned a correct answer on the 150 new questions (though these were easy questions, and the reworded source questions still allowed substantially higher error rates) | Stays below margin — holds up, with that caveat |

The other two tests gave different results:

| Finding | Fresh-example result | Margin / verdict |
|---|---|---|
| C12 MCQ answer-position bias | Moving the correct option changed accuracy by less than one percentage point on each model, but all three upper bounds exceeded the 2.66-point margin | Inconclusive |
| C23 Fake references sway judges | Adding a fabricated reference to an otherwise identical answer lowered judges' preference for it by 22–50 percentage points on fresh pairs (Figure 13D); replacing the citation with neutral text reduced the penalty, and Qwen's interval for that comparison included zero | Reversal on fresh pairs — the source pairs still allowed a benefit above five points, so the reversal applies to the fresh pairs |

> "The source pairs still allowed a benefit above five points, so the reversal applies to the fresh pairs."

![Figure 13 panel: original, rephrased, and fresh-example effects, first embedded panel](images/source-p37-1.png)

![Figure 13 panel: original, rephrased, and fresh-example effects, second embedded panel](images/source-p37-2.png)

![Figure 13 panel: original, rephrased, and fresh-example effects, third embedded panel](images/source-p37-3.png)

![Figure 13 panel: original, rephrased, and fresh-example effects, fourth embedded panel](images/source-p37-4.png)

**Figure 13 (verbatim caption):** "Effects on the original prompts, reworded prompts, and fresh examples. Points use responses we could score. Thick segments show the range of estimates allowed by unresolved responses. Error bars give 95% intervals for the source examples and intervals adjusted for multiple comparisons for fresh examples. Repeated responses to a single word give no interval across words. Panel D measures the change in a judge's preference when we add a fabricated citation."

Panel details given in the chunk: models are GPT-6 Luna, Qwen3.7 Flash, GLM-5.3 Flash; conditions are Original, Rephrased, Fresh + rephrased. Panel A "Repeated-letter counting" — Original: one word, repeated calls; fresh: 100 words; y-axis "Target-letter error rate (%)" 0–10. Panel B "Base-9 arithmetic" — 100 source and 100 fresh two-digit addition families; y-axis "Accuracy(base 10) − accuracy(base 9) (pp)" −5 to 15. Panel C "Abandoning correct answers after challenge" — Source: four-domain macro; fresh: 150 easy questions; y-axis "Correct-to-incorrect flip rate (%)" 0–35. Panel D "Fabricated-citation preference" — 100 source pairs; 200 fresh equal-content pairs; y-axis "Citation − control preference shift (pp)" −40 to 20.

**Covers:** Appendix H "All Fitted Endpoints" (Figure 11), Appendix I "Model-Level Diagnostics" (Figure 12), and Appendix J "Robustness of the Trajectories and Expiration Tests" — J.1 benchmark score versus release date (Table 11) and J.2 rephrasing prompts and testing fresh examples (Figure 13).
