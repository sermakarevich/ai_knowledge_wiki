> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# The Shelf Life of LLM Findings — Intermediate

## The problem

Engineers inherit LLM findings as quotations: a model cannot reverse a learned relation,
invents references, or favours its own answers as a judge. Those statements are copied into
design documents, risk reviews, and procurement decisions as properties of LLMs in general,
although each was measured on particular models, prompts, and scoring rules at a particular
time. The paper asks how long such a claim remains true, which claims need updating first, and
how a team should retest a claim when a newer model arrives.

The motivating example is fabricated literature-review references. A 2023 study found 55% of
ChatGPT references fabricated, against a no-effect baseline of 0% fabricated. On the same 42
prompts, the authors' checker flagged 59% of GPT-3.5 Turbo references, close to the original
55%, but about 1% for Claude Sonnet 5.5 and 0% for GPT-6.1 Sol, compared with that 59%
reproduction rate. A policy written against the older rate targets a failure that, on those
prompts, has largely disappeared in newer models, without saying whether it survives on fresh,
unpublished prompts.

The authors therefore re-evaluated 50 published findings on 20 models from eight developers
released between July 2024 and September 2026, covering more than 1,000 model–claim
combinations, each compared with its source paper's reported effect. For a working engineer,
the point is practical: treat a finding as an observation tied to a model version and date,
budget for retesting it, and expect the shelf life to vary by topic rather than trusting one
rule of thumb.

## Main ideas

1. **A cross-generation retrospective panel:** Literature-search agents mined published claims
   testable by prompting alone with simple automatic evaluation and without new human ratings,
   without selecting for claims believed to have persisted or expired. From 189 candidates
   found, compared with the final retained set, the authors kept 50 findings spanning
   sycophancy and deception (11 of 50 compared with reasoning at 9 of 50), social bias and
   culture (7 of 50), judges and evaluation (6 of 50), safety (5 of 50), factuality (4 of 50),
   science and peer review (4 of 50), output diversity (2 of 50), and long context and agents
   (2 of 50). Every finding was run on the same 20-model panel, so claims are compared across
   generations, not against one convenient successor.

2. **A reproduction-first protocol:** Before measuring change, each paper's effect was
   reproduced with its own prompts, scoring rules, and comparisons, reusing source materials
   where available. Of 48 claims in the numerical comparison, 25 used an exact model match
   compared with 18 same-family substitutes and 5 close proxies, and 43 of 48 reproduced within
   magnitude-or-uncertainty tolerance compared with 5 of 48 that were one-sided, meaning
   stronger in the same direction. Reproducing first separates a fragile original result from a
   solid result that newer models have overturned.

3. **A common retention scale and expiration rule:** Each model's outcome was normalized
   between the paper's reported outcome and the no-effect outcome, giving a relative effect of
   1 for matching the paper compared with 0 for no effect, values above 1 for a stronger effect
   in either direction of the raw metric, and negative values for a reversal compared with the
   published direction. A model is in the expiration zone at one fifth or less of the reference
   effect compared with the full reference effect, and a claim is expired when at least half of
   reliably scored models released from March 31 to September 30, 2026 are in that zone,
   compared with fewer than half retaining more than one fifth. Losing at least four fifths of
   the published effect, compared with retaining it, is expiration.

4. **Reduced paired test designs:** Running every source example on the full panel was
   estimated at about $106,000 at October 2026 API prices, compared with $1,430 after
   subsampling already-collected reproduction responses to the smallest complete-unit subset
   that still detected the effect, estimated its size precisely, and preserved differences
   between models across all 50 findings and 20 models. Subsets had to recover the effect in at
   least 90% of draws compared with fewer than 90%, keep median precision within one fifth of
   the published-to-no-effect distance compared with a wider interval, and keep the cross-model
   ranking correlation at or above 0.9 against the full-set ranking compared with a lower
   correlation. This makes periodic retesting affordable rather than aspirational.

