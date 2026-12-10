> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Test-Time Compute Scales Better with Parallel Agent Teams — Intermediate

## The problem

Test-time scaling means getting more from a fixed model by spending more compute at inference
time, and this paper studies the cleanest version of that problem: tasks where a verifier,
an automatic scorer, can grade every attempt without human judgment so only the best solution
matters. Think of the fastest GPU kernel where throughput decides, or a finished Lean 4 proof
where the fraction of closed goals decides. In that regime two standard ways to spend a budget
of agents have emerged, and both stall. Best-of-N sampling, the practice of running N
independent agents and keeping the highest-scoring submission, is one of the strongest
baselines when a verifier exists because every extra sample can only raise the maximum, yet
its curve flattens fast as the easy wins are exhausted. One large collaborating team, where
dozens of agents share progress through a common forum, can reach higher scores through
cooperation, but growing it further only changes a single sample rather than adding samples
to select from, so its score does not rise steadily with size.

The authors, Junlin Wang and Haozhe Chen with colleagues at Duke University, Modal Labs,
Princeton University and New York University, frame this as losing one half of what is
needed either way. Parallel agents maximize the gain from variance across many draws but each
draw has a low mean because a lone agent often gets stuck. One big team raises the mean of
its single draw through collaboration but throws away the gain from variance, and it even
loses exploratory diversity as large groups of language models, like large groups of people,
converge on one solution. The practical question is therefore how to keep improving as the
budget grows from ten agents to one hundred agents, each running for twelve hours in its own
sandbox, rather than saturating at twenty or falling backward at one hundred.

## Main ideas

1. **Parallel agent teams as Best-of-N over small teams.** The central proposal is to spend
a fixed budget B of agents, each running the same fixed time, on N = B/k independent teams
of size k and keep the best team's result, where a team is a small flat group of peers that
share a forum and a team's score is the best verified submission of any member. This family
has parallel agents at k = 1 and one big team at k = B as its two ends, with parallel teams
of ten as the tested default. The intuition is deliberately two-sided: collaboration inside
each team raises the mean of each sample, while sampling across several teams preserves the
variance gain that makes Best-of-N work, keeping the method on the steep early part of the
curve where each extra sample still helps a lot.

2. **Statistical model of mean plus variance gain.** The expected best of N draws is modeled
as the mean score of one draw plus a gain from spread that grows with the number of draws the
budget buys, formalized for roughly normal scores as mu plus sigma times a_N, with leading
approximation mu plus sigma times the square root of 2 ln(B/c) for a method costing c per
sample. That equation yields an equal-budget rule for when a costlier method is worth it, a
marginal return of sigma over B times the square root of 2 ln(B/c) that grows with cost c,
and an optimal-team-size condition where value V_k(B) keeps rising in k while marginal mean
and spread gains outweigh the sampling penalty. In plain terms, expensive teams sit on the
steep part of their curve while cheap agents are already flat, so teams gain more from the
next unit of budget even though they buy fewer samples.

3. **Equal-budget analysis extended to sessions and models.** The same cost-versus-samples
equation is applied beyond teams versus agents to judge any way of producing a sample,
including letting one agent work longer and switching to a stronger model. On Graph Node
Classification, a machine-learning task from EdgeBench, a twelve-hour agent costs as much as
a team of two working six hours each, yet doubling session length raises the mean only from
52.0 to 52.7 against about 3.4 points needed to pay off, so long agents lose even to Best-of-N
over short agents while a team of two raises the mean by 5.4 points and wins. With DeepSeek
V4.1 Flash, a stronger open model used as a second testbed alongside the main Qwen3.8-27B
model, the framework explains why teams gain less where the single agent already has high
mean and small spread and win clearly where the task remains hard for the model.

## How it works

Each agent runs in the Codex harness, an agentic coding scaffold, inside its own sandbox with
its own context and can call the task scorer during the run, for twelve hours per agent and
six hours on Browser Exploit, a cybersecurity ladder task from ExploitBench. A team is flat
by default: there are no roles, no manager and no assigned work, only a shared forum where
any agent can post and read notes at any time using an emergent ALLCAPS-tagged register with
words like WIN, BEST and FAIL. Collaboration is voluntary and fast, with a median reply gap
around thirteen minutes for Qwen3.8-27B and most questions answered within two hours, and
agents do not simply defer to whoever is ahead. A team's output is defined as the best
verified submission among its members, and parallel teams are N such teams run independently,
so the reported metric is the expected best over all subsets of size N, computed exactly
from sorted pool scores rather than from a single lucky draw.

