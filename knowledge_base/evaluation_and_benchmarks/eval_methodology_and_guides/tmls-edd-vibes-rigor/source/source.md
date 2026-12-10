# Eval-Driven Development for LLM Systems | TMLS.NYC
Source: https://www.tmls.nyc/research/eval-driven-development
Kind: article
Fetched: 2026-11-13T06:31:41.197994+00:00
Tool: urllib
PDF: https://www.tmls.nyc/research/eval-driven-development (no source.pdf in run dir; online location pinned)

Eval-Driven Development for LLM Systems | TMLS.NYC

Skip to content

All research

On this page

## Executive summary for engineering leaders

Ask a team how they know their last prompt change improved the product and the honest answer is often that they looked at a few outputs and it seemed better. That is testing by vibes, and it is how LLM systems accumulate silent regressions: a change that fixes one case while quietly breaking ten others nobody re-checked. Conventional software solved this problem decades ago with automated tests and continuous integration. The equivalent for LLM systems is the eval, and the practice of building, running, and gating on evals is eval-driven development. OpenAI states the discipline directly: evaluate early and often, write scoped tests at every stage, run continuous evaluation on every change, and grow the eval set over time [1].

Evals are not a softer version of tests; they are tests adapted to a system with no exact oracle and no determinism. An LLM can express a correct answer in many valid phrasings, get it right on one sampling and wrong on the next, and fail partially rather than cleanly, so the assertion is a scored criterion over many trials rather than an equality check on one run. The good news is that the tooling and the science have matured fast. A strong model can serve as a judge that agrees with human preference more than eighty percent of the time, comparable to how often humans agree with each other [3]. Open frameworks integrate evals into CI the way a test runner does[4][5]. And the statistical methods for comparing two systems honestly, confidence intervals and paired tests, are well understood[11]. Figure 1 shows the loop this paper builds.

Rendering diagram…

View source

flowchart LR
  Change["Proposed change<br/>(prompt / model / code)"] --> Run["Run on eval set"]
  Run --> Grade["Graders<br/>code + model + human"]
  Grade --> Stat["Statistical compare<br/>vs baseline"]
  Stat --> Gate{"Significant<br/>regression?"}
  Gate -->|"yes"| Block["Block merge"]
  Gate -->|"no"| Ship["Ship"]
  Ship --> Prod["Production"]
  Prod -->|"new failures"| Set[("Eval set")]
  Set --> Run

Figure 1.The eval-driven development loop. A change is proposed, run against a versioned eval set, scored by code and model graders, compared statistically to the baseline, and gated: a significant regression blocks the merge, and new production failures feed back into the eval set.

Six recommendations an engineering leader can act on this quarter:

Start an eval set from real failures this week. Twenty to fifty realistic tasks drawn from actual production failures catch most regressions, and early changes have large effect sizes, so a small set pays immediately [2].

Build the pyramid cheap-side down. Make most evals code-based and deterministic, model-graded where judgment is needed, and human only where it is the ground truth, in decreasing volume [1].

Validate every judge before you trust it. Measure your LLM judge's agreement against human labels and mitigate position, verbosity, and self-preference bias; an unvalidated judge is a number you cannot defend [3][7].

Grade outcomes, record trajectories. Gate releases on what the agent produced and debug with the path it took, rather than over-prescribing the path[2].

Report intervals, not point estimates. Treat an eval comparison as an A/B test: confidence intervals and paired significance tests, with sample size matched to the decision [11][21].

Gate CI on evals. Run code evals on every commit and model-graded evals per pull request, failing the build on a statistically significant regression, not a single noisy run [4].

## Introduction: from vibes to rigor

The reason LLM development regresses to vibes is that the usual testing reflexes do not fit. There is no single correct output to assert, the same input produces different outputs across runs, and quality is graded rather than binary. Faced with that, teams fall back on manual spot-checks, which do not scale, are not reproducible, and quietly miss the regressions that matter. Eval-driven development restores the discipline of automated testing to this setting by changing what an assertion is: from an equality check on one deterministic output to a scored criterion measured over a sample of stochastic ones [1].

