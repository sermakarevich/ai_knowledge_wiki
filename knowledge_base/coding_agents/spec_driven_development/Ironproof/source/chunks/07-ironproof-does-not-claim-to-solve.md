# Ironproof does not claim to solve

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
