> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Snowflake Cortex Analyst: Behind the Scenes — In Plain Language

## What is this about?

This is the story of how Snowflake built an AI assistant that answers business questions with data.

Imagine you ask in plain English: "What were our sales by region last quarter?"

Cortex Analyst turns that question into correct SQL, runs it, and gives you a trustworthy answer.

It does not rely on one big AI model alone.

It uses a team of smaller AI helpers, each with a specific job, plus guardrails to catch mistakes.

The goal is over 90% correct SQL on real business questions.

That is much higher than just asking GPT-4o once to write SQL.

## Why does it matter?

Letting anyone ask data questions in plain language could save huge amounts of time.

But only if the answers are right.

A wrong sales number or wrong profit trend can lead to bad decisions.

That is why trust is the central problem here.

Raw databases are messy and confusing.

Their column names match data pipelines, not how people talk.

One table can have five versions of "sales" and only one is correct for you.

A smart newcomer analyst would make the same mistakes as an AI without context.

Cortex Analyst matters because it tackles accuracy head-on instead of hoping the model gets lucky.

## How does it work?

Think of it as an assembly line of AI specialists mimicking a careful human analyst.

Step 1: Check if the question makes sense.

A classifier agent sorts incoming questions.

Is it vague? Is it not about data? Can it be answered with SQL at all?

If you ask "What was the best product last year?" and "best" could mean three different metrics, it stops.

Instead of guessing, it suggests similar questions it can answer confidently.

Step 2: Figure out what kind of question it is.

A feature extractor looks for patterns.

Is this about change over time? A ranking? A month-over-month comparison?

This label helps later steps give sharper instructions.

Step 3: Add helpful context.

A context agent pulls in two things:

- Verified example queries written or approved by your own data team.
- Real values from your database, so "USA" correctly maps to "United States of America."

This fixes one of the most common failures: the AI inventing values that do not exist.

Step 4: Write SQL with several different writers.

Instead of one model, several SQL agents try, each powered by a different model like Llama or Mistral.

Some models are better at dates, others at complex math.

Each gets a short, focused prompt tailored to the question type, so it does not forget instructions.

For complex databases, it first writes against a simplified view, then converts that to real SQL.

This hides messy details from the AI.

Step 5: Check and fix the draft.

An error-correction agent runs the draft through Snowflake's real SQL checker.

If there is a syntax error, a wrong column, or a made-up function, it loops back and asks the AI to fix it.

Step 6: Pick the final answer.

A synthesizer agent looks at all the candidates plus the examples and real values, then produces one final query.

Under all of this sits a semantic model.

That is just a friendly translation layer created by your data team: clear names, synonyms, descriptions, approved metrics, and usage notes.

It tells the AI which "sales" to use and what words mean in your company.

## Where can this be used?

Anywhere non-technical people need reliable numbers without waiting for an analyst.

- Sales leaders asking for revenue by region, product, or quarter.
- Finance teams tracking profit growth, costs, and period-over-period change.
- Marketing teams comparing campaign performance.
- Operations teams checking inventory, delivery times, or usage trends.
- Data teams who want to offer self-service without giving up control.

The pattern also applies beyond Snowflake: any text-to-SQL product where correctness matters more than clever chat.

The key requirement is that someone curates the semantic layer and verified examples first.

## Conclusions & takeaways

Accuracy, not chat fluency, is what makes business AI useful.

One model asked once is not enough — Snowflake reports nearly 2x better accuracy with its full agent team than with single-shot GPT-4o.

Giving the AI company-specific context beats giving it a bigger model.

Verified queries and real database values keep human experts in the loop.

Breaking the job into small checked steps reduces hallucinations and forgotten instructions.

The tradeoff is more setup work: you must define clear metrics, names, and examples.

But that setup is what gets you from demo to 90%+ accuracy people can actually use.

## Jargon decoder

| Term | What it means in plain language |
|------|---------------------------------|
| Agentic AI system | A team of AI helpers that split up a job instead of one AI doing everything |
| LLM | A language model trained on huge text, good at writing and explaining, but prone to guessing |
| Semantic model | A friendly dictionary that maps business words to database tables and columns |
| Text-to-SQL | Turning a plain-English question into database query language |
| Guardrails | Automatic checks that block or fix bad answers before you see them |
| Verified query | An example question-and-SQL pair approved by a human expert to guide the AI |
| Literal retrieval | Looking up the exact spelling of values in your data, like USA vs United States of America |
| Logical schema | A simplified view of messy tables to make it easier for the AI to write correct SQL |
| Synthesizer agent | The final editor that merges several drafts into one best answer |
| Hallucination | When the AI confidently invents a column, value, or function that does not exist |
