> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Related Work (end) and Suffix Cache Reuse (Appendix B)

**In one sentence:** The chunk finishes the related-work survey (cache reuse beyond prefixes, RL for context management, success-conditioned efficiency rewards, external memory) and then, in Appendix B, explains Suffix Cache Reuse (SCR), a SGLang patch that reuses cached states of text surviving an in-the-middle context edit, for both full-attention and linear-attention layers, capped at K=6 relocated spans per edit.

## Key points
- Prior work relaxes the "identical preceding text" requirement of prefix caching in several ways: Prompt Cache (modules), CacheBlend and EPIC (RAG chunks with selected tokens recomputed), PIE (code edits with rotary position correction), and Memento (keeps summary states computed while the evicted block was in context).
- Suffix Cache Reuse applies the same principle to an agent's live context: when the agent replaces a span, the unchanged suffix keeps its cached states instead of being prefilled again; it is integrated into SGLang and extended to hybrid full/linear-attention models.
- Stepwise GRPO assigns the final outcome advantage to each trajectory segment's policy-gradient loss, rather than differentiating through context edits; the efficiency signal is trajectory-level inference FLOPs under prefix caching, success-gated so only successful rollouts in a group get an efficiency advantage.
- In SGLang's radix tree, reuse stops at the first mismatched token, so after an in-the-middle edit every later token is re-prefilled, even unchanged text. SCR diffs the new prompt against the previous one, relocates up to K surviving spans (largest first, K=6), re-rotates their keys' rotary encodings, and prefills only the edited span and new tokens.
- Because reused states were computed under the pre-edit context, SCR is an approximation of re-prefilling; capping K bounds how much approximation compounds in one edit. A sensitivity study over K ∈ {1, 2, 3, 6, 12, 64} on 64 BrowseComp-Plus questions with Qwen3.6-27B showed robust performance, with cache-reuse gains largely saturating by K=6 and no observed performance degradation.
- For linear-attention layers (Qwen3.6-27B: 48 of 64 layers; 16 are full attention), SCR snapshots the recurrent state before the edit and continues from it, so the inserted span is not recomputed in those layers.
- Of the 7.8% of all prompt tokens SCR reuses beyond prefix-cache hits on BrowseComp-Plus, 5.3 points come from stripped reasoning blocks and only 2.5 from other context edits, so SCR also helps standard reasoning-model chat serving.

---

## Related work: cache reuse beyond identical prefixes
Standard prefix caching needs identical preceding text; the following work relaxes that:
- **Prompt Cache** (Gim et al., 2024): precomputes attention states for predefined prompt modules, reusable in prompts that do not share the same preceding text.
- **CacheBlend** (Yao et al., 2025) and **EPIC** (Hu et al., 2025): in RAG, the same document may follow different documents or instructions; they reuse cached document chunks in new contexts, recomputing selected tokens for the changed surroundings.
- **PIE** (He et al., 2025): after a user edits code and requests a new completion, retains cached states for unchanged text and corrects their rotary positions, avoiding suffix recomputation.
- **Memento** (Kontonis et al., 2026): evicts each completed reasoning block from the KV cache but keeps the cached states of its summary (computed while the block was in context); these states retain useful information from the evicted block.
- **Suffix Cache Reuse (this work)**: when the agent replaces a span, the unchanged suffix keeps its cached states.

## Related work: reinforcement learning for context management
Context edits break the append-only structure of a trajectory, so the final context may not contain the inputs under which earlier actions were generated. Training must preserve intermediate contexts and evaluate each segment under its original input.

| Work | Approach |
|---|---|
| ReSum (Wu et al., 2025) | Segments trajectories at summarization boundaries; broadcasts the trajectory-level advantage to all segments |
| Sculptor (Li et al., 2026a) | Preserves training contexts around modifications; masks previously trained completions to avoid repeated counting; penalizes exceeding tool-call or trajectory-length budgets |
| AgeMem (Yu et al., 2026) | Includes a reward for context compactness |
| This work (stepwise GRPO) | Assigns the final outcome advantage to each segment's policy-gradient loss, not differentiating through context edits |

The efficiency signal here measures trajectory-level inference FLOPs under prefix caching (counting recomputation that edits incur), with a success-gated efficiency advantage that favors lower-cost trajectories only within the successful subset of a rollout group. "This distinguishes reducing inference compute from merely shortening the context and avoids giving failed trajectories an efficiency bonus."

## Related work: success-conditioned efficiency objectives
- Arora and Zanette (2026) penalize response length only for correct answers.
- DDCA (Peng et al., 2026) computes a separate length advantage within the correct-response subset.
- These mainly measure efficiency by response or trajectory length; this work uses trajectory-level FLOPs under prefix caching, capturing edit-induced recomputation in addition to generated length.

