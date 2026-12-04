> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Snowflake Summit 2026 Platform Keynote — In Plain Language

## What is this about?

This keynote is Snowflake's answer to one question: how do you turn an idea into working software fast?

The opening demo sets the idea. A coding assistant works live with a programmer to fix a data pipeline, showing the goal: from thought to production in minutes, not weeks.

The bigger claim is that this speed needs a new kind of company — the "agentic enterprise" — where AI assistants do much of the routine data and coding work.

To support that, Snowflake says AI and data must live on one shared platform, not in separate tools.

Two old product names get new names to mark this shift: Cortex Code becomes Snowflake Coco, and Snowflake Intelligence becomes Snowflake Co-work.

The rest of the talk walks through the full journey: bringing data in, processing it, using it in apps, keeping it safe, making it fast, sharing it openly, and giving every worker a personal assistant.

## Why does it matter?

In 2012, data work was broken in two ways, and the keynote says the same mistakes could happen again with AI.

First, data was split apart. Neat tables lived in one system, messy data lived in another, and each system could only grow so far before you needed yet another copy.

Second, scattered data made safety rules hard to enforce, and old systems needed experts to constantly tune dials and settings.

Snowflake's original fix was three simple ideas: handle all kinds of data together, separate storage from computing power so you can scale up without waste, and make the service run itself.

Now the warning is: if you build a separate AI system next to your data system, you will recreate the same split — new silos, broken safety rules, higher cost and complexity.

The promised benefit of keeping them together is a loop: good data makes AI smarter, and smarter AI makes the data platform faster, simpler, and more productive for everyone.

For business leaders, the pitch is less waiting on reports and engineers, and more direct answers and actions.

## How does it work?

Think of it as an assembly line with a helper robot at every station, plus guards at the doors.

It starts at the left with getting data in. OpenFlow connects to sources like Oracle, Shopify, and private systems. A new streaming service, Data Stream, pipes live events in under a second. Migration tools help move old database and Spark work over faster.

Next is shaping the data. Built-in AI functions can read messy text, audio, images, and video and turn them into neat answers. You can build your own AI functions, pick recent models, and use agentic search that extracts facts first and then runs an exact query instead of guessing.

Then comes building. You can run Python or Java files directly without extra wrapping, train and test machine-learning models inside the platform, edit pipelines visually, and build web apps with Streamlit or the new app runtime.

Coco is the builder's helper throughout. It works in a desktop app, in coding tools like VS Code and Excel, through scheduled tasks, and through shared skills and plugins.

Trust sits underneath it all. Horizon Catalog applies safety rules automatically — for example, find private personal data and protect it. Other controls limit where data can move, check for strange transfers, lock backups so even admins cannot delete them, and require a second person to approve sensitive actions.

Finally, Co-work is the helper for non-coders. It routes questions to the right specialist assistants, remembers your preferences, runs scheduled briefings, and shares live governed charts and answers instead of static screenshots.

A new Cortex Sense layer gives these assistants extra background from your data and past work, which in one test lifted accuracy from 24% to 83%.

## Where can this be used?

A data engineer can use Coco to find why a live pipeline broke — like a missing column — fix it with permission checks, and watch the dashboards turn green again.

An app builder can stream live events into shared tables, join them with customer data without copying, and ship a fan or sales app with one command.

A finance or operations team can ask plain questions like "how many contracts are dated in 2025" and get an exact count, not just a pile of similar documents.

A news, tax, or legal business like Thomson Reuters can give 1,500 staff one governed view across news, finance, HR, and customer data, with validated metrics and safety checks before anything goes public.

A retailer like Under Armour can clean up scattered product data, let staff ask conversational questions, and plug their own apps directly into trusted company data.

A sales team like Samsung's Galaxy launch team can watch hourly sales, reviews, and traffic, have an agent flag a regional dip in seconds, and route a fix to marketing or inventory the same day instead of weeks later.

A busy manager can start the day with a personal agent that reads email, chat, and sales data, sends a 6 a.m. brief, and answers follow-ups like "what is driving the Miami surge?"

Partners and other companies can collaborate without moving raw data — sharing views, models, and agents, resharing received data, or opening Iceberg data to outside tools.

## Conclusions & takeaways

The core message is simple: keep AI and data together on one governed foundation, or you will rebuild the old silos in a new form.

Ease of use is the main selling point. Assistants, visual builders, one-line deploys, and automatic tuning aim to let far more people build and decide without deep expertise.

Trust is the second pillar. Automatic classification, movement limits, locked backups, second-person approvals, and agent identities are meant to make speed safe enough for production.

Speed and savings are the third pillar. Claims include roughly 2x faster adaptive computing, much faster compiling, 8x faster transactional queries, 20x faster disaster recovery, and hundreds of workloads surviving a real cloud outage.

Openness is the fourth pillar. Support for Iceberg, open sharing, zero-copy links to Salesforce, Workday, SAP, and others, and the ability to query outside sources are meant to avoid lock-in.

The closing invitation is to "rethink what is possible" — move from asking "can we build this?" to "shall we build this?"

## Jargon decoder

| Term | Plain definition |
|------|------------------|
| Agentic enterprise | A company where AI assistants handle routine analysis, coding, and follow-up work under human direction |
| Coco (ex-Cortex Code) | Snowflake's coding helper that writes, fixes, and deploys data code and pipelines |
| Co-work (ex-Snowflake Intelligence) | Snowflake's assistant for business users to ask questions and get live answers and charts |
| Horizon Catalog | The built-in rulebook that classifies data, sets access rules, and tracks meaning |
| Cortex Sense | An automatic background-gatherer that gives assistants extra context to answer more accurately |
| Data Stream | A built-in pipe that streams live events into tables in under a second |
| Unistore / Snowflake Postgres | Built-in database options for everyday app transactions alongside big-data analysis |
| Iceberg | An open table format that lets different tools read and write the same data without copying |
| Zero-copy sharing | Letting others use your data or views without making a separate copy |
| Artifact | A live, shareable chart or answer that stays connected to trusted data |
