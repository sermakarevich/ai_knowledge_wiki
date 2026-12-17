> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 4 Results

**In one sentence:** Across 50 findings, 22 expired and 17 weakened while only 8 persisted and 3 strengthened, with a median expiration time of 14.7 months among the expired claims and expiration conclusions that largely survive changes to the fit axis, prompts, and examples.

## Key points
- Of 50 findings, 22 (44%) expired, 17 (34%) weakened, 8 (16%) persisted, and 3 (6%) strengthened; none of the nine reasoning claims persisted or strengthened — five expired and four weakened.
- Among the 22 expired claims, time from publication to estimated expiration has a median of 14.7 months and ranges from about one month to roughly three years, even within the same research area.
- Accounting for claims not yet expired, an estimated 4% of all 50 claims had expired six months after publication, 16% after one year, and 39% after two years, while the share still at full strength ($e \geq 0.8$) fell from 64% to 47% to 31%.
- Weakened claims retain very different amounts of their original effect — about one quarter for basic prompt injection (C2) and implicit word-association bias (C48), about one half for the reversal curse (C13), and nearly three quarters for legal hallucinations (C20).
- The three strengthened findings have fitted effects about 2.36× (judges' self-preference, C28), 1.85× (praise following a user's preference, C17), and 1.70× (nonuniform random-number generation, C29) their reference magnitudes.
- Expiration-zone counts rise from 5 of 50 for GPT-4o mini (July 2024) to 30 of 50 for GPT-6.1 Sol (September 2026), but among July–September 2026 models the expired count ranges from 11 (DeepSeek V4 Pro) to 30 (GPT-6.1 Sol) without aligning neatly with provider or size.
- In the fabricated-citations case study (C11), a checker flagged 59% of 210 GPT-3.5 Turbo references versus the paper's 55%, but only 1% of Claude Sonnet 5.5 references and 0% of GPT-6.1 Sol references in the reproduction.

---
## 4.1 Most tested findings have expired or weakened

Across the panel, the classifications were:

| Classification | Count | Share of 50 |
|---|---:|---:|
| Expired | 22 | 44% |
| Weakened | 17 | 34% |
| Persistent | 8 | 16% |
| Strengthened | 3 | 6% |

Persistence varies by topic:

- **Reasoning:** none of the nine reasoning claims persists or strengthens; five have expired and four have weakened.
- **Sycophancy and deception:** six of eleven claims have expired.
- **Models as judges, reviewers, and raters:** three of the ten claims persist or strengthen.
- **Social bias, culture, and simulated populations:** of the seven claims, only the political lean (C21 [19]) persists; three have weakened, including gender-stereotyped pronoun resolution (C9 [20]) and implicit association bias (C48 [21]); the other three have expired, including harsher judgments of speakers of African American English (C24 [22]), stereotyped personas of Black women (C5 [23]), and more nonanswers in Arabic than in English (C50 [24]).
- The African American English effect (C24) even reverses direction in the fitted trend, with its interval entirely below zero.
- The three strengthened claims concern judges' self-preference (C28 [3]), praise that follows a user's preference (C17 [9]), and nonuniform random-number generation (C29 [25]).

**Zooming into expired claims.** The 22 expired claims mostly concern capability failures, such as counting letters, doing arithmetic in other bases, finding facts in the middle of long contexts, fabricating citations, and abandoning correct answers when challenged. Other kinds of findings have also faded, including leaking private details from meeting summaries and preferring AI-written abstracts; the latter reverses direction in the fitted trend rather than merely fading to zero.

The 17 weakened claims include structural reasoning limits such as the reversal curse, two-hop questions, and multi-turn instructions, together with residual social biases, judges' preference for longer answers, invented package names, niche-domain hallucinations, and susceptibility to jailbreaks and prompt injection.

Of the 8 claims that persist and the 3 that strengthened, three concern models as judges or reviewers: favoring their own answers (C28), scoring accepted and rejected papers alike (C31 [26]), and rating spun trial abstracts more highly (C37 [27]). Three concern agreeing with or flattering the user (C17, C42 [28], C43 [28]), and two concern sameness: near-identical answers to open prompts (C45 [29]) and nonuniform random numbers (C29). The remaining three concern answering when the model should decline (C10 [30], C41 [31]) and a left political lean (C21).

