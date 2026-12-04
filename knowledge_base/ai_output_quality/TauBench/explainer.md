> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# $τ$-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains — In Plain Language

## What is this about?

Imagine hiring an AI to work a customer-service desk. A customer writes in, the AI looks things up in a database, follows the company's rulebook, and changes orders or bookings on the customer's behalf. The question is simple: can you trust it to do that well, every time?

The τ-bench paper builds a test for exactly this. The name stands for "Tool-Agent-User" benchmark: the **tool** is the company's software, the **agent** is the AI being tested, and the **user** is a pretend customer, itself played by another AI.

- **Two practice shops.** One is a retail store (cancel, change, return or exchange orders). The other is an airline (book, change and cancel flights, give compensation).
- **A real conversation.** The AI customer has a hidden goal, such as "swap my keyboard for one with clicky keys". The agent must work it out by talking, using the tools, and obeying the policy document.
- **A strict grader.** When the chat ends, the test checks whether the database now looks exactly like the one correct outcome. No opinions are involved.
- **A new reliability score.** It is called pass^k and asks whether the agent succeeds on *all* of k tries at the same task.

The headline result: even the best model tested (gpt-4o) solved fewer than half the tasks, and it was far from consistent.

## Why does it matter?

Older tool-use tests were like one-shot quizzes. They gave the AI a complete instruction ("book flight X") and checked whether it called the right function. Real work is messier:

- Customers do not hand over all the facts at once. The agent has to ask, listen and confirm.
- Companies have many small rules, such as "only one exchange per order" or "basic economy cannot be changed". The agent must follow them even when the software would let it break them.
- A business needs the same good behavior on the thousandth customer as on the first.

That last point is why pass^k matters. A usual score asks "did it ever get it right?". Pass^k asks "did it get it right *every* time?". For a support desk, the second question is the one that counts.

The numbers show the gap. gpt-4o scored about 61% on the retail tasks and about 35% on airline tasks with a single try. Asked to succeed on the same retail task 8 times in a row, it dropped below 25%. A bot that works three times out of four would still make a mess of a busy week.

## How does it work?

**The setup.** Each task is a small game with hidden and visible parts:

- A **database** the agent can reach only through tool calls (for example "look up order" or "exchange items"). Neither the agent nor the customer can see it directly.
- A **policy document** in plain English, which the agent must follow.
- A **simulated customer** (gpt-4 playing a role), who sees only the chat. It says "###STOP###" when it is done.

**The grade.** After the chat, the final database is compared with the single correct end state. The agent's replies must also contain any facts the customer needed to hear. Both checks must pass, so each task scores 1 or 0. This is fast and objective, though it has a gap: a passing run might still have broken a rule (for example, acting without the customer's clear "yes").

**The reliability metric.** Run each task n times. Pass^k is the chance that all k runs succeed. This is the opposite of the common pass@k, which only needs one lucky success.

**How the shops were built.** Three stages:

1. People design the database layout, the tools and the policy.
2. Code, mostly written by gpt-4, fills the databases with fake users, products, flights and orders. (500 users in each shop.)
3. People write each customer scenario so it leads to exactly one correct outcome. They test it by running agents many times (40+ runs per retail task) and look hard at tasks that nobody ever passes.

The retail shop has 115 tasks and the airline has 50. The airline rules are more tangled (baggage by membership level, insurance, cabin changes).

**What the tests found.**

- Native "function calling" beat agents that write their tool use as text (ReAct, Act). Open-weight models trailed the best proprietary ones by a wide margin.
- Reading 36 failures of the best agent sorted them into three kinds:

| Failure type | Share | Example |
|---|---|---|
| Wrong argument or information | ~55% | Right tool, wrong order or item ID; miscomputed total |
| Wrong decision / rule broken | ~25% | Exchanges one item, forgetting that only one exchange per order is allowed |
| Only part of a compound request done | ~19% | Fixes the address on one order, not on all of them |

- Weaker models invent IDs far more often: 0.46 made-up IDs per task for gpt-4o, versus 2.08 and 6.34 for gpt-3.5 variants.
- Removing the policy text barely hurt retail but badly hurt gpt-4o on airline (33.2 → 10.8). The airline rules matter more.
- Cost is real: about $0.61 per retail task (agent plus simulated customer), around $200 for one pass over all tasks.

The appendix includes full example conversations. They show, for instance, an agent that offers a replacement, hits an odd "non-delivered order" error, and hands over to a human.

## Where can this be used?

- **Choosing a model for a support bot.** Run your own policy and database through the same kind of test. Look at pass^k, not only the average.
- **Regression testing.** After changing a prompt, a tool or a model, rerun the tasks and see whether reliability moved.
- **Finding weak spots.** The failure categories tell you where to put effort: argument checking, rule enforcement, or tracking multi-part requests.
- **Building agent safeguards.** Since the API does not enforce many rules (airline modify and cancel rules, for example), the results argue for adding code checks or confirmation steps around the model.
- **Other domains.** The recipe (hidden database, tools, policy, simulated person, end-state check) carries over to banking, insurance, IT help desks and similar work.
- **Research.** The authors point to fine-tuning, extra code scaffolding, better long-term memory and better focus on conflicting facts as ways to improve agents.

## Conclusions & takeaways

1. Tool-using agents that handle people and policies are **not yet reliable**. The best model passed under half the tasks.
2. **Consistency is the real weakness.** Success falls steeply when you demand it repeatedly, so one good demo proves little.
3. Most mistakes are **small and concrete**: a wrong ID, a missed rule, a forgotten second request. They are not deep misunderstandings.
4. **Simple tricks are not enough.** Plain function calling and ReAct performed poorly, and adding a "think" step did not help. The authors say sturdier agent designs are needed.
5. **Database-state grading** is a cheap, objective way to test an agent, but it can miss rule violations on the way to the right answer.
6. Honest limits: the simulated customer can make typos or lack domain knowledge. The prompt was tuned with a gpt-4-turbo agent, which adds a small bias. And only two domains were tested.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Agent | An AI that takes actions (calls tools) to finish a job, not just chats |
| Tool / API call | A button the AI can press in company software, such as "cancel order" |
| User simulator | Another AI that pretends to be the customer, with a hidden goal |
| Policy document | The company rulebook the agent must obey, written in everyday language |
| POMDP | A game where you cannot see everything; here the agent cannot see the database or the customer's hidden goal |
| Ground-truth state | The one correct final state of the database for a task |
| pass^1 | Chance of passing a task on a single try (the usual accuracy) |
| pass^k | Chance of passing the same task on *all* k tries; measures reliability |
| pass@k | Chance of passing at least once in k tries; rewards luck, unlike pass^k |
| Function calling | A model's built-in way of producing structured tool requests |
| ReAct | Prompt style where the model writes its reasoning, then an action, in plain text |
| Hallucinated ID | A made-up order, product or user number that does not exist |
