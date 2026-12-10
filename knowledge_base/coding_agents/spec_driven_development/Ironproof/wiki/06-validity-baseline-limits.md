> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Validity, Limits, Future Work, Related Work and Conclusion
**In one sentence:** The benchmark proves equivalence on a narrow pure-computation fragment with near-zero reach on public business code, so the paper catalogs external/construct-validity gaps, parser and encoding limits, five extension directions, related-work positioning, and concluding proof-rate numbers that make emission-fidelity proofs a filter rather than a substitute for runtime confrontation.
## Key points
- On two pinned public business corpora — AWS CardDemo (44 programs, median 509 lines, commit 59cc6c2) and IBM GenApp (31 programs, commit f6f3f4b) — the encoder models no program end to end: 1 of CardDemo's 573 paragraphs (a single statement) and 0 of GenApp's 139 paragraphs.
- The dominant business-code obstacles are CICS identifiers (EIBCALEN, EIBTRNID), embedded SQL and SQLCODE, alphanumeric targets, and GO TO, plus 46 missing CardDemo and 5 missing GenApp copybooks, which can only lower the counts further.
- "Semantic accuracy" is narrowly defined as Z3 equivalence on the pure computational fragment, excluding I/O behavior, SQL semantics, and loop termination, and programs with no encodable output stay outside the checking path.
- The parser covers only 10 construct types versus ~250 COBOL-85 reserved words, omitting INSPECT, STRING/UNSTRING, SORT, ALTER, REDEFINES, OCCURS, COMP-3, level-88 condition names, and nested programs — several ubiquitous in production COBOL.
- Of the 2,345-program benchmark, 66.7% yield no Z3-encodable output, a further 3.2% fail inside the pipeline, and only 14 of the 606 proofs quantify over an input that a proved output depends on.
- The conclusion reports 606 of 782 programs proved (77.5%), 153 of 291 (52.6%) when independently authored, LLM-only translation failing on 57% of 94 programs in an April 2026 baseline, overflow flags in 22.1% of analyzable programs, and 24 of 49 executable proved programs disagreeing with GnuCOBOL 3.2.0 on a variable inside the proof domain.
- The five prescribed extensions are a versioned runtime oracle rerun, precise fixed-point encoding with BitVec/bounded integers, LLM-proposed loop-invariant synthesis, abstract interpretation for I/O, and compositional paragraph-by-paragraph verification.
---
## External validity
**Covers:** §6, External Validity

Benchmark sources are independently authored and public — the NIST CCVS85 validation suite and the GnuCOBOL compiler test suite — but they are _test programs_, not production codebases.

To measure the distance, the same encoder was run on two pinned public business-application corpora:

| Corpus | Programs | License / commit | Paragraphs modeled |
|---|---|---|---|
| AWS CardDemo | 44 programs, median 509 lines | Apache-2.0, commit 59cc6c2 | 1 of 573 paragraphs (a single statement) |
| IBM GenApp | 31 programs | EPL-2.0, commit f6f3f4b | 0 of 139 paragraphs |

No program of either corpus is modeled end to end. Dominant obstacles are CICS identifiers (EIBCALEN, EIBTRNID), embedded SQL and SQLCODE, alphanumeric targets, and GO TO. In addition, 46 CardDemo and 5 GenApp copybooks were not found, "which can only lower these counts further."

Verbatim conclusion of the subsection:

> "Evaluation on proprietary production code from specific industries would strengthen external validity, but on public business code the current encoder's reach is close to zero."

LLM-generality limit stated in the chunk:

> "The LLM translation quality depends on the specific model used. Results may differ with other models or future model versions. We do not claim generalizability to all LLMs, and a comparative evaluation across multiple LLMs remains necessary to establish robustness."

## Construct validity
**Covers:** §6, Construct Validity

"We measure 'semantic accuracy' as Z3 equivalence on the pure computational fragment." The chunk calls this "a precise but narrow metric: it does not cover I/O behavior, SQL semantics, or loop termination."

