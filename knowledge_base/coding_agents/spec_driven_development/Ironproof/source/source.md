# IRONPROOF: COBOL-to-Python Transpilation with SMT-Based Equivalence Checking
Source: https://arxiv.org/abs/2610.11073
Kind: pdf
Fetched: 2026-12-10T17:48:04.554372+00:00
Tool: pdfparse

## **IRONPROOF: COBOL-to-Python Transpilation with SMT-Based** **Equivalence Checking**

Dominik Blain

Ironproof

Canada
dominik@ironproof.ai



**Abstract**


COBOL remains in production in financial institutions and government agencies, and translating it to a modern language risks changing what the programs compute. Large language models (LLMs) can
translate code, but their output carries no guarantee of semantic
equivalence, and a divergence on a few inputs can pass conventional
testing.

We present Ironproof, an end-to-end pipeline that combines
rule-based COBOL-to-Python transpilation with SMT-based formal equivalence verification using the Z3 theorem prover. Given a
COBOL program, Ironproof parses the source into an intermediate representation covering common enterprise COBOL constructs,
generates Python with Decimal-typed arithmetic and @dataclass
working storage, then encodes both programs as Z3 formulas over
shared symbolic inputs and checks whether any input witnesses a
semantic divergence. If no divergence exists (UNSAT), Ironproof
emits a machine-checkable equivalence certificate; if Z3 produces
a counterexample (SAT), the tool can return it to an LLM in a
correction loop, which this paper describes but does not evaluate.

We evaluate Ironproof on a benchmark of 2,345 COBOL programs drawn from the GnuCOBOL compiler test suite (1,632 programs), the NIST CCVS85 validation suite, open-source enterprise
collections, and systematically generated construct variations. The
parser accepts all 2,345 programs; our Python generator refuses
400 rather than emit Python it cannot stand behind. A program
enters the checking path when its COBOL side yields at least one
Z3-encodable output, and 782 do. Of these, **606 (77.5%)** are proved
equivalent, 101 are only partially verified, none is refuted, and 75
fail inside our own pipeline; the remaining 1,563 yield no encodable
output (file I/O, embedded SQL, PERFORM loops, INSPECT) and
are reported separately. Our failures stay in the denominator, since
a rate that excludes them cannot fall. Two qualifications bound
what these proofs mean. The first is provenance: on independently
authored programs (GnuCOBOL, NIST, dscobol, community—not
written by us) the rate is **52.6%** (153 of 291), against 92.3% on programs we wrote. The second is the input domain. **37 of the 153 in-**
**dependent proofs** are on programs that read input—a file, ACCEPT,
parameters—that the encoder does not model, so each covers a single execution of a program that has many. Only **14** proofs quantify
over an input that a proved output depends on, and 15 more have
free inputs that no proved output depends on. The remaining 540
are on closed programs, which have one execution and are fully
covered by it. On two public business-application corpora (AWS
CardDemo and IBM GenApp, 75 programs), the encoder models
no program end to end and 1 of 712 paragraphs. A baseline run in
April 2026 against LLM-only translation found that the LLM failed



on 57% of 94 independently authored programs, counting both Z3confirmed semantic errors and translations our encoder could not
verify. We also report PIC-bounded overflow detection, which flags
truncation risks the unbounded encoding does not model. Finally,
an earlier confrontation of the proofs with GnuCOBOL 3.2.0, on
the pipeline of 2026-08-26, found that **24 of the 49** independently
authored proved programs it could execute disagreed with the runtime on a variable inside the proof’s own domain. These figures
delimit what an emission-fidelity proof establishes.


**CCS Concepts**


- **Software and its engineering** → **Software verification and**
**validation** ; _Compilers_ .


**Keywords**


COBOL modernization, LLM code translation, formal verification,
SMT solving, translation validation, program equivalence


**1** **Introduction**


COBOL, designed in 1959, still runs core systems in banking and
government; Reuters reported in 2017 that $3 trillion in daily commerce flows through COBOL systems [9].

Modernization translates such code to a language like Java or
Python. It requires specialists who understand both ecosystems [19],
and it can introduce semantic regressions: a misread boundary
condition, a rounding difference, or a reordered branch changes
results without failing a test that does not exercise it.

Large language models (LLMs) are used for code translation:
TransCoder [18] translates between programming languages, and
code models such as Codex [3] and StarCoder [13] generate code
from natural language. Commercial offerings including IBM watsonx Code Assistant for Z [8] and AWS Mainframe Modernization [1] specifically target COBOL migration. LLMs provide no
formal guarantee about the semantic correctness of a translation.
Pan et al. find that LLM translations between C, C++, Go, Java and
Python frequently introduce bugs [16]; such errors can produce
correct outputs on most inputs and diverge on specific ones. In
financial and governmental code, such an error changes computed
amounts for every input it affects.

Formal methods offer the complementary guarantee that LLMs
lack. Translation validation, as pioneered by Pnueli et al. [17] and
implemented in systems such as CompCert [12], Alive2 [14], and
CertiCoq [2], provides machine-checkable proofs that a transformed
program preserves the semantics of its source. However, applying
formal verification to legacy COBOL migration faces its own challenges: the semantic gap between COBOL and modern languages

is large, COBOL’s data model (PIC clauses, group items, REDEFINES) has no direct analog in most target languages, and existing
verification infrastructure does not natively support COBOL.

Ironproof combines rule-based transpilation with SMT-based
equivalence checking and LLM-driven error correction: the rulebased generator produces the translation, the solver either proves
it equivalent to our representation of the COBOL or returns a
counterexample, and an LLM can be asked to repair a translation
the solver refutes.


_Industrial_ _context._ Industrial modernization offerings from
IBM [8] and AWS [1] emphasize automation and AI-assisted code
transformation, and industry guidance names failure risk, cost
overruns, operational disruption, regulation and talent shortages
as constraints [5]. Ironproof does not replace migration tooling.
It addresses one question within it: whether translated business
logic is semantically equivalent to the original COBOL.


**Contributions.** This paper makes three contributions:


(1) **A transpilation pipeline with SMT-based equivalence**

**checking.** We present Ironproof, a system that parses
COBOL into an intermediate representation, generates
Python via rule-based transpilation, encodes both programs
as Z3 formulas over shared symbolic inputs, and checks
semantic equivalence. The tool also includes a loop that
returns Z3 counterexamples to an LLM for correction; it is
described but not evaluated here (§3).
(2) **An SMT encoding of the COBOL computational core**

