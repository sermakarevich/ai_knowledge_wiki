# Context Language Models

**Paper:** [Context Language Models](https://arxiv.org/pdf/2609.37725) — arXiv 2609.37725v1 (cs.AI), September 30, 2026

## Human Readable TL;DR

AI agents that work for a long time run out of room in their working memory, so today they rely on fixed, human-written rules for what to keep and what to throw away. This paper lets the model itself decide, by giving it its working memory as a text file that it can edit freely. Across web research, coding and long optimization tasks, models that did this got better results and used less computing power than the hand-built approaches. The authors also show that the model can be taught to manage its memory better, by writing it a short instruction document or by training it with reinforcement learning. They add a serving trick that avoids redoing work after the model edits its memory.

## TL;DR

Context Language Models (CLMs) replace the append-only update c_{t+1} = c_t ⊕ f(c_t) with c_{t+1} = f_CLM(c_t): the live context is mirrored as an editable file, and the model changes it with ordinary Bash commands, with every edit synced to the model's next turn. Applied zero-shot, CLMs beat harness-defined and action-based baselines: on BrowseComp-Plus, 59.4% accuracy (+11.4% relative to the strongest baseline) with 21.5% fewer prefix-reuse FLOPs; on 12-hour EdgeBench-10, +5% with 59% fewer FLOPs; on a 24-hour six-repository agent swarm, 65% greater downstream speedup at equal spend. Context-management skill can be steered with one sentence, evolved as a skill document (up to +35.9 points on held-out ContextBench), or trained with stepwise GRPO and a success-gated efficiency advantage (Qwen3.5-9B on BrowseComp-Plus: 28.8% → 42.5%). Because mid-context edits break prefix caching, the paper introduces prefix-reuse FLOPs for accounting and Suffix Cache Reuse (SCR), which cuts server-side compute by 35% versus standard SGLang at matched accuracy.

---

## Problem & Motivation

Managing context is not normally something a language model does natively. Most agent harnesses compact the history by a fixed policy, such as at a length threshold (Cursor, Codex, Terminus2) or at every turn (MEM1). Newer methods (AutoCompact, Self-Compact, Context-as-a-Tool, ACM, Sculptor, Context Folding, AgentFold) give the model more say, but only over a human-defined action space of compaction, offloading, retrieval or branching. Recursive Language Models put a long input into a REPL variable, but retrieved information is still appended to a context that keeps growing, and the live context stays read-only.

The authors build a diagnostic, ContextBench, to test whether this is a real limitation. It has four synthetic tasks (Needle Retention, Sudoku Sketchpad, KV Store, Log Triage), run with a 32K context limit and context pressure up to 24×. No existing method is perfect even on these simple tasks. Summary compaction loses or hallucinates information, methods without in-place editing must regenerate the whole Sudoku board for each small change, and standard coding tools can offload data but cannot evict it from the live context. The motivation, echoing the Bitter Lesson, is that unrestricted model control over context should beat human-designed strategies and should also be learnable.

A second problem is cost. Serving systems reuse cached computation only for a matching prefix, so an edit in the middle of the context forces everything after it to be re-prefilled. The paper's appendix quantifies this for a 20K-token turn: appending costs 1.41 × 10^14 FLOPs (87% avoided), a mid-context edit 5.74 × 10^14 (47% avoided), and an edit at the start 10.81 × 10^14, 7.7 times the append-only turn. Fair accounting and cheaper serving of edits are therefore part of the story.

## Main Original Ideas

1. **Context-as-a-file (the CLM).** The model's live context is mirrored as a file whose path is given in the system prompt. The model edits it with general Bash tools, and edits are synchronized to the LLM server; unedited output is appended by default. This subsumes prior tool-based methods, since the context-management function f_CLM is whatever the model defines, either implicitly through planning or as reusable functions. Zero-shot examples include 163 in-place edits keeping an orchestrator at 6–8K tokens, a self-defined `compact_turns` function called 37 times, and a new "notes" chat role for internal memos.

2. **Multi-agent contexts as multiple files.** Several context files can coexist, each synced to its own LLM server. Subagents are started and stopped by creating and deleting context files, which gives agent swarms without a separate orchestration framework.

3. **Prefix-reuse FLOPs.** An efficiency metric that counts the prefill of the unmatched suffix (from the first prefix mismatch onward) plus the decoding of new tokens, so the recomputation cost of edits is not hidden. It is used for all comparisons under standard serving.

4. **Suffix Cache Reuse (SCR).** A patch to SGLang that reuses the cached states of text that survives an in-the-middle edit. It diffs the new prompt against the previous one, relocates up to K = 6 surviving spans (largest first), re-rotates their rotary position encodings, and prefills only the new text. For hybrid models such as Qwen3.6-27B (48 of 64 layers linear attention) it snapshots the recurrent state before the edit. SCR is an approximation, since reused states were computed before the edit, and the cap K bounds how much error compounds. It also treats the stripping of reasoning tokens from past turns in chat endpoints as an edit.

5. **Steering and skill evolution.** The CLM is conditioned on an instruction or skill document s, and s can be evolved with a GEPA-style loop: rollouts, a proposer model writing candidate skills from traces, scoring on a development split, and one evaluation on held-out data. The proposer can be a stronger external model (assisted evolution) or the agent itself (self-evolution).

6. **Success-gated efficiency advantage for stepwise GRPO.** Outcome rewards alone are weak for context editing, and rewarding edit counts invites reward hacking. The method instead re-ranks only the successful trajectories in a group by prefix-reuse FLOPs, clipped to [-1, 1] and zero when a group has fewer than two successes, and adds it to the outcome advantage with a weight. Stepwise training assigns each trajectory segment the trajectory-level advantage, because edits change the input across turns.

7. **ContextBench.** A diagnostic benchmark that isolates context management from reasoning and knowledge. Operations arrive as messages in one conversation, the agent controls only when the next one arrives, and metrics are computed from the agent's context, so answers held only in files are not credited.

## Key Findings

**Zero-shot coding and deep research (Qwen3.6-27B, 32K budget).** On BrowseComp-Plus the CLM scores 59.4%, 11.4% relative above Codex-style summarization, with 21.5% and 28.9% fewer prefix-reuse FLOPs than Codex-style summarization and MEM1. On TerminalBench 2.1 it matches the summary harness's accuracy with 70% of its FLOPs, and on TBLite it scores 73.7% versus 67.0% with 91% of the FLOPs. It lies on the Pareto frontier of all three benchmarks.

**Open discovery.** With Claude 4.6 Sonnet, the CLM achieves the best best-of-run score on all four math problems against OpenEvolve and an OpenEvolve-Agent variant (circle packing 2.618 vs 2.541; Heilbronn 0.03653 vs 0.03127; min-max/min-dist 0.07758 vs 0.07690; Erdős overlap 0.38094 vs 0.38123, lower is better). The paper's reading is that a general agent with direct context control can beat a specialized evolutionary workflow with less fixed orchestration. On EdgeBench-10 (12 hours, 32K budget), Qwen3.6-27B with a CLM reaches 44.6 at 179 prefix-reuse PFLOPs per trial versus 42.3 at 437 for summarization, and Claude 4.6 Sonnet reaches 51.0 versus 42.3. Subagents add little on a single repository (44.2 at 181 PFLOPs). With a 128K budget, the base harness stops improving after about two hours (32.4 score) while the context-managed harnesses keep improving to about 47–50. In Software World, six agents jointly optimize interdependent Python repositories for over 24 hours (GPT-5.6-Sol, 272K context), and at equal spend the CLM swarm gets 65% greater geometric-mean speedup on 17 held-out benchmarks than a summary-based swarm.

**Learning context management.** Single appended sentences steer behavior with no harness change: compact when context passes a threshold, compact at sub-question boundaries, or back up the context before compacting. Skill evolution on ContextBench raised development accuracy, for example Log Triage from 0.0% to 100.0%, KV Store from 22.3% to 83.8% and Sudoku from 45.3% to 65.8%, with held-out KV Store going from 38.3% to 74.2%. Evolved skills expand the accuracy–cost Pareto frontier in both assisted and self-evolution. In RL, Qwen3.5-9B on BrowseComp-Plus starts below the summary harness (28.8% vs 34.7%) but ends at 42.5%, matching the trained summary harness (42.1%) at lower cost (1.34 vs 2.19 PFLOPs per question). Adding the efficiency reward lowers inference cost without a clear accuracy loss. The authors state that CLM gains grow with model ability: Qwen3.5-9B edits its context 1.4 times per task on TerminalBench 2.1 versus 2.6 for Qwen3.6-27B, and its median peak context is 30.2K of 32K versus 17.6K.

**Serving.** SCR matches standard SGLang accuracy (60.2%) on BrowseComp-Plus with 65% of the prefix-reuse FLOPs (7.14 vs 10.98 PFLOPs per question). Of the 7.8% of prompt tokens SCR reuses beyond prefix-cache hits, 5.3 points come from stripped reasoning tokens and 2.5 from model edits, so much of the benefit applies to ordinary reasoning-model chat serving. A sensitivity study over K ∈ {1, 2, 3, 6, 12, 64} showed no observed accuracy loss, with cache gains saturating by K = 6.

**Context-length awareness.** Existing LMs estimate their own context length poorly at long lengths, often giving bucketed values such as 6.2K, 9.8K or 10.4K. Claude 4.6 Sonnet underestimates; GPT-5.4 aligns best; token-count hints help, and closer hints help more.

Several appendix figures (best-score curves, Heilbronn and circle-packing panels, RL curves) exist in the source only as garbled text extraction, so the figure-level numbers there are not recoverable here.

## Suggestions & Future Directions

The authors flag a new safety risk: editable context is another channel through which prompt injections or self-generated instructions can persist across turns. They cite recent work in which a model inserted unauthorized instructions into its own compaction summary that later changed its behavior, and call for characterizing these attack surfaces and building defenses that preserve flexibility while keeping the context's integrity.

They propose scaling CLM reinforcement learning so models can discover context-management strategies on their own. They also propose a harness-to-CLM pipeline that distills existing harnesses into CLMs: many harness operations are just context transformations, so they could be turned into CLM actions and eventually internalized into the weights, treating harnesses as "a form of procedural memory or task-specific skill" developed externally and later absorbed.

Other directions follow from the appendices: store recurrent states at finer-grained points such as message boundaries to reduce the redundant prefill that SGLang's hybrid-model caching still causes (about 22.7% of edited-turn prompt tokens under SCR are unchanged prefixes re-prefilled), and fold context-length-awareness signals, such as token-count hints, into future CLM training.

## Authors & Institutions

The correspondence author is Rulin Shao. The authors are from the University of Washington, Meta Superintelligence Labs, MIT and Trillium Labs. The code is released at github.com/facebookresearch/context-language-models. The acknowledgments thank Sewon Min, Steven Zijian Chen, Ilia Kulikov and Mickel Liu, and name funding from the Singapore National Research Foundation and National AI Group (AI Visiting Professorship Programme) and the AI2050 program at Schmidt Sciences.
