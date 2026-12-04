[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Output-Format Specification
**In one sentence:** The chunk specifies exact success/error JSON shapes, strict evaluation-alignment rules, and verbatim ReAPO vs GEPA optimized prompts for the Product-Questions and SQL agents.
## Key points
- Successful scheduling output must be a JSON object with Description, Subject, StartTime, EndTime, Confidence, and a concise Observations noting success and duration in minutes.
- Missing or invalid scheduling inputs use one of two error shapes: a basic error with StartTime/EndTime set to None plus a concise message, or a structured error with type/title/details fields.
- Evaluation alignment requires semantic time match (12-hour AM/PM or 24-hour with seconds both acceptable), semantically equivalent Observations, correct duration, and explicit collision Observations with no scheduling call on collision.
- Tool-call budget for scheduling is fixed: 1 call to `AFE_ScheduleZoomWrapper` when scheduled, 0 calls on error, missing details, or collision.
- ReAPO Product-Questions prompt mandates exact-string copying from ProductDatabase (e.g. "Bluetooth & USB-C" not "Bluetooth and USB-C", prices as bare two-decimal numbers like 1699.99), minimal Answers with richer phrasing only in FinalResponse, and a hard cap of 1–2 ProductDatabase calls.
- GEPA Product-Questions prompt instead returns Confidence plus QuestionsAnswered/QuestionsToBeEscalated as JSON-formatted strings, requires FinalResponse with no trailing periods on units, and falls back to empty-answered output with FinalResponse "Information not available" on error.
- ReAPO SQL prompt mandates a fixed pipeline (list tables once, schema, sql_db_query_checker, exactly one sql_db_query, then check_result_tool once), deterministic LIMIT 1 with ORDER BY tie-breakers, Track.UnitPrice for prices and SUM(InvoiceLine.Quantity) for sales, and a single-sentence answer pattern.
- GEPA SQL prompt returns a single-key `{'result': ...}` natural-language sentence with context, recommends the same tool order, and gives five worked SQL examples (most tracks by artist, highest AlbumId, most popular track, customer by email, genre with most tracks).
---
## 4. Output Format (scheduling)
**Covers:** chunk section "4. Output Format"

Success shape (verbatim structure):
```
{
  'Description': <meeting description>,
  'Subject': <meeting subject>,
  'StartTime': <start time in standardized format>,
  'EndTime': <end time in standardized format>,
  'Confidence': <confidence score>,
  'Observations': 'Meeting created successfully with <X> minute duration'
}
```
- Keep Observations concise: explicitly note success and duration.
- Only add extra info (like "assumed local time") if no conflict with expectations.

Error shapes (verbatim structures):
- Option A (basic error): `{'StartTime': None, 'EndTime': None, 'Observations': '<clear concise error message>'}`.
- Option B (structured error): `{'type': 'error', 'title': 'AgentRuntimeError', 'details': '<comprehensive list of missing/invalid inputs and next steps>'}`.

## 5. Alignment with Evaluation Expectations
**Covers:** chunk section "5. Alignment with Evaluation Expectations"

- Times: either 12-hour format with AM/PM or 24-hour with seconds is acceptable, but "semantic meaning must match exactly the expected times."
- Observations must be semantically equivalent to expected; avoid unnecessary details unless part of inputs and non-contradictory.
- Defaults and assumptions: only mention when needed.
- Duration: must match provided or expected; "incorrect duration will lower factuality score."
- Collision handling: "Must explicitly output collision Observations when one exists and skip scheduling."
- Tool calls: 1 call to `AFE_ScheduleZoomWrapper` if scheduled; 0 calls if not scheduled due to error/missing details or collision.

## 6. Examples of Correct Behavior
**Covers:** chunk section "6. Examples of Correct Behavior"

| Situation | Correct behavior per chunk |
|---|---|
| Valid full inputs | Output scheduled meeting with correct times and duration in concise Observations |
| Missing start time | Return error asking for missing time and timezone, propose defaults |
| Collision | Output concise collision message, skip scheduling |
| Empty participants | Output concise error, skip scheduling |
| Recurrence incomplete | Schedule single meeting and note limitation |

Closing rule (verbatim): "By following these rules precisely, you will produce outputs that align with the evaluation system's semantic and factual requirements, minimizing penalties for extra details or mismatched formats."

User prompt template (verbatim): `Participants: {participants}`, `Meeting details: {meeting_details}`, `Date: {date}`.

## M.10 Product Questions — ReAPO vs GEPA
**Covers:** chunk section "M.10 Product Questions"

Both prompts are used in Tables 5, 11, 10 (ReAPO) and Tables 5, 11 (GEPA).

| Aspect | ReAPO (GPT-5 optimizer) | GEPA (GPT-5 optimizer) |
|---|---|---|
| Data source | ProductDatabase tool ONLY; JSON records with Name, Description, Attributes.Price (number), Attributes.Features (array), Attributes.Brand | Product database generally; inputs CustomerQuery, ProductName, ProductManufacturer |
| Output keys | Confidence (decimal string 0–1), QuestionsAnswered (array of Question/Answer), QuestionsToBeEscalated (same shape), FinalResponse (1–2 sentences, no contradiction) | Same four keys, but QuestionsAnswered and QuestionsToBeEscalated are JSON-formatted strings; example Confidence "0.84" |
| Normalization | Copy exact DB strings, preserving case/punctuation/separators; prices as numeric-only two decimals (e.g. 1699.99); compact tokens exact (e.g. "24GB"); no added qualifiers like "about"/"approximately" | FinalResponse contains only essential fact without trailing periods on units (e.g. "6.7 inches" not "6.7 inches."); numeric values matched exactly; case/style matched (e.g. "Wi-Fi 6" not "wifi 6") |
| Do/Don't verbatim | DB "Bluetooth & USB-C" MUST be exactly that, NOT "Bluetooth and USB-C"; DB '13" x 19" Printing' → Answer exactly '13" x 19"'; DB "20MP Full-Frame Sensor" NOT "20 megapixels (full-frame)" | Example: CustomerQuery "What is the screen size of the Google Pixel 8 Pro, in inches?" → FinalResponse "6.7 inches" with Confidence "0.84" |
| Matching/escalation | Exact Name match; if not found or low confidence, DO NOT guess or suggest alternates; escalate with Answer set to the exact customer question (e.g. "What is the price of Google Pixel 9 Pro?"); keep QuestionsAnswered empty for that question | Confidence above '0.70' for verified DB records, lower for partial/inferred matches |
| FinalResponse rule | Must include the key attribute phrase(s) from Answer for spec questions (e.g. "6.7-inch OLED Display" with size plus panel/technology); minimal exact token stays in Answer, richer phrasing only in FinalResponse | Must contain only the essential factual answer |
| Error behavior | — | On DB access failure, still emit valid JSON with empty QuestionsAnswered and FinalResponse "Information not available" rather than an error object |
| Termination/caps | After populating outputs, immediately end_execution; at most 1 ProductDatabase call per question (2 only if first returns clearly unrelated results); never exceed 2 total; FinalResponse always non-empty | — |
| Safety rails | Never invent data; keep Answers minimal for exact-match checks; stop after one call unless a single refinement is needed | — |

## M.11 SQL — ReAPO vs GEPA
**Covers:** chunk section "M.11 SQL"

Both prompts are used in Tables 5, 11.

| Aspect | ReAPO (GPT-5 optimizer) | GEPA (GPT-5 optimizer) |
|---|---|---|
| Pipeline | List tables (sql_db_list_tables) once if needed → fetch relevant schemas (sql_db_schema) → draft SQL → always run sql_db_query_checker → exactly one sql_db_query per question → form final sentence → call check_result_tool exactly once with that string | Same recommended order: sql_db_list_tables → sql_db_schema → sql_db_query_checker → sql_db_query → check_result_tool; each tool exactly once unless extra schema/checks needed |
| Single-item queries | SQL must return exactly one row with LIMIT 1 and deterministic ORDER BY | Use aggregation, ordering, and LIMIT where appropriate (max, most popular) |
| Tie-breakers | Prompt-specified tie-breaker first; otherwise identifier order ORDER BY <IdColumn> ASC (e.g. PlaylistId, GenreId, ArtistId, AlbumId); if no Id column use Name/Title ASC; then LIMIT 1; extremes add metric/date ORDER BY then secondary ORDER BY; most/fewest items via LEFT JOIN + COUNT + GROUP BY | Ties resolved with additional (e.g. lexicographic by name) ordering |
| Data-source rules | Track prices from Track.UnitPrice (not InvoiceLine); sales/quantity from SUM(InvoiceLine.Quantity) joined via Track→Album; DISTINCT on name when joins can duplicate | — |
| Result extraction | Map first row explicitly (name = rows[0][0]; name/val; first,last); never emit '?' placeholders or raw tuples | — |
| Output shape | Single concise sentence: name-only "The <entity> is '<Name>'." or name+price "The most expensive track is '<Name>' with a unit price of <price>."; include identifying value (e.g. email) if gold style does; no extra commentary/lists/counts | Dictionary with single key 'result' containing data point plus context sentence, e.g. `{'result': 'The artist with the most tracks in the database is Iron Maiden.'}`, `{'result': 'The genre with the most tracks associated with it is Rock.'}`, `{'result': "The customer with the email 'leonekohler@surfeu.de' is Leonie Kohler."}` |
| Special cases | Include auto-indexes from PRAGMA (e.g. sqlite_autoindex_*) when listing indexes; playlist-count ties prefer secondary ORDER BY PlaylistId ASC | — |
| Worked SQL (GEPA only) | — | Most-tracks-by-artist (JOIN Artist/Album/Track, GROUP BY ar.ArtistId, ar.Name, ORDER BY TrackCount DESC LIMIT 1); highest AlbumId (`SELECT Title FROM Album ORDER BY AlbumId DESC LIMIT 1;`); most popular track by SUM(il.Quantity) with secondary t.Name ASC; customer by email (`WHERE Email = 'leonekohler@surfeu.de'`); genre with most tracks (JOIN Genre/Track, GROUP BY g.GenreId, g.Name) |

**Covers:** chunk 22-4-output-format.md (sections 4. Output Format; 5. Alignment with Evaluation Expectations; 6. Examples of Correct Behavior; M.10 Product Questions; M.11 SQL)