**and** **its** **Python** **translation.** We define a parser and
Python code generator covering 10 COBOL construct types
(arithmetic, conditionals, EVALUATE, PERFORM loops,
MOVE, CALL, EXEC SQL, file I/O, GO TO, and COPY
books). Of these, four form the Z3-encodable fragment over
which we establish formal equivalence—arithmetic operations (COMPUTE, ADD/SUBTRACT/MULTIPLY/DIVIDE),
MOVE, IF/ELSE, and EVALUATE—together with bounded
compositions of them. The remaining six (PERFORM loops,
CALL, EXEC SQL, file I/O, GO TO, and COPY books) are
detected and not encoded; an output that depends on them
is left unverified rather than proved (§3.3). Some proved
programs still contain such constructs, flattened identically
on both sides by the shared parser; §5.4 counts them (31 of
606).
(3) **A large-scale empirical evaluation with LLM baseline.**

We evaluate Ironproof on 2,345 COBOL programs, including 1,632 from the GnuCOBOL compiler test suite and 69
from the NIST CCVS85 validation suite. We prove equivalence on 606 of the 782 programs that enter the checking
path (77.5%; 52.6% on independently authored code), state
how many of those proofs cover a single execution of a
program that reads input (37) and how many quantify over
an input that a proved output depends on (14), and compare
against an LLM-only baseline run in April 2026, which fails
on 54 of 94 independently authored programs (57%), counting translations our encoder could not verify as failures.
We also introduce PIC-bounded overflow detection (§5).



Dominik Blain


**2** **Motivating Example**


Consider a simplified tax-bracket calculation. The COBOL source
uses an EVALUATE TRUE construct to select the applicable marginal
tax rate based on income brackets:


**Listing 1: COBOL tax bracket calculation using EVALUATE**

**TRUE with** ≤ **boundaries.**


Listing 2 is a translation of this program in which the boundary
operator <= has been replaced with strict inequality <. It is written
by hand to illustrate the class of error; it belongs to the conditionallogic category of the LLM errors reported in §5.8:


**Listing 2: Python translation with a** _<_ **vs.** ≤ **boundary error**

**(hand-written).**


This translation is _almost_ correct. For the vast majority of income
values, both programs produce identical results. Standard unit tests
with representative inputs (e.g., $30,000, $75,000, $150,000) would
pass. The divergence manifests only at exact bracket boundaries:
when INCOME equals exactly 47,150, 100,525, or 191,950.

Both programs are encoded as Z3 formulas over a shared symbolic variable INCOME, and the solver is asked for an assignment
on which a COBOL output differs from the corresponding Python
output. Z3 returns SAT with a concrete counterexample:


**Listing 3: Solver result for Listings 1 and 2, condensed from**

**the tool’s output. Inputs and command: papers/motivating/.**


At INCOME = 191,950, the COBOL program applies the 24% rate
(because 191 _,_ 950 ≤ 191 _,_ 950 is true), while the Python translation
applies 32% (because 191 _,_ 950 _<_ 191 _,_ 950 is false, falling through to
the else branch). On that input the two programs differ by 15,356
in TAX-AMT.



![](../images/source-p2-1.png)

![](../images/source-p2-2.png)

![](../images/source-p2-3.png)

IRONPROOF: COBOL-to-Python Transpilation with SMT-Based Equivalence Checking



![](../images/source-p3-1.png)





















**Figure 1: Architecture of the Ironproof pipeline. The pri-**

**mary data flow proceeds top-to-bottom; the feedback path**

**(right)** **activates** **when** **Z3** **finds** **a** **counterexample** **and** **re-**

**prompts the LLM with the counterexample and the incorrect**

**Python.**


The example shows three properties of the class of errors
Ironproof targets: the change is syntactically minimal (one
character); it changes the computed result; and tests that do not
target the boundary values do not reveal it.

When the translation comes from an LLM, the correction loop
(§3.4) can send this counterexample back to the model.


**3** **Approach**


Ironproof operates as a five-stage pipeline: COBOL parsing, rulebased Python generation, Z3 semantic encoding of both programs,
equivalence checking, and (optionally) LLM-driven feedback correction. Figure 1 illustrates the architecture.


**3.1** **COBOL Parser**


Ironproof’s parser operates in three phases: preprocessing, lexical
normalization, and structural parsing.


_Preprocessing._ A preprocessor resolves COPY book directives by
searching a configurable set of directories for the referenced copybook files (.cpy, .cbl, .cob), inlining their contents at the point
of reference. This is necessary because COBOL programs in production frequently factor shared data definitions into copybooks
that are included at compile time.


_Normalization._ COBOL’s fixed-format layout (columns 1–6 for
sequence numbers, column 7 for continuation/comment indicators,
columns 8–72 for code) is normalized: comment lines (column 7 =

- or /) are removed, and the code area is extracted and uppercased.
This produces a flat token stream amenable to recursive-descent
parsing.


_Structural Parsing._ The parser identifies two top-level divisions:
the Data Division, from which it extracts variable declarations



with PIC clauses, and the Procedure Division, which it decomposes into named paragraphs and a main body. The PicType system
models COBOL’s picture-string type notation, extracting integer
digit count, decimal digit count, signedness, and alphanumeric status from PIC strings such as S9(8)V99 or X(20).

The parser recognizes 10 COBOL construct types, each mapped
to a typed intermediate representation (IR) node:


(1) **COMPUTE** : Arithmetic assignment (COMPUTE X = expr).
(2) **IF/ELSE** : Conditional branching with compound conditions

(AND/OR), nested bodies, and optional ELSE.
(3) **EVALUATE** : Multi-way branching (COBOL’s switch/case),

including EVALUATE TRUE with arbitrary conditions per
WHEN clause.
(4) **PERFORM** : Loop constructs, including PERFORM n TIMES,

PERFORM UNTIL, PERFORM VARYING, and paragraph invocation.
(5) **MOVE** : Data movement (MOVE src TO tgt1 tgt2).
(6) **ADD/SUBTRACT/MULTIPLY/DIVIDE** : Arithmetic
verbs with optional GIVING and REMAINDER clauses.
(7) **CALL** : Subprogram invocation (CALL ’prog’ USING var1

var2).
(8) **EXEC SQL** : Embedded SQL with INTO host variable bind
ing.
(9) **File I/O** : OPEN, READ (with AT END), WRITE (with FROM), and

CLOSE.
(10) **GO TO** : Unconditional transfer of control, flagged for man
ual review.


The parser produces a IronproofProgram structure containing
the program name, a dictionary of typed variables, a dictionary
of named paragraphs (each containing a list of IR statements), the
main procedure body, resolved copybook references, and Boolean
flags indicating the presence of SQL, file I/O, and GO TO constructs.


