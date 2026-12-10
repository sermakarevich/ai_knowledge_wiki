> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Runtime Performance and PIC-Bounded Overflow Detection
**In one sentence:** Stage means sum to a total mean of 3,277.12 while medians/p95 do not because they are not additive, encoding dominates cost, and a COBOL-only overflow detector flags 167 of 754 programs (22.1%) as an upper bound on PIC-range risk.
## Key points
- Stage means are additive (total mean 3,277.12) but a total median and p95 are not reported because medians and quantiles are not additive across stages.
- Z3 encoding dominates cost (mean 2,797.39, median 1.55, p95 14.70) versus Z3 equivalence check (mean 477.01, median 0.61, p95 2.30); parsing (1.61 / 0.20 / 1.09) and emission (1.10 / 0.29 / 1.02) are negligible.
- Encoding's mean (2.8 s) is about 1,800 times its median, with the slowest encoding at 296 seconds and slowest equivalence check at 36 seconds; constructing the terms handed to the solver, not the solver, is the bottleneck.
- The measurement run classifying all 2,345 programs plus re-running parse and emission on each took 33 minutes on one core, almost all on those few programs.
- Of 782 programs entering the checking path, 754 complete overflow analysis (27 fail in COBOL encoding, 1 fails in the overflow query); 167 of 754 (22.1%) have at least one output Z3 can drive outside its PIC-declared range, for 4,845 flagged variables total.
- Overflow flags are concentrated (99 programs flag one variable, 31 flag two, 37 flag three or more, maximum 500 from one very large GnuCOBOL test program) and are stated as "an upper bound on real risk, not a defect count" because inputs are unconstrained symbolic inputs.
- On OVERFLOW-TEST (13 variables) the detector reports three PIC violations with concrete witnesses: WS-OVERFLOW-SUM (PIC 9(2), 105 vs [0,99], COBOL truncates to 05 vs Python 105), WS-TOTAL-PCT (PIC 9(2)V99, three percentages summing to 100.00 exceed capacity), and WS-NEW-BAL (PIC 9(3)V99, deposit pushes balance to 1005.50 exceeding 999.99).
---
## Runtime cost breakdown
**Covers:** §5.6 tail — stage timing table through 33-minute measurement run

> "(means are additive); a total median and p95 are not reported"
> "because medians and quantiles are not additive across stages."

| Stage | Mean | Median | p95 |
|---|---:|---:|---:|
| COBOL parsing | 1.61 | 0.20 | 1.09 |
| Python emission | 1.10 | 0.29 | 1.02 |
| Z3 encoding (COBOL + Python) | 2,797.39 | 1.55 | 14.70 |
| Z3 equivalence check | 477.01 | 0.61 | 2.30 |
| **Total (mean is additive)** | **3,277.12** | - | - |

- Slowest program takes 296 seconds to encode; slowest equivalence check takes 36 seconds.
- Encoding's mean (2.8 s) is about 1,800 times its median.
- "Parsing and emission are negligible at both ends of the distribution, and the solver is not the bottleneck; constructing the terms handed to it is."
- "The measurement run, which classifies all 2,345 programs and also re-runs parse and emission on each of them, took 33 minutes on one core, almost all of it on those few programs."

## RQ4 – PIC-Bounded Overflow Detection
**Covers:** §5.7 — detection definition, benchmark-scale run, upper-bound caveat, worked example

Ironproof's overflow detection mode "checks whether any output variable can exceed its PIC-declared range under valid inputs" and "goes beyond equivalence checking: even if COBOL and Python produce identical results, an overflow in the COBOL program indicates a latent bug that the migration should surface rather than silently reproduce."

_At benchmark scale:_

- Ran over every program entering the checking path; of 782, 754 complete the overflow analysis; for 27 the COBOL encoding raises before the query, and for 1 the overflow query itself fails.
- "The detector uses only the COBOL side, so the 47 programs our generator refuses are analyzed."
- "167 of the 754 (22.1%) contain at least one output variable that Z3 can drive outside its PIC-declared range", for 4,845 flagged variables in total.
- Distribution is concentrated: 99 programs flag a single variable, 31 flag two, and 37 flag three or more; maximum 500 variables from one very large GnuCOBOL test program.
- Figures are re-derivable with `papers/overflow_breakdown.py`.

> "This is an upper bound on real risk, not a defect count."

The analysis "quantifies over _unconstrained_ symbolic inputs, so any accumulator narrow enough will admit some valuation that overflows it — a PIC 9(2) record counter is flagged even if the file it counts never holds a hundred records." Establishing which flags correspond to reachable states "requires input constraints the source does not carry, which we do not infer." The useful reading is "a ranking of where narrow fields meet unbounded arithmetic, not a verdict on each site." What the measurement establishes "is that the condition is common rather than exotic."

_Worked example:_ on overflow stress test program OVERFLOW-TEST (13 variables), the detector identifies three PIC range violations, each with a concrete witness:

- WS-OVERFLOW-SUM (PIC 9(2), range [0, 99]): computed value 105 exceeds capacity; in COBOL the high-order digit is truncated, producing 05; in Python the value is 105.
- WS-TOTAL-PCT (PIC 9(2)V99, range [0, 99.99]): three percentages summing to 100.00 exceed the field capacity.
- WS-NEW-BAL (PIC 9(3)V99, range [0, 999.99]): deposit pushes balance to 1005.50, exceeding 3-digit capacity.

For programs with symbolic inputs, "the Z3 solver searches for input valuations that produce out-of-range outputs, providing concrete counterexamples when overflow is possible." The check "targets computations where COBOL's truncation on store diverges from Python's arbitrary-precision arithmetic, which the unbounded equivalence query does not model."

