> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Do Language Models Still Need the Compiler? Direct Editing of Executables and the Decoding Bottleneck — Intermediate

## The problem

Patching software without source code is a routine but painful reality. Sources get lost, builds become unreproducible because toolchains or
dependencies moved on, or the binary comes from a third party that will not share code. In those cases the executable itself has to be changed, and
the usual answer is binary rewriting, a family of tools that recover control flow, insert detours called trampolines, or decompile and recompile.
Those tools work, but they keep the hard step — encoding correct new machine instructions — inside hand-written algorithms, and they often need
heavyweight analysis before any byte can move.

This paper asks whether a language model can take over that encoding step directly, with no compiler, assembler, or rewriting tool in the loop. The
setting is deliberately stark: the model sees a small stripped AArch64 Linux executable written out as bits, plus a one- or two-sentence request such
as raising a limit from 10 to 20, and it must return search-and-replace edits on those bits. The edited file is then run as is against hidden tests,
so there is no second chance to fix a near miss. That strictness is the point, because it separates understanding what to change from being able to
write bytes the processor will accept.

The practical question is where such a workflow breaks. Is the hard part reading the bits back into instructions, finding the right place among
headers and data, writing a correctly encoded replacement, or keeping the rest of the program working? The study isolates those steps by varying two
prompt factors across the same tasks: how much source context is shown, and whether an objdump disassembler listing — the same bytes already
translated into addressed assembly text — is included. The gap between performance with and without that listing becomes the central diagnostic of the
work.

## Main ideas

1. **Direct-editing evaluation as a controlled experiment.** The paper defines a task as one behaviour-change request on one small executable with 5–8
   hidden tests, always presents the executable as ordered bits, and scores every run through the same four ordered checks. By crossing five source-
   information levels with two listing states it creates 10 identical-task conditions, so any gain from the listing on otherwise identical prompts can
   be read as the cost of decoding. Failed runs are then mapped to locating the wrong region, writing the wrong replacement, or breaking untouched
   behaviour, which turns vague failure into a step-by-step diagnosis.

2. **Two bottlenecks, not one.** The headline conceptual split is between a decoding bottleneck — turning raw bits into instructions, addresses, and
   section structure — and a second editing bottleneck — producing a complete, applicable, and correct patch once those instructions are already given
   as text. The listing is used as the instrument that removes the first bottleneck while leaving the second in place. This matters because the two
   bottlenecks demand different fixes: the first is cheaply removed with existing tools, while the second points at model capability, output budget,
   and careful encoding of fields.

3. **Change kind and edit form reveal what transfers.** The 100 tasks are grouped into value changes that alter a constant, decision changes that
   alter a test or choice, and insert-logic changes that add missing behaviour such as a guard or clamp, with reference fixes ranging from 1 to 49
   bytes. Solved runs are further classified against the bytes of the recompiled fixed program: identical to the compiler, different instruction bytes
   that are shorter or longer, or data-only edits that reach new behaviour without touching code at all. That classification exposes smaller-than-
   compiler patches and creative through-the-data solutions that a solve-rate alone would hide.

4. **A four-element practical method derived from failures.** From watching all 100 tasks the author distils a pipeline: run the disassembler before
   the model, check byte order with a deterministic tool, judge edits against both hidden tests and compiler bytes, and set the output-token limit
   high enough for the model to finish decoding when it must. Each element is tied to an observed failure mode, from byte-order slips where listing-
   order bytes are searched in file order, to single-bit errors in condition or register fields, to runs cut off mid-decode. The method is explicitly
   presented as observed rather than proven, so it needs testing on held-out tasks.

## How it works

