[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Learned Skill: Core Execution Patterns
**In one sentence:** The learned spreadsheet skills encode four reusable core execution patterns — header/lookup matching, min/max filtering, reverse-order row deletion, and group aggregation with rank computation — supported by a 7-helper tools.py and a 3-turn inspect-compute-verify loop.
## Key points
- Row/header matching maps header text (row 1 or header row) to column indices via `norm(cell.value)` and does exact string/numerical matching in Python dicts/lists instead of un-evaluated Excel lookup formulas.
- Min/max and conditional filtering iterates candidate ranges (e.g. columns B to N), parses numerics safely with `float(v)` only if `isinstance(v, (int, float))` and `v > 0`, and joins multiple matches with the specified delimiter (e.g. `, `).
- Row deletion and table re-ordering must iterate rows in reverse order (`range(ws.max_row, 0, -1)`) or build a new list of desired rows to prevent index shifting during deletion.
- Group aggregation and rank computing reads non-empty data into lists of tuples/dicts, groups by category/person/block, computes relative ranks or max values in Python, and writes target outputs directly to cells.
- The Gemini 3.8 Flash tools.py is 241 words with 7 helpers: `norm`, `to_date`, `output_path`, `load_both`, `inspect_wb`, `save_updates`, `copy_cell_style`.
- The Claude Opus 5.5 package pairs a 785-word SKILL.md with a 554-word tools.py in a 3-turn loop (dump → compute/write/verify → SUBMIT: DONE), finishing 93.2% (261/280) of test tasks in 3 turns at 88.6% accuracy with −48.1% output tokens.
- The Claude Opus 5.5 hard rules require Turn 3 to be exactly `SUBMIT: DONE`, every prior action to be a Python script, treating the question as a task, writing computed static values (not formulas) with openpyxl, and saving to `input.xlsx` unless told otherwise.
- Turn 2 is a single script: reload and compute, compare against examples with `check_examples(ws, {coord: value})` and fix logic in the same script, write only target cells, save, then reload and print the target range compactly with `verify` — with no separate re-check turn.
---
## Core execution patterns
**Covers:** learned skill content: core execution patterns

1. **Row / Header Matching & Column Lookups**:
   - Map header text (row 1 or header row) to column indices using `norm(cell.value)`.
   - Perform exact string or numerical match in Python dictionary/lists rather than relying on un-evaluated Excel lookup formulas.
2. **Min/Max/Conditional Filtering Across Columns**:
   - Iterate over cell values in candidate ranges (e.g. columns B to N).
   - Parse numeric values safely (`float(v)` if `isinstance(v, (int, float))` and `v > 0`).
   - Join matching header names with specified delimiters (e.g., `, `) if multiple candidates match.
3. **Row Deletion & Table Structure Re-ordering**:
   - When deleting rows (e.g. clearing blocks before specific markers), iterate rows in **reverse order** (`range(ws.max_row, 0, -1)`) or build a new list of desired rows to prevent index shifting during deletion.
4. **Group Aggregations & Rank Computing**:
   - Read non-empty data into a list of tuples/dicts.
   - Group by category/person/block, compute relative ranks or max values in Python, and assign target outputs directly to corresponding cells.

## tools.py (Gemini 3.8 Flash reference implementation)

| Item | Value from chunk |
|---|---|
| Model | Gemini 3.8 Flash |
| Artifact | tools.py (Complete Verbatim) |
| Size | 241 words |
| Helpers | 7 helpers |

Verbatim helpers (abridged signatures as given):

- `norm(v)`: returns `""` for None, else `re.sub(r'\s+', ' ', str(v).strip())`.
- `to_date(v)`: passes through datetime/date; tries string formats `('%Y-%m-%d', '%m/%d/%Y', '%d/%m/%Y', '%Y/%m/%d')` via `datetime.datetime.strptime(v.strip(), fmt).date()`.
- `output_path(text="")`: regex `r'[\'"]?([a-zA-Z0-9_\-]+\.xlsx)[\'"]?'` on text; returns match unless it is `input.xlsx`; default `'output.xlsx'`.
- `load_both(path='input.xlsx')`: `openpyxl.load_workbook(path, data_only=False)` plus `data_only=True`; returns `(wb_f, wb_v)`.
- `inspect_wb(path='input.xlsx')`: per sheet appends `"=== Sheet: {sheet} (max_row={...}, max_col={...}) ==="`, loops `range(1, min(ws_f.max_row + 1, 40))` and columns to 20, appending `R{r} Form:` and `R{r} Val :` rows when either side has a non-None cell.
- `save_updates(src_path, out_path, update_dict)`: loads `src_path`, sets `ws[cell_ref] = val` for sheets present in `wb.sheetnames`, saves to `out_path`, returns `f"Saved updates to {out_path}"`.
- `copy_cell_style(src_cell, dst_cell)`: if `src_cell.has_style`, copies `Font` (name, size, bold, italic, color), `PatternFill` (fill_type, start/end color), `Border` (left/right/top/bottom), `Alignment` (horizontal, vertical, wrap_text), and `number_format`.

## Claude Opus 5.5 EfficientSkill package (D.3)

| Item | Value from chunk |
|---|---|
| SKILL.md | 785 words |
| tools.py | 554 words |
| Loop | 3-turn loop (dump() → compute, write, and verify() → SUBMIT: DONE) |
| Completion | 93.2% (261/280) of test tasks in 3 turns |
| Accuracy | 88.6% accuracy |
| Token effect | −48.1% output tokens |

Verbatim front-matter:

> `name: spreadsheet-bench_claude_opus_pareto`
> `description: Solve spreadsheet manipulation tasks in exactly 3 turns (inspect, one compute/write/verify script, then SUBMIT: DONE) by writing computed static values into the correct target cells with openpyxl.`

### Hard rules (verbatim)
1. **Turn 3 is exactly `SUBMIT: DONE`.** After the verified save, send only that line. Never send a formula, VBA or explanation. Any prose is run as Python and causes a SyntaxError.
2. **Every action before submitting is a Python script.** Put notes only in `#` comments. Each script is a fresh process, so re-import and reload every time.
3. **Treat the question as a task.** "How do I write a formula/macro/VBA..." means: put the resulting values into the workbook.
4. **Write values, not formulas.** openpyxl does not cache formula results, so the grader would read None. Compute the result in Python and write literals, overwriting any existing (array) formulas in the target region.
5. **Save to `input.xlsx`** unless told otherwise.

### Workflow (verbatim)
- **Turn 1:** `from tools import *; dump()`. Identify: the header row; the real last row (use `last_row`, because `max_row` can be inflated); worked examples (already-filled target cells); the target region (columns named in the instruction, an empty or header-only column, a labelled blank area, a formula column, or a named cell); the logic implied by existing formulas; the source of the input values. Re-read the instruction for column letters, sheets, labels, thresholds, signs and formatting requests.
- **Turn 2 (a single script):** (1) Reload and compute the results. (2) Compare against the examples with `check_examples(ws, {coord: value})` — if they mismatch, fix the logic in the same script before writing. (3) Write only the target cells. (4) Save. (5) Reload and print the target range compactly with `verify`. Do not run a separate re-check turn.
- **Turn 3:** `SUBMIT: DONE`

### Interpretation rules (verbatim summary)
- **Formula-derived inputs:** `dump` may show `-> None` or stale cached values for formula cells. Recompute from underlying source data using `norm_key`/`build_lookup`. Never skip rows just because a cached value is None.
- **Fill the full natural range:** write every row or group with input keys, including example rows recomputed consistently. "Only works for the first row" or "copy it down" means the missing rows are the real target. Copy examples' layout, orientation, separators and ordering. Take strings from the canonical source (stripped), not from typos in examples.
- **Location:** use instruction-named columns, example columns, the empty-header column, or the named cell. "New column in X", or writing to an occupied position, means `insert_col`, shifting existing data right. Never invent locations.
- **Blank vs. zero; no filler:** follow examples; otherwise use what the equivalent Excel formula would return (e.g. SUMIFS and SUMPRODUCT give 0 when nothing matches); otherwise None. Never write '-', 'N/A' or '' unless examples show exactly that.
- **Exactness:** preserve source signs and magnitudes; do not round unless asked or examples are rounded; implement stated comparisons exactly (< vs <=); apply multipliers and branches literally; use label strings exactly as given including case; for ties join matches with the separator the instruction or examples specify.
- **Lookups:** apply `norm_key` to both sides; with no match leave blank unless examples show a fallback; for aggregates and 2D matches use explicit loops over the real data range; for cross-sheet aggregation iterate sheets dynamically and skip the summary sheet.
- **Macro-style outputs** (restructure, pivot, sort, filter, copy, delete rows): clear target region, write compactly from the top, set leftover cells to None; for sort keep header in place; when copying copy whole rows and preserve types; when deleting rows work bottom-up and check other columns of rows being deleted.
- **Groups and blocks:** detect boundaries dynamically (blank rows or key changes).
- **Merged cells:** write to top-left cell; unmerge only if asked.
- **Types:** numbers as int/float not numeric strings unless source/examples use text; dates as datetime objects; malformed or None inputs leave blank.
- **Formatting requests:** apply to every relevant cell; "Entire sheet" means all used cells; use `set_font` for fonts; do in the same script as value writes.
- Data-validation warnings are harmless.
