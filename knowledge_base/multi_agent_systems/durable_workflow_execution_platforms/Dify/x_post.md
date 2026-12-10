> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# langgenius/dify — X post
## Post
Interesting read on Dify from LangGenius, an OSS AI-app builder: agents are 10%, shipping is 90%.
Workflow+RAG+agents+APIs in one deploy.
Live-catalog CLI is the real win.
Boots in 1 command, prod is Flask + agent + sandbox + DBs.
Would you operate it?
https://github.com/langgenius/dify
## Long version
Interesting read on Dify from LangGenius, an OSS AI-app builder: agents are 10%, shipping is 90%.
Workflow+RAG+agents+APIs in one Compose deploy, from prototype to prod.
Live-catalog CLI/SDKs are the real win, plus net-new-only CI guards.
Boots in 1 command, prod is 4+ services.
That is Flask :5001 + agent :5050 + sandbox :5004 + Postgres/Redis/vector DB.
Sandbox is real (tmux+Landlock, Home snapshots) but restores are not transactional.
Trial it for RAG + tool use, not blind adopt. Would you operate all that?
https://github.com/langgenius/dify
## Reply
LangGenius team, Dify v1.17.1 on GitHub (2026).
## Media
none
## Why this angle
Core idea: Dify is a self-hostable console-first LLM-app platform where shipping (console, contracts, sandbox, deploy) is most of the work; the post carries it with "agents are 10%, shipping is 90%".
Chose the catalog-generated CLI plus 1-command-boot vs Flask+agent+sandbox+DBs prod evidence because critical_thinking.md marks BaaS contracts as the strongest-evidenced claim and model breadth as connectors-only.
Left out the workflow file counts, locale/i18n weight, and port-by-port inventory to keep it readable outside the field.
