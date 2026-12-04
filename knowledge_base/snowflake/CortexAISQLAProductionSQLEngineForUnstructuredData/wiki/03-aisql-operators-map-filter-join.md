> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# AISQL Operators — The Core Operators
**In one sentence:** Cortex AISQL extends SQL with natural-language semantic operators whose signatures, behavior, and usage compose with standard SQL while exposing data-parallel execution for rich analytical workflows.
## Key points
- Core operators extend SQL with natural-language semantics to express complex analytical tasks directly within queries.
- Each operator is specified by signature, behavior, and typical usage and composes with standard SQL.
- Operators expose data-parallel execution to support rich analytical workflows.
- `AI_COMPLETE_ρ` implements map/projection: it transforms text expressions via a low-level LLM interface, returning a text response per row for task instruction `ρ`.
- A `PROMPT` object provides a convenience interface for including image or other multimodal data in the operator call.
- `AI_FILTER_φ` is a boolean operator for use in a SQL `WHERE` clause, projecting each row to boolean based on natural-language predicate `φ`.
- `AI_FILTER_φ` extends via the `PROMPT` object to multiple table and column arguments for use in a SQL `JOIN` (`ON AI_FILTER(...)`).
- A naive join implementation applies O(MN) `AI_FILTER` invocations when joining tables with M and N rows, though optimization techniques help reduce this growth rate in practice (see Section 5.3).
---
## 3 AISQL Operators
The core operators that power semantic data processing in Cortex AISQL extend SQL with natural-language semantics, allowing users to express complex analytical tasks directly within queries. For each operator, the paper specifies its signature, behavior, and typical usage, and shows how the operators compose with standard SQL while exposing data-parallel execution to support rich analytical workflows. Table 1 shows the definitions of the key semantic operators implemented in AISQL.

## 3.1 Map
AISQL supports simple map or projection operations using the `AI_COMPLETE_ρ` operator. Users can use `AI_COMPLETE_ρ` to transform text expressions using a low-level interface to an LLM and receive a text response for each row provided based on the task instruction `ρ`. A `PROMPT` object provides a convenience interface for including image or other multimodal data in the operator call.

Example:

```sql
SELECT AI_COMPLETE(PROMPT('Evaluate the customer
  satisfaction from the product review: {0}', review))
FROM product_reviews;
```

Example result:

```text
AI_COMPLETE
This review indicates moderate dissatisfaction.
This review expresses positive sentiment.
```

## 3.2 Filter
`AI_FILTER_φ` is a boolean operator for use in a SQL `WHERE` clause. For example, users can filter the rows of a table using a natural language predicate `φ` as follows:

```sql
SELECT transcript_id, sales_agent_id
FROM sales_transcripts
WHERE AI_FILTER(PROMPT('In this sales transcript,
  does the customer become irritated? {0}',
  transcript));
```

## 3.3 Join
Using the `PROMPT` object, the `AI_FILTER_φ` can be extended to multiple table and column arguments for use in a SQL `JOIN`. For example, users can join multiple tables using natural language as follows:

```sql
SELECT p.id, COUNT(*)
FROM transcripts AS t
JOIN products AS p
  ON AI_FILTER(PROMPT('In this sales transcript, does the
    customer complain about {0}? {1}', p.name,
    t.transcript));
```

A naive implementation applies O(MN) `AI_FILTER` invocations joining tables with M and N rows respectively, though optimization techniques help reduce this growth rate in practice (see Section 5.3).

## Table 1: AISQL function signatures
Table 1 defines key semantic operators with text columns X, Y, predicate φ, and instruction ρ:

| Operator | Function Signature | Description | Multimodal |
|---|---|---|---|
| `AI_COMPLETE_ρ` | (x1, ..., xn) ↦ (ρ(x1), ..., ρ(xn)), ρ: xi → yi | Project each row to text based on task instruction ρ(x) | ✓ |
| `AI_FILTER_φ` | (x1, ..., xn) ↦ (φ(x1), ..., φ(xn)), φ: x → {0, 1} | Project each row to boolean based on predicate φ(x) | ✓ |
| `AI_JOIN_φ` | (x1, ..., xm), (y1, ..., yn) ↦ {(i, j) \| φ(xi, yj)} | Select indices from (X, Y) that satisfy φ(xi, yj) | ✓ |
| `AI_CLASSIFY_ρ` | (x1, ..., xn), [c1, ..., ck] ↦ (ρ(x1), ..., ρ(xn)), ρ: xi → cj, cj ∈ {c1, ..., ck} | Project each row to discrete category cj from candidate set {c1, ..., ck} per instruction ρ(x) |  |
| `AI_AGG_ρ` | (x1, ..., xn) ↦ y, ρ: Xi:j → yk | Reduce a column to text aggregate based on the instruction ρ(X) |  |
| `AI_SUMMARIZE_AGG` | (x1, ..., xn) ↦ y | Reduce a column to a text summary |  |

**Covers:** Covers core operators AI_COMPLETE, AI_FILTER, AI_JOIN signatures and usage
