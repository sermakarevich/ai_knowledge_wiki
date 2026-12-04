# Frontier Labs Won't Build Good Harnesses

**Article:** [Frontier Labs Won't Build Good Harnesses](https://pre.dev/blog/frontier-labs-wont-build-good-harnesses-their-incentives-wont-let-them/) — Pre.dev Blog, 2026

## Human Readable TL;DR

The big companies that build smart computer programs have spent huge amounts of money on large computer centers, so they need customers to use a lot of computing power to pay for them. A well built helper program should do each job while using as little computing power as possible, which goes against what those big companies need. Because of this clash, the big companies are unlikely to make helpers that are careful with how much they use, and smaller independent makers whose whole business is saving customers money are more likely to do it.

## TL;DR

The article argues that frontier labs cannot build token-efficient agent harnesses because their unit economics depend on maximizing token flow to fill massive compute commitments, while a good harness is defined as using the fewest tokens possible per task. Flat-rate subscription pricing hides backend waste from users and compresses lab margins, and per-task enterprise pricing will expose efficient third-party harnesses running cheaper models as winners on price-performance. Pre.dev reports building its own harness after Claude Code SDK failures, finding large savings from preprocessing, on-demand loading, and deduplication — work that only happens when incentives reward efficiency.

---

## Problem & Motivation

The same underlying model behaves like a completely different product depending on the harness around it, with wide differences in token burn, success rates, and cost per task across Claude Code, Cursor, Cline, and smaller command-line tools. The article is motivated by this observation combined with the scale of capital commitments behind frontier labs, including Anthropic's $50B data-center commitment with Fluidstack, OpenAI's Stargate program past $400B committed, and roughly $700B in total hyperscaler AI capital spending this year. Once that hardware is bought, every GPU needs tokens flowing through it, so the lab's revenue rises with usage while the customer's interest lies in completing each task with as few tokens as possible. This direct conflict means inefficiency inside first-party harnesses is not an accident to be fixed but a structural outcome, and the motivation is to explain why independent harness-makers will win on efficiency even though labs claim they understand their own models best.

## Main Original Ideas

1. **A good harness means fewer tokens.** The article defines harness quality strictly as tokens per completed task, where a harness that does the same job with five times fewer tokens is simply better. This reframes evaluation away from model capability toward system design, making efficiency the central measure of harness engineering.

2. **Token waste is a priority problem, not a talent problem.** Anthropic's engineers are described as excellent, but an efficiency fix at a frontier lab is treated as low-priority work that loses every planning cycle to features that drive more API calls, while an independent harness-maker ships the same fix the same night because efficiency is their competitive position. Small bends in priorities compound into session overhead on the order of 1.25M tokens that nobody senior in the lab has a reason to care about.

3. **The flat-rate subsidy hides and worsens waste.** Pro at $20 per month and Max at $100 or $200 per month let users pay a flat fee and get throttled without ever seeing per-run backend cost, with adjusted gross margins reportedly only 30–40% partly because labs absorb the bloat. The subsidy works in two directions by hiding inefficiency from customers while pressuring the lab's own finances toward more usage to fill already-purchased data centers, illustrated by March 2026 reports of $200 per month Max subscribers seeing five-hour usage windows vanish in 90 minutes, an implied roughly fourfold regression.

4. **Harness engineering is a separate discipline.** Building an efficient harness is presented as systems work and constraint design built around refusing every extra token, through preprocessing files before they reach context, shorthand for recurring entities, loading skills on demand instead of at session start, placing constraints inside the loop, and deduplicating repeated context injections. The labs' counterargument that they understand the models best is answered by noting that model knowledge does not transfer to this discipline, and that even genuine efficiency efforts such as token-efficient tooling work inside frontier teams sit within companies whose revenue rises when a one-minute loop becomes a ten-minute loop.

## Key Findings

The article documents the scale of the incentive gap with concrete commitments and pricing outcomes, tying the $50B, $400B-plus, and roughly $700B figures to the claim that labs must maximize throughput rather than minimize it. It finds that flat-rate pricing cannot conceal large efficiency regressions for long, as shown by the March 2026 Max subscriber episode, and that reported 30–40% adjusted gross margins reflect labs absorbing token waste they have little reason to remove. The practical finding from Pre.dev's own build is that substantial waste sits in default tooling behavior, including loading unneeded material at session start and firing repeated context injections dozens of times per session, and that removing it is straightforward engineering once incentives align. The broader market finding is that labs are moving into harness-building because harnesses are capturing value in the stack, yet every correct efficiency decision in that work directly harms their own unit economics, leaving independent builders structurally favored once enterprises buy coding work by task rather than by seat.

## Suggestions & Future Directions

The article suggests customers stop evaluating coding tools by seat price and start comparing cost per unit of completed work, since per-task pricing makes the efficient harness win by default and lets well-built harnesses on cheaper models beat flagship models in wasteful harnesses on price-performance. For builders, it recommends investing in the unglamorous efficiency layer of preprocessing, on-demand loading, tight loop constraints, and deduplication rather than waiting for labs to fix first-party harnesses from the inside. For the market, it frames the path forward as separation between those who sell compute and those who conserve it, arguing that observers do not need to pick a winning harness yet but should recognize that the party building the harness and the party paying for the data center cannot be the same party if efficiency is the goal.

## Authors & Institutions

The piece is published by the Pre.dev team, writing from their experience building their own native harness after encountering failures with the Claude Code SDK on long-running tasks. Frontier labs discussed in the analysis include Anthropic and OpenAI, with references to industry commentary on harness engineering from Martin Fowler and on agent harnesses as the 2026 trend from Aakash Gupta, plus a note on token-efficiency work by Ryan Lopopolo on OpenAI's Frontier team.
