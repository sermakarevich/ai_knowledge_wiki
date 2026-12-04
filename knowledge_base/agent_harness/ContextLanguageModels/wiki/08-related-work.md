> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Related Work and References (part 1)

**In one sentence:** The tail of the reference list plus Appendix A (Extended Related Work) places Context Language Models (CLMs) against four lines of work, arguing that CLMs differ because the model gets direct read–write access to its own live context as a file, rather than a harness-scheduled or tool-constrained interface.

## Key points
- Harness-scheduled systems (Cursor, Codex, Terminus2) trigger compaction when context hits a predefined length using a prescribed summarization procedure; MEM1 instead updates context every turn. RL (Composer, CompactionRL, MEM1) improves models inside these procedures, but the schedule stays prescribed by the harness.
- Constrained-action-space systems (Self-Compact, AutoCompact, Context-as-a-Tool, ACM, AgeMem, Context Folding, AgentFold, Sculptor) let the model choose when to compact, offload, retrieve or branch, but the operations and strategies remain predefined by the tool interfaces.
- In contrast, CLMs "treat context as a file, giving the model direct read and write access to its live context through general-purpose programming tools."
- Meta-optimization work (Meta-Harness, AutoMem, Meta Context Engineering, Darwin Gödel Machine, Hyperagents) improves reusable context-management procedures; the paper's skill evolution shares this goal, with a harness seen as encoding reusable context-management procedures that can be expressed as skills.
- Recursive language models (RLMs) put a long input in a REPL variable, but externalize the input rather than the evolving interaction history, and access to live context stays read-only rather than read–write.
- RLMs and CLMs are complementary: RLM-style access keeps large inputs outside context until needed, while CLMs manage what enters context and the history generated while processing it.
- The appendix opens a section on non-prefix KV cache reuse: with standard prefix caching, changing an early part of a prompt forces recomputation of the KV states of everything after it, even if later text is unchanged (the text is cut off in this chunk).

---

## Reference list (tail, pages 11–12)
The chunk begins with the end of the bibliography (entries from Lee et al. onward). Cited works relevant to the related-work themes:

| Theme | Cited works |
|---|---|
| Harness optimization / meta-optimization | Meta-Harness (Lee, Nair, Zhang, Lee, Khattab, Finn; arXiv:2603.28052, 2026); AutoMem (Wu et al.; arXiv:2607.01224); Meta Context Engineering (Ye et al.; arXiv:2601.21557); Darwin Gödel Machine (Zhang et al.; arXiv:2505.22954); Hyperagents (arXiv:2603.19461); AlphaEvolve (arXiv:2506.13131); OpenEvolve |
| Compaction / context management | Self-compacting agents (arXiv:2606.23525); ACM (arXiv:2607.23809); CompactionRL (arXiv:2607.05378); Context as a Tool (ACL Findings 2026); AutoCompact (2026); Context-folding (arXiv:2510.11967); AgentFold (arXiv:2510.24699); ReSum (arXiv:2509.13313); Sculptor (ICLR 2026); MEM1 (ICLR 2026) |
| Memory | MemGPT (arXiv:2310.08560); Memory-R1 (ACL 2026); Agentic Memory (arXiv:2601.01885) |
| Agents / benchmarks | Terminal-bench (arXiv:2601.11868); OpenThoughts-TBLite (Feb 2026); SWE-agent (NeurIPS 2024); Codex CLI v0.146.0; EdgeBench (arXiv:2607.05155) |
| Serving / caching | CacheBlend (EuroSys 2025); SGLang (NeurIPS 2024) |
| Other | Recursive language models (arXiv:2512.24601); OpenAI, "Self-generated prompt injections in compaction summaries" (Sept 2026); DeepSeekMath (arXiv:2402.03300); Think dense, not long (arXiv:2602.02099); Sutton, "The bitter lesson" (2019) |

## Appendix A: Extended Related Work

### Harness-scheduled context management
- Cursor (Cassano and Rush, 2026), Codex (OpenAI, 2026a) and Terminus2 (Merrill et al., 2026) trigger compaction at a predefined context length with a prescribed summarization procedure.
- MEM1 "updates the context at every turn, combining information retained from previous turns with the new observation rather than carrying forward the full history."
- RL helps within these procedures: Composer, CompactionRL and MEM1 train models to preserve useful information or keep reasoning under compaction.
- "Although the resulting context depends on the model's generation, the update schedule and procedure remain prescribed by the harness."

### Model control within a constrained action space
- Tools implement predefined strategies: compaction, offloading, retrieval, branching.

| System | What the model controls |
|---|---|
| Self-Compact, AutoCompact | When to compact |
| Context-as-a-Tool | Model-triggered compaction in a structured context workspace |
| ACM | Adds offloading and retrieval |
| AgeMem | Long-term memory operations plus tools for summarizing and filtering current context |
| Context Folding | Branch into a sub-trajectory, fold into a summary on return |
| AgentFold | Condense recent interactions or consolidate historical steps via folding directives |
| Sculptor | Fragment-level summarization, hiding, restoration and search, preserving message count and order |

- Training: AgentFold uses supervised fine-tuning; AutoCompact, AgeMem and Sculptor use reinforcement learning.
- Limitation: "the available operations and their underlying strategies remain predefined by the tool interfaces."

### Model-controlled context through meta optimization
- Meta-Harness and AutoMem optimize harnesses or memory-management procedures from trajectory feedback.
- Meta Context Engineering co-evolves context-engineering skills and context-construction functions represented as files and code.
- Related: optimizing the agent program itself (Zhang et al., 2025b, 2026a) and evolving prompts via reflection on rollouts (Agrawal et al., 2026).
- "From the perspective of CLMs, a harness encodes reusable procedures for managing context." Such procedures can be skills guiding the model in editing its live context, so "our skill evolution therefore shares the goal of harness optimization: improving reusable context-management procedures through evaluation feedback."

### Context as a variable in the environment
- RLMs (Zhang et al., 2025a) place a long input in a REPL variable the model accesses programmatically via recursive calls.
- Twofold distinction: RLMs externalize the input, not the evolving interaction history; and access to live context is read-only, not read–write.
- CLMs make the live context editable, including information accumulated during execution.

### Non-prefix KV cache reuse
- Standard prefix caching: changing an early part of a prompt forces recomputing KV states of everything that follows, even if unchanged. The chunk ends mid-sentence ("Prior…").

**Covers:** References (pages 11–12, from Lee et al. onward) and Appendix A "Extended Related Work" (up to the start of the non-prefix KV cache reuse paragraph).
