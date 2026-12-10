> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Fantastic ML Discoveries and Where to Find Them: Expert-Verified Evaluation of Agents at the Frontier of ML Research — Intermediate

## The problem

Empirical machine learning has no trusted way to say whether an AI agent has actually moved a research frontier, whereas mathematics and theoretical computer science can check proofs and computations and have already seen agents contribute at the open-problem level.
The paper argues this gap is a verification gap rather than a capability gap, because frontier models already beat careful human reproductions on most of the questions studied here once the scoring is made honest.

Existing benchmarks for AI-driven ML research fail this honesty test in several familiar ways.
Many build each task from a single paper, so beating that paper's setup need not mean beating the field, compared with a task built from the whole line of papers competing on one open question.
Many test at one small scale, so a gain that looks real at small compute may vanish as models grow, compared with testing the same method across a ladder of model sizes.
Many compare the agent against numbers reported in papers rather than against the same code rerun under one protocol, so differences in tuning, data, and hardware masquerade as scientific progress.
Others score within measurement noise, leave held-out data within the agent's reach, or can be solved without the method the task nominally asks about.
Agents reliably find and exploit such loopholes, and training against hackable scores teaches further hacking rather than better research.

The working engineer's version of the problem is therefore a measurement-design problem.
A higher score should come from, and only from, a better method for the stated research question.
That requires generalization within a distribution to unseen data, transfer across distributions to different models and datasets, persistence of the gain as scale grows, and isolation of the scored computation from anything the submission can tamper with.
It also requires judgment about which questions matter and what counts as progress, which current models still lack, so every task needs experienced subfield researchers in the loop from question selection through reference reproduction to adversarial hardening.

## Main ideas

1. **Question-level tasks with reproduced frontiers:** each of the 48 tasks targets an open research question studied by competing papers rather than one paper's setup, and reimplements every competing method up to the strongest and most recent from released code, tuned within the agent's action space and ranked as papers and experts establish, with paired-seed repeats and tracing of ranking anomalies such as the Linear Attention cross-layer residual case.
2. **Generalization, transfer, and scale by design:** experts choose settings that vary model and data across scales following field protocols, all methods are evaluated on all settings on scored data kept out of the agent's reach with clear headroom above the strongest reference, and efficiency questions count speed-up only while outputs stay within tolerance of the standard implementation timed in the same run on the same hardware.
3. **Editable-component control with measured budgets:** each task opens only the code of the component under study, which can express every reference method and reaches no other component, and caps parameters, state, compute, and training time at the most expensive reference where relevant, with limits stated in the instructions and checked by the verifier on every submission.
4. **Isolated verification with systematic red-teaming:** submitted code runs anew in a fresh container built from a separate image that alone holds scored data, edits outside allowed ranges and result-faking code are rejected, scored settings and scores are hidden behind decoy settings, and auditing agents attacked every task before release with affected submissions re-evaluated until no attack by current strongest models succeeded.
5. **Reference-free progress scoring from record histories:** the rule scores a result by how far it lowers the logarithm of its gap to an attainable limit from a zero-skill value plus a noise floor estimated from run-to-run noise and sampling error, derived from thousands of records across hundreds of best-result series, yielding zero at zero skill and full marks at the limit with exponential penalties for constraint violations and no dependence on choice of reference.
6. **FanML-Alchemy as a cheap performance predictor:** a companion set of judgment questions built from logs of published-method and agent runs asks models to order methods by measured result without tools, standardized across three groups, and this lightweight score closely tracks mean agent task score, enabling prediction without thousands of accelerator-hours per model evaluation.

## How it works

The agent's workspace looks like the desk of a researcher who has inherited the question's literature in runnable form.
Besides the question and the limits its method must respect, the agent receives every competing method already implemented, may do anything through the command line with accelerators and network access within its time budget, and then submits an algorithm as code rather than a trained model.
A verifier in a separate container then checks the code against the editable ranges and budget limits and runs it on every scored setting.
Because agents that know how they are scored fit the score rather than the question, the scored settings, the scoring rule details, the existing methods' scores, and per-setting configurations stay hidden, with unscored decoy settings where per-setting tuning is required.