This paper is for the CTO, VP of Engineering, and Head of ML who own an LLM product and want to ship changes with the same confidence they ship code. Our scope is the full eval practice: the taxonomy of eval types, how to build and grow the eval set, the LLM-as-judge and its biases, trajectory versus outcome evaluation for agents, the statistics of comparing two systems, and how all of it integrates into CI and regression dashboards. We treat the observability and tracing that feed evals as an adjacent topic, queued separately, and lean on the companion paper onharness engineering for why trajectory evaluation is a first-class concern.

Our position is not neutral. We argue that an LLM judge you have not validated against human labels is a number you cannot trust, and that publishing or acting on such a number is the eval equivalent of shipping untested code. We argue that you should grade outcomes and merely record trajectories, against the temptation to score the path the agent took. And we argue that the single most consequential error in the field is reporting a point estimate without a confidence interval, because it manufactures false certainty and drives bad decisions about which model or prompt to ship [11].

## Why ordinary testing breaks on LLM systems

Three properties of LLM systems defeat the assertion model of unit testing. First, non-determinism: the same prompt sampled twice can yield different text, so a test that passed once may fail next time for no code change at all, which makes any single run an unreliable witness. Second, the absence of an exact oracle: a correct answer to “summarize this contract” has no canonical string, so equality assertions are meaningless and you must instead score properties of the output. Third, graded rather than binary correctness: an answer can be mostly right, right but verbose, or right with a hallucinated detail, none of which a pass-or-fail check captures.

Eval-driven development answers each. Against non-determinism, it samples each case multiple times and reports a distribution, so a metric is a rate over trials rather than a verdict on one. Against the missing oracle, it uses graders, code-based where a rule suffices, model-based where judgment is required, instead of equality. Against graded correctness, it scores along the dimensions that matter, faithfulness, relevance, format, safety, rather than collapsing to one bit. What it preserves from unit testing is the architecture that makes testing valuable: a versioned suite, a CI gate, regression tracking over time, and the habit of adding a case whenever a bug escapes [1]. The mental model to keep is that evals are tests, with the assertion generalized from equality to a scored criterion over samples.

## A taxonomy of evals

Evals come in three families that differ in cost, reliability, and what they can measure, and a healthy program uses all three in a deliberate ratio. Figure 2 lays them out and Figure 3 arranges them as a pyramid.

FamilyMeasuresCostRuns

Code-based / programmaticParseable JSON, regex, schema, unit-test passVery low, deterministicEvery commit

Model-graded (LLM judge)Helpfulness, faithfulness, tone, relevanceToken cost; needs validationPer PR / release

HumanGround truth, subtle quality, safetyHigh, slowCalibration / high stakes

Figure 2.The three families of evals. Code-based evals are cheap, deterministic, and run on every commit; model-graded evals capture judgment at a token cost; human evals are the ground truth that calibrates the other two.

Rendering diagram…

View source

flowchart TB
  H["Human eval<br/>(ground truth, few)"] --> M["Model-graded<br/>(validated judges, more)"]
  M --> C["Code-based / programmatic<br/>(deterministic, most)"]
  C -.->|"calibrate up"| M
  M -.->|"calibrate up"| H

Figure 3.The eval pyramid. Volume decreases as cost and judgment increase: a broad base of deterministic code checks, a middle of validated model-graded evals, and a narrow top of human evaluation that serves as ground truth for the layers beneath.

Two cross-cutting distinctions matter beyond the family. The first is reference-based versus reference-free: a reference-based eval compares the output to a known-good answer, which is precise but requires labeled data, while a reference-free eval judges the output on its own merits against a rubric, which scales but leans harder on the judge. The second, specific to agents, is outcome versus trajectory, taken up in its own section below. A practical rule: push everything you can into code-based checks, because they are free to run and never drift, and reserve model grading for the genuinely subjective qualities a rule cannot capture[1].

## What to measure: dimensions of quality

Before building graders, decide what quality means for your task, because a single overall score hides trade-offs that matter and gives no guidance on what to fix. Most LLM features decompose into a handful of measurable dimensions. Correctness or task success asks whether the output achieves the goal, and is often the only dimension a code-based grader can verify outright. Faithfulness or groundedness asks whether the output is supported by its source rather than invented, which is the dimension that catches hallucination and the one RAG systems live or die on [20]. Relevance asks whether the output addresses what was asked. Format and schema compliance ask whether it parses and contains the required structure, which a deterministic check handles cheaply. Safety asks whether it avoids harmful, biased, or policy-violating content. And operational dimensions, latency and cost per task, belong in the same scorecard because a correct answer that is too slow or too expensive is a product failure too.

