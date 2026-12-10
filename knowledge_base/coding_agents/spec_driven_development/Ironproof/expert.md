> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]
# Expert Analysis: IRONPROOF: COBOL-to-Python Transpilation with SMT-Based Equivalence Checking
This paper is unusually honest about its own limits.
That honesty is what makes it worth reading closely.
The headline of 606 of 782 proved equivalent (77.5%) survives only until provenance,
quantification, runtime confrontation, and business-corpus reach are factored in.
What remains is narrower but real: a deterministic rule-based transpiler plus
an independent two-sided Z3 check that acts as a machine-checkable filter
over pure COBOL computation, not a modernization solution.
## Claims vs. evidence
- End-to-end proof claim: only a fragment is covered.
1,563 of 2,345 programs (66.7%) yield no Z3-encodable output because of file I/O,
EXEC SQL, PERFORM loops, INSPECT, and related constructs outside the encoding.
- 77.5% proof-rate claim: the denominator blends two populations.
Independently authored code proves at 153 of 291 (52.6%), against 453 of 491 (92.3%)
on generated or self-written code; counting only complete independent proofs gives 116 of 291 (39.9%).
- Quantified-equivalence claim: most proofs quantify over nothing that matters.
Of 606 proofs, 540 are closed programs with a single execution,
37 cover one execution of an open program reading unmodeled input,
15 have free inputs no proved output depends on,
and only 14 quantify over an input that a proved output depends on.
- Correctness claim: the obligation proves emission fidelity, not parsing fidelity.
Both sides share the parser, so the verbatim guarantee is only that generated Python
computes what the IR says COBOL computes; a shared misread returns UNSAT while wrong.
- Artifact-transfer claim: the theorem does not always describe the shipped file.
`_build_python_z3` encodes enumerated function bodies in source order without consulting `__main__`,
both sides share COBOL VALUE seeding by construction,
and 18 of 49 confrontable programs diverge between enumeration and emitted `__main__`.
- Zero-refutation claim: current zero SAT reflects hardening, not infallibility.
Six generator defects refuted on 2026-08-26 are now stopped earlier as refused, no-output, or partial;
SAT reachability is shown by those six plus 38 LLM-translation counterexamples in April 2026.
- Performance claim: medians hide a heavy tail.
Encoding median is 1.55 ms but mean is 2,797.39 ms; check median is 0.61 ms but mean is 477.01 ms;
slowest encoding is 296 s, slowest check 36 s, and full classification takes 33 minutes single-core.
Term construction, not solving, is the bottleneck.
- Overflow claim: the detector is explicitly an upper bound, not a defect count.
It flags 167 of 754 analyzable programs (22.1%, 4,845 variables) over unconstrained symbolic inputs;
the OVERFLOW-TEST witnesses (105 in PIC 9(2), 100.00 in 9(2)V99, 1005.50 in 9(3)V99) illustrate
COBOL truncation versus Python arbitrary precision that unbounded equivalence misses.
- Non-tautology evidence is strong: COBOL side is built from parser IR,
Python side is independently re-parsed from emitted source with `ast`,
and Table 4 plus the 38 LLM SAT cases prove the query can fail.
- Determinism evidence is strong: sorting `set(then_env) | set(else_env)` unions,
keeping `x` instead of rebuilding `If(c,x,x)`, and gating scripts on `PYTHONHASHSEED=0`
fixed 586-versus-588 nondeterminism and a 7,693-line blowup.
## Genuinely new vs. repackaged
- New: two-sided independent encoding with refusal as an explicit verdict.
400 programs are refused (unmappable names, uncompilable emission) rather than silently emitted,
and 47 refusals inside the checking path remain in the denominator among 75 pipeline failures.
- New: certificate and classification discipline.
Each certificate records its input domain; outcomes separate proved, partial, pipeline failure,
and no-encodable-output; 101 partials split into 89 unmodeled-upstream, 8 missing Python value,
2 corrupted, and 2 out-of-domain witnesses; 575 of 606 proofs are fully modeled versus 31 flattened.
- New for this niche: PIC-bounded overflow detection as a separate COBOL-only query.
It surfaces truncation risk the Real encoding cannot express, instead of overstating equivalence coverage.
- Repackaged: the five-stage parse, generate, encode, check, and LLM-repair loop.
This follows translation validation from Pnueli through CompCert, Alive2, CertiCoq, SymDiff,
and regression verification, here applied to the COBOL-to-Python pair with Decimal and dataclass mapping.
- Repackaged: Real-arithmetic modeling, the tax-bracket boundary counterexample
(INCOME 191,950 diverging by 15,356 in TAX-AMT on `<=` versus `<`),
and proposed LLM-invariant plus abstract-interpretation extensions are textbook patterns.
- Unevaluated: the Z3-counterexample-to-LLM correction loop of Section 3.4.
It is described with prompts in Appendix A but never run, so agentic repair is architecture, not result.
## Weaknesses and blind spots
- Load-bearing soundness gap: Z3 Real over-approximates fixed-point semantics.
It omits PIC range limits, store-time truncation, and ROUNDED behavior;
the 2026-08-26 GnuCOBOL 3.2.0 confrontation found 24 of 49 confrontable proofs
disagreeing with the runtime inside the proof domain, dominantly via truncation.
- Stale oracle: the confrontation ran on a prior pipeline with an unversioned harness
and has not been rerun, so no current EQUIVALENT verdict is validated against any COBOL implementation.
The paper rightly ranks a versioned rerun as future work item one.
- Near-zero business reach: zero CardDemo or GenApp programs modeled end to end,
1 of 573 CardDemo paragraphs and 0 of 139 GenApp paragraphs reached,
blocked by CICS identifiers, SQL and SQLCODE, alphanumeric targets, GO TO,
and 46 plus 5 missing copybooks that can only lower counts further.
- Narrow parser: 10 construct types versus about 250 COBOL-85 reserved words.
Missing REDEFINES, OCCURS, COMP-3, level-88 names, INSPECT, STRING and UNSTRING,
SORT and MERGE, ALTER, and nested programs, several ubiquitous in production.
- Flattering construction: GnuCOBOL extraction excluded 440 programs needing unencodable patterns,
NIST retained only 69 of about 459 that parsed, 76 byte-identical files count separately,
and NIST parse success is 100% by selection.
- Narrow baseline: one model (`claude-opus-4-7`), one date (April 2026),
one fragment (586 then-proved programs), no rerun on the current 606,
no multi-model study, and no comparison with watsonx Code Assistant for Z
or AWS Mainframe Modernization.
- Structural risk: single author with declared financial interest, plus unredistributed
GnuCOBOL and dscobol sources (hash-pinned, not script-regenerated) and unversioned
confrontation and business-corpus harnesses, leave replication partial.
## Applicability
- Do not use directly for legacy modernization.
The encodable fragment (arithmetic, MOVE, IF and ELSE, EVALUATE plus bounded compositions)
excludes loops, I/O, SQL, string handling, tables, overlays, and packed decimal
where enterprise migration risk actually concentrates.
- Do use as a verification filter for pure kernels.
For arithmetic and branching cores, UNSAT certificates and SAT counterexamples reliably
separate shippable translations from faulty ones, as shown by 30 refuted LLM outputs in 94 independent cases.
- The error taxonomy transfers: initialization and counting faults (21 of 38),
conditional-logic faults (10), and arithmetic and type faults (7) are exactly
the boundary, off-by-one, and precision errors that pass example-based tests.
- **Relevance to my work**
  - AI/ML engineering: adopt refusal-plus-certificate checks for LLM-generated transforms;
  prove or refuse small pure functions over shared symbolic inputs
  instead of trusting example tests that miss boundary values.
  - Agentic systems: trial SAT-witness repair loops where a proposer LLM is checked by an independent solver;
  require the verifier to re-parse emitted artifacts rather than share the generator IR,
  and keep timeouts as partial rather than proved.
  - The Elisity data platform: map paragraph-wise compositional proofs onto pipeline-stage contracts,
  PIC-style ranges onto schema and data-quality constraints,
  and overflow-upper-bound ranking onto triage of risky numeric transforms;
  watch until fixed-point-accurate encoding and versioned oracles exist before reusing code.
