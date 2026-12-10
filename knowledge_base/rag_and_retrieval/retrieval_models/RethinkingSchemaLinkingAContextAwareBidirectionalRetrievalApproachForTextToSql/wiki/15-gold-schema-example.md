[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Gold Schema Failure Examples: frpm, financial, and student_club
**In one sentence:** Three bidirectional-retrieval failure cases show the model missing critical gold-schema elements — frpm `School Name` and `Free Meal Count (K-12)`, financial `district.A3`, and student_club `attendance.link_to_member` — despite their necessity for the gold SQL.
## Key points
- In the frpm case, gold schema requires `frpm.School Name`, `frpm.County Name`, `frpm.Free Meal Count (K-12)`, and `frpm.Enrollment (K-12)`, but bidirectional retrieval returns only `frpm.County Name`, `frpm.Enrollment (K-12)`, and `frpm.CDSCode`.
- The frpm gold SQL is `SELECT School Name FROM frpm WHERE County Name = 'Alameda' AND Free Meal Count (K-12) > 0`, and the missing elements are `frpm.School Name` and `frpm.Free Meal Count (K-12)`.
- The frpm discussion attributes the miss to a breakdown in recognizing direct relevance, noting that `Free Meal Count (K-12)` is semantically aligned with the phrase "eligible for free meals" yet was not retrieved.
- In QID 141 (DB: financial), the question asks which districts have transactions greater than $10,000 in 1997, with gold schema `trans.date, trans.amount, account.account_id, client.district_id, district.A3`.
- In QID 141, bidirectional retrieval returns `trans.date, trans.amount, trans.balance, account.account_id, client.district_id` and misses `district.A3`, which the discussion says is critical to map district names, blaming casing and contextual mismatch.
- In QID 711 (DB: student_club), the question asks which zip codes have the most active members, with gold schema `member.zip, attendance.link_to_member` and gold SQL grouping `zip` with `COUNT(*)` from a `member`-`attendance` join ordered by `COUNT(*) DESC`.
- In QID 711, bidirectional retrieval returns `member.zip, member.position, member.link_to_major` and misses `attendance.link_to_member`, which the discussion calls crucial to link membership activity but not explicitly referenced in the question.
---
## frpm: missing School Name and Free Meal Count
**Covers:** frpm gold-schema / retrieved-schema / gold-SQL comparison

| Field | Detail |
|---|---|
| Gold Schema | frpm.School Name, frpm.County Name, frpm.Free Meal Count (K-12), frpm.Enrollment (K-12) |
| Retrieved Schema (Bidirectional) | frpm.County Name, frpm.Enrollment (K-12), frpm.CDSCode |
| Gold SQL | `SELECT School Name FROM frpm WHERE County Name = 'Alameda' AND Free Meal Count (K-12) > 0` |
| Missing Schema Element(s) | frpm.School Name, frpm.Free Meal Count (K-12) |

> "Although the column Free Meal Count (K-12) is semantically aligned with the phrase "eligible for free meals," the model failed to retrieve it. This reflects a breakdown in recognizing direct relevance from natural language cues."

## Schema name discrepancy (QID: 141)
**Covers:** QID 141, DB financial

| Field | Detail |
|---|---|
| Question | Which districts have transactions greater than $10,000 in 1997? |
| Gold Schema | trans.date, trans.amount, account.account_id, client.district_id, district.A3 |
| Retrieved Schema (Bidirectional) | trans.date, trans.amount, trans.balance, account.account_id, client.district_id |
| Gold SQL | `SELECT DISTINCT T4.A3 FROM trans AS T1 JOIN account AS T2 ON T1.account_id = T2.account_id JOIN client AS T3 ON T2.account_id = T3.account_id JOIN district AS T4 ON T3.district_id = T4.district_id WHERE T1.date LIKE '1997%' AND T1.amount > 10000` |
| Missing Schema Element(s) | district.A3 |

> "The model fails to retrieve column district.A3 due to casing and contextual mismatch, despite it being critical to map district names."

## Missed implicit table context (QID: 711)
**Covers:** QID 711, DB student_club

| Field | Detail |
|---|---|
| Question | Which zip codes have the most active members? |
| Gold Schema | member.zip, attendance.link_to_member |
| Retrieved Schema (Bidirectional) | member.zip, member.position, member.link_to_major |
| Gold SQL | `SELECT zip, COUNT(*) FROM attendance JOIN member ON attendance.link_to_member = member.member_id GROUP BY zip ORDER BY COUNT(*) DESC` |
| Missing Schema Element(s) | attendance.link_to_member |

> "The attendance table is crucial to link membership activity but was not retrieved, likely because it was not explicitly referenced in the question."