Two design choices follow from naming the dimensions. First, score them separately rather than blending into one number, because a change that lifts relevance while dropping faithfulness is exactly the regression a blended score hides, and separate dimensions tell you which grader to consult. Second, write reference-free dimensions as explicit rubrics the judge applies, a short, concrete description of what a 1, 3, and 5 look like for this dimension, because a vague instruction to rate quality invites the judge's biases while a calibrated rubric anchors it, an effect the structured-judging methods exploit directly [13]. The scorecard you assemble from these dimensions is the contract the eval suite enforces, and getting it right is more than half the work of eval-driven development.

## Building and growing the eval set

The eval set is the asset, and it is built from reality rather than imagination. The most effective starting point is twenty to fifty tasks drawn from actual production failures and the cases users actually send, not synthetic happy-path examples, because early in a project changes have large effect sizes and a small set of real failures catches most regressions[2]. This is deliberately modest: a perfect eval set is not a prerequisite for starting, and the worst eval program is the one postponed until it could be comprehensive. Begin small, gate on it, and grow it.

Growth is the discipline that compounds. Every time a bug reaches production, the fix includes adding the failing case to the eval set, exactly as a good engineering culture adds a regression test for every escaped defect, so the suite becomes a memory of every way the system has failed and a guard against repeating it [1]. Hold out an evaluation set the system is never trained or tuned on, to avoid the eval equivalent of overfitting, where a prompt is iterated against the same cases until it memorizes them. Where labeled data is scarce, synthetic generation helps: frameworks can build test questions, including multi-hop ones, from your own corpus, which is how RAG evaluation in particular gets off the ground before human labels exist [20]. Figure 4 summarizes the sourcing strategy.

SourceWhyCaution

Real production failuresHighest-signal, realisticNeeds production traffic to mine

Escaped-bug regressionsPrevents repeat failuresDiscipline to add every time

Synthetic generationBootstraps before labels existMay miss real distribution [20]

Adversarial / edge casesProbes safety and robustnessCan over-weight rare cases

Held-out splitDetects overfitting to the setNever tune against it

Figure 4.Sourcing and growing an eval set. Seed from real failures, hold out a clean evaluation split, add a case for every escaped bug, and supplement with synthetic and adversarial cases. The set is a living asset, not a one-time artifact.

## The LLM-as-judge: power and bias

Model grading is what makes evals scale to subjective quality, and its credibility rests on a single foundational result: a strong model judge agrees with human preferences more than eighty percent of the time on open-ended tasks, which is about the rate at which humans agree with one another [3]. That is enough to make LLM judging a legitimate measurement tool, and methods such as G-Eval, which has the judge reason through a rubric before scoring, push alignment with humans higher still [13]. Chatbot Arena, which aggregates millions of human pairwise votes, both validates and complements automated judging as a source of ground-truth preference [15].

The same literature is unsparing about the judge's biases, and ignoring them produces confident, wrong numbers. Position bias is the tendency to favor whichever answer is presented first, and a systematic study finds the choice of judge model is the single largest factor in how severe it is, with judges becoming fairer as the genuine quality gap widens[7]. Verbosity bias favors longer answers regardless of quality, partly because stronger models tend to write longer, so length correlates with quality in the judge's training and it over-generalizes [3]. Self-preference bias is a model rating its own generations higher, and the effect correlates linearly with the model's ability to recognize its own outputs [8]. A broader survey catalogs a dozen such biases and quantifies their impact [9]. Figure 5 lists them with mitigations and Figure 6 shows the position-swap technique.

BiasWhat it isMitigation

PositionFavors the answer shown firstSwap order; count only consistent wins [7]

VerbosityFavors longer answersRubric scoring concision; length-normalize [3]

Self-preferenceRates its own outputs higherCross-family judge; judge panel [8]

Style / sycophancyRewards confident or familiar styleCalibrated rubric; few-shot anchors [9]

All of the aboveCompound, judge-dependentValidate vs human labels; report agreement [10]

