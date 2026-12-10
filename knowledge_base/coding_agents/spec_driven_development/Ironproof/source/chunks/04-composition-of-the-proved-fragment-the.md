# _Composition of the proved fragment._ The

_Composition of the proved fragment._ The 606 proved programs
span all six benchmark sources: 440 generated construct variations,
126 GnuCOBOL compiler tests, 15 dscobol enterprise programs, 13
hand-written programs, 10 NIST CCVS85 programs, and 2 community programs. Generated and hand-written programs make up
74.8% of them, which reflects the encodable scope: most independently authored COBOL uses file I/O, loops, or string operations
outside the current encoding.

_Provenance of the proof rate._ A self-authored benchmark can be
written to favour the tool, so we separate the proof rate by who
wrote the code, over the _full_ _checking-path_ _denominator_, including our own failures. Of the 291 _independently authored_ programs
that enter the checking path (GnuCOBOL, NIST CCVS85, dscobol,
and community sources—not written by us), **153 prove equiva-**
**lent (52.6%)** ; none is refuted, 66 are partially verified, and 72 fail
inside our pipeline. _72 of the 75 pipeline failures fall on this inde-_
_pendent code_, where real-world constructs exceed what the current
encoding and generator handle. On the 491 programs we generated or wrote, 453 prove (92.3%), 35 are partially verified and 3
fail. That rate reflects programs that stay inside the encoder’s designed scope, and all 453 of those proofs are over closed programs;
this is why we do not headline it. On the independent side, 37 of
the 153 proofs cover a single execution of an open program (§5.3);
counting only proofs that are complete for their program, the independent rate is 116 of 291 (39.9%). The figure for code we did not
write is therefore 52.6%, reported without excluding our failures
from its denominator; the 77.5% of §5.3 is a blend of the two populations and should be read as such. The split is re-derivable with
papers/provenance_breakdown.py. §5.5 reports what a reference
COBOL implementation said about an earlier version of this figure.

**Table 4: The programs on which Z3 refuted equivalence be-**

**tween the COBOL IR and the generated Python on 2026-08-26,**

**each a code-generation defect found by the verifier, and how**

**the current pipeline classifies them.**

**Program** **Refuted output(s)** **Now**

dscobol_016 FINALSTOCKTOTAL, PRNVALUE partial
dscobol_031 RECORDS-READ refused
gnucobol_320 CNTR-RCD-WRITTEN no output
gnucobol_321 CNTR-RCD-WRITTEN no output
gnucobol_322 CNTR-RCD-WRITTEN, HEAP-ID refused
gnucobol_1490 SUB1 refused

_The 75 pipeline failures are ours, not the source COBOL’s._ For 27
programs, encoding the COBOL side raises a Z3 exception. For 47
programs whose COBOL yields an encodable output, our generator refuses to emit: 28 contain a name it cannot map to a Python
identifier and 19 would yield Python that does not compile. One
more fails while encoding or solving the Python side. None of these
is a program whose COBOL constructs lie outside the fragment,
and we report them separately so that the pipeline’s own defects
are visible rather than absorbed into a statement about the input
language. The classification of every program is defined once, in
papers/classify.py, and imported by every script that produces
a figure of this paper.

**5.4** **What the Proof Rate Does and Does Not**

**Establish**

A natural objection to any self-verifying transpiler is circularity:
if both sides of the equivalence query are derived from the same
intermediate representation, the solver is being asked whether a
system agrees with itself, and UNSAT is guaranteed regardless of
correctness. We state precisely where the two sides come from, and
then give the empirical evidence that they are not the same side.

The COBOL side of each query is built from the IR produced
by the parser. The Python side is _not_ : it is obtained by re-parsing
the emitted Python source text with the standard ast module and
encoding the resulting syntax tree independently (§3.3). The two
encoders therefore share the parser but not the code generator, and
a query can distinguish them exactly when the generator’s output
diverges from the IR it was generated from.

_Evidence that the query can fail._ If the encoding were tautological,
SAT would be unreachable. On the current code no benchmark program is refuted, so the benchmark no longer supplies that evidence
by itself; two other recorded sources do. In the April 2026 baseline
(§5.8), Z3 returned SAT with a concrete counterexample on 38 LLM
translations. And on 2026-08-26 our own generator was refuted on
six programs (Table 4): in gnucobol_320, Z3 returned a counterexample on CNTR-RCD-WRITTEN in which the COBOL side evaluated
to 0 and the emitted Python to 0 + 1. Those six are not refuted today,
but not because the defects were repaired. The later hardening stops
them earlier: three are refused by the generator, two no longer yield
an encodable output, and one is partially verified. We report this
rather than present the zero as a cleaner generator.

_What remains outside the guarantee._ Because both sides inherit
the same parser, the obligation establishes fidelity of _emission_ (IR
→ Python), not fidelity of _parsing_ (COBOL → IR). A construct
the parser misreads is misread identically on both sides, and the
query returns UNSAT on a translation that is wrong with respect
to the COBOL standard. A proof emitted by Ironproof should
therefore be read as: _the_ _generated_ _Python_ _computes_ _what_ _our_ _IR_
_says the COBOL computes_ . Establishing that the IR itself says the
right thing requires an independent oracle; §5.5 reports what such
an oracle says when we build one.

