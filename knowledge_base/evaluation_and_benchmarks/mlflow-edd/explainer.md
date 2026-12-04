> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# LLM and Agent Evaluation | MLflow AI Platform — In Plain Language

## What is this about?

This page explains how MLflow helps teams build and look after
chatbots, assistants, and AI agents — step by step, from first test
to everyday use.

The main idea is simple: do not guess whether your AI works well.
Test it on purpose, write down the results, and keep improving it.

MLflow is a free, open-source platform for this kind of work.
It gives you one place to store test cases, collect human opinions,
run automatic checks, and watch your app once it is live.

In short, it turns casual, one-off testing ("let me try a question
and see") into a repeatable process the whole team can trust.

## Why does it matter?

AI answers are hard to check. The same question can get different
answers, and "good" often depends on context and the user's needs.

Without a system, teams run into familiar problems:

- Everyone tests in their own way, so nobody knows what "good" means.
- Checking answers by hand takes a lot of time and expert knowledge.
- A small change to a prompt or model can quietly break things.
- Once the app is live, problems and slowdowns go unnoticed.

Evaluation-Driven Development fixes this. You decide what good looks
like first, then measure every change against that standard.

That means fewer surprises, faster fixes, and an app that stays
useful as it grows.

## How does it work?

Think of it as a loop with five parts: prepare tests, listen to
people, automate checks, run full evaluations, and watch production.

**1. Build a shared test collection.**

You keep a central list of test cases: a question plus the answer
you expect. For example: question "2+2", expected answer "4".

MLflow calls this an Evaluation Dataset. It is like a test database —
one shared source of truth, so the whole team tests the same way.

**2. Collect human feedback.**

Real users and subject experts give opinions on actual answers.
Their notes are saved together with the full record of what the
AI did, plus who said it, when, and what changed.

This captures what numbers alone miss: was the answer actually
helpful and correct for a real person?

**3. Let an AI help with grading.**

Reading every answer by hand does not scale. So MLflow can use
one language model to grade another — a so-called LLM judge.

It comes with ready-made judges and lets you build your own.
For example, a judge can check "is the answer in English?" or
"does the answer match the expected facts?"

**4. Run a full evaluation.**

Each full test has three ingredients:

- a Dataset: the inputs and expected answers,
- a Scorer: the rule or judge that decides what counts as good,
- a Predict Function: your app, run once per test input to produce answers.

MLflow runs all three together, saves every result, and shows it
in a shared web page (the MLflow UI, under "Runs"). The team can
compare versions and agree on what improved.

You can even try it without setup, through a public demo or a
single demo command.

**5. Watch the live app.**

After release, MLflow Tracing follows each request step by step.
It records how long each step took (latency), how much text the
model read and wrote (token usage), and quality scores.

That makes it easy to spot slow steps, costly steps, and drops
in answer quality — and decide what to fix next.

## Where can this be used?

Anywhere a team ships a language-model feature and needs to keep
its quality up. Common examples:

- Customer-support chatbots: check that answers stay correct and polite.
- Company search assistants: check that answers match trusted documents.
- Task agents that use tools: check each step, not just the final answer.
- Prompt and model updates: compare "before" and "after" on the same tests.
- Live products: track speed, cost, and quality, and catch regressions early.
- Team projects: give developers, experts, and managers one shared scoreboard.

If you only need a quick one-off check, this is more than you need.
If you need lasting quality, this is the workflow it was built for.

## Conclusions & takeaways

- Decide what "good" means first, then measure everything against it.
- Keep one shared test collection, so everyone tests the same way.
- Save human feedback with full context: who, when, and what was judged.
- Automate routine grading with AI judges, and save experts for hard calls.
- Run full evaluations with Dataset, Scorer, and Predict Function.
- Review results together in one shared place.
- Keep watching in production: speed, cost, and quality.
- Small, steady improvements beat occasional big rewrites.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Evaluation-Driven Development | Build by testing first: set quality goals, then improve step by step |
| Evaluation Dataset | Your shared test list: inputs plus the answers you expect |
| Ground truth | The "correct" answer you compare the AI's answer against |
| Human feedback / annotation | Notes from real users or experts about whether an answer was good |
| Trace | A step-by-step record of what the AI did for one request |
| LLM-as-a-Judge / scorer | An AI checker that grades other AI answers by your rules |
| Predict Function | Your app wrapped as a function: takes a test question, returns an answer |
| Systematic evaluation | Running all tests with all checkers, and saving results in one place |
| Production monitoring | Watching the live app for speed, cost, and quality problems |
| Latency / token usage | How slow each step was, and how much text the model used (which drives cost) |
