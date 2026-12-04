> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Jido 2.0 is now available · Agent Jido — X post
## Post
Interesting read on Jido 2.0 from the Jido team, an Elixir agent kit, saying simpler beats clever.
1.0 fought users; 2.0 stays BEAM-first, a VM for long-lived agents.
I buy the critique, not the BEAM brag: no benchmarks yet.
What did you delete last?
https://jido.run/blog/jido-2-0-is-here
## Long version
Interesting read on Jido 2.0 from the Jido team, an Elixir agent kit, saying simpler beats clever.
1.0 fought users on basics; 2.0 answers with simpler APIs and less ceremony, BEAM-first.
The BEAM is a VM for concurrent agents that run long; 2.0 is now on Hex for Elixir packages.
Their line: people wanted to build agents, not fight the framework. I buy that lesson: keep the happy path trivially easy and let supervision do the work instead of custom abstractions.
I do not buy the BEAM-is-best brag yet: no benchmarks, no API diffs, no production signal, and the TS/Python rivals go unnamed.
So: watch, do not switch. What did you delete last?
https://jido.run/blog/jido-2-0-is-here
## Reply
Jido team / Agent Jido (jido.run), 2026
## Media
none
## Why this angle
The source's core idea is that Jido 2.0 answers 1.0's overengineering with simpler, BEAM-first APIs, carried by the post's line "saying simpler beats clever".
The take rests on the critical thinking's "correctly identifies framework friction as the enemy" versus "rhetoric where proof is needed": the self-critique is credible and transferable, the runtime-superiority claim has no benchmarks, so the evidence kept is the no-benchmarks caveat and the 1.0-fought-users admission instead of a numbers scoreboard the source never gives.
