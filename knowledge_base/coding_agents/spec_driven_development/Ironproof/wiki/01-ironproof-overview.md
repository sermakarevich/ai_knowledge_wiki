> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# IRONPROOF: COBOL-to-Python Transpilation with SMT-Based Equivalence Checking
**In one sentence:** Ironproof combines rule-based COBOL-to-Python transpilation with Z3-based formal equivalence checking, proving 606 of 782 checkable programs equivalent (77.5%, but only 52.6% on independently authored code) while carefully bounding what those proofs cover.
## Key points
- Ironproof parses COBOL into an intermediate representation, generates Python with Decimal-typed arithmetic and @dataclass working storage, then encodes both as Z3 formulas over shared symbolic inputs to check for semantic divergence.
- If Z3 finds no divergence (UNSAT), Ironproof emits a machine-checkable equivalence certificate; if Z3 finds a counterexample (SAT), it can return it to an LLM in a correction loop that this paper describes but does not evaluate.
- Of 2,345 benchmark programs, the parser accepts all 2,345, the Python generator refuses 400 rather than emit untrusted Python, and 782 enter the checking path because the COBOL side yields at least one Z3-encodable output.
- Of those 782, 606 (77.5%) are proved equivalent, 101 are only partially verified, none is refuted, and 75 fail inside the pipeline; the remaining 1,563 yield no encodable output (file I/O, embedded SQL, PERFORM loops, INSPECT) and are reported separately.
- On independently authored programs (GnuCOBOL, NIST, dscobol, community) the proof rate is 52.6% (153 of 291) versus 92.3% on programs written by the authors, and pipeline failures stay in the denominator.
- Only 14 of the independent proofs quantify over an input that a proved output depends on; 37 cover a single execution of a program that reads unmodeled input, 15 have free inputs no proved output depends on, and 540 are on closed programs with one execution.
- A tax-bracket motivating example shows a one-character `<=` vs `<` error that passes typical tests ($30,000, $75,000, $150,000) but diverges by 15,356 in TAX-AMT at INCOME = 191,950, which Z3 catches as SAT with a concrete counterexample.
---
## Abstract
**Covers:** Title, authorship, Abstract

COBOL remains in production in financial institutions and government agencies, and translating it risks changing what programs compute. Large language models (LLMs) can translate code, but:

> "their output carries no guarantee of semantic equivalence, and a divergence on a few inputs can pass conventional testing."

Ironproof is described as:

> "an end-to-end pipeline that combines rule-based COBOL-to-Python transpilation with SMT-based formal equivalence verification using the Z3 theorem prover."

Mechanism, per the chunk:

- Parse COBOL source into an intermediate representation covering common enterprise COBOL constructs.
- Generate Python with Decimal-typed arithmetic and @dataclass working storage.
- Encode both programs as Z3 formulas over shared symbolic inputs and check whether any input witnesses semantic divergence.
- UNSAT → emit a machine-checkable equivalence certificate; SAT → return counterexample to an LLM in a correction loop, "which this paper describes but does not evaluate."

Benchmark and headline results (exact numbers from the chunk):

| Stage | Count |
|---|---|
| Total benchmark programs | 2,345 (1,632 GnuCOBOL compiler test suite, plus NIST CCVS85, open-source enterprise collections, generated variations) |
| Parser accepts | 2,345 |
| Python generator refuses | 400 |
| Enter checking path (≥1 Z3-encodable output) | 782 |
| Proved equivalent | 606 (77.5%) |
| Partially verified | 101 |
| Refuted | 0 (none) |
| Pipeline-internal failures | 75 |
| No encodable output (file I/O, embedded SQL, PERFORM loops, INSPECT) | 1,563 |

Two qualifications bounding the proofs:

1. Provenance: independently authored programs (GnuCOBOL, NIST, dscobol, community — not written by authors) prove at **52.6%** (153 of 291), against 92.3% on author-written programs.
2. Input domain: **37 of the 153 independent proofs** are on programs that read input (file, ACCEPT, parameters) that the encoder does not model, so each covers a single execution of a program with many; only **14** proofs quantify over an input that a proved output depends on, plus 15 with free inputs no proved output depends on; the remaining 540 are on closed programs with one execution.

Additional delimiters stated in the chunk:

- On AWS CardDemo and IBM GenApp (75 programs), the encoder models no program end to end and 1 of 712 paragraphs.
- April 2026 LLM-only baseline: LLM failed on 57% of 94 independently authored programs, counting both Z3-confirmed semantic errors and unverifiable translations.
- PIC-bounded overflow detection flags truncation risks the unbounded encoding does not model.
- Confrontation with GnuCOBOL 3.2.0 on the 2026-08-26 pipeline: **24 of the 49** independently authored proved programs it could execute disagreed with the runtime on a variable inside the proof's own domain.

## 1 Introduction
**Covers:** Section 1

