# Open questions — snowflake-interview

Focus: Snowflake Inc main products, competitive advantages, and AI platform (Cortex AI, Snowpark, governed production AI agents for large enterprises) for a job interview.

Each question below is unanswered by the digests read. Each notes why it matters for the focus and which existing sub-topic it belongs to. A re-run may add one sub-topic per question.

## Questions

1. What is the complete, current list of Snowflake main products and how are Coco (formerly Cortex Code) and Co-work (formerly Snowflake Intelligence) positioned relative to Cortex AI, Snowpark, and Horizon?
   - Sub-topic: 01-strategy-and-roadmap
   - Why it matters: For a job interview you must name main products crisply and explain the Summit 2026 renames without confusing GA, preview, and soon-GA surfaces.

2. How does Snowflake's competitive advantage vs. Databricks, BigQuery, and hyperscaler-native AI stacks hold up on governed production AI agents — specifically shared business meaning, verified agent identity, and staying inside RBAC/audit?
   - Sub-topic: 01-strategy-and-roadmap
   - Why it matters: Competitive advantages are the core interview thesis; digests cite vendor claims and a context-vendor contrast that need independent grounding before you repeat them.

3. What is the actual scope and timeline gap between Horizon Context Wave 1 private preview (5 connectors: PostgreSQL, SQL Server, Tableau, Power BI, dbt) and GA-scale alternatives?
   - Sub-topic: 01-strategy-and-roadmap
   - Why it matters: Overclaiming preview context coverage as production-ready is a high-risk interview error for large-enterprise readiness.

4. Which structured-question accuracy figure should be cited in interview — ~83% vs 86% vs 24% baseline — and under what evaluation conditions?
   - Sub-topic: 01-strategy-and-roadmap
   - Why it matters: Digests disagree (83% vs 86% with full context vs 24% generic) with unreplicated methodology; you need a defensible number and its caveats.

5. How do Adaptive Compute (~2x vs Gen 1), interactive compiler, Unistore gains, and AI budgets/quotas translate into price/performance and cost control for enterprise AI workloads?
   - Sub-topic: 01-strategy-and-roadmap
   - Why it matters: Performance and cost are classic competitive-advantage interview probes; current evidence is marketing-led with no independent benchmarks.

6. What is Snowflake's Iceberg v3 and open-interop story (bidirectional Horizon/external-catalog interop, Polaris storage, zero-copy SAP/Salesforce/Workday, Kafka-compatible Datastream, Openflow, Open Semantic Interchange 54 vendors) as a lock-in vs. openness differentiator?
   - Sub-topic: 01-strategy-and-roadmap
   - Why it matters: Openness is a key enterprise buying criterion and interview differentiator; digest inventory is detailed but secondary and needs scope confirmation.

7. How does Snowpark's warehouse-embedded sandboxed compute (secure sandboxes, DataFrame-to-SQL compilation, UDF/UDTF/UDAF execution) compare operationally and economically to export-to-Spark for Python data-engineering and AI/ML at scale?
   - Sub-topic: 02-platform-architecture
   - Why it matters: Snowpark is central to the AI platform story (run AI next to data under governance); the digest rests on a single vendor-authored paper with no independent head-to-head cost/performance method.

8. What are Snowpark's concrete security boundaries — namespace/cgroup/syscall filtering plus control-plane egress policies via edge proxies — and what threats or exfiltration paths remain?
   - Sub-topic: 02-platform-architecture
   - Why it matters: Governed production AI for large enterprises hinges on credible sandbox and egress enforcement you can explain under interview follow-ups.

9. What are Snowpark's production limits and failure modes — memory estimation accuracy, OOM rate, queueing, skew handling, package/interpreter lifecycle — beyond the cited telemetry (50%+ customers, 100M+ queries/day, CTC 54% ETL cut, Fidelity 77x/50x/17x)?
   - Sub-topic: 02-platform-architecture
   - Why it matters: Customer anecdotes and sampled telemetry are strong but vendor-sourced; an interviewer will probe limits, not just wins.

10. How does Cortex Analyst achieve reliable text-to-SQL (semantic model, staged guardrailed workflow, multi-LLM generation, compiler correction) and what backs the 90%+, ~2x GPT-4o, +14% claims?
    - Sub-topic: 03-cortex-ai-and-intelligence
    - Why it matters: Cortex AI credibility depends on governed text-to-SQL accuracy; methodology is deferred in digests and needs benchmark context before citing.

11. How do Cortex AISQL native operators (AI_COMPLETE, AI_FILTER, AI_JOIN, AI_CLASSIFY, AI_AGG/AI_SUMMARIZE_AGG, FILE multimodal) stay affordable — cost-aware predicate ordering/join placement (2–8x), proxy-oracle cascades (2.9x at 95.7% F1), join-to-classify rewriting (30.7x, +44.7% F1)?
    - Sub-topic: 03-cortex-ai-and-intelligence
    - Why it matters: Per-row LLM cost is the core objection to semantic SQL in production; you need the optimization narrative and its measurement limits.

12. What does running Snowflake Intelligence (Cortex Agent routing to Analyst + Cortex Search + procedures/webhooks/functions + Data-to-Chart) actually cost and what are its hard limits (Analyst tokens +25% via Agents, Search serving/index/storage/refresh, warehouse time, 60s timeouts, TPM/RPM 429s, regional gaps, staged-only auth-walled sources)?
    - Sub-topic: 03-cortex-ai-and-intelligence
    - Why it matters: FinOps and deployment realism are decisive for enterprise production AI; current cost/limit modelling rests on a single 2026 vendor synthesis.

13. How does Cortex Code / Coco deliver governed natural-language-to-production pipelines and apps (CLI vs Snowsight, full lifecycle, RBAC/lineage/audit, tester/reviewer agents + 12-check harness, v0 + Snowpark Container Services/App Runtime deploy)?
    - Sub-topic: 04-agents-and-developer-tools
    - Why it matters: Governed production agents for large enterprises is the interview centerpiece; digests split between announcement claims and staged demo with no failure-rate data.

14. What surrounding developer pieces are actually GA vs preview — Brave Search API (preview), Shared Workspaces/Notebooks/OIDC (GA), Slackbot/iOS/Excel/MCP/VS Code/Vercel/Retool/Superblocks — and who validates them (9 named Cortex Code users, ICE 350+ accounts/petabyte, Medtronic, Vercel 100+ apps)?
    - Sub-topic: 04-agents-and-developer-tools
    - Why it matters: Availability-status precision and proof points prevent interview overstatements flagged by the SEC forward-looking disclaimer.

15. How does Cortex AI Gateway govern heterogeneous agents (Snowflake Coco/Co-work plus Claude Code/Cursor) across 100+ MCP servers — centralized policies/auth, Natoma brokering, end-to-end activity record, token attribution + spending limits, short-lived task-scoped credentials via Aembit/Linx/SailPoint/Saviynt/1Password?
    - Sub-topic: 05-ai-governance
    - Why it matters: Centralized agent governance, audit, and cost control is the large-enterprise differentiator; evidence is a single secondary launch report on preview-stage function.

16. What is the Gateway + Horizon enforcement model in practice — AI Agent Identity (GA, cryptographic per-agent identity, per-agent RBAC, audit), AI risk posture, sensitive-data shielding, single-task session scoping (private preview), data-movement policies, Trust Center, immutable backups, multi-party approvals — and what Meltwater-scale validation exists?
    - Sub-topic: 05-ai-governance
    - Why it matters: Interview depth requires moving from product names to how identity, policy, and audit actually constrain agents in production.