## RQ5 – Baseline Comparison: Rule-Based vs LLM-Only
**Covers:** §5.8 — 586-program April-2026 baseline, provenance split, error distribution and taxonomy

To quantify the value of the rule-based transpilation and Z3 verification layer, the comparison is against direct LLM translation without verification: for each of the 586 programs in the proved fragment as identified when the experiment was run in April 2026, the same LLM used in the feedback loop (§3.4) translates COBOL to Python, then the LLM translation is verified against the COBOL IR using Z3. This set "is not the current proved fragment (606 programs, §5.3), and the baseline has not been re-run on the current code."

> "Table 6: Baseline comparison on the 586 programs that were proved at the time the baseline was run. Ironproof's column is 586/586 by construction: this set was _defined_ as the programs it proved, so the figure characterizes the LLM, not Ironproof. Ironproof's own failure rate is reported in Table 3."

| Approach | N | Proved | Errors | Unverif. |
|---|---:|---|:---:|---|
| Ironproof (rule + Z3) | 586 | 586 (100%) | 0 | 0 |
| LLM-only (no verif.) | 586 | 520 (88.7%) | 38 (6.5%) | 28 (4.8%) |

- LLM-only produces 38 confirmed semantic errors (Z3 returns SAT with concrete counterexample) and 28 translations outside verification scope (LLM emitted Python constructs the Z3 encoder cannot model, or equivalence query timed out as UNKNOWN).
- The 38 SAT-confirmed errors and 28 unverifiable translations together (66 programs total, 11.3%) are reported as the gap formal verification detects; only the 38 SAT cases are categorized in the error taxonomy because UNKNOWN outcomes do not yield a diagnostic counterexample.

_Where the baseline gap actually is:_ the 586-program set is the fragment Ironproof proved, so its 100% column "is true by construction and characterizes the LLM, not Ironproof — whose own rate on independent code is 52.6% today (§5.3)." Failures concentrate by provenance: of 94 independently authored programs in the baseline subset (GnuCOBOL, NIST, dscobol) it proves only 40 (42.6%), commits 30 Z3-confirmed semantic errors, and leaves 24 unverifiable, whereas on 490 generated/written programs it proves 480 (98.0%). The unverifiable class "is a limitation of the shared encoder, not a difference between the generators", so the encoder-neutral comparison looks only at Z3-decided outcomes: the LLM was refuted on 30 of 94 (32%) in April. For the rule-based generator there is no April measurement on the same population; on 2026-08-26 it was refuted on 6 programs (Table 4), and on current code on none of its 291 independent checking-path programs (153 proved, 66 partially verified, 72 pipeline failures). The encoder changed between dates, so neither figure is set against the LLM's 32%. Split re-derivable with `papers/baseline_split.py`.

_Error distribution by source:_ LLM failure rate ranges from 0% on synthetic inputs to 80% on enterprise code. On 440 generated programs (pure arithmetic and conditionals) LLM achieves 100% correctness. On independently authored code: "27 of 53 GnuCOBOL compiler tests fail (51% failure rate), 7 of 16 NIST CCVS85 programs fail (44%), and 20 of 25 dscobol enterprise programs fail (80%)." Aggregated across GnuCOBOL, NIST, and dscobol — 94 programs — the LLM fails on "54 programs (57%)" (30 confirmed errors plus 24 unverifiable, not 54 confirmed errors). The remaining 12 failures occur on 50 hand-written and 2 community programs (23% combined). Community programs are counted with the hand-written set for this comparison rather than in the 94.

_Error taxonomy_ on the 38 failed LLM translations:

- Initialization and counting errors (21 programs): incorrect initial values or off-by-one counter updates, diverging on first or last loop iteration; characteristic of file I/O record counting and paragraph-level control flow.
- Conditional logic errors (10 programs): misinterpreted compound conditions (AND/OR), nested EVALUATE branches, or NOT conditions, producing incorrect branch selection for specific input ranges.
- Arithmetic and type errors (7 programs): decimal precision loss, incorrect operator precedence in chained arithmetic, missing GIVING clause handling.

The chunk states: "On the independently authored COBOL in our baseline, LLM-only translation failed on 57% of programs. The rule-based code generator is not defect-free either: in the 2026-08-26 snapshot Z3 refuted 6 of its translations (§5.4). What the verification layer provides is not a generator that cannot err, but a machine-checkable filter that separates the translations we can stand behind from those we cannot. For programs outside the Z3-encodable fragment, Ironproof makes no equivalence claim."

## Discussion — Threats to Validity excerpt present in chunk
**Covers:** §6–§6.1 internal-validity paragraphs included in chunk

- Full benchmark spans 2,345 programs (median: 18 non-empty lines, mean: 68, range: 4–7,693). Proved fragment (606 programs) has median 17 lines, mean 130, max 7,693 lines.
- Input domain: 37 proofs cover a single execution of a program that reads input the encoder does not model, and only 14 quantify over an input that a proved output depends on (§5.3). The provable fragment is concentrated in pure-computation programs; larger programs use I/O, loops, and string operations outside Z3 scope.
- Z3 encoding uses Real arithmetic (infinite-precision rationals) to model both COBOL fixed-point and Python Decimal values. This is "an _over-approximation_, not a sound encoding of COBOL semantics": Z3 Real does not model finite range constraints of COBOL PIC clauses (e.g. PIC 9(2) only 0–99; incrementing 99 causes overflow/truncation depending on compiler), nor ROUNDED clause or truncation behavior. Consequently the encoding "may _miss_ divergences caused by overflow, truncation, or rounding."
- Stated limitation: "a more precise encoding using Z3 BitVec or bounded integer constraints with explicit range checks would be required to model these behaviors faithfully."
