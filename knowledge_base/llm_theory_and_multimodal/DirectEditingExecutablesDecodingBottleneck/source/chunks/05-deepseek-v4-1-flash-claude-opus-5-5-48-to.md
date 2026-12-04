# DeepSeek-V4.1-Flash Claude Opus 5.5 48 to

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
