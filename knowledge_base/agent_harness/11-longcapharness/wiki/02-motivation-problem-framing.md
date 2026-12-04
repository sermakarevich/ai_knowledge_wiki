> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Motivation and Problem Framing
**In one sentence:** Long-context reasoning fails in a monolithic end-to-end call because task structure stays implicit, so LongCapHarness makes it explicit by decomposing the task into capability primitives with defined inputs/outputs and shared state, decoupling total input length from any single call's context budget.
## Key points
- Solving a long-context task requires identifying task structure, localizing relevant evidence, selectively retaining intermediate results, and integrating them into a globally consistent answer.
- In a monolithic end-to-end call, these operations and dependencies remain implicit, making it hard for the model to coordinate them while processing the full input at once.
- Capability decomposition makes the latent task structure explicit by breaking the task into operations with defined inputs and outputs.
- The harness preserves shared state across operations and supplies each model call only with the context it needs, decoupling total input length from the context budget of any individual call.
- A harnessing agent builds reusable capability harnesses from the development set (identify capability → decompose into primitives → revise against the reference answer), freezes the final harness into a library, and at test time an execution LLM selects and runs the appropriate harness.
- Evaluated on HELMET, RULER, and LongBench-v2 using GPT-5.6-Sol for harness development and Llama3-8B for execution before transferring to Qwen2.5-3B; on HELMET and RULER it outperforms model-training baselines and RRSI, while on LongBench-v2 Qwen2.5-3B with the harness surpasses PolicyLong on Medium but trails on Long.
- Development API costs are estimated lower than NExtLong and PolicyLong training costs but higher than RRSI development costs; at inference it uses substantially fewer output tokens than RRSI, with estimated costs comparable on Llama but higher on Qwen where increased input-token use offsets output savings.
---
## Why a single end-to-end call struggles
Long-context work is not just "fit more tokens into the available context window": the chunk argues the task must be solved by identifying its task structure, localizing relevant evidence, selectively retaining intermediate results, and finally integrating them into a globally consistent answer. Verbatim claim:
> "these operations and dependencies remain implicit, making it hard for the model to coordinate them while processing the full input at once."
**Covers:** introduction/motivation fragment ("available context window. Solving such…")
## Proposed fix: capability harness
To address this, the paper proposes a capability harness: capability decomposition breaks the long-context task into operations with defined inputs and outputs, and the harness then preserves shared state across operations and supplies each model call only with the context it needs — decoupling total input length from the context budget of any individual call.
**Covers:** introduction/motivation fragment (capability decomposition + harness mechanism)
## Contributions claimed
The chunk lists three contributions verbatim in substance:
1. "We propose LongCapHarness, a novel framework for long-context reasoning tasks with neither long-context data synthesis nor LLM post-training."
2. "We demonstrate the superiority of LongCapHarness in terms of performance on benchmarks and cost effectiveness via extensive experiments."
3. "We hope to motivate more research into harnessing the latent capabilities of LLMs to solve complex tasks that go beyond their explicit training."
**Covers:** contributions list (3 items)
## How the harness is built and run (intro-level snapshot)
| Stage | What happens (per chunk) |
|---|---|
| Development | Harnessing agent studies the task input to identify the required capability, decomposes it into capability primitives, then recursively revises primitive implementation, capability state, and control logic by comparing the harness-generated answer against the reference answer. |
| Freeze | Final capability harness is frozen and saved to a library. |
| Test time | An execution LLM selects and runs the appropriate capability harness on the held-out test set. |
**Covers:** introduction/motivation fragment (harnessing agent → frozen library → execution LLM)
## Evaluation and cost snapshot stated in this chunk
- Benchmarks: HELMET, RULER, and LongBench-v2.
- Models: GPT-5.6-Sol for harness development and Llama3-8B for execution, before transferring the harness to Qwen2.5-3B.
- Results stated: on HELMET and RULER, outperforms the corresponding model-training baselines and RRSI with both execution models; on LongBench-v2, Qwen2.5-3B with the harness surpasses PolicyLong on the Medium subset but trails it on the Long subset.
- Costs stated: estimated development API costs lower than NExtLong and PolicyLong training costs but higher than RRSI development costs; at inference, substantially fewer output tokens than RRSI, with estimated costs comparable with Llama but higher with Qwen where increased input-token use offsets output savings.
**Covers:** introduction/motivation: why long-context reasoning needs explicit task structure beyond fitting the context window.
