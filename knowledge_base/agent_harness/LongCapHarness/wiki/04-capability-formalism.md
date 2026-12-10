> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Capability Formalism: Primitives, Control Logic, and the Capability Harness
**In one sentence:** A capability is auto-harnessed by decomposing it into executable capability primitives (via Eqn. 3) governed by control logic (Eqn. 2/4), illustrated with a Reranking capability split into Relevance Judgement + Ordering primitives, then recursively improved with RSI and saved to a capability library.
## Key points
- The chunk states the capability harnessing in Eqn. (2) "then becomes capability primitive harnessing and the control logic F harnessing," formalized in a garbled Eqn. (4) rendered as "A Ð F ptHCPi pIi qum i"1 q (4)".
- The Reranking Capability is used to illustrate the design (Fig. 3): it is decomposed into a Relevance Judgement primitive and an Ordering primitive with sequential control logic.
- The resulting Reranking Capability Harness is "saved into capability library for potential use on the held-out test set."
- The harnessing agent takes each Q&A pair in the development set, studies the task description, and decides to propose a new capability (Eqn. 1) or leverage an existing capability, then decomposes it into primitives (Eqn. 3) plus governing control logic.
- Each primitive is implemented as an executable operation (code or LLM call); executing the primitives under the control logic produces a harness-generated answer that is compared with the reference answer to drive revision.
- The RSI loop "iteratively revises the primitive implementations, their control logic, and the capability state to improve the capability harness."
- Primitive implementation rule: code where "execution rules are explicit and without ambiguity, such as assignment, occurrences counting and sorting operations"; LLM implementation where "input and output can be represented by text," requiring only text to supply, a prompt template, and the response format.
- Capability state is the reusable, input-agnostic protocol (how a new question is converted for primitives, what intermediate output is retained), while "per-input runtime state such as the actual question and intermediate results for one input is created fresh during each run and thus does not count as capability state."
---
## Capability-harness formalism (Eqns. 2 and 4)
**Covers:** capability definition, decomposition into primitives, and capability-harness formalism (Eqs. 1–4, rerank example).

The extraction is partially garbled (figure text interleaved), but the readable claims are:

- "part of the final answer. The capability harnessing in Eqn. (2) then becomes capability primitive harnessing and the control logic F harnessing,"
- Followed by Eqn. (4), extracted as: "A Ð F ptHCPi pIi qum i"1 q (4)" with surrounding labels "Question Capability State," "Reference Answer," "Harnessed Answer," "Control Logic Yes/No."

## Reranking example (Figs. 3–4)
**Covers:** capability definition, decomposition into primitives, and capability-harness formalism (Eqs. 1–4, rerank example).

- "We use the Reranking Capability, which has been extracted by LongCapHarness, to illustrate our capability design in Fig. 3."
- "Based on the development set, the auto-harnessing process identifies the output: Reranking scores and decomposes it into Relevance Judgement primitive and Ordering [primitive] with sequential control logic."
- Figure labels extracted: "Relevance Judgement prompt impl.: LLM," "Reranking scores input: scores / impl.: code/LLM / output: top-1," "Ordering."
- "The auto-harnessing implements the two capability primitives and recursively improves their harness through recursive self-improvement."
- "The resulting Reranking Capability Harness is saved into capability library for potential use on the held-out test set."
- Fig. 4 caption (readable): "given the input question, the harnessing agent recursively revise[s] and update[s] the primitive implementation, control logic and capability state until the answer by executing the capability harness is close enough to the reference answer."

## Harnessing process: propose, decompose, implement, compare
**Covers:** capability definition, decomposition into primitives, and capability-harness formalism (Eqs. 1–4, rerank example).

- "The harnessing agent takes each Q&A pair in the development set as input."
- "By studying the task description from the input question, the harness agent identifies the task's input and output and decides to propose a new capability (see Eqn. (1)) or leverage an existing capability to address the question."
- "Once the required capability is decided, the harnessing agent tries to decompose it into capability primitives (see Eqn. (3)) and identify corresponding the control logic governing those primitives."
- "The harnessing agent then implements each capability primitive so that each primitive becomes an executable operation."
- "Executing those capability primitives with the governing control logic provides us with capability harness execution generated answer."
- "We compare it with the reference answer to continue to revise and improve the capability harness."

## RSI loop and the three revised components
**Covers:** capability definition, decomposition into primitives, and capability-harness formalism (Eqs. 1–4, rerank example).

- "In LongCapHarness, we adopt recursive self-improvement (RSI (Xia et al., 2026; Chen et al., 2026; Lee et al., 2026; Lin et al., 2026; Lou et al., 2026; Nie et al., 2026)) to continually improve the capability harness."
- "The RSI loop iteratively revises the primitive implementations, their control logic, and the capability state to improve the capability harness."
- "In Primitive Implementation, the harnessing agent implements a capability primitive via either code or an LLM call, depending on the exact primitive as well as its input and output requirement."
- "Code implementation is usually adopted where the primitive execution rules are explicit and without ambiguity, such as assignment, occurrences counting and sorting operations; LLM implementation is suitable when the capability primitive's input and output can be represented by text."
- "The harnessing agent then just requires to specify the text to supply, a prompt template and the response format."
- "In Control Logic, the harnessing agent writes the corresponding control logic to combine the capability primitive implementations into a capability harness."
- "The control logic orchestrates the capability primitive operations execution, manage[s] the input/output in-between and further decides the execution stop condition."
- "The capability primitive operations execution governed by control logic generates the capability harness guided answer for the given input question."
- "Comparing it with the reference answer provides important signal to improve the capability harness."
- "In Capability State, the reusable protocol within a capability is treated as the capability state."
- "It defines how each new input question is converted into a format that is directly usable by capability primitives, what intermediate primitive output needs to be retained to derive the final answer."
- "It is worth noting that capability state is agnostic to the actual input from the development set."
- "The per-input runtime state such as the actual question and intermediate results for one input is created fresh during each run and thus does not count as capability state."
- Summary sentence (verbatim): "In summary, primitive implementations compute results, while control logic schedules and combines those results. The capability state provides the shared workspace that allows these components to exchange outputs without losing the source identity."
- "As shown in Fig. 4, during the capability harnessing with RSI, the harnessing agent recursively revises and updates primitive implementation, control logic and capability state until the difference" — chunk ends mid-sentence here.
