[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Scope, Non-Claims, and Reproducibility Appendix
**In one sentence:** Ironproof does not claim to solve full COBOL modernization — its proofs cover only pure computational sections with a narrow COBOL-85 parser — but within that scope it shows SMT-based checking can yield machine-checkable cross-language proofs or concrete counterexamples.
## Key points
- Ironproof explicitly does not claim to solve the full COBOL modernization problem, only a scoped transpilation-validation fragment.
- Its formal verification is limited to pure computational sections, excluding broader system-level modernization concerns.
- Its parser covers a narrow subset of COBOL-85, so many real-world language features fall outside the proved fragment.
- Comparison against commercial modernization tools remains necessary and is stated as unfinished work.
- Within its scope, SMT-based equivalence checking provides either machine-checkable proofs of translation validity or concrete counterexamples where a translation diverges.
- For reproducibility, the appendix publishes the translation prompt and the correction prompt from §3.4, with the baseline of §5.8 built from the same character-identical template (`ironproof_core.py, translate_with_claude` and `benchmark/run_baseline.py, translate_llm`).
- The only LLM results in the paper (baseline of §5.8) used `claude-opus-4-7` with raw results under `benchmark/results/`, named explicitly because failure rate is a property of a specific model at a specific date.
---
## Stated scope and conclusion
**Covers:** conclusion paragraph (non-claims and positive claim)

> "Ironproof does not claim to solve the full COBOL modernization problem. Its formal verification is limited to pure computational sections, its parser covers a narrow subset of COBOL-85, and comparison against commercial modernization tools remains necessary."

Within that limited scope, the paper's positive claim is:

> "Within its scope, it shows that SMT-based equivalence checking can provide machine-checkable proofs for cross-language translation validation, or concrete counterexamples where a translation diverges."

## Acknowledgments
**Covers:** Acknowledgments

The author declares a financial interest in the system evaluated.

## References
**Covers:** References [1]–[20]

The chunk lists 20 references, including AWS Mainframe Modernization [1], CertiCoq [2], Z3 [4], Deloitte mainframe-modernization report [5], Regression Verification [7], IBM watsonx Code Assistant for Z [8], SymDiff [11], CompCert back-end [12], Alive2 [15 in text numbering / Lopes et al.], CCVS85 [15], Lost in Translation LLM bug study [16], Translation validation [17], Unsupervised Translation of Programming Languages [18], Migrating from COBOL to Java [19], and Constraint-based Relational Verification [20].

## Appendix A: LLM prompts used in the feedback loop
**Covers:** Appendix A intro (§3.4 prompts, §5.8 baseline provenance)

For reproducibility, the appendix presents the translation prompt and the correction prompt of Ironproof (§3.4). The only LLM results in the paper, the baseline of §5.8, were produced with `claude-opus-4-7`, recorded in the raw result files under `benchmark/results/`.

Verbatim rationale for naming the model:

> "We name it rather than describing it generically: a translation failure rate is a property of a specific model at a specific date, and is not interpretable without both."

## A.1 System prompt for initial translation
**Covers:** Appendix A.1 (Listing 4)

The initial translation prompt instructs the LLM to translate COBOL to Python while preserving exact semantics. It is reproduced verbatim except that the arrow is typeset as `->`, and it is the prompt of the baseline of §5.8.

The tool and the baseline build it from the same template (`ironproof_core.py, translate_with_claude` and `benchmark/run_baseline.py, translate_llm`); the two are character-identical.

**Listing 4: System prompt for COBOL-to-Python translation, verbatim from the implementation.**

![System prompt for initial COBOL-to-Python translation](images/source-p13-1.png)

## A.2 Correction prompt with Z3 counterexample
**Covers:** Appendix A.2 (Listing 5)

When Z3 returns SAT, Ironproof extracts the counterexample and builds the correction prompt below.

**Listing 5: Correction prompt template, from translate_with_feedback_loop in ironproof_core.py; bracketed parts are filled at run time.**

![Correction prompt template built from Z3 counterexample](images/source-p13-2.png)
