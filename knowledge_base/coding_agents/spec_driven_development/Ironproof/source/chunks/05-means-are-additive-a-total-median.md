# **(means are additive); a total median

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
