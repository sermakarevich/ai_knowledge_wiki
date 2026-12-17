> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]
# Agent Observability & Evaluation: Build AI Agents Course — Intermediate

## The problem

An agent change rarely fails in one obvious place. A prompt edit, a model swap,
or a new tool call can look better in a single demo and still regress on the
traces real users produce. Without a saved dataset and a saved baseline run,
"did this change help?" collapses into an impression formed from whichever
examples are tried next, and a regression can ship while looking like noise
or, worse, like improvement.

A team with no evaluations at all faces an earlier version of the same
problem: it does not yet know which failures matter. Inventing abstract
quality criteria before looking at real behaviour risks building elaborate
checks for failure modes users never hit, while missing the failure that
dominates traffic. Real traces are multi-step and tool-using, so the failure
often lives in the sequence of calls rather than in the final sentence.

Once basic evaluations exist, harder problems replace the first one. A long
conversation can pass every individual turn and still fail as a conversation,
for example when a detail supplied early is quietly lost a few turns later.
Production traffic arrives without a reference output to score against,
monitoring that traffic with an expensive judge on every interaction becomes
a cost problem of its own, and a regression can still reach users if nothing
blocks a release whose score has fallen below an agreed minimum. Deterministic
correctness and subjective quality are also routinely graded with the same
tool, and judges are trusted because they sound confident rather than because
anyone checked them against the team's own labels.

## Main ideas

1. **Start from observed failures** — when an agent has no evaluations yet,
   read 20 to 30 real traces rather than starting from no examples at all,
   group what went wrong into failure categories, choose one category first,
   and turn those traces into a dataset. A baseline experiment records current
   performance, and a second experiment after a fix is compared against that
   baseline instead of judged by impression.

2. **Match the checker to the question** — write deterministic checks in code,
   for example when verifying the arguments a tool was called with, because
   code is essentially free, fast, and returns the same answer every time.
   Reserve an LLM judge for subjective questions such as tone or whether a
   recommendation makes sense for a user, where no exact answer can be asserted.

3. **Align the judge before trusting it** — hand-label a set of traces, run the
   judge on those same traces, and examine where they disagree. Disagreement
   indicts both sides: the judge may be wrong, but it often reveals a rule or
   policy the team never stated clearly, so adding that rule to the judge
   prompt and rerunning is the step that makes the judge usable.

4. **Combine offline and online evaluation** — offline evaluations run the agent
   on a dataset before a change ships, while online evaluations grade production
   traffic as it arrives, usually with no reference output. They form a loop:
   failures caught online become examples in the offline dataset, so the same
   failure is caught before the next release instead of rediscovered live.

5. **Grade the whole conversation thread** — evaluate multi-turn conversations
   as a whole thread rather than turn by turn, because every turn can look fine
   while the conversation fails. LangSmith groups turns under a shared thread
   identifier, and a thread evaluator grades the conversation once it goes idle,
   which is when a lost early detail becomes visible.

6. **Keep online evaluation affordable** — run code checks on every trace,
   because they are cheap enough for universal coverage, and run judges only on
   a sample, filtered to traces where failures are expected or sampled as a
   percentage at high volume. A cheaper judging model, such as a decision model,
   is a further lever when sampled judging is still too expensive.

7. **Use benchmarks and CI as release guardrails** — a benchmark is a set of
   tasks, each with an instruction, an environment, and a test of the end state;
   Harbor runs each task in its own sandbox and logs the run to LangSmith as an
   experiment, so scores compare across versions. Running evaluations in
   continuous integration on every pull request, failing below a set minimum
   score, blocks regressions at merge time rather than after release.

## How it works

The mechanism begins with traces, not criteria. Reading real traces and
grouping failures into categories converts vague worry into a named list of
things that actually went wrong. Choosing a single category first keeps the
initial dataset focused, and converting those traces into a dataset gives
every later run identical inputs. Without that baseline experiment, a later
run has nothing to be compared against and a fix cannot be shown to have
helped. The working loop is then dataset, experiment, fix, experiment: hold
the inputs constant, change the agent, and compare the two experiments,
checking neighbouring categories for collateral damage before declaring a win.

Evaluator choice follows the shape of the question. A check with an exact
expected answer, such as tool-call arguments or the end state after a task,
belongs in deterministic code, where the result is repeatable and running it
on every trace costs almost nothing. A question about tone or fit for the user
has no exact answer, so it goes to an LLM judge scoring the trace against a
written rubric, with decision models as the cheaper judging option where a
full judge on every sampled trace would dominate the monitoring budget.

Judge alignment is where the mechanism gets honest about its own error. Hand
labels and judge outputs on the same traces are lined up side by side;
agreement earns trust, and disagreement starts an investigation. In the
course's account, disagreements frequently trace back to a rule or policy
that was never written down, so the fix is to write that rule into the judge
prompt and rerun the comparison, so the prompt becomes an inspectable
statement of team policy.