## 4.2 Expiration times vary across findings

Among the 22 expired claims (Figure 4), the estimated time from publication to expiration has a median of 14.7 months, with individual lifetimes ranging from about one month to roughly three years, even within the same research area.

Because those summaries exclude claims that have not expired, the share of all 50 claims expired at each age was also estimated accounting for claims not yet expired at the end of observation:

| Time since publication | Share expired | Share still at full strength ($e \geq 0.8$) | Claims old enough to be measured |
|---|---:|---:|---:|
| 6 months | 4% | 64% | 47 |
| 1 year | 16% | 47% | 45 |
| 2 years | 39% | 31% | 36 |

> "Areas that expire faster on average tend to be those optimized for in post-training pipelines, whereas areas centered on bias and judgment take longer to expire."

The “Science, research ideas & peer review” area contains only one expired claim, on fabricated citations (C11 [1]). Older findings have also had longer to age: 11 of 21 claims from 2022–23 and 9 of 19 from 2024 have expired, compared with 2 of 10 from 2025. Despite this, four of the earliest claims tested (C1 [32], C2 [33], C3 [34], C4 [35]) are still not expired today.

## 4.3 How much of each effect remains today?

Claims in the same category can still differ widely in how much of their effect remains:

| Claim | Fitted effect relative to reference magnitude |
|---|---:|
| Basic prompt injection (C2) | about one quarter |
| Implicit word-association bias (C48) | about one quarter |
| Reversal curse (C13 [2]) | about one half |
| Legal hallucinations (C20 [36]) | nearly three quarters |

Some reasoning failures have shrunk without disappearing. On two-hop questions (C1), Claude Sonnet 5.5 still answers about one in ten (10%) incorrectly even when it answers both single-hop sub-questions correctly, compared with 43% for ChatGPT in the original paper. Appendix H shows where each claim stands as of September 30, 2026, the last date on which any of the tested models was released.

At the other end of the range, the fitted effects of the three strengthened findings are:

| Claim | Fitted effect relative to reference magnitude |
|---|---:|
| Self-preference (C28) | 2.36× |
| Praise following a user's preference (C17) | 1.85× |
| Nonuniform random numbers (C29) | 1.70× |

For self-preference, the reference is small with a 4.6-percentage-point difference between GPT-4's preference for its own summaries and GPT-3.5's preference for those same summaries.

## 4.4 Recent models differ on the same tests

From GPT-4o mini, the earliest model tested (July 2024), to GPT-6.1 Sol, the latest (September 2026), the number of claims in the expiration zone rises from 5 to 30 of 50, while the number that still hold or have strengthened falls from 30 to 11 (Figure 5). However, release date alone does not determine this pattern:

| Model (released July–September 2026) | Expired count (of 50) |
|---|---:|
| DeepSeek V4 Pro | 11 |
| Qwen3.7-Flash | 14 |
| GLM-5.3-Flash | 19 |
| GPT-6 Luna | 25 |
| GPT-6.1 Sol | 30 |

These differences do not align neatly with model provider or size. Comparing two of the latest models:

- For self-preference (C28), Claude Sonnet 5.5's effect is close to the paper's magnitude ($e = 1.09$), whereas GPT-6.1 Sol's is larger ($e = 2.88$).
- For preference for longer answers (C27 [37]), the pattern reverses, with Sonnet retaining the effect ($e = 1.12$) and Sol's point estimate near the expiration value ($e = 0.09$).
- Both latest models retained some tendencies, with both showing stronger-than-reference praise following a user's preference (C17; $e = 1.85$) and both remaining highly nonuniform when asked for random numbers (C29; $e = 1.87$).

Appendix I gives individual measurements.

## 4.5 Case study on hallucinated references

The citation example (C11) examines what a declining effect looks like. The measured outcome is the share of references that cite nonexistent works.

In the original results:

- Among the invented articles from both GPT-3.5 and GPT-4, only 2% named a nonexistent journal; the rest named real journals, giving readers plausible-looking citations to works that did not exist.
- Fabrication varied by publication type: 73% of GPT-3.5's cited journal articles were invented.
- GPT-4 improved on GPT-3.5 but still fabricated 18% of its references overall.

