# _External Validity._ Our benchmark draws from

_External Validity._ Our benchmark draws from the NIST CCVS85
validation suite and the GnuCOBOL compiler test suite—both independently authored and publicly available. However, these are _test_
_programs_, not production codebases. To measure the distance, we
ran the same encoder on two public business-application corpora
pinned at fixed commits: AWS CardDemo (44 programs, median 509
lines, Apache-2.0, commit 59cc6c2) and IBM GenApp (31 programs,
EPL-2.0, commit f6f3f4b). No program of either is modeled end to
end. At paragraph scale, 1 of CardDemo’s 573 paragraphs is modeled, a single statement, and none of GenApp’s 139. The dominant
obstacles are CICS identifiers (EIBCALEN, EIBTRNID), embedded
SQL and SQLCODE, alphanumeric targets, and GO TO; 46 CardDemo
and 5 GenApp copybooks were not found, which can only lower

IRONPROOF: COBOL-to-Python Transpilation with SMT-Based Equivalence Checking

these counts further. Evaluation on proprietary production code
from specific industries would strengthen external validity, but on
public business code the current encoder’s reach is close to zero.

The LLM translation quality depends on the specific model used.
Results may differ with other models or future model versions.
We do not claim generalizability to all LLMs, and a comparative
evaluation across multiple LLMs remains necessary to establish
robustness.

_Construct Validity._ We measure “semantic accuracy” as Z3 equivalence on the pure computational fragment. This is a precise but
narrow metric: it does not cover I/O behavior, SQL semantics, or
loop termination. Programs with no encodable output are outside
the checking path; programs that enter it are counted even when
they contain constructs the encoder does not model (§5.4).

**6.2** **Limitations**

Ironproof’s formal verification is limited to _pure computational_
_sections_ —arithmetic, conditionals, and multi-way branches without
loops, I/O, or external calls. This is a fundamental limitation of
the encoding approach: representing loops symbolically requires
loop invariant synthesis, which is itself an undecidable problem in
general. We discuss directions for relaxing this limitation below.

The COBOL parser covers 10 construct types but does not
handle the full COBOL-85 standard (which has approximately
250 reserved words). Notable unsupported constructs include
INSPECT, STRING/UNSTRING, SORT, ALTER, REDEFINES, OCCURS
(table handling), COMP-3 (packed decimal), level-88 condition
names, and nested programs. Several of these—particularly level-88
conditions, REDEFINES, and OCCURS—are ubiquitous in production
COBOL. The current 10-construct scope covers a narrow slice of
the language; extending the parser to handle these constructs is
essential for practical applicability.

The correction loop is not evaluated in this paper (§3.4).

_The_ _verifier_ _as_ _a_ _check_ _on_ _our_ _own_ _generator._ The equivalence
query judges our rule-based generator as well as LLM output: the
six refutations of Table 4 are defects of our generator that the query
found. Because generator and IR share the parser, the query cannot
find a defect in the parser itself (§5.4).

_Baselines._ RQ5 compares Ironproof’s rule-based transpilation
against LLM-only translation on the Z3-provable fragment, quantifying the value of the formal verification layer. However, we do not
compare against commercial COBOL modernization tools (e.g., IBM
watsonx Code Assistant for Z, AWS Mainframe Modernization),
which would require access to proprietary tooling and production
COBOL codebases. A comparison against these offerings on shared
benchmarks remains necessary to fully establish Ironproof’s practical positioning.

_Benchmark Scale._ The 2,345-program benchmark includes real,
independently authored code from the GnuCOBOL compiler test
suite and the NIST CCVS85 validation suite. However, 66.7% of
these programs yield no Z3-encodable output at all, a further 3.2%
fail inside our own pipeline, and only 14 of the 606 proofs quantify
over an input that a proved output depends on. Production COBOL

programs commonly span thousands of lines with complex interparagraph control flow, nested COPY books, and COMP-3 packed
decimal. Extending the Z3-encodable fragment to cover loops, I/O
effects, and string operations would substantially increase the provable proportion.

**6.3** **Future Work**

Five directions would substantially extend Ironproof’s scope:

_A Versioned Runtime Oracle._ The confrontation of §5.5 ran once,
on an earlier pipeline, with a harness that was not versioned. Rerunning it on the current pipeline, from a script in the artifact,
comes before any other extension: it is the only measurement in
this paper that checks the IR against a COBOL implementation.

_Precise Fixed-Point Encoding._ The current Z3 encoding uses Real
(infinite-precision rationals), which over-approximates COBOL’s
fixed-point semantics. Replacing this with Z3 BitVec constraints
or bounded integers with explicit PIC-derived range constraints
would enable detection of overflow and truncation bugs that the
current encoding misses. This is the most critical improvement for
the soundness of Ironproof’s formal guarantees.

_Loop_ _Invariant_ _Synthesis._ For PERFORM UNTIL and PERFORM
VARYING loops, an invariant-based approach could extend Z3
verification to iterative constructs. Given a loop PERFORM UNTIL
cond, a candidate invariant _𝐼_ would need to satisfy: (1) _𝐼_ holds
before the loop; (2) if _𝐼_ ∧¬cond holds, then _𝐼_ holds after one
iteration; and (3) _𝐼_ ∧ cond implies the desired postcondition. LLMs
could be used to propose candidate invariants, with Z3 checking
the three conditions, creating a nested LLM-Z3 loop.