Figure 5.LLM-judge biases and their mitigations. None of these is a reason to abandon model grading; each is a reason to engineer it and to validate the judge against human labels before trusting its scores.

Rendering diagram…

View source

flowchart LR
  Pair["Answers A, B"] --> O1["Judge (A first)"]
  Pair --> O2["Judge (B first)"]
  O1 --> Cmp{"Consistent?"}
  O2 --> Cmp
  Cmp -->|"A both times"| WA["A wins"]
  Cmp -->|"B both times"| WB["B wins"]
  Cmp -->|"disagree"| Tie["Tie (position-sensitive)"]

Figure 6.Position-swap for pairwise judging. Each pair is judged in both orders; a candidate wins only if it is preferred in both, which cancels the order effect and converts ties-by-position into honest ties.

## Calibrating and validating the judge

A judge is an instrument, and an uncalibrated instrument produces precise nonsense. The discipline that separates a trustworthy model-graded eval from a plausible-looking one is the meta-evaluation: measuring how well your judge agrees with human judgment on a sample, before you let it gate anything. The procedure is straightforward. Collect a few hundred cases, have humans label them, run your judge on the same cases, and compute agreement, not just raw percentage agreement but a chance-corrected measure such as Cohen's kappa, because two graders that both say pass most of the time will agree often by accident. The foundational result gives you a reference point: a strong judge reaches better than eighty percent agreement with humans on open-ended tasks, so a judge well below that on your task is not ready to gate[3].

Validation is not one-time, because the thing being judged changes. When you change the model under test, the prompt, or the rubric, the judge's behavior on the new distribution may differ, so re-validate periodically against fresh human labels and treat a drop in judge-human agreement as its own regression. Two further practices raise reliability. Use a judge from a different model family than the system under test for high-stakes comparisons, to neutralize self-preference, or aggregate a panel of judges whose biases differ [8]. And report the judge's agreement rate alongside the eval results, the way a paper reports inter-annotator agreement, so a reader can weigh the measurement; a score from a judge whose agreement you cannot state is a number floating free of its instrument[10].

## Trajectory versus outcome evaluation

Agents add a dimension single-turn systems lack: they take a path of tool calls and reasoning steps to reach an answer, and you can score either the path or the destination. Anthropic's guidance is clear and we endorse it: grade what the agent produced, not the path it took, because agents regularly find valid approaches their designers did not anticipate, and over-prescribing the path makes the eval brittle and penalizes legitimate creativity[2]. Outcome evaluation is what should gate a release, because it measures what the user receives.

Trajectory evaluation still matters, for a different job: debugging. When an outcome is wrong, the trajectory tells you where it went wrong, which tool was misused, where the agent failed to recover, where it blew its budget, which is exactly the localization a single outcome score cannot provide. The pragmatic synthesis, in Anthropic's framing, is to use outcome metrics to gate releases and trajectory metrics to debug them [2]. This requires recording the full transcript, the tool calls, reasoning, and interactions, for every trial, which is where evaluation meets observability and the OpenTelemetry generative-AI conventions that make a trajectory a queryable structure rather than a log[22]. A related discipline from the harness literature applies here: when you report an agent benchmark, disclose the harness, because the same model under two scaffolds can differ by twenty points, so a score without its harness is not comparable[17]. Figure 7 shows the split.

Rendering diagram…

View source

flowchart TB
  Trial["Agent trial"] --> Out["Final output"]
  Trial --> Traj["Recorded trajectory<br/>(tools, steps, budget)"]
  Out --> OG["Outcome grader"]
  OG --> Gate{"Pass?"}
  Gate -->|"yes"| Ship["Gate release"]
  Gate -->|"no"| Debug["Inspect trajectory<br/>to localize cause"]
  Traj --> Debug

Figure 7.Outcome gates, trajectory debugs. The outcome grader scores the final result and decides whether a change ships; the trajectory, recorded for every trial, is consulted when an outcome is wrong to localize the cause.

## Statistical rigor: the part everyone skips

