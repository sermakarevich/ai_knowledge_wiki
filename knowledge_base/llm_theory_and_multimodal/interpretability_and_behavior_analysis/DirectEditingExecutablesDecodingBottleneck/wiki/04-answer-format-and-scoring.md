[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Answer format and scoring: search-and-replace edits on executable bits
**In one sentence:** The model answers with search-and-replace byte edits in a final `{"edits": [...]}` JSON object, and a run only counts as solved if the edits apply cleanly and the edited executable passes all 5–8 hidden tests.
## Key points
- The answer ends with one JSON object `{"edits": [...]}` holding pairs of `old` and `new`; only the last JSON object with an edits list in the final answer is parsed, and earlier text is ignored.
- Each `old` is a run of consecutive bytes from the executable written as 8-bit groups (hexadecimal pairs are also accepted); it must occur exactly once in the file, `new` must have the same byte length, and edits must not overlap.
- An answer is "not applicable" if any edit is not made of 8-bit groups or hex pairs, has unequal lengths, its `old` occurs zero times or more than once, or it overlaps another edit.
- All edits are located in the original executable and applied together; there is no feedback or revision — each run is one attempt.
- Each task has 5–8 hidden tests (6.2 on average): 1–5 test the new behaviour and 1–5 test old behaviour that must not change; tests run the edited executable in a container with no network and a 2-second limit, comparing output and exit status against the compiled modified source.
- Scoring applies four checks in order: (1) output finished before the limit → else `cut`; (2) answer holds an edit → else `no edit`; (3) edit can be applied → else `not applicable`; (4) all hidden tests pass → else one of wrong place / wrong change / broke the rest, otherwise `solved`.
- Failed tests are attributed by region (the changed function or data; the symbol holding a changed byte, or 8 bytes on each side when no symbol does): no changed byte in the region means `wrong place` (locating step), region changed but new-behaviour test fails means `wrong change` (writing step), new behaviour works but old-behaviour test fails means `broke the rest` (preserving step).
---
## Answer format: search-and-replace on the bits
**Covers:** §3.4–§4.1 (answer format, hidden tests and scoring, models/config, statistics, scope, and start of results)

> "The model answers with search-and-replace edits on the bits. The answer ends with one JSON object, {"edits": [...]}, whose list holds pairs of old and new."

- Each `old` is a run of consecutive bytes copied from the executable, written as 8-bit groups.
- `old` must occur exactly once in the file.
- `new` must have the same number of bytes as `old`.
- Edits must not overlap.
- The parser takes the last JSON object with an edits list in the final answer; text produced before the answer is ignored.
- Pairs of hexadecimal digits are accepted in place of 8-bit groups, because the listing is in hexadecimal and rejecting them would score the format instead of the edit.

## Application: when an answer is not applicable
**Covers:** §3.4, application of edits

> "All edits are located in the original executable and applied together."

An edit that meets any of these makes the answer not applicable:

- not made of 8-bit groups or hexadecimal pairs;
- unequal `old`/`new` lengths;
- `old` does not occur in the file or occurs more than once;
- overlaps another edit.

## Hidden tests and scoring
**Covers:** §3.5, hidden tests and scoring

> "An answer that can be applied gives an edited executable, and the hidden tests decide whether it does what was asked. The tests are kept out of the prompt."

| Fact | Value from chunk |
|---|---|
| Tests per task | 5–8, 6.2 on average |
| New-behaviour tests | 1–5 |
| Old-behaviour (must not change) tests | 1–5 |
| Test setup | Run edited executable with some arguments, container with no network, 2-second limit |
| Compared | Output and exit status |
| Expected values from | Running the compiled modified source |

### Figure 4: how each run is scored (described in words — no figure image in chunk)

The chunk contains the text of Figure 4 as a flowchart with four ordered checks (left column) and outcomes (right). There is no `![](images/...)` embed in the chunk, so no image is embedded here. The flow is:

1. Did the output finish? (the output ended before the limit of 60,000 tokens) — no → `Cut` (the limit came before any answer); yes → step 2.
2. Is there an edit? (the answer holds a list of old and new bits) — no → `No edit` (the answer gives no edit to apply); yes → step 3.
3. Can the edit be applied? (every old run occurs once in the file; lengths match) — no → `Not applicable` (the file cannot be changed as asked); yes → step 4.
4. Do all hidden tests pass? (the edited file is run on tests kept out of the prompt) — no → one of three failure outcomes; yes → `Solved` (every hidden test passes, new and old).

Verbatim caption from chunk:

> "Figure 4: How each run is scored. Four checks are applied in order, and the first one that fails names the outcome. A run is solved only when every hidden test passes. When a test fails, the outcome records the step that failed: locating the code to change, writing the new instruction, or preserving the rest of the program."

### Failure outcomes answer RQ3

> "The region of a task is the function, or the data, that the reference solution changes (the symbol that holds a changed byte, or 8 bytes on each side when no symbol does)."

| Outcome | Condition | Step |
|---|---|---|
| Wrong place | Edit changes no byte of the region | Locating |
| Wrong change | Changes the region but a new-behaviour test fails | Writing |
| Broke the rest | New behaviour works but an old-behaviour test fails | Preserving |

Verbatim:

> "If the edit changes no byte of the region, the outcome is wrong place and the step is locating. If it changes the region but a test of the new behaviour fails, it is wrong change and the step is writing. If the new behaviour works but a test of the old behaviour fails, it is broke the rest and the step is preserving."

## Models and configuration (as given in this chunk)
**Covers:** §3.6

- Same tasks, prompt, and scoring for every model.
- Six models from six developers through two providers: Nebius served gpt-oss-120b, Qwen3-235B, Nemotron-3 Super, MiniMax-M3 and DeepSeek-V4.1-Flash; Anthropic served Claude Opus 5.5.
- Sampling parameters are the provider's defaults; Claude Opus 5.5 runs at its default effort level.
- Each run is one attempt, with no feedback and no revision.
- Output limit 60,000 tokens for all models, although the provider stops Nemotron-3 Super at 32,768.
- Because every run has one attempt, its stored output also tells what a smaller limit would give: the run counts as solved at that limit when its complete answer fits within it.

## Statistical analysis (as given in this chunk)
**Covers:** §3.7

- RQ1 uses two paired tests; Table 3 reports both for every model.
- Listing test: each of the 500 pairs of runs of a model has the same task and level of source information and differs only in the listing; pairs solved only with the listing vs. only with the bits are compared with McNemar's exact two-sided test.
- Source-information test: Cochran's Q test compares the five levels with the 100 tasks as blocks, for each model and each state of the listing, with 4 degrees of freedom; 18 tests total (three per model), adjusted with Holm's method.
- The five pairs of a task share the task, so McNemar treats as independent pairs that are not; results also give the number of tasks that gain and lose with the listing.
- All other results are counts of runs.

## Scope and headline numbers visible in this chunk
**Covers:** §3.8 and §4–§4.1 spillover present in the chunk

- Executables are small by design: a prompt grows in proportion to the file, at 9 characters per byte.
- Table 2 (in chunk): each model ran 500 runs bits-only + 500 with listing, one attempt per run, up to 60,000 output tokens (32,768 for Nemotron-3 Super). Solved runs bits-only / with listing: gpt-oss-120b 89 (18%) / 190 (38%); Qwen3-235B 69 (14%) / 112 (22%); Nemotron-3 Super 25 (5%) / 90 (18%); MiniMax-M3 47 (9%) / 142 (28%); DeepSeek-V4.1-Flash 238 (48%) / 490 (98%); Claude Opus 5.5 491 (98%) / 498 (100%).
- Tasks were not published before the runs, so they cannot be in any model's training data; each task changes one line of source.
- The artefact holds the 100 tasks with sources and hidden tests, executables and listings, 6,000 stored runs, 250 control runs, and generation/scoring scripts; each stored run carries a fingerprint (model, task, condition, output limit, SHA-256 hashes of prompt and executable).
