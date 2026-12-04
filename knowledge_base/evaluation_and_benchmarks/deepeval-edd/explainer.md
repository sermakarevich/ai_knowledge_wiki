> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Eval Driven Development: What it is, how to do it right, and real examples to learn from | DeepEval - The LLM Evaluation Framework — In Plain Language

## What is this about?

This is a guide to building apps powered by large language models (LLMs) in a disciplined way.

The core idea is simple: decide what "good" looks like first, then build toward it.

Most teams do it the other way around. They connect an AI agent, try a few prompts, and only later ask whether the answers are any good. That is the bottom-up way: build first, check quality later.

Eval Driven Development (EDD) flips the order. It is the top-down way: you write down the standards that separate an okay AI app from a great one, and those standards become your evals (automatic quality checks).

The loop has three steps:

1. Collect around 100 example inputs, called goldens. Where possible, include the answer you expect.
2. Pick 3 to 5 measures, called metrics, that track how well the app really performs.
3. Keep improving the app until every metric passes on your examples.

Think of it like grading homework. The goldens are the exam questions. The metrics are the grading rules. You keep teaching the student until it passes the exam.

## Why does it matter?

Because AI apps fail in fuzzy ways, and eyeballing a few answers is not enough.

A chatbot can sound confident while giving the wrong answer, leaking private data, or ignoring its tools. Without evals, you only find out after users complain.

EDD matters for three practical reasons:

- It makes quality visible. Instead of "it feels okay," you get scores you can track over time.
- It makes changes safe. When you change a prompt, swap the model, or rewire the agent, you re-run the same exam and see if anything got worse.
- It protects what is special about your product. Nobody can hand you the perfect metric list, because "good" depends on your users. Figuring that out is part of your advantage over competitors.

There is also a warning built into the idea. EDD sounds like test-driven development from normal software, but it is not the same. Normal tests are free, instant, and give a clear yes or no. AI evals cost money (each check calls an AI model), take time (the app must answer, then a judge model must grade it), and are often a matter of judgment. So you cannot just write thousands of tests. You must pick a small set that really matters.

## How does it work?

Work in the three-step loop: examples first, grading rules second, improve third.

Step 1: build a small, high-quality set of examples.

- Start with about 100 goldens. Grow to at most 500 if you need to.
- Each golden is a typical user input, ideally paired with the expected output.
- Do not auto-generate thousands of cases. A huge pile of low-quality machine-made cases becomes noise, not signal.
- The proof that small beats big: a well-known study (called LIMA) showed that just 1,000 carefully picked examples could align a large model as well as far bigger datasets. The same holds for evals.

Step 2: choose a few metrics that match real user success.

- Aim for 3 to 5 metrics that line up with what humans would say is good.
- One practical way to find them: have your team grade about 100 real outputs by hand, then see which mix of automatic metrics agrees most with those human grades.
- Cover two kinds of worries: safety (blocks prompt injection, toxic text, leaked private data, jailbreaks) and usefulness (did it finish the task, call the right tool, state true facts).
- One metric works almost everywhere: did the task actually get completed. The rest must come from your own knowledge of your users.

Step 3: test at two levels, then iterate.

- Unit checks look at one part at a time. Example: test only the search step, or only whether the right tool was picked.
- End-to-end checks run the whole app on every golden, the way a user would use it. Run these whenever you change anything important.
- The two levels can be used together. Parts get unit checks; the full app gets the full exam.
- Keep looping: change the app, run the exam, fix what fails, repeat until all metrics pass.

For a concrete feel, the guide shows the same pattern in code: load the goldens into a dataset, connect the app so its behavior is recorded, run each golden through it, and grade the result. One command runs the whole exam file.

## Where can this be used?

Anywhere an LLM app must be trusted to behave well. Two worked examples show the pattern.

Example A: AI agents that answer questions or do tasks.

- Same three steps: load goldens, connect the agent, grade end to end.
- A typical golden is a simple question such as "What is pi rounded to 2 decimal places?" with the expected answer "3.14".
- The usual grading rule is task completion: did the agent actually answer correctly and completely.
- Only the connecting step changes per tool. Each framework needs one small hook, such as a callback handler, a one-line settings object, or swapping to a recording client. Everything else stays the same.

Example B: search-plus-answer systems (RAG pipelines that read documents, then answer).

- Same three steps again, but the grading is about grounding: is the answer relevant to the question, and does it stay faithful to the text chunks it pulled up.
- The key trick is to save the retrieved chunks at grading time, because the faithfulness check compares the answer against exactly those chunks.
- A typical golden here is a support question such as "How do I reset my password?"
- The exam file has three visible parts: load the goldens, wrap the search-then-answer function so it records input, output, and retrieved chunks, then grade each run for relevancy and faithfulness.

The same shape fits other cases too: support bots, research helpers, coding assistants, or any agent with tools and sub-steps. Define the exam, grade what matters, re-run on every change.

## Conclusions & takeaways

- Define "good" before you build. EDD is top-down: standards first, code second.
- Keep the exam small and strong: about 100 hand-picked goldens, at most 500. Quality beats quantity.
- Pick few metrics, but the right ones: 3 to 5 that match human judgment about your product.
- Do not treat evals like normal software tests. They cost money, take time, and involve judgment calls.
- Check both safety (no attacks, toxicity, or leaks) and usefulness (task done, tools right, facts true).
- Test parts separately and the whole app end to end. Re-run the full exam on every meaningful change.
- Your metric list is part of your edge. Borrow the common defaults, but the details must come from watching your own users.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Eval | An automatic quality check on what the AI produced. |
| Golden | One example exam question, ideally with the expected answer attached. |
| Metric | One grading rule, such as "did it finish the task" or "is the answer true to the source." |
| LLM-as-a-judge | Using one AI model to grade the output of another AI app. |
| Task completion | The check for whether the app actually did what the user asked. |
| Faithfulness | The check for whether the answer sticks to the retrieved text instead of inventing facts. |
| Answer relevancy | The check for whether the answer actually addresses the question asked. |
| Retrieval context | The text chunks the system pulled up and handed to the AI before it answered. |
| Regression test | The full end-to-end exam, re-run after each change to catch anything that got worse. |
| Unit test | A check on one single part, such as the search step or the tool choice. |
| Prompt injection / jailbreak | A sneaky input that tries to trick the AI into breaking its rules. |
| G-Eval | A way to write your own custom grading rule in words and let a judge model apply it. |