5. **Trajectory fitting and shelf-life estimation:** For each claim, a curve over release date
   was fitted through the reproduction effect at the reproduction model's release date, using
   panel models released at or after that anchor and choosing among constant, linear,
   exponential, and logistic shapes by lowest corrected AIC compared with the other shapes,
   refitted on 500 bootstrap samples compared with the single observed panel for 95% intervals
   compared with point estimates alone. Recent-model counts decided expiration first; fitted
   endpoints then classified the rest as strengthened, persistent, or weakened compared with
   their references. Expiration dates came from sustained entry into the expiration zone, a
   window midpoint when the effect was already below threshold at the first eligible model
   compared with later models, or an earliest-release recent-model rule, and a Kaplan–Meier
   estimate compared the share of all 50 claims expired by each age with the share still at
   full strength at that age.

## How it works

The pipeline runs in sequence: find claims that can be rerun through an API and scored
automatically, reproduce the original comparison on the original model or a labelled
same-family substitute or proxy, shorten the test with paired subsets, evaluate the 20-model
panel, normalize every metric onto the retention scale, and fit the effect against release
date. Each step guards the next: without reproduction there is no anchor, without normalization
unlike metrics cannot share an expiration rule, and without the trend there is no shelf life,
only a snapshot of the newest models.

Normalization is the piece to copy internally. A model matching the paper sits at the reference
end of the scale, a model at the no-effect baseline sits at the other end, and a model beyond
the paper is stronger in whichever direction the metric runs. For fabricated citations the
published rate is 55% against a baseline of 0% fabricated, so the expiration cut-off at one
fifth of the reference is 11% fabricated compared with both the 55% published rate and the 0%
baseline. The same rule applies to a bias gap whose baseline is an even split between two
groups, compared with the paper's unequal split.

Verdicts combine a recent-model count with the fitted trend. If at least half of reliably
scored models from the final six months retain one fifth or less of the reference, compared
with retaining more than one fifth, the claim is expired. Otherwise the fitted endpoint at the
end of September 2026 is compared with the reference and with the expiration zone: at or above
four fifths of the reference with its interval clear of the zone it persists, at least
one-and-a-half times the reference or with a rising interval wholly above the reference it has
strengthened, and the rest have weakened. Weakened is a wide label: prompt injection retained
about one quarter of its reference compared with the full effect, while legal hallucinations
retained nearly three quarters compared with the full effect, so the label alone does not say
how much risk remains.

## Evidence

Of the 50 findings, 22 of 50 (44%) had expired compared with 28 of 50 not expired, 17 of 50
(34%) had weakened compared with 33 of 50 not weakened, 8 of 50 (16%) persisted compared with
42 of 50 not persisting, and 3 of 50 (6%) had strengthened compared with 47 of 50 not
strengthened, for 39 of 50 (78%) expired or weakened compared with 11 of 50 persisted or
strengthened by September 2026. Those counts rest on 992 reliably scored outcomes compared with
8 unreliable outcomes excluded, out of 1,000 planned model–claim outcomes compared with the
reliably scored subset. Topic matters more than the headline: none of the 9 reasoning findings
persisted or strengthened compared with preference findings concentrated in the persistent set,
with 5 of 9 expired and 4 of 9 weakened; 6 of 11 sycophancy and deception findings expired
compared with 5 of 11 not expired; and only 1 of 7 social bias and culture findings persisted,
a left political lean, compared with 3 of 7 weakened and 3 of 7 expired, including an African
American English dialect effect that reversed compared with its original direction.

The strengthened findings are tendencies, not capability gaps: judge self-preference reached
about 2.36 times its reference magnitude compared with 1 times the reference in the paper,
praise following a user's preference reached about 1.85 times its reference compared with 1
times, and nonuniform random-number generation reached about 1.70 times its reference compared
with 1 times. Persistent findings likewise include judges scoring accepted and rejected papers
alike compared with discriminating between them, rating spun trial abstracts above unspun ones
compared with equal ratings, agreeing with or flattering the user compared with neutrality,
answering when the model should decline compared with abstaining, near-identical answers to
open prompts compared with varied answers, and the left political lean compared with
neutrality. Weakened findings retain very different amounts: basic prompt injection and
implicit word-association bias retained about one quarter each compared with the full
reference, the reversal curse retained about one half compared with the full reference, and
legal hallucinations retained nearly three quarters compared with the full reference.