A second gap is narrower and we state it explicitly because it is
easy to miss: the Python side of the obligation is a _model_ of the
emitted file, not the file as CPython runs it. _build_python_z3
enumerates every function definition in the emitted module and
encodes each body in source order against a shared environment;
it never consults the module’s __main__ block. When the emitted
__main__ calls a different entry point than that enumeration
effectively assumes, the theorem and the artifact describe different computations. We quantify this in §5.5. Relatedly, the
Python environment is seeded with the COBOL VALUE constants
(_build_python_z3(python_src, all_cobol_vars)), so both
sides share the initial state by construction and no initialization discrepancy between the two artifacts is expressible as a
counterexample.

_How much of the proof rate is fully modeled._ This emission/parsing distinction is not uniform across the 606 proofs, so we quantify
the split rather than leave it to the reader. Of the 606, **575 (94.9%)**
are _fully modeled_ : the encoder captures their entire control flow,
with no PERFORM ... UNTIL loop, no file operation, and no guard
the parser had to collapse to a constant. The remaining 31 contain
at least one such construct—a loop, a file operation, or a condition
the shared parser flattens _identically_ _on_ _both_ _sides_ . For those 31,
the equivalence query still holds, but as an emission-fidelity statement over the flattened representation rather than a claim about
the program’s full semantics. The breakdown is re-derivable with
papers/modeled_breakdown.py.

**5.5** **Confronting the Proofs with a Reference**

**Runtime**

The limitation stated above—that a proof is relative to our IR, and
that establishing the IR itself requires an independent oracle—is the
one an evaluator will press hardest. We therefore built the oracle
and report what it says about our own results, including where it
contradicts them.

_Snapshot._ This confrontation ran on 2026-08-26, on the pipeline
as it stood before the changes that produce the figures of §5.3. Its
harness was not versioned with the artifact and has not been rerun on the current code. The figures below therefore describe that
snapshot, not the current pipeline.

_Method._ For each program we auto-generate a DISPLAY of every variable in the proof’s domain, insert it before each reachable
terminator and at end of unit, compile the instrumented source
with GnuCOBOL 3.2.0 (cobc -x), execute the emitted Python, and
compare the two final states as exact decimals. The comparison is

Dominik Blain

reported in eight distinct states so that “not confronted” is never conflated with “refuted”: disagreement, agreement, no probe reached,
unreadable probe, compile failure, runtime failure, external input
without a fixture, and Python failure.

_Denominator._ Of the 113 independently authored programs holding an EQUIVALENT verdict in that snapshot, 60 compile as written
under cobc -x, 71 compile once modules and alternative source
formats are accepted, and **49 are confrontable end to end** . The 64
that are not are dominated by compiler bug-report fragments that
do not compile standalone, subprograms requiring a driver, and
programs whose input surface has no fixture. This is a selection
effect that works _against_ the reported figure: the 49 are the simplest
programs in the set—self-contained, single compilation unit, no
external input.

_Result._ On those 49, **24 disagree with the reference runtime**
on at least one variable in the proof’s own domain. Each disagreement survives an invariance check against any rescaling of our
PICTURE interpretation, so none is an artifact of how we read the
probe output. The dominant mechanism is store-time truncation:
the encoder models numeric data as unbounded reals, whereas
COBOL truncates on assignment to the receiving field’s PICTURE,
applies ROUNDED only where declared, and leaves a field unchanged
on an unhandled size error. This is the same phenomenon our
PIC-bounded analysis (§5.7) flags statically, observed here as a divergence rather than a warning.

_Model versus artifact._ Comparing the two Python execution models directly—the enumeration the obligation encodes against the
emitted __main__— **18 of the 49 diverge from each other**, independently of COBOL. On 13 of them the obligation agrees with
the reference runtime while the emitted file, executed as a program, does not: the emitted __main__ calls a function whose body
is empty. For those programs the theorem is not false, but it does
not transfer to the artifact a user would run.

_Consequence for the headline figures._ What the oracle established
is how much of the snapshot’s independent proof rate survived an
independent check: on the confrontable subset, 24 of 49 did not.
A verdict of EQUIVALENT should be read as an emission-fidelity
statement relative to our IR, not as a claim validated against a
COBOL implementation, unless the certificate also carries a runtime
confrontation. Re-running the confrontation on the current pipeline,
with a versioned harness, is the first item of our future work.

_Scope of the oracle._ The display properties the probe relies on—
explicit sign, readable packed-decimal, an inserted decimal point for
implied-V fields—are those of GnuCOBOL 3.2.0 in this configuration,
not properties of COBOL: sign representation and binary truncation
are dialect options. A replication on another implementation should
re-establish them before comparing numbers.

**5.6** **Results: RQ3 – Runtime Performance**

Table 5 reports the execution time breakdown across pipeline stages.

The typical proved program completes each stage in about a
millisecond: the median is 1.55 ms for encoding and 0.61 ms for
the equivalence check. The means tell a different story, and we
report both. A few very large GnuCOBOL test programs dominate

IRONPROOF: COBOL-to-Python Transpilation with SMT-Based Equivalence Checking

**Table 5: Execution time per program across pipeline stages,**

**measured over the 606 proved programs in a single process**

**(Apple M4, Python 3.14, Z3 4.16). Reported in milliseconds**

**with** **median** **and** **95th** **percentile** **alongside** **the** **mean:** **the**

**encoding stage is strongly right-skewed, and a mean alone**

**misrepresents it. The total mean is the sum of stage means**