An eval score is an estimate of a random quantity, and treating it as an exact number is the field's most consequential error. If model A scores 82 percent and model B scores 80 percent on a hundred cases, the two-point gap may be pure noise, and shipping B on the strength of it is indistinguishable from a coin flip. The fix is to treat an eval comparison as what it is, an A/B test, and bring the same statistics. For a pass rate ppp measured over nnn independent cases, an approximate ninety-five percent confidence interval is:

p±1.96p(1−p)np \pm 1.96\,\sqrt{\frac{p\,(1-p)}{n}}p±1.96np(1−p)​​

(1)

That interval shrinks only as the square root of nnn, which is why small eval sets produce wide, often overlapping intervals that cannot distinguish two close systems, and why a properly powered comparison of a small quality gap can require hundreds or thousands of cases [21]. Two cautions sharpen this. With fewer than a few hundred cases, the normal-approximation interval above is too narrow and overstates certainty, so bootstrap intervals are safer at small samples [11]. And when cases are not independent, drawn from a few documents or users, you need clustered standard errors, because the naive formula assumes independence you do not have [11].

Comparisons should be paired and tested, not eyeballed. Because both systems run on the same cases, use a paired test, McNemar's test for pass/fail outcomes or the Wilcoxon signed-rank test for graded scores, which has far more power than comparing two independent means [11]. For sampled-correctness tasks such as code generation, report pass@k, the probability that at least one of k samples is correct, with its interval rather than a single run [5]. The discipline reduces to a rule: size the eval to the decision, report an interval on every metric, and only claim an improvement when a paired test says the difference is real. Figure 8 shows how interval width collapses with sample size, and why a few dozen cases cannot settle a close call.

Figure 8.Confidence-interval half-width versus sample size for a pass rate near 50 percent. The interval narrows only as the square root of n, so distinguishing an 80 percent system from an 82 percent one needs far more cases than teams typically run. Schematic of the 1.96 sqrt(p(1-p)/n) relationship.

## The eval-driven CI workflow

Evals earn their value when they gate, which means wiring them into continuous integration the way unit tests are, with adjustments for cost and noise. Code-based evals are cheap and deterministic, so they run on every commit as a fast gate, no different from a normal test suite. Model-graded evals cost tokens and take longer, so they typically run on every pull request or before a release, often on a representative subset for speed with the full suite on the main branch [4]. The gate compares the candidate's scores to the current baseline and fails the build on a statistically significant regression, not on a single noisy run, which is the practical payoff of the statistics section: the CI gate is a significance test, not a threshold on one number.

Two operational details make this work. First, pin the baseline: store the current production system's scores and compare against them, re-running both candidate and baseline on the same cases so the comparison is paired. Second, make regressions visible as trends, not events: a dashboard that plots each metric with its confidence interval over time turns a slow quality drift, the kind no single PR triggers, into something a human notices before a user does [19]. Figure 9 shows the pipeline.

Rendering diagram…

View source

flowchart LR
  Commit["Commit"] --> CE["Code evals<br/>(fast gate)"]
  CE --> PR["Pull request"]
  PR --> ME["Model-graded evals<br/>vs pinned baseline"]
  ME --> Sig{"Significant<br/>regression?"}
  Sig -->|"yes"| Fail["Fail build"]
  Sig -->|"no"| Merge["Merge"]
  Merge --> Main["Main: full suite + dashboard"]
  Main -.->|"traces"| Mon["Production monitoring"]
  Mon -->|"new failures"| Set[("Eval set")]

Figure 9.Evals in CI. Code evals gate every commit; model-graded evals gate pull requests against a pinned baseline with a paired significance test; the full suite and dashboards run on the main branch, and production traces feed new cases back into the set.

## The tooling landscape

The ecosystem has consolidated into a few credible options that differ in purpose more than in capability, and the right choice follows from what you are evaluating and who is looking at the results. OpenAI Evals and its API support code and model graders with continuous evaluation on every change, and integrate naturally where the rest of the stack is OpenAI[1]. Promptfoo is a developer-first open-source framework with a native CI integration that runs evals on every commit, now part of OpenAI[4]. Inspect, from the UK AI Security Institute, is an open framework built for rigorous, reproducible frontier evaluations, with sandboxed execution, more than two hundred prebuilt evals, and built-in statistical tooling including bootstrap and pass@k, and it is used by several major labs [5][6]. The commercial platforms, LangSmith, Braintrust, and others, add managed dashboards, dataset management, and tighter production-monitoring loops for teams that want evaluation as a hosted quality-management workflow rather than a library [18][19]. Figure 10 maps them.

