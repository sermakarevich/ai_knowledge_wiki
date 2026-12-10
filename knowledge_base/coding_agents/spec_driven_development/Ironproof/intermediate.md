> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]
# IRONPROOF: COBOL-to-Python Transpilation with SMT-Based Equivalence Checking — Intermediate
## The problem
COBOL still runs core banking and government ledgers, where a quiet change in computed
amounts can move real money without tripping any test. Modernization means re-expressing
decades-old business logic in a language such as Python, but the teams fluent in both
ecosystems are scarce, and each re-expression risks regressions that look almost right.
The failure mode that motivates this work is translation that is correct on most inputs
and wrong on a few. Language models can produce such translations with no guarantee
attached, and conventional tests can miss the exact inputs where they diverge.
The paper makes this concrete with a tax-bracket program where replacing
a less-than-or-equal boundary with a strict less-than passes ordinary test incomes yet
produces a different tax amount at the exact boundary income. Testing misses the boundary
while the solver surfaces a concrete witness, which is the gap between sampling inputs
and quantifying over them.
Formal translation validation offers the alternative: instead of trusting tests, prove that
the new program computes what the old program computes, or return a counterexample showing
where it does not. The difficulty is that COBOL picture clauses, group items, and related
data-model features have no direct counterpart in Python, and existing verification
infrastructure does not natively support COBOL.
Ironproof therefore narrows the question rather than claiming full migration: within
industrial modernization efforts, it asks whether translated business logic computes what
its own representation of the original COBOL computes, and it refuses to certify anything
outside that checked fragment.
## Main ideas
1. **Rule-plus-solver pipeline with an unevaluated repair loop:**
normalize and parse COBOL, generate Python by deterministic rules, encode
both sides as solver formulas, check for divergence, and optionally feed
a counterexample back to a language model. The feedback loop is described
but left unevaluated, so the measured system is the rule-based generator
plus the checker.
2. **Typed intermediate representation with explicit scope:**
preprocessing resolves copybooks, structural parsing separates Data
Division declarations from Procedure Division paragraphs and main body,
and picture strings become typed ranges. The parser recognizes arithmetic,
data movement, branching, and multi-way selection plus bounded compositions
as encodable, detects loops, calls, embedded SQL, file operations, and
unconditional jumps without encoding them, and flags string, table,
overlay, packed-decimal, condition-name, and nesting features rather than
silently ignoring them.
3. **Independent two-sided symbolic encoding:**
the COBOL side of each query is built from the parser representation while
the Python side is built by independently re-parsing the emitted Python
source and encoding its syntax tree. The two encoders share the parser but
not the generator, so the query can fail exactly when generation diverges
from the representation. Absence of divergence yields a machine-checkable
certificate recording its input domain, presence of divergence yields a
concrete counterexample, and solver timeouts are reported as partial
rather than proved.
4. **Emission-fidelity guarantee with measured limits:**
because both sides inherit the same parser, a proof establishes that
generated Python computes what the representation says COBOL computes,
not fidelity of parsing itself nor behavior of the runnable artifact as
executed. Fully modeled programs are separated from cases where unmodeled
constructs are flattened identically on both sides, and determinism is
enforced by sorting environment merges and fixing hash seeds.
5. **Picture-bounded overflow detection beyond equivalence:**
a COBOL-only analysis asks whether any output can be driven outside its
picture-declared range under symbolic inputs. This surfaces latent
truncation risk where unbounded arithmetic diverges from store-time
truncation behavior that the equivalence encoding does not model, and it
is reported as an upper bound for ranking rather than a per-site defect
verdict.
## How it works
Fixed-format COBOL is first normalized by removing comment lines, extracting the code area,
and uppercasing the result into a flat token stream for recursive-descent parsing. Copybook
directives are resolved by searching configured directories and inlining the referenced text,
which matters because production programs factor shared data definitions into such files.
The parser then builds a program structure holding the program name, a dictionary of typed
variables, a dictionary of named paragraphs, the main procedure body, resolved copybook
references, and flags recording whether SQL, file operations, or jumps are present.
Python generation is deliberately rule-based rather than model-based. Arithmetic becomes
Decimal-typed computation, working storage becomes dataclass state, and conditionals and
multi-way branches map onto Python control flow by fixed templates. Where a name cannot be
mapped to a Python identifier or the emitted text would not compile, the generator refuses
to emit rather than emitting untrusted code.
Refusal is therefore a visible outcome, not a crash, and fitness for verification is decided
downstream rather than assumed from successful emission.
Verification encodes both programs as formulas over shared symbolic inputs and asks whether
any input witnesses a difference in a corresponding output. The COBOL encoding comes from
the parser representation and the Python encoding from the emitted source text, so a generator
defect that changes computed values can make the query satisfiable.
The solver response determines the verdict: unsatisfiable means no diverging input exists inside
the modeled domain and produces a certificate, satisfiable means a diverging input exists and
produces a witness for repair, and unknown from timeout means the affected outputs stay
unverified. Programs whose COBOL side yields no encodable output never enter this path, and
outputs depending on unmodeled constructs upstream are marked unverified rather than proved.
## Evidence
Benchmark composition sets the denominator for everything that follows.
The full suite holds 2,345 programs in total compared with any single-source
subset, comprising 1,632 GnuCOBOL compiler tests compared with 440 generated
variations, plus 113 dscobol enterprise programs compared with 69 NIST validation
programs, 60 hand-written and stress programs compared with 31 community programs.
Parsing completes on all 2,345 of 2,345 programs compared with zero parse
crashes, while Python emission completes on 1,945 of 2,345 programs, an
82.9% emission rate of the full benchmark compared with 400 refusals from
unmappable names or uncompilable text.
Only 782 of 2,345 programs enter checking because the COBOL side yields at
least one encodable output, compared with 1,563 of 2,345 programs, or 66.7% of the benchmark,
yielding no encodable output from file operations, embedded SQL, loops, and string handling.
Of the 782 of 2,345 programs in the checking path, 606 of 782 are proved
equivalent compared with 101 of 782 partially verified, 75 of 782 pipeline
failures, and 0 of 782 refuted.
The headline proof rate is therefore 606 of 782, or 77.5% of the checking
path, compared with 85.7% of the 707 programs where a decision procedure
terminates; the paper headlines the former because the latter excludes
its own pipeline failures.
The 101 of 782 partial verdicts divide into 89 blocked upstream compared with 8
with no Python-side value, and 2 corrupted models compared with 2 witnesses outside any
declared input range.
The 75 of 782 failures are the pipeline's own defects compared with out-of-scope
inputs, dividing into 27 COBOL-encoding exceptions compared with 47 generator refusals
and 1 Python-side encoding failure of 75 total failures.
Provenance changes the headline sharply. Independently authored programs
prove at 153 of 291, or 52.6% of that population, compared with 453 of 491,
or 92.3% of generated or self-written programs, so the 77.5% of 782 overall
is a blend of the two populations compared with either population alone.
Of the 75 pipeline failures, 72 fall on independently authored code compared with 3 on generated or self-written code.
Counting only proofs complete for their program, excluding 37 of 606 proofs covering
a single execution of an open program that reads unmodeled input, lowers the
independent rate to 116 of 291, or 39.9% of that population, compared with
the 52.6% of 291 headline on that population.
Input quantification explains why: only 14 of 606 proofs quantify over an
input that a proved output depends on, compared with 37 of 606 open-but-unquantified
proofs, 15 of 606 with free inputs no proved output depends on, and 540 of 606 closed
programs with a single execution, most of them author-written.
Modeling completeness further bounds what the proofs transfer. Of the 606 proofs,
575 of 606, or 94.9% of proved programs, are fully modeled with no
loop, file operation, or collapsed guard, compared with 31 containing at
least one such construct flattened identically on both sides and therefore
established only as emission fidelity over that flattened representation.
A snapshot confrontation against the reference runtime found 24 of 49
confrontable independently authored proofs disagreeing with the runtime on
a variable inside the proof domain compared with 25 of 49 agreeing,
dominantly through store-time truncation that unbounded reals do not model,
while 18 of 49 showed the encoded Python model diverging from the emitted
runnable file, including 13 of 49 where the obligation agreed with the
runtime but the runnable artifact did not because its entry point called
an empty function.
On public business corpora the reach is near zero: 0 programs modeled end to end compared with 1 of 573 CardDemo paragraphs and 0 of 139 GenApp paragraphs, with missing copybooks and CICS, SQL, and jump obstacles able only to lower those counts further.
Cost and complementary analyses complete the picture. Encoding dominates
solving, with a mean encoding cost of 2797.39 ms compared with a median
encoding cost of 1.55 ms, and a mean check cost of 477.01 ms compared with
a median check cost of 0.61 ms, while parsing and emission means compared
with their medians stay negligible at about a millisecond or less.
The slowest encoding takes 296 seconds compared with 36 seconds for the
slowest check, and classifying the full suite plus re-running parsing and
emission takes 33 minutes on one core compared with millisecond medians per
typical proved program, almost all of it on a few very large programs.
Overflow analysis completes on 754 of 782 checking-path programs compared
with 28 encoding or query failures, flagging 167 of 754, or 22.1% of
analyzable programs, with at least one output drivable outside its picture
range, for 4845 flagged variables in total compared with 99 programs flagging
one variable compared with 31 flagging two and 37 flagging three or more, with
a maximum of 500 variables from one very large test program of 754 analyzed.
The language-model baseline, defined on the then-proved fragment of 586 programs compared with the current 606, proves 520 of 586 by model alone,
or 88.7% of that baseline set, compared with 38 confirmed errors and 28
unverifiable translations; on its 94 of 586 independently authored programs it
proves 40 of 94 compared with 54 of 94 failures, or 57% failed through
confirmed errors plus unverifiable outputs, concentrated as 27 of 53
GnuCOBOL failures compared with 7 of 16 NIST and 20 of 25 dscobol, with
error taxonomy of 21 of 38 initialization and counting errors compared with 10 of 38
conditional-logic and 7 of 38 arithmetic and type errors among the 38 confirmed cases.
## How to apply it
Use this pattern wherever a rule-based translation must be trusted further than tests can
reach: generate with fixed rules, re-parse the generated artifact independently, and let the
solver either certify the pair or return a concrete input that distinguishes them.
Keep refused emissions, partial verdicts, pipeline failures, and out-of-fragment programs as
distinct outcomes, because folding failures into the denominator or excluding them silently
changes what any reported rate measures.
Record each certificate with its input domain, and read closed-program proofs as claims about
one computation, open-but-unquantified proofs as claims about one execution of a program with
many, and flattened-construct proofs as emission fidelity rather than full equivalence.
Do not transfer a certificate to production without the checks this work leaves open. Confront
the proved pair against an actual COBOL runtime with a versioned harness, because unbounded
arithmetic, missing truncation and rounding, shared initial state, and entry-point mismatches
can all make a theorem true of the models yet false of the running systems.
Run the picture-bounded overflow analysis alongside equivalence, and treat its flags as
a ranking of narrow fields meeting unbounded arithmetic rather than a defect count.
For larger or stateful code, the prescribed extensions are versioned runtime reruns first,
then precise fixed-point encoding with bounded integers or bit-vectors, invariant-checked
loops, abstract interpretation of file and database effects, and paragraph-by-paragraph
compositional proofs, each keeping the same discipline: prove the computational core that can
be modeled, mark the rest unverified, and never report an unmodeled output as equivalent.