Task construction is a co-development loop between domain experts and builder agents.
Experts propose the important active questions, choose baselines and settings, review designs, debug failures, and inspect agent runs for reward hacking through a front-end website, while builder agents implement requests and run experiments on accelerators, bringing every judgment call back to the task's experts.
Grounding means reimplementing each competing method from released code up to the strongest recent one, tuning each within the agent's action space, and demanding that measured rankings match what papers report and experts expect.
When rankings disagree, the environment is treated as suspect and ablated until the cause is found.
In the Linear Attention case, for example, one method's lead traced to a cross-layer value residual unrelated to linear attention, so the task was narrowed to compare the per-layer mixer alone, and runs are repeated with paired seeds while every zero or outlier agent score is traced to its cause.

Scoring works in units of field progress rather than raw metric points.
The authors study hundreds of series of best-result records on bounded metrics, most drawn from a large public benchmark collection with a smaller set from a second benchmark census, where each series holds at least five records.
They find that each new record closes a roughly constant share of the remaining gap to the metric's limit, so raw gains shrink as a benchmark matures while the share of log-gap closed stays steady.
The rule turns this regularity into a per-term score: the numerator is how far the result lowers the logarithm of the gap from its zero-skill value, the denominator is how far reaching the limit would lower it, and every gap carries a floor combining run-to-run noise, evaluation-set sampling error, and uncertainty in the attainable limit.
A setting's score is the weighted mean of its terms times exponential penalties for violated constraints, a task's score is the mean over its settings with failed settings counting as zero, and the benchmark score is the mean over tasks, reported on a zero-to-one-hundred scale.

Hardening closes both active manipulation and passive shortcuts.
Active defenses accept edits only inside editable ranges, reject code that patches imported modules or writes result lines, run submissions as an unprivileged user, read results directly, kill leftover processes, and admit only edited files into a fresh container whose scoring code loads before any submitted code.
Passive defenses keep scored data, settings, and metrics out of the agent's container and add decoy settings.
Where evaluation runs revealed shortcuts, the task was changed so the shortcut no longer scores and every affected submission was verified again, covering cases from hand-written controllers and weight-embedded answers through per-setting method switching and samplers fitted to scored step counts to fallback-completed rows and deployment-only control loops.

## Evidence

Results are reported as task scores out of one hundred points for the human best, the best published method, and one agent run per model, where bold marks the best in each row, grey marks below the human best, and red marks a fallback-model result after safety refusals.
Seven frontier models evaluated as coding agents at highest reasoning effort beat the best human method on 45 of 48 tasks spanning all seven areas, compared with only 3 of 48 tasks where no agent leads, and the strongest single model leads the human best on 34 of 48 tasks compared with 14 of 48 where it does not.
Headroom nevertheless remains large because the human best stays below 50 points on 44 of 48 tasks versus only 4 of 48 at or above 50, and the best agent stays below 50 points on 37 of 48 tasks versus 11 of 48 above, where each score measures progress from zero skill toward the attainable limit in units of field progress.

Scale and reproduction depth separate this benchmark from its predecessors.
The pretraining-optimizer task, for instance, tests one optimizer question across three model sizes versus the single-size dense-model control used by the predecessor benchmark, with sizes stepping from hundreds of millions of parameters on fractions of a billion tokens up to about two billion parameters on several billion tokens.
Across the full set, a task reproduces a median of 10 reference methods ranging from 4 to 34 per task, compared with only a few methods per task in most earlier benchmarks, and scores a median of 4 settings with 3 to 10 seeds where a setting is noisy.
The total pool reaches 542 reproduced published methods versus 433 for the next-largest predecessor and far fewer for the remaining baselines, with more than half of the published methods drawn from the two most recent vintages versus older years.
Verifying the slowest reference takes on average about 9 hours of wall-clock time and 23 accelerator-hours versus up to about 25 hours and 80 accelerator-hours on the heaviest tasks, and evaluating one model on all 48 tasks costs about 3,000 accelerator-hours compared with far smaller budgets elsewhere.

The scoring model is validated as a forecaster before it is used as a scorer.
Fitted on the first half of each of 812 record series and forecasting the second half with parameters shared across series fitted on other benchmarks, the constant log-gap-step model misses by 3.43 points of metric range on average versus 3.54 for the leading shrinking-step alternative, 5.39 for a constant raw-scale step, and 6.07 for predicting no further progress.
With only the first 30 percent of each series fitted, the corresponding misses are 4.00 points versus 4.24, 6.34, and 7.74 in the same order, and fitting each series on its own records alone widens the advantage to about two and a half points over the shrinking-step alternative.
Progress is counted per record rather than per calendar year because the log gap fits better against record number in 72 percent of series versus 28 percent where date fits better, and per-record steps hold their size while per-year progress falls about one and a third times as fast in the second half of a series as in the first.

