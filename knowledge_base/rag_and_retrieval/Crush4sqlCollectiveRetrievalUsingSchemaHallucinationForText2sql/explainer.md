> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# CRUSH4SQL: Collective Retrieval Using Schema Hallucination For Text2SQL — In Plain Language

## What is this about?

CRUSH4SQL fixes a bottleneck in turning plain English into database queries.

Most Text-to-SQL systems assume they can see the whole database schema at once. That works for tiny demos, not for real warehouses with thousands of tables and tens of thousands of columns.

You cannot stuff all that into a language-model prompt: it is too big, too expensive per token, and too distracting for the SQL writer.

So the goal is narrower: for each question x, retrieve a small subset R(x) from the full schema D that almost certainly contains everything the correct SQL needs, called R(q(x)). Success means R(q(x)) is inside R(x).

The trick is schema hallucination. First ask a large language model to imagine a small ideal database that could answer the question. Then use that imagined schema as search probes to find the real tables and columns.

Finally pick a small group that together covers all the imagined pieces and fits well together.
A concrete case from the notes: "What are the ids of students who both have friends and are liked?" needs both `friend.student_id` and `likes.liked_id`, not eight copies of `student_id`.

## Why does it matter?

Real databases dwarf research benchmarks: SPIDER averages ~5.3 tables and 28 columns, SEDE ~29 tables and 212 columns, versus the real social-indicators warehouse with ~1,046 tables and ~18,685 columns.

Three problems follow: the full schema does not fit in a prompt, commercial APIs charge by the token so every extra table costs money, and extra irrelevant tables actively hurt accuracy because the generator gets distracted.

Standard dense retrieval does not fix this. It embeds the whole question as one vector and finds the nearest columns, so it returns ten variants of `student_id` while missing the second thing asked about, like friends versus likes, or GDP versus school enrollment.

A good answer needs collective coverage of the whole question, not just the most similar column. CRUSH lifts recall at small budgets, and higher recall directly lifts final SQL accuracy.

At a budget of 10, it recalls 83% of needed columns on SpiderUnion versus 77% for the best baseline, 71% versus 56% on BirdUnion, and 58% versus 49% of needed tables on SocialDB. That gap turns into better Exact Match and Execution Match scores downstream.

## How does it work?

Think of it in three steps: imagine, search, select.

Step 1 — hallucinate. Prompt a model like DaVinci with a few examples: "Hallucinate the minimal schema of a relational database that can be used to answer the natural language question." For "members in Bootup Baltimore Club older than 18" it might imagine `club(name, id, location)`, `member_of_club(club id, student id)`, and `student(id, age)`.

No access to the real database is needed. The model uses world knowledge to generalize: "older than 18" becomes `age`, "Cameroon" becomes `country`, "2010, 2020" becomes `year`. That imagined set is K(x); each imagined `table.column` is one probe k.

Step 2 — search for candidates. Every real column is indexed as `table.column` and embedded with SGPT. Each probe k is embedded jointly with the question x as "x plus t.c", then used for nearest-neighbor cosine search. Top matches per probe form a candidate pool C(x), by default 100 items. Hallucinated words are much closer to real names than raw question words, bridging lexical gaps.

Step 3 — collectively select. You cannot just return top matches, because generic names like `Name` and `Identifier` appear in many tables and crowd out rarer columns. So CRUSH picks R(x) with at most B items to maximize two scores: coverage O1, which rewards covering every probe with a soft maximum and down-weights vague probes by an entropy penalty like IDF; and connectivity O2, which rewards columns from the same table or linked by a foreign key so the result is joinable. The sum is solved greedily, then R(x) goes to a normal generator like RESDSQL.

## Where can this be used?

Anywhere a language model must query a large or private structured database without seeing all of it.

Enterprise Text-to-SQL over warehouses with thousands of tables, where sending the full schema is impossible or unaffordable.

Government open-data portals like the paper's World Bank example — "change in female school enrollment and GDP in Cameroon 2010-2020" spread across Development Indicators and Education Statistics tables.

Analytics copilots sitting on many merged departmental databases, as simulated by SpiderUnion (4,502 columns) and BirdUnion (798 columns), plus real SocialDB-style health and economic indicators.

The pattern generalizes: first imagine the ideal schema or API you need, then map it to messy real names. Useful for column linking, join-path discovery, and retrieval-augmented generation over tables where wording in the question does not match the database.

## Conclusions & takeaways

Let the model dream first, then ground the dream. Hallucination, usually a bug, becomes a bridge to real table names without ever seeing the client schema.

Sets beat single hits. Ranking whole sets for coverage plus connectivity beats ranking individual columns, especially at budgets of 3, 5, or 10 where every slot counts.

Small is better up to a point. SQL accuracy rises with recall until a budget of ~30, then falls as extra schema distracts the generator; on BirdUnion RESDSQL could not even handle budget 100.

The design is sturdy: jointly embedding probe with question, entropy damping, soft-max coverage, and edge scores each add recall, while temperature, prompt order, example set, and even zero-shot hallucination leave results stable.

Open limits: hallucination is unguided by any compressed view of the real schema, and table-link weights are fixed constants rather than learned — both are future work.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Text-to-SQL | Turning a question in English into a database query statement. |
| Schema | The tables and columns in a database, plus how they connect. |
| Hallucinated schema K(x) | The small ideal database the model imagines to answer the question. |
| Real schema D | The actual huge database you must query. |
| Retrieved subset R(x) | The small shortlist handed to the SQL writer. |
| Budget B | How many columns you may keep, e.g. 10 or 30, to control cost. |
| Dense retrieval | Turning text into vectors and finding close matches by distance. |
| Coverage O1 | Score rewarding shortlists that cover every imagined piece. |
| Connectivity O2 | Score rewarding shortlists whose columns join together sensibly. |
| Recall | Share of truly needed columns that made your shortlist. |
| Exact / Execution Match | Grading SQL by identical text versus same answer when run. |
