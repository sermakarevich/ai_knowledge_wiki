> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: prefix-cache hits after reasoning stripping

**In one sentence:** Suffix Cache Reuse (SCR) also helps ordinary chat serving and removes most re-prefill of unchanged suffixes, while the remaining waste comes from SGLang's hybrid-model caching, and an appendix quantifies how much compute prefix caching saves per turn (87% when appending, 0% for an edit at the start).

## Key points
- On BrowseComp-Plus (Qwen3.6-27B, 830 questions, K = 6), over all turns standard SGLang reuses 72.9% of prompt tokens from the prefix cache and prefills 27.1%; SCR reuses 73.9% from the prefix cache, plus 5.3% after reasoning stripping and 2.5% after context edits, prefilling only 18.3%.
- On edited turns, standard SGLang reuses only 24.2% and prefills 75.8%; SCR reuses 29.9% (prefix cache) + 19.3% (after reasoning stripping) + 8.9% (after context edits) and prefills 41.8%.
- SCR reuses cached states not only after model-driven context edits but also after reasoning tokens are stripped from prior turns in standard chat endpoints.
- Remaining redundant prefill is mostly unchanged prefixes that standard prefix caching should reuse; this is a limitation of SGLang's caching for hybrid models, not of SCR.
- Cause: linear-attention layers keep recurrent states, which SGLang stores only at cached request boundaries. When a later prompt diverges inside a cached span, no recurrent state exists near the branch point and matching falls back to a much shorter prefix. Storing states at finer locations (e.g. message boundaries) is the suggested fix.
- Per-token cost for Qwen3.6-27B is C_token = 48.70 × 10^9 FLOPs (MLP 34.23, full-attention projections 3.36, Gated DeltaNet projections 11.12, all × 10^9); attention cost is C_attn = 3.93 × 10^5 FLOPs per query–key pair.
- In an illustrative turn (P_t = 20,000, G_t = 500): append-only costs 1.41 × 10^14 FLOPs (87% avoided); a mid-context edit (R_t = 10,000) costs 5.74 × 10^14 (47% avoided); an edit at the start or no cache costs 10.81 × 10^14, 7.7 times the append-only turn.

---

## Figure 12: SCR also benefits standard chat serving
Percent of prompt tokens, BrowseComp-Plus, Qwen3.6-27B, 830 questions, K = 6.

| Setting | System | Prefix-cache hit | Reused: after reasoning stripping | Reused: after context edits | Prefilled |
|---|---|---|---|---|---|
| All turns | Standard SGLang | 72.9 | – | – | 27.1 |
| All turns | Suffix Cache Reuse | 73.9 | 5.3 | 2.5 | 18.3 |
| Edited turns | Standard SGLang | 24.2 | – | – | 75.8 |
| Edited turns | Suffix Cache Reuse | 29.9 | 19.3 | 8.9 | 41.8 |

> "SCR reuses cached states not only after model-driven context edits but also after reasoning tokens are stripped from prior turns in standard chat endpoints."