**3.2** **Python Emission**


The code generator maps the COBOL IR to Python. Three design
decisions merit discussion.


_Decimal_ _Arithmetic._ COBOL’s fixed-point decimal arithmetic
is semantically distinct from IEEE 754 floating-point. A COBOL
variable declared as PIC 9(8)V99 represents a decimal number
with 8 integer digits and 2 fractional digits, with exact decimal
semantics. We map all numeric COBOL variables to Python’s
decimal.Decimal type, preserving exact arithmetic. This avoids an
entire class of translation bugs related to floating-point rounding.


_Working_ _Storage_ _as_ _Dataclass._ COBOL’s WORKING-STORAGE
SECTION defines program-scoped mutable state. We represent
this as a Python @dataclass named WorkingStorage, with each
COBOL variable mapped to a typed field with an appropriate
default value derived from its PIC clause. This provides a single,
typed state container that is passed to all generated functions,
mirroring COBOL’s flat variable namespace.


_Paragraphs_ _as_ _Functions._ Each named COBOL paragraph becomes a Python function that accepts a WorkingStorage instance.
PERFORM paragraph-name translates to a function call. GO TO statements are translated to function calls with a review comment, as

COBOL’s unstructured control flow cannot always be faithfully
represented in Python’s structured control model.


**3.3** **Z3 Semantic Encoding**


The core of Ironproof’s verification is a dual encoding: both the
COBOL program (via its IR) and the Python translation (via its AST)
are mapped to Z3 formulas over shared symbolic variables.


_Variable Mapping._ For each numeric variable in the COBOL program’s WORKING-STORAGE, we create a Z3 Real variable. Variables
that are read before they are written and are not fixed by a VALUE
clause become _input variables_ ; variables that are assigned become
_output variables_ . The equivalence question is then: for all valuations
of input variables, do the COBOL and Python programs produce
identical output variables?


_COBOL Encoding._ The COBOL IR is traversed, and each statement is interpreted symbolically:


  - **COMPUTE** and arithmetic verbs update the symbolic environment by evaluating the expression tree over Z3 terms.

  - **IF** and **EVALUATE** produce Z3 If(cond, then_val,
else_val) terms, merging the symbolic state from each
branch.

  - **MOVE** propagates the source value (or a Z3 constant for
literals) to the target variables.

  - Conditions are mapped to Z3 comparisons: <=, <, >=, >, =,
and NOT=.


_Python Encoding._ The Python source is parsed using Python’s
ast module. The AST is then traversed with a symbolic interpreter that maps assignments to Z3 updates, conditionals to Z3
If terms, arithmetic to Z3 arithmetic, and Decimal constructors
to Z3 RealVal constants. The traversal produces a set of output
variable formulas analogous to those from the COBOL encoding.


_Equivalence Query._ Given COBOL output formulas { _𝑜_ _[𝐶]_ 1 _[, . . .,𝑜]_ _𝑘_ _[𝐶]_ [}]

and Python output formulas { _𝑜_ 1 _[𝑃][, . . .,𝑜]_ _𝑘_ _[𝑃]_ [}] [over shared input vari-]

ables _𝑥_ - = ( _𝑥_ 1 _, . . .,𝑥𝑛_ ), we assert:



_𝑖_ _[𝑃]_ [(�] _[𝑥]_ [)] (1)



∃� _𝑥_ ∈D :



_𝑘_



_𝑖_ =1



_𝑜_ _[𝐶]_



_𝑖_ _[𝐶]_ [(�] _[𝑥]_ [)] [≠] _[𝑜]_ _𝑖_ _[𝑃]_



Dominik Blain


**Algorithm 1** LLM-Z3 Feedback Loop


**Require:** COBOL source _𝑆𝐶_, maximum number of LLM calls _𝐾_ = 3
**Ensure:** Equivalence certificate, or a report that no certificate was

emitted

1: _𝑆𝑃_ ← LLM-Translate( _𝑆𝐶_ ) _⊲_ LLM call 1

2: **for** _𝑖_ = 1 **to** _𝐾_ **do**

3: _𝑟_ ← Z3-Check(∃� _𝑥_ : _𝜙𝐶_ (� _𝑥_ ) ≠ _𝜙𝑃_ (� _𝑥_ ))

4: **if** _𝑟_ = UNSAT for every output **then**

5: **return** Emit-Certificate( _𝑆𝐶,𝑆𝑃_ )

6: **else if** _𝑖_ = _𝐾_ **then**

7: **return** Report( _𝑟_ )


8: **end if**

9: _𝑆𝑃_ ← LLM-Correct( _𝑆𝐶,𝑆𝑃,_ Counterexamples( _𝑟_ )) _⊲_
LLM call _𝑖_ + 1; the list may be empty


10: **end for**


but not encoded. The certificate records which constructs were
detected and which were formally verified.


**3.4** **LLM-Z3 Feedback Loop**


When Z3 returns SAT, Ironproof extracts the counterexample
and uses it to construct a targeted correction prompt for the LLM.
Algorithm 1 describes this process.

The correction prompt includes: (1) the original COBOL source,
(2) the current (incorrect) Python translation, (3) the concrete counterexample input values, (4) the expected output (from the COBOL
Z3 formula) and the actual output (from the Python Z3 formula),
and (5) an instruction to fix the specific semantic divergence. This
provides the LLM with a precise, actionable error signal rather than
a vague instruction to “try again.”

The loop makes at most _𝐾_ = 3 LLM calls: one translation and
up to two corrections. **We** **do** **not** **evaluate** **the** **loop** **in** **this**
**paper.** An earlier evaluation on five programs was not recorded
in a form we can re-derive. The current verdict rules also require
that a translation be executed (a smoke run) before any certificate
is emitted. A translation in the function form an LLM produces is
not executed by that smoke run, so the current loop withholds a
certificate on it.


**4** **Implementation**


Ironproof is implemented in about 3,300 non-blank, non-comment
lines of Python 3 (ironproof_core.py). The implementation depends on three external components:


  - **Z3 Solver** (z3-solver Python package, version 4.16; other
versions can change which outputs are Z3 expressions, and
so the counts): Microsoft Research’s SMT solver [4], used
for all equivalence queries. Z3 is invoked via its Python
API with a configurable timeout (default: 15 seconds per
variable per program).

  - **LLM Backend** : The LLM backend for COBOL-to-Python
translation and correction. We use claude-opus-4-7 with
a 2,048-token output limit; all LLM results reported here
were produced with that model, and the raw result files
record it. The translation prompt instructs the model to



