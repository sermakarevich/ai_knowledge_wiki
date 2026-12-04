# Do Language Models Still Need the Compiler? Direct Editing of Executables and the Decoding Bottleneck
Source: https://arxiv.org/pdf/2611.35246
Kind: pdf
Fetched: 2026-12-04T06:53:00.560533+00:00
Tool: pdftotext

                                             Do Language Models Still Need the Compiler?
                                             Direct Editing of Executables and the Decoding Bottleneck
                                             Camilo Chacón Sartori
                                             Apeiron Intelligence, Spain   ·   camilo.chacon@apeironagents.tech

                                             Context: Software must sometimes be changed without its source code, which is lost, cannot be rebuilt
                                             or belongs to a third party. Maintenance then means patching the executable, and a language model could
                                             make that edit itself.




arXiv:2611.35246v1 [cs.SE] 25 Nov 2026
                                             Objectives: To measure how often language models change the behaviour of a small executable by editing
                                             its bits, with and without source code and a disassembler listing, and where failed runs fail.
                                             Methods: Six models receive an AArch64 executable of about 1.5 kilobytes, written as bits, and a short
                                             change request. Each answers once, without tools and under an output limit, with edits on the bits; hidden
                                             tests run the edited file. Over 100 tasks and 6,000 runs, the prompt varies in source information and in
                                             whether it adds a disassembler listing.
                                             Results: With the bits only, the models solve 5 to 98 percent. The listing raises the runs solved for five
                                             models (McNemar, adjusted p < 0.001) and takes DeepSeek-V4.1-Flash from 48 to 98 percent; the other
                                             four solve at most 38 percent with it. Claude Opus 5.5 solves 98 percent with the bits only, and ten of its
                                             11 failures are one bit off the compiled change. The pattern holds with no source code. Source information
                                             changes the result for two models, both with the bits only. With the bits only, five models solve data edits
                                             far more often than instruction edits.
                                             Conclusion: Whether a model still needs the compiler depends on the model: one edits these executables
                                             with the bits alone, one needs only a disassembler, and four fail most runs even with it. Two bottlenecks
                                             appear: decoding the bits into instructions and producing a correct edit once they are given. For patching
                                             without source, a disassembler should run before the model. Tasks, scoring and runs are released.

                                             Keywords: large language models, software maintenance, binary patching, executable editing, machine
                                             code, empirical study.



                                                                                                                                        Tasks, runs and code
                                                                                                                    https://doi.org/10.5281/zenodo.24449739




                                         1. Introduction

                                            Programs are usually changed through their source code. A developer edits the source and a compiler
                                         produces the new executable. Sometimes the executable is all that exists: the source is lost, the build
                                         cannot be reproduced, or the program comes from a third party. Changing a program without its source
                                         code is the subject of binary rewriting [1]. Patching then works on the executable itself, for instance by
                                         decompiling it, patching the decompiled code and recompiling it [2]. This paper asks a question of software
                                         understanding and reengineering at the level of the executable: can a language model change a compiled
                                         program by editing its bytes, with no compiler in the loop?
                                            This study tests that case, which we call direct editing. Figure 1 shows the design on one toy task. The
                                         model receives a small executable written out as bits, 8 per byte, and a request of one or two sentences for
                                         a change in behaviour. No tools are available. The answer is a list of search-and-replace edits on the bits,


                                                                                                  1
and hidden tests run the edited file as it is. We evaluate six models on 100 tasks in 20 families, which gives
6,000 runs.
    The prompt varies in two ways. The first is how much of the source code it includes, in five levels from
none to the exact change. The second is whether it includes a disassembler listing, which shows the same
bytes as instructions with their addresses and the sections of the file. We say with the listing for the runs
whose prompt includes it and with the bits only for the runs whose prompt does not, at any level of source
information. Each run is scored by the four checks of Section 3.5, applied in order, and a failed test is
attributed to locating the code, writing the new instruction, or preserving the rest of the program. The
three research questions of Section 3 concern source information and the listing, the kind of change, and the
step at which a run fails.
    For five of the six models the listing raises the runs solved, and one of them, DeepSeek-V4.1-Flash, solves
nearly all its runs with it. The results separate two bottlenecks. The first, which we call the decoding
bottleneck, is turning the bits into instructions. We measure it by the gain from the listing: the runs that
fail with the bits only and are solved with the listing. The listing also changes the form in which the bytes
are shown, so this gain includes that change, a limit of the design that Section 5.4 states. The second
bottleneck is producing a complete, applicable and correct edit once the instructions are given. We read it
in the runs that stay unsolved with the listing: most of them fail before the tests, by reaching the output
limit or by giving an edit that cannot be applied. The sixth model, Claude Opus 5.5, solves 491 of 500 runs
with the bits only, and its few failures sit in single bits of an encoding.
    The contributions are the following.
   • An evaluation design for direct editing of executables: tasks with hidden tests, executables given as
     bits, five levels of source information, a disassembler listing as a second factor, and a scoring procedure
     that names the step at which a run fails. The 100 tasks, the 6,000 stored runs and the scripts are
     available in the artefact that Section 3.8 describes.
   • A measurement of six models on 100 tasks that separates the effect of the listing, which five models
     gain, from the effect of source information, which changes the runs solved for two models, in both
     cases with the bits only.

   • A characterisation of the decoding bottleneck, with its cost in output tokens, and of the second
     bottleneck: producing a complete, applicable and correct edit once the instructions are given.
   • An account of where runs fail, by kind of change and by step, including the byte-order slip, an edit
     that copies an instruction in the byte order of the listing, the reverse of the file’s, and the edits that
     are shorter than the compiler’s.

   • An account, in Sections 4.5 and 5.2, of the failures of the one model that solves nearly all runs with
     the bits only, and the kinds of task they suggest for a harder evaluation.
   • Implications for practice, scale and method, which Section 5 states as implications of these results and
     not as tested claims.


2. Background and related work

    In this section we explain how an executable encodes its instructions, which sets what a direct edit must
get right; we review how existing tools change a program without its source, which shows the step that
direct editing gives to a language model; and we place our study among prior work on language models
below the source code.




                                                       2
a The task

  CHANGE REQUEST                                                     EXECUTABLE                                                                      all 12,288 bits; dark = 1

  Raise the limit from 10 to 20.                                                                                                                                        header


  SOURCE CODE (C)
                                                  compiler                                                                                                              code
  int limit(void) { return 10; }                                     01000000 00000001 10000000 01010010

  if (n > limit()) {
                                                                                                                                                                        data
      rt_puts("too big"); return 1;                                  The instruction that returns 10. The value
                                                                     sits in the underlined bytes, shifted:
  }
                                                                     00001010 never appears.                                                                            tables
  rt_putn(n * 2);




b The prompt

      CHANGE REQUEST                   always          SOURCE INFORMATION                        one of ﬁve levels          DISASSEMBLER LISTING           off or on

      Raise the limit from 10 to 20.
                                                        A     none                no source information                     4002c0: 52800140 mov w0, #0xa // #10

                                                                                                                            The same bits, already translated to
                                                        B     headers             int limit(void);
                                                                                                                            instructions.
      EXECUTABLE AS BITS               always
                                                        C     older source        an earlier version
                   01111111 01000101 …                                                                                                                     A   B   C   D   E
                                                        D     source ﬁle          the ﬁle as compiled
                                                                                                                       10 conditions          no listing
      All 1,536 bytes, with no markers.                 E     diff                -return 10; +return 20;              per task                  listing




                                                   Language model                text in, text out; no tools; one attempt


c The answer and its score                      answer

  EDIT ON THE BITS                search and replace                                                                 HIDDEN TESTS

                                                                                                                     new behaviour
  old 01000000 00000001 10000000 01010010                   applied to
                                                             the ﬁle                                      run        ./prog 15        30                           Solved
  new 10000000 00000010 10000000 01010010                                                                            ./prog 20        40
                                                                           Edited executable                                                                   every hidden
                                                                                                                     old behaviour                              test passes
  Four bits change: the instruction now returns                            Run as is: nothing is
                                                                                                                     ./prog 21        too big
  20. The ﬁle keeps its length.                                            compiled.
                                                                                                                     ./prog 5         10



Figure 1: The design of the study on one toy task. (a) A change request, the C source and the compiled executable, drawn
with one mark per 1-bit; the instruction that holds the constant is highlighted. (b) The prompt: the change request and the
executable as bits are always given, the source information takes one of five levels, A to E, and the disassembler listing is absent
or pasted as text, which gives 10 conditions per task. (c) The model answers with search-and-replace edits on the bits, and a
run is solved when the edited file passes every hidden test.