Two counting rules are stated:

- Programs with no encodable output are outside the checking path.
- Programs that enter it are counted even when they contain constructs the encoder does not model (§5.4).

## Limitations (§6.2)
**Covers:** §6.2 Limitations

Formal verification is limited to _pure computational sections_ — arithmetic, conditionals, and multi-way branches without loops, I/O, or external calls. The chunk calls this "a fundamental limitation of the encoding approach: representing loops symbolically requires loop invariant synthesis, which is itself an undecidable problem in general."

Parser scope:

- Covers 10 construct types, not the full COBOL-85 standard (approximately 250 reserved words).
- Notable unsupported constructs include INSPECT, STRING/UNSTRING, SORT, ALTER, REDEFINES, OCCURS (table handling), COMP-3 (packed decimal), level-88 condition names, and nested programs.
- "Several of these — particularly level-88 conditions, REDEFINES, and OCCURS — are ubiquitous in production COBOL."
- "The current 10-construct scope covers a narrow slice of the language; extending the parser to handle these constructs is essential for practical applicability."

Other stated limits:

- "The correction loop is not evaluated in this paper (§3.4)."
- _The verifier as a check on our own generator:_ "the six refutations of Table 4 are defects of our generator that the query found. Because generator and IR share the parser, the query cannot find a defect in the parser itself (§5.4)."
- _Baselines:_ "RQ5 compares Ironproof's rule-based transpilation against LLM-only translation on the Z3-provable fragment," but there is no comparison against commercial modernization tools "e.g., IBM watsonx Code Assistant for Z, AWS Mainframe Modernization," which "would require access to proprietary tooling and production COBOL codebases."
- _Benchmark scale:_ "The 2,345-program benchmark includes real, independently authored code," but "66.7% of these programs yield no Z3-encodable output at all, a further 3.2% fail inside our own pipeline, and only 14 of the 606 proofs quantify over an input that a proved output depends on." Production programs "commonly span thousands of lines with complex interparagraph control flow, nested COPY books, and COMP-3 packed decimal."

## Future work (§6.3)
**Covers:** §6.3 Future Work — five directions

> "Five directions would substantially extend Ironproof's scope:"

1. _A Versioned Runtime Oracle._ "The confrontation of §5.5 ran once, on an earlier pipeline, with a harness that was not versioned. Re-running it on the current pipeline, from a script in the artifact, comes before any other extension: it is the only measurement in this paper that checks the IR against a COBOL implementation."
2. _Precise Fixed-Point Encoding._ The current Z3 encoding uses Real (infinite-precision rationals), "which over-approximates COBOL's fixed-point semantics." The proposal is "Replacing this with Z3 BitVec constraints or bounded integers with explicit PIC-derived range constraints," which "would enable detection of overflow and truncation bugs that the current encoding misses. This is the most critical improvement for the soundness of Ironproof's formal guarantees."
3. _Loop Invariant Synthesis._ "For PERFORM UNTIL and PERFORM VARYING loops, an invariant-based approach could extend Z3 verification to iterative constructs." For "a loop PERFORM UNTIL cond, a candidate invariant _I_ would need to satisfy: (1) _I_ holds before the loop; (2) if _I_ ∧ ¬cond holds, then _I_ holds after one iteration; and (3) _I_ ∧ cond implies the desired postcondition. LLMs could be used to propose candidate invariants, with Z3 checking the three conditions, creating a nested LLM-Z3 loop."
4. _Abstract Interpretation for I/O._ "File I/O and SQL constructs could be approximated using abstract interpretation: rather than modeling the concrete file system or database, we could model the _effect_ of I/O operations on working storage variables using an over-approximate abstract domain, enabling partial verification of programs that mix computation with I/O."
5. _Scaling to Full Programs._ "Compositional verification — proving equivalence paragraph-by-paragraph and then composing the proofs — would allow Ironproof to handle larger programs. This requires modeling the calling conventions between paragraphs and ensuring that composed proofs remain sound."

## Related work (§7)
**Covers:** §7 Related Work

