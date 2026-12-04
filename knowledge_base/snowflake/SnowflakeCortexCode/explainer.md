> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Snowflake Unveils Cortex Code, An AI Coding Agent That Drastically Increases Productivity by Understanding Your Enterprise Data Context — In Plain Language

## What is this about?

On February 3, 2026, in London, Snowflake announced Cortex Code.

It is an AI coding helper that lives inside Snowflake and understands your company's data.

Instead of just writing generic code, it helps you build real data projects using plain English.

You describe what you want, and it helps design, write, improve, and run the result.

The announcement also included three supporting updates around the same idea.

First, a new link with v0 by Vercel for building data apps from a description.

Second, a new Brave Search connection for bringing fresh web information into Snowflake.

Third, shared Workspaces, Notebooks, and a safer login method are now fully available.

Together, they are meant to take ideas from experiment to production faster.

The customers named in the announcement are Braze, Decile, dentsu, FYUL, LendingTree, Shelter Mutual Insurance, TextNow, United Rentals, and WHOOP.

## Why does it matter?

Many AI coding tools are good at writing code snippets.

They often do not understand your tables, rules, security needs, or business processes.

That gap keeps many AI projects stuck as demos instead of becoming daily tools.

Snowflake says Cortex Code closes that gap by working with your actual data context.

It knows about your Snowflake data, computing setup, governance rules, and operations.

That means less switching between tools and less guessing about business meaning.

It is also built to stay secure and controlled from the start.

For regulated teams, such as insurance or finance, that control is essential.

For busy data teams, it can mean faster delivery without breaking existing workflows.

In short: less friction, more trust, faster time from idea to working product.

## How does it work?

You talk to Cortex Code in natural language.

You can ask it to build a data pipeline, analyze data, set up machine learning, or create an AI agent.

It then works through the steps: plan, build, tune, and help operate the result.

It is designed to handle the full lifecycle, not just the first draft of code.

There are two main ways to use it.

One is the Cortex Code CLI, which is now generally available.

You run it in your terminal or inside editors such as VS Code or Cursor.

The other is Cortex Code in Snowsight, Snowflake's web interface, coming to general availability soon.

Part of the value comes from the companion features.

The v0 by Vercel link, coming soon, turns a written description into a working data app.

That app can then run securely inside Snowflake through Snowpark Container Services.

The Brave Search API, now in public preview, adds real-time web knowledge.

That helps agents answer questions about current events, check trends, and pull in documentation.

Because it stays inside Snowflake, the external information is combined with internal data in one place.

Snowflake says this improves accuracy and reduces made-up answers.

Underneath it all, shared Workspaces and Notebooks give teams one shared place to build.

Safer OIDC-based login adds enterprise-grade sign-in without extra hassle.

## Where can this be used?

Data engineering teams can use it to build and maintain pipelines faster.

Analytics teams can explore data and improve dashboards with less manual work.

One example cited is United Rentals improving natural-language query responses for business intelligence.

Machine learning and AI teams can build, test, and tune agents on Snowflake.

One example cited is WHOOP optimizing Cortex Agents and testing them against different evaluation sets.

Marketing and product teams can turn changing requirements into working data solutions.

Dentsu points to scaling marketing solutions while keeping consistency and governance.

Regulated industries can build faster while keeping oversight.

Shelter Mutual Insurance highlights reduced friction plus the controls a regulated business needs.

Business users and analysts can describe an app and get a usable starting point.

The v0 by Vercel integration is aimed exactly at that developer-to-analyst range.

Any team that needs current outside context can use the Brave Search link.

That covers market research, current-events questions, and up-to-date documentation lookup.

## Conclusions & takeaways

Cortex Code is Snowflake's bet that the next useful coding assistant must understand data, not just code.

The core idea is simple: build where your data already lives, with rules already enforced.

That should make AI work more reliable and easier to run at large-company scale.

The surrounding updates fill in the missing pieces: apps, web knowledge, and teamwork.

Customers quoted so far focus on speed, fit with existing workflows, and confidence in governance.

Keep in mind that some parts are not fully released yet.

Snowsight access and the v0 integration are described as coming soon, and Brave Search is in preview.

As with any product announcement, the benefit claims are forward-looking and may change as products ship.

Still, the direction is clear: plain-language building, grounded in enterprise data, with security built in.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| AI coding agent | An AI helper that does multi-step coding work for you, not just suggesting one line at a time |
| Enterprise data context | Information about your tables, rules, and business setup that the AI uses to give relevant answers |
| Data pipeline | A repeatable set of steps that moves and cleans data from sources to where it is used |
| Cortex Code CLI | A text-command version of Cortex Code you run in a terminal or code editor |
| Snowsight | Snowflake's web screen for exploring data and running analyses |
| Snowpark Container Services | A secure place inside Snowflake where apps can run close to the data |
| v0 by Vercel | A tool that turns a written description into a working app interface |
| Agentic web search | Letting an AI agent look up fresh web pages itself while doing a task |
| Shared Workspaces | A common project folder where teammates build data work together |
| OIDC-based authentication | A modern, secure way to prove who you are when signing in, reused across tools |
| Governance | The rules and checks that keep data use safe, correct, and compliant |
| Hallucination | When an AI gives a confident but false answer; extra context helps reduce it |
