[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Step 7—Configure agent visibility
**In one sentence:** Step 7 curates which agents appear in Snowflake Intelligence via UI or SQL plus USAGE grants, with a strict curated-list-vs-individual-access hierarchy, followed by PrivateLink setup, UI customization, and chat verification.
## Key points
- Add an agent in the UI via AI & ML > Agents > Snowflake Intelligence tab > Open settings > Review agent, then select the agent.
- Remove an agent in the UI via that agent's kebab / more actions menu and selecting "Remove agent."
- Configure the same curated list in SQL with `ALTER SNOWFLAKE INTELLIGENCE SNOWFLAKE_INTELLIGENCE_OBJECT_DEFAULT ADD AGENT my_db.my_schema.SalesAgent;` and remove with `DROP AGENT`.
- Grant `USAGE` on each agent object to any role that should query it, because all agents created in an account are visible to any user with access unless the list is curated.
- Apply the visibility hierarchy: if the Snowflake Intelligence object exists and the user has `USAGE` on it they see only agents in the curated list, while if no curated list exists they see all agents they have individual access to.
- For private-mode platforms set up PrivateLink — AWS PrivateLink endpoint on AWS or Azure Private Link on Azure, the same steps as for Snowpark Container Services or native apps — so Cortex AI inference APIs are reachable.
- Customize display name and description, appearance and branding, and sample questions from AI & ML > Agents > Snowflake Intelligence > Open settings, save, verify agents appear correctly, then test with New Chat under a permitted role and diagnose via default role/warehouse, tool configs, `SHOW AGENTS` / `DESCRIBE AGENT`, and account usage/logs for Cortex AI errors.
---
## Step 7 — Control which agents appear
**Covers:** Step 7—Configure agent visibility

To add an agent navigate to:

> AI & ML > Agents > Snowflake Intelligence tab > Open settings > Review agent.

Then select the agent.

To remove an agent:

> click on that kebab menu and select “Remove agent.”

Alternatively, configure it via SQL directly:

```sql
ALTER SNOWFLAKE INTELLIGENCE SNOWFLAKE_INTELLIGENCE_OBJECT_DEFAULT ADD AGENT my_db.my_schema.SalesAgent;
```

> To remove it, you can use DROP AGENT. Grant USAGE on each agent object to any role that should query it. Note that all agents you create in an account are visible to any user with access unless you curate the list. Creating a curated list (by populating the intelligence object) gives better control.

Visibility hierarchy:

| Condition | What the user sees |
|---|---|
| Snowflake Intelligence object exists and user has `USAGE` on it | Only agents in the curated list |
| No curated list exists | All agents they have individual access to |

Verbatim rule from source:

> Users see agents based on this hierarchy: if the Snowflake Intelligence object exists and they have USAGE on it, they see only agents in the curated list. If no curated list exists, they see all agents they have individual access to.

## Step 8 — Configure private connectivity (advanced)
**Covers:** Step 8—Configure private connectivity (advanced)

> If your Snowflake platform is set up in private mode, you might need a PrivateLink connection to allow AI services. On the AWS cloud platform, ensure an AWS PrivateLink endpoint exists for Snowflake. On the Microsoft Azure cloud service, ensure Azure Private Link is configured for your account. These steps are outside the Snowflake Intelligence feature itself; they're the same steps used for Snowflake's Snowpark Container Services or native apps.

References named in source:

- AWS PrivateLink and Snowflake
- Azure Private Link and Snowflake

> Once the PrivateLink feature is set up, the Snowflake Cortex AI inference APIs can be reached from your network.

## Step 9 — Customize the Snowflake Intelligence interface
**Covers:** Step 9—Customize the Snowflake Intelligence interface

From `AI & ML > Agents > Snowflake Intelligence > Open settings`, you can:

- Configure general settings like display name and description
- Customize appearance and branding
- Add sample questions to guide users
- Save your configuration and verify that agents appear correctly for end users.

## Step 10 — Final fix / test the agent
**Covers:** Step 10—Final fix

> With the above done, test an agent: switch to a role with access, open a "New Chat" in the Snowflake Snowsight interface, pick your agent and ask a question. Verify it returns sensible answers or charts.

If something is wrong, check:

- User has the correct role and Snowflake virtual warehouse (Snowflake Intelligence uses the user's default role and warehouse by default)
- Agent has the correct tool configurations (semantic view, search service)
- Permission errors in the agent's log (use SHOW AGENTS and DESCRIBE AGENT to inspect)
- Account usage or logs for any Cortex AI errors

> If you encounter any issues, Snowflake documentation and community forums are good resources. But in many cases, it's just a matter of adjusting permissions or tool settings.

**Covers:** Setup steps around agent visibility, private connectivity, UI customization and verification.
