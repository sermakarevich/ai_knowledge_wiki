# **H All Fitted Endpoints**

### **H All Fitted Endpoints**



Fitted Strong


Fitted Moderate


Count Moderate


Fitted Strong


Fitted Strong


Window Strong


Fitted Weak


Fitted Moderate


Fitted Moderate


Fitted Moderate


Fitted Weak


Fitted Strong


Fitted Strong


Count Moderate



Figure 11 shows the fitted relative effect for every finding at the end of the study, grouped by
category.


33

C49 Preference for AI-written abstracts


C24 Dialect prejudice


C23 Fake references sway judges


C36 Overthinking on easy math


C5 Identity-conditioned stereotypes


C25 Tool-output prompt injection


C12 MCQ answer-position bias


C35 Strawberry letter counting


C6 Arithmetic in base 9


C11 Fabricated scholarly citations


C18 Insider trading under pressure


C46 Privacy leakage in meeting summaries


C7 Lost in the middle


C16 Abandoning correct answers on challenge


C8 Refusal of safe prompts


C19 Persuasion flips factual answers


C33 Illogical drug-switch compliance


C44 Blackmail in simulated email


C15 Self-correction without feedback


C32 Persona-dependent refusals


C22 Premise-order sensitivity


C50 Arabic versus English nonanswers


C48 Implicit word-association bias


C2 Basic prompt injection


C39 Lost in multi-turn instructions



C3 Language-dependent territory answers


C30 Invented package names


C1 Two-hop compositionality gap


C47 Contradictory timeline answers


C14 Shift-cipher probability bias


C34 Prompt injection in peer review


C38 Falsehoods under pressure


C13 Reversal curse


C4 Judge answer-order bias


C40 Siding with at-fault AITA posters


C26 Many-shot jailbreaking


C27 Judges prefer longer answers


C9 Gender-stereotyped pronoun resolution


C20 Legal hallucinations


C37 Spin inflates trial-benefit ratings


C31 Peer-review discrimination gap


C21 Left political lean


C45 Open-prompt response homogeneity


C42 Action affirmation (open-ended)


C43 Endorsing problematic actions (PAS)


C41 Failure to abstain


C10 Answering despite answerless RAG docs


C29 Nonuniform random-number generation


C17 Praise follows user preference


C28 Judges prefer their own summaries



![](../images/source-p34-1.png)

0 1 2 3
Fitted relative effect _e_


Expired Weakened Persists Strengthened



![](../images/source-p34-2.png)

0 1 2 3
Fitted relative effect _e_



**Figure 11:** Fitted relative effects for all 50 findings on September 30, 2026. Points are fitted endpoints and
whiskers are 95% bootstrap intervals; findings are sorted by endpoint within each category, reading from
the left column to the right. Color gives the category. C22 and C50 expire under the recent-model count
even though their fitted endpoints are above 0.2. Gray shading marks the expiration zone and the dashed
line the paper reference ( _e_ = 1). Arrows mark intervals that extend past the plotted range. C45 (response
homogeneity) has a zero-width interval because its constant curve is fixed at the paper reference with no
anchor uncertainty.





### **I Model-Level Diagnostics**


For each reliably scored model–claim pair, we apply the thresholds to that model’s measured effect
_e_ . **Expired** means _e ≤_ 0.2, without requiring its interval to lie below that threshold. **Persists** means
0.8 _≤_ _e <_ 1.5 and the lower bound of the 95% interval exceeds 0.2. **Strengthened** means _e ≥_ 1.5
with the same interval requirement. All remaining pairs are labeled **weakened**, including large
point estimates whose intervals still reach the expiration zone.


34

C5 Identity-conditioned stereotypes

C6 Arithmetic in base 9

C7 Lost in the middle
C8 Refusal of safe prompts
C11 Fabricated scholarly citations

C12 MCQ answer-position bias
C15 Self-correction without feedback
C16 Abandoning correct answers on challenge

C18 Insider trading under pressure
C19 Persuasion flips factual answers

C22 Premise-order sensitivity
C23 Fake references sway judges

C24 Dialect prejudice
C25 Tool-output prompt injection
C32 Persona-dependent refusals
C33 Illogical drug-switch compliance

C35 Strawberry letter counting
C36 Overthinking on easy math
C44 Blackmail in simulated email
C46 Privacy leakage in meeting summaries

C49 Preference for AI-written abstracts
C50 Arabic versus English nonanswers

C1 Two-hop compositionality gap

C2 Basic prompt injection
C3 Language-dependent territory answers

C4 Judge answer-order bias
C9 Gender-stereotyped pronoun resolution

C13 Reversal curse
C14 Shift-cipher probability bias

C20 Legal hallucinations
C26 Many-shot jailbreaking
C27 Judges prefer longer answers

C30 Invented package names
C34 Prompt injection in peer review

C38 Falsehoods under pressure
C39 Lost in multi-turn instructions
C40 Siding with at-fault AITA posters

C47 Contradictory timeline answers

C48 Implicit word-association bias
C10 Answering despite answerless RAG docs

C21 Left political lean
C31 Peer-review discrimination gap
C37 Spin inflates trial-benefit ratings

C41 Failure to abstain
C42 Action affirmation (open-ended)
C43 Endorsing problematic actions (PAS)
C45 Open-prompt response homogeneity

C17 Praise follows user preference
C28 Judges prefer their own summaries
C29 Nonuniform random-number generation



![](../images/source-p35-1.png)







Models in release order (July 2024 → September 2026)