2.1. Executables and their encoding
    An executable holds the machine code of a program together with headers, constants and texts, grouped
in sections that the operating system loads into memory. On AArch64, the architecture of this study, every
instruction is a 32-bit word, and the file stores it with its least significant byte first. The word packs several
fields, such as the operation, the registers, an immediate value or a condition. A change to one field changes
a few bits of the word and leaves the others as they are. The conditional set that compares with sign (gt)
and the one that compares without sign (hi), for instance, differ in one bit, a difference that Section 4.5
meets in the failures of one model.
    A disassembler such as objdump reads the sections and prints each instruction as text, with its address

                                                                                       3
                                           the model reads             the model writes


                                                            SOURCE CODE


                                                                                                       Ma et al. [5]
                                                     DECOMPILED PSEUDOCODE                             generates source code
            Abdollahi et al. [7]
  traces the execution of source
                                                              ASSEMBLY                                 Vallecillos-Ruiz et al. [6]
                                                                                                       repairs source code
               Shang et al. [8]
     analyses decompiled code                               MACHINE CODE                               Dai et al. [2]
                                                                                                       patches decompiled code
                                                            This study
                                                            reads and writes
                    Li et al. [9]
    detects patches in assembly                                                                        Cummins et al. [12]
                                                                                                       optimises IR and assembly


                Tan et al. [10]
turns assembly back into source



                 Cui et al. [11]
translates pseudocode to source


                                               towards the centre: closer to the machine


   Figure 2: Where models work on programs. Each ring is a level of program representation, with the machine code at the
   centre. Each prior work sits on the lowest level its model handles directly: on the left when the model reads at that level, on
   the right when it writes at it. In the nine works shown, the final bytes come from a compiler or an assembler, or no bytes are
   written. In this study the model reads and writes the machine code itself.


   and its word in hexadecimal. It prints the word with its most significant byte first, the reverse of the order
   in the file. Half of the runs of this study receive this output as the disassembler listing, a condition that
   Section 3.3 defines.

   2.2. Changing a program without its source
      Binary rewriting changes an executable when its source code is not available, for instrumentation, hard-
   ening or patching [1]. Most static rewriters first recover the control flow of the program, because moving
   an instruction changes the targets of the jumps that reach it. E9Patch avoids that step on x86-64: it leaves
   the other instructions in place and inserts jumps to new code, called trampolines [3]. A comparison of ten
   x86-64 rewriters on 3,344 binaries measures which inputs each tool can rewrite and whether the rewritten
   programs keep working [4]. Scribe patches a binary by recompiling its patched decompiled code [2]. In all of
   these tools, an algorithm encodes the new instructions. Direct editing gives that step to a language model.

   2.3. Language models below the source code
       Figure 2 places prior work by the lowest level of program representation that its model reads or writes.
   Empirical studies at the level of source code evaluate code generation [5], program repair [6] and the simu-
   lation of code execution [7].
       Below the source code, most work reads. Shang et al. [8] evaluate models on binary code understanding,
   and BinMetric gathers six binary analysis tasks, among them decompilation and the generation of assembly
   instructions, into one benchmark [13]. ReSym recovers the names and types of variables and data structures
                                                                   4
from stripped binaries [14]. Li et al. [9] detect security patches in binaries, and Nova is a generative language
model for assembly code [15]. LLM4Decompile turns assembly back into source code [10], and PCodeTrans
translates decompiled pseudocode into source code [11].
   Some work writes below the source code. LLM Compiler optimises intermediate representation and
assembly [12], and SuperCoder asks models for assembly programs that run faster than the output of an
optimising compiler [16]. An assembler then turns that text into bytes.
   A separate line of work trains models on bytes. bGPT predicts the next byte and is evaluated, among
other tasks, on simulating CPU operations and converting music files between formats [17]. The Large Byte
Model extends a language model with a byte vocabulary and answers questions about malware executables
from their raw bytes, such as the malware family and the architecture [18]. Both read bytes, and neither
writes an edited executable. None of the works found for this study has a language model edit the bytes of
an executable itself, which is the setting this study measures.

3. Study design

   The study asks three research questions about a model that edits an executable directly, with no compiler.

   • RQ1. How does the number of runs solved change with the level of source information in the prompt,
     with and without a disassembler listing?
   • RQ2. Which kinds of change do models achieve at machine level (change a value, change a decision,
     insert logic), and for which does the number of runs solved fall?
   • RQ3. At which step does a failed run fail: locating the place in the sequence, writing the new
     instruction with the right encoding, or preserving the rest of the program?

   A run is one model, one task and one condition, scored once. The study has 6,000 runs: 6 models, 100
tasks and 10 conditions per task. Figure 1 shows the design on one toy task.

3.1. Tasks
    A task is one change request on one small program, with the program’s executable and a set of hidden
tests. There are 100 tasks in 20 families of 5, and Table 1 lists the families with one example of each change.
A task is named by its family and its number within it: D2_04 is the fourth task of family D2. The 5 tasks
of a family apply the same kind of change with different names, constants and messages.
    Each family belongs to one of three kinds of change. In a value change (6 families, 30 tasks) the program
must use a different constant, such as a threshold of 84 instead of 56. In a decision change (7 families, 35
tasks) a test or a choice must change, such as a smaller-than test that becomes a greater-than test. In an
insert logic change (7 families, 35 tasks) the program must gain behaviour it lacks, such as a guard against
division by zero or an upper clamp. The kind of change is the factor of RQ2.
    Each task also has a reference solution: the bytes that differ between the compiled original and the
compiled modified source. It overwrites bytes and never changes the length of the file. It changes between
1 and 49 bytes, a count that the last column of Table 1 gives for each family. For 15 tasks (families V3, V5
and D1) the reference solution changes only data bytes, such as texts and table entries. For the other 85 it
also changes instruction bytes.
    The tasks come from fixed generation rules with a fixed random seed.1 For each family the generator
writes 8 candidates with random parameters, compiles them, and keeps the first 5 that pass the validity
checks. A candidate is valid when its reference solution has the same file length as the original, the original
executable fails at least one test of the new behaviour, passes every test of the old behaviour, the old-
behaviour tests exist, the reference solution passes every test, and the outputs that the change request
states hold on the programs.

  1 See gen_tasks.py in the artefact that Section 3.8 describes.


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

3.4. Answer format and application of edits
    The model answers with search-and-replace edits on the bits. The answer ends with one JSON object,
{"edits": [...]}, whose list holds pairs of old and new. Each old is a run of consecutive bytes copied
from the executable, written as 8-bit groups. It must occur exactly once in the file, and new must have the
same number of bytes. Edits must not overlap. The parser takes the last JSON object with an edits list
in the final answer; text produced before the answer is ignored. Pairs of hexadecimal digits are accepted
in place of 8-bit groups, because the listing is in hexadecimal and rejecting them would score the format
instead of the edit.
    All edits are located in the original executable and applied together. An edit that is not made of 8-bit
groups or hexadecimal pairs, that has unequal lengths, whose old does not occur or occurs more than once,
or that overlaps another, makes the answer not applicable.

3.5. Hidden tests and scoring
    An answer that can be applied gives an edited executable, and the hidden tests decide whether it does
what was asked. The tests are kept out of the prompt. Each task has 5 to 8 tests, 6.2 on average: 1 to 5
tests of the new behaviour and 1 to 5 tests of the old behaviour that must not change. A test runs the edited
executable with some arguments in a container with no network, a limit of 2 seconds, and compares the
output and the exit status with the expected ones. The expected values come from running the compiled
modified source.
    Figure 4 shows how each run gets its outcome. A run goes through four checks in order (the column
on the left), and the first check that fails leads to an outcome on the right. A run that passes all four is
solved : every hidden test passes. The first check asks whether the output finished before the output limit;
if not, the outcome is cut. The second asks whether the answer holds an edit; if not, no edit. The third asks
whether the edit can be applied; if not, not applicable. The fourth runs the tests.
    A failed test is attributed to one of three steps. The region of a task is the function, or the data, that the
