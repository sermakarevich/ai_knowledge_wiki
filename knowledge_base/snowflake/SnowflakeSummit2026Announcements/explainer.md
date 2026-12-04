> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Snowflake Summit 2026: All the Announcements and What They Mean — In Plain Language

Snowflake Summit 2026 took place June 1–4 at Moscone Center in San Francisco.
More than 20,000 people attended, with 500+ talks and 39 hands-on labs.
The theme was The Agentic Enterprise.
The headline idea: AI helpers need more than fast computers to be useful at work.
They need trusted data, shared business meanings, and a verified identity.
Snowflake announced 26+ new features across six areas to deliver exactly that.

## What is this about?

This is Snowflake's yearly product event, co-led by CEO Sridhar Ramaswamy.
Anthropic President Daniela Amodei joined as co-keynote speaker.
Together they framed work's next step: teams of AI helpers doing real tasks.
Not chat toys, but helpers that can look up data, write code, and build reports.
For that to work, the helpers must understand your business and follow your rules.
That is why almost every announcement was about context and trust, not speed.
The two main helper tools are Snowflake CoWork and Snowflake CoCo.
CoWork is the renamed Snowflake Intelligence, for everyday office workers.
CoCo is the renamed Cortex Code, for builders and software teams.
Around them Snowflake added shared meanings, stronger security, and faster pipes.
It also deepened ties with Anthropic, AWS, Collibra, dbt Labs, and Fivetran.
Think of it as: new helpers on top, new rulebooks in the middle, new plumbing below.

## Why does it matter?

Generic AI is often wrong on business questions.
Snowflake shared a clear example: generic models got 24% right on structured questions.
With full business context, that rose to 86%.
That gap is why context is now the deciding layer.
Without shared definitions, two helpers answer the same question two ways.
Without lineage and docs, no one knows which answer to trust.
Without per-helper rules, you cannot safely let helpers touch sensitive data.
Old login systems were built for people, not for independent software workers.
Summit 2026 says: give every helper its own ID, its own permissions, and a full log.
That makes production use possible in banks, hospitals, shops, and factories.
It also matters because your data lives in many places, not just Snowflake.
Horizon Context launched with only 5 outside connectors in first preview.
Most large companies use dozens of tools, so coverage still matters a lot.
Finally, it matters because partners now agree on one open language for meanings.
That open standard had 54 vendors sign on, which reduces lock-in.

## How does it work?

It works in three layers: helpers, meanings, and guardrails.

First, the helpers.
CoWork gives office workers Artifacts, Deep Research, User Memory, and User Skills.
Artifacts are live, shareable reports powered by governed Snowflake data.
Memory learns your role over time and tailors suggestions.
Skills are reusable how-to packs you can find in the Skill Catalog.
You reach CoWork in Slack, on iPhone, in Excel, or via links to Drive and Salesforce.
CoCo gives builders autonomous task running, Automations, and Cloud Agents.
You reach CoCo on desktop, mobile, Slackbot, VS Code, Vercel, Retool, and Superblocks.

Second, the meanings.
Horizon Context collects, enriches, and activates knowledge inside Horizon Catalog.
Collect pulls details from 5 first sources: PostgreSQL, SQL Server, Tableau, Power BI, dbt.
Enrich adds column-level lineage, AI-written descriptions, and popularity signals.
Activate lets you search by meaning plus keywords and finds the right semantic view.
Semantic Studio lets teams set shared business rules without writing SQL.
Semantic View Autopilot drafts and improves those shared views over time.
Cortex Sense runs at answer time inside CoWork and CoCo.
It gathers the right tables, definitions, and work notes before answering.
The Open Semantic Interchange is the shared dictionary so tools can trade meanings.

Third, the guardrails.
AI Agent Identity is live now and gives each helper a checkable ID.
Each helper gets its own permissions, not borrowed from the person who started it.
Sensitive fields are hidden or masked based on helper type.
Every action is written to a full audit trail you can review later.
AI Security Posture Management watches for leaks, ransomware, and trick prompts.
It adds leak rules, multi-person approval for risky moves, and Cortex Guard.
Datastream, Openflow, Iceberg v3, and Zero-Copy keep data fresh and in place.
Cortex Training lets you tune open models like Qwen and Mistral without moving data.

## Where can this be used?

Use CoWork where office workers ask repeat data questions.
Example: sales checks live pipeline in Slack instead of asking an analyst.
Example: finance refreshes a shared Artifact in Excel with governed numbers.
Example: a manager uses Deep Research plus Memory on mobile between meetings.
Use CoCo where builders ship data apps and pipelines faster.
Example: a team auto-builds a dashboard, then wires it into Vercel or Retool.
Example: an analyst turns a Marketplace dataset into a ready helper with auto-gen agents.
Use shared meanings where terms cause fights, like revenue, active user, or churn.
Define it once in Semantic Studio, reuse it everywhere through OSI.
Use Cortex Sense where correct answers need business background, not just raw tables.
Use Agent Identity anywhere a helper touches private or regulated data.
Example: one helper sees masked salaries, another sees full data for payroll.
Example: auditors replay the trail to see who saw what and when.
Use new plumbing where data is scattered or streaming in.
Example: read SAP, Salesforce, Workday, AVEVA, or IBM data without copying it.
Example: replace Kafka with Datastream and keep governance and lineage by default.
Example: move old pipelines to Openflow with AI help, hosted by you or Snowflake.
Thomson Reuters showed the payoff: up to 3.4x faster workloads in a governed setup.

## Conclusions & takeaways

Snowflake's bet is simple: governed context plus verified identity beats raw compute.
CoWork and CoCo are now the main faces of that bet.
Meanings are the moat: who defines terms best wins reliable AI.
Security is now per-helper, not per-person, with masking and audit by default.
Coverage is still catching up: 5 preview connectors cannot cover a mixed estate yet.
Openness helps: the 54-vendor meaning standard keeps options open.
Partnerships fill gaps: Anthropic for models, AWS $6B for capacity and 10 new regions.
Natoma for safe tool links, Collibra for two-way governance, dbt plus Fivetran as one firm.
Atlan sits on top as the context plane, with 100+ live connectors and GA tooling.
The practical move: pilot CoWork and Agent Identity, fix one business meaning first.
Then expand connectors, views, and helpers once trust is proven.

## Jargon decoder

| Term | What it means in plain words |
|---|---|
| Agentic Enterprise | A company where AI helpers do real tasks under rules, not just answer chat |
| CoWork | Snowflake's helper for office workers, lives in Slack, iPhone, and Excel |
| CoCo | Snowflake's helper for builders, writes code and ships data apps |
| Horizon Context | Snowflake's catalog add-on that collects and organizes data meanings |
| Semantic view | One shared, agreed definition of a business idea like net revenue |
| Cortex Sense | The helper that gathers the right data and definitions right before answering |
| AI Agent Identity | A personal ID card, permission set, and activity log for each AI helper |
| Open Semantic Interchange (OSI) | A shared language so 54 tools can trade business definitions |
| Apache Iceberg | An open format for big tables that many tools can read and write |
| Zero-Copy Integration | Use outside data like SAP or Salesforce without copying it over |
