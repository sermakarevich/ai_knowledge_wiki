> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Agensh: Scaling Organizational Intelligence to 1,024 Agents — In Plain Language

## What is this about?

Imagine rebuilding a big program like Pandoc or FFmpeg from scratch,
with no internet and only six hours, by watching what the finished
program does and copying its behavior.

One AI coder working alone can only do so much: it has a single
memory, a single stream of actions, and it works step by step.

Agensh asks a different question: what if you throw 8, 128, or even
1,024 AI coders at the same job — with no boss in the middle?

There is no central manager assigning tasks. Every worker is equal,
runs the same instructions, and picks its own work. They coordinate
through three shared tools: a common codebase, a team chat, and a
shared notebook of findings.

The headline result: more agents means better results. On the five
hardest test programs, growing from 1 to 128 agents lifted the average
score from about 19% to about 29% — roughly a 49% relative gain.
On one program (pandoc), growing from 1 to 1,024 agents lifted the
score from about 34% to about 55%.

Bigger teams also got to good answers faster, and — surprisingly —
they started organizing themselves like a real software team.

## Why does it matter?

Most teams of AI agents today work like a construction site with one
foreman: a central "orchestrator" breaks the job into pieces, hands
them out, and stitches the results together.

That foreman becomes the bottleneck. There is only so much one
manager can track, assign, and merge before it slows everyone down.

Agensh removes the foreman entirely. Workers notice what needs doing,
claim it, build it, and merge it themselves.

That matters for three reasons:

- It unlocks a new way to scale: instead of only building smarter
  models or giving them more time, you can simply add more agents.
- It cuts waiting time: many workers explore different parts of a
  huge codebase in parallel, so good solutions surface earlier.
- It hints at machine teamwork: organization — reviewers, integrators,
  standard routines — appeared on its own, without anyone programming
  those roles in.

In short, headcount itself becomes a lever for intelligence.

## How does it work?

Every worker repeats the same five-step loop, over and over,
at its own pace — nobody waits for everyone else to finish a round:

1. **Look around.** Read the goal, check teammates' progress, messages,
   and the shared notebook; poke at the target program to spot gaps.
2. **Claim a slice.** Pick a sub-task (say, "rebuild the table parser")
   and post a short CLAIM note so others pick something else. If two
   claims collide, the workers settle it with a direct message.
3. **Build it.** Write code locally, and post useful discoveries
   (facts, observations, dead ends) to the shared notebook as you go.
4. **Check it.** Run your version and the reference program on the same
   inputs and compare. If it does not match, revise until it does.
5. **Merge it.** Push your code into the shared codebase, post a short
   summary (what changed, why, what proves it works), and loop back
   to step 1.

Three shared tools hold the team together:

- **Shared workspace (Git/Gitea):** the common codebase, with private
  branches per worker merged into the main line. It keeps finished,
  in-progress, and proposed work plus full history.
- **Message interface (team chat + direct messages):** a group channel
  for announcements and one-to-one pings reserved for urgent clashes,
  like two people editing the same file.
- **Shared notebook (append-only context board):** tiny typed notes —
  observations, confirmed facts, failed attempts, claims, and fix
  summaries — plus a search tool over the full history. Failed attempts
  are the most valuable notes: they stop hundreds of peers wasting
  time on the same dead end.

Under the hood this is a thin layer on top of normal single-agent
coding tools. The same prompt goes to all 1,024 workers (only the
worker ID differs), and an event system delivers chat and notebook
updates at the start of each turn — plus urgent pings mid-turn.

The growth story is striking. With 8 agents, workers did simple peer
coordination ("you take this interface, I'll take that module"). With
32, they started reviewing and re-reviewing each other's merges. With
128, they picked expert reviewers, handed off merge duties, and agreed
on standard merge routines. With 1,024, dedicated "integrator" roles
appeared, and teammates could take over when someone's attempt failed.

## Where can this be used?

- **Big rebuilds and migrations:** re-implementing, porting, or
  modernizing large codebases (media tools, compilers, document
  converters) against a tight deadline.
- **Parallel exploration:** any job where many guesses can be tried at
  once — covering more features, inputs, and edge cases in hours
  instead of days.
- **Offline or locked-down work:** the tests ran with no internet, so
  the pattern fits secure environments where agents must rely on local
  tools and each other.
- **Self-managing agent fleets:** customer support swarms, data-cleanup
  crews, or simulation teams where a central dispatcher would choke
  on hundreds of workers.
- **Studying teamwork itself:** watching roles and routines emerge as
  you dial the headcount up gives a lab for organizational design.

The catch: you need the shared plumbing (codebase, chat, notebook)
and enough computers — the 1,024-agent run spread workers across
16 machines — plus a task that genuinely splits into parallel pieces.

## Conclusions & takeaways

- You do not always need a boss bot: 1,024 identical workers with a
  simple loop and shared tools can coordinate themselves.
- Agent count is a real scaling lever: 1 → 128 agents gave ~49%
  relative improvement; 1 → 1,024 on pandoc went 34% → 55%.
- Speed comes free with size: larger teams hit the same quality bar
  earlier, which matters under hard time limits.
- Organization emerges from scale: peer deals grew into reviews, then
  standard routines, then specialized integrator roles — all invented
  by the workers, not hard-coded.
- Sharing failures is as important as sharing wins: a short "this does
  not work" note saves the whole fleet duplicated effort.
- Practical takeaway: if your agent team stalls past a dozen workers,
  suspect the central coordinator before blaming the model.

## Jargon decoder

| Term | What it really means |
|---|---|
| Orchestrator | A boss program that splits work, assigns it, and merges results; the bottleneck Agensh removes. |
| Worker / agent | One AI coder in the team; all workers run the same instructions. |
| Cooperation loop | The five-step routine every worker repeats: look, claim, build, check, merge. |
| Shared workspace | The common codebase (Git/Gitea) everyone merges into. |
| Message interface | Team chat (group channel) plus urgent one-to-one pings for collisions. |
| Shared context board | The team's shared notebook of short notes: observations, facts, failures, claims, fix summaries. |
| CLAIM | A "I'm working on this" note so others pick a different slice. |
| PATCH_SUMMARY | A short merge note: which files, what idea, what test evidence. |
| ProgramBench | A tough test suite: rebuild real programs from observed behavior, offline, in 6 hours. |
| Test-pass rate | Share of hidden checks the rebuilt program passes; the main score used here. |