Offline and online evaluation divide the work by timing. Offline runs protect
a release by executing the agent against the curated dataset before a change
ships. Online runs observe production traffic as it arrives, usually without
a reference output, using code checks and rubric judges on the trace itself.
The loop closes when an online failure is promoted into the offline dataset,
turning a production discovery into a pre-release test. Multi-turn grading
changes the unit of analysis in the same spirit: turns are assembled under a
shared thread identifier and scored as a whole once the conversation goes
idle, which catches memory failures that per-turn grading cannot see, since
each reply can read sensibly while the thread as a whole has forgotten what
the user asked for.

Cost control and release guardrails extend the same logic. Code checks run on
every trace because sampling them would save almost nothing, while judges run
on filtered or percentage samples because each judgement costs money, with a
cheaper decision model as the fallback lever. Benchmarks scale the comparison
to versions: a task bundles an instruction, an environment, and an end-state
test, Harbor executes each task in its own sandbox so runs stay isolated and
repeatable, and logging to LangSmith as an experiment makes scores comparable
across versions. In continuous integration the dataset runs on every pull
request and the check fails below a team-set minimum score; the course shows
a GitHub Action blocking the merge, so the guardrail has enforcement rather
than being advice. The teaching sequence follows the mechanism from
foundations through fundamentals, advanced and production topics, to a
capstone building a benchmark of one's own.

## Evidence

The distilled material presents an ordered practice rather than experimental
results, and there is no reported accuracy gain, pass-rate improvement, or
cost-reduction figure to quote from it. Its scale is 27 lessons totalling
roughly two hours of content, compared with a single long-form treatment:
many short lessons spanning fundamentals, advanced topics, and production,
closed by a capstone benchmark rather than resting on one lecture.

The one concrete quantity in the recommended workflow is the starter sample
of 20 to 30 traces, compared against a starting point of no evaluation
dataset at all. Reading that many traces is presented as enough to group
failures into categories and choose a first category, rather than as a
statistically powered sample with a confidence interval attached. The
evidence is therefore meant to be produced locally: a baseline experiment,
compared with a second experiment after a fix on the same dataset, instead of
any published before-and-after score the reader can borrow.

Evaluator economics are stated as a qualitative comparison, not a measured
saving. Code checks are described as essentially free, fast, and repeatable
on every trace, compared with LLM judges that must be sampled or filtered at
high volume because each judgement costs money. The concrete demonstrations
are mechanical: Harbor's per-task sandbox, compared with a shared environment
whose contamination would make cross-version scores uninterpretable, and a CI
check that blocks a merge below a set minimum score, compared with a merge
approved on impression alone. These show the guardrails can be wired up,
not how much quality they recovered.

Judge trust is likewise evidenced by procedure rather than by a published
number. Hand labels and judge outputs on the same traces, examined
disagreement by disagreement, are the standard required before a judge is
trusted, compared with trusting an untested prompt because it sounds
confident. No agreement rate appears in the distilled material, so a team
adopting the practice must generate its own agreement numbers on its own
labelled traces, treating disagreement as evidence about unstated policy.

## How to apply it

Start by reading traces before writing evaluators. Reading 20 to 30 traces
rather than beginning with an empty dataset gives failure categories grounded
in traffic you actually serve; group them, pick the category that matters most
or is cheapest to fix first, turn those examples into a rerunnable dataset,
and run a baseline experiment you save. Every later claim of improvement is a
comparison against that run, so skipping the baseline means skipping the
evidence for everything that follows.

Write code evaluators for every exact check — tool arguments, required
outputs, end-state tests — because code answers the same way every time and
costs almost nothing on every trace, online as well as offline. Reserve the
LLM judge for subjective questions, reach for a decision model when judge
volume strains the budget, and align any judge before trusting it:
hand-label a slice of traces, run the judge on the same slice, write every
exposed unstated rule into the prompt, rerun, and record the agreement you
observe, since that local number, compared with none at all, is what licenses
using the judge on unlabelled traffic.

Fix the chosen category, rerun the identical dataset, and compare against the
baseline while checking neighbouring categories for collateral damage. If the
score worsens, the comparison has still done its job by finding it before
release. Grow the dataset category by category, so the offline suite becomes
your real failure history rather than a speculative checklist, then add the
production half: code checks on every live trace, judges on a filtered or
percentage sample, thread-level grading for multi-turn conversations,
dashboards and alerts on the online scores, and every serious online failure
promoted into the offline dataset. Finally, make it structural with a CI gate
that fails a pull request below a minimum score you set in advance, and, where
version-to-version comparability matters beyond your own dataset, sandboxed
benchmark tasks logged as experiments — a durable system, not a one-off run.
