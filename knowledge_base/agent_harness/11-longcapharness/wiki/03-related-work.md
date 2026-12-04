[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Related Work — Design Improves Model-Based Systems by Searching
**In one sentence:** Prior work improves model-based systems by searching over and refining external execution logic — ADAS over code-defined agents, AFlow over workflows via MCTS, and AutoHarness over game-environment harnesses — while LongCapHarness adds explicit capability contracts to guide that construction for long-context reasoning.
## Key points
- The chunk's framing claim is that design ("sign" in garbled OCR) improves model-based systems by searching and refining external execution logic.
- ADAS (Hu et al., 2024) searches over code-defined agents using past designs and evaluations.
- AFlow (Zhang et al., 2024) optimizes workflows through Monte Carlo Tree Search and execution feedback.
- AutoHarness (Lou et al., 2026) synthesizes harnesses and policies from game-environment feedback.
- LongCapHarness differs by adding explicit capability contracts to guide the construction and refinement of representations, operators, and model calls for long-context reasoning.
- LongCapHarness requires neither data synthesis nor LLM post-training; it uses recursive self-improvement (RSI) on a development set to build a reusable capability-harness library for test-time use.
- The harnessing agent in this work is GPT-5.6-Sol (OpenAI), which studies the task, identifies the required capability, and decomposes it into capability primitives.
---
## Agent and harness search methods
**Covers:** related-work fragment (ADAS / AFlow / AutoHarness sentences)

Verbatim claims from the chunk (OCR line breaks preserved in meaning):

- "and refining external execution logic. ADAS (Hu et al., 2024) searches over code-defined agents using past designs and evaluations."
- "AFlow (Zhang et al., 2024) optimizes workflows through Monte Carlo Tree Search and execution feedback, and"
- "AutoHarness (Lou et al., 2026) synthesizes harnesses and policies from game-environment feedback."
- "LongCapHarness adds explicit capability contracts to guide the construction and refinement of representations, operators, and model calls for long-context reasoning."

## LongCapHarness pipeline context (Fig. 2 and Sec. 3 intro, as present in chunk)
**Covers:** Figure 2 caption and Section 3 intro sentences included in the chunk body

- Figure 2 caption (verbatim): "Figure 2: LongCapHarness uses recursive self-improvement (RSI) on the development set to construct and refine reusable capability harnesses. The resulting library is used at test time to assist an LLM execution on long-context tasks. LongCapHarness requires neither data synthesis nor LLM post-training."
- Pipeline facts stated in the chunk:
  - LongCapHarness starts with a development set of task inputs and corresponding reference answers.
  - The harnessing agent (GPT-5.6-Sol) studies the task, identifies the required capability, and further decomposes it into capability primitives (Sec. 3.1).
  - The agent recursively revises primitive implementation, capability state and control logic in recursive self-improvement (RSI) (Sec. 3.2).
  - After harnessing, all capability harnesses are frozen and saved to the capability harness library, each with a brief text description (capability summary, input/output information), then selectively loaded at test time (Sec. 3.3).

## Capability-formalism fragment (Sec. 3.1, garbled OCR)
**Covers:** Section 3.1 sentences and Eqns. (1)–(3) as garbled in the chunk; no cleaned-up math invented

- "A capability C in LongCapHarness is defined as an essential abstract transformation from the an input I to an output O" with garbled equation line: `O " CpIq, I‰O (1)`.
- "The capability in Eqn. (1) abstracts the transformation and is independent of a particular Q&A pair. Two Q&A pairs can share the same capability if they require the same transformation."
- Harness definition is garbled as `A Ð HC pQq (2)`, glossed in text as: "where HC implements the harness for capability C. It usually includes the code, prompt templates, and execution rules needed to produce the answer."
- Decomposition is garbled as `C :" tCP1 , ¨ ¨ ¨ , CPm u; Oi Ð CPi pIi q (3)`, glossed in text as: each primitive CPi abstracts a sub-transform with input Ii and output Oi; a primitive's input may include the original question, selected task records, or outputs from earlier primitives.
- Figure 3 fragment present in the chunk: reranking used as the example capability, divided into Relevance Judgement and Answer Ordering primitives with a sequential harnessing pipeline; the auto-harnessing development set with RSI implements the two primitives and returns the Reranking Capability Harness saved in the library.
**Covers:** chunk file chunks/03-sign-improves-model-based-systems-by-searching.md (related-work sentences plus interleaved Fig. 2 / Fig. 3 / Sec. 3–3.1 OCR text); planned coverage was related work on data-synthesis methods, model–program operators, and agent/harness design, but only the ADAS/AFlow/AutoHarness claims above are present in this chunk body.
