[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Bits-only vs source conditions: three models solve mostly the data families
**In one sentence:** With only the executable bits and no source information, gpt-oss-120b, Qwen3-235B and Nemotron-3 Super solve almost nothing outside the data-edit families (V3, V5, D1) plus D7 — and even their "instruction-task" successes mostly dodge instructions by editing data instead.
## Key points
- With the bits only, gpt-oss-120b, Qwen3-235B and Nemotron-3 Super "solve almost nothing outside the three data families (V3, V5, D1) and family D7, whose change request negates a test."
- Family D7's solved runs reach the new behaviour "through the data": the edit swaps the two texts the program prints instead of changing the one instruction byte the reference solution changes.
- 20 of gpt-oss-120b's 26 solved instruction-task runs with the bits only "change no instruction" (Figure 10).
- With the disassembler listing, the four weaker models solve part of the value and decision instruction runs but "at most 6.3 percent of the 175 insert logic runs," while DeepSeek-V4.1-Flash and Claude Opus 5.5 "solve nearly all runs of every kind."
- With the listing, the four models solve fewer runs as the reference solution changes more bytes (gpt-oss-120b "solves most runs at 1 byte and few at 17 or more bytes"); inside the value kind, V1 and V4 (2–7 bytes) are solved far more often than V2 and V6 (up to 29 bytes).
- Of the 3,519 unsolved runs, only 548 reach the tests and fail them; the rest are cut, not applicable, or give no edit — cut dominates for Nemotron-3 Super, MiniMax-M3 and DeepSeek-V4.1-Flash with bits only, not-applicable for gpt-oss-120b and Qwen3-235B.
- The failing step moves from locating to writing: with bits only, "wrong place is 90 of the 103 test failures of gpt-oss-120b," while with the listing "wrong change is the most common test failure" of the four models (right region, wrong new instruction).
- Byte-order slips (copying an instruction in listing print order instead of file order) are "a quarter to nearly two thirds of the not applicable runs of the four models" with the listing; DeepSeek-V4.1-Flash and Claude Opus 5.5 have none, and all six models together produce only 14 slips with bits only against 228 (with listing context).
---
## With the bits only, three models solve mostly the data families
**Covers:** chunk §"With the bits only, three models" through Figure 8 (Figure 9b preview)

> "With the bits only, three models solve mostly the data families. Supplementary Figure S1 shows the runs solved in each family. With the bits only, gpt-oss-120b, Qwen3-235B and Nemotron-3 Super solve almost nothing outside the three data families (V3, V5, D1) and family D7, whose change request negates a test."

Family D7 detail:

> "In family D7 the reference solution changes one instruction byte, but the solved runs reach the new behaviour through the data. Figure 9b draws one of these runs, where the edit swaps the two texts that the program prints."

Same route on instruction tasks:

> "The same route explains most of what gpt-oss-120b solves on instruction tasks with the bits only: Figure 10 shows that 20 of its 26 solved runs change no instruction."

Figure 8 (described in words — no image file was supplied with the chunk): a table "Runs solved by what the edit touches," with rows per model and two column groups ("bits only" and "with the disassembler listing"), each split into data-only plus three instruction-edit kinds (value, decision, insert logic). Each cell gives solved runs over total runs across the five levels of source information; darker cells are higher shares. Exact cell values from the chunk:

| model | bits only: data only | bits only: value | bits only: decision | bits only: insert logic | with listing: data only | with listing: value | with listing: decision | with listing: insert logic |
|---|---|---|---|---|---|---|---|---|
| gpt-oss-120b | 63/75 | 6/100 | 20/150 | 0/175 | 70/75 | 53/100 | 61/150 | 6/175 |
| Qwen3-235B | 63/75 | 1/100 | 5/150 | 0/175 | 58/75 | 19/100 | 34/150 | 1/175 |
| Nemotron-3 Super | 22/75 | 0/100 | 3/150 | 0/175 | 51/75 | 17/100 | 21/150 | 1/175 |
| MiniMax-M3 | 41/75 | 4/100 | 1/150 | 1/175 | 47/75 | 34/100 | 50/150 | 11/175 |
| DeepSeek-V4.1-Flash | 72/75 | 30/100 | 69/150 | 67/175 | 74/75 | 96/100 | 149/150 | 171/175 |
| Claude Opus 5.5 | 75/75 | 99/100 | 150/150 | 167/175 | 75/75 | 100/100 | 148/150 | 175/175 |

Caption (verbatim): "Figure 8: Runs solved by what the edit touches. Data only: the reference solution changes a text or a table of values. Edits to instructions are split by kind of change. Each cell gives solved runs over runs, over the five levels of source information; darker cells are higher shares."

## With the listing: insert logic and edit size
**Covers:** chunk §§"With the listing, four models rarely solve insert logic" through "Inside the value kind…"

> "With the listing, four models rarely solve insert logic. With the listing, the four models solve part of the value runs and the decision runs on instructions, but at most 6.3 percent of the 175 insert logic runs, the last column of Figure 8. DeepSeek-V4.1-Flash and Claude Opus 5.5 solve nearly all runs of every kind with the listing."

Size effect:

> "With the listing, four models solve fewer runs as the reference solution changes more bytes. Supplementary Figure S2 shows the runs solved by the number of bytes that the reference solution changes. With the listing, gpt-oss-120b solves most runs at 1 byte and few at 17 or more bytes. Qwen3-235B, Nemotron-3 Super and MiniMax-M3 fall in the same way. DeepSeek-V4.1-Flash and Claude Opus 5.5 stay high at every size."

Confound and within-kind separation:

> "The size of the edit and the kind of change overlap. In Table 1, the insert logic families also change the most bytes, so Supplementary Figure S2 and the insert logic result above are not independent. A comparison inside one kind separates them. Among the value families of Supplementary Figure S1, with the listing, V1 and V4 (2 to 7 bytes) are solved far more often than V2 and V6 (up to 29 bytes) by the four models. Inside the value kind, the families with larger reference solutions are solved less often."

Supplementary Table S6 (cited, not reproduced in chunk): "makes the same comparison with the family as the unit: the insert logic families are solved less often than the other instruction families by the four models, and not by DeepSeek-V4.1-Flash or Claude Opus 5.5." For DeepSeek-V4.1-Flash with the bits only, "insert logic is not the weakest kind: it solves these runs more often than value changes to instructions."

## RQ3: Where the run fails
**Covers:** chunk §4.3 "RQ3: Where the run fails" through Figure 9 caption

> "RQ2 shows which kinds of change are solved least; RQ3 asks at which step the unsolved runs fail."

Outcome counts:

> "Most unsolved runs fail before the tests. Figure 6 shows the outcome of every run. Of the 3,519 unsolved runs, 548 reach the tests and fail them; the rest are cut, not applicable or give no edit. Cut is the most common failure of Nemotron-3 Super, MiniMax-M3 and DeepSeek-V4.1-Flash with the bits only. Not applicable is the most common failure of gpt-oss-120b and Qwen3-235B."

Locating-to-writing shift:

> "For two models, the failing step moves from locating to writing. gpt-oss-120b and Qwen3-235B have the most test failures with the bits only; the other models have fewer than ten each. With the bits only, wrong place is 90 of the 103 test failures of gpt-oss-120b. With the listing, wrong change is the most common test failure of gpt-oss-120b, Qwen3-235B, MiniMax-M3 and Nemotron-3 Super: the edit changes the right region with a wrong new instruction."

Figure 9 (described in words — no image file supplied): three panels drawn from real stored runs with their bytes. (a) Byte-order slip: the listing prints `csel x0, x1, x0, ge` as `9a 80 a0 20`; the edit searches for those bytes in that order ("Not applicable"), while the file holds them reversed (`20 a0 80 9a`) — Qwen3-235B with the listing. (b) Through the data: compiler changes one byte of `csel x0, x3, x2, ne` (`60 10 82 9a`); the model instead swaps two 14-byte texts (aligned/loose) so each case prints the other — gpt-oss-120b, bits only, Solved. (c) Shorter than the compiler: the edit drops the frame-pointer setup (`stp x29, x30, [sp, #-16]!` / `mov x29, sp`) and inserts `cbz x0, 0x400364` jumping to code that already prints error — Solved with 7 bytes where the compiled new version differs in 49 bytes — DeepSeek-V4.1-Flash with the listing.

Caption (verbatim): "Figure 9: Three behaviours seen in the runs, each drawn from one stored run with its real bytes. (a) Byte-order slip: the disassembler prints each instruction as one number, and the edit searches the file for the bytes in that order. (b) Through the data: asked to negate a test, the edit swaps the two texts that the program prints and leaves the instruction as it is. (c) Shorter than the compiler: the edit removes the instruction that sets the frame pointer and puts in its place a test that jumps to code already in the program."

Old behaviour rarely fails alone:

> "The old behaviour often breaks, but rarely alone. The outcome broke the rest occurs in 37 of the 6,000 runs, against 219 for wrong place and 292 for wrong change. The checks assign a run to wrong place or wrong change before they can assign it to broke the rest, so this count is the number of runs whose only failure is in the old behaviour. Supplementary Table S7 counts the tests of the old behaviour on their own: they fail in more than half of the runs that reach the tests. Preserving the rest is therefore rarely the only step that fails, and often one of several."

## Further observations: byte-order slips and how solved runs changed the file
**Covers:** chunk §4.4 "Further observations" through Figure 10

> "Three observations fall outside the three questions. Two concern the form of the edits, and one the output limit."

Byte-order slips:

> "Byte-order slips. Many edits that cannot be applied copy an instruction in the byte order of the listing. Figure 9a draws one such slip, and Table 4 counts them for each model. With the listing, a quarter to nearly two thirds of the not applicable runs of the four models are byte-order slips; DeepSeek-V4.1-Flash and Claude Opus 5.5 have none. With the bits only, the six models together produce 14 slips, against 228" (with the listing — sentence continues past the chunk boundary).

Figure 10 (described in words — no image file supplied): a bar chart of how the solved instruction-task runs changed the file, one row per model × condition (bits only / with listing), split into "the compiler's bytes" (exactly the bytes differing in the compiled new version), "other bytes, fewer", "other bytes, as many or more", and "data only" (no instruction touched; new behaviour via data edits). Numbers inside the bars are runs. Exact values from the chunk:

| model | condition | compiler's bytes | other bytes (fewer / as many or more — as printed) | data only | solved total |
|---|---|---|---|---|---|
| gpt-oss-120b | bits only | 6 | 20 | — (see note) | 26 solved |
| gpt-oss-120b | with listing | 79 / 13 | 19 / 9 | 120 solved (row total) |
| Qwen3-235B | bits only | 1 | 5 | — | 6 solved |
| Qwen3-235B | with listing | 46 | 4 | 54 solved (row total) |
| Nemotron-3 Super | bits only | — | 3 | — | 3 solved |
| Nemotron-3 Super | with listing | 28 | 7 | 39 solved (row total) |
| MiniMax-M3 | bits only | — | 4 / 1 | 1 | 6 solved |
| MiniMax-M3 | with listing | 69 | 17 | 7 | 95 solved (row total) |
| DeepSeek-V4.1-Flash | bits only | 60 | 68 / 21 | 17 | 166 solved |
| DeepSeek-V4.1-Flash | with listing | 165 | 171 | 78 | 416 solved (row total) |
| Claude Opus 5.5 | bits only | 176 | 207 | 33 | 416 solved |
| Claude Opus 5.5 | with listing | 172 | 209 | 42 | 423 solved (row total) |

Note: Figure 10's row layout in the chunk text is ambiguous (bar segments vs. totals); the prose claim it supports is explicit: 20 of gpt-oss-120b's 26 solved bits-only instruction-task runs change no instruction.

Caption (verbatim): "Figure 10: How the solved runs changed the file, on the tasks that edit instructions. The compiler's bytes: the run changes exactly the bytes that differ in the compiled new version. Other bytes: it changes instructions, but a different set of bytes, fewer or not. Data only: it changes no instruction and reaches the new behaviour by editing data."
