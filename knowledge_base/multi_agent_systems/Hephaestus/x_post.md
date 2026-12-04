> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Ido-Levi/Hephaestus — X post

## Post

Interesting read on agent coding from Ido-Levi's Hephaestus, coding backend, suggesting: 3 phases, agents branch into any phase.
Tickets branch it: 1 task to 5 builds.
Copy ticket+validators, skip tmux/SQLite. Alpha, no benchmarks.
Let agents branch alone?
https://github.com/Ido-Levi/Hephaestus

## Long version

Interesting read on agent coding from Ido-Levi's Hephaestus, coding backend, suggesting: 3 phases, agents branch into any phase.

Analysis, build, test are phase types, not fixed steps. A test agent finding a speedup opens its own research task; 1 analysis fans out to 5 builds.

Kanban tickets with blockers carry the state; read-only validators and Guardian/Conductor scores keep agents aligned.

My take: copy the ticket+validator pattern, skip the tmux/SQLite runtime. It is Alpha: README stories, no benchmarks, hand-tuned limits. Still, the shift stands: define phase types and done-definitions, let agents propose branches.

Would you let agents branch alone, with ticket and validator gates?
https://github.com/Ido-Levi/Hephaestus

## Reply

Ido-Levi's Hephaestus on GitHub, 2026.

## Media

none

## Why this angle

Core idea: workflows branch from agent discoveries via any-phase tasks on Kanban tickets, carried by the post's line "Tickets branch it: 1 task to 5 builds."
Chose the ticket+validator contract over Guardian scores, model routing, or dashboard detail because critical_thinking.md calls validation evidence the strongest and its verdict says "take the phase/ticket/validation/monitor contracts, leave the tmux-and-SQLite runtime"; the 1-to-5 fan-out is the one concrete number, and the Alpha/no-benchmarks caveat is what changes how to weigh README stories.