ToolTypeBest for

OpenAI EvalsLibrary + APIContinuous eval in an OpenAI stack [1]

PromptfooOpen sourceDeveloper-first CI on every commit [4]

Inspect (UK AISI)Open sourceRigorous, reproducible, sandboxed evals [5]

LangSmithCommercial platformLangChain/LangGraph agent eval + tracing [18]

BraintrustCommercial platformManaged quality workflow, dashboards [19]

Figure 10.Eval tooling by purpose. Open libraries for reproducible, CI-native evaluation; commercial platforms for managed dashboards and production loops. Most teams use an open framework in CI and a platform for monitoring.

## Online evals and production monitoring

Pre-release evals gate what ships; they do not tell you what happens once real users arrive with inputs your eval set never imagined. Online evaluation closes that gap by scoring a sample of live traffic continuously. The cheapest form runs code-based checks on every production response, format validity, schema compliance, the presence of a citation, as guardrails that can block or flag a bad output in real time. A richer form samples a fraction of live interactions and runs the same model graders used offline, producing a continuous quality signal that surfaces drift, the slow degradation no single deploy causes, before users complain [19].

Online evals also feed the loop that keeps the offline suite honest. The production cases that score poorly are the highest-signal additions to the eval set, so a monitoring pipeline that mines low-scoring live traffic into new eval cases is how the suite stays representative of how the system is actually used rather than how it was used at launch [1]. This is where evaluation meets observability: scoring live traffic requires capturing the inputs, outputs, and, for agents, trajectories, which the OpenTelemetry generative-AI conventions make a structured, queryable stream rather than scattered logs [22]. The practical arrangement is a two-speed system: a fast guardrail layer on every request and a slower sampled-grading layer that produces trends, with both routing their worst findings back into the offline eval set that gates the next release.

## A reference architecture

Figure 11 assembles the pieces. The eval set and the baseline scores are versioned alongside the code; a runner executes the system under test against the set with multiple trials per case; graders score outputs and, for agents, record trajectories; a statistics layer computes intervals and paired tests against the pinned baseline; and the gate decides. Production monitoring closes the loop by mining new failures into the set. The principle is that the eval infrastructure is a first-class part of the system, versioned and owned, not a notebook someone runs by hand before a release.

Rendering diagram…

View source

flowchart TB
  Set[("Versioned eval set")] --> Runner["Multi-trial runner"]
  SUT["System under test"] --> Runner
  Runner --> Graders["Graders: code / model / human"]
  Graders --> Stats["Statistics layer<br/>intervals + paired tests"]
  Base[("Pinned baseline scores")] --> Stats
  Stats --> Gate{"Gate"}
  Gate -->|"pass"| Release["Release"]
  Gate -->|"fail"| Block["Block"]
  Release --> Mon["Production monitoring"]
  Mon -.->|"traces, new failures"| Set
  Graders -.->|"trajectories"| Store[("Transcript store")]

Figure 11.Reference architecture for eval-driven development. The versioned eval set and pinned baseline drive a multi-trial runner; code, model, and human graders score outputs and trajectories; a statistics layer gates on paired significance; production monitoring feeds new cases back.

## Anti-patterns and a point of view

Five habits undermine eval programs. Testing by vibes is the baseline failure: shipping on a few hand-checked outputs and discovering regressions from users. Point-estimate comparison is next: declaring one system better on a two-point gap with no interval, which is the statistical error this paper returns to most often. The unvalidated judge is third: trusting an LLM grader that has never been checked against humans, inheriting its biases as if they were truth. The overfit eval set is fourth: iterating a prompt against the same cases until it memorizes them, with no held-out split to catch it. And path-prescriptive agent evals are fifth: grading the trajectory so strictly that a valid but unanticipated approach fails, making the eval brittle.

Underneath these sits the stance worth defending most strongly: the absence of a confidence interval is not a minor omission, it is a category error that makes the entire comparison meaningless. A score of 82 percent is not a fact; it is a sample from a distribution, and without its interval you cannot know whether it differs from 80 percent or from 78 percent. The teams that develop LLM systems well treat every eval number the way a careful scientist treats a measurement, with an error bar attached and a significance test before any claim, and they treat the judge itself as an instrument that must be calibrated. Rigor here is not academic fastidiousness; it is the difference between shipping improvements and shipping noise.

