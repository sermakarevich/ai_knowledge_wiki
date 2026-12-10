# **IRONPROOF: COBOL-to-Python Transpilation with SMT-Based** **Equivalence Checking**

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