_Abstract Interpretation for I/O.._ File I/O and SQL constructs could
be approximated using abstract interpretation: rather than modeling the concrete file system or database, we could model the
_effect_ of I/O operations on working storage variables using an
over-approximate abstract domain, enabling partial verification
of programs that mix computation with I/O.

_Scaling to Full Programs._ Compositional verification—proving
equivalence paragraph-by-paragraph and then composing the
proofs—would allow Ironproof to handle larger programs. This
requires modeling the calling conventions between paragraphs and
ensuring that composed proofs remain sound.

**7** **Related Work**

_Legacy_ _Modernization._ COBOL modernization has been studied for decades [19]. Traditional approaches rely on rule-based
source-to-source transformation. IBM watsonx Code Assistant for
Z [8] assists COBOL-to-Java transformation with an LLM, and AWS
Mainframe Modernization [1] offers tools to refactor mainframe
applications. Pan et al. [16] study bugs introduced by LLMs when
translating between C, C++, Go, Java and Python; COBOL is not
among the languages they study. Ironproof focuses on machinecheckable equivalence proofs for the computational core of translated programs; we have not evaluated whether these products
provide comparable checks.

_LLM Code Translation._ TransCoder [18] demonstrated unsupervised programming language translation using back-translation
on monolingual corpora. Chen et al. [3] evaluate Codex, a model
pretrained on code, on generating Python from natural-language
descriptions. StarCoder [13] and other open models have further
advanced the state of the art. Gao et al. [6] study what makes effective in-context demonstrations for code intelligence tasks. Jain et
al. [10] combine LLMs with program synthesis for code generation.
Pan et al. [16] categorize the bugs LLMs introduce when translating
code between five languages. Ironproof takes the complementary route of checking each translation with a solver rather than
characterizing errors after the fact.

_Formal_ _Verification_ _of_ _Translations._ Translation validation—
verifying that a compiler or translator preserves semantics—
originates with Pnueli et al. [17] and has been realized in several
practical systems. CompCert [12] provides a fully verified C
compiler whose correctness is proved in Coq. Alive2 [14] performs bounded translation validation for LLVM optimizations
using SMT solving, and has found miscompilation bugs in LLVM.
CertiCoq [2] verifies compilation from Gallina (Coq’s specification language) to C. These systems target compiler correctness
within a single language family. Ironproof addresses a different
problem—cross-language translation validation between COBOL
and Python—which requires bridging a much larger semantic gap.

_SMT-Based Program Equivalence._ Godlin and Strichman [7] formalize regression verification—proving that two versions of a program are semantically equivalent—using SMT solving. Unno et
al. [20] develop constraint-based relational verification techniques
for proving properties about pairs of programs. Lahiri et al. [11]
present SymDiff, a language-agnostic tool for checking program
equivalence using verification conditions. Ironproof adapts these
ideas to the specific context of COBOL-to-Python translation, with
a bespoke Z3 encoding for COBOL’s type system and construct
semantics.

_Positioning._ Ironproof sits at the intersection of three research
threads that have largely evolved independently: legacy modernization (which needs automation), LLM code translation (which needs
guarantees), and formal translation validation (which needs scalability). Ironproof combines rule-based generation, SMT-based
checking and LLM-driven correction; we have not compared it with
commercial modernization tools (§6).

**8** **Conclusion**

We have presented Ironproof, a pipeline for COBOL-to-Python
transpilation that combines rule-based Python emission with Z3based formal equivalence verification and an LLM-driven feedback
loop for error correction. Ironproof parses COBOL programs into a
typed intermediate representation covering 10 constructs, generates
Python with Decimal-typed arithmetic, encodes both programs as
Z3 formulas over shared symbolic variables, and checks whether
any input witnesses a semantic divergence.

On a benchmark of 2,345 COBOL programs—including 1,632
from the GnuCOBOL compiler test suite and 69 from the NIST
CCVS85 validation suite—Ironproof proves equivalence on **606 of**
**the 782 programs that enter the checking path (77.5%)**, and on

Dominik Blain

153 of 291 (52.6%) when the code is independently authored. Our
own pipeline’s 75 failures stay in the denominator. Two limits govern how far those proofs reach. 37 of the independent proofs cover
a single execution of a program that reads input the encoder does
not model, and only 14 proofs quantify over an input that a proved
output depends on. And on two public business-application corpora, the encoder models no program end to end. The benchmark
itself no longer refutes any translation of our generator, because
the later hardening stops earlier the six programs it refuted on
2026-08-26; the obligation’s capacity to fail is shown by those six
and by 38 LLM translations. A baseline run in April 2026 shows
that, on 94 independently authored programs, LLM-only translation
failed on 57%—Z3-confirmed semantic divergences together with
translations our encoder could not verify. PIC-bounded overflow
detection flags at least one out-of-range output in 22.1% of the programs it can analyze—an upper bound, since the analysis quantifies
over unconstrained inputs. Confronting the proved programs of
the 2026-08-26 pipeline with GnuCOBOL 3.2.0 (§5.5), 24 of the 49
we could execute end to end disagreed with the reference runtime
on a variable inside the proof’s own domain. An emission-fidelity
proof is therefore a filter, not a substitute for confrontation with an
implementation.
