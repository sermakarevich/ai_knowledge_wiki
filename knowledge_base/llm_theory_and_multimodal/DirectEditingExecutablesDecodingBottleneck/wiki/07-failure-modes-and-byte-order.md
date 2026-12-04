[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Failure Modes and Byte-Order Slips
**In one sentence:** Some models copy instruction numbers from the disassembler listing in the wrong byte order so their edits cannot be applied, and once decoding is removed as a limit the remaining failures are single-bit encoding details rather than wrong locations.
## Key points
- A disassembler prints each 4-byte instruction as one number most-significant-byte first while the file stores it least-significant-byte first, and a "slip" is an edit that cannot be applied as written but whose replace-sequence is found exactly once after reversing the bytes of each 4-byte word.
- With the listing, slips are common for four models (gpt-oss-120b: 47, Qwen3-235B: 106, Nemotron-3 Super: 23, MiniMax-M3: 52) but zero for DeepSeek-V4.1-Flash and Claude Opus 5.5, versus 4, 9, 0, 1, 0, 0 slips with bits only.
- Reversing the bytes of the edit would solve 65 of the 242 slips, adding about a fifth to Qwen3-235B's solved runs with the listing (23 of its slips reversed re-score as solved), yet the four models stay far below DeepSeek-V4.1-Flash and Claude Opus 5.5 even with this correction.
- Passing edits are not always the compiler's bytes: with the listing, DeepSeek-V4.1-Flash changes fewer bytes than the compiler in 171 of its 416 solved runs, and Claude Opus 5.5 does so in 209 of 423 with the listing and 207 of 416 with bits only.
- Solved counts depend on output budget for two models: DeepSeek-V4.1-Flash with bits only solves 102 runs within 20,000 tokens but 238 within 60,000, while with the listing it solves nearly all runs within 20,000; MiniMax-M3 with the listing also gains between 20,000 and 60,000.
- Claude Opus 5.5 shows little decoding bottleneck (491 of 500 solved bits-only, 498 of 500 with listing, shortest output, no cut runs, finishes every run within 5,561 tokens) and its 11 of 1,000 failures are never wrong-place edits but encoding details: one-bit condition/register differences or a 12-vs-13 nop run length.
- Control runs confirm the I5 one-bit failure is about decoding, not digits or luck: hexadecimal-only input still fails the same way (194 of 200 solved vs 191 bits and 200 listing, all 6 unsolved in I5 with signed condition), and 5 repeats on the 10 I5 bits-only runs solve only 17 of 60 calls with 43 keeping the signed condition.
---
## Table 4: byte-order slips
**Covers:** Table 4 and surrounding definition (p. 16)

> "Table 4: Byte-order slips. A disassembler prints each 4-byte instruction as one number, most significant byte first, while the file stores the same instruction least significant byte first. Slips counts the edits that cannot be applied as written but whose sequence to replace is found exactly once in the file after reversing the bytes of each 4-byte word. Solved if reversed re-scores those edits with both sequences reversed."

| Model | Bits only: not applicable | Bits only: slips | With listing: not applicable | With listing: slips | Solved if reversed |
|---|---|---|---|---|---|
| gpt-oss-120b | 239 | 4 | 187 | 47 | 7 |
| Qwen3-235B | 255 | 9 | 205 | 106 | 23 |
| Nemotron-3 Super | 12 | 0 | 40 | 23 | 11 |
| MiniMax-M3 | 15 | 1 | 84 | 52 | 24 |
| DeepSeek-V4.1-Flash | 5 | 0 | 4 | 0 | 0 |
| Claude Opus 5.5 | 1 | 0 | 0 | 0 | 0 |

- "with the listing. Reversing the bytes of the edit would solve 65 of the 242 slips."
- "For Qwen3-235B, the reversed slips would add about a fifth to its solved runs with the listing."
- "Even with this correction, the four models stay far below DeepSeek-V4.1-Flash and Claude Opus 5.5."

## Solved edits vs the compiler's bytes (Figure 10, Figure 9c)
**Covers:** Figure 10 classification and Figure 9c example (pp. 16–17)

- "Edits that pass the tests are not always the compiler's edit. Figure 10 classifies the solved runs on instruction tasks by the bytes they change."
- "With the listing, most solved runs of the four models change exactly the bytes of the compiler."
- "DeepSeek-V4.1-Flash often does not: in 171 of its 416 solved runs with the listing it changes fewer bytes than the compiler does."
- "Claude Opus 5.5 does so in about half of its solved runs: 209 of 423 with the listing and 207 of 416 with the bits only."
- "Figure 9c shows one such edit, which removes the instruction that sets the frame pointer and puts a test that jumps to code already in the program."
- No figure image was supplied in the chunk for Figure 10 / Figure 9c, so no embed is included.

## Output budget and cut runs (Figure 11)
**Covers:** Figure 11 and output-limit analysis (p. 17)

> "Figure 11: Runs solved as the output budget grows: for each number of output tokens, the share of runs whose answer was complete and correct within that budget. Each run had one attempt and up to 60,000 tokens, so a run counts as solved at a smaller budget when its complete answer fits within it. A dashed line marks the point where the provider stops a model before 60,000 tokens."

Figure description (no image file supplied in chunk, so described in words): x-axis is output tokens available to the model in thousands (0 to 60, panels per model for bits-only and with-listing); y-axis is runs solved in percent (0–100); curves show cumulative solved share as budget grows.

- "For DeepSeek-V4.1-Flash and MiniMax-M3, the runs solved depend on the output limit."
- "DeepSeek-V4.1-Flash with the bits only solves 102 runs within 20,000 tokens and 238 within 60,000, so its result depends on the limit; with the listing it solves nearly all runs within 20,000."
- "MiniMax-M3 with the listing also gains between 20,000 and 60,000 tokens."
- "Every cut run of Nemotron-3 Super ends at 32,768 tokens, the limit that its provider sets and that Section S1 of the supplementary material records."
- "On that same limit MiniMax-M3 solves more runs than Nemotron-3 Super, with the bits only and with the listing."
- "Claude Opus 5.5 finishes every run within 5,561 output tokens, so its result does not depend on the limit."

## One model with little decoding bottleneck (§4.5, Figure 12)
**Covers:** §4.5, Figure 12 one-bit example (pp. 17–18)

- "In Table 2, Claude Opus 5.5 stands apart: it solves 491 of 500 runs with the bits only and 498 of 500 with the listing, its output is the shortest of all models, and none of its runs is cut."
- "Only 11 of its 1,000 runs are unsolved. They share a shape, and the shape shows where the difficulty lies once decoding is not the limit."
- "Ten of the 11 runs reach the tests and fail as wrong change: the edit changes the right region, and a test of the new behaviour fails."
- "In each of the ten, the edited code differs from the compiled new version in one bit."
- "Eight of them are in family I5, which asks the program to also reject arguments below a lower bound. All eight are runs with the bits only at levels A and B, the two levels without code; at levels C to E, and with the listing at every level, the same tasks are solved."
- "Figure 12 shows one of the eight. The edit writes the subtraction and the comparison that the compiler writes, but keeps the conditional set of the original program, which compares with sign (gt). The range test needs the comparison without sign (hi), and the two encodings differ in one bit."
- "The other two of the ten are the runs of task D5_02 at levels C and E with the listing. There, the conditional compare names register x0 where the compiler names x1, again one bit."
- "The eleventh run gives an edit that cannot be applied. Its sequence to replace starts with a run of 12 identical nop instructions, where the file holds 13. Placed where it was meant to go, the same replacement solves the task."
- "None of the 11 failures is in the wrong place, and none breaks the rest of the program. What fails is a detail of the encoding that the bytes next to the edit do not show: the sign of a comparison, one register field among several, or the length of a repeated run."

Figure 12 comparison from the chunk (task I5_01 at level A, Opus 5.5 bits-only; byte 713 differs in one bit):

| | the compiler | Opus 5.5 |
|---|---|---|
| | `sub x0, x0, #0x10` | `sub x0, x0, #0x10` |
| | `cmp x0, #0x31` | `cmp x0, #0x31` |
| | `cset w0, hi` | `cset w0, gt` |
| byte 713, in bits | `1001 0111` | `1101 0111` |

> "Figure 12: One bit short. Claude Opus 5.5 with the bits only, task I5_01 at level A: the edit writes the new test with the compiler's instructions, but keeps the signed condition of the original program in the last one. Byte 713 differs from the compiled new version in one bit. Eight of the 11 failures of this model have this form."

## Control runs: hex input and repeats (Table 5)
**Covers:** Table 5 two control sets, Claude Opus 5.5 levels A/B (p. 18)

> "Table 5: Two sets of control runs for Claude Opus 5.5 at levels A and B, outside the 6,000 runs of the study. (a) The 200 runs on the 100 tasks, by the form of the executable in the prompt; tokens are means over the 200 runs. (b) Family I5 with the bits only: calls solved out of 6 for each task and level, the run of the study and 5 repeated calls of the same prompt."

(a) Executable form, solved of 100 tasks:

| Executable given as | Level A solved | Level B solved | Output tokens/run | Input tokens/run |
|---|---|---|---|---|
| Bits only | 94 | 97 | 1,442 | 6,661 |
| Hexadecimal only | 96 | 98 | 1,129 | 3,952 |
| Bits and listing | 100 | 100 | 1,059 | 10,602 |

(b) Family I5 bits-only, solved of 6 calls:

| Task | Level A | Level B |
|---|---|---|
| I5_01 | 0 | 1 |
| I5_02 | 1 | 6 |
| I5_03 | 1 | 3 |
| I5_04 | 1 | 2 |
| I5_05 | 1 | 1 |
| All five, of 30 | 4 | 13 |

- "Two sets of control runs, outside the 6,000 runs of the study, ask whether the eight failures in family I5 depend on the bit form of the input or on the single attempt. Both use Claude Opus 5.5 with the settings of Section 3.6, at levels A and B, and were run on 24 November 2026."
- "The first set repeats, on all 100 tasks, the 200 runs with the bits only at levels A and B, with the executable written as pairs of hexadecimal digits."
- "This form lies between the two of the study: each byte takes two characters instead of eight, and nothing is decoded into instructions."
- "With it the model solves 194 of the 200 runs, against 191 with the bits and 200 with the listing, and it uses fewer output tokens than with the bits."
- "The six unsolved runs are all in family I5, and all six write the signed condition of Figure 12."
- "For this model, then, the failure does not depend on the binary digits: it stays when the bytes are given in hexadecimal and disappears when the listing shows the instructions."
- "The second set calls the model five more times on each of the ten runs of family I5 with the bits only at levels A and B, with the prompt of the study. With the run of the study, each task and level has six calls."
- "Of the 60 calls, 17 are solved. All 43 unsolved calls keep the signed condition, and in 31 of them it is the only bit that differs from the compiled new version."
- "The result of a single task changes between calls: eight of the ten pairs of task and level have solved and unsolved calls. The five repeated rounds of ten calls solve between 1 and 5, so the 2 of 10 of the study lies within their spread."

## Practice and a method for direct editing (§5–§5.1)
**Covers:** §5 discussion opening and §5.1 practice/method (p. 18)

- "The results answer the three questions for these executables and models. This section asks what they mean for practice and how they become a method, what they imply for larger executables, and what limits them."
- "The results bear first on patching without source. Four elements of a method for direct editing also follow from them: the disassembler listing first, a byte-order check, edits measured against the compiler's bytes, and an output limit set high enough. Each is stated below with the result that suggests it."
- "Patching without source. Where the source is missing or the build cannot be reproduced, a model can produce a candidate patch for an executable. In Table 2, DeepSeek-V4.1-Flash and Claude Opus 5.5 solve nearly all their runs with the listing and the other four models fewer than two fifths; Claude Opus 5.5 also solves nearly all its runs with the bits only. The choice of model matters. Binary rewriting tools already work in this setting [1]."
