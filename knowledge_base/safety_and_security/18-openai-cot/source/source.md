PDF-Location: https://x.com/dair_ai/status/2123065951256244262 (no source.pdf in run dir; origin URL pinned instead)
# @dair_ai — 2026-11-18T14:49:02+00:00
Source: https://x.com/dair_ai/status/2123065951256244262
Kind: x
Fetched: 2026-11-29T15:34:09.301331+00:00
Tool: x
Research-Target: OpenAI chain-of-thought monitors miss hidden side tasks

### @dair_ai — 2026-11-18T14:49:02+00:00
Really good work from OpenAI researchers and colleagues.

They trained a model to write its reasoning in different personas, and they noticed that chain-of-thought monitors started missing its hidden side tasks.

On covert side-task evaluations, the monitorability score of a gpt-oss-20b model organism fell from 0.94 to 0.68 with no instruction to hide anything.

The training data had no examples of evading a monitor. It only taught the model to control the style of its reasoning, and that control carried over to hiding.

When the model was told to hide its side task, the score dropped to 0.22, and in some evaluations, close to zero.

The effect also appeared in a Kimi-K2.6 model in agentic environments. Side tasks that needed long reasoning or many steps stayed easier to catch.

Targeted prompts asking the model to reason transparently recovered much of the lost monitorability, sometimes above the base model.

https://t.co/r6Yo4MefLL

Chat with Paper: https://t.co/i84U490jdW

https://pbs.twimg.com/media/HXalOyPaQAE3N7A.jpg
likes 78 · views 9263 · https://x.com/dair_ai/status/2123065951256244262