where D defines input bounds (e.g., 0 ≤ _𝑥_ _𝑗_ ≤ 10 [7] for financial
amounts). If Z3 returns UNSAT, no such input exists and the programs are semantically equivalent over D. If Z3 returns SAT, the
model provides a concrete counterexample—specific input values
that produce different outputs.


_Scope and Limitations._ This encoding covers _pure computational_
_sections_ : straight-line arithmetic, conditionals, and multi-way
branches without loops, I/O, or external calls. The use of Z3
Real (infinite-precision rationals) means the encoding is an overapproximation: it does not model overflow, truncation on store, or
rounding (see §6). For PERFORM loops we do not encode the loop
body symbolically (which would require loop invariant synthesis);
an output that depends on a loop is left unverified, unless the parser
has flattened the loop identically on both sides (§5.4). Similarly,
EXEC SQL, file I/O, CALL, and GO TO constructs are flagged

IRONPROOF: COBOL-to-Python Transpilation with SMT-Based Equivalence Checking


$ PYTHONHASHSEED =0 python3 ironproof_core.py --cobol prog.cbl
$ PYTHONHASHSEED =0 python3 ironproof_core.py --demo -bug


produce a single function, use Decimal types, preserve exact conditions, and emit no comments or imports. We report
results with a single model; comparative evaluation across
LLMs is left to future work.

  - **Python** **ast** **module** : Used to parse the LLM-generated
Python code into an abstract syntax tree for Z3 encoding.
This is part of the Python standard library.


_Certificate_ _Format._ Upon successful equivalence verification,
Ironproof emits a JSON certificate containing: the program name,
a verdict (EQUIVALENT, NON-EQUIVALENT, TRADUCTION-INVALIDE
for a translation that does not run, or ABSTENTION when nothing
is refuted but not every output is proved), SHA-256 hashes of both
source and target, the proof method, a formal proof statement
(¬∃� _𝑥_ : _𝑓𝐶_ (� _𝑥_ ) ≠ _𝑓𝑃_ (� _𝑥_ ) for equivalence), a list of detected constructs
(SQL, file I/O, GO TO, paragraph count, resolved copybooks), and
per-variable proof results including status, timing, counterexample
(if any), and details. To make “machine-checkable” literal rather
than nominal, each proved variable also carries the self-contained
SMT-LIB2 obligation Z3 discharged (declarations, assertions, and
check-sat); a third party re-checks a certificate by feeding each
obligation to any SMT solver and confirming unsat, without
trusting our solver invocation. We verify this end-to-end in
papers/verify_smt2.py, which re-checks every obligation in
a fresh z3 instance (113 of 113 obligations unsat on the first 40
proved programs).


_Parser_ _Coverage._ The COBOL parser handles a subset of
the COBOL-85 standard. It does not handle: INSPECT/STRING/
UNSTRING (string manipulation), SORT/MERGE (file sorting), ALTER
(self-modifying code), REDEFINES (storage overlay), OCCURS/
OCCURS DEPENDING ON (table handling), COMP-3 (packed decimal),
level-88 condition names (Boolean flags), or nested programs.
These are recognized and flagged rather than silently ignored. We
note that several of these unsupported constructs (level-88, OCCURS,
REDEFINES) are pervasive in production COBOL and represent a
significant gap in coverage.