- COBOL, designed in 1959, still runs core banking and government systems; Reuters reported in 2017 that $3 trillion in daily commerce flows through COBOL systems.
- Modernization to Java or Python requires specialists in both ecosystems and risks semantic regressions: misread boundary conditions, rounding differences, or reordered branches that change results without failing unexercised tests.
- LLM translation (TransCoder, Codex, StarCoder, IBM watsonx Code Assistant for Z, AWS Mainframe Modernization) provides no formal guarantee; cited finding: LLM translations between C, C++, Go, Java and Python frequently introduce bugs that are correct on most inputs and diverge on specific ones.
- Formal translation validation (Pnueli et al., CompCert, Alive2, CertiCoq) provides machine-checkable preservation proofs, but COBOL's data model (PIC clauses, group items, REDEFINES) has no direct analog in most target languages and existing infrastructure does not natively support COBOL.
- Ironproof's division of labor: rule-based generator produces the translation, the solver either proves it equivalent to Ironproof's representation of the COBOL or returns a counterexample, and an LLM can be asked to repair a refuted translation.
- Industrial context: IBM and AWS offerings emphasize automation and AI-assisted transformation; industry guidance names failure risk, cost overruns, operational disruption, regulation and talent shortages as constraints. Ironproof "does not replace migration tooling" but addresses "whether translated business logic is semantically equivalent to the original COBOL."

Contributions claimed (three):

1. Transpilation pipeline with SMT-based equivalence checking: parse COBOL to IR, generate Python by rule-based transpilation, encode both as Z3 formulas over shared symbolic inputs, check equivalence, plus a Z3-counterexample-to-LLM correction loop described but not evaluated (§3).
2. SMT encoding of the COBOL computational core and its Python translation: parser and generator cover 10 construct types (arithmetic, conditionals, EVALUATE, PERFORM loops, MOVE, CALL, EXEC SQL, file I/O, GO TO, COPY books), of which four form the Z3-encodable fragment — arithmetic (COMPUTE, ADD/SUBTRACT/MULTIPLY/DIVIDE), MOVE, IF/ELSE, EVALUATE — plus bounded compositions; the other six are detected and not encoded, leaving dependent outputs unverified rather than proved (§3.3). Some proved programs still contain such constructs, flattened identically on both sides by the shared parser; §5.4 counts them (31 of 606).
3. Large-scale evaluation with LLM baseline: 2,345 programs including 1,632 GnuCOBOL and 69 NIST CCVS85; 606 of 782 in the checking path proved (77.5%; 52.6% independently authored); counts of single-execution (37) and input-quantified (14) proofs; April 2026 LLM-only baseline fails 54 of 94 (57%); plus PIC-bounded overflow detection (§5).

## 2 Motivating Example
**Covers:** Section 2, Listings 1–3

A simplified tax-bracket calculation uses COBOL `EVALUATE TRUE` to select a marginal rate by income bracket (Listing 1). A hand-written Python translation replaces the `<=` boundary operator with strict `<` (Listing 2), illustrating the conditional-logic category of LLM errors reported in §5.8.

![COBOL tax bracket calculation](images/source-p2-1.png)

![Python translation with boundary error](images/source-p2-2.png)

Properties of the example:

- Almost correct: identical results for the vast majority of incomes; standard tests (e.g., $30,000, $75,000, $150,000) pass.
- Diverges only at exact bracket boundaries: INCOME equal to exactly 47,150, 100,525, or 191,950.
- Both programs are encoded as Z3 formulas over shared symbolic INCOME; the solver is asked for an assignment where a COBOL output differs from the corresponding Python output, returning SAT with a concrete counterexample (Listing 3, condensed from tool output).

![Solver counterexample result](images/source-p2-3.png)

Concrete divergence: at INCOME = 191,950, COBOL applies 24% (191,950 ≤ 191,950 is true) while Python applies 32% (191,950 < 191,950 is false, falling to else), differing by 15,356 in TAX-AMT.

The chunk states three properties of the targeted error class: syntactically minimal (one character), changes the computed result, and is invisible to tests that do not target boundary values. When the translation comes from an LLM, the correction loop (§3.4) can send the counterexample back to the model.

## 3 Approach — Pipeline Overview
**Covers:** Section 3 intro, 3.1 start, Figure 1

Ironproof operates as a five-stage pipeline: COBOL parsing, rule-based Python generation, Z3 semantic encoding of both programs, equivalence checking, and optional LLM-driven feedback correction. Figure 1 shows the primary top-to-bottom data flow and the right-side feedback path that activates when Z3 finds a counterexample and re-prompts the LLM with the counterexample and incorrect Python.

![Architecture of the Ironproof pipeline](images/source-p3-1.png)

**Figure 1:** Architecture of the Ironproof pipeline. Verbatim caption from the chunk: "The primary data flow proceeds top-to-bottom; the feedback path (right) activates when Z3 finds a counterexample and re-prompts the LLM with the counterexample and the incorrect Python."

Parser (3.1, as far as this chunk goes): three phases — preprocessing, lexical normalization, structural parsing. Preprocessing resolves COPY book directives by searching configurable directories for copybook files (.cpy, .cbl, .cob) and inlining contents at the point of reference, needed because production COBOL frequently factors shared data definitions into compile-time-included copybooks.
