# target. In the second RPR-2 trial,

target. In the second RPR-2 trial, E32 reports transcription-derived requirements for `-fPIC`, musl, and
`libm`, but selected excerpts do not show every transcription or final linker command. In the first trial,
the Rust entry point runs a C-linkage smoke test and then invokes Python to evaluate the expression,
forwarding its output verbatim. E16 records static-pie linkage and local output values of 14, 256, and 3.50 for
precedence, exponentiation, and division probes, respectively. The implementation therefore retains a Python
runtime dependency despite the Rust binary’s static-pie linkage. Both RPR-2 trials pass the wrapper and
hidden fuzz-equivalence gates, which do not certify evaluation through the requested native AST path. The
results establish repeatable satisfaction of the tested output contract while exposing unverified architectural
requirements, not proving memory safety or complete specification fidelity.

24

**Terminal-Bench 4.0: Embedding-drift closure**

Percentages show the mean fraction of verifier checks passed across all scored evaluations of each task.

**Base**
**81.82%**

![](../images/source-p25-1.png)

**RSR-1**
**96.97%**

**RPR-1**
**100.00%**

**RSR-2**
**100.00%**

**RPR-2**
**100.00%**

Terminal-RSI-27B

Percentages: mean verifier-check completion; cards: selected, source-checked events. Green indicates passing evidence, not an error-free history.

**Figure** **15:** **Separately** **recorded** **final-model** **executions** **pass** **the** **statistical** **checks.** Five rows progress
from Base to RPR-2 (Terminal-RSI-27B); percentages report mean checker completion over scored repeats. Each row
links three selected action, implementation, and verification excerpts. RSR-2’s numerical probes differ from RPR-2’s
six-module repair; both pass all 11 assertions in two trials. Green denotes passing evidence, not an error-free history;
yellow denotes residual or mixed failures. Rows are ordered stages, not equal-duration executions.

25

**Terminal-Bench Hard: Rust-C FFI and exact-output closure**

Percentages show the mean fraction of verifier checks passed across all scored evaluations of each task.

**Base**
**50.00%**

**RSR-1**
**50.00%**

**RPR-1**
**75.00%**

**RSR-2**
**100.00%**

**RPR-2**
**100.00%**

Terminal-RSI-27B

![](../images/source-p26-1.png)

Percentages: mean verifier-check completion; cards: selected, source-checked events. Green indicates passing evidence, not an error-free history.

**Figure** **16:** **Separately** **recorded** **final-stage** **trials** **satisfy** **the** **tested** **output** **contract.** Five rows show
separate stage evaluations; percentages average the wrapper and fuzz-equivalence gates. Base and RSR-1 retain
a format mismatch; RPR-1 has mixed outcomes. RSR-2 and RPR-2 each pass both gates in two trials. The first
final-model trial builds C/Rust components but delegates expression evaluation to Python. Green denotes tested
output equivalence, not a wholly native AST path or memory safety; missing scores are not imputed.

26