Each task starts from two short C programs of 10–15 lines, the original and the modified version, plus a shared 28-line runtime that provides start-up
code and basic output without a C library. Both are built for AArch64 with GCC 12.2.0, a widely used open-source C compiler, using flags including
`-O1 -static -nostdlib -ffreestanding -fno-inline -falign-functions=64` and then stripped of symbol names. The alignment flag is important because it
starts every function on a 64-byte boundary, leaving padding made of no-operation instructions after most functions, and that padding later becomes
free space where new logic can be written without moving the file. The resulting executables are tiny, between 1,480 and 1,592 bytes with a mean of
1,526, so the whole file fits in a prompt as bits at about 9 characters per byte, yet the code to change still sits among headers, constants, and
tables.

The prompt is the same text for every model: a short format note describing a little-endian statically linked executable with no symbols, then the
change request, then optional source information, then the optional listing, then the full executable as 8-bit groups in file order, then the answer
format. Source information has five levels, from A with nothing, through B with header declarations and one-line comments, C with an older source
version that differs on the touched line in 65 of 100 tasks, D with the exact source file as compiled, to E with only the diff of the desired change.
The listing, when present, is objdump output — a standard Linux disassembler — pasted as text with section table, disassembled code, and read-only
data dumps, where each 4-byte instruction appears as one hexadecimal number most-significant-byte first, which is the reverse of file order and the
source of later slips.

The model answers once, with no tools and no revision, under a 60,000-token output limit, except for Nemotron-3 Super, a large open-weight model in
the comparison, which its provider stops at 32,768 tokens. The answer must end with a single JSON object of the form `{"edits": [...]}` holding old-
new byte-string pairs, where each old string must occur exactly once in the original file, the new string must have the same byte length so file size
never changes, and edits must not overlap. Hexadecimal pairs are accepted alongside bit groups so the listing format itself is not penalised. All
edits are located in the original file and applied together; if any rule is violated the run is scored as not applicable without ever reaching tests.

Scoring applies four checks in order, and the first failure names the outcome. First, did output finish before the limit, else cut; second, does the
answer contain an edit, else no edit; third, can the edit be applied cleanly, else not applicable; fourth, does the edited executable pass every
hidden test, else one of three test failures. Each task has 5–8 hidden tests averaging 6.2, split between new-behaviour tests and old-behaviour
regression tests that run the edited binary in a network-free container with a 2-second limit and compare output and exit status against the compiled
fixed source. A region defined as the changed function or data, or 8 bytes on each side when no symbol covers it, then attributes test failures to
locating when no changed byte lands inside, to writing when the region changed but new behaviour still fails, and to preserving when only old
behaviour fails.

## Evidence & results

Six models from six developers were tested identically, each for 500 runs with bits only and 500 with the listing, giving 6,000 runs total over 100
tasks in 20 families of five. With bits only the spread is enormous: Claude Opus 5.5, Anthropic's flagship reasoning model, solves 491 of 500 runs
(98%), DeepSeek-V4.1-Flash, a cost-efficient model served via Nebius in this study, solves 238 (48%), while gpt-oss-120b solves 89 (18%), Qwen3-235B
solves 69 (14%), MiniMax-M3 solves 47 (9%), and Nemotron-3 Super solves 25 (5%). Adding the listing transforms the picture for five of six:
DeepSeek-V4.1-Flash jumps to 490 of 500 (98%), gpt-oss-120b to 190 (38%), MiniMax-M3 to 142 (28%), Qwen3-235B to 112 (22%), and Nemotron-3 Super to 90
(18%), while Claude Opus 5.5 moves only to 498 (100%). Paired McNemar exact tests on the 500 per-model pairs that differ only in the listing are
significant after Holm correction at p < 0.001 for every model except Claude Opus 5.5, where 9 runs solve only with the listing against 2 only with
bits (p = 0.720), and task-level counts show many more tasks gaining levels than losing them, for example 85 up versus 1 down for DeepSeek-V4.1-Flash.

