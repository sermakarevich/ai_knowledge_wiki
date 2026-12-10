> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# REE: A Scientific Research Entrance Exam for AI Agents — Intermediate

## The problem

Autonomous research agents are AI systems that propose methods, run experiments, and refine their solutions with little
human guidance, moving from assisting single steps such as literature search or code writing toward carrying out the
whole research loop on their own. Early results from this loop have begun to hold up under experimental validation and
peer review, and the same write-test-keep-if-better cycle has already won open contests: in a four-hour AtCoder
Heuristic Contest, an agent from Sakana AI took first place ahead of 804 human participants by repeatedly refining a
program against a score. When the object being improved is the agent itself the cycle is called recursive self-
improvement, a direction that draws wide attention because a self-improving agent could accelerate all of its later
work.

Evaluation has not kept pace in the sciences. In machine learning and computing, benchmarks such as RE-Bench, MLE-bench,
PaperBench, ALE-Bench, and FrontierCS 2 increasingly measure open-ended improvement over hours instead of a single
attempt, some of them explicitly as a step toward recursive self-improvement. Most science benchmarks still check an
agent's output against a known answer or a pass criterion, and the few that measure improvement cover only a narrow
slice of science, for example Agent4Sci with 25 tasks in 11 domains or NatureBench with 90 tasks in six domains built
from Nature-family papers. Measuring iterative improvement across the sciences has therefore received little attention,
and there is no common yardstick for asking what a field expects of a new researcher: take one of the field's problems
and improve on its established solution. REE is proposed as that entrance exam, keeping each field's own objective and
metric while making results comparable across fields, against human work, and over the course of a run.

## Main ideas

1. **Open-ended research problems with field-native metrics.** REE selects only problems that
scientific communities pose, evaluate, and continue to study, and every problem must satisfy three criteria: it is open-
ended in the sense that a solution is a program scored by a quantitative metric over many instances and never simply
marked right or wrong, it is automatically evaluable on unseen instances, and it has an established human-designed
solution that runs within the task budget. Each problem keeps the objective and evaluation metric its field actually
uses, so for example building gene trees from protein sequences is scored by the number of branchings that differ from a
curated reference tree, a property that a generic distance loss does not capture. The set spans classification,
regression, structured prediction, inverse problems, combinatorial optimization, ranking, forecasting, and modeling,
with breadth even inside one domain: acoustics alone includes classification, structured prediction, and inverse
problems. Domain experts took part in posing the problems and reviewed all 100 for well-posedness and current relevance.

2. **Twelve-hour iterative improvement protocol with held-out generalization testing.** Each
task hands the agent a problem statement defining inputs, outputs, and the metric, a complete working starter solution
built on a short simple method that the agent may improve, replace, or discard, development data for fitting and tuning,
and an offline container with a checker that executes the current solution on development data under evaluation
conditions. The agent works offline with no network beyond its model interface, so it cannot retrieve a published
solution during the run, and it spends up to 12 hours writing and running code, saving timestamped versions, and
deciding when to stop. The final solution is graded in a separate container on held-out test instances the agent never
sees and receives no score on during the run, with one grader scoring starter, agent, and expert solutions on the same
instances under the statement's per-instance time limit. Generalization is deliberate: on some tasks the held-out
instances come from subjects or sites absent from development data, such as recordings from new patients in seizure
detection from EEG, and versions current at 1, 2, 4, and 8 hours are also graded after the run to trace progress over
time.

3. **Common 0–100 scale with a comparable expert baseline and margin.** Every field-native
metric, whether an error in millimoles per gram, an F1 score, a count of comparators, or a ratio in decibels, is mapped
to a score B = 100 × (v − vstart) / (vub − vstart), clipped to [0, 100], where v is the solution's held-out metric
value, vstart is the starter's value on the same instances, and vub is the metric upper bound. For 89 tasks vub is the
definitional best value such as an F1 of 1 or an error of zero, for 7 tasks it is a problem-specific computed bound such
as 0.957 for sound event detection derived from dual-annotator agreement, and for 4 tasks with no finite or usable best
value it is an attainable estimate from current state-of-the-art performance. Each task also has an expert solution
drawn from five kinds — organized-evaluation entries on 24 tasks, published methods on 36, reference methods on 20,
released tools with standing on 9, and standard field methods differing from the starter on 11 — re-run offline on the
same held-out instances within the same 12 hours and at least the same compute to give baseline E. The margin M = B − E
and the win condition M > 0 then express how far the agent moved beyond established human work on a scale shared by all
problems.

