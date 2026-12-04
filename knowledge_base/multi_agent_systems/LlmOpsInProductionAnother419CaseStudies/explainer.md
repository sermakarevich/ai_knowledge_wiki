> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# LLMOps in Production: Another 419 Case Studies of What Actually Works - ZenML Blog — In Plain Language

## What is this about?

This is a plain-language guide to a very large collection of real-world stories.
A team at ZenML spent 17 months collecting examples of companies actually using language models in production. Not demos. Real systems serving real users.
The collection started with 300 examples and has now grown to 1,182. This update adds the newest 419 stories.
Each story is a short summary: what problem a company faced, what they built, and what happened.
A few examples from the digest and wiki notes:
- An energy supplier handling 70% of technician calls with an AI assistant.
- A pharma company automating 26 types of regulated documents, saving 20,000 hours a year.
- A bank modernizing old apps 2–3 times faster with agents.
- A football league serving over 1 billion fans with auto-written reports.
- A food-delivery company describing 100M+ products in plain words.
- Hospitals, governments, insurers, and shops cutting hours of work to minutes.
In short: this is a field guide to what actually ships, and what it takes.

## Why does it matter?

There is a big gap between "the model can do it" and "it works every day."
Many teams can build a cool demo in a weekend. Few can run it for millions of users without breaking, leaking data, making things up, or costing too much.
These 419 cases matter because they show the boring, practical patterns that close that gap.
Three lessons repeat across industries:
1. The model alone is not the product. The surrounding system is.
2. Regulated work needs people in the loop and a paper trail.
3. Winners measure everything: accuracy, time saved, cost, and speed.
If you are building with AI, this saves you from learning those lessons the hard way, one outage at a time.

## How does it work?

Most successful teams combine the same few building blocks. Think of them as recipes, not magic.
**1. Connect the model to your own facts.**
The most common recipe is retrieval: the system looks up your documents, tickets, product data, or rules first, then writes an answer based on what it found.
Examples: finance assistants searching company data, medical search, and legal assistants checking citations across millions of documents. This cuts made-up answers and keeps responses fresh.
**2. Split big jobs into small, supervised workers.**
Instead of one giant "do everything" agent, teams use a coordinator that hands tasks to specialist helpers.
Examples: iHeart Media cutting incident triage to 30–60 seconds, Prime Video checking artwork, banks checking transactions, and sales teams drafting emails with human approval.
Each helper has a narrow job, its own short memory, and clear tools. That makes failures easier to find and fix.
**3. Keep memory small and tidy.**
A surprising finding: smaller, carefully managed memory beats huge memory.
Teams filter tools so each agent only sees what it needs, fetch details on demand, and summarize old steps.
Databook calls the fix "tool masking." Others call it context engineering. The idea is the same: less clutter, fewer mistakes, lower bills.
**4. Test like engineers, not like fans.**
Teams moved from "it looks good to me" to structured testing: save real examples, have people label good answers, use a second model as an automatic checker, and re-test on every change.
Matillion, LinkedIn, Shopify, and many others use this loop to upgrade models safely and catch privacy leaks.
**5. Keep a human in charge where it counts.**
For health, money, law, immigration, and safety, teams add checkpoints: a person approves risky actions, access is limited, and every decision can be audited later.
Examples include AbbVie document workflows, Swedish government assistants, compliance screening with full audit trails, and expense agents that say "Needs Review" instead of guessing.

## Where can this be used?

Almost anywhere there is too much text, too many tickets, or too much busywork.
- **Customer support:** answer common questions, draft replies, route hard cases to people. Used by shops, banks, and cities.
- **Coding and IT:** review code, write docs, migrate old apps, fix incidents. Used by Atlassian, Commonwealth Bank, and many IT teams.
- **Sales and marketing:** write listings, translate videos, tag archives, personalize offers. Used by Bundesliga, DoorDash, Otomoto, and HoneyBook.
- **Finance and operations:** search reports, classify expenses, summarize trades, forecast deliveries. Used by Amazon Finance, Ramp, Jefferies, and Toyota.
- **Health, law, and government:** summarize notes, check codes, review contracts, answer citizen questions. Used by Amazon Health, Harvey, Navismart AI, and Swedish offices.
- **Building better AI itself:** search built for agents, test agents faster, run models cheaper. Used by Exa.ai, Vellum, Portia, and Zalando.
The pattern is consistent: start with one painful, repetitive workflow, prove time or cost savings, then expand.

## Conclusions & takeaways

- Production AI is mostly plumbing. Retrieval, routing, memory management, testing, and approvals matter more than picking the newest model.
- Match the tool to the task: simple lookup for facts, fixed steps for predictable work, flexible agents only for open-ended problems.
- Small and strict beats big and loose. Narrow helpers, filtered tools, and short memories are faster, cheaper, and more accurate.
- Measure in plain numbers. Teams report handling half their tickets, cutting work from days to minutes, doubling conversions, or saving tens of thousands of hours.
- Do not skip trust. Logging, human review, access limits, and isolated data handling are why regulated teams are allowed to ship.
- Copy the recipes, not the press releases. These 419 cases are most useful as a menu of architectures to borrow.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| LLMOps | The work of running language-model systems reliably: testing, watching, updating, and controlling cost. |
| RAG (retrieval-augmented generation) | Looking up your own documents first, then letting the model write an answer based on them. |
| Agent | A program that plans steps and uses tools, like search or databases, to finish a task. |
| Multi-agent system | A team of narrow agents split by job, managed by a coordinator. |
| Human-in-the-loop | A person checks or approves the AI's work before it counts, common in health, law, and money. |
| Evaluation / LLM-as-judge | Testing AI with saved examples, sometimes using a second model as an automatic grader. |
| Context engineering | Keeping the model's short-term memory tidy: only the facts and tools it needs right now. |
| Guardrails | Rules and filters that block unsafe, private, or off-topic actions. |
| Fine-tuning | Extra training on your examples so a smaller model gets good at one specific job. |
| Hallucination | When the model makes up a confident-sounding but wrong answer. |
| Knowledge graph | A map of how products, people, or facts connect, used to give better answers than plain text search. |
| MCP (Model Context Protocol) | A standard plug for connecting models to tools and data without custom code for each one. |
