# 5 Table 1: The 20 task

5
Table 1: The 20 task families, 5 tasks each. Every task of a family applies the same kind of change with different names and
constants. Edit lands in says whether the reference solution changes only data bytes or also instruction bytes; Bytes is the
number of bytes it changes.
        ID Family                     Source before              Source after                  Edit lands in Bytes
        Change a value (6 families, 30 tasks)
        V1 Threshold constant          return 56;                return 84;                    instructions   2
        V2 Multiplier                  n * 24 + 11               n * 59 + 11                   instructions   13–25
        V3 Text constant               "door shut"               "door ajar"                   data           4–5
        V4 Exit status                 n > 62 ? 8 : 0            n > 62 ? 26 : 0               instructions   2–7
        V5 Table entry                 {..., 777, 692}           {..., 777, 518}               data           1–2
        V6 Loop count                  i < 8                     i < 16                        instructions   4–29
        Change a decision (7 families, 35 tasks)
        D1 Swapped texts               ? "plain" : "triple"      ? "triple" : "plain"          data           6–12
        D2 Smaller to larger           a < b ? a : b             a > b ? a : b                 instructions   1
        D3 Inclusive to strict bound n >= 20                     n > 20                        instructions   1
        D4 Reversed test               n > 40                    n < 40                        instructions   2
        D5 Both to either              a > 30 && b > 30          a > 30 || b > 30              instructions   2
        D6 Strict to inclusive bound a > b                       a >= b                        instructions   1
        D7 Negated multiple test       n % 11 == 0               n % 11 != 0                   instructions   1
        Insert new logic (7 families, 35 tasks)
        I1 Guard against zero           2125 / n                 if (n == 0) fail; 2125 / n    instructions   49
        I2 Upper clamp                  r = n * n                r > 4095 ? 4095 : r           instructions   17
        I3 Lower clamp at zero          r = n - 28               r < 0 ? 0 : r                 instructions   10
        I4 Conditional discount         r = n * 20               if (n > 9) r -= 119           instructions   17–18
        I5 Second range check           n > 65                   n > 65 || n < 16              instructions   16–17
        I6 Absolute difference          a - b                    a > b ? a - b : b - a         instructions   17
        I7 Rounding up                  n / 6                    (n + 5) / 6                   instructions   5–29

3.2. Executables
     Each task has two C programs of 10 to 15 lines, the original and the modified one. Both call a runtime
of 28 lines (rt.c) that holds the start-up code, a system call to write, and three small helper functions.
The executables are built for AArch64 Linux with GCC 12.2.0 in a container, with the flags -O1 -static
-nostdlib -ffreestanding -fno-inline -falign-functions=64, among others, and then stripped of
symbol names. The last flag starts every function at a multiple of 64 bytes, so a function is followed by
padding made of no-operation instructions up to the next multiple of 64 bytes. Without a C library the
executables carry no library code.
     The 100 executables are between 1,480 and 1,592 bytes, with a mean of 1,526. The size is a design
choice. It is small enough that a prompt holds the whole file as bits and large enough that the instruction
to change sits among bytes that are not instructions, such as headers and constants. Figure 3 shows what
this means for one task. The requested change depends on three instructions, and the fix is one byte (panel
a). With the bits only, nothing in the prompt marks those instructions among the rest of the file; with the
listing, each one is named (panel b). The same model solves the task in both cases, but with the bits only it
produces far more output before it answers (panel c). That difference is what the decoding bottleneck costs
in this task.

3.3. Prompt and conditions
     The executable reaches the model in a prompt, and the conditions of the study are variations of that
prompt. Each run sends one user message, with no system message and no tools. The message holds, in
this order: a short description of the format (AArch64 Linux, little endian, statically linked, no C library,
no symbol names, and the statement that the result of the edits is executed as is); the change request in one
or two sentences; the source information, if the level has any; the disassembler listing, if the condition has
it; the executable as bits; and the answer format. The prompt of a run is the same text for every model.
     The executable is given as bits: 8 binary digits per byte, in file order, most significant digit first, with