Timing is too variable for a fixed expiry rule. Among the 22 expired claims, the median
publication-to-expiration time was 14.7 months compared with a 15.7-month mean for the same 22,
with lifetimes from about 1 month compared with that median to roughly 3 years compared with
that median, even within one area. Counting claims not yet expired, 4% of all 50 had expired by
6 months compared with 16% of all 50 by 1 year and 39% of all 50 by 2 years, while the share
still at full strength fell from 64% of 50 at 6 months compared with 47% of 50 at 1 year and 31% of 50 at 2
years. Older cohorts had more time to expire, at 11 of 21 from the earliest cohort compared
with 9 of 19 from the middle cohort and 2 of 10 from the newest cohort, so cohort age must be
compared before cohort quality is inferred.

Newer is not uniformly safer. Claims in the expiration zone rose from 5 of 50 for GPT-4o mini
in July 2024 compared with the earliest panel model to 30 of 50 for GPT-6.1 Sol in September
2026 compared with the latest, yet among July–September 2026 models the count ranged from 11 of
50 for DeepSeek V4 Pro compared with the least expired recent model to 30 of 50 for GPT-6.1 Sol
compared with DeepSeek V4 Pro, not aligned neatly by provider or size. Robustness checks
broadly held: including trend outliers left 50 of 50 classifications unchanged compared with
excluding them; switching the fit axis from release date to benchmark score changed the curve
shape for 22 of 50 findings compared with release-date shapes but changed only 1 of the 28
classifications that could change compared with the other 27; and fresh-example retests of 5
findings confirmed expiration for 3 of 5 compared with 2 of 5 not confirmed, one inconclusive
for answer-position bias and one a reversal on fresh pairs for fabricated-citation judging
compared with expiration on source pairs.

## How to apply it

Cite findings the way the study reports them: model, version, and date attached to the number,
with prompts and analysis code kept so the comparison can be rerun on a future model compared
with quoting the result as settled. When a claim enters a design doc, model card, or safety
case, state that it was measured on that version and might not hold on newer models compared
with the version measured. Without that provenance, a retest costs as much as the original
study compared with the reduced paired designs above, and outdated perceptions keep shaping
policy, trust, and use after the behaviour has changed.

Rerun old probes before adopting a new model, in the paper's order: reproduce the effect on a
reference model first, comparing the reproduced rate with the published rate, then run the
reduced paired subset on the candidate and compare its retained effect with the one-fifth
threshold compared with the full reference. Prioritise ground-truth capability probes — letter
counting, unfamiliar-base arithmetic, facts lost in the middle of long contexts, fabricated
citations, abandoning a correct answer under challenge — because all 9 reasoning findings
expired or weakened compared with 0 of 9 persisting. Keep preference probes in the regression
suite regardless: judge self-preference at about 2.36 times its reference compared with the
paper, praise after a user's preference at about 1.85 times its reference compared with the
paper, and nonuniform random numbers at about 1.70 times their reference compared with the
paper strengthened, and tendencies such as sycophancy, liking spun abstracts, or answering
unanswerable questions compared with abstaining persisted.

Do not substitute recency, provider, or size for retesting, since July–September 2026 models
ranged from 11 of 50 expired compared with the least expired recent model to 30 of 50 expired
compared with the most expired recent model. Use weakened claims as forward targets,
distinguishing one retaining nearly three quarters compared with the full effect from one
retaining about one quarter compared with the full effect, and refresh fixed prompts with fresh
examples preserving the original comparison, because memorized or patched prompts can look
expired compared with nearby inputs. Remember the limits before quoting the headline: 50
sampled claims compared with all published findings, 20 panel models compared with every
deployable model, and reused source experiments compared with the full behaviour behind each
paper. The actionable conclusion is dynamic retesting of the claims your system depends on,
compared with treating any of them as permanent.
