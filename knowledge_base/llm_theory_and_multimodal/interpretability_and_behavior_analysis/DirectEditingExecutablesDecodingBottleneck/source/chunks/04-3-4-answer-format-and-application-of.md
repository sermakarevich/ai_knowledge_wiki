# 3.4. Answer format and application of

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
