[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Efficiency
**In one sentence:** The chunk enforces token efficiency with no exploratory turns, short prints, and `SUBMIT: DONE` only after save, exemplified by a 554-word / 10-helper spreadsheet `tools.py` and an ALFWorld package that cuts output tokens by 79.7% (5,704 → 1,155) at 93.6% test accuracy.
## Key points
- Efficiency rules are: no exploratory turns, keep prints short, and nothing after the save except `SUBMIT: DONE`.
- The spreadsheet `tools.py` package is labeled Claude Opus 5.5 | EFFICIENT SKILL | 554 words | 10 helpers.
- The 10 helpers are `dump`, `last_row`, `norm_key`, `find_col`, `build_lookup`, `check_examples`, `clear_range`, `set_font`, `insert_col`, and `verify`.
- On ALFWorld, agents issue short text commands rather than Python code, so EFFICIENT SKILL keeps `tools.py` empty (0 words).
- The ALFWorld SKILL.md is 656 words covering search order and object aliases (Gemini 3.8 Flash package).
- That ALFWorld package cuts output tokens by 79.7% (5,704 → 1,155) at 93.6% test accuracy.
- The ALFWorld workflow is specified as 4–6 turns: find, in-place state change, then go to destination and put immediately.
---
## Efficiency rules
Quoted verbatim from the chunk:

- "No exploratory turns."
- "Keep prints short."
- "Nothing after the save except `SUBMIT: DONE`."

## Spreadsheet tools.py package (Complete Verbatim)
**Covers:** tools.py header + helpers, pp. 20–21 in chunk

Header verbatim: `tools.py (Complete Verbatim) Claude Opus 5.5 | EFFICIENT SKILL | 554 words | 10 helpers`

Helper purposes, from docstrings in the chunk:

| Helper | Verbatim purpose |
|---|---|
| `dump(path='input.xlsx', per_sheet=1500)` | "Print non-empty cells of every sheet (capped). Formulas are shown with their cached values." |
| `last_row(ws, col=None)` | "Real last non-empty row (optionally only in 1-based column col)." |
| `norm_key(v)` | "Trim, collapse whitespace/NBSP, casefold, and turn 12.0 into '12'." |
| `find_col(ws, header, row=1)` | "1-based column whose header matches (normalized), else None." |
| `build_lookup(ws, key_cols, val_col, start_row=2, end_row=None)` | "Map a tuple of normalized key-column values to the val_col value. The first occurrence wins." |
| `check_examples(ws, computed, tol=1e-6)` | "Compare computed {coord: value} against existing non-empty cells. Print mismatches; return their count." |
| `clear_range(ws, min_row, max_row, min_col, max_col)` | "Set every cell in the range to None." |
| `set_font(ws, name=None, **kw)` | "Apply a font name (and other attributes such as bold or size) to every cell in the used range." |
| `insert_col(ws, idx, header=None, header_row=1, fmt_from=None)` | "Insert an empty column at 1-based idx (data shifts right) and optionally set its header." |
| `verify(path, sheet, min_row, max_row, min_col, max_col)` | "Reload the saved file and print the range compactly." |

## ALFWorld efficiency result (D.4)
**Covers:** D.4 Gemini 3.8 Flash EFFICIENT SKILL Package on ALFWORLD, p. 22 in chunk

Verbatim claim:

> "On ALFWORLD, agents issue short text commands rather than Python code, so EFFICIENT SKILL keeps tools.py empty (0 words) and compresses SKILL.md to 656 words covering search order and object aliases, cutting output tokens by 79.7% (5,704 → 1,155) at 93.6% test accuracy."

Header verbatim: `SKILL.md (Complete Verbatim) Gemini 3.8 Flash | ALFWorld EFFICIENT SKILL | 656 words | tools.py: 0 words`

| Item | Exact number from chunk |
|---|---|
| SKILL.md size | 656 words |
| tools.py size | 0 words |
| Output-token change | 5,704 → 1,155 |
| Output-token reduction | 79.7% |
| Test accuracy | 93.6% |

## ALFWorld Minimal-Turn Policy (verbatim extracts)
**Covers:** ALFWorld SKILL.md body in chunk

Policy header verbatim:

> "Output exactly one valid action per turn."
> "Keep thought to one line at most. Do not deliberate."
> "Every pattern below is already solved, so apply it mechanically."

Valid actions (exact syntax, verbatim):

- `go to X`, `open X`, `close X`
- `take O from X`
- `put O in/on X` (always the literal "in/on")
- `heat O with microwave N`, `cool O with fridge N`, `clean O with sinkbasin N`

Verbatim: "Nothing else works: no slice, use, toggle, examine or look."

Workflow (4–6 turns), verbatim:

1. "**Find.** Turn 1 is `go to countertop 1`."
2. "**State change** right after `take`, in place, with no travel:" hot/heated/warm/cooked → `heat O with microwave 1`; cold/chilled/cooled → `cool O with fridge 1`; clean/wash/rinse → `clean O with sinkbasin 1`
3. "**Place.** `go to` the destination (open it if closed), then `put` immediately. Stop on 'Goal completed successfully!'"

Target-object rules (verbatim extracts):

- "Only the movable object that ends up on the final receptacle matters."
- "Containers: in phrases like 'pan with Y', 'bowl of Y' or 'O in the pan', move the contents (Y/O), not the vessel."
- "Slices: slice/piece/cut X means the whole X."
- "Ignore: adjectives, colors and source phrases."

Object aliases (verbatim table from chunk):

| Instruction word | Object name |
|---|---|
| glass | cup |
| keys | keychain |
| magazine/novel | book |
| tissues | tissuebox |
| sponge | dishsponge |
| soap/bar | soapbar |
| green vegetable | lettuce |
| cell phone | cellphone |
| remote | remotecontrol |
| spray bottle | spraybottle |
| CD | cd |
| TV | television |
| large spoon | ladle/spoon |
| computer | laptop |

Destination mapping (verbatim table from chunk):

| Instruction word | Receptacle(s), in order |
|---|---|
| table | diningtable, sidetable, desk, coffeetable |
| nightstand/end table | sidetable, diningtable |
| coffee table | coffeetable |
| chair/couch | armchair/sofa |
| bin/trash | garbagecan |
| rack | cart |
| tub | bathtubbasin |
| toilet paper holder | toiletpaperhanger |
| sink | sinkbasin |
| counter | countertop |
| cupboard | cabinet |
| refrigerator | fridge |
| coffee maker | coffeemachine |
| stove | stoveburner |

Verbatim fallback: "If nothing matches, use countertop, then diningtable."

**Covers:** chunk slug 11-efficiency; plan.md entry "Covers token-efficiency and cost analysis"; chunk pp. 20–22 (Efficiency rules, spreadsheet tools.py, D.4 ALFWorld package)