## What this changes
- It raises the reporting bar for verified transpilation.
Keeping 75 own-pipeline failures in the denominator, separating 101 partials from proofs,
disclosing single-execution versus input-quantified obligations,
and splitting 575 fully-modeled from 31 flattened claims should become mandatory.
- It reframes LLM translation evaluation.
The encoder-neutral rate (30 of 94 decided outcomes refuted) differs sharply from
the 54-of-94 figure that folds in 24 unverifiable cases caused by the shared encoder;
SAT-only reporting prevents attributing encoder limits to generators.
- It cautions artifact Separtion.
Thirteen programs had the obligation agree with the runtime while the shipped `__main__` did not
because an empty-body function was called; verifying a model of a file is not verifying the file.
- It orders future work correctly: versioned runtime oracle first,
then BitVec or bounded-integer fixed-point encoding with PIC constraints,
then LLM-proposed invariants for PERFORM UNTIL and VARYING,
abstract interpretation for file and database effects,
and compositional paragraph-by-paragraph proofs with explicit calling conventions.
## Verdict
IronProof cannot carry migration risk today: two-thirds of benchmarks outside the fragment,
zero business programs proved end to end, near-half runtime disagreement on the simplest subset,
and an unevaluated repair loop outweigh honest methods and strong determinism fixes.
Its discipline transfers elsewhere now: deterministic generation, independent artifact re-parsing,
shared-input equivalence queries, explicit refusal, domain-carrying certificates,
and concrete counterexamples that catch one-character faults tests miss.
Trial that pattern on narrow computational kernels and LLM-generated pipeline logic;
keep the COBOL tool itself under observation until soundness and reach improve. **trial**
