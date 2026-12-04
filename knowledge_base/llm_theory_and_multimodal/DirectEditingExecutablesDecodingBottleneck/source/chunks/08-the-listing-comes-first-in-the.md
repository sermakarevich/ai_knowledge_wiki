# The listing comes first. In the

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
