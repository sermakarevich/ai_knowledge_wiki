> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Evaluation best practices | OpenAI API — In Plain Language

## What is this about?

This guide explains how to test AI apps built with language models.

Normal software gives the same answer every time. AI models do not.
Ask the same question twice and you can get two different answers.
This guide calls the fix "evals" — structured tests for AI.

It covers three things:

- What an eval is: a repeatable test that checks if your AI does its job.
- How to build one: pick a goal, gather examples, pick a way to score, run it, repeat it.
- Where to put evals: wherever your app can behave in an unpredictable way.

It walks through simple setups and more complex ones: a single question-and-answer step, a chain of steps, a single helper-agent that can use tools, and a team of agents that hand work to each other.

## Why does it matter?

Without evals you are guessing. "It looks fine to me" is not a test.

Evals matter because they:

- Catch mistakes before users do. You can test changes safely instead of shipping and hoping.
- Make progress visible. A score shows if a new prompt or model is really better.
- Show where the problem is. Did the model misunderstand the instruction, give a wrong answer, pick the wrong tool, or pass a wrong ID?
- Help you decide when to keep things simple. A team of agents sounds nice, but evals may show one agent is enough.
- Feed improvement. Good eval data can later be used to fine-tune and make the app better.

Scores are often numbers between 0 and 1, but numbers alone are not enough. You still need human judgment to check you are asking the right questions and scoring what users actually care about.

## How does it work?

Think of it as a loop with five steps:

1. Define the goal. Write down what "good" means in plain words.
2. Collect examples. Gather typical cases, tricky edge cases, and hostile cases.
3. Define how to score. Decide how you will check success.
4. Run and compare. Try versions side by side and see which scores higher.
5. Keep evaluating. Run tests on every change, watch for new failures, and grow your test set over time.

Two worked examples show what a clear goal looks like:

- Summarize transcripts: on 1,000 saved transcripts, reach at least 0.40 on ROUGE-L and at least 80% on coherence scored by G-Eval.
- Answer questions over docs: reach at least 0.85 on context recall, over 0.7 on context precision, and over 70% positive ratings from users.

A retail helper shows how to place evals. A shop bot sorts messages into labels like `order_status`, `return_policy`, `technical_issue`, `cancel_order`, or `other`.

- For a single step, check two things: did it follow instructions, and is the answer correct?
- For a chain of steps — sort the request, pull out the order ID, look up the order, write the final reply — check each step on its own. Did it extract the ID? Does the final reply include status, arrival date, and tracking number?
- For a single agent with tools — order lookup, password reset, product FAQ — check two extra things: did it pick the right tool, and did it pass the right details? Example: for "What is my order status?" it should pick order lookup and pass the correct order ID.
- For a team of agents — triage, orders, accounts, sales — also check handoffs. Did triage send an order question to the orders agent? If the topic changes to a product, does control return to triage and then move to sales?

There are three kinds of scorers you can mix:

- Metric scorers: automatic numbers like exact match, string match, ROUGE/BLEU, or checking a tool call. Fast and good for catching regressions, but they can miss nuance.
- Human scorers: people read outputs, rank them, or grade 1–5 in a blind test. Highest quality but slow and costly, and experts can disagree.
- Model judges: a strong model grades outputs, by comparing two answers, grading one answer alone, or grading against a reference answer. Cheap and scalable, but watch for bias toward the first answer or the longer answer.

Good habits from the guide: start testing early, make tests match real use, save logs so you can mine them for new test cases, automate scoring where you can, and keep calibrating automatic scores against human judgment.

Avoid: vague academic-only scores, test data that does not look like real traffic, waiting until launch to test, and never checking automatic scores against humans.

Edge cases deserve their own tests: other languages, JSON or XML input, images, typos, very short prompts like "returns", very long chats, several questions at once, confusing tool results, failed handoffs, formatting demands like "answer as JSON", and jailbreak attempts.

## Where can this be used?

Anywhere an AI answer can vary:

- Customer support: sorting requests, finding order IDs, looking up orders, resetting passwords, answering product questions.
- Summarization: turning long transcripts or tickets into short, faithful summaries.
- Q&A over your own docs: answering with correct context and useful replies.
- Tool-using helpers: picking the right helper function and filling in IDs and arguments correctly.
- Agent teams: routing work between specialist agents without loops or lost context.
- Safety and quality checks: testing prompt conflicts, formatting rules, and blocked behaviors.
- Continuous improvement: running the same suite on every prompt, model, or code change, then reusing mature eval data for fine-tuning.

The guide notes the old Evals dashboard is going away — read-only on October 31, 2026 and shut down on November 30, 2026 — so teams should use the current evaluating-performance flow and API instead.

## Conclusions & takeaways

- Test the AI like you would test anything risky: with repeatable checks, not vibes.
- Put a check wherever unpredictability enters: inputs, outputs, tool picks, passed details, and handoffs.
- Favor clear, task-specific tests over generic scores. Ask the model to choose, classify, or pass/fail where you can, since models judge better than they generate.
- Mix fast automatic checks with slower human checks, and keep them in agreement.
- Test happy paths plus edge cases, then re-run on every change.
- Let scores guide design: do not add a second agent or a new tool until evals show you need it.
- When evals are stable and trusted, use them to get better — fix prompts, switch models, or fine-tune.

## Jargon decoder

| Term | What it means in plain words |
| ---- | --------------------------- |
| Eval | A repeatable test that checks if your AI does its job well. |
| Nondeterminism | The AI can give different answers to the same input. That is why you must test many times. |
| Dataset | The collection of example inputs and correct answers you test against. |
| Metric | The rule or number you use to score an answer, like 0.85 recall. |
| Instruction following | Did the model do what your system prompt told it to do? |
| Functional correctness | Is the answer accurate, relevant, and complete enough? |
| Tool selection | Did the agent pick the right helper tool for the job? |
| Data precision | Did the agent pass the correct details to the tool, like the right order ID? |
| Handoff accuracy | Did the right specialist agent receive the chat at the right time? |
| LLM-as-a-judge | Using one AI model to grade another model's answer. |
| Continuous evaluation | Re-running your tests on every change and adding new failure cases over time. |