## Related work: context management and external memory
- Context management decides what the model sees at each invocation; external memory stores information beyond the current context.
- Memory-R1 (Yan et al., 2026) learns to manage stored memories and use retrieved information.
- MemGPT (Packer et al., 2023) links them via a memory hierarchy, letting the model edit a designated, fixed-size block rather than the whole live context.
- AgeMem (Yu et al., 2026) jointly learns external-memory operations and tools that summarize or filter the current context.
- The distinction depends on the role of the information, not its storage format. In CLMs the context file specifies the input to later model calls; other files can act as external memory whose contents enter the context when retrieved. Editable live context "complements external memory by letting the model decide how retrieved information is incorporated and when it is removed."

## B. Suffix Cache Reuse
### Background: radix tree and prefix cache reuse in SGLang
- SGLang (Zheng et al., 2024) keeps served requests' KV cache in a radix tree over token sequences; each edge holds a token span and its KV entries, so requests with a common prefix share a path.
- A new request walks to its longest matching prefix, reuses those KV entries, and prefills the rest; unused nodes are evicted in least-recently-used order.
- Reuse stops at the first mismatched token. This is exact for append-only histories (each token's key/value depends on all preceding tokens and, via rotary encodings, its absolute position), but after an in-the-middle edit every following token is re-prefilled.
- For hybrid models, whose linear-attention layers keep a fixed-size recurrent state, a match can resume only at a node storing a state checkpoint.
- SCR keeps the tree as is and extends reuse to surviving tokens beyond the matched prefix.

### Implementation for full-attention layers
- Implemented as a patch to SGLang. Example (Figure 10, left): context [A B C], edit replaces B with B′. Standard serving matches only A and re-prefills B′ and C.
- SCR diffs the new prompt against the session's previous prompt to find surviving spans and relocates up to K of them, largest first (K=6 in the main text). For each span such as C it reuses cached keys/values, re-rotates the keys' rotary position encodings to the new positions, and splices them in after B′. Only B′ and newly appended tokens are prefilled.
- Relocated entries live in session-private cache slots, so the shared radix tree never holds a moved entry; if slots cannot be allocated, the server falls back to standard re-prefilling.
- Reused states were computed under the pre-edit context, so SCR approximates re-prefilling; K bounds relocated spans per edit.

### Implementation for linear-attention layers
- In hybrid models such as Qwen3.6-27B (48 of 64 layers linear attention), linear layers keep a fixed-size recurrent state, so there are no token-level entries to relocate (Figure 10, right).
- SCR snapshots the recurrent state before the edit and continues from it; the edit is reflected only in the 16 full-attention layers that retain token-level context.
- The inserted B′ is therefore not recomputed in linear-attention layers (later tokens depend only on the reused recurrent state). Its representation is still recomputed in full-attention layers and can influence later linear-attention layers through their inputs.

### Multiple surviving post-edit spans
- Each relocation reuses states from the pre-edit context, so approximations can compound before the model adapts in later turns. SCR therefore reuses only the K longest spans and re-prefills the rest, making it less susceptible to pathological edits with many surviving spans.
- Sensitivity analysis (Figure 11): K ∈ {1, 2, 3, 6, 12, 64}, 64 BrowseComp-Plus questions, Qwen3.6-27B. Performance is robust across K; cache-reuse gains largely saturate by K=6, chosen throughout as a conservative choice. Varying K mainly affects cache-reuse efficiency, with no observed performance degradation.
- Figure 11 panels: task accuracy; prefix-reuse PFLOPs per question; relocated tokens per edited request. Compared: standard SGLang, SCR, SCR repeat run; error bars ±1 standard error across questions.

### Bonus: stripped reasoning tokens in chat endpoints
- Chat templates for reasoning models (including Qwen3.6) often remove the reasoning block from earlier assistant turns when the next user message arrives; standard serving then re-prefills all preserved text after the first removed block, even if the agent never edits its context.
- SCR treats reasoning stripping as another context edit and reuses the preserved text's cached states.
- Figure 12: of the 7.8% of all prompt tokens reused by SCR beyond prefix-cache hits on BrowseComp-Plus, 5.3 points come from reasoning stripping and 2.5 from other edits. "A large fraction of SCR's benefit applies even to standard reasoning-model serving without model-driven context editing."

**Covers:** Page 13 (related work: cache reuse, RL for context management, success-conditioned efficiency, external memory) through Appendix B "Suffix Cache Reuse" (pages 14–16, Figures 10–12)