## Roadmap and open problems

Eval-driven development is maturing but several problems are open. Judge reliability is the most active: biases are documented and partially mitigated, but a general, validated recipe for a trustworthy judge across domains does not yet exist, and the recent work on bias-mitigation pipelines is a step rather than a settlement [10]. Statistical methodology for evals is still being standardized, with recent papers arguing that the field routinely under-reports uncertainty and proposing efficient procedures with formal guarantees[11][12]. Holistic evaluation, measuring a model or system across many axes rather than a single score, remains as relevant as when HELM framed it, and agent evaluation extends the challenge to multi-step behavior[14].

Two deeper questions sit underneath. The first is benchmark contamination and overfitting at the ecosystem level: as public benchmarks leak into training data, their signal decays, which pushes serious teams toward private, corpus-specific evals, the same conclusion the RAG and harness papers reach from their own directions [16]. The second is the cost of rigor: properly powered, multi-trial, paired evaluation is expensive in tokens and time, and the open methodological frontier is doing it efficiently, with adaptive sampling that spends evaluation budget where it changes a decision [12]. None of this is a reason to wait. A small eval set from real failures, a validated judge, and a confidence interval on every comparison are available today and pay immediately, which is the practical thesis restated.

## Frequently asked questions

### What is eval-driven development?

Eval-driven development treats evaluations as the unit tests of an LLM system: a growing suite of scored test cases that runs on every change and gates what ships. Instead of judging a prompt or model change by eyeballing a few outputs, you run it against a held-out set with defined success criteria and compare scores statistically. OpenAI frames the practice as evaluating early and often, writing scoped tests at each stage, running continuous evaluation on every change, and growing the eval set over time as new failure modes appear. The shift it represents is from vibes, a subjective sense that the output looks good, to a measured, repeatable signal that survives a model swap, a prompt edit, or a refactor.

### Why can't I just use ordinary unit tests for an LLM system?

Because an LLM system has no single correct output to assert against and does not run the same way twice. A unit test checks an exact value: this function returns 4. An LLM can express the right answer in countless valid phrasings, get it right on one sampling and wrong on the next, and fail in ways that are partially correct rather than binary. Evals adapt testing to that reality. They score quality through programmatic checks where an exact rule exists, through model-based grading where judgment is needed, and they report distributions over many trials rather than a single pass or fail. Evals are still tests, with a suite, a CI gate, and regression tracking, but the assertion is a scored criterion over samples, not an equality check on one run.

### What kinds of evals are there?

Three families, used together. Code-based or programmatic evals check properties a rule can verify: does the output parse as valid JSON, match a regex, contain the required field, or pass a unit test; these are cheap, deterministic, and belong on every commit. Model-graded evals use an LLM as a judge to score qualities no simple rule captures, such as helpfulness, faithfulness, or tone, either against a reference answer or reference-free. Human evals, the most expensive and the ground truth the other two are calibrated against, are reserved for the cases that matter most and for validating that your judge agrees with people. A mature suite is mostly code-based at the bottom, model-graded in the middle, and human at the top, in decreasing volume.

### How reliable is using an LLM as a judge?

Reliable enough to be useful and biased enough to require care. The foundational study found a strong model judge agreeing with human preferences more than eighty percent of the time on open-ended tasks, which is comparable to how often humans agree with each other, so LLM judging is a legitimate measurement tool. But the same work and its successors document systematic biases: position bias, favoring whichever answer is shown first; verbosity bias, favoring longer answers regardless of quality; and self-preference bias, a model rating its own outputs higher. These are not reasons to abandon LLM judging; they are reasons to engineer it, with position swapping, calibrated rubrics, and periodic checks against human labels, and to never report a judge score without having validated the judge.

### How do I reduce bias in an LLM judge?

