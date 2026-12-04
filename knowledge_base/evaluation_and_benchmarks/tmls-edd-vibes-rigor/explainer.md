> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Eval-Driven Development for LLM Systems | TMLS.NYC — In Plain Language

## What is this about?

This is a simple idea: test your AI system the way normal software is tested.

Normal software has automatic tests. You change the code, the tests run, and if something broke, the tests stop you from shipping it.

AI systems that use large language models need the same thing. The name for it is eval-driven development, or EDD for short.

An "eval" is just a test for an AI. It is a question or task, plus a way to score the answer.

Instead of a person eyeballing a few answers and saying "looks good", you build a collection of test tasks, run every change against them, score the answers, and only ship if nothing important got worse.

## Why does it matter?

AI answers are tricky in three ways.

First, there is no single "right" answer. A summary can be written many correct ways, so you cannot just check for an exact match.

Second, the same question can give a different answer each time. One lucky run tells you almost nothing.

Third, quality is a grade, not yes-or-no. An answer can be mostly right, too wordy, or right but with one invented fact slipped in.

Because of this, many teams test by "vibes": they look at two or three outputs, feel good about them, and ship the change.

The problem: fixing one case often quietly breaks ten others that nobody re-checked. Users find the damage first.

Evals fix this. They turn a gut feeling into a repeatable measurement, so a prompt tweak, a model swap, or a code change is judged on data, not on three lucky examples.

## How does it work?

Think of it as a loop with five steps.

**1. Collect real test tasks.**

Start small: 20 to 50 real tasks, taken from actual user questions and past failures. Real failures beat made-up happy examples.

Every time a bug reaches users, add that case to the collection. That is the same rule good teams use: every escaped bug gets a test.

Keep a small separate set you never tune against. This "held-out" set catches self-cheating — tweaking the prompt until it memorizes your own tests.

**2. Score answers with three kinds of graders.**

Put cheap checks at the bottom, in large numbers. These are programs: is the JSON valid, is the required field present, does the code pass?

Put AI judges in the middle. Another AI model scores qualities a program cannot, like helpfulness, honesty to the source, or tone.

Put humans at the top, in small numbers. Humans handle the hard, high-risk cases, and they check that the AI judge is trustworthy.

Rule of thumb: push everything you can into cheap program checks, because they cost nothing and never drift.

**3. Check the AI judge before you trust it.**

A strong AI judge agrees with humans more than 80% of the time, about as often as humans agree with each other. That is good enough to use, but it has habits you must correct.

It tends to prefer the answer shown first, longer answers, its own style of writing, and confident-sounding text.

Fixes are practical: show each pair in both orders and count only steady winners, write clear scoring guides, avoid letting a model grade its own work on big decisions, and always compare the judge against a few hundred human-scored examples first. Simple rule: a judge you have not checked is a number you cannot trust.

**4. Treat every score as an estimate, not a fact.**

AI scores wobble. On 100 test cases, 82% versus 80% may be pure luck. To tell the difference, you need ranges and math, not single numbers.

So report each score with a confidence range, use paired tests that compare both systems on the same tasks, and only call something a real improvement when the test says it is real. Small test sets catch big breakages early. Proving a small gain needs hundreds or thousands of cases, because the range shrinks slowly as you add cases.

**5. Plug it into your release process.**

Cheap program checks run on every small code change. AI-graded checks run when you propose a bigger change or a release, often on a smaller sample for speed, with the full set on the main version.

The release rule is: block only on a real, statistically clear drop, not on one noisy run. Compare each candidate against the current live version on the same tasks.

Then watch live traffic too. Cheap checks guard every live answer, a sample of live answers gets AI-graded for slow drift, and bad live cases are added back to the test collection. The test set is a living memory of every failure.

## Where can this be used?

Anywhere an AI answer matters.

Customer chatbots and support helpers: did the answer stay correct, polite, and in the required format after the prompt change?

Search-plus-AI helpers: is the answer truly backed by the quoted source, or did it invent details? This catches hallucinations.

Coding helpers: does the produced code still run and pass its own tests?

AI agents that use tools: judge the final result to decide what ships, and save the step-by-step path only to debug what went wrong.

Safety and policy checks: probe with tricky edge cases, and keep live guardrails that flag or block bad output in real time. Cost and speed checks count too: a correct answer that is too slow or too costly is still a product failure.

## Conclusions & takeaways

Stop shipping on vibes. A few hand-checked outputs cannot protect you.

Start this week with 20 to 50 real failure cases and gate on them now. A small real set beats a perfect set you keep postponing.

Layer your checks: lots of cheap program checks, some checked AI judges, a few humans at the top. Check the judge, report ranges not single numbers, judge the final result, save the path for debugging, and let live failures flow back into your tests. You do not need to wait for perfect tools — this already pays off today.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Eval | A test for an AI: a task plus a way to score the answer |
| Eval set | Your collection of test tasks, built from real failures |
| Vibes testing | Judging by eyeballing a few outputs and feeling good |
| Code-based check | A program that checks a clear rule, like valid JSON |
| LLM judge | An AI model used to score another AI's answers |
| Human eval | A person scoring answers; slow and costly, but the gold standard |
| Held-out set | Test cases you never tune against, to catch self-cheating |
| Outcome vs trajectory | The final answer versus the steps the agent took to get there |
| Confidence interval | The range where the true score likely sits, not just one number |
| Paired test | Comparing two versions on the same tasks, so luck cancels out |
| CI gate | An automatic check that blocks shipping if quality clearly dropped |
| Regression | Something that used to work and broke after a change |
