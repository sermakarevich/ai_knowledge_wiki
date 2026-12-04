> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Frontier Labs Won't Build Good Harnesses — In Plain Language

## What is this about?

This is about who builds the tools around AI models, and why that matters.

An AI model by itself does not do work for you. It needs a wrapper around it:
the thing that sends files to the model, asks it questions, checks its answers,
and repeats until the job is done. That wrapper is called a harness.

Examples are coding tools like Claude Code, Cursor, or Cline. They can all use
the same model underneath, such as Sonnet, and still feel like totally
different products.

The main claim is simple: a good harness is one that finishes the task using
as few tokens as possible. If two tools do the same job and one uses 5 times
fewer tokens, the cheaper one is better.

But the big AI labs — the companies that build the models and rent huge data
centers — cannot build such careful harnesses. Their business depends on using
lots of tokens, not saving them.

## Why does it matter?

It matters because the harness decides what you really pay.

The same model with a wasteful harness burns more tokens, fails more often,
and costs more per finished task. With a careful harness, even a smaller or
cheaper model can beat a top model on price and results.

It also matters because the labs have spent enormous money on computers that
must be kept busy:

- Anthropic committed about $50B for data centers with Fluidstack.
- OpenAI's Stargate project passed $400B in committed spending.
- All big tech companies together spend roughly $700B per year on AI computers.

Every one of those computers needs tokens flowing through it to pay for
itself. So a lab that saves you tokens hurts its own income.

For buyers, this means flat monthly prices hide the waste for a while, then
the waste shows up as limits, slowdowns, and shrinking usage windows.

## How does it work?

It works through small daily choices that add up.

Picture two teams finding the same waste in their tool — say, the same files
being sent to the model fifty times per session.

An independent harness maker fixes it that night. Saving tokens is how they
win customers, so efficiency is their whole job.

At a frontier lab, the same fix is marked low priority. It loses every planning
meeting to new features that bring more usage and more API calls. Nobody is
acting in bad faith. The engineers are described as excellent. It is just that
saving tokens is not what the company is rewarded for.

Repeat that small bend a hundred times and you get about 1.25 million tokens
of extra baggage per session that no senior manager has a reason to remove.

Flat-rate plans hide this for a time. You pay $20 a month for Pro, or $100 or
$200 a month for Max, and you never see the true cost of each run. The lab
absorbs the extra cost, which is one reason reported margins are only 30–40%.

In March 2026, the cover slipped: some $200-a-month Max users saw a 5-hour
usage window run out in 90 minutes. That is about a 4-times drop that no
subsidy could hide.

Pre.dev says it learned this by building its own harness after the Claude Code
tools failed on long tasks. Once they stopped trying to maximize tokens, they
found easy savings: clean up files before sending them to the model, use short
codes for things that repeat, load extra instructions only when needed, put
clear limits inside the work loop, and stop sending the same context over and
over.

## Where can this be used?

You can use this idea whenever you buy, build, or judge AI tools.

- Buying coding tools: ask for cost per finished task, not cost per seat.
- Comparing vendors: test a careful independent harness with a cheaper model,
  like GLM or Qwen, against a top model like Opus in a wasteful harness.
- Building your own tools: copy the simple savings above — trim files first,
  shorten repeats, load extras on demand, set limits, remove duplicates.
- Planning budgets: expect flat-rate plans to tighten when waste grows, and
  plan for per-task pricing instead.
- Choosing partners: prefer a builder whose income grows when your token bill
  shrinks, not the other way around.

The rule of thumb from the piece: the group that builds the harness and the
group that pays for the data center should not be the same group.

## Conclusions & takeaways

- The harness is the whole car; the model is only the engine.
- Good means frugal: fewest tokens per finished task wins.
- Labs must fill gigawatts of computers, so they are pushed to burn tokens.
- Waste stays low-priority at labs and gets fixed fast by independents.
- Flat rates hide waste until margins break and limits shrink.
- When buyers pay per task, the lean harness wins on price and results.
- You do not need to pick a winner yet — just do not expect the data-center
  owner to sell you the tool that empties the data center.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Harness | The wrapper around an AI model that manages files, prompts, checks, and retries to get a job done |
| Token | A small chunk of text the model reads or writes; you pay for computing based on how many pass through |
| Token-efficient | Finishing the same task while using far fewer tokens, so lower cost and often faster |
| Frontier lab | A large company that trains top AI models and rents huge data centers, like Anthropic or OpenAI |
| Capex | Money spent up front to buy buildings and computers, which then must be kept busy to earn it back |
| Flat-rate pricing | Paying a fixed monthly fee, like $20 or $200, no matter how much computing you really use |
| Subsidy | The lab quietly paying part of your true computing cost to keep the monthly price simple |
| Per-task pricing | Paying based on each finished job, so wasteful tools cost more and lean tools cost less |
| Context injection | Extra files or instructions stuffed into the model's short-term memory, often repeated wastefully |
| Inner loop | The repeat cycle of try, check, and fix that an AI coding tool runs until the task is done |
