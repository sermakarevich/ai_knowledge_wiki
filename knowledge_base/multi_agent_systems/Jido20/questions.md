---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Jido 2.0 is now available · Agent Jido

### Q1. What is Jido's origin story from BotHive to 2.0, and where is 2.0 available?

> [!tip]- Answer
> Jido started as a bot platform called BotHive in 2024, then pivoted with the AI wave on the bet that the BEAM is the best runtime for agent systems. After 18 months of building, rewriting, and rethinking, Jido 2.0 shipped and is available on Hex now. See [[wiki/01-from-1-0-to-2-0|From 1.0 to 2.0]].

### Q2. What BEAM bet did the author make, and what is the claimed payoff after 18 months?

> [!tip]- Answer
> The author bet that the BEAM is the best runtime for agent systems because it was built for exactly the concurrent, long-lived work agents require. After 18 months working with agents on the BEAM, the author states that bet certainly looks to be paying off. This frames 2.0 as validation of the runtime choice rather than a new experiment. See [[wiki/01-from-1-0-to-2-0|From 1.0 to 2.0]].

### Q3. How did the author judge TypeScript agent frameworks?

> [!tip]- Answer
> The author judged TypeScript agent frameworks as feeling like toys for agent work. He described them as single-threaded event loops trying to juggle concurrent agents with promises and prayer. That critique motivates choosing the BEAM for concurrency instead of the event-loop model. See [[wiki/01-from-1-0-to-2-0|From 1.0 to 2.0]].

### Q4. How did the author judge Python agent stacks?

> [!tip]- Answer
> The author judged Python agents as doing a little better than TypeScript but still inadequate for long-lived operation. His claim is that after a long time they could not stay up. That reliability gap is presented as another reason the BEAM was built for exactly this kind of work. See [[wiki/01-from-1-0-to-2-0|From 1.0 to 2.0]].

### Q5. Why does the author say Jido 1.0 was overengineered?

> [!tip]- Answer
> Jido 1.0 was released last March while the author was still learning OTP in depth, and that showed in the design. He added abstractions that did not make sense in practice. Those impractical abstractions created friction on basic tasks. See [[wiki/01-from-1-0-to-2-0|From 1.0 to 2.0]].

### Q6. What friction did Jido 1.0 create, and what feedback and 2.0 response followed?

> [!tip]- Answer
> The overengineering created too much friction to do basic things that other agent frameworks made easy out of the box. The feedback was clear and consistent: people wanted to build agents, not fight the framework. Jido 2.0 answers that with simpler APIs, less ceremony, and a BEAM-first design from the ground up. See [[wiki/01-from-1-0-to-2-0|From 1.0 to 2.0]].

### Q7. Evaluation: A team building long-lived concurrent agents must choose between Jido 2.0 on the BEAM and familiar TypeScript/Python stacks — what should you recommend?

> [!tip]- Answer
> Recommend piloting Jido 2.0 if the workload centers on many concurrent, long-lived agents where BEAM supervision and simpler APIs reduce framework friction. Recommend staying on TypeScript or Python only if the team lacks BEAM/Elixir capacity and their agents are short-lived or low-concurrency enough to avoid the stated uptime and juggling limits. Decide by prototyping basic agent tasks in both and comparing friction, stability over time, and operational cost. See [[wiki/01-from-1-0-to-2-0|From 1.0 to 2.0]].