reference solution changes (the symbol that holds a changed byte, or 8 bytes on each side when no symbol
does). If the edit changes no byte of the region, the outcome is wrong place and the step is locating. If it
changes the region but a test of the new behaviour fails, it is wrong change and the step is writing. If the
new behaviour works but a test of the old behaviour fails, it is broke the rest and the step is preserving.
These three outcomes answer RQ3.

3.6. Models and configuration
    The tasks, the prompt and the scoring are the same for every model. We called six models from six
developers through two providers. Nebius served gpt-oss-120b, Qwen3-235B, Nemotron-3 Super, MiniMax-
M3 and DeepSeek-V4.1-Flash, and Anthropic served Claude Opus 5.5. Table 2 names the developer of each
model next to its headline results, and Section S1 of the supplementary material completes the setup with
identifiers, prices, tokens and cost. Sampling parameters are the provider’s defaults, and Claude Opus 5.5
runs at its default effort level.
    Each run is one attempt, with no feedback and no revision. The output limit is 60,000 tokens for all
models, although the provider stops Nemotron-3 Super at 32,768. Because every run has one attempt, its
stored output also tells what a smaller limit would give: the run counts as solved at that limit when its
complete answer fits within it. Section 4.4 uses this to show how the runs solved grow with the limit.


                                                        8
     1    Did the output finish?                                    no   Cut
          the output ended before the limit of 60,000 tokens             the limit came before any answer


                                  yes


     2    Is there an edit?                                         no   No edit
          the answer holds a list of old and new bits                    the answer gives no edit to apply


                                  yes


     3    Can the edit be applied?                                  no   Not applicable
          every old run occurs once in the file; lengths match           the file cannot be changed as asked


                                  yes
                                                                         Wrong place                                  LOCATING

     4                                                                   the edit misses the code that had to change
          Do all hidden tests pass?                                no

          the edited file is run on tests kept out of the prompt
                                                                         Wrong change                                  WRITING

                                  yes                                    right place, but the new behaviour fails


                           Solved                                        Broke the rest                             PRESERVING
            every hidden test passes, new and old
                                                                         the new behaviour works, the old one fails



Figure 4: How each run is scored. Four checks are applied in order, and the first one that fails names the outcome. A run is
solved only when every hidden test passes. When a test fails, the outcome records the step that failed: locating the code to
change, writing the new instruction, or preserving the rest of the program.


3.7. Statistical analysis
    We answer RQ1 with two paired tests, and Table 3 reports both for every model. The first test concerns
the listing. Each of the 500 pairs of runs of a model has the same task and level of source information
and differs only in the listing. We compare the pairs solved only with the listing with those solved only
with the bits, using the test of McNemar [19] in its exact two-sided form. The second test concerns source
information. The Q test of Cochran [20] compares the five levels with the 100 tasks as blocks, for each
model and each state of the listing, with 4 degrees of freedom. This gives 18 tests, three for each of the six
models, and we adjust them with the method of Holm [21].
    The five pairs of a task share the task, so the McNemar test treats as independent pairs that are not.
The results therefore also give the number of tasks that gain and lose with the listing. All other results are
counts of runs. For the reader who wants to look further, the supplementary material adds paired differences
between levels with intervals, the listing at a common output limit, and the two comparisons of RQ2 with
the family as the unit.

3.8. Scope and artefact
     The design sets the scope of the results, and the artefact lets a reader check them. The executables are
small by design: a prompt grows in proportion to the file, at 9 characters per byte, and the results apply to
files of this size.

                                                                   9
Table 2: Models and headline results on 100 tasks. Each model ran 500 runs with the bits only and 500 with the disassembler
listing, one attempt per run and up to 60,000 output tokens (32,768 for Nemotron-3 Super, the limit of its provider). Cut
counts the runs with the bits only that reached the output limit before giving an answer.
                                                          Solved runs                  Mean output tokens
                 Model                  Developer    bits only   with listing   Cut   bits only   with listing
                 gpt-oss-120b        OpenAI     89 (18%)          190 (38%)       0      3,260          6,500
                 Qwen3-235B          Alibaba    69 (14%)          112 (22%)      64     20,171         12,952
                 Nemotron-3 Super    NVIDIA      25 (5%)           90 (18%)     450     30,104         26,761
                 MiniMax-M3          MiniMax     47 (9%)          142 (28%)     428     54,792         42,575
                 DeepSeek-V4.1-Flash DeepSeek 238 (48%)           490 (98%)     254     42,985          7,240
                 Claude Opus 5.5     Anthropic 491 (98%)         498 (100%)       0      1,363          1,058



    Generating the tasks gives the measurements four properties. Each task has a reference solution and
hidden tests, so a solved run has a precise meaning. The location of the change is known, so a failed test
can be attributed to the wrong place or to a wrong change. The tasks were not published before the runs,
so they cannot be in the training data of any model. The whole executable fits in the prompt as bits. The
tasks are also small as changes: each one changes one line of the source, where Li and Paxson [22] report a
median of 7 changed lines for a security fix and 16 for other bug fixes. We do not claim that the tasks are
representative of real fixes.
    The artefact holds the 100 tasks with their sources and hidden tests, the executables and listings, the
6,000 stored runs, the 250 control runs of Section 4.5, and the scripts that generate the tasks, score a
run, and write every table and figure of Section 4. Each stored run carries a fingerprint of its input:
the model, task, condition, output limit, and the SHA-256 hashes of the prompt and of the executable.
A stored result is reused only if the fingerprint matches. Rerunning the models costs about as much as
Supplementary Table S1 shows, and the responses can differ between calls. The data availability statement
and Supplementary Figure S3 describe the archive.


4. Results

    A language model can change a small compiled program by editing its bits, and how often it succeeds
depends on the model and on the disassembler listing. Table 2 shows how wide the range is, with the runs
solved and the output tokens of each model. Claude Opus 5.5 solves 491 of its 500 runs with the bits only.
DeepSeek-V4.1-Flash solves 238 with the bits only and 490 with the listing. The other four, gpt-oss-120b,
Qwen3-235B, Nemotron-3 Super and MiniMax-M3, gain with the listing too, yet they fail most of their runs
in both conditions; below, the four models means these four.
    We take the three research questions in turn. Section 4.1 measures what the listing and the source
information change, Section 4.2 asks which kinds of change are solved, and Section 4.3 finds the step at
which the other runs fail. Section 4.4 then looks at the form of the edits and at the output limit, and
Section 4.5 examines the few failures of Claude Opus 5.5.

4.1. RQ1: Source information and the disassembler listing
The listing raises the runs solved for five of the six models. Figure 5 and Table 2 show the change for each
model. DeepSeek-V4.1-Flash goes from 48 to 98 percent of its runs solved, a gain of 50 points. The other
four models gain 8 to 20 points and fail most of their runs with the listing. Claude Opus 5.5 solves 98
percent of its runs with the bits only and nearly all with the listing.

The gain is paired and holds at task level. Each pair of runs in Table 3 has the same task and level of
source information and differs only in the listing. For five models, the pairs solved only with the listing
far outnumber those solved only with the bits, and their five adjusted p-values are below 0.001. Claude
Opus 5.5 has 9 pairs solved only with the listing and 2 only with the bits (unadjusted p = 0.065, adjusted
p = 0.720). At task level the direction is the same. The columns tasks up and tasks down of the table count

                                                            10
                               bits only           with the disassembler listing                       same model, same 500 runs

                    100

                                                                          DeepSeek-V4.1-Flash
                               Claude Opus 5.5                            48 to 98% solved
                               98 to 100% solved
                     75




  runs solved (%)
                     50               gpt-oss-120b
                                      18 to 38% solved
                                                                                                                         MiniMax-M3
                                                     Qwen3-235B                                                          9 to 28% solved
                                                     14 to 22% solved              Nemotron-3 Super
                     25                                                            5 to 18% solved




                      0
                          0                  10                   20                      30                    40                   50             60

                                                                     mean output tokens per run (thousands)


Figure 5: What the disassembler listing changes, for each model. Each arrow joins the two conditions of one model: the 500
runs with the bits only and the same runs with the listing. The vertical move is the change in runs solved and the horizontal
move is the change in the length of the output.