one space between bytes. Bits are the lowest-level form of the file: without the listing, every instruction
                                                             6
a One task

  CHANGE REQUEST                                                    EXECUTABLE                                                               all 1,544 bytes, left to right; one column per byte, dark = 1

  Use the smaller number,                                                                  header                            code                               data                    tables
  not the larger.
                                                 compiler

  source           a > b         a < b
                                                                                cmp x1, x0                                   00111111 00000000 00000000 11101011
  executable       10100000      11010000                                       csel x0, x1, x0, ge                          00100000 10100000 10000000 10011010
                                                                                ret                                          11000000 00000011 01011111 11010110
  one byte, three of its bits

b Two prompts                                                                                              c What the output is spent on                           working text            the answer
                                                                                                                                                             in output tokens; one attempt, limit of 60,000

           BITS ONLY                                                                                                BITS ONLY

                                                                                                                       the three instructions ﬁrst appear, 82% into the text
  01111111 01000101 01001100 …
                                                                                                                                                                        49,516 tokens
  All 1,544 bytes as bits, with no markers.
                                                                                                            0            20,000              40,000         60,000      solved; 109 are the answer
  No source information (level A).

                                                                             text in, text out; no tools
                                                                                                             "Aha after NOPs there is `00111111 00000000 00000000 11101011`

                                                            Language model
                                6,475 input tokens                                                           = 3f 00 00 eb."

           WITH THE LISTING                                                                                         WITH THE LISTING

  The same prompt, plus this listing:
                                                                                                                                                                        3,730 tokens
  4002c0: eb00003f cmp x1, x0
                                                                                                            0            20,000              40,000         60,000      solved; 109 are the answer
  4002c4: 9a80a020 csel x0, x1, x0, ge
                                                                                                                                                                        13 times fewer tokens
  4002c8: d65f03c0 ret
                                                                                                             "Could change csel condition? We want min."
                                9,872 input tokens

Figure 3: The decoding bottleneck in one task of the study, D2_04 at level A. (a) The requested change and the three
instructions that decide it; the fix is one byte. (b) With the bits only, the three instructions sit unmarked among 1,544 bytes;
with the listing, each one is named. (c) Output tokens of the same model, DeepSeek-V4.1-Flash, in one attempt: with the bits
only the task is solved after 49,516 tokens, and the three instructions first appear 82% into the text; with the listing it is solved
after 3,730. The quoted lines are verbatim from the stored output.

must be located as a pattern of binary digits. A file of 1,526 bytes takes about 13,700 characters (9 per
byte).
   The source information has five levels, which panel (b) of Figure 1 labels A to E:
    • A, no source information.
    • B, the header files: the declarations of the runtime and of the program, with no function bodies. A
      one-line comment beside each declaration says what the function returns; in 22 of the 35 insert logic
      tasks it states the computation with its constant (for example, 2125 divided by n).
    • C, an older version of the source file. It is not the version that produced the executable, and in 65 of
      the 100 tasks it differs from main.c on a line that the requested change also touches.
    • D, the source file main.c as compiled into the executable.
    • E, the desired change as a diff against main.c. The rest of the source is not given.
   The disassembler listing is the output of objdump on the executable, pasted as text: the section table,
the disassembly of the code and a dump of the read-only data. The listing has no symbol names, because
                                                                                                                7
the executable has none, and the task name is replaced by prog. It prints each 4-byte instruction as one
hexadecimal number, most significant byte first, while the file stores the same instruction least significant
byte first. This difference matters for the byte-order slips of Section 4.4.
    Five levels and two states of the listing give 10 conditions per task: five with the bits only, one for each
level, and five with the listing. Levels serve RQ1 as one factor. The listing serves RQ1 as the second factor,
and serves RQ3 because it adds the instructions, their addresses and the sections as readable text without
changing the executable.
