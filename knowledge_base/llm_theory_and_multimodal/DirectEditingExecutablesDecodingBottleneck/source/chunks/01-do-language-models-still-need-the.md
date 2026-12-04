# Do Language Models Still Need the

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