_Reproducibility._ Our source code, the scripts that produce the
figures of §5, and the benchmark programs we may redistribute
[are at https://github.com/dom-omg/ironproof-cobol: the generated](https://github.com/dom-omg/ironproof-cobol)
and hand-written programs, the NIST CCVS85 suite (public domain), and the community programs (MIT and CC-BY-4.0). Not
reproducible from it: the runtime confrontation of §5.5, whose harness was not versioned; the CardDemo/GenApp measurement of
§6, which depends on a separate pipeline; the extraction of the GnuCOBOL programs from the upstream test suite, whose files can be
checked against the hashes but not regenerated by a script; and Table 4, a dated record of an earlier pipeline. The other two sources are
not redistributed. The GnuCOBOL test suite is GPL-3.0 and available
upstream; the dscobol collection carries no license. Both are identified file by file by SHA-256 in benchmark/CORPUS_TIERS.sha256,
so a replication can check that it runs on the exact bytes we measured. The tool can be invoked via command line:



**Table 1: Benchmark composition: 2,345 COBOL programs.** [1]


**Source** **Description** **Retained**


GnuCOBOL tests Compiler test suite (GPL-3.0) 1,632
Generated Combinatorial construct variations 440
dscobol collection Enterprise COBOL (DB2, VSAM, batch) 113
NIST CCVS85 Standard validation suite (public domain) 69
Hand-written All 10 construct types + 5 stress tests 60
Community / OMP Open-source programs (MIT, CC-BY-4.0) 31


**Total** 2,345


_Enter checking path (COBOL yields an encodable output)_ 782
_of which proved equivalent_ 606
_No encodable output (I/O, SQL, loops, INSPECT)_ 1,563


**5** **Evaluation**


We evaluate Ironproof along five research questions:


**RQ1** On what fraction of COBOL programs do parsing and

Python emission run to completion without crashing?
**RQ2** How many translations does Z3 prove semantically

equivalent?
**RQ3** What is the runtime performance of the pipeline?
**RQ4** Can PIC-bounded overflow detection identify errors

missed by unbounded verification?
**RQ5** How does Ironproof’s rule-based transpilation com
pare to LLM-only translation?


**5.1** **Benchmark**


We assembled a benchmark suite of 2,345 COBOL files from multiple
open-source repositories (Table 1). They include 76 byte-identical
copies, in 59 groups, mostly among the GnuCOBOL tests; we count
files, as every figure of this paper does. The suite comprises: (1)
1,632 programs extracted from the GnuCOBOL compiler test suite,
which exercises the full breadth of COBOL-85 constructs; (2) 69 programs from the NIST CCVS85 standard validation suite [15] (public
domain); (3) 113 programs from the dscobol enterprise COBOL
collection (DB2, VSAM, batch); (4) 31 community programs: 23
from COBOL-Examples (MIT) and 8 from the Open Mainframe
Project COBOL Programming Course (OMP, CC-BY-4.0); (5) 60
hand-written programs covering all 10 supported construct types
plus 5 stress tests targeting DIVIDE INTO semantics, PIC overflow,
and decimal truncation; and (6) 440 systematically generated programs covering combinatorial variations of arithmetic, conditionals,
and control flow.

Counting non-empty lines, programs range from 4 to 7,693 lines
(median: 18, mean: 68). The proved fragment (606 programs) ranges
from 8 to 7,693 lines (median: 17, mean: 130); a few very large
GnuCOBOL test programs pull the mean up. The GnuCOBOL,


1The initial GnuCOBOL extraction yielded 2,072 candidate programs; we excluded 440
that exercise advanced language features (intrinsic functions, reference modification,
SCREEN SECTION, inter-program communication) producing Python code patterns
our Z3 AST encoder cannot handle. The NIST CCVS85 suite contains approximately
459 test programs; we retained 69 that parsed successfully under our recursive-descent
parser—the remaining programs exercise COBOL features outside our parser scope
(INSPECT, REDEFINES, OCCURS, level-88 conditions, nested programs). These exclusions reflect limitations of our implementation, not of the source COBOL. All dscobol,
community, hand-written, and generated programs were retained without exclusion.

**Table 2: Parse and Python emission by source. Emission be-**

**low 100% is a refusal by our generator, not a crash.**


**Source** **N** **Parse** **Python emission**


GnuCOBOL tests 1,632 100% 79.2%
Generated 440 100% 100%
dscobol collection 113 100% 70.8%
NIST CCVS85 69 100% 79.7%
Hand-written + stress 60 100% 95.0%
Community / OMP 31 100% 67.7%


**Total** 2,345 100% 82.9%


NIST, dscobol, and community programs are _independently_ _au-_
_thored_ COBOL: not written by the author of this paper. They are
not free of selection, since the exclusions in the footnote to Table 1
remove programs outside our parser’s or encoder’s reach; only the
generated and hand-written sets are ours. We use this definition
of “independently authored” throughout. The majority (1,563 programs, 66.7%) yield no Z3-encodable output at all; a further 176
enter the checking path without being proved (101 partially verified,
75 pipeline failures). We keep these categories distinct in §5.3 rather
than reporting a single “outside scope” figure, since the last group
consists of our own pipeline’s failures rather than properties of the
input.


**5.2** **Results: RQ1 – Parse and Emission**

**Crash-Freedom**


Table 2 reports the parse and emission rates by source.

The parser completes on all 2,345 benchmark programs; for the
NIST suite this holds by selection, since the footnote to Table 1
retains only programs that parsed. Python emission completes on
1,945 (82.9%); on the other 400 our generator refuses to emit. In 276
of them a COBOL name cannot be mapped to a Python identifier,
and in 124 the emitted text would not compile as Python. An earlier
version of the generator emitted text in both cases and counted it
as a success. Where a program rests on unsupported constructs—
INSPECT, STRING, OCCURS, REDEFINES, nested programs—those
sections are recognized but not modeled, and level-88 condition
names are skipped by the parser. Whether a program enters the
checking path is decided on the COBOL side, before emission (§5.3).
A refusal therefore counts against the proof rate only when the
program’s COBOL yields something encodable: 47 of the 400 do,
and they are among the 75 pipeline failures.


_Emission is a refusal point, not a proof._ That emission completes
still does not mean the emitted Python is right. It means the text
compiles and every name it writes is a declared data name. Fitness
for verification is decided downstream (§5.3).


**5.3** **Results: RQ2 – Z3 Proof Rate**


A program _enters the checking path_ when its COBOL side yields
at least one Z3-encodable output variable. This is decided before
Python emission and does not depend on our generator. Of the
2,345 programs, 782 enter; the remaining 1,563 yield none and are
flagged as outside the encodable fragment. A parse or a COBOL



Dominik Blain


**Table 3: Z3 equivalence outcomes on 2,345 programs. Every**

**program falls in exactly one row; no outcome is folded into**

**another.**


**Outcome** **Count (%)**


UNSAT (equivalent, proof emitted) 606 (25.8%)
SAT (counterexample found) 0 (0.0%)
Partial (some outputs not verified) 101 (4.3%)
Pipeline failure (not checked) 75 (3.2%)
No Z3-encodable output (I/O, SQL, loops) 1,563 (66.7%)


**Total** 2,345 (100%)


encoding that raises keeps the program in the denominator, since
we cannot tell that it is out of scope and the failure is ours. Of
the 782, 707 complete a decision procedure (606 proved equivalent,
101 partially verified, none refuted) and 75 fail inside our pipeline.
Table 3 summarizes the outcomes.


_Proof rate._ Among the 782 programs entering the checking path,
606 ( **77.5%** ) are proved equivalent. Restricted to the 707 programs on
which a decision procedure terminates, the rate is 85.7%. We report
the former as the headline figure because the latter excludes the 75
programs our own pipeline could not process, and excluding one’s
own failures from a denominator makes the resulting rate unable
to fall—a rate that cannot go down does not measure anything. A
solver query that times out (15 seconds per output variable) returns
UNKNOWN, and its program is counted as partial, never as proved.


_What_ _the_ _101_ _partial_ _verdicts_ _are._ In 89 of them, every output
that is not proved is marked unverified: the encoder could not
carry its value through an unmodeled construct upstream, and
an output we did not encode is not reported as equivalent. In 8,
the Python side produces no value for an output the COBOL side
defines. In 2, the model is flagged as corrupted. In the last 2, Z3
finds a counterexample whose witness assigns inputs that have no
declared range; we do not report a counterexample we cannot place
in the program’s input domain as a refutation.


_What_ _the_ _proofs_ _quantify_ _over._ The obligation ¬∃� _𝑥_ : _𝑓𝐶_ (� _𝑥_ ) ≠
_𝑓𝑃_ (� _𝑥_ ) ranges over the program’s free inputs: variables read before
they are written and not fixed by a VALUE clause. In this benchmark that domain is usually empty, and what that means depends
on whether data can enter the program at all. Of the 606 proved
programs, **540** **are** **closed** : they have no input surface (no file,
ACCEPT, LINKAGE parameter, embedded SQL or SORT) and a VALUE
clause fixes every variable. A closed program has a single execution, so evaluating both artifacts on it covers the program’s whole
behaviour. The proof is complete, but it is a proof about one computation, and 453 of these 540 are programs we generated or wrote.
**37 are open** yet carry no free input: they read a file, accept a value
or receive parameters, and the encoder models none of those inputs
as free. For them the proof covers one execution of a program that
has many; all 37 are independently authored. The remaining 29
have free inputs, and **14** have a proved output that depends on
one. Only for those 14 does the quantifier range over a domain that
matters. Each certificate records its domain (input_domain). The
input-surface detector is a keyword match on code columns, not a

IRONPROOF: COBOL-to-Python Transpilation with SMT-Based Equivalence Checking


parser, and can miss an unusual form; the counts are re-derivable
with papers/rq_breakdown.py.


_Reproducibility: deterministic by construction._ An earlier version
of the pipeline was not deterministic: three runs on an unchanged
tree and corpus produced 586, 587, and 588 proved programs and
either six or seven refutations. The cause was three set-union iterations (set(then_env) | set(else_env)) in the Z3 encoder—
Python randomizes _set_ iteration order per process, which changed
the order in which the merged If-expressions were assembled and
thus the order assertions reached the solver, flipping a small number
of marginal queries between unsat, sat, and unknown. (An earlier
note attributing this to _dict_ iteration was wrong: Python 3.7+ dicts
are insertion-ordered and unaffected.) Sorting those unions by variable name removed the dependency at its source. The figures of this
version were produced with PYTHONHASHSEED=0; the two scripts
that check them against this paper (check_paper_numbers.py,
check_paper_consistency.py) refuse to run without it. A second defect of the same encoder made the figures unreproducible
in a different way: the merge rebuilt If(c, x, x) for every assigned variable, even when no branch had touched it, and on one
7,693-line GnuCOBOL program the term grew until a run no longer
finished. The merge now keeps x, which has the same value; one
consequence is that six outputs previously dropped as unverified,
because x sat under a contaminated condition, are now encoded.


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

**(means are additive); a total median and p95 are not reported**

**because medians and quantiles are not additive across stages.**


**Stage** **Mean** **Median** **p95**


COBOL parsing 1.61 0.20 1.09
Python emission 1.10 0.29 1.02
Z3 encoding (COBOL + Python) 2,797.39 1.55 14.70
Z3 equivalence check 477.01 0.61 2.30


**Total** (mean is additive) **3,277.12**   -   

them: the slowest program takes 296 seconds to encode, and the
slowest equivalence check takes 36 seconds. Encoding’s mean (2.8 s)
is about 1,800 times its median. Parsing and emission are negligible
at both ends of the distribution, and the solver is not the bottleneck;
constructing the terms handed to it is. The measurement run, which
classifies all 2,345 programs and also re-runs parse and emission
on each of them, took 33 minutes on one core, almost all of it on
those few programs.


**5.7** **Results: RQ4 – PIC-Bounded Overflow**

**Detection**


Ironproof’s overflow detection mode checks whether any output
variable can exceed its PIC-declared range under valid inputs. This
goes beyond equivalence checking: even if COBOL and Python produce identical results, an overflow in the COBOL program indicates
a latent bug that the migration should surface rather than silently
reproduce.


_At benchmark scale._ We ran the detector over every program
entering the checking path. Of the 782, 754 complete the overflow
analysis; for 27 the COBOL encoding raises before the query, and for
1 the overflow query itself fails. The detector uses only the COBOL
side, so the 47 programs our generator refuses are analyzed. **167 of**

**the 754 (22.1%) contain at least one output variable that Z3 can**

**drive outside its PIC-declared range**, for 4,845 flagged variables
in total. The distribution is concentrated: 99 programs flag a single
variable, 31 flag two, and 37 flag three or more; the maximum, 500
variables, comes from one very large GnuCOBOL test program. The
figures are re-derivable with papers/overflow_breakdown.py.

**This is an upper bound on real risk, not a defect count.** The
analysis quantifies over _unconstrained_ symbolic inputs, so any accumulator narrow enough will admit some valuation that overflows
it—a PIC 9(2) record counter is flagged even if the file it counts
never holds a hundred records. Establishing which flags correspond
to reachable states requires input constraints the source does not
carry, which we do not infer. The useful reading is a ranking of
where narrow fields meet unbounded arithmetic, not a verdict on



**Table 6: Baseline comparison on the 586 programs that were**

**proved** **at** **the** **time** **the** **baseline** **was** **run.** **Ironproof’s** **col-**

**umn is 586/586 by construction: this set was** _**defined**_ **as the**

**programs it proved, so the figure characterizes the LLM, not**

**Ironproof. Ironproof’s own failure rate is reported in Ta-**

**ble 3.**


**Approach** **N** **Proved** **Errors** **Unverif.**


Ironproof (rule + Z3) 586 586 (100%) 0 0
LLM-only (no verif.) 586 520 (88.7%) 38 (6.5%) 28 (4.8%)


each site. What the measurement does establish is that the condition is common rather than exotic: it is not confined to a stress test
we wrote.


_Worked_ _example._ On our overflow stress test (program
OVERFLOW-TEST, 13 variables), the detector identifies three
PIC range violations, each with a concrete witness:


  - WS-OVERFLOW-SUM (PIC 9(2), range [0, 99]): computed
value 105 exceeds capacity. In COBOL, the high-order digit
is truncated, producing 05. In Python, the value is 105.

  - WS-TOTAL-PCT (PIC 9(2)V99, range [0, 99.99]): three percentages summing to 100.00 exceed the field capacity.

  - WS-NEW-BAL (PIC 9(3)V99, range [0, 999.99]): deposit
pushes balance to 1005.50, exceeding 3-digit capacity.


For programs with symbolic inputs, the Z3 solver searches for
input valuations that produce out-of-range outputs, providing concrete counterexamples when overflow is possible.

The check targets computations where COBOL’s truncation on
store diverges from Python’s arbitrary-precision arithmetic, which
the unbounded equivalence query does not model.


**5.8** **Results: RQ5 – Baseline Comparison:**

**Rule-Based vs. LLM-Only**


To quantify the value of Ironproof’s rule-based transpilation and
Z3 verification layer, we compare against a baseline consisting of
direct LLM translation without any formal verification. For each
of the 586 programs in the proved fragment as identified when
this experiment was run, in April 2026, we prompt the same LLM
used in the feedback loop (§3.4) to translate the COBOL source
to Python, then verify the LLM-generated translation against the
COBOL IR using Z3. This set is not the current proved fragment
(606 programs, §5.3), and the baseline has not been re-run on the
current code, which would require new LLM calls; we report the
set and the encoder actually used rather than restate them against
a run the baseline did not use.

Table 6 summarizes the results. Ironproof’s column is 586 of
586 by construction (the set was defined as the programs it proved).
The LLM-only baseline produces 38 confirmed semantic errors (Z3
returns SAT with a concrete counterexample) and 28 translations
that fall outside our verification scope—either because the LLM
emitted Python constructs our Z3 encoder cannot model, or because the equivalence query timed out as UNKNOWN. On this set
Ironproof has neither category, because the set was defined as the
programs it proved. We report the 38 SAT-confirmed errors and

the 28 unverifiable translations together (66 programs total, 11.3%)
as the gap that formal verification detects; only the 38 SAT cases
are categorized in the error taxonomy below, since UNKNOWN
outcomes do not yield a diagnostic counterexample.


_Where the baseline gap actually is._ This 586-program set is the
fragment Ironproof proved, so its 100% column is true by construction and characterizes the LLM, not Ironproof—whose own rate on
independent code is 52.6% today (§5.3). The LLM’s failures concentrate sharply by provenance: of the 94 independently authored programs in this baseline subset (GnuCOBOL, NIST, dscobol) it proves
only 40 (42.6%), commits 30 Z3-confirmed semantic errors, and
leaves 24 unverifiable, whereas on the 490 programs we generated
or wrote it proves 480 (98.0%). The unverifiable class is a limitation
of the shared encoder, not a difference between the generators—the
LLM’s 24 independent unverifiable cases are the same kind of gap
as Ironproof’s own independent pipeline failures—so the encoderneutral comparison looks only at Z3-decided outcomes. There the
LLM was refuted on 30 of 94 (32%) in April. For the rule-based
generator we have no measurement from April on the same population. On 2026-08-26 it was refuted on 6 programs (Table 4), and
on the current code on none of its 291 independent checking-path
programs (153 proved, 66 partially verified, 72 pipeline failures).
The encoder changed between these dates, so we do not set either figure against the LLM’s 32%. The split is re-derivable with
papers/baseline_split.py.


_Error distribution by source._ The LLM failure rate varies sharply
across benchmark sources, ranging from 0% on synthetic inputs
to 80% on enterprise code. On the 440 generated programs (pure
arithmetic and conditionals), the LLM achieves 100% correctness—
unsurprising, since these programs exercise narrow, predictable
patterns. On independently authored code, failures dominate: **27**
**of** **53** GnuCOBOL compiler tests fail (51% failure rate), **7** **of** **16**
NIST CCVS85 programs fail (44%), and **20** **of** **25** dscobol enterprise programs fail (80%). Aggregated across the GnuCOBOL, NIST,
and dscobol sources—94 programs, the subset of independently authored code used for this baseline—the LLM fails on **54 programs**
**(57%)** —30 Z3-confirmed semantic errors and 24 unverifiable translations, not 54 confirmed errors. (The few community programs, also
independently authored, are counted with the hand-written set for
this comparison rather than in the 94.) The remaining 12 failures
occur on the 50 hand-written and 2 community programs (23% combined failure rate). On this baseline, LLM translation failed far more
often on independently authored COBOL than on the programs we
generated.


_Error taxonomy._ Z3 counterexamples on the 38 failed LLM translations reveal semantic errors across three categories:


  - **Initialization and counting errors** (21 programs): The
LLM produces incorrect initial values or off-by-one counter
updates, causing divergences on the first or last loop iteration. These errors are characteristic of programs with file
I/O record counting and paragraph-level control flow.

  - **Conditional logic errors** (10 programs): The LLM misinterprets compound conditions (AND/OR combinations),
nested EVALUATE branches, or NOT conditions, producing
incorrect branch selection for specific input ranges.



Dominik Blain


  - **Arithmetic and type errors** (7 programs): The LLM introduces computation errors including decimal precision
loss, incorrect operator precedence in chained arithmetic,
and missing GIVING clause handling.


On the independently authored COBOL in our baseline, LLMonly translation failed on 57% of programs. The rule-based code
generator is not defect-free either: in the 2026-08-26 snapshot Z3
refuted 6 of its translations (§5.4). What the verification layer provides is not a generator that cannot err, but a machine-checkable
filter that separates the translations we can stand behind from
those we cannot. For programs outside the Z3-encodable fragment,
Ironproof makes no equivalence claim.


**6** **Discussion**

**6.1** **Threats to Validity**


_Internal Validity._ The full benchmark spans 2,345 programs (median: 18 non-empty lines, mean: 68, range: 4–7,693). The proved
fragment (606 programs) has median 17 lines, mean 130, max 7,693
lines. More important than size is the input domain: 37 proofs cover
a single execution of a program that reads input the encoder does
not model, and only 14 quantify over an input that a proved output
depends on (§5.3). The provable fragment is concentrated in purecomputation programs; larger programs use I/O, loops, and string
operations outside Z3 scope. Our evaluation measures Ironproof’s
capability on this pure-computation fragment, not on full-system
migration. Production COBOL programs commonly span thousands
of lines with complex inter-paragraph control flow.

The Z3 encoding uses Real arithmetic (infinite-precision rationals) to model both COBOL fixed-point and Python Decimal values.
This is an _over-approximation_, not a sound encoding of COBOL semantics: Z3 Real does not model the finite range constraints of
COBOL PIC clauses (e.g., PIC 9(2) can only represent values 0–99;
incrementing 99 causes overflow or truncation depending on the
compiler), nor does it model the ROUNDED clause or truncation behavior. Consequently, the encoding may _miss_ divergences caused
by overflow, truncation, or rounding—an equivalence proof does
not cover divergences caused by overflow, by truncation on store
(which occurs within range, for fractional digits), or by rounding.
A more precise encoding using Z3 BitVec or bounded integer constraints with explicit range checks would be required to model
these behaviors faithfully. We consider this a significant limitation
that future work must address.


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

Ironproof does not claim to solve the full COBOL modernization problem. Its formal verification is limited to pure computational
sections, its parser covers a narrow subset of COBOL-85, and comparison against commercial modernization tools remains necessary.
Within its scope, it shows that SMT-based equivalence checking
can provide machine-checkable proofs for cross-language translation validation, or concrete counterexamples where a translation
diverges.


**Acknowledgments**


The author declares a financial interest in the system evaluated.


**References**


[1] Amazon Web Services. 2026. AWS Mainframe Modernization. Product page.

[https://aws.amazon.com/mainframe-modernization/, accessed 2026-10-07.](https://aws.amazon.com/mainframe-modernization/)

[2] Abhishek Anand, Andrew Appel, Greg Morrisett, Zoe Paraskevopoulou, Randy

Pollack, Olivier Savary Belanger, Matthieu Sozeau, and Matthew Weaver. 2017.
CertiCoq: A Verified Compiler for Coq. In _CoqPL Workshop_ .

[3] Mark Chen et al. 2021. Evaluating Large Language Models Trained on Code.

arXiv:2107.03374.

[4] Leonardo de Moura and Nikolaj Bjørner. 2008. Z3: An Efficient SMT Solver.

In _Proceedings of the International Conference on Tools and Algorithms for the_
_Construction and Analysis of Systems (TACAS)_ . Springer, 337–340.

[5] Deloitte. 2024. _EngineeringBeat:_ _Navigating_ _Mainframe_ _Modernization_
_Complexity—Overcoming Digital Transformation Challenges in Banking_ . Technical Report. Deloitte United States. [https://www.deloitte.com/us/en/services/](https://www.deloitte.com/us/en/services/consulting/articles/mainframe-modernization-in-banking.html)
[consulting/articles/mainframe-modernization-in-banking.html.](https://www.deloitte.com/us/en/services/consulting/articles/mainframe-modernization-in-banking.html)

[6] Shuzheng Gao, Xin-Cheng Wen, Cuiyun Gao, Wenxuan Wang, Hongyu Zhang,

and Michael R. Lyu. 2023. What Makes Good In-Context Demonstrations for
Code Intelligence Tasks with LLMs?. In _Proceedings of the International Conference_
_on Automated Software Engineering (ASE)_ . IEEE/ACM. arXiv:2304.07575.

[7] Benny Godlin and Ofer Strichman. 2009. Regression Verification. In _Proceedings_

_of the 46th Design Automation Conference (DAC)_ . ACM, 466–471. [https://doi.org/](https://doi.org/10.1145/1629911.1630034)
[10.1145/1629911.1630034](https://doi.org/10.1145/1629911.1630034)

[8] IBM. 2026. IBM watsonx Code Assistant for Z. Product page. [https://www.ibm.](https://www.ibm.com/products/watsonx-code-assistant-z)

[com/products/watsonx-code-assistant-z, accessed 2026-10-07.](https://www.ibm.com/products/watsonx-code-assistant-z)

[9] Anna Irrera. 2017. Banks scramble to fix old systems as IT ‘cowboys’ ride into

sunset. Reuters.

[10] Naman Jain et al. 2022. Jigsaw: Large Language Models Meet Program Synthesis.

In _Proceedings_ _of_ _the_ _International_ _Conference_ _on_ _Software_ _Engineering_ _(ICSE)_ .
ACM/IEEE, 1219–1231.

IRONPROOF: COBOL-to-Python Transpilation with SMT-Based Equivalence Checking


7


**Listing 4: System prompt for COBOL-to-Python translation,**

**verbatim from the implementation.**


[11] Shuvendu K. Lahiri, Chris Hawblitzel, Ming Kawaguchi, and Henrique Rebêlo.

2012. SymDiff: A Language-Agnostic Semantic Diff Tool for Imperative Programs.
In _Proceedings_ _of_ _the_ _International_ _Conference_ _on_ _Computer_ _Aided_ _Verification_
_(CAV)_ . Springer, 712–717.

[12] Xavier Leroy. 2009. A Formally Verified Compiler Back-end. _Journal of Automated_

_Reasoning_ 43, 4 (2009), 363–446.

[13] Raymond Li et al. 2023. StarCoder: May the Source Be with You! _Transactions_

_on Machine Learning Research_ (2023).

[14] Nuno P. Lopes, Juneyoung Lee, Chung-Kil Hur, Zhengyang Liu, and John Regehr.

2021. Alive2: Bounded Translation Validation for LLVM. In _Proceedings of the_
_ACM SIGPLAN Conference on Programming Language Design and Implementation_
_(PLDI)_ . ACM, 65–79.

[15] National Institute of Standards and Technology. 1986. _COBOL Compiler Validation_

_System (CCVS85)_ . Technical Report. NIST. User guide; test suite version 4.2,
1993.

[16] Rangeet Pan, Ali Reza Ibrahimzada, Rahul Krishna, Divya Sankar, Lam
bert Pouguem Wassi, Michele Merler, Boris Sobolev, Raju Pavuluri, Saurabh
Sinha, and Reyhaneh Jabbarvand. 2024. Lost in Translation: A Study of Bugs
Introduced by Large Language Models while Translating Code. In _Proceedings_
_of the IEEE/ACM 46th International Conference on Software Engineering (ICSE)_ .
ACM/IEEE, 1–13. [https://doi.org/10.1145/3597503.3639226](https://doi.org/10.1145/3597503.3639226)

[17] Amir Pnueli, Michael Siegel, and Eli Singerman. 1998. Translation validation.

In _Tools and Algorithms for the Construction and Analysis of Systems (TACAS)_
_(LNCS, Vol. 1384)_ . Springer, 151–166.

[18] Baptiste Rozière, Marie-Anne Lachaux, Lowik Chanussot, and Guillaume Lample.

2020. Unsupervised Translation of Programming Languages. In _Advances_ _in_
_Neural Information Processing Systems (NeurIPS)_ . 20601–20611.

[19] Harry M. Sneed. 2010. Migrating from COBOL to Java. In _IEEE International_

_Conference on Software Maintenance (ICSM)_ . IEEE, 1–7. [https://doi.org/10.1109/](https://doi.org/10.1109/ICSM.2010.5609583)
[ICSM.2010.5609583](https://doi.org/10.1109/ICSM.2010.5609583)

[20] Hiroshi Unno, Tachio Terauchi, and Eric Koskinen. 2021. Constraint-based

Relational Verification. In _Proceedings of the International Conference on Computer_
_Aided Verification (CAV)_ . Springer, 742–766.


**A** **LLM Prompts Used in the Feedback Loop**


For reproducibility, this appendix presents the translation
prompt and the correction prompt of Ironproof (§3.4). The
only LLM results in this paper, the baseline of §5.8, were produced
with claude-opus-4-7, recorded in the raw result files under
benchmark/results/. We name it rather than describing it generically: a translation failure rate is a property of a specific model at
a specific date, and is not interpretable without both.


**A.1** **System Prompt for Initial Translation**


The initial translation prompt instructs the LLM to translate COBOL
to Python while preserving exact semantics. It is reproduced below (verbatim except that the arrow is typeset as ->), and is the
prompt of the baseline of §5.8. The tool and the baseline build it
from the same template (ironproof_core.py, translate_with_
claude and benchmark/run_baseline.py, translate_llm; the
two are character-identical):



![](../images/source-p13-1.png)

2

5

9

14

19

26


**Listing** **5:** **Correction** **prompt** **template,**

**from translate_with_feedback_loop in ironproof_core.py;**

**bracketed parts are filled at run time.**


**A.2** **Correction Prompt with Z3**

**Counterexample**


When Z3 returns SAT, Ironproof extracts the counterexample and
builds the following correction prompt:



![](../images/source-p13-2.png)

