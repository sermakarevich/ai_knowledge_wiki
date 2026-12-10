[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# A. TCSBench and TCSTraining
**In one sentence:** TCSBench (120 evaluation problems from 60 STOC/FOCS 2026 papers) and TCSTraining (~3,500 training problems from SODA 2024–2026 and FOCS 2025) are built with the Papers-To-Proof-Problems pipeline, which extracts paper theorems into a dependency graph and generates standalone proof-writing and proof-strategy problems each with a reference answer and 7-point rubric.
## Key points
- Motivates research-level theoretical computer science (TCS) problems from recent papers to test reasoning at the frontier of mathematical and scientific knowledge, targeting exploration, discovery, and problem-solving beyond standard textbook or competition problems.
- Uses the Papers-To-Proof-Problems pipeline to convert paper results into standalone proof-based problems, each accompanied by a reference answer and a grading rubric, with refinement and quality checks for clear statements and consistent rubric-based evaluation.
- Extracts mathematical components with Gemini3.8-Flash (definitions, assumptions, theorems, lemmas, constructions, proof techniques), merges duplicates, organizes them into a directed dependency graph, augments with proofs/sketches/citations, then reviews with GPT-6.1-Sol for missing components and incorrect dependencies.
- Supports two task types: proof writing, which asks for a proof of a specified result, and proof strategy, which asks for a concrete research plan for a higher-level research problem.
- Generates problems by sampling a target component (usually a theorem or lemma) plus its surrounding dependencies, rewriting it with GPT-6.1-Sol into a self-contained problem, withholding intermediate constructions that would simplify it, and rejecting trivial corollaries or previously seen known results.
- Pairs every problem with a reference answer (proof or high-level proof strategy) and a 7-point rubric built with GPT-6.1-Sol that assigns partial credit, identifies common incorrect approaches, and allows appropriately justified alternative solutions.
- Filters with a GPT-6.1-Sol refinement that removes excessive guidance while preserving the self-contained task, followed by an LLM audit for clarity, self-containedness, fairness, and alignment that retains only passing problems.
- Constructs TCSBench as 120 problems from 60 STOC 2026 and FOCS 2026 papers (even proof-writing/strategy split, evaluation only) and TCSTraining as ~3,500 problems from SODA (2024, 2025, 2026) and FOCS (2025) papers (~even split), used for `LOrE` midtraining data and RL.
---
## Motivation and overview
**Covers:** Appendix A

TCSBench and TCSTraining are:

> "datasets of research-level theoretical computer science (TCS) problems assembled as part of this work, for evaluation and training respectively."

Motivation stated as:

> "to provide high-quality problems whose difficulty and scope reflect reasoning at the frontier of mathematical and scientific knowledge."

By drawing on recent research papers, the datasets target:

> "exploration, discovery and problem-solving skills beyond standard textbook or competition problems."

Construction uses the _Papers-To-Proof-Problems_ pipeline [4]:

> "for converting results from research papers into standalone proof-based problems, each accompanied by a reference answer and a grading rubric."

The pipeline:

> "applies refinement and quality checks to support clear problem statements and consistent rubric-based evaluation."

Beyond the present datasets, it provides:

> "a reusable means of extracting problems from newly published literature, thereby allowing evaluation sets to be refreshed as models and the research frontier advance."

## A.1. The Papers-To-Proof-Problems Pipeline
**Covers:** Appendix A.1

Given a collection of research papers, the pipeline:

> "converts their results into standalone reasoning problems, each accompanied by a reference answer and a rubric for partial-credit evaluation."

### Paper collection and theorem extraction
**Covers:** Appendix A.1, Paper collection and theorem extraction

- Collects paper metadata and available full-text PDFs from conference websites, then converts PDFs into Markdown for processing.
- Uses Gemini3.8-Flash to extract mathematical components:

> "including definitions, assumptions, theorems, lemmas, constructions, and proof techniques."

- Merges duplicate components within each paper and organizes them into a directed dependency graph:

> "this allows us to keep track of how different components of the paper relate to each other, which, as we discuss later, allows us to provide only the relevant components to the problem-generating LLM."

- Augments the base graph with:

> "associated proofs, proof sketches, and citations from the main text and appendices."

- A subsequent review with GPT-6.1-Sol:

> "checks for missing components, incorrect dependencies and other structural inconsistencies, and then proposes and applies corrections."

### Generating standalone reasoning problems
**Covers:** Appendix A.1, Generating standalone reasoning problems

The pipeline supports two principal task types:

| Task type | What it asks for |
|---|---|
| Proof writing | "a proof of a specified result, similar to those found in traditional proof-based benchmarks" |
| Proof strategy | "a concrete research plan for tackling a more high-level research problem" |

Generation mechanism:

- Samples a key mathematical component (the "target") from the dependency graph (usually a theorem or a lemma).
- Extracts the target's surrounding dependency components (as specified by the graph) and passes all components to a generator LLM (GPT-6.1-Sol).
- The generator is instructed to rewrite the theorem or lemma into a standalone problem, and to include the definitions, assumptions, and background necessary to attempt the problem without access to the source paper.
- To increase difficulty:

> "we prompt the generator to withhold intermediate constructions or results whose disclosure could substantially simplify the problem."

- The generator is also prompted to reject unsuitable targets:

> "such as trivial corollaries or known results that models will likely have seen before."

### Reference answers and grading rubrics
**Covers:** Appendix A.1, Reference answers and grading rubrics

- Each generated problem is paired with a reference answer and a rubric totaling seven points.
- Reference answers are constructed using the extracted mathematical content and proof structure, and take the form of a proof or a high-level proof strategy, depending on the task.
- The rubric is constructed using GPT-6.1-Sol based on this reference answer, and:

> "assigns partial credit to substantive components of a solution, identifies common incorrect approaches, and allows appropriately justified alternative solutions."

### Refinement and automated quality filtering
**Covers:** Appendix A.1, Refinement and automated quality filtering

- Refines generated problems to remove excessive guidance:

> "such as explicit proof outlines, revealed intermediate steps, or supplied results that provide overly generous help in establishing the target."

- This stage is instructed to preserve the mathematical task and the information required to make it self-contained.
- Uses GPT-6.1-Sol as the refiner model.
- After refinement, conducts an LLM audit to assess each problem for clarity, self-containedness, fairness, and alignment with its reference answer.
- Problems are rejected when they contain:

> "missing assumptions, ambiguous targets, dependence on unstated source-specific knowledge, or insufficient information for a meaningful attempt."

- Lemma-identification problems are additionally assessed for whether their answer space is sufficiently constrained to support consistent grading.
- Only problems that receive a passing audit verdict are retained.

## A.2. TCSBench and TCSTraining
**Covers:** Appendix A.2

Applies the pipeline to TCS papers published at STOC [5], SODA [6], and FOCS [7]:

> "We have released both datasets alongside this work."

| Dataset | Source papers | Size | Split | Use |
|---|---|---|---|---|
| **TCSBench** | 60 STOC 2026 and FOCS 2026 papers | 120 problems | "an even split between proof-writing and proof-strategy problems" | "exclusively for evaluation" |
| **TCSTraining** | SODA (2024, 2025, 2026) and FOCS (2025) papers | "approximately 3,500 problems" | "split approximately evenly between proof writing and proof strategy" | "to generate **`LOrE`** midtraining data, as well as for RL" |

No figure is embedded: the chunk references no `../images/*.png` figures, so there is no figure filename to rewrite to `images/`.
