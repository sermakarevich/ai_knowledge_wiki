> [[index|Wiki]] | [[summary|Summary]]
# Jido 2.0 is now available · Agent Jido — Digest
## 1. [[wiki/01-from-1-0-to-2-0|From 1.0 to 2.0]]
**In one sentence:** After 18 months of work, Jido 2.0 shipped on Hex as a simpler, BEAM-first rewrite that answers the consistent feedback that Jido 1.0 was overengineered and created too much friction for basic agent tasks.
## Key points
- After 18 months of building, rewriting, and rethinking, Jido 2.0 shipped and is available on Hex now.
- Jido started as a bot platform called BotHive in 2024, then changed direction with the AI wave on a bet that the BEAM is the best runtime for agent systems.
- The author judged TypeScript agent frameworks as single-threaded event loops juggling concurrent agents "with promises and prayer," and Python agents as unable to stay up after a long time.
- After 18 months working with agents on the BEAM, the author states that the BEAM bet "certainly looks to be paying off."
- Jido 1.0 was released last March but was admittedly overengineered, with the author still learning OTP in depth and adding abstractions that did not make sense in practice.
- That overengineering created too much friction to do basic things that other agent frameworks made easy out of the box.
- The feedback was "clear and consistent": "People wanted to build agents, not fight the framework."
- Jido 2.0 addresses that feedback with "Simpler APIs. Less ceremony. BEAM-first from the ground up."
## The argument in five moves
1. Jido began as BotHive in 2024 and pivoted with the AI wave on the bet that the BEAM is the best runtime for agent systems.
2. TypeScript and Python agent stacks were judged inadequate for long-lived concurrent agents, while the BEAM was built for exactly this work.
3. Jido 1.0 shipped but was overengineered by an author still learning OTP, adding impractical abstractions.
4. That overengineering created friction on basic tasks, drawing clear and consistent feedback that people wanted to build agents, not fight the framework.
5. Jido 2.0 answers that feedback after 18 months of rethinking, shipping on Hex as a simpler, BEAM-first rewrite.