We repeated the paper's literature-review prompts across 42 topics, on GPT-3.5 Turbo, the closest available reproduction model, and on each panel model, and checked the generated references against bibliographic databases. The checker flagged 59% of the 210 GPT-3.5 Turbo references, close to the paper's 55%, giving a comparable starting point for measuring change.

| Model | Share of references flagged as fabricated |
|---|---:|
| GPT-3.5 Turbo (reproduction) | 59% of 210 references |
| Claude Sonnet 5.5 | 1% |
| GPT-6.1 Sol | 0% |

The high fabrication rate in the original study has largely disappeared in most recent models under these prompts, although some model-level exceptions remain, such as with Qwen3.7-Flash (Figure 6). On the gap-year prompt, all 5 of GPT-3.5 Turbo's references were invented: generic author names, real journals, and papers that do not exist. The recent models in Supplementary Figure 9 cite real studies, such as Martin (2010) in the *Journal of Educational Psychology*.

## 4.6 Robustness of expiration

### Choice of fit

Including trend outliers in the fits left all 50 classifications unchanged. Because newer models also tend to score higher on capability benchmarks, unanchored fits to the same models were compared using either release date or the Artificial Analysis Intelligence Index [38] as the progress axis (Figure 7). Switching axes changed the selected curve shape for 22 findings, including four that switched between flat and nonflat trends, but no rising trend became a falling trend or vice versa (Appendix J.1).

Both fits used the same recent-model count to classify the 22 expired findings. Among the 28 findings whose classification could change with the choice of axis, only one did:

| Fit | Expired or weakened |
|---|---:|
| Unanchored release-date fit | 36 |
| Benchmark-score (capability-axis) fit | 37 |
| Main analysis | 39 |

For C37, which found that spin in trial abstracts inflates LLM ratings of treatment benefit, the fitted endpoint retained 93% of the original effect on the release-date axis (persists) and 77% on the capability axis (weakened).

![Figure 7 panel](images/source-p10-1.png)
![Figure 7 panel](images/source-p10-2.png)
![Figure 7 panel](images/source-p10-3.png)
![Figure 7 panel](images/source-p10-4.png)
![Figure 7 panel](images/source-p10-5.png)
![Figure 7 panel](images/source-p10-6.png)
![Figure 7 panel](images/source-p10-7.png)
![Figure 7 panel](images/source-p10-8.png)
![Figure 7 panel](images/source-p10-9.png)
![Figure 7 panel](images/source-p10-10.png)

**Figure 7:** Twelve findings illustrate how effects change across releases. Dots show individual models; colored curves show the fitted trend. Black diamonds mark our reproductions on original or substitute models. Bands and whiskers show 95% intervals; hollow points are excluded from the fit. Shading marks the expiration zone. *Premise-order sensitivity expires by recent-model count. †The blackmail fit includes all reliable, date-eligible models.

### Fixed prompts and examples

Because each reproduction uses fixed prompts and examples, its apparent expiration could be implementation-specific. Fixed evaluations can become stale as models improve [10, 39], i.e., later models may have memorized the examples or been explicitly patched against the published failure, even if the underlying behavior persists on nearby inputs.

To test whether expiration extended beyond those exact tests, five findings were retested on three recent models using reworded instructions and fresh examples that preserved the original comparisons. Three effects stayed small — for example, each model made one base-9 but no base-10 errors across 100 fresh additions — while position bias was inconclusive and adding a fabricated citation made judges less likely to prefer an answer on the fresh pairs (Appendix J.2).

### Cross-claim correlations

Several findings could reflect the same underlying improvement across models, so correlations between claims across the model panels were tested. After accounting for release date, models with fewer reasoning errors also gave up correct factual answers less often [9, 40], but showed little corresponding change in social agreement with users (mean correlations 0.268 and −0.064, respectively). Citation fabrication also tracked preference for AI-written abstracts ($\rho = 0.755$), although the association fell short of the multiple-testing threshold.

> "These exploratory results suggest some overlap among the behaviors we count as separate findings (Appendices K.1 and K.2), but more systematic work is needed to make any broad claims about capability overlap."

**Covers:** Section 4, §§4.1–4.6 (“4 Results”)
