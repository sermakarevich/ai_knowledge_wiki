> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Your AI Product Needs Evals – Hamel’s Blog — In Plain Language

## What is this about?

Hamel Husain, who led the team behind CodeSearchNet (a precursor to GitHub CoPilot), argues one simple thing: most AI products that fail do so for the same reason. Their makers never built a solid way to measure whether the product works.

The article explains how to build that measuring system. It uses a real case study: Lucy, an AI assistant inside Rechat, a software product for real estate agents.

In short:

- An "eval" is a test that tells you if your AI is doing a good job.
- Trying the product by hand and going with your gut ("a vibe check") is useful, but it is not enough.
- A good eval system lets you improve the product quickly and safely.

## Why does it matter?

Building with AI is like software engineering: success depends on how fast you can improve. The author names three activities:

1. **Evaluating** quality (tests).
2. **Debugging** problems (looking at logs and data).
3. **Changing** the system (better prompts, fine-tuning, new code).

Most people only do the third. They keep tweaking prompts, and their product stays at demo level.

Lucy shows the trap. Early prompt tweaks helped a lot, then progress stalled:

- Fixing one problem caused another to appear (whack-a-mole).
- The team could only judge quality by feel.
- The prompts grew long and messy as people tried to cover every edge case.

Evals fix this. Like tests in normal software, they cost effort up front and pay back for a long time.

## How does it work?

The article describes three levels of evaluation. The higher the level, the higher the cost, so you run it less often.

| Level | What it is | How often |
|---|---|---|
| 1 | Unit tests (simple automatic checks) | Every code change |
| 2 | Model and human review of real conversations | On a regular schedule |
| 3 | A/B testing with real users | Only after big product changes |

### Level 1: cheap automatic checks

- Split the AI's job into features and scenarios. Example: a "Listing Finder" feature. If one home matches, the result should have exactly 1 item. If many match, more than 1. If none match, 0.
- Add general checks too. Example: a pattern check that no internal ID (UUID) leaks into the answer shown to users.
- Create test inputs with another AI. Rechat asked a model to "write 50 different instructions". You don't need to wait for real user data.
- A good sign: your AI struggles to pass the tests.
- You do not need a 100% pass rate. How many failures you accept is a product decision.
- Run the tests automatically on each change (CI) and track results over time. Rechat uses a Metabase dashboard.

### Level 2: look at real conversations

- Log "traces". A trace is a record of one conversation or request flow.
- Remove all friction from reading them. A small custom viewer (built in under a day with tools like Gradio, Streamlit or Shiny) puts everything on one screen.
- Label each example simply as good or bad. Scores are harder to manage.
- At the start, read as much data as you can. Read all test cases plus user traces.
- Next, let a strong AI act as judge. Make sure its verdicts match a human's. Collect the human's critiques and refine the judge's prompt until they agree.
- Agreement alone can mislead when one outcome is rare. Check precision and recall separately.

### Level 3: A/B testing

Show two versions to real users and see which drives better behavior. This is for more mature products, and it can wait.

### Bonus: the same system does more

- **Fine-tuning data:** the author says 99% of the work in fine-tuning is assembling good data. Your tests and judge already filter and curate it.
- **Debugging:** searchable traces, failing tests and log search help you find the root cause fast.

## Where can this be used?

- Any product built on a language model: assistants, chatbots, search, writing or coding helpers.
- Teams stuck in the "fix one thing, break another" loop.
- Teams that currently rely on gut feeling to decide if a new prompt is better.
- Products that need to catch specific errors, such as leaked IDs, wrong formats or wrong result counts.
- Teams preparing training data for fine-tuning.

The author's example is real estate, but the method does not depend on it. You write scenarios, checks and labels for your own product.

## Conclusions & takeaways

- Fast iteration is the goal. Evals are what make it possible.
- Remove all friction from looking at data.
- Keep it simple. Use the tools you already have before buying fancy ones.
- "You are doing it wrong if you aren't looking at lots of data."
- Don't rely on generic evaluation frameworks. Build a system for your own problem.
- Write many tests and update them often.
- Use AI to help build the evals: test cases, synthetic data, critiques and labels.
- Reuse the same infrastructure for debugging and fine-tuning. Together they form a flywheel for improving the product.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Eval | A test or process that measures how well an AI product does its job |
| Vibe check | Trying the AI by hand and judging by feel |
| Unit test (assertion) | A small automatic check, such as "the result has exactly 1 item" |
| Trace | A saved record of a conversation or request, from user message to AI reply |
| LLM judge | A strong AI model that reviews another AI's answers and labels them good or bad |
| Prompt engineering | Improving the instructions given to the AI to get better answers |
| Fine-tuning | Training a model further on your own examples to fix style, syntax or rule problems |
| Synthetic data | Examples made up by an AI instead of collected from real users |
| CI | Automation that runs your tests every time the code changes |
| A/B testing | Comparing two versions of a product on real users |
| Precision and recall | Two scores for a judge: how often its "bad" calls are right, and how many real problems it finds |