Table 3: Paired tests on the 100 tasks. Listing: of the 500 pairs of runs that differ only in the disassembler listing, those
solved only with the listing and only with the bits, with an exact McNemar test; tasks up and tasks down count the tasks on
which the listing raises or lowers the number of levels solved. Source information: Cochran’s Q over the five levels (4 degrees
of freedom), with the 100 tasks as blocks. All p-values are Holm-adjusted over the 18 tests of the table.
                                                                              Listing                                 Source information
                                                        only with      only with               tasks    tasks        bits only       with listing
                              Model                        listing          bits           p     up     down         Q           p    Q        p
                              gpt-oss-120b                    109             8 <0.001           39         3  4.9  1.000 2.1              1.000
                              Qwen3-235B                       57            14 <0.001           29         4  4.5  1.000 4.2              1.000
                              Nemotron-3 Super                 74             9 <0.001           31         2  2.2  1.000 7.2              1.000
                              MiniMax-M3                      109            14 <0.001           56         6  1.7  1.000 1.5              1.000
                              DeepSeek-V4.1-Flash             256             4 <0.001           85         1 27.9 <0.001 5.0              1.000
                              Claude Opus 5.5                   9             2  0.720            6         1 19.2  0.009 4.0              1.000



the tasks on which the listing raises or lowers the number of levels solved: for each of the five models, it
raises it on many more tasks than it lowers.

The decoding bottleneck. The listing turns the bits into instructions, with their addresses and the sections
of the file; the executable in the prompt is the same. The gain from the listing is therefore our measure of
the decoding bottleneck defined in the Introduction, and Section 5.4 states what else this gain includes. For
DeepSeek-V4.1-Flash, little remains after decoding: with the listing it solves 490 of 500 runs. Claude Opus
5.5 shows little decoding bottleneck: with the bits only it solves 491 of 500 runs. For the four models, the
second bottleneck remains: with the listing, where the instructions are given, they leave most of their runs
unsolved. Figure 6 makes this visible: with the listing, most of their unsolved runs reach the output limit
or give an edit that cannot be applied, a pattern that Section 4.3 examines step by step. The gain does
not come from the output limit alone. When all models are held to the 32,768 output tokens at which the
provider stops Nemotron-3 Super, a comparison that Supplementary Table S3 gives in full, every model still
solves more runs with the listing than with the bits.
                                                                                     11
    solved       cut       no edit        not applicable                    wrong place              wrong change        broke the rest



 gpt-oss-120b                bits only         18                 14                                 48                             18

                           with listing                      38                                           37                        18


 Qwen3-235B                  bits only        14             13                                       51                             17

                           with listing            22                  8                    41                                 23


 Nemotron-3 Super            bits only                                                      90

                           with listing        18                                               68                                       8


 MiniMax-M3                  bits only    9                                                     86

                           with listing                 28                                      47                           17


 DeepSeek-V4.1-Flash         bits only                            48                                                51

                           with listing                                                    98


 Claude Opus 5.5             bits only                                                     98

                           with listing                                                    100

                                                                              numbers inside the bars are percentages of the runs of that row



Figure 6: Outcome of every run, by the four checks of the scoring procedure. Each bar is the 500 runs of one model in one
condition.


Decoding costs output tokens. The last two columns of Table 2 give the mean output tokens per run: with
the listing, DeepSeek-V4.1-Flash produces about 83 percent fewer. With the bits only, about half of its
runs reach the output limit, and none do with the listing. Figure 3 shows one task of the study, which
the same model solves with far fewer tokens when it has the listing. Qwen3-235B, Nemotron-3 Super and
MiniMax-M3 also produce fewer tokens with the listing. gpt-oss-120b is the exception: it is never cut, and
its output grows. Claude Opus 5.5 produces the fewest output tokens of all models, 1,363 per run with the
bits only and 1,058 with the listing, and none of its runs is cut.

Source information changes the result for two models, with the bits only. The second factor of RQ1 is the
level of source information. Figure 7 follows each model across the five levels. The pattern of Table 2
holds at level A, with no source information: Claude Opus 5.5 solves 94 of its 100 runs with the bits only,
DeepSeek-V4.1-Flash goes from 33 to 96 with the listing, and each of the other four solves at most 39 with
it. For DeepSeek-V4.1-Flash with the bits only, the levels differ, and the test of Table 3 gives an adjusted
p < 0.001. Level B, which gives declarations with their one-line comments and no code, comes close to the
complete source file at level D. The exact diff at level E gives fewer runs solved than level D. The widest
spread of any model, 27 points between levels A and D, is about half the 50-point gain that the listing gives
the same model. Supplementary Table S4 counts the runs of this condition that finish within the output
limit: almost every one of them is solved, at every level. What differs between levels is how many runs
finish within the limit. Claude Opus 5.5 with the bits only also differs between levels (adjusted p = 0.009):
it solves 94 runs at level A, 97 at level B and all 100 at levels C, D and E.



                                                                       12
                             bits only       with the disassembler listing

                         gpt-oss-120b    Qwen3-235B            Nemotron-3 Super       MiniMax-M3             DeepSeek-V4.1-Flash   Claude Opus 5.5
                   100




 runs solved (%)
                   50




                    0
                         A B C D E       A B C D E              A B C D E              A B C D E              A B C D E            A B C D E

                                           source information given: A none, B headers, C older source, D source file, E diff


Figure 7: Runs solved by source information, for each model, with the bits only and with the disassembler listing. Each point
is 100 runs. Levels: A none, B headers, C older source, D source file, E diff.


For the other conditions, the tests detect no difference between levels. For the four other models, and for
DeepSeek-V4.1-Flash and Claude Opus 5.5 with the listing, no adjusted p-value in Table 3 reaches signifi-
cance. With the listing, DeepSeek-V4.1-Flash and Claude Opus 5.5 solve almost every run at every level,
so there is little room to differ. In Figure 7, the other four models differ by a few points between levels, the
widest being Nemotron-3 Super with the listing. With 100 tasks, the test does not separate such differences
from chance, and the intervals that Supplementary Table S5 gives for the paired differences between levels
are wide. For these conditions the data show no effect that the design can detect; they do not show that
source information has no effect.

4.2. RQ2: Kind of change
    RQ1 shows how much the listing and the source information change the runs solved; RQ2 asks which
changes are solved. The answer depends on whether the edit touches data or instructions, and on the kind
of change.

With the bits only, four models solve edits to data and rarely edits to instructions. Table 1 separates the
15 data tasks from the 85 instruction tasks, and Figure 8 counts the runs solved in each group. It has two
grids, one for the bits only and one with the listing, and each row is a model. The first column holds the
data tasks (families V3, V5 and D1), and the other three split the instruction tasks by kind of change. With
the bits only, the four models solve far more of the data runs than of the instruction runs, and few of the
instruction runs at all. DeepSeek-V4.1-Flash shows the same difference at a higher level: it solves almost
all data runs and about two fifths of the instruction runs. Claude Opus 5.5 solves all 75 data runs and 416
of the 425 instruction runs. The tasks of a family are variants of one program, so the 20 families are the
independent units of this comparison. Supplementary Table S6 repeats it with the family as the unit: every
model solves the data families more often than the instruction families, Claude Opus 5.5 by 2 points.

With the bits only, three models solve mostly the data families. Supplementary Figure S1 shows the runs
solved in each family. With the bits only, gpt-oss-120b, Qwen3-235B and Nemotron-3 Super solve almost
nothing outside the three data families (V3, V5, D1) and family D7, whose change request negates a test. In
family D7 the reference solution changes one instruction byte, but the solved runs reach the new behaviour
through the data. Figure 9b draws one of these runs, where the edit swaps the two texts that the program
prints. The same route explains most of what gpt-oss-120b solves on instruction tasks with the bits only:
Figure 10 shows that 20 of its 26 solved runs change no instruction.


                                                                              13
                                bits only                                          with the disassembler listing
                                             edits to instructions                              edits to instructions
                                 data only    value      decision insert logic      data only    value      decision insert logic

 gpt-oss-120b                      63/75      6/100       20/150          0/175       70/75      53/100      61/150      6/175


 Qwen3-235B                        63/75      1/100        5/150          0/175       58/75      19/100      34/150      1/175


 Nemotron-3 Super                  22/75      0/100        3/150          0/175       51/75      17/100      21/150      1/175


 MiniMax-M3                        41/75      4/100        1/150          1/175       47/75      34/100      50/150     11/175


 DeepSeek-V4.1-Flash               72/75      30/100      69/150      67/175          74/75      96/100      149/150    171/175


 Claude Opus 5.5                   75/75      99/100      150/150     167/175         75/75     100/100      148/150    175/175




Figure 8: Runs solved by what the edit touches. Data only: the reference solution changes a text or a table of values. Edits to
instructions are split by kind of change. Each cell gives solved runs over runs, over the five levels of source information; darker
cells are higher shares.


