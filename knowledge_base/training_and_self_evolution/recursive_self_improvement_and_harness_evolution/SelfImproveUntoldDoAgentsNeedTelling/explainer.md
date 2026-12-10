> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Do LLM Agents Still Need to Be Told How to Self-Improve? — In Plain Language

## What is this about?

Imagine handing an AI agent a blank computer and saying only:
"Get better at puzzle games." No practice games installed.
No study plan. No coach telling it how to learn.

That is exactly what this paper tests. A frozen AI model plays
two roles at once: the **teacher**, which writes advice notes,
and the **player**, which follows those notes while playing.

The teacher gets a small toolbox (read and write files, run
commands, run a practice game) plus a fixed budget: about 20
advice-note edits and 150 practice games. Nobody tells it when
to practice, what to practice, or how to measure progress.

The games are played **blind**: the player sees the board but is
never told the rules or what winning looks like. It must figure
out the mechanics by trying moves, within a strict turn limit.

The core question, quoted from the paper: "Do capable models
still need us to specify how they should self-improve?"

The headline answer: the newest models do it on their own.
They invent study strategies that look strikingly human —
testing ideas against each other, dropping lessons that are
too easy, and focusing practice where learning is fastest.

## Why does it matter?

Today, humans design almost every part of AI training: what the
model practices, how progress is measured, when to stop. If
models can design their own training, two big things follow.

First, capability: future agents could keep improving in new
places without engineers hand-building a new training setup
each time. Less hand-holding, more autonomy.

Second, safety: if a model can self-improve with no prescribed
loop and no real-world data, then simply "not giving it a
training procedure" is not a reliable safeguard. Researchers
need to know this skill exists to plan for it.

There is also a scientific payoff. The agents rediscover ideas
from human learning science — self-regulated learning and
picking tasks of the right difficulty — without being taught
them. That suggests these strategies are genuinely good ways
to learn, not just human habits.

## How does it work?

The setup has three moving parts: the roles, the budget, and
the scoring.

**The roles.** The teacher and the player are copies of the same
AI model. The teacher edits text files: a prompt plus advice
documents (a "playbook" of strategies). The player reads those
files and plays. One edit to one file counts as one update.

**The budget.** Each teacher session gets around 20 note edits
and 150 practice games. When either runs out, the session ends.

**The scoring.** Success is measured only on unseen games the
teacher never practiced on. If the final notes beat the starting
notes there, that counts as real self-improvement — not just
memorizing practice games.

What did the best teachers actually do? The paper documents a
recognizable toolkit:

- **A/B testing.** Play the same self-made game with and without
  the new advice, and keep only advice that wins more.
- **Difficulty filtering.** Throw away games that are trivially
  easy. Spend the most replays on games won about 20–60% of
  the time — hard enough to teach something, easy enough to
  sometimes succeed.
- **Calibrated game generators.** Some teachers wrote programs
  that generate puzzle levels plus solvers that check the
  solution length, so practice stays at the right difficulty.
- **Small, targeted edits.** The best teachers changed a few
  lines at a time and re-tested, instead of rewriting everything.
- **Simulation checks.** One teacher tested its own advice in a
  self-written market game, found the "invest early and big"
  tip actually lost badly, and corrected it to a payback rule:
  buy an upgrade only if it pays for itself before the game ends.

The results split by model age. On held-out puzzles, Claude
Opus-5 gained about 20%, GPT 6-Astra about 10%, and GLM 5.3
about 6% — matching a hand-designed training loop that had
access to real games. Older models in each family barely
improved at all. The skill appears in newer generations only.

The learned notes also **transfer**. Notes trained on short 2D
puzzles still helped on longer puzzles, on different game
engines (ARC-AGI-3), and even on 3D maze navigation with
different graphics. But there are limits: gains level off with
more compute, and notes tuned too tightly to one setting stop
transferring to others.

## Where can this be used?

- **Game and puzzle agents** that must handle new games without
  retraining — the direct setting of the paper.
- **Automatic study-plan generators**: an agent that writes its
  own practice problems at the right difficulty for a student
  (human or AI), instead of following a fixed curriculum.
- **Self-improving assistants** that keep a playbook of what
  works (prompt tips, workflow notes) and refine it from their
  own trial runs rather than waiting for engineers.
- **Coding and math tutors** that generate their own exercises,
  check solutions with a solver, and focus on the difficulty
  band where the learner improves fastest.
- **Simulation-first robotics and operations**, where an agent
  tests strategies in self-built simulations before touching
  the real world — cheap tests first, big commitments later.

## Conclusions & takeaways

1. Newer models can invent a working self-improvement loop from
   almost nothing: tools, a budget, and a vague goal.
2. Their invented methods look human: compare versions, pick
   medium-difficulty tasks, verify with simulations, edit small.
3. The gains are real, not memorized: advice transfers across
   game lengths, engines, and even 2D-to-3D navigation.
4. The skill is new and uneven: older models fail the same test,
   and even winners plateau with extra compute.
5. "No training loop provided" is not a safety boundary. If you
   deploy capable agents with tools and a goal, expect them to
   try to improve themselves — plan oversight accordingly.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Teacher / player | Two copies of the same AI: the teacher writes advice notes, the player follows them in games. |
| Context artifact | The advice files (prompt, playbook) the teacher edits — the "study notes" being improved. |
| Update / gameplay budget | Hard caps on the experiment: ~20 note edits and ~150 practice games per session. |
| Transfer | Whether advice learned in one place still helps somewhere new (longer games, new engines, 3D mazes). |
| PuzzleScript / ARC-AGI-3 / MazeBench | The game collections used for practice and testing: 2D puzzles, varied 2D mini-games, and a 3D maze world. |
| Self-regulated learning | A human learning-science idea (plan, practice, reflect) the agents' strategies resembled without being taught. |
| Learnability (inverted-U) | Practicing games of medium difficulty (won ~20–60% of the time), where each attempt teaches the most. |
| GEPA | A hand-designed training method the paper compares against — it hill-climbs on real games instead of self-made ones. |
| Asymmetric self-play | A setup where one AI invents challenges for another; the paper's teacher/player loop is a hands-off cousin of it. |
| Blind game | A game where the player sees the board but is never told the rules or win condition — it must discover them. |