Source information, by contrast, moves results only narrowly and only without the listing. Cochran's Q test over the five levels with tasks as blocks
finds an effect for DeepSeek-V4.1-Flash with bits only (Q 27.9, adjusted p < 0.001, about a 27-point spread from level A with nothing to level D with
full source, roughly half its 50-point listing gain) and for Claude Opus 5.5 with bits only (Q 19.2, adjusted p = 0.009, 94 solved at A, 97 at B, 100
at each of C, D, and E), with no detectable level effect in any other model-by-listing condition at 100 runs per level. Even level B, which gives only
declarations plus comments and no code bodies, comes close to full source for DeepSeek-V4.1-Flash, while the exact diff at level E counterintuitively
solves slightly fewer than full source, suggesting that surrounding context helps the model finish within budget.

What gets solved depends strongly on what the reference fix touches. With bits only, five models solve data-only tasks far more often than instruction
tasks, and the three weakest — gpt-oss-120b, Qwen3-235B, and Nemotron-3 Super — solve almost nothing outside the three data families V3 for text
constants, V5 for table entries, and D1 for swapped texts, plus D7 for a negated modulo test where the winning move swaps two printed strings through
the data instead of changing the branch. Concretely, 20 of gpt-oss-120b's 26 solved instruction-task runs with bits only change no instruction at all.
With the listing the four weaker models crack part of the value and decision instruction runs but still solve at most 6.3% of the 175 insert-logic
runs that must add new checks, while DeepSeek-V4.1-Flash and Claude Opus 5.5 solve nearly all runs of every kind. Larger reference edits are also
harder for the weaker four: gpt-oss-120b with the listing solves most 1-byte fixes but few at 17 or more bytes, and within value changes the small V1
and V4 families at 2–7 bytes are solved far more often than V2 and V6 at up to 29 bytes.

Where runs fail shifts once decoding is removed. Of 3,519 unsolved runs only 548 even reach hidden tests; the rest are cut off, inapplicable, or
empty, with output-limit cuts dominating for Nemotron-3 Super, MiniMax-M3, and bits-only DeepSeek-V4.1-Flash, and inapplicable edits dominating for
gpt-oss-120b and Qwen3-235B. Among runs that do reach tests, bits-only failures are mostly locating errors — 90 of gpt-oss-120b's 103 test failures
change no byte of the target region — while with the listing the dominant failure becomes writing, where the right region is touched with the wrong
new instruction. Pure preservation failures are rare as a sole cause, only 37 of 6,000 runs, although old-behaviour tests fail alongside new-behaviour
tests in more than half of runs that reach tests. Decoding also costs tokens and money: DeepSeek-V4.1-Flash uses about 83% fewer mean output tokens
with the listing, with about half its bits-only runs hitting the limit versus none with the listing, and one worked D2_04 example drops from 49,516
tokens to 3,730 tokens; at list prices a solved run costs about 0.11 USD bits-only versus 0.012 USD with the listing, while Claude Opus 5.5 is
shortest in both modes at 1,363 versus 1,058 tokens and costs slightly more with the listing because added input tokens outweigh its already short
output.

Two finer observations complete the picture. Byte-order slips, where an edit copies a 4-byte word in listing print order most-significant-byte first
instead of file order least-significant-byte first, explain a quarter to nearly two thirds of not-applicable runs with the listing for the four weaker
models (47, 106, 23, and 52 slips against zero for DeepSeek-V4.1-Flash and Claude Opus 5.5), and mechanically reversing those slips would solve 65
stored runs yet still leave the four far behind the top two. Meanwhile passing edits are often leaner than recompilation: DeepSeek-V4.1-Flash changes
fewer bytes than the compiler in 171 of 416 solved instruction runs with the listing, and Claude Opus 5.5 does so in about half its solved runs in
both modes, for example by dropping frame-pointer setup and jumping to code that already prints an error instead of emitting the compiler's 49-byte
guard. Claude Opus 5.5's 11 failures in 1,000 runs are never wrong-place errors but single-bit encoding details, eight in family I5 keeping a signed
greater-than condition where an unsigned higher condition is needed plus two in D5_02 with a one-bit register field and one miscounted 12-versus-13
NOP run, a pattern confirmed by hexadecimal-input and repeat-call controls.

