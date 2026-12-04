> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Snowflake Summit 2026 Builder Keynote — In Plain Language

## What is this about?

This keynote is a pep talk and live demo for builders.

The big idea is called the Agentic Enterprise.
It means everyday workers get AI helpers that can act on trusted
business data, not just chat about it.

The speakers say builders make that happen.
Builders are developers, analysts, and newly empowered non-coders
who turn ideas into working apps and agents.

They frame three shifts for builders:

1. Build across data, wherever it lives, without moving it.
2. Build with AI as a force multiplier, from idea to production fast.
3. Build for impact, so the whole company benefits.

To prove it, they invent a fictional donut shop, Data Donuts.
It has good donuts but rising customer churn.
In one prompt, an AI team builds a working churn-rescue app.

They also bring guests from ICE, Medtronic, and Vercel
to show the same pattern at real enterprise scale.

## Why does it matter?

Because fragmentation is slowing everyone down.

Most companies say they are data-driven.
In practice, answering a simple question means opening five tabs,
pinging three people, and reconciling different numbers.
Often the investigation just stops because checking is too hard.

The keynote argues AI has removed the old limit.
The barrier between idea and working software is now imagination.
What remains is the plumbing: connecting tools, data, and workflows.

That matters for three reasons:

- Speed: prototypes that took months can now start in minutes or days.
- Trust: speed means nothing if the data is wrong or unsafe.
- Reach: more people can build, not just central engineering.

ICE shows the trust side: 350+ accounts, 12 petabytes managed,
20 petabytes scanned a month, 200M+ queries, across 3 clouds and 21 regions.
Medtronic shows the scale debt side: 150+ countries,
legacy Oracle and Hadoop systems, and 50,000 to 60,000 reports to modernize.
Vercel shows the abundance side: 100+ internal apps and agents built by its own teams.

## How does it work?

Think of it as a team of AI workers building on a governed foundation.

Step 1: Leave the data where it is.

Data Donuts has 30+ tables in three places: Snowflake tables, Google Cloud, and Databricks.
The rule is: never copy it all back together.
Instead they use the Iceberg format plus catalog-linked databases.
Snowflake reads the outside tables live, as if they were one dataset.

Step 2: Describe what you want in one prompt.

An analyst pastes a single request into Coco, Snowflake's AI builder.
Coco makes a plan first, then spins up specialist agents with clear dependencies.
Some explore in parallel, then builders implement in parts.

Step 3: Enrich and learn automatically.

The agents add an AI sentiment score to support tickets with Cortex AI.
They train several prediction models in parallel with AutoML and keep the best one.
They set up Streams and Tasks so every new ticket is scored right away.
If risk passes a threshold, the retention team gets a Slack alert immediately.

Step 4: Check the work with separate agents.

A 12-check harness plus an independent tester and reviewer look for mistakes.
In the demo they catch four real issues: two workers sharing one data stream,
an expensive full refresh caused by an AI call in the wrong place,
a wrong model-building choice, and using the wrong API for the agent.
The fix is to split the work and keep testers independent.

Step 5: Keep governance attached.

ICE explains the guardrails: role-based access, lineage, and audit travel with the data.
Coco Desktop plugs into the same rules, so there are no shadow copies
and no emailed files. Business users ask in plain language in Slack or search,
and get answers grounded in data they are allowed to see.

Step 6: Deploy where the data already lives.

Vercel's V0 plus Snowflake App Runtime offers one-click deploy.
The app runs inside the customer's Snowflake account and security perimeter.
It inherits identity, access rules, and governance automatically.

## Where can this be used?

- Saving at-risk customers: score new support tickets live, explain why in plain words, suggest next actions, and ping owners in Slack.
- Sales prep: pull account health, revenue, usage, and owned products into one place before a big meeting.
- Conversational business intelligence: let staff talk directly to data on desktop or mobile instead of waiting for dashboards.
- Modernizing old reports: move logic out of scattered BI tools into one semantic layer on Snowflake, then rebuild faster.
- Internal tools: prototype a dashboard, workflow, or agent in V0, connect governed data, and deploy in minutes.
- Quality control for testing: detect flawed benchmark setups in real time, so teams can intervene instead of learning weeks later.
- Regulated operations: apply a simple responsible-AI checklist — accurate, secure, fair, explainable, governed — before expanding access.

The pattern is the same: start small with one workflow, prove trust, then expand to more teams.

## Conclusions & takeaways

The message is simple: you no longer have to choose between speed and trust.

Build across systems without moving data.
Let AI teams do the heavy lifting from plan to deploy.
Verify with independent checks, not wishful thinking.
Run on governed data so answers are safe to act on.

Domain expertise still matters. The tools lower the building barrier,
they do not replace knowing the business problem.
Ambition plus a good idea plus the right guardrails is now enough to start.

The closing line says it bluntly: let's build.

## Jargon decoder

| Term | What it means in plain language |
|------|---------------------------------|
| Agentic Enterprise | A company where AI helpers can take governed actions on business data, not just answer questions |
| Coco | Snowflake's AI builder that plans work and coordinates agent teams from a prompt |
| Iceberg format | A shared way to store tables so different systems can read the same data without copying it |
| Catalog-link | A live connection that lets Snowflake see outside tables as if they were local |
| Cortex AI | Built-in Snowflake helpers for tasks like sentiment scoring and search |
| AutoML | Automatic training of several prediction models at once, then keeping the best |
| Streams + Tasks | Snowflake's way to notice new data and run follow-up work right away |
| Semantic layer / semantic view | One shared definition of business terms, so everyone means the same thing by revenue or churn |
| Snowflake App Runtime | A managed way to package and run apps and agents where the data already sits |
| RBAC / lineage / audit | Who is allowed to see what, where data came from, and a record of what happened |
