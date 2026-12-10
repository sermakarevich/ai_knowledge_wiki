> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Evaluation: Composition of the Proved Fragment and Proof Rate
**In one sentence:** The 606 proved programs split into a 52.6% proof rate on independently authored code versus 92.3% on generated/self-written code, establish only emission fidelity (IR → Python) with 94.9% fully modeled, and a 2026-08-26 snapshot confrontation found 24 of 49 confrontable proofs disagreeing with the GnuCOBOL runtime.
## Key points
- 606 proved programs span 440 generated construct variations, 126 GnuCOBOL compiler tests, 15 dscobol enterprise programs, 13 hand-written programs, 10 NIST CCVS85 programs, and 2 community programs; generated plus hand-written make up 74.8%.
- Over the full checking-path denominator, 153 of 291 independently authored programs prove equivalent (52.6%), with none refuted, 66 partially verified, and 72 failing inside the pipeline; 72 of the 75 pipeline failures fall on independent code.
- On 491 generated or self-written programs, 453 prove (92.3%), with 35 partially verified and 3 failures; all 453 proofs are over closed programs, and the 77.5% figure in §5.3 is a blend of the two populations.
- Counting only complete proofs for their program on the independent side — excluding 37 proofs covering a single execution of an open program (§5.3) — the independent rate is 116 of 291 (39.9%).
- The 75 pipeline failures are the pipeline's own defects, not the source COBOL's: 27 raise a Z3 exception encoding the COBOL side, 47 are refused by the generator (28 unmappable names, 19 uncompilable Python), and 1 fails encoding or solving the Python side.
- The equivalence query is not tautological because the COBOL side is built from the parser's IR while the Python side is built by re-parsing emitted Python source with the standard `ast` module and encoding it independently; evidence includes 38 SAT counterexamples on LLM translations in the April 2026 baseline and 6 refutations of the authors' own generator on 2026-08-26.
- Of the 606 proofs, 575 (94.9%) are fully modeled with no `PERFORM ... UNTIL` loop, file operation, or parser-collapsed guard, while 31 contain at least one such construct flattened identically on both sides and are emission-fidelity claims over the flattened representation only.
- In the 2026-08-26 reference-runtime confrontation, 24 of 49 confrontable independently authored proofs disagree with GnuCOBOL 3.2.0 on at least one variable in the proof's domain (dominantly store-time truncation), and 18 of 49 show the encoded Python enumeration diverging from the emitted `__main__`, including 13 where the obligation agrees with the runtime but the runnable artifact does not.
---
## Composition of the proved fragment
**Covers:** Composition of the proved fragment; provenance of the proof rate

The 606 proved programs span all six benchmark sources:

| Source | Count |
|---|---|
| Generated construct variations | 440 |
| GnuCOBOL compiler tests | 126 |
| dscobol enterprise programs | 15 |
| Hand-written programs | 13 |
| NIST CCVS85 programs | 10 |
| Community programs | 2 |

Generated and hand-written programs make up 74.8% of them, which the chunk says "reflects the encodable scope: most independently authored COBOL uses file I/O, loops, or string operations outside the current encoding."

Provenance is separated by who wrote the code, over the full checking-path denominator including the authors' own failures:

| Population | Denominator | Proved | Partially verified | Pipeline failures | Refuted |
|---|---|---|---|---|---|
| Independently authored (GnuCOBOL, NIST CCVS85, dscobol, community) | 291 | 153 (52.6%) | 66 | 72 | 0 |
| Generated or self-written | 491 | 453 (92.3%) | 35 | 3 | 0 |

Additional qualifications stated in the chunk:

- "_72 of the 75 pipeline failures fall on this independent code_, where real-world constructs exceed what the current encoding and generator handle."
- "That rate reflects programs that stay inside the encoder's designed scope, and all 453 of those proofs are over closed programs; this is why we do not headline it."
- "On the independent side, 37 of the 153 proofs cover a single execution of an open program (§5.3); counting only proofs that are complete for their program, the independent rate is 116 of 291 (39.9%)."
- "The figure for code we did not write is therefore 52.6%, reported without excluding our failures from its denominator; the 77.5% of §5.3 is a blend of the two populations and should be read as such."
- "The split is re-derivable with `papers/provenance_breakdown.py`."