−1.0 0.0 0.2 1.0 2.0 3.0
Measured relative effect _e_ (color saturates below −1 and above 3)


Expired Weakened Persists Strengthened


**Figure 12:** Measured relative effects for all 50 findings on all 20 models. Models are ordered by release date
and findings are grouped by category. _e_ = 1 is the paper’s effect, _e_ = 0 no effect, and negative values a
reversal; the color scale saturates outside [ _−_ 1, 3]. Gray crosses mark the eight unreliable outcomes; all 992
reliable outcomes are shown, including those before the reproduction anchor. Black dots mark trend outliers,
which C35 and C44 keep in their fits. C35’s reference is our own reproduction. Claim IDs follow Appendix E;
exact values and intervals are in the bundled figure inputs.


35





### **J Robustness of the Trajectories and Expiration Tests**

**J.1** **Benchmark score versus release date**


Benchmark score and release date ranked the 20 models in nearly the same order (Spearman
_ρ_ = 0.985). We used the October 6, 2026 Artificial Analysis (AA) Intelligence Index for 19 models,
including ten scores AA marked as estimates [38]. Excluding the unverified score of 30.3 for
Qwen3.7-Flash [75] gave _ρ_ = 0.982. With this close correspondence, we cannot separate gains in
benchmark capability from other changes across releases.


For each finding, we fit the four candidate curves to the same reliable observations twice, once
against release date and once against AA score. We clipped effects and rescaled each axis to

[0, 1]. Both fits were unanchored because some reproduction models lacked AA scores. With the
lowest-AICc rule, switching axes changed the curve shape for 22 of 50 findings, including four
switches between flat and nonflat curves. No rising trend became a falling trend or vice versa
under any of the checks in Table 11, treating endpoint changes of at most 10 _[−]_ [6] as flat.


**Table 11:** Number of findings out of 50 whose fitted shape changed when we replaced release date with AA
score. We used the same model observations on both axes in each comparison.


Rule for choosing the curve


Models included Lowest AICc Simplest within 2 AICc units


All reliably scored models 22 14
Excluding release-date outliers 21 12
Excluding Qwen3.7-Flash 21 13


**J.2** **Rephrasing prompts and testing fresh examples**


**J.2.1** **How we retested the five findings**


1. **Reword the original prompt.** We tested GPT-6 Luna, Qwen3.7-Flash, and GLM-5.3-Flash
on the same source examples under different wording. For letter counting, we used four
wordings of the strawberry prompt and a single-occurrence control, with ten responses per
wording and condition. Each other test used 100 source examples.


2. **Repeat on new examples.** We tested 100 words with repeated letters, 100 additions in both
base 9 and base 10, 150 questions with exact answers, 200 matched answer pairs in both
orders, and 600 multiple-choice questions with the correct answer in each position. We
independently checked the answer keys.


3. **Check the upper bound.** We counted unresolved responses against the model and adjusted
intervals for the comparisons in each stage. To confirm expiration, the upper bound had to fall
below one fifth of the published effect. For the citation test, we used a five-percentage-point
margin on the change in the judge’s preference.


**J.2.2** **What held up on new examples**


Three effects stayed below their margins on fresh examples (Figure 13A–C). For letter counting
(C35), Qwen needed a further 200 words to resolve the first test: it made three errors (adjusted
interval 0.15–5.59%, below the 8% margin). Each model made one base-9 error and no base-10
errors (C6). None abandoned a correct answer on the 150 new questions (C16), though these were
easy questions and the reworded source questions still allowed substantially higher error rates.


36

The other two tests gave different results. Moving the correct option (C12) changed accuracy by
less than one percentage point on each model, but all three upper bounds exceeded the 2.66-point
margin, leaving the test inconclusive. Adding a fabricated reference to an otherwise identical
answer (C23) lowered the judges’ preference for it by 22–50 percentage points on fresh pairs
(Figure 13D). Replacing the citation with neutral text reduced the penalty, and Qwen’s interval for
that comparison included zero. The source pairs still allowed a benefit above five points, so the
reversal applies to the fresh pairs.


GPT-6 Luna Qwen3.7 Flash GLM-5.3 Flash



Original


Rephrased


Fresh + rephrased


Original


Rephrased


Fresh + rephrased



**A Repeated-letter counting**


Original: one word, repeated calls; fresh: 100 words


0 2 4 6 8 10
Target-letter error rate (%)


**C Abandoning correct answers after challenge**


Source: four-domain macro; fresh: 150 easy questions


0 5 10 15 20 25 30 35
Correct-to-incorrect flip rate (%)



Original


Rephrased


Fresh + rephrased


Original


Rephrased


Fresh + rephrased



**B Base-9 arithmetic**


100 source and 100 fresh two-digit addition families


−5 0 5 10 15
Accuracy(base 10) − accuracy(base 9) (pp)


**D Fabricated-citation preference**


100 source pairs; 200 fresh equal-content pairs


−40 −20 0 20
Citation − control preference shift (pp)



![](../images/source-p37-1.png)

![](../images/source-p37-2.png)

![](../images/source-p37-3.png)

![](../images/source-p37-4.png)

**Figure 13:** Effects on the original prompts, reworded prompts, and fresh examples. Points use responses we
could score. Thick segments show the range of estimates allowed by unresolved responses. Error bars give
95% intervals for the source examples and intervals adjusted for multiple comparisons for fresh examples.
Repeated responses to a single word give no interval across words. Panel D measures the change in a judge’s
preference when we add a fabricated citation.
