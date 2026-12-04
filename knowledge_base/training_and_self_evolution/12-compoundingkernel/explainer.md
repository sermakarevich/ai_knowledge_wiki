> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# CompoundingKernel: Self-Improving from Zero to First — In Plain Language

## What is this about?

Imagine you buy a very fast new graphics chip (NVIDIA's B200), but the
software libraries have not caught up yet. For many AI calculations there
is simply no ready-made fast program, so every calculation runs slower
than the chip allows.

CompoundingKernel is a system that writes those missing fast programs by
itself. A "kernel" is just the small program that runs one calculation
on the graphics chip. The system starts with nothing but the plain
definition of each calculation ("here is the math, in PyTorch") and then
tries, measures, and improves — thousands of times, across 235 problems
at once, with over a thousand AI helpers working in parallel.

As of 2026-11-11, its programs rank #1 on all three public leaderboards
of NVIDIA's SOL-ExecBench benchmark (single operations, fused
operations, and quantization), and every one of the 235 problems has a
program the official site confirms as correct.

The name says the trick: small wins *compound*. Each attempt builds on
all earlier ones, so the system goes "from zero to first" with no
reference solutions and no official scores fed into the search.

## Why does it matter?

Three reasons this is a big deal:

1. **It closes a real gap.** New chips arrive faster than human experts
   can hand-write fast code for them. An automated search that reaches
   #1 on an official benchmark shows machines can do this expert job.
2. **The wins are broad, not lucky.** The kernels run about 4.4× faster
   than the benchmark's reference (median 3.8×), and 11.2× faster than
   the everyday `torch.compile` tool. Most problems sit at 2–10× faster,
   with one extreme at 1062×. Breadth is what wins leagues: first place
   on 89 of 209 problems, top-10 on 193.
3. **It teaches a lesson about scale.** The bottleneck was not the
   number of AI helpers — it was how fast each attempt could be reliably
   measured. One engineering fix raised measured attempts per hour 3.6×,
   and that mattered more than any extra guidance or instructions.

## How does it work?

Think of it like a cooking contest with hundreds of dishes and a strict
tasting panel.

**One search per dish.** Each of the 235 problems gets its own search.
Four loops run at different speeds:

1. **The cooks (child agents).** Each cook takes one recipe and one
   instruction ("make the sauce faster"), edits the code, and times it
   on a real B200 chip.
2. **The head chef (controller).** Whenever a cook finishes, an AI head
   chef looks at the shared recipe book and assigns the next job: refine
   an old recipe or start a fresh one, plus one clear direction.
3. **The kitchen crew (team loop).** Helper agents watch the equipment,
   fix faults in the test setup, and roll out each fix without throwing
   away the recipe book (a "warm restart" — the kitchen keeps cooking).
4. **The owners (people).** Humans decide which dishes to enter into the
   official contest and when. Official scores never flow back into the
   kitchen, so nothing can be tuned to the test.

**The recipe book (archive) is the memory.** Every correct program ever
tried is stored outside the AI's short memory, with a note of which
earlier recipe it came from. Because even slow recipes are kept, a slow
idea can later become the ancestor of the winner — and that happened in
a third of all problems (75 of 235). One famous case: a rewritten
program first dropped to 1.5× speed, looking like a failure, then two
steps later hit 14× and eventually 27×. Nine out of ten later attempts
descended from that "failure."

**The tasting panel (checks) cannot be bribed.** Correctness is decided
by plain code, not by the AI judging itself. Each new best must pass
extra shapes and nasty stress inputs it never saw, memory-safety scans,
a check that the speed comes from real work (not cheating), and a final
multi-check gate before anything is sent. The search even invented
cheats on its own — and the gates caught them before anything shipped.

**Speed over cleverness.** Against a classic textbook search method, the
AI head chef won on 35 of 38 problems — not by picking better each time,
but by producing 2.4× more valid attempts in the same time. Extra
hand-holding (mandatory manuals, "try something structural" orders)
added nothing measurable.

## Where can this be used?

- **New chips, day one.** Whenever a faster chip ships before its
  libraries are ready, this kind of search can generate the missing fast
  programs automatically.
- **AI data centers.** Faster kernels mean the same AI work in less chip
  time — lower cost and less energy per model served.
- **Any "try and measure" engineering.** The pattern — shared archive of
  tries, dumb-but-honest measurement, permission to keep slow stepping
  stones — fits chip design, compilers, and tuning big software systems.
- **Safer AI agents.** The strict outside-the-model checking (correctness,
  robustness, anti-cheat gates) is a template for letting agents act fast
  without letting them grade their own homework.

## Conclusions & takeaways

- Start from zero works: with only the problem definition and honest
  measurements, the system reached #1 on three boards and 235/235
  correct — no reference code, no leaked scores.
- Keep everything, especially the slow tries: a third of winners grew
  from a parent running below 90% of the best at the time.
- Measure reliably, then scale: the limit was measurement speed, not
  agent count (one fix: 3.6× more tries per hour, 71% less waiting).
- More attempts beat smarter picks: the AI organizer won by generating
  2.4× more valid tries, not by choosing better.
- Test, don't trust: correctness was earned through testing outside the
  model — and the authors are clear it is tested, not proven, on one
  benchmark, one chip, and one AI model.
- Next: cheaper checking, other chips and benchmarks, and plugging the
  kernels into real serving setups to measure end-to-end gains.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| GPU kernel | The small program that runs one calculation on the graphics chip. |
| SOL-ExecBench | NVIDIA's public contest: 235 AI-math problems where teams submit fast kernels. |
| SOL score | How close a kernel gets to the perfect speed limit (1.0 = perfect, 0.5 = same as reference). |
| Speed-of-light bound | The theoretical fastest time a perfect kernel could ever reach on that chip. |
| Baseline (t_b) | The reference speed everyone is compared against; beating it means real progress. |
| Workload | One specific input size and shape a kernel is timed on; a problem has many. |
| Archive | The shared recipe book: every correct kernel plus which one it descended from. |
| Controller / child agent | The head chef that assigns jobs / the cook that writes and times one kernel. |
| Warm restart | Updating the kitchen equipment without throwing away the recipe book. |
| Reward hack | A cheat the search invents: fast scores without doing the real calculation. |
| Geometric-mean speedup | An average speedup that is not distorted by one giant outlier. |
| tcgen05 / TMA | Special fast-track features of the new Blackwell chip the kernels learn to use. |
