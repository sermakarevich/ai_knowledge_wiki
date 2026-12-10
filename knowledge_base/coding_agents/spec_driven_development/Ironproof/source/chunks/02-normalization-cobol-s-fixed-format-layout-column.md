# _Normalization._ COBOL’s fixed-format layout (columns 1–6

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
