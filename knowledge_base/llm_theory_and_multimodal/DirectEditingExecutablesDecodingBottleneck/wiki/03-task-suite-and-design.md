[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Task Suite Design and Table 1: The 20 Task Families
**In one sentence:** The study builds 100 small AArch64 executables from 20 task families (6 value-change, 7 decision-change, 7 insert-logic) plus a fixed prompt design with 5 source levels × 2 listing states, using one worked example (D2_04) to show the decoding bottleneck.
## Key points
- 20 task families × 5 tasks each = 100 tasks; every task in a family applies the same kind of change with different names and constants.
- 6 "Change a value" families (V1–V6, 30 tasks), 7 "Change a decision" families (D1–D7, 35 tasks), and 7 "Insert new logic" families (I1–I7, 35 tasks).
- The reference fix changes only data bytes in 2 families (V3, V5) and instruction bytes in the other 18; fix sizes range from 1 byte (D2, D3, D6, D7) up to 49 bytes (I1).
- Each task has two C programs of 10–15 lines plus a shared 28-line runtime (rt.c); executables are AArch64 Linux, GCC 12.2.0, `-O1 -static -nostdlib -ffreestanding -fno-inline -falign-functions=64`, stripped, ranging 1,480–1,592 bytes with mean 1,526.
- `-falign-functions=64` starts every function at a multiple of 64 bytes, so functions are followed by NOP padding; with no C library the executables carry no library code.
- The executable is given as bits (8 binary digits per byte, file order, most significant digit first, one space between bytes); a 1,526-byte file takes about 13,700 characters (9 per byte).
- Five source-information levels (A: none, B: headers, C: older source, D: main.c as compiled, E: diff of desired change) × two listing states (bits only / plus objdump listing) give 10 conditions per task.
- Worked example D2_04 at level A: the same model (DeepSeek-V4.1-Flash) solves it after 49,516 output tokens with bits only versus 3,730 tokens with the listing (13× fewer), first finding the three target instructions 82% into the bits-only output.
---
## Table 1: the 20 task families
**Covers:** Section 5 / Table 1: The 20 task families, 5 tasks each

Every task of a family applies the same kind of change with different names and constants. "Edit lands in" says whether the reference solution changes only data bytes or also instruction bytes; "Bytes" is the number of bytes it changes.

| ID | Family | Source before | Source after | Edit lands in | Bytes |
|----|--------|---------------|--------------|---------------|-------|
| Change a value (6 families, 30 tasks) | | | | | |
| V1 | Threshold constant | `return 56;` | `return 84;` | instructions | 2 |
| V2 | Multiplier | `n * 24 + 11` | `n * 59 + 11` | instructions | 13–25 |
| V3 | Text constant | `"door shut"` | `"door ajar"` | data | 4–5 |
| V4 | Exit status | `n > 62 ? 8 : 0` | `n > 62 ? 26 : 0` | instructions | 2–7 |
| V5 | Table entry | `{..., 777, 692}` | `{..., 777, 518}` | data | 1–2 |
| V6 | Loop count | `i < 8` | `i < 16` | instructions | 4–29 |
| Change a decision (7 families, 35 tasks) | | | | | |
| D1 | Swapped texts | `? "plain" : "triple"` | `? "triple" : "plain"` | data | 6–12 |
| D2 | Smaller to larger | `a < b ? a : b` | `a > b ? a : b` | instructions | 1 |
| D3 | Inclusive to strict bound | `n >= 20` | `n > 20` | instructions | 1 |
| D4 | Reversed test | `n > 40` | `n < 40` | instructions | 2 |
| D5 | Both to either | `a > 30 && b > 30` | `a > 30 \|\| b > 30` | instructions | 2 |
| D6 | Strict to inclusive bound | `a > b` | `a >= b` | instructions | 1 |
| D7 | Negated multiple test | `n % 11 == 0` | `n % 11 != 0` | instructions | 1 |
| Insert new logic (7 families, 35 tasks) | | | | | |
| I1 | Guard against zero | `2125 / n` | `if (n == 0) fail; 2125 / n` | instructions | 49 |
| I2 | Upper clamp | `r = n * n` | `r > 4095 ? 4095 : r` | instructions | 17 |
| I3 | Lower clamp at zero | `r = n - 28` | `r < 0 ? 0 : r` | instructions | 10 |
| I4 | Conditional discount | `r = n * 20` | `if (n > 9) r -= 119` | instructions | 17–18 |
| I5 | Second range check | `n > 65` | `n > 65 \|\| n < 16` | instructions | 16–17 |
| I6 | Absolute difference | `a - b` | `a > b ? a - b : b - a` | instructions | 17 |
| I7 | Rounding up | `n / 6` | `(n + 5) / 6` | instructions | 5–29 |

## Executables (§3.2)
**Covers:** Section 3.2 Executables

- Each task has two C programs of 10 to 15 lines, the original and the modified one.
- Both call a runtime of 28 lines (rt.c) holding start-up code, a system call to write, and three small helper functions.
- Built for AArch64 Linux with GCC 12.2.0 in a container, with flags `-O1 -static -nostdlib -ffreestanding -fno-inline -falign-functions=64`, among others, then stripped of symbol names.
- The last flag starts every function at a multiple of 64 bytes, so a function is followed by padding of no-operation instructions up to the next multiple of 64 bytes.
- Without a C library the executables carry no library code.
- The 100 executables are between 1,480 and 1,592 bytes, with a mean of 1,526: "small enough that a prompt holds the whole file as bits and large enough that the instruction to change sits among bytes that are not instructions, such as headers and constants."

## Prompt and conditions (§3.3)
**Covers:** Section 3.3 Prompt and conditions

- Each run sends one user message, with no system message and no tools; the prompt text is the same for every model.
- Message order: short format description (AArch64 Linux, little endian, statically linked, no C library, no symbol names, result of edits executed as is); change request in one or two sentences; source information if the level has any; disassembler listing if the condition has it; executable as bits; answer format.
- Bits format: 8 binary digits per byte, file order, most significant digit first, one space between bytes; "without the listing, every instruction must be located as a pattern of binary digits."
- Five source levels (panel (b) of Figure 1 labels A to E):
  - A, no source information.
  - B, header files: declarations of runtime and program with no bodies; a one-line comment beside each declaration says what the function returns; in 22 of the 35 insert-logic tasks it states the computation with its constant (e.g. 2125 divided by n).
  - C, an older version of the source file; not the version that produced the executable, and in 65 of the 100 tasks it differs from main.c on a line the requested change also touches.
  - D, the source file main.c as compiled into the executable.
  - E, the desired change as a diff against main.c; the rest of the source is not given.
- The listing is objdump output pasted as text: section table, disassembly of code, dump of read-only data; no symbol names (executable has none, task name replaced by `prog`); each 4-byte instruction printed as one hex number, most significant byte first, while the file stores it least significant byte first — "This difference matters for the byte-order slips of Section 4.4."
- Five levels × two listing states = 10 conditions per task (five bits-only, five with listing); levels serve RQ1 as one factor, the listing serves RQ1 as second factor and RQ3 because it adds instructions, addresses and sections as readable text without changing the executable.

## Figure 3: the decoding bottleneck in one task (D2_04, level A)
**Covers:** Figure 3 panels a–c

No figure image embed was present in the chunk, so the figure is described in words:

- Panel (a) "One task": change request "Use the smaller number, not the larger." Source change `a > b` → `a < b`; the three deciding instructions are `cmp x1, x0`, `csel x0, x1, x0, ge`, `ret` (bytes `00111111 00000000 00000000 11101011`, `00100000 10100000 10000000 10011010`, `11000000 00000011 01011111 11010110`); the fix is one byte, three of its bits. A byte-map strip of all 1,544 bytes left-to-right (one column per byte, dark = 1) marks header, code, data, and tables regions.
- Panel (b) "Two prompts": BITS ONLY shows all 1,544 bytes as bits (`01111111 01000101 01001100 …`) with no markers, level A (no source info), 6,475 input tokens; WITH THE LISTING adds three listing lines (`4002c0: eb00003f cmp x1, x0`; `4002c4: 9a80a020 csel x0, x1, x0, ge`; `4002c8: d65f03c0 ret`), 9,872 input tokens. Both are text-in, text-out with no tools.
- Panel (c) "What the output is spent on" (x-axis 0–60,000 output tokens; one attempt, 60,000 limit; only 109 tokens are the answer): BITS ONLY solves after 49,516 tokens with the three instructions first appearing 82% into the text, verbatim quote "Aha after NOPs there is `00111111 00000000 00000000 11101011` = 3f 00 00 eb."; WITH THE LISTING solves after 3,730 tokens (13 times fewer), verbatim quote "Could change csel condition? We want min."