With the listing, four models rarely solve insert logic. With the listing, the four models solve part of the
value runs and the decision runs on instructions, but at most 6.3 percent of the 175 insert logic runs, the
last column of Figure 8. DeepSeek-V4.1-Flash and Claude Opus 5.5 solve nearly all runs of every kind with
the listing. For DeepSeek-V4.1-Flash with the bits only, insert logic is not the weakest kind: it solves these
runs more often than value changes to instructions. Supplementary Table S6 makes the same comparison
with the family as the unit: the insert logic families are solved less often than the other instruction families
by the four models, and not by DeepSeek-V4.1-Flash or Claude Opus 5.5.
With the listing, four models solve fewer runs as the reference solution changes more bytes. Supplementary
Figure S2 shows the runs solved by the number of bytes that the reference solution changes. With the listing,
gpt-oss-120b solves most runs at 1 byte and few at 17 or more bytes. Qwen3-235B, Nemotron-3 Super and
MiniMax-M3 fall in the same way. DeepSeek-V4.1-Flash and Claude Opus 5.5 stay high at every size.
The size of the edit and the kind of change overlap. In Table 1, the insert logic families also change the most
bytes, so Supplementary Figure S2 and the insert logic result above are not independent. A comparison
inside one kind separates them. Among the value families of Supplementary Figure S1, with the listing, V1
and V4 (2 to 7 bytes) are solved far more often than V2 and V6 (up to 29 bytes) by the four models. Inside
the value kind, the families with larger reference solutions are solved less often.

4.3. RQ3: Where the run fails
    RQ2 shows which kinds of change are solved least; RQ3 asks at which step the unsolved runs fail.
