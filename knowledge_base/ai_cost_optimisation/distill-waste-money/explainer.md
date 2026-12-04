> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# How Do AI Agents Waste Your Money? — In Plain Language

## What is this about?
Think of an AI agent as a helper that thinks out loud, writes messages, and uses tools to finish a job for you.
Every word it writes and every tool it calls costs money, because you pay per token — a small chunk of text.

This work asks a simple question: of all the tokens you paid for, how many were actually needed?
It says we must separate two things: the total bill, and the wasted part you could delete without hurting the result.
A long job can be worth it if the task is hard, while a short job can still be wasteful if the agent repeats itself.

The headline result: about 18% of the agent's output tokens are waste.
For more than 45% of tasks, one agent's wasted tokens alone are bigger than another agent's entire successful answer to the same task.
And when the agent runs, 41–46% of its private thinking can be cut on the fly without breaking the job.

## Why does it matter?
Right now most reports only tell you the total bill: how many tokens were used, how long it took, how much it cost.
That tells you how much you spent, but not how much was necessary.
If you only try to "use fewer tokens," you might cut the useful thinking and keep the useless repetition.

Waste matters because it is a better target to fix.
The study finds no clear trade-off between waste and success: agents with less waste often still win.
So you can save money without losing quality, if you know where the waste lives.

It also matters because waste hides in different places.
Sometimes the model repeats itself. Sometimes the setup around the model — the harness — causes errors that force retries.
You cannot fix what you cannot see and measure.

## How does it work?
The method has three steps: trace, identify, and verify.

First, trace. All agent activity is routed through a shared proxy that records every turn in the same format.
Each turn is: what the helper program sent in, what the model thought, what it showed to the user, what tools it called, and how many tokens were counted.
This works across different models and setups with only a few lines of code changed.

Second, identify. An AI judge reads the full finished job and marks stretches of text that could be removed without losing useful work.
It sorts waste into four patterns.
Three are strict waste — directly removable: Restate, Duplicate-Fetch, and Padding.
The fourth is Detour — exploration that seemed reasonable at the time but turned out useless later.

Third, verify. The marked stretches are deleted and the job is replayed to check what happens.
Does the task still succeed? Does the next action change much?
Deleting marked waste barely changes success, while deleting all thinking hurts a lot.
That is the proof the waste label is real.

Counting is done carefully. Removed tokens are recounted with each provider's own counting tool, so the dollar estimate matches how each company bills.
Original tokens minus cleaned tokens equals wasted tokens.

## Where can this be used?
Anyone who builds or pays for agents can use this idea.

If you pick models: compare them not just on total cost, but on waste share. One model wastes 11% and another wastes 25%, and the cleaner one can still win more often.

If you tune thinking: do not just turn thinking up or down. More thinking makes private thought longer and more wasteful, but makes visible answers and tool calls cleaner. You need separate controls for the two.

If you build the harness — the software around the model that gives it tools and memory — fix the connection bugs first. Wrong Python setup and bad timeout settings caused many retries. Also stop early when the task becomes impossible, like when the network is gone.

If you design tasks: expect more waste on open-ended jobs with many unfamiliar tools, where the agent must wander before it finds the right path.

## Conclusions & takeaways
Total cost is not waste. Measure what is removable, not just what is spent.
About 18% of output is removable, mostly from detours through unfamiliar tools and places.

Waste depends more on the task, tools, and harness than on which model you pick.
Longer runs and longer contexts do not always mean more waste. Sometimes a big context is the result of waste, not the cause.
Extra thinking does not simply become waste: at max thinking, 6.6 times more thinking still leaves 66% judged useful, and waste is highest early, not late.

The harness shapes everything. The same model and setting can produce four times more thinking in one harness than another, with very different action mixes.
Yet less waste does not always mean better success — how the agent works matters more.

The limits: the judge can be unsure, especially on detours. Only one model's full thinking was visible for deep tests. The setups tested are finite and change fast.
The practical rule: make thinking compact, keep answers and tool calls clean, fix harness bugs, and stop hopeless runs early.

## Jargon decoder
| Term | What it means in plain words |
|---|---|
| Token cost | The total bill — all tokens you paid for in a job. |
| Token waste | The removable part — tokens you could delete without losing useful work. |
| Trajectory | The full record of one job, turn by turn, from start to finish. |
| Harness | The helper software around the model that runs tools, memory, and steps. |
| Strict waste | Waste you can delete right away: repeats, re-fetches, and filler. |
| Restate | Saying again what is already in front of the agent, like quoting a rule it already has. |
| Duplicate-Fetch | Asking a tool for the same thing twice when nothing changed. |
| Padding | Filler text that does not move the job forward, like greetings or narrating the next click. |
| Detour | A reasonable guess that led nowhere, such as trying a path that failed or fetching info never used. |
| LLM-as-a-Judge | Using another AI as an auditor to read a finished job and mark removable stretches. |
| Intervention | The check: delete the marked waste, replay the job, and see if success holds. |
| Reasoning effort | How much private thinking the model is allowed to do, from none to low to high to max. |