(Segment labels are read from the figure's text layout; standard SGLang has only two segments.)

## A common serving bottleneck and future improvement space (Figure 13)
SCR removes most re-prefilling of unchanged suffix tokens after an edit. Much of the remaining redundant prefill comes from unchanged prefixes that standard prefix caching should ideally reuse.

Mechanism: linear-attention layers maintain recurrent states, which SGLang stores only at cached request boundaries. When a later prompt diverges inside a cached span, no recurrent state is available near the branch point, so cache matching can fall back to a much shorter prefix. This affects both standard prefix caching and the efficiency attainable with SCR. Storing recurrent states at finer-grained locations, such as message boundaries, is a promising direction for both.

Figure 13 (same runs as Figure 12), % of prompt tokens. Categories: prefix-cache hit reused; prefilled: new text; prefilled: unchanged suffix; prefilled: unchanged prefix; prefilled: unclassified.

| Setting | System | Values listed in figure order |
|---|---|---|
| All turns | Standard SGLang | 72.9, 9.6, 8.1, 8.5 |
| All turns | Suffix Cache Reuse | 73.9, 7.8, 10.0, 6.4 |
| Edited turns | Standard SGLang | 24.2, 12.6, 29.5, 31.1, 2.7 |
| Edited turns | Suffix Cache Reuse | 29.9, 28.2, 12.8, 22.7, 5.0 |

Caption: "SCR removes most re-prefilling of unchanged suffix tokens, while substantial unchanged-prefix prefill remains due to the current hybrid-model caching behavior in SGLang." (The text extraction does not map each number to a named category, so the values are given in order.)

## C. Prefix-Reuse FLOPs Computation
- At turn t the prompt has P_t tokens and the model generates G_t tokens. The server reuses the longest prefix of leading messages seen in an earlier prompt (R_t tokens) and prefills only U_t = P_t − R_t tokens.
- Under standard prefix caching, an edit invalidates cached computation from the edited message onward, and a response is prefilled again when it first appears in a later prompt, besides being decoded when produced.
- Model: L layers, hidden size d, MLP width d_ff; L_attn full-attention layers (h_q query heads with output gate, h_kv key–value heads, head dim d_h) and L_lin Gated DeltaNet layers (h_k key heads, h_v value heads, dims d_k and d_v, two scalar gates per value head).
- Linear operations cost the same per token regardless of context length:
  C_token = 6·L·d·d_ff + L_attn[2d(2h_q d_h + 2h_kv d_h) + 2h_q d_h d] + L_lin[2d(2h_k d_k + 2h_v d_v + 2h_v) + 2h_v d_v d] (Eq. 7; terms: MLP, full-attention projections, Gated DeltaNet projections).
- Only full-attention layers have context-dependent cost; each query–key pair costs one multiply-add per head dimension for the score and one for the weighted value: C_attn = 4·L_attn·h_q·d_h (Eq. 8).
- Turn cost, ignoring lower-order boundary terms: F_t = C_token(U_t + G_t) + C_attn[½(P_t² − R_t²) + G_t·P_t + ½G_t²] (Eq. 9). The first bracket term is attention during prefill; the other two are attention during decoding. Trajectory cost is the sum of F_t over T turns.
- Omitted: embedding and output layers, the Gated DeltaNet recurrent-state update, and normalization, activation and softmax operations.

### Example: Qwen3.6-27B
| Parameter | Value |
|---|---|
| Layers L | 64 |
| Hidden size d / MLP width d_ff | 5120 / 17,408 |
| Full-attention layers L_attn | 16 (h_q = 24, h_kv = 4, d_h = 256) |
| Gated DeltaNet layers L_lin | 48 (h_k = 16, h_v = 48, d_k = d_v = 128) |
| C_token | 48.70 × 10^9 FLOPs/token |
| of which MLP | 34.23 × 10^9 |
| of which full-attention projections | 3.36 × 10^9 |
| of which Gated DeltaNet projections | 11.12 × 10^9 |
| C_attn | 3.93 × 10^5 FLOPs per query–key pair |

### Figure 14: FLOPs of one turn (illustrative, not from a run)
P_t = 20,000 tokens, G_t = 500 tokens.

| Case | R_t | FLOPs computed | Compute avoided |
|---|---|---|---|
| Append only | 18,000 | 1.41 × 10^14 | 87% |
| Edit mid-context | 10,000 | 5.74 × 10^14 | 47% |
| Edit at start or no cache | 0 | 10.81 × 10^14 | 0% |

An edit at the start costs 7.7 times the append-only turn.

## D. ContextBench (start of the appendix section)
Each task grades what the agent kept, updated, or offloaded from an input that, at all but the lowest levels, exceeds the context window.
- Input arrives as a sequence of operations, each a new user message in one continuous conversation; no harness can truncate or offload an operation on the way in. The agent controls only when the next operation arrives, by running `echo READY_FOR_NEXT_OP`.
- Tasks need no search or inference beyond following the instruction, so an agent that could keep everything would answer every query.
- Instances are generated from a seed and checked. Of the 32,768-token context limit, 2,048 are reserved for the response, leaving 30,720; a single operation must fit in a fifth of it and required retained content in half of it, each with a 10% margin.
- Context pressure = total input pushed over an episode ÷ 32,768; 1× is where keep-everything fills the context. Each task reaches higher pressure through one generator setting; levels below 1× are controls.
- Pilot study: each harness gets the same detailed task instruction plus a method-specific skill explaining its context-management tools, to isolate context-management capability from task understanding or tool use. (The chunk ends before Table 3.)

**Covers:** Figures 12–14 and Appendices C (Prefix-Reuse FLOPs Computation) and the start of D (ContextBench), pages 16–18.
