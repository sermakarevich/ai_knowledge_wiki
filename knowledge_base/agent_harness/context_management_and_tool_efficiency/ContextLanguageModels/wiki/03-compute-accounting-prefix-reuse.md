> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Compute Accounting, Learning Strategies and Suffix Cache Reuse

**In one sentence:** Prefix-reuse cost counts only tokens from the first prefix mismatch onward plus new output tokens; CLMs can learn context management in context (skill documents, prompt evolution) or in weights (stepwise GRPO with a success-gated efficiency bonus), can be served cheaper with Suffix Cache Reuse, and zero-shot beat harness-defined and action-based baselines at lower cost.

## Key points
- Prefix-reuse FLOPs = FLOPs of prefilling the unmatched context suffix (tokens from the first prefix mismatch onward) + FLOPs of decoding the new output tokens (Eq. 3).
- Steering: a CLM is steered by giving an instruction or skill document `s` as extra context, `c_{t+1} = f_θ^CLM(c_t; s)` (Eq. 4); evolution optimizes `s` to maximize expected trajectory reward `R(τ(x; s))` with everything else fixed (Eq. 5).
- The prompt-evolution loop (Agrawal et al., 2026): rollouts on the training split, a proposer model writes candidate skills from the traces, candidates are scored on the development split, and the final skill is evaluated once on the held-out test split. The optimizer is either a stronger external model (assisted evolution) or the agent itself (self-evolution).
- RL uses stepwise GRPO (Shao et al., 2024): the trajectory-level advantage is assigned to every segment of the trajectory, so each model call is trained with the full trajectory's outcome. Stepwise training is needed because context edits change the input across turns.
- Outcome rewards alone are weak for context editing, and rewarding edit frequency or removed volume invites reward hacking (unnecessary edits that drop important information or hurt prefix reuse). The fix is a success-gated efficiency advantage that re-ranks only successful trajectories by prefix-reuse FLOPs; it is 0 when a group has fewer than two successes. Final advantage: `A_i = A_i^out + w_eff · A_i^eff`.
- Suffix Cache Reuse (SCR) reuses cached states of all surviving tokens after an edit (B replaced by B′) and re-prefills only the new tokens B′. Standard prefix-cache reuse must re-prefill B′ and C. The surviving suffix C keeps stale states from the old prefix, which can even help by retaining richer past information.
- Zero-shot on BrowseComp-Plus, CLMs score 59.4% at a 32K context limit, 11.4% relative above the strongest baseline (Codex-style summarization), with 21.5% and 28.9% fewer prefix-reuse FLOPs than the next two strongest methods (Codex-style summarization and MEM1).
- On coding, CLMs match Codex-style summarization on TB2.1 with 70% of its prefix-reuse FLOPs and beat it on TBLite (73.7% vs 67.0%) with 91% of its FLOPs.

---

## Compute accounting (Eq. 3)

FLOPs_prefix-reuse = FLOPs_prefill(unmatched context suffix) + FLOPs_decode(generated tokens)

| Term | Meaning |
|---|---|
| Prefill | tokens from the first prefix mismatch onward |
| Decode | new output tokens |

## 4.2 In-Context Learning and Reinforcement Learning for CLMs

> "By treating context management as an LM-native capability, CLMs can learn better strategies in context or in weights."

**Steering with in-context instruction or skill documents.** Eq. 4: `c_{t+1} = f_θ^CLM(c_t; s)`.

**Evolving with an optimization loop.** For task instance x, τ(x; s) is the trajectory induced by Eq. 4 and R(τ) a trajectory-level reward. Eq. 5: `s* = arg max_s E_{x∼D}[R(τ(x; s))]`. Context-management skills can thus evolve in context.

**Reinforcement learning.** Standard GRPO advantage from trajectory-level outcome rewards over a group of sampled complete trajectories, assigned to all segments.

**Success-gated efficiency advantage (Eq. 6).** With c_i the prefix-reuse FLOPs of trajectory τ_i and G_g^+ the successful trajectories in group g, c̄_g is their mean cost. For i in G_g^+, `A_i^eff = clip((c̄_g − c_i) / c̄_g, −1, 1)`; otherwise `A_i^eff = 0`. With fewer than two successes in a group, A^eff = 0 for all. The signal only re-ranks successes by inference cost.

## 4.3 Efficient CLM Serving with Suffix Cache Reuse

| Serving | Reused | Re-prefilled after edit B→B′ |
|---|---|---|
| Standard prefix-cache | tokens before first mismatch | B′ and C |
| SCR | all surviving tokens, including C | only new or appended B′ |

- The paper reports prefix-reuse FLOPs under standard serving throughout; extra SCR savings are reported separately in Section 5.3.
- Footnote 1: in some chat-serving setups (Qwen3.6-27B's default chat template, GPT-5.6 Sol via the stateless Chat Completions API), reasoning tokens from previous turns are stripped before the next turn, forcing the preserved suffix to be re-prefilled. SCR can also reuse those preserved tokens' cached states.
- Figure 4: standard serving reuses only prefix-matched cache; SCR reuses cached states for all surviving tokens.

## 5.1 Zero-shot evaluation on long-horizon agentic tasks

CLMs are evaluated on long-horizon coding, deep research and open discovery tasks (tens to thousands of agent turns, hours to a full day), in single- and multi-agent settings (subagents, agent swarms).

**5.1.1 Coding and deep research.** Benchmarks: TerminalBench 2.1 (TB2.1), TBLite, BrowseComp-Plus (BCP). Baselines: MEM1, Self-Compact, ACM, recursive language models (RLM), all on a shared Mini-SWE-Agent backbone, out of the box without training. Model: Qwen3.6-27B, 32K context budget (details in Appendix E).

| Benchmark | Avg. context | Result |
|---|---|---|
| BCP | 97K | CLM 59.4%, +11.4% relative over Codex-style summarization; 21.5% / 28.9% fewer FLOPs than Codex-style summarization / MEM1 |
| TB2.1 | 47K | matches Codex-style summarization at 70% of its FLOPs |
| TBLite | 33K | 73.7% vs 67.0% at 91% of its FLOPs |

Figure 5: CLMs beat action-based and harness-defined baselines at lower cost (accuracy vs prefix-reuse PFLOPs per question), all with Qwen3.6-27B, 32K context limit, 100-turn cap; blue dashed lines mark the Pareto frontier.

**Table 1 (open discovery, math optimization).** Best-of-run scores with Claude 4.6 Sonnet, 32K context limit, capped at 100 scored attempts or five hours. OE = OpenEvolve, SA = subagents.

| Method | Circle packing (↑) | Heilbronn (↑) | Min-max/min-dist (↑) | Erdős overlap (↓) |
|---|---|---|---|---|
| OE | 2.541 | 0.03127 | 0.07690 | 0.38123 |
| OE-Agent | 2.525 | 0.03053 | 0.07724 | 0.38167 |
| CLM | 2.618 | 0.03653 | 0.07758 | 0.38094 |
| CLM (SA) | 2.636 | 0.03617 | 0.07758 | 0.38109 |

(The 5.1.2 Open Discovery section heading begins at the end of the chunk; its body is not included.)

**Covers:** Eq. 3 (end of Section 4.1) through Sections 4.2, 4.3 and 5.1.1, Figures 4–5, Table 1.
