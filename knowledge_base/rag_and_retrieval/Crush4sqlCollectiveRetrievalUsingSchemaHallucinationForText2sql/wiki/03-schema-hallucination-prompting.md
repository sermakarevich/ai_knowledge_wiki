> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Schema Hallucination Prompting
**In one sentence:** CRUSH prefixes the question with in-context examples of a minimal-schema decomposition prompt and asks an LLM to hallucinate the schema K(x) that could answer it, which is then used to retrieve candidate real schema elements.
## Key points
- The hallucination prompt asks for "the minimal schema of a relational database that can be used to answer the natural language question."
- The prompt is prefixed with in-context examples before the target question x and submitted to an LLM.
- Example 1 maps "Show the season, the player, and the name of the team that the player belongs to" to 2 tables: `match_season(season, team, player)` and `team(name, team identifier)`.
- The illustrated hallucinated response K(x) contains 3 tables: `club(name, id, location, description)`, `member_of_club(club id, student id)`, and `student(id, age)`.
- The LLM output K(x) consists of 'query elements' k that are used as queries to get candidate real schema elements C(x).
- Real-schema 'documents' d may be connected via same-table-as and primary-foreign-key relations ed,d′.
- Similarities cos(k, d) lead to sk,d scores, and a budget B bounds the size of the returned relevant subset R(x) used by the downstream Text-to-SQL system.
---
## Hallucination prompt
**Covers:** LLM step that hallucinates a minimal schema to answer the question.

The chunk gives the prompt wording verbatim:

> "Hallucinate the minimal schema of a relational database that can be used to answer the natural language question. Here are some Examples:"

## In-context examples
**Covers:** LLM step that hallucinates a minimal schema to answer the question.

| Example | Question | Hallucinated tables |
|---|---|---|
| Example 1 | Show the season, the player, and the name of the team that the player belongs to. | 1. match_season(season, team, player), 2. team(name, team identifier) |
| Example 2 (partial) | Count the number of members in the Bootup Baltimore Club older than 18. | (tables not legible in chunk) |

The illustrated hallucinated schema in the figure is:

- `club(name, id, location, description)`
- `member_of_club(club id, student id)`
- `student(id, age)`

## Figure 1: How CRUSH works
**Covers:** LLM step that hallucinates a minimal schema to answer the question.

Verbatim caption from the chunk:

> "Figure 1: Illustration of how CRUSH works. We prefix a decomposition prompt with in-context examples to the question x and submit to an LLM. The response has a hallucinated schema K(x) with 'query elements' k. The real schema D has 'documents' d, which may be connected to each other via same-table-as and primary-foreign-key relations ed,d′ . The queries from the hallucinated schema are used to get candidate real schema elements C(x). Similarities cos(k, d) lead to sk,d scores. B is the budget size of R(x), the relevant real schema subset to be returned by the optimizer. R(x) is used by the downtream Text-to-SQL system."

Note: the chunk text interleaves many real-schema element names (e.g., `club.club.clubid`, `shop_membership.branch.membership_amount`, `club.student.age`) from the retrieval illustration, but their layout is garbled and no complete claim beyond the caption can be reconstructed from them.
