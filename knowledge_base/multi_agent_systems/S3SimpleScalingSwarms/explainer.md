> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# s$^3$: Simple Scaling of Swarms via Cooperative Multi-agent RL — In Plain Language

## What is this about?

Imagine you send a team of four AI helpers to solve a puzzle together.

Today, most multi-agent systems work like a strict office: a boss assigns
tasks, everyone has a fixed role, and they talk in fixed rounds.

s3 (Simple Scaling of Swarms) tries the opposite. It gives every agent the
same brain — one shared policy — and no boss, no roles, and no turn order.

Each agent works on its own copy of the task at the same time. The only way
they can coordinate is by sending each other short text messages, whenever
they want, to whoever they want.

Nobody tells them how to organize. They learn it themselves through practice,
because the whole team gets one shared reward: the team wins if *any* agent
finds the right answer.

The paper tests this in two situations. One is a coordination puzzle where
each agent holds a secret number and someone must collect them all. The other
is a maze search where each agent explores a branching tree and sharing
discoveries avoids repeated work.

## Why does it matter?

Hand-designed teamwork is brittle. A fixed leader, fixed roles, and fixed
message rounds are guesses made before seeing the problem.

They tend to duplicate work, flood everyone with updates, and struggle when
agents disagree. And as teams grow, the inbox chaos grows fast: possible
inbox states grow like 2^N, and all-to-all messages grow like N times N.

s3 matters because it shows teamwork itself can be learned, not scripted.

With the same training and token budget, s3 teams beat the natural baseline —
best-of-N, which just runs N solo agents and picks the best answer — by a
wide margin. On the number-combining task, s3 reaches about 93% success while
simpler training reaches about 35% and 13%.

In maze exploration, six communicating agents beat six independent agents by
about seven percentage points. Removing messages costs about 19 points and
nearly doubles repeated searching of the same rooms.

It also generalizes: teams trained with four agents still work well with six,
eight, or sixteen agents, with no retraining.

## How does it work?

Think of it as training a sports team rather than coaching each player alone.

First, one shared brain controls all agents. There are no separate leader and
worker models — just N copies of the same model with different names.

Second, the team shares one score. The reward is 1 if at least one agent gets
the right final answer, minus a small cost for tokens spent. The token cost is
charged only when the team succeeds, so failing fast is never rewarded.

Using the team's best answer — not the sum or average — is deliberate. A sum
would reward big teams just for being big. An average would push every agent
to solve everything alone instead of cooperating.

Third, training compares whole teams, not individuals. Several teams try the
same problem, their scores are normalized, and every token each agent wrote —
reasoning, moves, or messages — gets its team's score. So useful messages get
reinforced and useless chatter gets trimmed.

Fourth, messaging is simple and voluntary. An agent can message one teammate
or broadcast to all, check who wrote while it was busy, and read messages when
it chooses. If it goes quiet, it just waits until a new message wakes it up.

Over about 200 rounds of training, a pattern emerges on its own. Agents learn
to each send about one broadcast with their finding, and to share *before*
reading — the opposite of waiting for others to do the work. Explorers learn
two habits: "I am checking this branch" and "this branch is empty."

## Where can this be used?

This is a research result, not a ready product, but the pattern is general.

Any job where several AI agents could split work and share notes could use
learned coordination instead of fixed workflows: parallel web research, code
search and testing, data cleaning across many files, or robot and drone teams
mapping an area.

The maze result is the clearest template: when a task is mostly parallel
search, a little communication lets four agents do the work of six, because
they stop re-checking branches a teammate already ruled out.

The number-combining result is the template for fragile teamwork: when success
needs every piece of private information, learned sharing habits beat hoping
that independent tries will somehow fit together.

The limits matter too. Maze agents needed example demonstrations to start
searching at all — pure trial and error from scratch barely worked. And false
"this branch is empty" reports hurt a lot: in about a third of failed teams,
someone had believed a wrong report about the branch holding the exit.

## Conclusions & takeaways

- Teamwork can emerge from learning. With a shared reward and free messaging,
  agents invent their own simple protocol: each shares once, early, to all.
- Shared reward fixes a social dilemma. If each agent is scored alone, they
  learn to wait and read first — and then nobody shares. Scoring the team as
  a whole removes the incentive to free-ride, at least where sharing is risky.
- Communication must earn its keep. The paper always compares against
  best-of-N independent tries with the same budget, so gains come from real
  coordination, not just from running more agents.
- Small trained teams scale up. Four-agent training transfers to larger teams
  at test time, solving over 25 times more coordination problems than the
  strongest baseline at double the team size.
- The failure mode shifts. Early failures look like "nobody shared." Late
  failures look like copying errors and false reports — the same mistakes
  human teams make.

## Jargon decoder

| Term | What it means in plain language |
| ---- | ------------------------------- |
| Swarm | A team of AI agents working on the same problem at the same time. |
| Shared policy | One AI model brain copied into every agent, so all agents learn the same habits. |
| Team reward | One score for the whole team: did *anyone* get the right answer, minus a small cost for wasted effort. |
| Best-of-N | The baseline: run N solo agents separately and keep the best answer, with no teamwork. |
| Token budget | A cap on how much each agent may write, counting thinking, actions, and messages. |
| Broadcast | One message sent to every teammate at once, instead of a private note. |
| Social dilemma | A trap where each agent does better by waiting for others to share, so nobody shares. |
| Emergent role | A job nobody assigned — like "branch claimer" — that agents fall into through practice. |
| Generalization to bigger teams | Training with 4 agents but still working well with 6, 8, or 16. |
| Ablation | A check where one piece (like messaging) is switched off to see how much it mattered. |
