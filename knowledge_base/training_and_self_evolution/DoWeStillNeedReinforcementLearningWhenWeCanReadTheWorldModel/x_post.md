> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]] | [[expert|Expert]]

# Do We Still Need Reinforcement Learning When We Can Read the World Model? — X post

## Post

Interesting read on RL from Zhang et al., a research team: read sim code, write policy, skip training.
Codex writes it, fixes it in a few runs; read code first, RL to polish.
DoorKey grid task: 1,789 vs 400,000 steps (DreamerV3).
RL still needed when?
https://arxiv.org/pdf/2611.34656

## Long version

Interesting read on RL from Zhang et al., a research team: read sim code, write policy, skip training.
Codex, an OpenAI coding agent, reads the env source for transitions and rewards, writes a control program, then fixes it after a few test runs. No task-specific RL training; the program uses the same observations and actions as RL baselines.
I would read code first and keep RL to polish: synthesis beat model-free RL in 15 of 16 online tasks, with the DoorKey grid task at 1,789 steps vs 400,000 for DreamerV3, a model-based RL baseline, and 100% on all four MiniGrid tasks.
Caveat: it still trails on precise continuous control such as BipedalWalker and MuJoCo, and the coding-agent compute is unpriced.
RL still needed when?
https://arxiv.org/pdf/2611.34656

## Reply

Zhang et al., arXiv, Nov 2026.

## Media

none

## Why this angle

Core idea: when the simulator source is readable, an LLM coding agent can write the policy instead of training it with RL. The post carries it in "read sim code, write policy, skip training".
Chose the DoorKey efficiency gap (1,789 vs 400,000 steps) over the 15-of-16 scoreboard because a paired number makes the take concrete, and kept the fine-control caveat since the expert verdict is trial, not replacement.
Take rests on: "Changes the default first question from 'which RL algorithm?' to 'is there a readable model worth compiling first?'"
