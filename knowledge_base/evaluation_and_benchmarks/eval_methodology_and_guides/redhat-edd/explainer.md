> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Eval-driven development: Build and evaluate reliable AI agents | Red Hat DeveloperRed Hat — In Plain Language

## What is this about?

This article introduces eval-driven development: a way to build AI agents by testing them all the time.

The example is a simple work helper. An employee asks for a new laptop. The agent checks if they are allowed one, shows suitable models, and files a request ticket.

The key idea is simple. Normal software gives the same answer every time, so you can check for exact words. AI agents do not. They may say the same correct thing in many different ways.

So instead of exact checks, the team built a set of automatic reviews called evaluations. Each review asks: did the agent do the right thing in this chat?

The article describes an 8-step path the team followed, from trying a few chats by hand to running automatic checks every night.

## Why does it matter?

Without good testing, AI agents fail in quiet and costly ways.

They can approve someone who should not be approved. They can skip asking for permission. They can file a ticket without giving the ticket number. The words still look polite and smooth.

Manual testing alone is not enough. A small set of hand-tried chats can fool you. The team first thought a small model with one big instruction worked well. Automatic tests later showed they had just tuned it to their few examples.

Good evaluations let the team move faster, not slower. When every change is checked by many chats, they can fix things with confidence.

This matters for any work where mistakes cost time, money, or trust, such as IT requests, access approvals, or customer service.

## How does it work?

The process grows in layers. Each layer catches problems the earlier one misses.

**1. Try it by hand.**

The team first chatted with the agent through a simple command-line tool. This helped them build a first working version quickly.

**2. Save good chats as scripts.**

They stored typical user messages in JSON files. A script then replays those messages against the agent. This checks the predictable paths automatically.

**3. Judge chats with another AI.**

Because wording varies, exact matching fails. They used an open tool called DeepEval. A second AI model reads each chat and gives a score from 0 to 1, plus a short reason.

They started with ready-made checks, then wrote 15 custom checks for their own rules. Examples: did the agent check the 3-year refresh rule? Did it ask for confirmation before filing the ticket? Did it show full laptop options?

Each check has a clear rubric and a pass level. A level of 1.0 means perfect. A level of 0.7 allows some slack.

**4. Create many new chats automatically.**

Fixed scripts are not enough. They used a chat simulator to invent varied user stories. This creates the messy situations real users bring.

**5. Test the tests with known-bad chats.**

They kept 11 chats with known mistakes, such as wrong eligibility or missing ticket number. Every check must flag these. If it does not, the check itself is fixed.

The judge model must be strong enough. A smaller judge missed 4 to 5 known mistakes. A larger one caught them all.

**6. Run everything together, every night.**

One script runs saved chats plus new chats, scores them all, and prints a summary. It runs in GitHub CI on every change and nightly, often 20 chats per night and 100 or more for risky changes.

Big runs catch rare glitches. A run of 100 chats may pass, then a later run fails when the model is under different load.

**7. Watch the cost.**

Chats use tokens, and tokens cost money. A sample run used 1.6 million input tokens and 64,000 output tokens, about $0.64 at standard rates. The team runs its models on its own platform to keep bills predictable.

## Where can this be used?

The laptop example is just one case. The same pattern fits many office tasks.

It fits IT help desks that check rules, show options, and file tickets.

It fits access requests, software licenses, privacy reviews, and proposal drafting. Any task where an agent must follow steps, use company data, and ask before acting.

It also fits teams that deploy often. Nightly checks plus bigger checks for risky changes help stop regressions before users see them.

The team says you can launch their starter project in 60 to 90 minutes, then swap in your own helper, data sources, and checks.

## Conclusions & takeaways

Agents need testing more than normal software, not less, because they vary more.

Start testing early, even with simple hand chats and saved scripts. Add automatic AI judging as soon as you can.

Write checks for your most important business rules first, then grow the list over time.

Test your tests against known mistakes. Use a judge model at least as strong as your agent.

Run checks automatically on every change and every night. Track results over time so you can spot slow decay.

Expect imperfection. Agree early on what "good enough" means, then improve step by step.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Eval-driven development | Building an AI agent by writing automatic checks first and using them to guide every fix |
| Evaluation (eval) | An automatic test that checks if the agent behaved correctly in a chat |
| Non-determinism | The agent may give a different but still correct answer each time you ask |
| LLM-as-judge | Using a second AI model to read a chat and score whether the first agent did well |
| Metric | One specific check, such as "did it confirm before filing the ticket" |
| Threshold | The lowest passing score, where 1.0 means perfect and 0.7 allows some slack |
| Known-bad conversation | A saved chat with a deliberate mistake, used to prove the checks catch errors |
| RAG knowledge base | A document store the agent can search to give answers based on your own data |
| Simulator | A tool that invents varied fake users to test the agent in many ways |
| CI nightly run | Automatic tests that run every night or on every code change |