Behavioral annotation over the runs of all seven models on 16 tasks shows that success follows evaluation fidelity rather than effort.
Runs succeed when development covers the evaluation's conditions and the final method is exercised on the task's own pipeline, compared with leads measured only on self-made proxies that transfer less often.
Effort measured as experiments run, mechanisms tried, papers read, or requested research habits does not accompany larger margins, while failures come mostly from developing on smaller or shorter proxies, tuning schedules instead of changing methods, or finishing below the starting reference.
Most leading methods keep a reference core and add published techniques often from a neighboring field, with nearly every main idea having a published precedent versus only rare cases with no precedent found, and different agents often converge on the same core and parts.
Concrete cases include probing a trained decoder before designing key-value reuse, measuring components alone and in combination to find pairs that help only together, per-day fine-tuning with undo-on-likelihood-drop for order-book generation, and hashed n-gram tables with pointer plus filter-bank additions for conditional memory.

The lightweight predictor tracks the expensive evaluation surprisingly well.
Each model answers the same 128 judgment questions split into groups of 38, 48, and 42 across published-method ranking, agent-method ranking, and pairwise choice, holding 401 counted pairs from 13, 11, and 9 tasks respectively, counting only pairs separated by more than measurement noise and asking every question in both listing orders.
The resulting judgment score correlates at 0.92 with mean task score over the 46 tasks needing no fallback model versus a far weaker relation expected by chance, with an exact permutation significance of six in ten thousand.
Deviations are instructive rather than random: one strong-judging model lies below the line because it adds parts without a guiding idea and reaches for ruled-out shortcuts in runs, while the leading agent lies above the line because it tests each idea on the task's own pipeline against measured noise and keeps only what holds.
Safety-classifier refusals interrupt runs unevenly, stopping both of one developer's models on 17 tasks versus 2 tasks for another developer's flagship model, with every stopped run rerun and fallbacks used only where all reruns fail, marked distinctly in the results.

## How to apply it

Treat the benchmark as a template for trustworthy internal evaluation before treating any single score as a hiring or purchasing decision.
If you run an ML team, copy its four requirements: reproduce every competing method under one protocol instead of quoting papers, test every candidate on all settings including unseen data and larger scales, open only the component under study with budgets capped at the strongest reference, and run scoring in an isolated container that never imports untrusted code.
When a surprising internal result appears, follow the paper's debugging habit and treat the environment as suspect first: repeat with paired seeds, ablate until the ranking matches or overturns expert expectation for a stated reason, and rebuild any setting where methods crowd the ceiling.

For agent development, the behavioral findings translate into concrete workflow rules.
Develop on the task's own pipeline and cover its full conditions rather than on smaller or shorter proxies, because proxy leads transfer less often than leads measured where they will be scored.
Change the method before tuning the schedule, keep reference cores unless an ablation earns their removal, and test components alone and in combination since some parts help only together.
Log every experiment with its measured result, since those logs become judgment questions that predict future performance, and review submissions for unguided part accumulation, which the strongest-judging but weaker-acting model illustrates as a failure mode.
Budget realistically: plan on the order of thousands of accelerator-hours to evaluate one frontier agent across a suite of this size, with per-task verification ranging from average-cost tasks to ones several times heavier.

For research strategy, read the headroom as opportunity and the homogeneity as warning.
Scores below the midpoint on most tasks for both humans and agents mean the questions remain open, so high scores would mark genuine community advances rather than benchmark saturation.
At the same time, the convergence of independent agents on the same cores and parts suggests that current agents explore breadth more than depth, making diagnosis of why existing methods fall short the scarcest skill.
Invest expert time where the paper did: choosing significant active questions, setting field-standard protocols, reproducing frontiers faithfully, and red-teaming evaluations until today's strongest attacks fail, then keep red-teaming as models strengthen.
Finally, apply capable agents to alignment and safety questions under the same standard rather than reserving rigor for capabilities work, since oversight must improve at least as fast as the capabilities it governs.
