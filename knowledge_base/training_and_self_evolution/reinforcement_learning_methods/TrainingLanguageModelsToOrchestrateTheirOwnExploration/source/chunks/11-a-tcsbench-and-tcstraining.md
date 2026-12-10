# **A. TCSBench and TCSTraining**

### **A. TCSBench and TCSTraining**


TCSBench and TCSTraining are datasets of research-level theoretical computer science (TCS) problems
assembled as part of this work, for evaluation and training respectively. Our motivation is to provide
high-quality problems whose difficulty and scope reflect reasoning at the frontier of mathematical and
scientific knowledge. By drawing on results from recent research papers, these datasets target exploration,
discovery and problem-solving skills beyond standard textbook or competition problems.


To construct TCSBench and TCSTraining, we use the _Papers-To-Proof-Problems_ pipeline [4], which we
developed for converting results from research papers into standalone proof-based problems, each
accompanied by a reference answer and a grading rubric. The pipeline applies refinement and quality
checks to support clear problem statements and consistent rubric-based evaluation. Beyond the present
datasets, it provides a reusable means of extracting problems from newly published literature, thereby
allowing evaluation sets to be refreshed as models and the research frontier advance. We first describe
the pipeline (Appendix A.1), and then describe how we apply it to TCS papers to construct our two
datasets (Appendix A.2).


**A.1.** **The Papers-To-Proof-Problems Pipeline**


Given a collection of research papers, the pipeline converts their results into standalone reasoning
problems, each accompanied by a reference answer and a rubric for partial-credit evaluation.


**Paper collection and theorem extraction.** The pipeline collects paper metadata and available full-text
PDFs from conference websites, and then converts the PDFs into Markdown for processing. We use Gemini3.8-Flash to extract the mathematical components of each paper, including definitions, assumptions,
theorems, lemmas, constructions, and proof techniques. We merge duplicate components within each
paper and organize them into a directed dependency graph: this allows us to keep track of how different
components of the paper relate to each other, which, as we discuss later, allows us to provide only
the relevant components to the problem-generating LLM. Having constructed the base graph, we then
augment it with associated proofs, proof sketches, and citations from the main text and appendices. A
subsequent review, conducted using GPT-6.1-Sol, checks for missing components, incorrect dependencies
and other structural inconsistencies, and then proposes and applies corrections.


**Generating standalone reasoning problems.** We use the extracted graph to generate problems targeting
substantive results from each paper. The pipeline supports two principal task types: _proof writing_, which
asks for a proof of a specified result, similar to those found in traditional proof-based benchmarks; and
_proof strategy_, which asks for a concrete research plan for tackling a more high-level research problem.


To generate problems, we sample a key mathematical component (the “target”) from the dependency
graph (usually a theorem or a lemma). We also extract the target’s surrounding dependency components
(as specified by the graph), and pass all components to a generator LLM (GPT-6.1-Sol). The generator is

instructed to rewrite the theorem or lemma into a standalone problem, and to include the definitions,
assumptions, and background necessary to attempt the problem without access to the source paper. To


4 `[https://github.com/IanYHWu/papers-to-proof-problems](https://github.com/IanYHWu/papers-to-proof-problems)` .


29

Training Language Models to Orchestrate Their Own Exploration


increase problem difficulty, we prompt the generator to withhold intermediate constructions or results
whose disclosure could substantially simplify the problem. We also prompt the generator to reject
unsuitable targets, such as trivial corollaries or known results that models will likely have seen before.


**Reference answers and grading rubrics.** Each generated problem is paired with a reference answer
and a rubric totaling seven points. Reference answers are constructed using the extracted mathematical
content and proof structure, and take the form of a proof or a high-level proof strategy, depending on
the task. The rubric is constructed using GPT-6.1-Sol based on this reference answer, and assigns partial
credit to substantive components of a solution, identifies common incorrect approaches, and allows
appropriately justified alternative solutions.


**Refinement** **and** **automated** **quality** **filtering.** We refine generated problems to remove excessive
guidance, such as explicit proof outlines, revealed intermediate steps, or supplied results that provide
overly generous help in establishing the target. This stage is instructed to preserve the mathematical
task and the information required to make it self-contained. We use GPT-6.1-Sol as the refiner model.
After refinement, we conduct an LLM audit to assess each problem for clarity, self-containedness, fairness,
and alignment with its reference answer. Problems are rejected when they contain missing assumptions,
ambiguous targets, dependence on unstated source-specific knowledge, or insufficient information for a
meaningful attempt. Lemma-identification problems are additionally assessed for whether their answer
space is sufficiently constrained to support consistent grading. Only problems that receive a passing audit
verdict are retained.


**A.2.** **TCSBench and TCSTraining**


We apply the pipeline to TCS papers published at STOC [5], SODA [6], and FOCS [7] to construct two datasets.
We have released both datasets alongside this work.


Our final evaluation benchmark contains 120 problems drawn from 60 STOC 2026 and FOCS 2026
papers, with an even split between proof-writing and proof-strategy problems. We refer to this dataset as
**TCSBench** throughout this work, and use it exclusively for evaluation.


In addition to TCSBench, we generate a much larger training dataset from SODA (2024, 2025, 2026) and
FOCS (2025) papers. This dataset contains approximately 3,500 problems, split approximately evenly
between proof writing and proof strategy. We use it to generate **`LOrE`** midtraining data, as well as for RL.
We refer to this dataset as **TCSTraining** .
