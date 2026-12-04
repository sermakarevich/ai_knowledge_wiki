> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# FoundationAgents/AFlow — In Plain Language

## What is this about?

AFlow is a tool that designs better ways of using a language model, automatically.

Normally, a person decides the recipe: ask the model once, ask it to
check its own answer, vote among several answers, write code and run it,
and so on. AFlow hands that design job to the machine itself.

You tell it which kind of task you care about — school-style math,
tricky questions, or writing code — and it tries out many recipes,
keeps score, and gradually finds the ones that work best.

Think of it like a cooking contest for problem-solving recipes.
The ingredients are simple actions such as "generate an answer",
"review it", "fix it", or "run the code".
AFlow mixes those ingredients into full recipes, tastes each one on
real practice questions, and keeps improving the winners.

The starting recipes are deliberately simple. For question-answering
and math, the first attempt just asks the model once. For coding, it
asks the model to write code once. Everything smarter is discovered
through trial and error.

## Why does it matter?

Hand-designing prompts and step-by-step tricks is slow and fragile.

What works for math homework often fails for code writing, and what
works with one model may fail with another. People end up guessing,
copying tips from blog posts, and re-tuning by hand every time
something changes.

AFlow replaces guessing with searching.

Instead of a person insisting "this recipe should work", the system
measures hundreds of recipe variations on real examples and lets the
scores decide. That makes the result more honest: the winning recipe
is the one that actually solved the most practice problems, not the
one that sounded cleverest.

It also matters because it tracks cost. Every call to a model costs
tokens, money, and time. AFlow keeps count alongside the score, so you
can see whether a slightly better recipe is worth running three extra
model calls or executing code in a sandbox.

Finally, it makes results reusable. The winning recipe is saved as
plain code you can run again, compare against a simple baseline, and
share with others.

## How does it work?

The process runs in a loop with five main ideas.

First, you set things up. You list which models AFlow may call, using
a small settings file with names, addresses, and keys. You download
the practice questions and past results it needs.

Second, it tests each candidate recipe fairly. A testing harness feeds
practice questions to the recipe, collects answers, and gives scores.
Math answers are pulled out and compared flexibly, including close
numeric matches and symbolic matches. Written answers use exact match
or word-overlap scores. Code answers are cleaned up and actually run
against tests — only code that passes counts.

Third, it proposes new recipes. A search process picks a promising
past recipe as a parent, suggests one small change to it — for
example, adding a review step, a voting step, or a run-the-code step —
and writes the new recipe as code.

Fourth, it remembers what worked. It keeps a memory of successful and
failed changes, avoids repeating changes that already flopped, and
leans toward parents with the best average scores. It tests each new
recipe several times so a lucky run does not fool it.

Fifth, it knows when to stop. After a set number of rounds, or when
the top scores stop improving for several rounds in a row, it halts.
The best round is saved, and you can load that winner later to answer
new questions.

Two separate model roles make this practical. One model does the work
inside each recipe; another, often stronger, model suggests how to
improve the recipes. You start the whole thing with one command that
names the task, how many samples to try, how many rounds to allow,
and which models to use.

## Where can this be used?

Anywhere you currently chain model calls together by hand is a candidate.

For math and school-style problems, AFlow can discover whether plain
asking is enough or whether adding code execution and voting helps.
The code-writing helper writes a small program, runs it in a sandbox,
reads the error, and tries again — a pattern that suits calculation
and algebra questions.

For factual and reading-comprehension questions, it can test whether
asking several times and voting for the most consistent answer beats
asking once. That is useful for quizzes, short-answer tests, and
questions answered from a supplied passage.

For programming tasks, it can build recipes that write code, run
public tests, reflect on failures, and fix the code. That fits coding
exercises, function-writing benchmarks, and any workflow where tests
can judge correctness automatically.

For teams, it fits prompt engineering and evaluation work. Instead of
arguing about which chain of steps is best, the team defines the
scoring rule, lets the search run, and compares the winner against
the plain baseline with scores and costs side by side.

It fits less well where there is no automatic way to score answers.
If only a human can judge quality, the search loop has nothing solid
to optimize.

## Conclusions & takeaways

The big idea is simple: stop hand-crafting model workflows and start
searching for them the way you would search any other design space.

Small building blocks go a long way. One-step asking, voting among
answers, reviewing and revising, and writing plus running code can be
combined into surprisingly strong recipes.

Fair testing is what makes the search trustworthy. Flexible math
checking, word-overlap scoring, and actually running code keep the
contest honest, while repeated trials and stop-when-flat rules keep it
from chasing noise.

The practical lesson is to keep the loop: define the task, let the
machine explore recipes, save the winner as code, and re-run it when
models or tasks change. AFlow is that loop, packaged so you can start
it with a settings file, a dataset, and one command.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Workflow | The full recipe: the ordered steps the model follows to answer a question. |
| Node | A single call to the model, such as one request for an answer. |
| Operator | A ready-made step built from one or more calls, such as generate, review, revise, vote, or run code. |
| Optimizer | The part that invents new recipes by tweaking good old ones and testing the results. |
| Evaluator | The grader: it runs a recipe on practice questions and gives it a score. |
| Benchmark | A set of practice questions plus a scoring rule used to judge recipes. |
| Validation round | A repeat test on held-back questions to check a recipe was not just lucky. |
| Convergence | The point where extra rounds stop helping, so the search quits early. |
| Baseline | The simple recipe you compare against, to prove the fancy one is worth it. |
| Round | One cycle of proposing, testing, and saving recipes; winners build on earlier rounds. |
