[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Learned Skill: Mandatory Execution Rules
**In one sentence:** On SpreadsheetBench with Gemini 3.8 Flash, EfficientSkill shrinks SKILL.md by 59% (1,271 to 521 words) and adds a 241-word tools.py (vs 0 words for EvoSkill), lifting accuracy from 58.2% to 72.5% while cutting output tokens by 37.5%, by replacing long checklists with 5 mandatory execution rules.
## Key points
- EfficientSkill SKILL.md is 521 words vs EvoSkill's 1,271 words (59% smaller) on Gemini 3.8 Flash SpreadsheetBench.
- EfficientSkill builds a 241-word tools.py module, while EvoSkill leaves tools.py empty (0 words) on all four SpreadsheetBench models.
- Test accuracy rises from 58.2% (EvoSkill) to 72.5% (EfficientSkill), with 37.5% fewer output tokens.
- Both optimizer phases share a 5,000-token meta-optimizer cap covering reasoning plus JSON fields ordered feedback, skill_md, and tools_py.
- When EvoSkill grows SKILL.md to 908–1,521 words, trailing tools_py drafts hit the cap and parse as empty; shrinking to 521–785 words in Phase 2 leaves room for 241–554 words of helpers.
- Leftover `from tools import *` line in Gemini's EvoSkill SKILL.md did not handicap the baseline: uncaught import errors occur on only 8/280 tasks (2.9%), passing at 62.5% (5/8) vs 58.1% (158/272) otherwise.
- Grok shows the largest import-error rate at 17/280 (6.1%), passing 52.9% vs 57.8%, for ≤1.1 points impact across models; Opus has 0/280 and Gemma 1/280.
- EvoSkill's losses instead come from no-code loops and unsaved submissions, fixed by rules that force exactly one Python block per reply and a 1–2 turn inspect-compute-save-verify flow.
---
## EvoSkill vs EfficientSkill on Gemini 3.8 Flash
**Covers:** learned skill content: mandatory execution rules

| System | SKILL.md words | tools.py words | Test accuracy | Output tokens |
|---|---|---|---|---|
| EvoSkill | 1,271 (checklists + 11 Excel recipes) | 0 | 58.2% | baseline |
| EfficientSkill | 521 (59% smaller) | 241 | 72.5% | −37.5% |

## Why EvoSkill leaves tools.py empty (trace audit)
- Both phases share a 5,000-token meta-optimizer cap covering reasoning plus JSON fields ordered `feedback`, `skill_md`, and `tools_py`.
- When EvoSkill grows SKILL.md to 908–1,521 words, trailing `tools_py` drafts hit the cap and parse as empty.
- Shrinking SKILL.md to 521–785 words in Phase 2 leaves room for 241–554 words of helpers.
- The leftover `from tools import *` line in Gemini's EvoSkill SKILL.md (paired with an inline openpyxl fallback) did not handicap the baseline:

| Model | Uncaught tools-import errors | Pass on error tasks | Pass on rest | Impact |
|---|---|---|---|---|
| Gemini | 8/280 (2.9%) | 62.5% (5/8) | 58.1% (158/272) | minimal |
| Opus | 0/280 | — | — | none |
| Gemma | 1/280 | — | — | ≤1.1 pts |
| Grok | 17/280 (6.1%) | 52.9% | 57.8% | ≤1.1 pts |

- Verbatim conclusion: "EVO SKILL's losses instead come from no-code loops and unsaved submissions (Appendix E)."

## EvoSkill SKILL.md excerpt (1,271 words, tools.py: 0 words)
Verbatim rules:
> "## RULE 0: Every reply = one python block; write the answer early"
> "Failures in practice come from replies with NO code and from re-inspecting forever. Both score zero."
> "- Every reply MUST contain exactly one fenced ```python block, until the final reply."
> "- Start the visible reply with the code block. Do not deliberate at length, then emit only prose."
> "- If unsure, still emit code that writes your best guess."

Turn budget (hard), verbatim:
- Turn 1: `from tools import *`, then `inspect_wb('input.xlsx')`, then copy input to output.
- Turn 2: compute the answer, write it, save, and verify.
- Turn 3: fix only what verification showed was wrong.
- Final reply: `SUBMIT: DONE` alone, with no code.
- If `import tools` fails, inline a minimal openpyxl version and continue.

Also notes grading fact: there is no LibreOffice or recalc engine, so a formula written with openpyxl has no cached value and reads back as None — always write the computed static value.

## EfficientSkill SKILL.md, complete verbatim (521 words)
### Mandatory Execution Rules
1. **Always Output Code**: "Every turn must contain a single executable Python code block. Never output commentary without code or leave actions empty."
2. **Target 1-2 Turn Completion**:
   - Turn 1: "Inspect workbook structure, run required transformations/computations in Python, write static values or formulas to the worksheet, save the workbook, and print a summary verification."
   - Turn 2: "If Turn 1 succeeded and output was saved correctly, output `SUBMIT: DONE`. If minor corrections are needed, execute the fix and submit."
3. **Handle Macro/VBA Instructions in Python**: "Instructions asking for macros or VBA code require applying the described data manipulation directly to the Excel output file using Python."
4. **Write Computed Static Values**: "Excel evaluators check computed cell values. Unless explicit formula strings are demanded, compute values (numbers, strings, dates) directly in Python and write them to cells. Always preserve existing formatting."
5. **Data Preservation**: "Do not open workbooks with `data_only=True` when saving edits. Use `data_only=True` solely for inspecting pre-calculated values."

### Helper Toolkit (tools.py)
Import line, verbatim:
```python
from tools import inspect_wb, output_path, load_both, norm, to_date, save_updates, copy_cell_style
```
- `inspect_wb(path='input.xlsx')`: summarizes sheets, dimension, non-empty rows, formulas, and values.
- `output_path(instruction_text)`: extracts output filename (defaults to `output.xlsx`).
- `load_both(path)`: returns `(wb_formula, wb_value)` objects.
- `norm(val)`: strips outer whitespace and normalizes internal spaces.
- `to_date(val)`: converts strings/datetimes into `datetime.date` objects.
- `save_updates(src_path, out_path, update_dict)`: batch writes `{sheet: {cell_ref: value}}`.

### Turn-1 standard implementation flow
Verbatim pattern:
```python
import openpyxl
from tools import inspect_wb, output_path, norm, to_date

out_file = output_path("TASK_INSTRUCTION")
print("Target file:", out_file)
print(inspect_wb("input.xlsx"))

wb = openpyxl.load_workbook("input.xlsx")
ws = wb.active # or select sheet by name

# Perform computation / row deletions / header lookups in Python, then save:
wb.save(out_file)
print(f"Successfully saved to {out_file}")
```