## How it works

A run follows four stages that mirror Figure 1 of the paper. First, the agent receives the statement, starter,
development data, and offline environment with fixed compute, namely four CPUs and 16 GB of memory for up to 12 hours of
wall time, with model inference outside that budget and the context window set to each model's maximum. Second, it
iterates: write code, run the checker on development data, save a version, and repeat, using whatever strategy its
harness allows while all versions are timestamped with tokens spent so far. Third, after the run the same grader
evaluates the starter, the agent's final solution plus the versions current at the four intermediate checkpoints, and
the expert solution on identical held-out instances in a separate container with four CPUs and 8 GB of memory. Fourth,
metric values are converted to the 0–100 scale and compared through the margin, so a verbal multiword-expression task
with a definitional upper bound of F1 = 1 and a starter at 0.319 gives a solution at 0.512 a score of about 28, while a
chess mate-search task enforces its per-instance deadline by assigning the statement's failure value on timeout or
invalid output.

The composition behind those stages is 100 tasks grouped into five areas, 23 domains, and 91 sub-fields, with 10 data
modalities and 9 metric families. Mathematics and Computing holds 20 tasks including operations research and planning,
algorithms, and optimization; Physical Sciences and Engineering holds 25 led by materials science, acoustics, and
chemistry; Life and Health Sciences holds 19 across molecular biology and genomics, clinical medicine, and neuroscience;
Earth and Environmental Sciences holds 12 across water, air and climate, solid earth, and remote sensing; and Language,
Society and Culture holds 24 led by linguistics with science of science, knowledge systems, stylometry, economics, and
music. For each task the release includes the statement, starter, development and held-out data, grader, expert
solution, starter metric value, and upper bound, which is what makes the benchmark reusable for studying how agents
tailor and combine methods, validate without test scores, sustain late gains, and close the gap to 100.

## Evidence & results

Four frontier agents, each a language model running in an agent harness — Claude Opus 5.5, GPT-6.1 Sol, GLM-5.3, and
Grok 4.7 run in Claude Code — were evaluated once per task alongside expert solutions re-run under comparable
conditions. The experts average 24.4 on the 0–100 scale, while Claude Opus 5.5 averages 39.6 and GPT-6.1 Sol averages
38.2, exceeding the baseline by mean margins of 15.2 and 13.8 points with bootstrap intervals excluding zero and winning
on 86% and 81% of tasks, including by more than five points on 72% and 69%. The lead holds in every area, from
Mathematics and Computing at +11.8 and +10.4 to Earth and Environmental Sciences at +20.1 and +15.4, with at least 67%
wins per area and 83% and 82% wins on tasks whose expert solution was built for the problem itself. The other two agents
sit near the baseline at 28.6 and 25.3, with mean margins of 4.2 and 0.9 points, which shows that REE separates current
agents while even the best mean of 39.6 remains less than halfway to 100.

Progress over time is fast early and continues late. Mean margins start at −3.0 and −0.5 after one hour, turn to +5.4
and +3.4 after two hours, and reach +8.6 and +8.3 by four hours, when both intervals lie above zero and mean scores
already reach 87% of their final values. Pacing differs sharply: GPT-6.1 Sol saves a median of 27 versions per run and
stops after a median of 11.7 hours with most runs ending in the twelfth hour, while Claude Opus 5.5 saves a median of 7
versions and stops after a median of 8.3 hours with 74% of runs ending with at least two hours left versus 39% for its
rival. Among runs still working at eight hours the score still rises to the end in 60% of Claude and 76% of GPT-6.1 Sol
runs, including gains above five points in 12% and 21%, illustrated by a GPT-6.1 Sol run on structural breaks in time
series that passes its expert baseline of 31.4 already at 34.3 after one hour, stalls near 35.8 at four hours, then
jumps to 54.6 at eight hours after adding 142 inferred lattice features before finishing at 56.0 after 11.9 hours. Token
cost differs about fivefold for similar scores, with median output tokens of 148k for Claude versus 768k for GPT-6.1 Sol
and median totals of 21.6M versus 106.2M, yet within-agent score-versus-tokens correlation is only weakly positive at
0.20 to 0.31.

