> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Ask HN: How do you get comfortable with shipping code you haven't reviewed? | Hacker News — In Plain Language

## What is this about?

This is a discussion about a new way of building software with AI.

The original question is simple:

> What if one group of AI agents writes the code, another group of AI agents checks and tests it, and then it goes live without a person ever reading it — even in a language the person does not know? How could you feel safe doing that?

The question also doubts some big claims going around:

- That startup developers are shipping 10,000 to 30,000 lines of code per day.
- That one developer can build in under a month something that would normally take a whole team years.

Most people who answered said, in short: you should not feel safe doing that.

They said confidence does not come from believing the AI.

It comes from practice, testing, monitoring, and checking the code before it becomes the real product.

## Why does it matter?

It matters because shipping code you do not understand is risky.

If the code has a bug, you are still responsible for it.

Your users still feel the outage, lose data, or lose trust.

A few reasons this discussion struck a nerve:

- Speed is tempting. AI can produce a lot of code very fast, especially for demos.
- Speed hides risk. Fast code can also mean fast bugs, security holes, and hard-to-fix messes.
- Maintenance is the real cost. Writing the code is only the start. Someone has to fix it, update it, and live with it later.
- We have seen this before. People pointed out that outsourcing had the same problem: code from far-away teams either arrived buggy or needed a lot of managing and hand-holding.
- Even before AI, a lot of software shipped without much review. It is hard to tell if anyone was truly comfortable with that.
- The stakes depend on the product. For a low-risk side project, a bug is annoying. For payments, health, security, or important customer data, a bug can be serious.

So the core issue is trust: when can you trust work you did not check yourself?

## How does it work?

The discussion did not offer a magic trick for trusting fully automatic shipping.

Instead, it offered three practical paths.

### 1. Learn by doing small projects

One answer was blunt: you get confidence by doing the thing.

That means:

- Build a few small practice projects with AI, often called vibe-coding.
- Try different ways of giving instructions to the agents.
- Watch what goes right and what goes wrong.
- Learn how the AI behaves before you trust it with anything important.

One person shared an example: an AI-built piano web app, plus a write-up of the prompts and what came out at each step.

Another pointed to a short training course about using Claude Code, while noting there are still few settled best practices because the tools changed so fast in 2025.

The idea is simple: start small, learn firsthand, then decide what you trust.

### 2. Use tests and alarms as safety nets

Another answer said safety comes from guardrails around the code.

That means:

- Good test coverage: automatic checks that run every time the code changes.
- Monitoring in production: watch what real users experience.
- A/B tests: release a change to a small group first and compare results.
- Alarms: if something important changes or breaks, alert a human right away.

The large-scale example given was Facebook-style monitoring, where almost everything is measured and alarms catch serious changes.

The old phrase used was move fast and break things — but with a system that notices when something breaks.

Tests and alarms do not make the code perfect. They make problems visible faster.

### 3. Build a rough demo fast, then harden it before it counts

The most detailed answer came from a 4-person startup.

Their rule is:

- Keep the main code clean. Only clean code lives on master.
- Use AI to build a rough MVP quickly, away from master, for customer demos.
- If the customer likes it, slow down and harden it.
- Manually review it, clean it up, or even rewrite it.
- Check that data is shaped correctly.
- Test the hot paths — the parts that run often or matter most.
- Keep different business areas separated, so bad code in one place does not infect everything.
- Only when the code is acceptable, bring it into master.

Their summary was: we are not confident in the code we write quickly, but we take time to become confident before we merge to master.

Engineers also talk directly to customers, learn firsthand what is needed, then give the AI smaller, clearer tasks.

### A note on trust

One commenter framed it this way: AI is a tool, not a teammate.

You trust a human teammate after you agree on goals, requirements, and direction.

With AI, that shared understanding is missing, so that person did not see how to reach the same level of trust in a pipeline with no human check.

## Where can this be used?

These ideas fit different situations:

- Low-risk products and experiments: unreviewed shipping is more likely here, especially in rushed or very young startups, because the cost of failure is lower.
- Learning projects: small vibe-coded apps are a safe place to test instructions and see how agents behave.
- Customer demos: AI-built MVPs can show an idea quickly without committing to the rough code.
- Teams with strong testing: automated tests plus monitoring and alarms make faster shipping less dangerous.
- Teams with strict merge rules: a clean-master rule lets people experiment freely off to the side, then review carefully before merging.
- Work split by domain: when code is separated by business area, one messy part stays contained instead of breaking the whole system.
- Product-focused engineering: when engineers hear customer needs directly, they can break work into smaller AI tasks that are easier to check.

It fits least where correctness, security, privacy, or long-term maintenance matter most and no human has verified the work.

## Conclusions & takeaways

- The dominant answer is skepticism: do not ship code no human has verified and expect to feel comfortable.
- Big speed claims should be doubted, especially beyond low-risk products.
- Confidence comes from experience, not promises. Try small projects and study how instructions affect results.
- Safety nets help: tests, monitoring, small releases, and alarms that catch serious changes.
- A workable compromise is MVP-then-harden: generate fast off to the side, then review, refactor or rewrite, test important paths, and enforce separation before merging to master.
- Treat AI as a tool, not a peer. Trust with human teammates comes from shared goals and direction, which AI pipelines do not have.
- History is a warning: outsourced and unreviewed code often shipped buggy or needed heavy oversight.
- If you remember one line from the thread, make it this: move fast for demos if you must, but only merge to master what you have taken time to understand and check.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Agent pipeline | A setup where AI programs do steps in sequence, such as writing code and then checking it |
| Vibe-coding | Building software by describing what you want in everyday language and letting AI write the code |
| MVP | Minimum viable product: the smallest rough version that can be shown and tested |
| Master | The main, trusted copy of the code that users and teammates rely on |
| Rebase to master | Moving finished work into the main copy of the code in a clean, orderly way |
| Code review | A person reading code to find bugs and check quality before it ships |
| Test coverage | Automatic checks that run against the code to catch mistakes early |
| A/B test | Giving a change to one small group but not another, then comparing what happens |
| Monitoring and alarms | Watching live software and alerting humans when something important breaks |
| Hot path | The part of the code that runs most often or matters most, so it needs extra testing |
| Domain separation / DDD | Splitting code by business area so a mess in one area stays contained |
| Instruction / prompt | The written directions you give the AI to tell it what to build and how |