- _Legacy Modernization._ "COBOL modernization has been studied for decades [19]. Traditional approaches rely on rule-based source-to-source transformation. IBM watsonx Code Assistant for Z [8] assists COBOL-to-Java transformation with an LLM, and AWS Mainframe Modernization [1] offers tools to refactor mainframe applications. Pan et al. [16] study bugs introduced by LLMs when translating between C, C++, Go, Java and Python; COBOL is not among the languages they study." Positioning: "Ironproof focuses on machine-checkable equivalence proofs for the computational core of translated programs; we have not evaluated whether these products provide comparable checks."
- _LLM Code Translation._ "TransCoder [18] demonstrated unsupervised programming language translation using back-translation on monolingual corpora. Chen et al. [3] evaluate Codex," plus StarCoder [13], Gao et al. [6], Jain et al. [10], and Pan et al. [16] on bug categories. Positioning: "Ironproof takes the complementary route of checking each translation with a solver rather than characterizing errors after the fact."
- _Formal Verification of Translations._ "Translation validation — verifying that a compiler or translator preserves semantics — originates with Pnueli et al. [17]," realized in "CompCert [12]," "Alive2 [14]," and "CertiCoq [2]." Positioning: "These systems target compiler correctness within a single language family. Ironproof addresses a different problem — cross-language translation validation between COBOL and Python — which requires bridging a much larger semantic gap."
- _SMT-Based Program Equivalence._ "Godlin and Strichman [7] formalize regression verification," "Unno et al. [20] develop constraint-based relational verification techniques," "Lahiri et al. [11] present SymDiff." Positioning: "Ironproof adapts these ideas to the specific context of COBOL-to-Python translation, with a bespoke Z3 encoding for COBOL's type system and construct semantics."
- _Positioning._ "Ironproof sits at the intersection of three research threads that have largely evolved independently: legacy modernization (which needs automation), LLM code translation (which needs guarantees), and formal translation validation (which needs scalability). Ironproof combines rule-based generation, SMT-based checking and LLM-driven correction; we have not compared it with commercial modernization tools (§6)."

## Conclusion (§8)
**Covers:** §8 Conclusion

Pipeline restated from the chunk: "Ironproof parses COBOL programs into a typed intermediate representation covering 10 constructs, generates Python with Decimal-typed arithmetic, encodes both programs as Z3 formulas over shared symbolic variables, and checks whether any input witnesses a semantic divergence."

Reported results (exact numbers from the chunk):

| Measure | Value |
|---|---|
| Benchmark size | 2,345 COBOL programs, including 1,632 from GnuCOBOL and 69 from NIST CCVS85 |
| Proved among checking path | 606 of 782 (77.5%) |
| Independently authored proved | 153 of 291 (52.6%) |
| Own-pipeline failures kept in denominator | 75 failures |
| Independent proofs covering a single execution reading unmodeled input | 37 |
| Proofs quantifying over an input a proved output depends on | 14 |
| Business corpora modeled end to end | 0 programs |
| Generator refutations on 2026-08-26 | 6 programs, plus 38 LLM translations showing the obligation can fail |
| April 2026 LLM-only baseline on 94 independently authored programs | failed on 57% (Z3-confirmed divergences plus unverifiable translations) |
| PIC-bounded overflow flag rate | at least one out-of-range output in 22.1% of analyzable programs — "an upper bound, since the analysis quantifies over unconstrained inputs" |
| GnuCOBOL 3.2.0 confrontation (§5.5) | 24 of 49 end-to-end executable proved programs disagreed with the reference runtime on a variable inside the proof's own domain |

Two closing qualifications quoted verbatim:

> "The benchmark itself no longer refutes any translation of our generator, because the later hardening stops earlier the six programs it refuted on 2026-08-26; the obligation's capacity to fail is shown by those six and by 38 LLM translations."

> "An emission-fidelity proof is therefore a filter, not a substitute for confrontation with an implementation."

No figures are referenced in this chunk, so none are embedded.
