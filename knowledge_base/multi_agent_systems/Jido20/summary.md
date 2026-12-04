# Jido 2.0 is now available · Agent Jido

**Article:** [Jido 2.0 is now available · Agent Jido](https://jido.run/blog/jido-2-0-is-here) — Agent Jido

## Human Readable TL;DR

Jido is a toolkit for building software helpers that can handle tasks on their own. The first version was too complicated and made simple jobs hard to get done. After a year and a half of rebuilding, the team released a second version that is simpler and easier to use. It is now available for download, and the team says it lets people focus on building helpers instead of fighting with the tools.

## TL;DR

After 18 months of building, rewriting, and rethinking, Jido 2.0 has shipped and is available on Hex as a simpler, BEAM-first rewrite of the earlier release. The post traces the project from its start as a bot platform called BotHive in 2024 through the decision to bet on Elixir and the BEAM for agent systems, and it gives a frank assessment that Jido 1.0, released last March, was overengineered with impractical abstractions. In response to clear and consistent user feedback, 2.0 focuses on simpler APIs, less ceremony, and a BEAM-first foundation from the ground up.

---

## Problem & Motivation

The central problem described is that Jido 1.0 created too much friction for basic work that other agent frameworks made easy out of the box, leaving users fighting the framework instead of building agents. This friction is attributed to building while still learning OTP in depth and adding abstractions that did not make sense in practice. The motivation for 2.0 was therefore to take that clear and consistent feedback seriously and rebuild around simplicity, so that common agent tasks are straightforward and the underlying runtime strengths are directly usable.

The broader motivation is a runtime bet made when the AI wave arrived after Jido started as BotHive in 2024. The author judged TypeScript frameworks as single-threaded event loops struggling with concurrent agents and Python agents as unable to stay up over long periods, while the BEAM was built for exactly this kind of concurrent, long-lived work. After 18 months working with agents on the BEAM, the post states that this bet looks to be paying off, which justifies continuing BEAM-first development but with far less ceremony than in 1.0.

## Main Original Ideas

1. **BEAM-first agent platform** — the post commits to the BEAM as the best runtime for agent systems because it was designed for concurrent, long-running workloads. After 18 months of building agents on the BEAM, the author reports that this choice is proving out and makes it the foundation for Jido 2.0 from the ground up.

2. **Simplicity over abstraction** — the response to 1.0 being admittedly overengineered is to prefer simpler APIs and less ceremony in 2.0. The goal is to remove impractical abstractions learned while studying OTP and to make basic things as easy as they are in competing frameworks.

3. **Feedback-driven rewrite** — the rewrite is explicitly framed as acting on clear and consistent feedback that people wanted to build agents, not fight the framework. The 18 months of building, rewriting, and rethinking are presented as the work of listening to that feedback and addressing it in the shipped 2.0 release now available on Hex.

## Key Findings

The post finds that Jido 1.0, despite shipping last March, missed on developer experience because overengineering introduced friction on everyday tasks. It also finds that the underlying runtime direction was sound, with 18 months of experience supporting the claim that the BEAM handles concurrent agent workloads well where single-threaded and long-running alternatives struggled. The resulting conclusion is that keeping the BEAM bet while radically simplifying the framework resolves the tension, yielding simpler APIs and a BEAM-first design that directly answers what users asked for.

## Suggestions & Future Directions

The stated direction is to use Jido 2.0 for building agents without framework friction, starting from the simpler, BEAM-first base now available on Hex. The section closes with an introduction to what was shipped, indicating that the details of the release follow from these principles of simpler APIs and less ceremony. Within the scope covered here, no additional roadmap items or versioned plans are introduced beyond continuing this simplified, BEAM-first approach.

## Authors & Institutions

The excerpt as captured does not name an individual author, speaking in the first person as the creator of Jido. The institutional context given is Jido / Agent Jido, which started as a bot platform called BotHive in 2024 and is now shipping Jido 2.0 via Hex.
