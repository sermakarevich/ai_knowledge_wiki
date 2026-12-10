> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# COBOL Normalization and Structural Parsing
**In one sentence:** Ironproof normalizes COBOL's fixed-format layout into a flat uppercased token stream, then parses the Data and Procedure Divisions into a typed IR covering 10 construct types and packaged as an IronproofProgram structure.
## Key points
- Fixed-format layout is normalized by removing comment lines where column 7 is `-` or `/`, extracting the code area from columns 8–72, and uppercasing it into a flat token stream for recursive-descent parsing.
- Columns 1–6 hold sequence numbers, column 7 holds continuation/comment indicators, and columns 8–72 hold code.
- Structural parsing splits the program into the Data Division (variable declarations with PIC clauses) and the Procedure Division (named paragraphs plus a main body).
- The PicType system extracts integer digit count, decimal digit count, signedness, and alphanumeric status from picture strings such as `S9(8)V99` or `X(20)`.
- The parser recognizes 10 COBOL construct types — COMPUTE, IF/ELSE, EVALUATE, PERFORM, MOVE, ADD/SUBTRACT/MULTIPLY/DIVIDE, CALL, EXEC SQL, File I/O, GO TO — each mapped to a typed IR node.
- The parser output is an IronproofProgram containing the program name, typed-variable dictionary, named-paragraph dictionary, main procedure body, resolved copybook references, and Boolean flags for SQL, file I/O, and GO TO presence.
- Unsupported COBOL-85 constructs — INSPECT/STRING/UNSTRING, SORT/MERGE, ALTER, REDEFINES, OCCURS/OCCURS DEPENDING ON, COMP-3, level-88 condition names, nested programs — are recognized and flagged rather than silently ignored.
---
## Normalization
**Covers:** COBOL fixed-format normalization, structural parsing, and IR construct coverage.

> "COBOL's fixed-format layout (columns 1–6 for sequence numbers, column 7 for continuation/comment indicators, columns 8–72 for code) is normalized: comment lines (column 7 = `-` or `/`) are removed, and the code area is extracted and uppercased. This produces a flat token stream amenable to recursive-descent parsing."

| Layout region | Meaning |
|---|---|
| Columns 1–6 | Sequence numbers |
| Column 7 | Continuation / comment indicators |
| Columns 8–72 | Code |

Normalization steps: remove comment lines, extract the code area, uppercase it.

## Structural parsing
The parser identifies two top-level divisions:

- **Data Division** — from which it extracts variable declarations with PIC clauses.
- **Procedure Division** — which it decomposes into named paragraphs and a main body.

### PicType system
The PicType system models COBOL's picture-string type notation, extracting:

- integer digit count
- decimal digit count
- signedness
- alphanumeric status

Examples given in the chunk: `S9(8)V99` and `X(20)`.

## IR construct coverage — 10 recognized types
The parser recognizes 10 COBOL construct types, each mapped to a typed IR node:

| # | Construct | Mapping per chunk |
|---|---|---|
| 1 | **COMPUTE** | Arithmetic assignment (`COMPUTE X = expr`) |
| 2 | **IF/ELSE** | Conditional branching with compound conditions (AND/OR), nested bodies, and optional ELSE |
| 3 | **EVALUATE** | Multi-way branching (COBOL's switch/case), including `EVALUATE TRUE` with arbitrary conditions per WHEN clause |
| 4 | **PERFORM** | Loop constructs, including `PERFORM n TIMES`, `PERFORM UNTIL`, `PERFORM VARYING`, and paragraph invocation |
| 5 | **MOVE** | Data movement (`MOVE src TO tgt1 tgt2`) |
| 6 | **ADD/SUBTRACT/MULTIPLY/DIVIDE** | Arithmetic verbs with optional GIVING and REMAINDER clauses |
| 7 | **CALL** | Subprogram invocation (`CALL 'prog' USING var1 var2`) |
| 8 | **EXEC SQL** | Embedded SQL with INTO host-variable binding |
| 9 | **File I/O** | OPEN, READ (with AT END), WRITE (with FROM), and CLOSE |
| 10 | **GO TO** | Unconditional transfer of control, flagged for manual review |

## IronproofProgram structure
The parser produces an `IronproofProgram` structure containing:

- the program name
- a dictionary of typed variables
- a dictionary of named paragraphs (each containing a list of IR statements)
- the main procedure body
- resolved copybook references
- Boolean flags indicating the presence of SQL, file I/O, and GO TO constructs

## Parser coverage limits
The COBOL parser handles a subset of the COBOL-85 standard. It does not handle: INSPECT/STRING/UNSTRING (string manipulation), SORT/MERGE (file sorting), ALTER (self-modifying code), REDEFINES (storage overlay), OCCURS/OCCURS DEPENDING ON (table handling), COMP-3 (packed decimal), level-88 condition names (Boolean flags), or nested programs.

These are recognized and flagged rather than silently ignored. The chunk notes that several of these unsupported constructs (level-88, OCCURS, REDEFINES) are pervasive in production COBOL and represent a significant gap in coverage.