The experimental sweep behind the curves covers twelve long-horizon optimization tasks from
six benchmarks: EdgeBench for geophysics, hydrogeology, machine learning, heuristic
optimization and math formalization, MLS-Bench for ML systems and active learning,
ExploitBench for the browser exploit, KernelBench and KernelBench-Verified for GPU kernel
optimization, and TopOpt for structural design. Each task has about one hundred independent
runs and ten teams of ten, and four tasks also have single teams of sixteen to one hundred
agents to trace the one-big-team curve. At fixed one-hundred-agent budget the authors vary
team size directly, from one team of one hundred down to one hundred agents, and at equal
dollar cost they also compare 27B-model teams against GPT-5.6-sol, a frontier model used as
a cost baseline. Longer-session ablations read the same runs at hour six and hour twelve to
isolate what extra time alone buys versus what a second teammate buys.

## Evidence & results

With Qwen3.8-27B as the main model, parallel teams of ten beat parallel agents on eleven of
twelve tasks at a fifty-agent budget and on ten of twelve at one hundred agents, with the
largest gap where individual agents rarely succeed. On Carleson Formalization, a Lean proof
task where scores accumulate toward one hundred, the best of one hundred agents scores only
19.0 while the best team scores 54.8, a near tripling that shows what a higher-mean sample
can unlock. Averaged over all twelve tasks the teams score ten percent higher at a total
budget of ten agents and twenty-seven percent higher at one hundred agents, and from ten to
twenty agents each extra agent adds 1.27 percent to team scores against only 0.64 percent for
agents, which is why the gap widens as budget grows. Parallel agents saturate quickly: by
twenty agents each task has already captured sixty to ninety-four percent of the total gain
that about one hundred agents bring, with fifty agents already at eighty-one to one hundred
percent of the one-hundred-agent gain, while teams keep climbing.

Against one big team the advantage is consistent wherever large teams were run. At one
hundred agents ten teams of ten beat one team of one hundred on all four tested tasks by
eight to thirty percent, the single-team score drops from sixty-four to one hundred agents
on all four, and on two tasks the hundred-agent team even scores below the best of one
hundred independent agents. Holding budget at one hundred agents and varying size always
favors an interior size, with ten teams of ten highest on three tasks. The normal-distribution
model using only mean mu and spread sigma predicts the right sign of the team gain on nine
of twelve tasks and matches size well on near-normal tasks such as Graph Node Classification
and Browser Exploit, including the measured marginal-return ratio of 1.27 to 0.64 percent.
At equal dollar cost the 27B-model teams also beat GPT-5.6-sol on four of eight tasks, and
with DeepSeek V4.1 Flash the team advantage persists on tasks still hard for the model but
shrinks where Best-of-N alone quickly reaches the top.

## How to apply it

Use this pattern whenever you have a verifier and care only about the best artifact: a
fastest kernel, a highest-scoring design, a passing proof, or any submission where an
automatic judge can rank candidates without human taste. Fix a total agent budget and a fixed
per-agent time, split it into several small flat teams rather than many loners or one giant
room, and keep the best team's best submission. Teams of ten are a tested starting point at
budgets up to one hundred agents, but the deeper rule is to pick an interior size: large
enough that teammates actually lift each other's mean through shared tricks and negative
results, small enough that you still have several independent teams to select from. Give each
agent its own sandbox and a shared append-only forum with no manager, allow frequent short
tagged updates, and define team score as best verified submission so exploration is safe.

Before paying for a costlier sample, apply the paper's equal-budget check in rough form:
a method costing c times more must raise the single-sample mean by on the order of sigma
times log c over the square root of log B to break even, a hurdle that shrinks as budget B
grows. That is why doubling session length usually fails while adding a teammate often pays:
on the measured task the longer session gained 0.7 points against roughly 3.4 needed, while
the team gained 5.4. If your single-agent distribution already has high mean and tiny spread,
expect Best-of-N alone to top out quickly and teams to add little; if agents still vary
widely and often fail, expect teams to add a lot. Log every run's best verified score so you
can estimate these Best-of-N curves by subset averaging instead of trusting one draw.

## Limitations & open questions

The statistical model captures the mechanism but not precise forecasts, because real score
pools are often far from normal. It overpredicts the best of one hundred agents on nine of
twelve tasks, fails worst with long lower tails of failed runs that inflate sigma on Ad
Placement Optimization and Active Learning, and misses most of the forty percent team gain
on KDA Chunk Forward where scores pile below a ceiling near twelve that a normal fit does
not have. The authors conclude that accurate forecasts need a fit to the upper tail rather
than the whole distribution. The large-budget lead of small teams over short agents also rests
on few runs in places, such as only ten teams of two in the session-length study, and the
six-hour agents were the same twelve-hour runs read early rather than agents told they had
only six hours, so pacing effects remain open. Team internals are largely unoptimized: only
flat forums were scaled, manager-worker variants and optimal size as a function of budget
are left for later, and the cybersecurity uplift implies single-agent evaluations may
understate what parallel teams can do, which raises both a benchmarking gap and a safety
consideration the paper scopes to one patched 2024 vulnerability run in isolated VMs.