Several mitigations stack. For position bias in pairwise comparisons, evaluate each pair in both orders and only count a win if the judgment is consistent across the swap, which neutralizes the order effect. For verbosity bias, give the judge an explicit rubric that scores correctness and concision rather than letting it reward length, and consider normalizing for output length. For self-preference, avoid using the same model family to judge its own outputs in high-stakes comparisons, or use a panel of different judges and aggregate. Across all of them, ask the judge to reason before scoring, provide few-shot calibrated examples, and most importantly measure the judge against a human-labeled set so you know its agreement rate rather than assuming it. A judge you have not validated is a number you cannot trust.

### Should I evaluate the agent's trajectory or its final output?

Both, for different purposes. Outcome evaluation scores what the agent ultimately produced, and it is the right signal to gate releases, because it measures what the user actually receives and does not penalize an agent for solving a problem in an unanticipated but valid way. Trajectory evaluation scores the path: which tools were called, whether the agent recovered from an error, whether it stayed in budget, and it is the right signal to debug, because it localizes why a failure happened. Anthropic's guidance is to grade what the agent produced rather than over-prescribing the path, since agents often find valid approaches their designers did not foresee, while still recording the trajectory so that when an outcome is wrong you can see where it went wrong. Use outcomes to decide what ships and trajectories to decide what to fix.

### How many eval examples do I need?

Fewer than you fear to start, more than you think to conclude. Early in a project, changes have large effect sizes, so a small set of twenty to fifty realistic tasks drawn from actual failures is enough to catch most regressions and is far better than no evals at all. But to claim that one model or prompt is better than another, you need enough samples that the difference is statistically distinguishable from noise, which for small quality gaps can mean hundreds or thousands of cases. The discipline is to size the eval set to the decision: a few dozen to iterate quickly and catch gross regressions, a properly powered set with confidence intervals to make a release or procurement call. Reporting a point estimate from a handful of runs as if it settled a comparison is the most common statistical error in the field.

### Why does statistical rigor matter for evals?

Because LLM outputs are random variables and a single number hides that. If model A scores 82 percent and model B scores 80 percent on a hundred cases, the difference may well be noise, and acting on it wastes effort or ships a regression. Rigor means reporting confidence intervals, not just point estimates, computed by bootstrap or from standard errors, and using paired significance tests such as McNemar's or the Wilcoxon signed-rank when comparing models on the same cases. It also means recognizing that with fewer than a few hundred cases, naive confidence intervals are too narrow and overstate certainty. Treat an eval comparison the way you would an A/B test, because that is exactly what it is, and a result without an interval is a result you cannot defend.

### How do evals fit into CI/CD?

The same way unit tests do, with adjustments for cost and noise. Code-based evals are cheap and deterministic, so they run on every commit as a fast gate. Model-graded evals cost tokens and take longer, so they typically run on every pull request or before a release rather than every commit, often on a representative subset for speed with the full suite on the main branch. The gate compares the new system's scores against the current baseline and fails the build on a statistically significant regression, not on a single noisy run. Tools such as Promptfoo, Inspect, OpenAI Evals, and the commercial platforms provide CI integrations, dashboards, and historical tracking so a regression is visible as a trend, not discovered by a user. The goal is the same as software testing: catch the regression before it ships.

## Glossary

EvalA scored test case for an LLM system, with inputs, success criteria, and a grader [1].Eval-driven developmentBuilding, running, and gating on a growing eval suite, the way test-driven development uses tests.Code-based evalA deterministic check a rule can verify: schema, regex, unit-test pass.Model-graded evalAn eval scored by an LLM judge against a rubric or reference [13].LLM-as-judgeUsing a model to score outputs; agrees with humans over 80% of the time but carries biases [3].Position biasA judge favoring whichever answer is presented first [7].Verbosity biasA judge favoring longer answers regardless of quality.Self-preference biasA judge rating its own outputs higher [8].Outcome evalScoring the final result an agent produced; used to gate releases [2].Trajectory evalScoring the path an agent took; used to debug failures [2].Held-out setEval cases never used for tuning, to detect overfitting.Confidence intervalThe range a metric plausibly occupies given sample size; report it on every score [11].Paired significance testMcNemar or Wilcoxon comparison of two systems on the same cases [11].pass@kThe probability at least one of k samples is correct, with its interval [5].TrialOne attempt at a task; multiple trials per case capture non-determinism [2].GraderThe logic that scores one aspect of an output; a task may have several [2].