## How to apply it

If you maintain binaries without reliable sources, the immediate prescription is to never ask the model to decode raw bits on its own. Run objdump or
an equivalent disassembler first and paste its addressed disassembly and data dumps into the prompt alongside the bytes, because that single step
delivered the largest measured gain for five of six models and cut DeepSeek-V4.1-Flash's token cost by roughly a factor of eight. Treat that listing
as a required preprocessing stage in any patch pipeline, not as optional context, and budget input tokens for it accordingly.

Add a cheap deterministic guard before applying any model edit. Check that every old byte string occurs exactly once, that lengths match so file size
is preserved, and specifically that no 4-byte word appears in reversed listing order by automatically testing the byte-reversed form of each word.
That Table 4 rule catches the most common mechanical failure for weaker models at zero model cost and would have rescued dozens of runs in this study.
When an edit fails that check, either auto-correct byte order or return it to the model with the mismatch highlighted rather than executing it.

Measure candidate patches twice, once against behaviour and once against size. Keep the hidden-test discipline of new-behaviour plus old-behaviour
regression tests run in an isolated container, but also diff each passing edit against the compiler's bytes when a reference build exists, or against
the minimal surrounding region when it does not. Smaller-than-compiler fixes and through-the-data fixes are common among strong models and valuable
when patch footprint matters, so a pipeline that only counts pass or fail will miss the distinction between a surgical data swap and a full
instruction rewrite. Set the output limit high — 60,000 tokens in this study — when bits-only decoding is unavoidable, but prefer the listing plus a
modest limit, since strong models finish within a few thousand tokens once decoding is removed.

## Limitations & open questions

The scope is intentionally narrow, and that narrowness bounds every claim. All executables target AArch64, a fixed-width instruction set where every
instruction is 4 bytes so replacement never shifts what follows, all are about 1.5 KB with code making up 42–45% of the file, and all reference fixes
overwrite bytes without changing file length, with 34 of 35 insert-logic fixes writing into alignment padding that real binaries may not offer.
Without such padding new code would need a code cave of unused bytes, a new section, or a trampoline jump out and back with correctly encoded branch
offsets, none of which this design tests. Variable-length architectures such as x86-64, where in-place edits must pad or rearrange neighbours, and
larger binaries where the target sits among far more bytes and prompts exceed context unless a tool selects one function or section, remain open scale
questions.

Measurement choices also leave room for doubt. The listing changes representation and decoding at once, so its gain includes both easier reading and
actual instruction recovery; only Claude Opus 5.5 received a hexadecimal-dump control to separate the two, where six of nine bits-only failures stayed
unsolved in hex. Each model tokenises bit strings differently so identical prompts yield different input-token counts, quoted texts in families V3 and
D1 make data targets searchable in a way instruction targets are not, and single-attempt sampling with different run dates, default sampling settings,
and a lower 32,768-token cap for Nemotron-3 Super means luck and budget confound some gaps. The paired McNemar analysis treats five pairs sharing one
task as independent, mitigated by task-level up-down counts and a logistic-regression check that agrees where it can be fitted, but small level-to-
level spreads at 100 tasks per level remain indistinguishable from chance.

The hardest forward work is defined by the failures of the best model. Claude Opus 5.5's remaining errors point to three untested hard kinds:
properties the request implies without naming, such as signedness, register width, or flag-setting encoded in one or two bits; instructions with many
packed fields such as conditional compares, bit-field moves, and logical operations with immediates; and long runs of repeated bytes near the change,
such as padding or constant tables, that are easy to miscount. The four pipeline elements themselves were observed on all 100 tasks with nothing held
out, so the honest next step is a preregistered test on fresh tasks, larger binaries, and those may-stay-hard families, with the first two elements
implemented as tools, the third as a dual behavioural-plus-byte measure, and the fourth as a fixed budget.
