[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Task format: bit-level edits to the executable
**In one sentence:** A task gives the model a change request plus the executable as bits and asks for search-and-replace bit edits that keep the file length and pass hidden tests, on AArch64 where each instruction is a 32-bit word stored least-significant-byte-first.
## Key points
- A task is one change request on one small program, scored by hidden tests: the edited executable must pass every hidden test, with no compilation step ("Run as is: nothing is compiled").
- The toy example changes four bits so the instruction returns 20 instead of the old constant (old `01000000 00000001 10000000 01010010` → new `10000000 00000010 10000000 01010010`), keeping the file length identical.
- On AArch64 every instruction is a 32-bit word stored least-significant-byte-first; the word packs operation, registers, immediate value and condition fields, so one field change alters a few bits (e.g. signed `gt` vs unsigned `hi` compares differ in one bit).
- The disassembler listing (`objdump`: address + word in hexadecimal, most-significant-byte-first — the reverse of file order) is absent in half the runs and pasted as text in the other half.
- Direct editing hands the encoding of new instructions to the language model, unlike static rewriters (E9Patch trampolines on x86-64, Scribe via recompiled decompiled code) where an algorithm encodes them.
- No prior work found has a language model edit the bytes of an executable itself: prior work reads bytes (bGPT next-byte prediction, Large Byte Model malware questions) or writes text later assembled (LLM Compiler, SuperCoder).
- The study runs 6,000 runs (6 models × 100 tasks × 10 conditions per task); tasks form 20 families of 5, split into value changes (6 families, 30 tasks), decision changes (7 families, 35 tasks) and insert-logic changes (7 families, 35 tasks).
- The reference solution only overwrites bytes and never changes file length (1–49 bytes changed); for 15 tasks (families V3, V5, D1) it changes only data bytes, for the other 85 it also changes instruction bytes.
---
## Toy task: four bits change the behaviour
**Covers:** chunk opening example + Figure 1

The chunk opens on one toy task: old behaviour vs new behaviour expressed over bit patterns, with the changed instruction highlighted.

- Old bits: `01000000 00000001 10000000 01010010`; new bits: `10000000 00000010 10000000 01010010`.
- Claim in chunk: "Four bits change: the instruction now returns 20. The file keeps its length."
- Scoring shown beside the example: run `./prog 15 → 30` labelled "Solved / every hidden test passes"; `./prog 20 → 40` for the edited executable; counter-examples `./prog 21 → too big` and `./prog 5 → 10` for old behaviour.

Figure 1 (described in words — no `![](images/...)` embed present in the chunk, and the wiki `images/` folder is empty): a three-panel design diagram. (a) A change request, the C source and the compiled executable drawn with one mark per 1-bit, with the instruction holding the constant highlighted. (b) The prompt: the change request and the executable as bits are always given; source information takes one of five levels A–E; the disassembler listing is absent or pasted as text — 10 conditions per task. (c) The model answers with search-and-replace edits on the bits; a run is solved when the edited file passes every hidden test.

> "Figure 1: The design of the study on one toy task. (a) A change request, the C source and the compiled executable, drawn with one mark per 1-bit; the instruction that holds the constant is highlighted. (b) The prompt: the change request and the executable as bits are always given, the source information takes one of five levels, A to E, and the disassembler listing is absent or pasted as text, which gives 10 conditions per task. (c) The model answers with search-and-replace edits on the bits, and a run is solved when the edited file passes every hidden test."

## Executables and their encoding
**Covers:** §2.1

- "An executable holds the machine code of a program together with headers, constants and texts, grouped in sections that the operating system loads into memory."
- "On AArch64, the architecture of this study, every instruction is a 32-bit word, and the file stores it with its least significant byte first."
- "The word packs several fields, such as the operation, the registers, an immediate value or a condition. A change to one field changes a few bits of the word and leaves the others as they are."
- Example given: "The conditional set that compares with sign (gt) and the one that compares without sign (hi), for instance, differ in one bit, a difference that Section 4.5 meets in the failures of one model."
- "A disassembler such as objdump reads the sections and prints each instruction as text, with its address and its word in hexadecimal. It prints the word with its most significant byte first, the reverse of the order in the file."
- "Half of the runs of this study receive this output as the disassembler listing, a condition that Section 3.3 defines."

## Changing a program without its source
**Covers:** §2.2

- "Binary rewriting changes an executable when its source code is not available, for instrumentation, hardening or patching [1]."
- "Most static rewriters first recover the control flow of the program, because moving an instruction changes the targets of the jumps that reach it."
- "E9Patch avoids that step on x86-64: it leaves the other instructions in place and inserts jumps to new code, called trampolines [3]."
- "A comparison of ten x86-64 rewriters on 3,344 binaries measures which inputs each tool can rewrite and whether the rewritten programs keep working [4]."
- "Scribe patches a binary by recompiling its patched decompiled code [2]. In all of these tools, an algorithm encodes the new instructions. Direct editing gives that step to a language model."

## Language models below the source code
**Covers:** §2.3 + Figure 2

Figure 2 (described in words — no `![](images/...)` embed in the chunk): concentric rings of program representation with machine code at the centre and source code outermost ("towards the centre: closer to the machine"); each prior work sits on the lowest level its model handles, left side when the model reads at that level, right side when it writes at it; this study alone reads and writes machine code itself.

> "Figure 2: Where models work on programs. Each ring is a level of program representation, with the machine code at the centre. Each prior work sits on the lowest level its model handles directly: on the left when the model reads at that level, on the right when it writes at it. In the nine works shown, the final bytes come from a compiler or an assembler, or no bytes are written. In this study the model reads and writes the machine code itself."

Prior-work map as stated in the chunk:

| Level | Work | Reads / writes |
|---|---|---|
| Source code | Ma et al. [5] | generates source code |
| Source code | Vallecillos-Ruiz et al. [6] | repairs source code |
| Source code (execution traces) | Abdollahi et al. [7], Shang et al. [8] | traces / simulates execution |
| Binary understanding | Shang et al. [8], BinMetric [13] (six binary analysis tasks incl. decompilation and assembly generation) | reads |
| Stripped binaries | ReSym [14] (recovers names/types of variables and data structures) | reads |
| Assembly | Li et al. [9] (detects security patches), Nova [15] (generative model for assembly) | reads |
| Assembly → source | LLM4Decompile [10], PCodeTrans [11] (pseudocode → source) | reads |
| IR / assembly (writes text, assembler makes bytes) | LLM Compiler [12] (optimises IR and assembly), SuperCoder [16] (assembly faster than optimising compiler output) | writes text |
| Raw bytes (reads only) | bGPT [17] (next-byte prediction; CPU-operation simulation, music-format conversion), Large Byte Model [18] (byte vocabulary; malware family and architecture from raw bytes) | reads |

Closing claim: "None of the works found for this study has a language model edit the bytes of an executable itself, which is the setting this study measures."

## Study design and tasks
**Covers:** §3–§3.1

Research questions (verbatim):

- "RQ1. How does the number of runs solved change with the level of source information in the prompt, with and without a disassembler listing?"
- "RQ2. Which kinds of change do models achieve at machine level (change a value, change a decision, insert logic), and for which does the number of runs solved fall?"
- "RQ3. At which step does a failed run fail: locating the place in the sequence, writing the new instruction with the right encoding, or preserving the rest of the program?"

Scale: "A run is one model, one task and one condition, scored once. The study has 6,000 runs: 6 models, 100 tasks and 10 conditions per task."

Task structure:

- "A task is one change request on one small program, with the program's executable and a set of hidden tests. There are 100 tasks in 20 families of 5" (task named family + number, e.g. "D2_04 is the fourth task of family D2"; the 5 tasks of a family apply the same kind of change with different names, constants and messages).
- Three kinds of change (the RQ2 factor): "In a value change (6 families, 30 tasks) the program must use a different constant, such as a threshold of 84 instead of 56. In a decision change (7 families, 35 tasks) a test or a choice must change, such as a smaller-than test that becomes a greater-than test. In an insert logic change (7 families, 35 tasks) the program must gain behaviour it lacks, such as a guard against division by zero or an upper clamp."
- Reference solution: "It overwrites bytes and never changes the length of the file. It changes between 1 and 49 bytes" (per-family count in Table 1, not in this chunk). "For 15 tasks (families V3, V5 and D1) the reference solution changes only data bytes, such as texts and table entries. For the other 85 it also changes instruction bytes."
- Generation: "The tasks come from fixed generation rules with a fixed random seed. For each family the generator writes 8 candidates with random parameters, compiles them, and keeps the first 5 that pass the validity checks." Validity requires: same file length as original; original fails ≥1 new-behaviour test, passes every old-behaviour test; old-behaviour tests exist; reference solution passes every test; stated outputs hold on the programs.