## Refuted equivalences and pipeline failures
**Covers:** Table 4 (2026-08-26 refutations); the 75 pipeline failures

Table 4 in the chunk is titled:

> "**Table 4: The programs on which Z3 refuted equivalence between the COBOL IR and the generated Python on 2026-08-26, each a code-generation defect found by the verifier, and how the current pipeline classifies them.**"

| Program | Refuted output(s) | Now |
|---|---|---|
| dscobol_016 | FINALSTOCKTOTAL, PRNVALUE | partial |
| dscobol_031 | RECORDS-READ | refused |
| gnucobol_320 | CNTR-RCD-WRITTEN | no output |
| gnucobol_321 | CNTR-RCD-WRITTEN | no output |
| gnucobol_322 | CNTR-RCD-WRITTEN, HEAP-ID | refused |
| gnucobol_1490 | SUB1 | refused |

On the 75 pipeline failures, the chunk states "_The 75 pipeline failures are ours, not the source COBOL's._" with this breakdown:

- 27 programs: encoding the COBOL side raises a Z3 exception.
- 47 programs whose COBOL yields an encodable output but the generator refuses to emit: 28 contain a name it cannot map to a Python identifier and 19 would yield Python that does not compile.
- 1 more fails while encoding or solving the Python side.
- "None of these is a program whose COBOL constructs lie outside the fragment, and we report them separately so that the pipeline's own defects are visible rather than absorbed into a statement about the input language."
- "The classification of every program is defined once, in `papers/classify.py`, and imported by every script that produces a figure of this paper."

## What the proof rate does and does not establish (§5.4)
**Covers:** §5.4 — circularity objection, query construction, evidence the query can fail, limits of the guarantee, fully-modeled split

The stated objection: "if both sides of the equivalence query are derived from the same intermediate representation, the solver is being asked whether a system agrees with itself, and UNSAT is guaranteed regardless of correctness."

Where the two sides come from:

- "The COBOL side of each query is built from the IR produced by the parser."
- "The Python side is _not_: it is obtained by re-parsing the emitted Python source text with the standard ast module and encoding the resulting syntax tree independently (§3.3)."
- "The two encoders therefore share the parser but not the code generator, and a query can distinguish them exactly when the generator's output diverges from the IR it was generated from."

Evidence that the query can fail:

- "If the encoding were tautological, SAT would be unreachable."
- "On the current code no benchmark program is refuted, so the benchmark no longer supplies that evidence by itself; two other recorded sources do."
- "In the April 2026 baseline (§5.8), Z3 returned SAT with a concrete counterexample on 38 LLM translations."
- "And on 2026-08-26 our own generator was refuted on six programs (Table 4): in gnucobol_320, Z3 returned a counterexample on CNTR-RCD-WRITTEN in which the COBOL side evaluated to 0 and the emitted Python to 0 + 1."
- "Those six are not refuted today, but not because the defects were repaired. The later hardening stops them earlier: three are refused by the generator, two no longer yield an encodable output, and one is partially verified."

What remains outside the guarantee:

- "Because both sides inherit the same parser, the obligation establishes fidelity of _emission_ (IR → Python), not fidelity of _parsing_ (COBOL → IR)."
- "A construct the parser misreads is misread identically on both sides, and the query returns UNSAT on a translation that is wrong with respect to the COBOL standard."
- Verbatim reading of a proof: "_the generated Python computes what our IR says the COBOL computes_."
- Second, narrower gap: "the Python side of the obligation is a _model_ of the emitted file, not the file as CPython runs it."
- "`_build_python_z3` enumerates every function definition in the emitted module and encodes each body in source order against a shared environment; it never consults the module's `__main__` block."
- "When the emitted `__main__` calls a different entry point than that enumeration effectively assumes, the theorem and the artifact describe different computations. We quantify this in §5.5."
- "the Python environment is seeded with the COBOL VALUE constants (`_build_python_z3(python_src, all_cobol_vars)`), so both sides share the initial state by construction and no initialization discrepancy between the two artifacts is expressible as a counterexample."

How much of the proof rate is fully modeled:

- "Of the 606, **575 (94.9%)** are _fully modeled_: the encoder captures their entire control flow, with no PERFORM ... UNTIL loop, no file operation, and no guard the parser had to collapse to a constant."
- "The remaining 31 contain at least one such construct—a loop, a file operation, or a condition the shared parser flattens _identically on both sides_."
- "For those 31, the equivalence query still holds, but as an emission-fidelity statement over the flattened representation rather than a claim about the program's full semantics."
- "The breakdown is re-derivable with `papers/modeled_breakdown.py`."

## Confronting the proofs with a reference runtime (§5.5)
**Covers:** §5.5 — snapshot, method, denominator, result, model versus artifact, consequence, scope of the oracle

Snapshot:

- "This confrontation ran on 2026-08-26, on the pipeline as it stood before the changes that produce the figures of §5.3."
- "Its harness was not versioned with the artifact and has not been rerun on the current code. The figures below therefore describe that snapshot, not the current pipeline."

Method:

- "For each program we auto-generate a DISPLAY of every variable in the proof's domain, insert it before each reachable terminator and at end of unit, compile the instrumented source with GnuCOBOL 3.2.0 (cobc -x), execute the emitted Python, and compare the two final states as exact decimals."
- "The comparison is reported in eight distinct states so that 'not confronted' is never conflated with 'refuted': disagreement, agreement, no probe reached, unreadable probe, compile failure, runtime failure, external input without a fixture, and Python failure."

Denominator:

- "Of the 113 independently authored programs holding an EQUIVALENT verdict in that snapshot, 60 compile as written under cobc -x, 71 compile once modules and alternative source formats are accepted, and **49 are confrontable end to end**."
- "The 64 that are not are dominated by compiler bug-report fragments that do not compile standalone, subprograms requiring a driver, and programs whose input surface has no fixture."
- "This is a selection effect that works _against_ the reported figure: the 49 are the simplest programs in the set—self-contained, single compilation unit, no external input."

Result:

- "On those 49, **24 disagree with the reference runtime** on at least one variable in the proof's own domain."
- "Each disagreement survives an invariance check against any rescaling of our PICTURE interpretation, so none is an artifact of how we read the probe output."
- "The dominant mechanism is store-time truncation: the encoder models numeric data as unbounded reals, whereas COBOL truncates on assignment to the receiving field's PICTURE, applies ROUNDED only where declared, and leaves a field unchanged on an unhandled size error."
- "This is the same phenomenon our PIC-bounded analysis (§5.7) flags statically, observed here as a divergence rather than a warning."

Model versus artifact:

- "Comparing the two Python execution models directly—the enumeration the obligation encodes against the emitted `__main__`— **18 of the 49 diverge from each other**, independently of COBOL."
- "On 13 of them the obligation agrees with the reference runtime while the emitted file, executed as a program, does not: the emitted `__main__` calls a function whose body is empty."
- "For those programs the theorem is not false, but it does not transfer to the artifact a user would run."

Consequence and scope:

- "What the oracle established is how much of the snapshot's independent proof rate survived an independent check: on the confrontable subset, 24 of 49 did not."
- "A verdict of EQUIVALENT should be read as an emission-fidelity statement relative to our IR, not as a claim validated against a COBOL implementation, unless the certificate also carries a runtime confrontation."
- "Re-running the confrontation on the current pipeline, with a versioned harness, is the first item of our future work."
- "The display properties the probe relies on—explicit sign, readable packed-decimal, an inserted decimal point for implied-V fields—are those of GnuCOBOL 3.2.0 in this configuration, not properties of COBOL: sign representation and binary truncation are dialect options."

## Runtime performance (§5.6, partial)
**Covers:** §5.6 RQ3 — Table 5 setup and medians (chunk truncates mid-sentence)

- "Table 5 reports the execution time breakdown across pipeline stages."
- "The typical proved program completes each stage in about a millisecond: the median is 1.55 ms for encoding and 0.61 ms for the equivalence check."
- Table 5 is described as: "**Table 5: Execution time per program across pipeline stages, measured over the 606 proved programs in a single process (Apple M4, Python 3.14, Z3 4.16). Reported in milliseconds with median and 95th percentile alongside the mean: the encoding stage is strongly right-skewed, and a mean alone misrepresents it. The total mean is the sum of stage means**".
- The chunk text ends mid-sentence at "A few very large GnuCOBOL test programs dominate"; no further runtime numbers are present in this chunk.
