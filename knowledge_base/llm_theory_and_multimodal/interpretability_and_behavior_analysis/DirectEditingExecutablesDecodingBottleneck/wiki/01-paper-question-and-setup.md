> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Paper question and setup: can a language model edit an executable directly?
**In one sentence:** The paper asks whether a language model can change a compiled program by editing its bytes with no compiler in the loop, and tests six models on 100 tasks (6,000 runs) where each model gets a ~1.5 KB AArch64 executable as bits plus a short change request and answers once with search-and-replace edits on the bits.
## Key points
- The motivating context is maintenance without source code: the source is lost, the build cannot be reproduced, or the program comes from a third party, so the executable itself must be patched.
- The tested case is called "direct editing": the model receives a small executable written out as bits (8 per byte) and a one- or two-sentence behaviour-change request, with no tools available.
- Methods per the abstract: six models each answer once per task, without tools and under an output limit, with edits on the bits; hidden tests run the edited file; over 100 tasks and 6,000 runs the prompt varies in source information and in whether it adds a disassembler listing.
- Each run is scored by four checks applied in order (Section 3.5 per the chunk), and a failed test is attributed to locating the code, writing the new instruction, or preserving the rest of the program.
- Headline result preview in this chunk: with bits only the models solve 5 to 98 percent; the listing raises runs solved for five models (McNemar, adjusted p < 0.001) and takes DeepSeek-V4.1-Flash from 48 to 98 percent.
- Claude Opus 5.5 solves 98 percent (491 of 500 runs) with the bits only, and ten of its 11 failures are one bit off the compiled change.
- Two bottlenecks are named: decoding the bits into instructions, and producing a correct edit once the instructions are given; source information changes the result for two models, both with the bits only.
---
## Context: changing software without source code
**Covers:** Title block Context statement + §1 paragraph 1

Sometimes the executable is all that exists: the source is lost, the build cannot be reproduced, or the program comes from a third party. Changing a program without its source code is the subject of binary rewriting [1]. Patching then works on the executable itself, for instance by decompiling it, patching the decompiled code and recompiling it [2]. This paper instead asks about software understanding and reengineering at executable level:

> "can a language model change a compiled program by editing its bytes, with no compiler in the loop?"

The tested case is called "direct editing."

## Objectives and methods
**Covers:** Title block Objectives and Methods statements + §1 design summary

Objectives (verbatim in structure): "To measure how often language models change the behaviour of a small executable by editing its bits, with and without source code and a disassembler listing, and where failed runs fail."

Methods (verbatim in structure): "Six models receive an AArch64 executable of about 1.5 kilobytes, written as bits, and a short change request. Each answers once, without tools and under an output limit, with edits on the bits; hidden tests run the edited file. Over 100 tasks and 6,000 runs, the prompt varies in source information and in whether it adds a disassembler listing."

Prompt factors stated in the chunk:

- Source information in five levels from none to the exact change.
- Disassembler listing off or on; the listing shows the same bytes as instructions with their addresses and the sections of the file.
- The chunk defines: "with the listing" for runs whose prompt includes it, and "with the bits only" for runs whose prompt does not, at any level of source information.

Evaluation stated in the chunk: 100 tasks in 20 families gives 6,000 runs; three research questions in Section 3 concern source information and the listing, the kind of change, and the step at which a run fails.

## Figure 1: design on one toy task (described, not embedded)
**Covers:** §1 "Figure 1 shows the design on one toy task" + chunk lines 97–136

The chunk contains the Figure 1 caption/content as text but no `![](images/<file>.png)` embed, and the wiki `images/` folder is empty, so there is no figure file to embed; the figure is described here in words:

- Panel a ("The task"): change request "Raise the limit from 10 to 20." next to an executable shown as all 12,288 bits (dark = 1), with header / code / data / tables regions; the C source `int limit(void) { return 10; }` compiles (arrow labelled "compiler") to a bit pattern; the note says the instruction that returns 10 holds the value in underlined bytes, shifted, so `00001010` never appears.
- Panel b ("The prompt"): change request always shown; executable as bits always shown ("All 1,536 bytes, with no markers"); source information in one of five levels (A none, B headers e.g. `int limit(void);`, C older source, D source file as compiled, E diff e.g. `-return 10; +return 20;`); disassembler listing off or on (example line `4002c0: 52800140 mov w0, #0xa // #10`, described as "The same bits, already translated to instructions"); "10 conditions per task" across the A–E by listing grid; model labelled "Language model, text in, text out; no tools; one attempt".
- Panel c ("The answer and its score"): answer is an "EDIT ON THE BITS, search and replace" evaluated by "HIDDEN TESTS" (text cut off at the chunk boundary).

## Results preview and the two bottlenecks
**Covers:** Title block Results and Conclusion statements + §1 results summary

Results as stated in this chunk:

- With the bits only, the models solve 5 to 98 percent.
- The listing raises the runs solved for five models (McNemar, adjusted p < 0.001) and takes DeepSeek-V4.1-Flash from 48 to 98 percent; the other four solve at most 38 percent with it.
- Claude Opus 5.5 solves 98 percent (491 of 500 runs) with the bits only, and ten of its 11 failures are one bit off the compiled change.
- The pattern holds with no source code; source information changes the result for two models, both with the bits only.
- With the bits only, five models solve data edits far more often than instruction edits.

Conclusion as stated in this chunk: "Whether a model still needs the compiler depends on the model: one edits these executables with the bits alone, one needs only a disassembler, and four fail most runs even with it."

Two bottlenecks named in the chunk:

1. The decoding bottleneck: turning the bits into instructions, measured by the gain from the listing (runs that fail with bits only and are solved with it); the chunk notes the listing also changes the form in which bytes are shown, so the gain includes that change, a limit stated in Section 5.4.
2. Producing a complete, applicable and correct edit once the instructions are given, read in the runs that stay unsolved with the listing: most fail before the tests by reaching the output limit or giving an edit that cannot be applied.

Practical implication stated in the chunk: "For patching without source, a disassembler should run before the model."

## Contributions, keywords, artefact
**Covers:** §1 contributions list + Keywords + artefact lines

Contributions listed in the chunk:

- An evaluation design for direct editing of executables: tasks with hidden tests, executables given as bits, five levels of source information, a disassembler listing as a second factor, and a scoring procedure naming the step of failure; 100 tasks, 6,000 stored runs and scripts in the Section 3.8 artefact.
- A measurement of six models on 100 tasks separating the listing effect (five models gain) from the source-information effect (two models, both with bits only).
- A characterisation of the decoding bottleneck with its output-token cost, plus the second bottleneck (complete, applicable, correct edit once instructions are given).
- An account of failure locations by change kind and step, including the byte-order slip (an edit copying an instruction in the listing's byte order, the reverse of the file's) and edits shorter than the compiler's.
- An account (Sections 4.5 and 5.2) of the near-perfect bits-only model's failures and task kinds for a harder evaluation.
- Implications for practice, scale and method, stated as implications of the results and not as tested claims.

Keywords (verbatim): "large language models, software maintenance, binary patching, executable editing, machine code, empirical study."

Artefact (verbatim): "Tasks, runs and code https://doi.org/10.5281/zenodo.24449739".

Bibliographic line in chunk: "arXiv:2611.35246v1 [cs.SE] 25 Nov 2026", author "Camilo Chacón Sartori, Apeiron Intelligence, Spain · camilo.chacon@apeironagents.tech".
