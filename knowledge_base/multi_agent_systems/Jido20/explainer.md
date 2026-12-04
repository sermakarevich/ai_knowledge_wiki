> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Jido 2.0 is now available · Agent Jido — In Plain Language

## What is this about?

This is an announcement with a backstory: a toolkit for building AI agents has released a major new version.

The toolkit is called Jido. Version 2.0 is finished and available on Hex now, after 18 months of building, rewriting, and rethinking.

Before Jido, there was BotHive, a bot platform started in 2024. Then the AI wave arrived and the project changed direction.

The author made a bet: the BEAM is the best runtime for agent systems. That bet shaped everything that followed.

Version 1.0 came out last March. It worked, but it was hard to use. Version 2.0 is a rewrite that tries to fix that.

The slogan for the fix is simple: Simpler APIs. Less ceremony. BEAM-first from the ground up.

## Why does it matter?

Because building agents is easy to demo and hard to sustain. Many people can make one agent work once.

Far fewer can keep many agents running at once, for a long time, without crashes or slowdowns. That is the problem this project cares about.

The author argues that popular tools handle this poorly. TypeScript agent frameworks are described as toys: single-threaded event loops trying to juggle concurrent agents with promises and prayer.

In plain terms: one lane of traffic trying to carry many cars at once, held together by hope. It works until the load grows.

Python agents are described as doing a little better, but still unable to stay up after a long time. They work for a while, then fall over when you need them most.

The BEAM, by contrast, was built for exactly this kind of work. It was designed to run many small tasks at the same time and keep running for a very long time.

After 18 months of working with agents on the BEAM, the author says that bet certainly looks to be paying off.

It also matters because version 1.0 got in its own way. The author admits version 1.0 was overengineered.

He was still learning OTP in depth, and it showed. Extra abstractions were added that did not make sense in practice.

The result was friction on basic tasks. Things that other agent frameworks made easy out of the box were harder than they needed to be.

The feedback from users was clear and consistent: people wanted to build agents, not fight the framework. Version 2.0 exists to answer that feedback.

## How does it work?

At the level explained here, it works by removing obstacles rather than adding features. Think of 1.0 as a workshop where the door was hard to open.

Version 2.0 tries to make the door easy to open. First, it leans on the BEAM from the start instead of copying ideas from other languages.

It uses what the BEAM already does well: running many things at once and staying up. That is the meaning of BEAM-first from the ground up.

Second, it simplifies how builders interact with it. Simpler APIs means fewer complicated instructions to learn. Less ceremony means fewer setup steps before you can do something useful.

Third, it drops abstractions that did not earn their place. An abstraction is a wrapper meant to make hard things easier, but in 1.0 some wrappers made simple things harder.

Version 2.0 rethinks them after 18 months of practice and deeper learning of OTP. No new functions are listed in this section itself; the message is direction, not a feature list.

The shift is from overengineered and hard to start toward simple, practical, and BEAM-first.

## Where can this be used?

Anywhere someone wants to build AI agents without wrestling the toolkit. The most natural fit is long-lived, concurrent agents.

That means agents that need to stay running for hours or days, or many agents running side by side without constant restarts.

It is also a fit for teams already using Elixir or curious about the BEAM. If they tried 1.0 and gave up because basic tasks took too much effort, 2.0 is meant for them.

If they use another framework but keep hitting limits with concurrency or uptime, this gives them another option to consider.

It is less about one specific app and more about a way of building: fewer workarounds, less setup fuss, more time spent on what the agent should do.

## Conclusions & takeaways

The story is short and honest. A project started as BotHive in 2024, then pivoted to AI agents on a bet about the BEAM.

The first attempt was overbuilt by someone still learning the underlying platform. Users said so, clearly and consistently.

The second attempt listens to them. Eighteen months of rewriting led to a simpler release, now available on Hex.

The broader lesson: frameworks should reduce friction, not add it. If builders spend more time fighting setup than building agents, something is wrong.

Version 2.0 is presented as the correction to that problem.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| BEAM | The engine that runs Elixir programs, known for handling many tasks at once and staying up a long time |
| Hex | The place where Elixir packages are published and downloaded, like an app store for code |
| OTP | A set of trusted building blocks on the BEAM for running reliable, long-lived programs |
| Agent framework | A toolkit that gives you ready-made parts for building AI agents |
| Agent | A program that can do tasks on its own, often by calling an AI model and taking actions |
| API | The buttons and handles a toolkit gives you to tell it what to do |
| Abstraction | A shortcut that hides messy details so you can work at a higher level |
| Ceremony | Extra setup steps you must do before anything useful happens |
| Overengineered | Made more complicated than it needed to be |
| Single-threaded event loop | A design where one worker handles many jobs by switching quickly, which can struggle under load |
| Concurrency | Doing many things at the same time without tripping over each other |
| BotHive | The earlier name for this project in 2024, when it was a bot platform |