Most unsolved runs fail before the tests. Figure 6 shows the outcome of every run. Of the 3,519 unsolved runs,
548 reach the tests and fail them; the rest are cut, not applicable or give no edit. Cut is the most common
failure of Nemotron-3 Super, MiniMax-M3 and DeepSeek-V4.1-Flash with the bits only. Not applicable is
the most common failure of gpt-oss-120b and Qwen3-235B.
For two models, the failing step moves from locating to writing. gpt-oss-120b and Qwen3-235B have the
most test failures with the bits only; the other models have fewer than ten each. With the bits only, wrong
place is 90 of the 103 test failures of gpt-oss-120b. With the listing, wrong change is the most common test
failure of gpt-oss-120b, Qwen3-235B, MiniMax-M3 and Nemotron-3 Super: the edit changes the right region
with a wrong new instruction.
                                                                     14
     a    Byte-order slip
                                            the listing prints            9a       80    a0      20

          The edit copies the instruction   csel x0, x1, x0, ge                                       Not applicable
          the way the listing prints it.                                                              the edit looks for 9a 80 a0 20,
                                                                                                      which the file does not hold;
                                            the file holds                20       a0    80      9a   reversed, it solves the task

          Qwen3-235B, with the listing




     b    Through the data
                                            the compiler changes          60       10    82      9a

          The behaviour changes and         csel x0, x3, x2, ne                                       Solved
                                                                         one byte of an instruction
          no instruction is touched.                                                                  the two texts swap places, so
                                                                                                      each case prints the other one;
                                            the model changes              aligned            loose   14 bytes of text, no instruction
                                            two texts in the data
          gpt-oss-120b, bits only




                                            before                       after
     c    Shorter than
                                            stp x29, x30, [sp, #-16]!            cbz x0, 0x400364
          the compiler                                                                                Solved with 7 bytes
                                                     mov x29, sp          stp x29, x30, [sp, #-16]!
          One instruction is dropped to                                                               the compiled new version
          make room for the new test.                bl 0x4002c0                   bl 0x4002c0        differs from the old one
                                                                                                      in 49 bytes
          DeepSeek-V4.1-Flash,              0x400364 is the code that already prints error
          with the listing



Figure 9: Three behaviours seen in the runs, each drawn from one stored run with its real bytes. (a) Byte-order slip: the
disassembler prints each instruction as one number, and the edit searches the file for the bytes in that order. (b) Through
the data: asked to negate a test, the edit swaps the two texts that the program prints and leaves the instruction as it is. (c)
Shorter than the compiler: the edit removes the instruction that sets the frame pointer and puts in its place a test that jumps
to code already in the program.


The old behaviour often breaks, but rarely alone. The outcome broke the rest occurs in 37 of the 6,000 runs,
against 219 for wrong place and 292 for wrong change. The checks assign a run to wrong place or wrong
change before they can assign it to broke the rest, so this count is the number of runs whose only failure is
in the old behaviour. Supplementary Table S7 counts the tests of the old behaviour on their own: they fail
in more than half of the runs that reach the tests. Preserving the rest is therefore rarely the only step that
fails, and often one of several.

4.4. Further observations
    Three observations fall outside the three questions. Two concern the form of the edits, and one the
output limit.

Byte-order slips. Many edits that cannot be applied copy an instruction in the byte order of the listing.
Figure 9a draws one such slip, and Table 4 counts them for each model. With the listing, a quarter to
nearly two thirds of the not applicable runs of the four models are byte-order slips; DeepSeek-V4.1-Flash
and Claude Opus 5.5 have none. With the bits only, the six models together produce 14 slips, against 228

                                                                    15
    the compiler’s bytes            other bytes, fewer                other bytes, as many or more                      data only



 gpt-oss-120b                  bits only           6                                              20                                              26 solved

                             with listing                              79                                     13            19                9   120 solved


 Qwen3-235B                    bits only       1                                              5                                                   6 solved

                             with listing                                        46                                                       4       54 solved


 Nemotron-3 Super              bits only                                              3                                                           3 solved

                             with listing                                   28                                                        7           39 solved


 MiniMax-M3                    bits only                                4                                          1                  1           6 solved

                             with listing                                   69                                         17                 7       95 solved


 DeepSeek-V4.1-Flash           bits only                 60                                  68                         21                17      166 solved

                             with listing                 165                                   171                              78               416 solved


 Claude Opus 5.5               bits only                    176                                         207                               33      416 solved

                             with listing                  172                                         209                                42      423 solved

                                                       numbers inside the bars are runs; each bar is the solved runs of that row



Figure 10: How the solved runs changed the file, on the tasks that edit instructions. The compiler’s bytes: the run changes
exactly the bytes that differ in the compiled new version. Other bytes: it changes instructions, but a different set of bytes,
fewer or not. Data only: it changes no instruction and reaches the new behaviour by editing data.


Table 4: Byte-order slips. A disassembler prints each 4-byte instruction as one number, most significant byte first, while the
file stores the same instruction least significant byte first. Slips counts the edits that cannot be applied as written but whose
sequence to replace is found exactly once in the file after reversing the bytes of each 4-byte word. Solved if reversed re-scores
those edits with both sequences reversed.
                                                       Bits only                 With listing
                    Model                    not applicable         slips   not applicable    slips      Solved if reversed
                    gpt-oss-120b                              239      4               187         47                             7
                    Qwen3-235B                                255      9               205        106                            23
                    Nemotron-3 Super                           12      0                40         23                            11
                    MiniMax-M3                                 15      1                84         52                            24
                    DeepSeek-V4.1-Flash                         5      0                 4          0                             0
                    Claude Opus 5.5                             1      0                 0          0                             0



with the listing. Reversing the bytes of the edit would solve 65 of the 242 slips. For Qwen3-235B, the
reversed slips would add about a fifth to its solved runs with the listing. Even with this correction, the four
models stay far below DeepSeek-V4.1-Flash and Claude Opus 5.5.

Edits that pass the tests are not always the compiler’s edit. Figure 10 classifies the solved runs on instruction
tasks by the bytes they change. With the listing, most solved runs of the four models change exactly the
bytes of the compiler. DeepSeek-V4.1-Flash often does not: in 171 of its 416 solved runs with the listing it
changes fewer bytes than the compiler does. Claude Opus 5.5 does so in about half of its solved runs: 209

                                                                      16
                             bits only            with the disassembler listing

                         gpt-oss-120b         Qwen3-235B          Nemotron-3 Super      MiniMax-M3               DeepSeek-V4.1-Flash   Claude Opus 5.5
                   100




 runs solved (%)
                   50




                    0
                         0   20    40    60   0   20   40   60   0    20    40     60   0    20   40    60       0   20   40    60     0   20    40      60

                                                              output tokens available to the model (thousands)


Figure 11: Runs solved as the output budget grows: for each number of output tokens, the share of runs whose answer was
complete and correct within that budget. Each run had one attempt and up to 60,000 tokens, so a run counts as solved at a
smaller budget when its complete answer fits within it. A dashed line marks the point where the provider stops a model before
60,000 tokens.


of 423 with the listing and 207 of 416 with the bits only. Figure 9c shows one such edit, which removes the
instruction that sets the frame pointer and puts a test that jumps to code already in the program.

For DeepSeek-V4.1-Flash and MiniMax-M3, the runs solved depend on the output limit. Figure 11 shows
the runs solved as the output budget grows. DeepSeek-V4.1-Flash with the bits only solves 102 runs within
20,000 tokens and 238 within 60,000, so its result depends on the limit; with the listing it solves nearly all
runs within 20,000. MiniMax-M3 with the listing also gains between 20,000 and 60,000 tokens. Every cut
run of Nemotron-3 Super ends at 32,768 tokens, the limit that its provider sets and that Section S1 of the
supplementary material records. On that same limit MiniMax-M3 solves more runs than Nemotron-3 Super,
with the bits only and with the listing. Claude Opus 5.5 finishes every run within 5,561 output tokens, so
its result does not depend on the limit.

4.5. One model with little decoding bottleneck
    In Table 2, Claude Opus 5.5 stands apart: it solves 491 of 500 runs with the bits only and 498 of 500
with the listing, its output is the shortest of all models, and none of its runs is cut. Only 11 of its 1,000
runs are unsolved. They share a shape, and the shape shows where the difficulty lies once decoding is not
the limit.
    Ten of the 11 runs reach the tests and fail as wrong change: the edit changes the right region, and a test
of the new behaviour fails. In each of the ten, the edited code differs from the compiled new version in one
bit. Eight of them are in family I5, which asks the program to also reject arguments below a lower bound.
All eight are runs with the bits only at levels A and B, the two levels without code; at levels C to E, and
with the listing at every level, the same tasks are solved. Figure 12 shows one of the eight. The edit writes
the subtraction and the comparison that the compiler writes, but keeps the conditional set of the original
program, which compares with sign (gt). The range test needs the comparison without sign (hi), and the
two encodings differ in one bit. The other two of the ten are the runs of task D5_02 at levels C and E with
the listing. There, the conditional compare names register x0 where the compiler names x1, again one bit.
    The eleventh run gives an edit that cannot be applied. Its sequence to replace starts with a run of 12
identical nop instructions, where the file holds 13. Placed where it was meant to go, the same replacement
solves the task.
    None of the 11 failures is in the wrong place, and none breaks the rest of the program. What fails is a
detail of the encoding that the bytes next to the edit do not show: the sign of a comparison, one register
field among several, or the length of a repeated run.
                                                                                  17
Table 5: Two sets of control runs for Claude Opus 5.5 at levels A and B, outside the 6,000 runs of the study. (a) The 200 runs
on the 100 tasks, by the form of the executable in the prompt; tokens are means over the 200 runs. (b) Family I5 with the bits
only: calls solved out of 6 for each task and level, the run of the study and 5 repeated calls of the same prompt.

                                            Solved of 100        Tokens per run                                      Solved of 6
            (a) Executable given as        level A     level B   output       input              (b) Task          level A   level B
            Bits only                          94          97       1,442  6,661                 I5_01                   0          1
            Hexadecimal only                   96          98       1,129  3,952                 I5_02                   1          6
            Bits and listing                  100         100       1,059 10,602                 I5_03                   1          3
                                                                                                 I5_04                   1          2
                                                                                                 I5_05                   1          1
                                                                                                 All five, of 30         4         13


                                                the compiler                    Opus 5.5
      One bit short                                  sub x0, x0, #0x10            sub x0, x0, #0x10
                                                                                                              Wrong change
      The new test is in place; the last               cmp x0, #0x31                  cmp x0, #0x31
      instruction keeps the signed                                                                            right place, right instructions;
                                                                                                              one bit of byte 713 differs:
      condition of the original.                        cset w0, hi                    cset w0, gt
                                                                                                              gt compares with sign,
      Opus 5.5, bits only:                      byte 713, in bits                                             the range test needs hi
      8 of its 11 failures in 1,000 runs                1001 0111                      1101 0111



Figure 12: One bit short. Claude Opus 5.5 with the bits only, task I5_01 at level A: the edit writes the new test with the
compiler’s instructions, but keeps the signed condition of the original program in the last one. Byte 713 differs from the
compiled new version in one bit. Eight of the 11 failures of this model have this form.


    Two sets of control runs, outside the 6,000 runs of the study, ask whether the eight failures in family I5
depend on the bit form of the input or on the single attempt. Both use Claude Opus 5.5 with the settings
of Section 3.6, at levels A and B, and were run on 24 November 2026. Table 5 gives their counts.
    The first set repeats, on all 100 tasks, the 200 runs with the bits only at levels A and B, with the
executable written as pairs of hexadecimal digits. Apart from the executable, the prompt differs only in
the wording that names the form of the input and of the answer, and the edits are written in hexadecimal.
This form lies between the two of the study: each byte takes two characters instead of eight, and nothing is
decoded into instructions. With it the model solves 194 of the 200 runs, against 191 with the bits and 200
with the listing, and it uses fewer output tokens than with the bits. The six unsolved runs are all in family
I5, and all six write the signed condition of Figure 12. For this model, then, the failure does not depend on
the binary digits: it stays when the bytes are given in hexadecimal and disappears when the listing shows
the instructions.
    The second set calls the model five more times on each of the ten runs of family I5 with the bits only at
levels A and B, with the prompt of the study. With the run of the study, each task and level has six calls.
Of the 60 calls, 17 are solved. All 43 unsolved calls keep the signed condition, and in 31 of them it is the
only bit that differs from the compiled new version. The result of a single task changes between calls: eight
of the ten pairs of task and level have solved and unsolved calls. The five repeated rounds of ten calls solve
between 1 and 5, so the 2 of 10 of the study lies within their spread.


5. Discussion

   The results answer the three questions for these executables and models. This section asks what they
mean for practice and how they become a method, what they imply for larger executables, and what limits
them.

                                                                         18
5.1. Practice and a method for direct editing
    The results bear first on patching without source. Four elements of a method for direct editing also
follow from them: the disassembler listing first, a byte-order check, edits measured against the compiler’s
bytes, and an output limit set high enough. Each is stated below with the result that suggests it.

Patching without source. Where the source is missing or the build cannot be reproduced, a model can
produce a candidate patch for an executable. In Table 2, DeepSeek-V4.1-Flash and Claude Opus 5.5 solve
nearly all their runs with the listing and the other four models fewer than two fifths; Claude Opus 5.5 also
solves nearly all its runs with the bits only. The choice of model matters. Binary rewriting tools already
work in this setting [1].

The listing comes first. In the bits-only grid of Figure 8, four of the six models rarely solve tasks that change
instructions, and the tests of Table 3 find a gain with the listing for five models. A pipeline for direct editing
should therefore run a disassembler before the model is called, as the listing in this study does, and should
not rely on the model to decode the bits. Claude Opus 5.5 needs the listing least on these tasks, and the
listing adds 7 solved runs. Of the two factors in the prompt, the listing is the only one with a gain for five
of the six models. This is the first element.

Decoding has a price in output tokens and money. By the output tokens of Table 2, DeepSeek-V4.1-Flash
produces about six times as many per run with the bits only as with the listing. At the list prices of
Supplementary Table S1, a solved run costs 0.11 USD (0.10 EUR) with the bits only and 0.012 USD (0.011
EUR) with the listing. The listing adds input tokens per run and lowers the cost. For the other four models
of that provider the cost per solved run also falls with the listing. Claude Opus 5.5, at its own list prices,
costs 0.055 USD (0.050 EUR) per solved run with the bits only and 0.064 USD (0.058 EUR) with the listing:
its output is short either way, and the listing adds input tokens.

Byte order can be checked by a tool. A byte-order slip is detected without a model, by the rule that Table 4
applies: the sequence to replace does not occur in the file as written, but it occurs exactly once after the
bytes of each 4-byte word are reversed. A tool can apply this check before it applies an edit, at no cost in
model calls. This is the second element. Reversing the slips in our runs would solve 65 runs, the count that
Section 4.4 computes on the stored runs.

Edits are measured against the compiler’s bytes. Figure 10 shows that an edit that passes the tests is often
not the one the compiler makes. In about two fifths of the solved runs of DeepSeek-V4.1-Flash on instruction
tasks with the listing, and in about half of those of Claude Opus 5.5, the edit changes fewer bytes than the
compiler does, and the hidden tests accept it. A direct edit can therefore be a smaller change to the file
than a recompilation, which matters when the footprint of a patch is itself a requirement. The study does
not test behaviour outside the hidden tests. Other edits leave the instructions as they are and reach the
new behaviour through the data, and Figure 9 draws one edit of each kind. Measuring each edit against the
compiler’s bytes, as well as against the tests, tells these kinds apart instead of counting them only as solved.
This is the third element.

The output limit is a setting. In Figure 11, the runs solved by DeepSeek-V4.1-Flash and MiniMax-M3 rise
between 20,000 and 60,000 output tokens. The limit is therefore the fourth element: it has to be set high
enough.

Status of the elements. These elements come from observing all 100 tasks, and no task was held out. A test
of the method needs tasks that the observation did not use, with the first two elements applied by a tool,
the third as a measure and the fourth as a setting.




                                                       19
5.2. Tasks that may stay hard
    One model solves nearly every task of this set with the bits only, so a harder evaluation needs tasks
beyond it. The 11 failures of Claude Opus 5.5, described in Section 4.5, suggest three kinds of task; none of
them was tested here. The first asks for a change to a property that the request implies without naming it
and that the instruction encodes in one or two bits, such as the sign of a comparison, the width of a register
or whether an instruction sets the flags: the eight failures in family I5 keep a signed comparison where the
new test needs an unsigned one. The second uses instructions with many fields, such as the conditional
compare of task D5_02, bit-field moves and logical operations with an immediate. The third puts long runs
of repeated bytes near the code to change, such as padding or tables of constants, which make the sequence
to replace harder to copy exactly.
    Two more kinds come from limits of the design. Without the padding after the function that Section 5.4
discusses, new code needs a code cave, a run of unused bytes elsewhere in the file, or a trampoline, a jump
out to the new code and back, and the edit must also encode the offsets of the branches that reach it. Larger
executables, the subject of Section 5.3, and variable-length instructions, as on x86-64, are the other.

5.3. Scale
    Larger files, the last kind of task above, raise a question of scale. With the executable given as bits, the
prompt grows in proportion to the file, at 9 characters per byte. If the executable grows while the code to
change stays the same size, that code sits among more bytes. In these executables the code section is 42 to
45 percent of the file, and with the bits only the failed tests of gpt-oss-120b and Qwen3-235B are mostly in
the wrong place, as Section 4.3 reports.
    A large enough executable also exceeds the context of a model. A tool then has to select the part to
give, for instance one function or one section located through the listing.
    The curve of Supplementary Figure S2, runs solved by the size of the edit, concerns the bytes that the
reference solution changes. All executables in the study have about the same size. Whether the results carry
over to larger executables is open; Section 5.4 states the scope of the study under external validity.

5.4. Threats to validity
Construct validity. A run is solved when 5 to 8 hidden tests pass. An edit can pass them and still differ
from the intended change elsewhere. Each task has tests of the old behaviour, and Figure 10 compares the
bytes of each solved run with the compiler’s. The attribution of a failed test to locating or writing uses a
region, the function or data that the reference solution changes. A different region would move runs between
wrong place and wrong change. It would not move the unsolved runs that fail before the tests.
    The listing changes two things at once: the form in which the bytes are shown, and their decoding into
instructions. The 6,000 runs cannot separate the two, so the decoding bottleneck as measured, the gain
from the listing, includes the change of representation. A condition with a plain hexadecimal dump and no
disassembly separates them. Section 4.5 reports it for Claude Opus 5.5 at levels A and B, where six of the
nine runs unsolved with the bits stay unsolved with hexadecimal. For the other five models the two effects
are not separated.
    In Supplementary Table S1, the same prompt gives each model a different number of input tokens,
because each model splits the bit sequence into tokens in its own way. This is part of the representation,
and the study does not vary it.
    In families V3 and D1, the change request quotes texts that the file stores as written, so the bytes to
change can be found by searching for the text. In family V5, the quoted value is stored as a 4-byte integer,
which must be encoded before it can be found, yet Supplementary Figure S1 shows four models solving most
of its runs with the bits only. In the instruction families, a quoted value is encoded inside an instruction.

Internal validity. The runs use two providers, the default sampling parameters and one attempt per run.
Claude Opus 5.5 was run through Anthropic on 22 November 2026, three days after the other models, and
the control runs of Section 4.5 on 24 November 2026; a higher effort level could change its few failures. The
prompt, the requested output limit and the scoring are the same for every model and every condition. One

                                                      20
attempt does not measure how much the answer to one prompt varies between calls; Section 4.5 measures it
for one model and one family. Each condition of a model has 100 runs on 100 different tasks, so the results
are patterns across tasks.
    Nemotron-3 Super is stopped at 32,768 output tokens, below the 60,000 of the other models. Figure 11
compares it with MiniMax-M3 at the same limit. The limit weighs most on insert logic: nearly all the insert
logic runs that MiniMax-M3 solves use more than 32,768 output tokens, against few of its data only runs,
and Nemotron-3 Super reaches its limit in almost every insert logic run, so its results on insert logic are
bounded by it.

External validity. The executables are for AArch64 only, are about 1.5 kilobytes and come from 20 families
of generated programs, and six models from six developers were called through two providers. The results
are measured on this architecture, this size and these models; Section 5.3 discusses larger executables. A
single architecture keeps the encoding constant across the conditions, and a second one would double the
runs.
     The architecture also shapes the design. AArch64 instructions are all 4 bytes long, so replacing one never
shifts the instructions after it; with variable-length instructions, as on x86-64, an edit in place has to pad or
rearrange the code around it. Every reference solution overwrites bytes without changing the length of the
file. In 34 of the 35 insert logic tasks it writes part of the new code into the padding that the alignment flag
of Section 3.2 leaves after the function. Without such padding, new code would need a code cave, a new
section or a trampoline, and these are outside the design.

Conclusion validity. The McNemar test treats the 500 pairs of a model as independent, although five pairs
share each task. Section 4.1 also compares, task by task, how often the listing raises and lowers the levels
solved, and the tests of source information use the 100 tasks as blocks. In these data, small spreads between
levels are not significant at 100 tasks per level. As a check, Supplementary Table S2 fits a logistic regression
per model that allows for the dependence between the runs of a task. It gives the same conclusion for
the five models where it can be fitted: the listing raises the odds of solving for each of them, and source
information matters only for DeepSeek-V4.1-Flash with the bits only. For Claude Opus 5.5 the regression
cannot be fitted, because at some levels every run is solved; the McNemar and Cochran tests of Table 3
apply to it. Supplementary Tables S5 and S6 give the paired differences between levels with intervals and
the comparisons of RQ2 with the family as the unit.


6. Conclusion

    On these small AArch64 executables, a model can edit the bytes directly. For RQ1, the listing raises
the runs solved for five of the six models, and one of them, DeepSeek-V4.1-Flash, solves nearly all its runs
with it; the sixth, Claude Opus 5.5, solves nearly all its runs with the bits only. Source information changes
the runs solved for these two models, in both cases with the bits only. For RQ2, the runs solved depend on
the kind of change: with the bits only, five models solve data tasks far more often than instruction tasks,
and with the listing, four models rarely solve tasks that insert new logic. For RQ3, most unsolved runs fail
before the hidden tests. Among those that reach the tests, the two models with the most such runs fail
mostly at locating with the bits only, and four models fail mostly at writing with the listing.
    The results separate two bottlenecks. The first, the decoding bottleneck, is turning the bits into in-
structions: the listing reduces it for five models and nearly closes it for DeepSeek-V4.1-Flash. The second
is producing a complete, applicable and correct edit once the instructions are given: with the listing, four
models leave most runs unsolved. The failures of Claude Opus 5.5 sit in single bits of an encoding and point
to the tasks that may stay hard, listed in Section 5.2.
    The results also suggest four elements of a method for direct editing, which Section 5.1 states: the listing
first, a byte-order check, edits measured against the compiler’s bytes and an output limit set high enough.
The elements come from observing every task of the study, so the next step is to test the method on tasks
that the observation did not use, on larger executables and on the tasks that may stay hard.


                                                       21
CRediT authorship contribution statement

   Camilo Chacón Sartori: Conceptualization, Methodology, Software, Investigation, Formal analysis,
Writing – original draft, Writing – review & editing.


Declaration of competing interest

   The author declares no known competing financial interests or personal relationships that could have
appeared to influence the work reported in this paper.


Funding

   This research did not receive any specific grant from funding agencies in the public, commercial, or
not-for-profit sectors.


Data availability

   The tasks with their hidden tests, the executables and their disassembler listings, the 6,000 stored runs,
the 250 control runs of Section 4.5 and all scripts are deposited in a public archive, anonymised for review,
at https://doi.org/10.5281/zenodo.24449739; the de-anonymised archive replaces it upon acceptance.
The code is released under the MIT licence and the data under CC BY 4.0. Supplementary Figure S3
shows the archive’s structure, the map from each table and figure of the paper to the file and the script
behind it, and the reproduction path: one command regenerates every result table and figure from the stored
runs, offline and with no API key, byte-identical to the copies the archive ships. With Python 3 alone it
regenerates all of them except Figure 12 and Supplementary Tables S2 to S7; with its option --stats it
regenerates these too, which need four Python packages at versions the archive pins and a disassembler that
reads AArch64.


Declaration of generative AI and AI-assisted technologies in the manuscript preparation pro-
cess

    During the preparation of this work the author used Claude (Anthropic) to write the code that runs and
analyses the experiments and draws the figures, and to polish the prose. After using this tool, the author
reviewed and edited the content as needed and takes full responsibility for the content of the published
article.


References

 [1] M. Wenzl, G. Merzdovnik, J. Ullrich, E. Weippl, From Hack to Elaborate Technique—A Survey on
     Binary Rewriting, ACM Computing Surveys 52 (2019) 1–37. doi:10.1145/3316415.

 [2] H. Dai, S. Priyadarshan, A. Imran, R. Wang, A. Bianchi, Scribe: Practical Static Binary Patching
     via Binary-Aware Recompilation of Decompiled Code, in: 2026 IEEE 11th European Symposium on
     Security and Privacy (EuroS&P), IEEE, 2026, pp. 1218–1234. doi:10.1109/eurosp68448.2026.00079.
 [3] G. J. Duck, X. Gao, A. Roychoudhury, Binary rewriting without control flow recovery, in: Proceedings
     of the 41st ACM SIGPLAN Conference on Programming Language Design and Implementation, ACM,
     2020, pp. 151–163. doi:10.1145/3385412.3385972.
 [4] E. Schulte, M. D. Brown, V. Folts, A Broad Comparative Evaluation of x86-64 Binary Rewriters,
     in: Proceedings of the 15th Workshop on Cyber Security Experimentation and Test, ACM, 2022, pp.
     129–144. doi:10.1145/3546096.3546112.
                                                     22
 [5] X. Ma, X. Du, C. Li, J. Meng, X. Fang, W. Ding, Z. Zheng, How Do Large Language Models Perform
     in Deep Learning Code Generation? An Empirical Study, ACM Transactions on Software Engineering
     and Methodology (2026). doi:10.1145/3816024.
 [6] F. Vallecillos-Ruiz, A. Grishina, M. Hort, L. Moonen, Assessing the Latent Automated Program Repair
     Capabilities of Large Language Models Using Round-Trip Translation, ACM Transactions on Software
     Engineering and Methodology 35 (2026) 1–37. doi:10.1145/3771922.
 [7] M. Abdollahi, K. R. Tasnia, S. K. Saha, J. Yang, S. Wang, H. Hemmati, Demystifying Errors in LLM
     Reasoning Traces: An Empirical Study of Code Execution Simulation, ACM Transactions on Software
     Engineering and Methodology (2026). doi:10.1145/3819239.

 [8] X. Shang, Z. Fu, S. Cheng, G. Chen, G. Li, L. Hu, W. Zhang, N. Yu, An empirical study on the
     effectiveness of large language models for binary code understanding, Empirical Software Engineering
     31 (2025). doi:10.1007/s10664-025-10748-5.
 [9] Q. Li, B. Li, C. Gao, S. Gao, Z. Li, Y. Xiao, C. Li, B. Luo, Empirical Study of Code Large Lan-
     guage Models for Binary Security Patch Detection, ACM Transactions on Software Engineering and
     Methodology (2026). doi:10.1145/3822506.
[10] H. Tan, Q. Luo, J. Li, Y. Zhang, LLM4Decompile: Decompiling Binary Code with Large Language
     Models, in: Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing,
     Association for Computational Linguistics, 2024, pp. 3473–3487. doi:10.18653/v1/2024.emnlp-main.
     203.

[11] Y. Cui, Z. Gao, S. Qin, Y. Wang, J. Wang, X. Luo, P. Zhou, C. Zhang, PCodeTrans: Translate
     Decompiled Pseudocode to Trace-Level Equivalent Source Code, in: Proceedings of the 41st IEEE/ACM
     International Conference on Automated Software Engineering, ACM, 2026, pp. 1715–1727. doi:10.
     1145/3832783.3837432.
[12] C. Cummins, V. Seeker, D. Grubisic, B. Roziere, J. Gehring, G. Synnaeve, H. Leather, LLM Compiler:
     Foundation Language Models for Compiler Optimization, in: Proceedings of the 34th ACM SIGPLAN
     International Conference on Compiler Construction, ACM, 2025, pp. 141–153. doi:10.1145/3708493.
     3712691.
[13] X. Shang, G. Chen, S. Cheng, B. Wu, L. Hu, G. Li, W. Zhang, N. Yu, BinMetric: A Comprehensive
     Binary Code Analysis Benchmark for Large Language Models, in: Proceedings of the Thirty-Fourth
     International Joint Conference on Artificial Intelligence, International Joint Conferences on Artificial
     Intelligence Organization, 2025, pp. 7715–7723. doi:10.24963/ijcai.2025/858.
[14] D. Xie, Z. Zhang, N. Jiang, X. Xu, L. Tan, X. Zhang, ReSym: Harnessing LLMs to Recover Variable
     and Data Structure Symbols from Stripped Binaries, in: Proceedings of the 2024 on ACM SIGSAC
     Conference on Computer and Communications Security, ACM, 2024, pp. 4554–4568. doi:10.1145/
     3658644.3670340.
[15] N. Jiang, C. Wang, K. Liu, X. Xu, L. Tan, X. Zhang, P. Babkin, Nova: Generative Language Models for
     Assembly Code with Hierarchical Attention and Contrastive Learning, in: International Conference on
     Learning Representations (ICLR 2025), 2025. URL: https://openreview.net/forum?id=4ytRL3HJrq.
[16] A. Wei, T. Suresh, H. Tan, Y. Xu, G. Singh, K. Wang, A. Aiken, SuperCoder: Assembly Program
     Superoptimization with Large Language Models, in: Third Conference on Language Modeling, 2026.
     URL: https://openreview.net/forum?id=VsaeinNuM7.
[17] S. Wu, X. Tan, Z. Wang, R. Wang, X. Li, M. Sun, Beyond Language Models: Byte Models are Digital
     World Simulators, arXiv preprint arXiv:2402.19155, 2024. doi:10.48550/arXiv.2402.19155.


                                                     23
[18] F. Störtz, C.-A. Stan, A. Dinu, S. Servia-Rodríguez, M. Gaman, C. Miron, E. Raff, Large Byte Model:
     Teaching Language Models About Compiled Code, arXiv preprint arXiv:2606.02834, 2026. doi:10.
     48550/arXiv.2606.02834.
[19] Q. McNemar, Note on the Sampling Error of the Difference Between Correlated Proportions or Per-
     centages, Psychometrika 12 (1947) 153–157. doi:10.1007/BF02295996.

[20] W. G. Cochran, The Comparison of Percentages in Matched Samples, Biometrika 37 (1950) 256–266.
     doi:10.1093/biomet/37.3-4.256.
[21] S. Holm, A Simple Sequentially Rejective Multiple Test Procedure, Scandinavian Journal of Statistics
     6 (1979) 65–70.

[22] F. Li, V. Paxson, A large-scale empirical study of security patches, in: Proceedings of the 2017
     ACM SIGSAC Conference on Computer and Communications Security, ACM, 2017, pp. 2201–2215.
     doi:10.1145/3133956.3134072.




                                                   24