An LLM judge, a separate session of GPT-6 Astra with web search reading trajectories, logs, and scores beside the expert
solution, traces how those scores are built. On 51% of tasks the best leading-agent method is the field's standard
method tailored to the data and metric, on 45% it combines existing methods with 96% of those combinations rated non-
obvious, with one cross-field transfer and three unclassified, so that non-obvious combinations plus the transfer go
beyond tailoring on 44% of tasks. Concrete replacements include force-field CO2 energies inside pores instead of a
random forest on published descriptors, alignment plus tree search instead of alignment-free word statistics for gene
trees, and a gravity model of spatial interaction fused with learned flow features for commuting flows. Because agents
receive no held-out scores they choose their final solution with self-designed checks, and that choice is at least as
good as every earlier checkpoint in 81% of Claude and 82% of GPT-6.1 Sol runs, but only when checks use data kept apart
from fitting: a confluence-proof run testing on about 800 self-made instances separates the leaders, while a multiword-
expression run checking on fitted data reports 0.996 development F1 yet only 0.288 held-out against a 0.319 starter.

## How to apply it

If you build agents, treat REE as a template for measuring real research leverage rather than single-shot answer
accuracy. Give your agent a working baseline, a development split it can query freely, and a truly hidden test split
drawn where possible from new sources such as new patients, new sites, or new time periods, then score starter,
intermediate, and final versions with the field's own metric mapped to progress from starter to a stated upper bound.
Track the margin against a re-run expert reference under the same compute and time, not a quoted literature number, and
log versions at fixed hours so you can see whether gains arrive early, late, or not at all. The paper's splits are
instructive: expect frontier systems to pass a competent baseline within about two hours on average, to bank most of
their final score by four hours, and still to find occasional large late jumps from a data pattern such as repeated
values or a hidden lattice, so budget at least a half-day run if you want to observe the full curve.

If you apply agents to science, copy the validation discipline the successful runs display. Require the agent to set
aside instances it will not inspect until candidate selection, to judge each change on leave-one-instance-out or fixed-
split scores rather than on data it fitted on, and to harden solutions with self-made stress cases for short, constant,
or extreme-scale inputs plus caps on extreme features and bounded inference cost for long records. Watch the failure
modes REE documents: tuning a phrase list on all development answers can inflate a check to 0.996 while held-out
collapses below the starter, and a development set that every candidate saturates, as on confluence proofs where both
leaders certify 8 of 9 systems, stops separating versions until the agent generates its own additional tests. Use token
and version counts as efficiency signals rather than quality guarantees, since fivefold differences in output tokens
accompany similar mean scores and longer runs correlate only weakly with better scores.

## Limitations & open questions

REE covers only research problems whose solutions a program can score on held-out instances within a fixed time limit,
so physical experiments, new data collection, and human judgment of a result lie outside its scope, and many real
research contributions do not reduce to a program improving a quantitative metric. Each score comes from a single run
per task, and the reported bootstrap intervals resample tasks to describe spread across the benchmark rather than
variation between repeats on the same task, so the stability of any single headline number is less certain than the
cross-task pattern. Each agent runs under one budget and harness, 12 hours at highest reasoning effort with the stated
CPU and memory limits, and harness effects are visible: Grok 4.7 scores reported are those of Grok 4.7 in Claude Code,
where text-only turns without a tool call end runs early with hours left, so other budgets or harnesses may give other
scores.

The scale itself needs careful reading. For most tasks the upper bound of 100 is the best value the metric can take by
definition rather than an attainable target, and on one task the mapped quantity is the logarithm of cost because cost
falls about fortyfold from starter to a proven positive bound, which keeps the arithmetic comparable but stretches
intuition about distance to perfection. Each task has a single expert solution evaluated within the task budget, whose
REE score can differ from its originally published performance with more data, time, or compute, and the tracing of
strong methods to prior work relies on an LLM judge rather than independent expert attribution. The open questions the
authors leave are therefore practical: how agents can sustain late gains without wasting compute, how they can tailor
and combine field methods more reliably, how they can validate without test scores by keeping truly untouched data, and
how far the remaining gap from roughly 40 to 100 can be closed by better methods rather than by more tokens.
