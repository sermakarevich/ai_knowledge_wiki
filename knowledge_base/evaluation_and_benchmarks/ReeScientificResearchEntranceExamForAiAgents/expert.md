> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]
# Expert Analysis: REE: A Scientific Research Entrance Exam for AI Agents
## Claims vs. evidence
The headline claim — two frontier agents beat experts on 86% and 81% of 100 tasks, in every area —
is well-supported on its own scale: mean scores 39.6 (Claude Opus 5.5) and 38.2 (GPT-6.1 Sol)
against an expert mean of 24.4, with mean margins +15.2 and +13.8 whose intervals exclude zero.
Wins by more than five points on 72% and 69% of tasks show this is not a pile of narrow wins.
Breadth holds across all five areas, with margins from +10.4 to +20.1, and on problem-specific
expert solutions (organized-evaluation entries and published methods) wins are 83% and 82%.
The "entrance exam" framing is operationalized seriously: every task keeps its field-native metric,
every problem was posed or reviewed by domain experts, and every expert solution is re-run offline
on the same held-out instances within the same 12 hours and at least the same compute.
That re-run design matters because published results used other test data and often more
data, time, or compute — quoting them would have biased the comparison toward humans.
The speed claim is the strongest secondary result: mean margins move from −3.0/−0.5 at 1h
to +5.4/+3.4 at 2h and +8.6/+8.3 at 4h with both intervals clear of zero by hour four.
By four hours mean scores already reach 87% of their final values — most of the gain is early.
Yet late gains are real, not noise: among runs still working at eight hours, scores rise
in 60% of Claude and 76% of GPT-6.1 Sol runs, and by more than five points in 12% and 21%.
The structural-breaks run illustrates the mechanism: 35.8 at 4h, 54.6 at 8h after adding
142 inferred lattice features at 5.4h, finishing at 56.0 after 11.9 hours.
The separation claim also holds: GLM-5.3 at 28.6 and Grok 4.7 at 25.3 sit near the 24.4 baseline
while the leaders sit ~14 points above, and at every quartile the leaders lie above the experts.
So the benchmark is neither saturated nor indiscriminate — it separates current agents.
The weakest headline-adjacent claim is "far from 100": 89 of 100 upper bounds are definitional
bests (F1 of 1, zero error) that no method may attain on the task data.
Hence 39.6 being "less than halfway" measures distance to perfection, not to attainable SOTA,
and overstates the remaining headroom.
## Genuinely new vs. repackaged
Genuinely new is the triple conjunction in Table 1: among 12 compared benchmarks, only REE combines
a human reference evaluated under comparable conditions, hidden held-out instances, and over-time scoring.
Genuinely new is also the fixed-ends 0–100 scale (0 = starter, 100 = upper bound) with the expert
baseline measured on it per problem — unlike MLE-bench medals, RE-Bench's open 0-to-1 reference,
MLRC-bench's moving top-entry 100, or Agent4Sci's open gain-over-best.
That fixed scale plus per-task expert re-runs is what makes cross-field and over-time aggregation defensible.
Genuinely new is the science-wide coverage at this protocol depth: 100 tasks, 23 domains, 91 sub-fields,
10 data modalities, 9 metric families — wider than NatureBench (90 tasks, 6 domains) and
Agent4Sci (25 tasks, 11 domains), and explicitly including Language, Society and Culture (24 tasks).
Repackaged is the 12-hour offline improve-a-starter loop itself, already standard in RE-Bench,
PaperBench, Agent4Sci, and RSI-Exam; REE extends that loop from ML/code to the sciences.
Repackaged is the "mostly tailor or combine" finding: 51% standard-method-tailored, 45% combinations
of existing methods (96% rated non-obvious), one cross-field transfer, three unclassified.
That sums to zero tasks in the judge's fourth class — ideas with no close prior work.
Only six full expert-method replacements (e.g., force-field CO2 energies instead of random forests;
alignment plus tree search instead of alignment-free statistics for gene trees) count as method substitution.
The single genuine transfer — a signal-processing matched filter brought into black-box optimization,
cutting development error from 1.47 to 0.53 — is the exception that proves how rare cross-field novelty is.
## Weaknesses and blind spots
The expert baseline is heterogeneous by construction: five kinds (24 organized-evaluation entries,
36 published methods, 20 reference methods, 9 released tools, 11 standard-field-methods-differing-from-starter).
Wins against kind-5 "standard but not starter" baselines are a weaker signal than wins against
competition entries — yet headline win rates pool all five kinds together.
The strongest win rates (83%/82%) are reported on only the first two kinds, the solutions built
for the problem itself; the paper deserves credit for this cut, but most readers will quote the pooled 86%/81%.
Single-run scoring is the central statistical gap: each score comes from one run, and bootstrap intervals
resample tasks, describing spread over tasks rather than repeat-to-repeat variance on the same task.
So we learn the benchmark is broad, not that any single task result is stable.
Originality tracing rests on a single LLM judge (GPT-6 Astra with web search) reading trajectories
and searching prior work, with no reported inter-rater agreement.
The "96% non-obvious" verdict on combinations and the 51/45/1/3 split should therefore be read
as informed labeling, not independent peer review — with added circularity risk when one frontier
model family judges another's novelty.
Harness confounding is admitted but unresolved: Grok 4.7 ran in Claude Code, where text-only turns
end runs early (mean 2.6h, 91% ending within six hours), so its 25.3 is explicitly "Grok 4.7 in Claude Code".
Rankings therefore entangle model and harness, and the one-budget, highest-reasoning-effort,
max-context protocol may not transfer to other budgets or scaffolds.
Offline-without-retrieval plus checker-on-dev-data creates a specific, gameable epistemic regime.
The MWE case is the cautionary tale: a 0.996 full-dev F1 collapsing to 0.288 held-out
(below the 0.319 starter) when checks reuse fitting data, versus 0.512 with held-apart validation.
Scores thus reward validation hygiene as much as scientific insight — realistic, but conflated.
Scope exclusions matter: no physical experiments, no new data collection, no human judgment of results —
exactly the steps where real entrance-exam research often fails.
Per-instance time limits and a fixed 4-CPU/16GB run container further penalize methods needing scale,
and one task's 40-fold cost range had to be scored in log space — a reminder that the common scale hides distortion.
## Applicability
REE transfers directly as a template, not as a leaderboard to chase.
The starter-plus-checker-plus-held-out-subjects pattern (e.g., seizure recordings from new patients)
is the portable idea for any team evaluating coding agents on optimization work.
Token-efficiency data is actionable now: Claude Opus 5.5 matches GPT-6.1 Sol (39.6 vs 38.2)
at roughly one-fifth the tokens (148k vs 768k output; 21.6M vs 106.2M total).
Working styles differ accordingly: 7 vs 27 median versions, 8.3 vs 11.7h median runs,
74% vs 39% of runs ending with at least two hours left — many-small-steps vs few-large-steps,
same mean, 5x cost, with within-agent token-score correlation only 0.20–0.31.
The validation-hygiene finding justifies requiring held-out-by-construction splits in any internal harness:
final-is-best in 81%/82% of runs, but only when checks use untouched or self-generated data.
Positive examples to copy: 800 self-made instances for confluence proofs (62 vs 38 certified, expert above both);
set-aside instances confirming 0.81 vs 0.83/0.80 before freezing the time-series solution.
- **Relevance to my work**
  - AI/ML engineering: adopt the REE run contract (starter solution, dev/checker split, hidden held-out, 0–100 normalized gain, re-run baseline under identical compute) for offline evaluation of model-iteration agents before trusting dev-score lifts.
  - Agentic systems: design harnesses that enforce set-aside validation and penalize fit-then-check-on-same-data; log versions with timestamps and tokens so 1/2/4/8h checkpoint analysis and late-gain audits are possible.
  - Elisity data platform: mirror the "new patients/sites" generalization split for customer-data tasks (new sensors, new deployments), and treat the 5x token gap as a cost-control signal — equivalent quality at very different inference budgets directly affects platform margins.
## What this changes
It resets the burden of proof in both directions.
Skeptics claiming agents "cannot do real science" must now contend with expert-beating iterative
engineering across mathematics, physical, life, earth, and cultural domains under identical test conditions.
Enthusiasts claiming "autonomous discovery" must contend with zero de-novo method classes
and best means still near 40/100 even on a generous definitional scale.
It makes validation design a first-class agent skill: the differentiator in the case studies is not just
proposing force-field energies or lattice features but building checks that survive unseen subjects.
It weakens cost-naive comparisons: the fivefold efficiency gap at equal quality, plus weak
token-score correlation, means future leaderboards should report score-per-dollar and score-per-hour.
It suggests a concrete stopping-rule agenda: with 87% of final score by hour four but real late jumps
(+18.8 in the showcase run), the open question is predicting which runs deserve hours 4–12.
## Verdict
Useful as a broad entrance-exam probe and harness template, not yet as a stable ranking or a discovery test.
Heterogeneous baselines, single runs, definitional ceilings, and judge-dependent originality labels
limit how much weight any single number carries.
For applied teams the process findings (early plateau plus real late gains, validation hygiene,
efficiency spread) are more valuable than the 86%/81% headline.
Borrow the protocol, do not buy the leaderboard: **trial**
