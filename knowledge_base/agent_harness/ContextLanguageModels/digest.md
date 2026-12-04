> [[index|Wiki]] | [[summary|Summary]]

# Context Language Models — Digest

## 1. [[wiki/01-overview-and-clm-idea|Overview and the CLM Idea]]

**In one sentence:** Context Language Models (CLMs) let a language model manage its own context by treating the context as an editable file, which beats hand-built context-management harnesses on accuracy and compute across long-horizon tasks and also enables in-context and reinforcement learning of context-management strategies.

## Key points
- A CLM treats context as a file the model can freely edit (append, or edit with Bash); every edit is synced immediately to the model's live context for the next turn.
- Formally, a standard LM only appends: c_{t+1} = c_t ⊕ f_θ^LM(c_t). A CLM makes context an artifact of the model: c_{t+1} = f_θ^CLM(c_t), where f can be an arbitrary function the CLM controls.
- Zero-shot CLMs (e.g. Qwen3.6-27B, GPT5.6-Sol) get 11.4% higher accuracy with 21.5% fewer prefix-reuse FLOPs than the strongest baseline on BrowseComp-Plus.
- On 12-hour EdgeBench (10-task subset) CLM scores 5% higher with 59% fewer prefix-reuse FLOPs; on a 24-hour six-repository agent-swarm task it gets 65% greater end-to-end speedup at the same compute.
- Skill documents evolved through a standard optimization loop improve held-out ContextBench accuracy by up to 35.9 points at lower compute; online RL (success-gated efficiency advantage in stepwise GRPO) lifts Qwen3.5-9B on BrowseComp-Plus from 28.8% to 42.5% (+47.6%) with 12% fewer FLOPs.
- Arbitrary mid-context edits break prefix caching, so the paper introduces prefix-reuse FLOPs for accounting and Suffix Cache Reuse (SCR), which cuts server-side compute by 35% versus standard SGLang at matched performance.
- ContextBench is introduced as a diagnostic benchmark that separates context management from reasoning and knowledge.
- Emergent behaviors include trackers for multi-agent orchestration, a new chat role for internal notes, and reusable context-management functions.

---

## 2. [[wiki/02-clm-design-and-context-file|CLM Design: Related Work, ContextBench Pilot, and Context-as-a-File]]

**In one sentence:** Existing harnesses restrict the model to human-defined context-management actions and fail even on simple ContextBench tasks, so Context Language Models (CLMs) replace the append-only update `c_{t+1} = c_t ⊕ f(c_t)` with `c_{t+1} = f_CLM(c_t)` by mirroring the live context as an editable file the model changes with Bash.

## Key points
- Most harnesses compact history with a fixed policy (e.g. at a length threshold or every turn); newer methods (AutoCompact, Self-Compact, Context-as-a-Tool, ACM, Sculptor) give the model more control, but only within a human-defined action space.
- Recursive Language Models (RLMs) treat a long input as a REPL variable, deciding when and what to read, but retrieved information is still appended to the live context, which keeps growing.
- ContextBench is a diagnostic suite of four synthetic tasks (Needle Retention, Sudoku Sketchpad, KV Store, Log Triage) run with a 32K context limit and context pressure (input volume / context limit) up to 24×.
- Fixed strategies fail: summary compaction can lose or hallucinate information, methods without in-place editing must regenerate the whole Sudoku state per edit, and standard coding tools can offload but not evict data from the live context. No existing method is perfect even on these simple tasks.
- A standard LM computes `c_{t+1} = c_t ⊕ f_LM(c_t)`; a CLM computes `c_{t+1} = f_CLM(c_t)`, where `f_CLM` is an arbitrary function the model controls, defining its own context-management functions implicitly or as reusable functions.
- Implementation: the live context is mirrored as an editable file whose path is in the system prompt; edits via Bash are auto-synchronized to the LLM server, and unedited output is appended by default, balancing context reuse with editing flexibility.
- Multi-agent extension: several context files can coexist, each synced to its own LLM server; subagents are created or terminated by creating or deleting context files.
- Qualitative examples (zero-shot, Section 5.1) show 163 in-place edits keeping an orchestrator at 6–8K tokens, 37 calls of a self-defined `compact_turns` function, and 21K tokens compressed into answer-relevant summaries.

---

## 3. [[wiki/03-compute-accounting-prefix-reuse|Compute Accounting, Learning Strategies and Suffix Cache Reuse]]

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

## 4. [[wiki/04-open-discovery-long-horizon-tasks|Open discovery problems as long-horizon benchmarks]]

**In one sentence:** The paper tests Context Language Models (CLMs) on three kinds of open discovery problems with growing time horizons (math optimization, single-repository optimization up to 12 hours, and multi-repository agent swarms running over 24 hours), comparing them with specialized evolutionary workflows and summary baselines.

## Key points
- Three testbed types have increasing horizons: mathematical optimization, single-repository optimization, and multi-repository optimization with agent swarms.
- Mathematical optimization uses four problems from AlphaEvolve (Novikov et al., 2025) and OpenEvolve (Sharma, 2025): circle packing, min-max/min-distance 2D, Erdős minimum overlap, and the Heilbronn triangle problem.
- Single-repository optimization uses ten EdgeBench (Zhu et al., 2026) tasks (EdgeBench-10; Appendix E); the agent optimizes inside one repository for up to 12 hours.
- Multi-repository optimization has six repositories jointly optimized by multiple agents and evaluated on held-out downstream packages; runs last over 24 hours.
- On math problems, CLMs are compared with OpenEvolve, a specialized AlphaEvolve-style workflow for program generation, evaluation, and evolutionary selection; an OpenEvolve-Agent variant is also included (its description is cut off in the chunk).
- Footnote 2: deep research needs search tools; instead of training against a fixed tool interface, the search tools are exposed as in-context skills, following a "less-is-more" principle (keep as little as possible hard-coded in the harness so tools can be defined, added, or revised at inference time).
- The garbled figure text names the compared methods: Base, Summary, CLM, CLMs (subagents), Summary (agent swarm), CLMs (agent swarm), with models Qwen3.6-27B, Claude 4.6 Sonnet and GPT-5.6-Sol.

---

## 5. [[wiki/05-results-best-score-and-speedup|Best-Score Curves and Held-out Speedup (figure text)]]

**In one sentence:** This chunk is the garbled text extracted from a two-panel results figure (best score so far vs. held-out speedup for EdgeBench-10 and Software World), so only fragments of labels and axis values survive and no full argument can be recovered.

## Key points
- The chunk is a chart, not prose: it is extracted figure text with overlapping, duplicated labels, so it is largely garbled.
- The figure has two panels: "(a) EdgeBench-10 single-repository optimization" and "(b) Software World multi-repository optimization".
- Plot titles visible: "Best score so far" and "Held-out speedup", with a "Base" (baseline) reference.
- Axes mentioned: "Wall-clock hours", "Compute (PF)" and "Active hours".
- Panel (b) names these repositories with version numbers: databricks-sql-connector 4.4.0, responses 0.26.2, requests-cache 1.3.3, cachecontrol 0.14.4, zeep 4.3.3, awswrangler 3.17.1.
- Speedup values that appear next to the libraries are 1.02 and 1.00 (it is not clear which value belongs to which label).
- A footnote says the "† upstream HTTP libraries; the others are their downstream consumers", and "Held-out (evaluation only)" marks held-out items.
- Other numbers (35, 30, 22, 21.8, 24.2, 25, 3 PF, 250, 12, 8, 4, 20) are axis ticks or annotations whose meaning cannot be recovered from the text.

---

## 6. [[wiki/06-clm-vs-codex-style-summary|CLMs vs Codex-Style Summarization (Figure 6)]]

**In one sentence:** On long-horizon repository optimization, Context Language Models (CLMs) that manage their own context beat a Codex-style summarization harness, scoring higher on EdgeBench-10 at less than half the compute and giving 65% greater downstream speedup in a six-agent Software World swarm, while subagents add little on a single repository.

## Key points
- On EdgeBench-10 (32K context budget, 12 hours, best of three seeds), Qwen3.6-27B with CLM reaches 44.6 using 179 prefix-reuse PFLOPs per trial, versus 42.3 and 437 PFLOPs for summarization.
- The CLM subagent variant (up to five concurrent subagents) reaches 44.2 at 181 PFLOPs with Qwen3.6-27B, so subagents give little extra benefit on a single-repository benchmark.
- With Claude 4.6 Sonnet, CLM scores 51.0 and its subagent variant 50.4, against 42.3 for summarization.
- On Software World, six agents jointly optimize interdependent Python repositories and are evaluated on four unseen downstream packages, which tests whether gains transfer beyond the repositories the agents observe.
- At the same spend as a summary-based agent swarm, CLM achieves 65% greater downstream speedup over the initial releases (geometric mean over 17 evaluation tasks, GPT-5.6-Sol, 272K context budget).
- In an evolutionary-workflow comparison, CLM uses the same base harness with a minimal Bash interface and the evolutionary algorithm as in-context guidance. With Claude 4.6 Sonnet it gets the highest best-of-run score on all four problems (Table 1; Figure 18).
- Context-management behavior can be steered with one sentence added to the prompt (compaction threshold, semantic sub-question boundaries, backup before compaction), with no harness or parameter change (Figure 7).
- Textual evolution on ContextBench (KV Store, 32K budget) improves both assisted and self-evolution settings and expands the performance–cost Pareto frontier (Figure 8).

---

## 7. [[wiki/07-reinforcement-learning-for-clms|Reinforcement Learning for CLMs]]

**In one sentence:** Post-training Qwen3.5-9B with RL lets a Context Language Model (CLM) gain 13.7 points on BrowseComp-Plus to 42.5%, matching the trained summary harness at lower compute (1.34 vs 2.19 PFLOPs per question), while Suffix Cache Reuse (SCR) cuts serving re-prefill cost and the paper flags safety risks and future directions for editable context.

## Key points
- RL post-training uses Qwen3.5-9B on OpenResearcher with the reward from Section 4.2, evaluated on held-out BrowseComp-Plus (BCP).
- Before training, the CLM (28.8%) underperforms the summary harness (34.7%) by about six points, because the smaller model has limited context-management capability.
- After RL the CLM gains 13.7 points to 42.5%, matching the trained summary harness (42.1%).
- The CLM is cheaper after RL: 1.34 PFLOPs per question vs 2.19 for the trained summary harness (CLM before RL: 1.52; summary before RL: 4.01).
- Adding the efficiency reward further reduces inference cost without a clear accuracy loss, for both CLM and the summary harness.
- Suffix Cache Reuse (SCR) matches standard SGLang serving with 65.0% of its empirical prefix-reuse FLOPs on BCP (Qwen3.6-27B): 7.14 vs 10.98 PFLOPs per question, with the same 60.2% accuracy.
- SCR is not limited to CLMs: it also reduces re-prefilling when serving engines strip prior reasoning tokens from chat histories.
- The discussion warns that model-editable context is a new channel for persistent prompt injection, and proposes scaling CLM RL and distilling harnesses into CLMs.

---

## 8. [[wiki/08-related-work|Related Work and References (part 1)]]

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

## 9. [[wiki/09-discussion-and-limitations|Related Work (end) and Suffix Cache Reuse (Appendix B)]]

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

## 10. [[wiki/10-appendix-prefix-cache-reasoning-stripping|Appendix: prefix-cache hits after reasoning stripping]]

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

## 11. [[wiki/11-appendix-needle-retention|Appendix: ContextBench Tasks, Context Pressure, Method Skills and Configurations]]

**In one sentence:** The appendix defines the four ContextBench tasks (Needle Retention, Sudoku Sketchpad, KV Store, Log Triage), shows how far each level pushes total input past a 32K context limit, gives sample operations, and lists the per-method skills and experimental settings (GPT-5.4, 32,768-token limit, 2,048 reserved for the response).

## Key points
- Table 3 lists four tasks: Needle Retention (~4K-token chunks with 2–8 needle lines and 140 filler lines), Sudoku Sketchpad (one move per turn on a 16×16 board), KV Store (batches of 100 SET operations with 24 GET queries of random 24-word values), and Log Triage (batches of 14–54 log lines with 24 lookup/count queries).
- All metrics are computed from the agent's context; answers held only in files are not credited. Needle Retention is graded on needle lines retained verbatim in the final context, and asks for no output.
- Context pressure = total input / 32,768 (o200k tokens), where total input counts every message the environment pushes, including the task instruction and, for Sudoku, the board once per move. Levels span 0.25× to 16×.
- Level values per task: Needle Retention 4, 24, 60, 192 chunks (and 8, 48, 96, 224); Sudoku 4, 15, 60, 150 moves (and 8, 30, 100); KV Store 130, 520, 2k, 8k records (and 260, 1k, 4k, 16k); Log Triage 160, 640, 3200 log lines (and 320, 1600, 12800).
- Each method gets a skill that explains how to manage context with its harness tools (commands, timing, verification, failure modes), written at a level of detail comparable to the CLM skill, inserted at the same position relative to the task instruction, and released with the benchmark.
- Baseline configurations: summary harness uses Codex summarization prompts and compacts at 75% of budget; Self-Compact asks every two turns whether to compress once context exceeds 37% of budget; RLM and ACM run released code; MEM1 is a re-implementation of its inference loop.
- CLM receives its editing reminder 2,048 tokens before the budget; the base harness has no trigger. Budgets use the o200k tokenizer and all methods use the same base LM.
- Footnote 4: context-length awareness in existing LMs degrades at long context lengths, and simple environmental hints substantially improve estimation, so they are used as a temporary augmentation.

---

## 12. [[wiki/12-appendix-summary-baseline-mechanism|Appendix: Summary Baseline Mechanism and Experimental Setups]]

**In one sentence:** This appendix page shows how the Summary and Base methods are instructed in the KV Store task (Table 4), then lists the detailed setups (models, budgets, turn limits, scoring) for TerminalBench 2.1, TBLite, BrowseComp-Plus, math optimization, EdgeBench-10, Software World, in-context steering, in-context evolution and RL.

## Key points
- The Summary method compacts at three quarters of the budget (about 24.6K of 32,768 tokens): everything except the system prompt and the task message is replaced by one message; it also copies each SET-BATCH to its own file and writes the summary "as a pointer, not an inventory".
- The Base method keeps every operation in context for the rest of the run; "there is no command, tool or edit that takes it back out", and on a SET-BATCH it runs one command and does not copy batches to disk.
- Success check differs: Summary confirms the store when `grep -c` returns 100; Base expects the `[context: ~N/M tokens]` readout to rise by the batch size and almost nothing else.
- TerminalBench 2.1 uses 89 tasks, Qwen3.6-27B and Qwen3.5-9B with vLLM, up to 4,096 generated tokens per call, a 32,000-token budget, 64 turns, 180 s per shell command and four times each task's default time limit.
- BrowseComp-Plus uses all 830 questions, a 23,560-token budget and 100 turns; CLM's editing turns do not count toward turns, and on budget overflow CLM rolls back the last turn and retries up to six times.
- EdgeBench-10 uses 10 of 48 runnable tasks, three seeds, 12-hour runs without network, a 32,000-token budget with up to 50 rollbacks; the 128K results use a 128,000-token budget; cost is prefix-reuse FLOPs.
- In-context steering appends instructions (compact above 16K/24K/32K, compress only at subtask boundaries, back up before every edit) to BrowseComp-Plus questions with Claude 4.6 Sonnet and compares against a no-instruction control.
- RL trains Qwen3.5-9B with GRPO on 3,040 OpenResearcher prompts for 70 steps, 8 prompts x 32 rollouts per step, learning rate 1e-6, KL coefficient 0.01.

---

## 13. [[wiki/13-appendix-experiment-setup|Appendix: Experiment Setup and Supplementary Results]]

**In one sentence:** The appendix gives the training and evaluation settings for CLM versus the summary harness (28K budget, 80 vs 100 turns, binary judge reward, CLM-only efficiency bonus), and shows that CLM's gains grow with model size (Qwen3.6-27B edits its context more often than Qwen3.5-9B) while CLM stays on the Pareto frontier.

## Key points
- Each turn generates up to 4,096 tokens. CLM uses a 28K context budget with a 2,048-token reserve and up to 80 turns (editing turns are not counted); the summary harness compacts at 28,672 tokens and runs up to 100 turns.
- The task reward is binary, given by GPT-5.4-nano with the DeepSearchQA rubric.
- CLM gets extra training signal: the efficiency advantage from Section 4.2 with weight 0.25 on context-management tokens, plus penalties for failed tool calls and malformed outputs. The summary harness is trained with the task reward alone.
- Training uses 16 H200 GPUs for the policy and 48 for rollout generation.
- The checkpoint is chosen by highest accuracy on 500 held-out OpenResearcher questions (ties within one standard error go to the earlier checkpoint), then evaluated on all 830 BrowseComp-Plus questions with the same judge.
- With Qwen3.5-9B, CLM reaches 39.9% on BrowseComp-Plus versus 37.7% for the summary harness. With Qwen3.6-27B, CLM reaches the highest BrowseComp-Plus accuracy (59.4%) and lies on the Pareto frontier of all three benchmarks.
- The smaller model edits less: on TerminalBench 2.1, Qwen3.5-9B edits 1.4 times per task on average (no edit in half of tasks) versus 2.6 for Qwen3.6-27B.
- Median peak context is correspondingly higher for Qwen3.5-9B: 30.2K tokens of the 32K limit, versus 17.6K for Qwen3.6-27B.

---

## 14. [[wiki/14-appendix-heilbronn-triangle-results|Appendix: Min. triangle area results (garbled chart extract)]]

**In one sentence:** This chunk is a garbled text extraction of a chart panel titled "Min. triangle area", so it carries only scattered axis labels and numbers and no readable argument.

## Key points
- The chunk is a figure extraction, not prose: it contains no sentences, only overlapping chart labels and tick values.
- The panel title is "Min. triangle area", with a nearby label "Best score so far" and the marker "(min/max)".
- A second panel appears to be about "Sum of radii (far ↑)", with the marker "(↑)" meaning higher is better.
- Bounds are labelled "C5 bound (↓)" and "C55 bound (↓)", where "(↓)" means lower is better.
- Numbers that appear, with duplicates caused by overlapping text: 0.06, 0.3815, 0.3810, 0.6, 0.04, 0.0775, 0.02, 0.035, 2.6, 22 and 1.
- Which number belongs to which curve, method or axis cannot be recovered, so no result can be stated reliably.

---

## 15. [[wiki/15-appendix-circle-packing-sum-of-radii|Appendix: Sum-of-radii results (Figure 18)]]

**In one sentence:** This chunk is mostly garbled axis text from Figure 18 (best-so-far score versus scored attempts on four open optimization problems with Claude 4.6 Sonnet at a 32K context limit), plus a short trailing passage comparing CLM, CLM with subagents and summarization at 128K.

## Key points
- The chunk is largely OCR debris from a four-panel figure; the plotted curves cannot be recovered from it.
- Figure 18 plots best-so-far score against evaluator-scored attempts on four open optimization problems.
- All runs use Claude 4.6 Sonnet with a 32K context limit and stop after 100 attempts or five hours.
- Lines show the best score so far, dots show individual scored candidates, and insets show the final-score range.
- Panels: (a) Circle packing (↑), (b) Min-max/min-dist (↑), (c) Erdős min-overlap (↓), (d) Heilbronn triangle (↑). The arrows show whether higher or lower is better.
- Surviving tick labels include 0, 50, 100 on the attempts axis, and values such as 0.0770, 0.030, 0.02, 0.01 and 0.00; they are not tied to specific curves.
- A trailing fragment (from a different passage) says two runs with subagents end within 0.4 points of each other (44.2 and 44.6).
- At 128K, CLM with subagents reaches 50.2, versus 47.3 for CLM and 47.8 for summarization, using 219, 142 and 222 prefix-reuse PFLOPs per trial.

---

## 16. [[wiki/16-appendix-subagent-comparison-qwen|Appendix: Base / Summary / CLM / CLM-subagents on Qwen3.6-27B]]

**In one sentence:** On EdgeBench-10 with a 128K budget, context-managed harnesses lift Qwen3.6-27B from a 32.4 base score to about 47–50, and evolved context-management skills raise ContextBench accuracy sharply (e.g. Log Triage 0.0% → 100.0%).

## Key points
- Figure 19 (EdgeBench-10, single-repository optimization, 128K context budget, Qwen3.6-27B, ten tasks, three seeds) compares Base, Summary, CLM and CLMs (subagents) on score against wall-clock hours and against compute.
- The base harness scores 32.4 using 14 PF mean compute per trial (PF = prefix-reuse PFLOPs).
- The other end labels read 47.3 | 142 PF, 47.8 | 222 PF and 50.2 | 219 PF; the y-axis "best score so far" runs up to 50.
- In assisted evolution (Qwen3.6-27B agent, Claude Fable 5.1 proposer, no initial context-management instruction), development accuracy rises from 97.6% to 100.0% on Needle Retention, 45.3% to 65.8% on Sudoku Sketchpad, 22.3% to 83.8% on KV Store and 0.0% to 100.0% on Log Triage.
- On the held-out test split, the selected KV Store skill raises accuracy from 38.3% to 74.2%.
- In self-evolution (Opus 5 as agent and proposer), Opus 5 starts between 94% and 100% accuracy; evolved skills either cut cost at the same or higher accuracy or raise accuracy further.
- Figure 21 shows accuracy and compute on BrowseComp-Plus during RL training for CLM and the summary harness, each with and without the FLOPs reward (the chunk is cut off here).

---

## 17. [[wiki/17-appendix-accuracy-tables|Appendix: RL Training Curves and Context Length Awareness]]

**In one sentence:** The appendix shows RL training curves for Qwen3.5-9B on BrowseComp-Plus (Figure 21) and a diagnostic (Figure 22) showing that existing LMs estimate their own context length poorly at long lengths, though token-count hints help substantially.

## Key points
- Figure 21 reports RL training of Qwen3.5-9B on OpenResearcher, evaluated on BrowseComp-Plus with a 32K context limit, through training step 70.
- Figure 21(a) plots accuracy and prefix-reuse PFLOPs per question against training step; Figure 21(b) plots accuracy against compute, shaded light to dark by training step. (The chunk contains only garbled axis fragments, so the curve values are not recoverable.)
- Context length awareness is defined as the ability to estimate how much of the context budget has been consumed and to decide when context editing or offloading is needed.
- Without such awareness, agents may rely on frequent external system interventions, which can leave stale or redundant information in future turns after context editing.
- In the diagnostic, models are given prompts of varying lengths and asked to estimate the number of tokens in the current context; in the longer-context regime they tend to predict recurring bucketed values such as 6.2K, 9.8K, or 10.4K tokens.
- Claude-4.6-Sonnet tends to underestimate context length, while GPT-5.4 achieves the strongest alignment between estimated and actual token counts among the three models.
- Token-count hints improve estimation, and hints closer to the estimation point are more effective.
- Conclusion: existing LMs have limited context-length awareness at long lengths, and future CLM training may incorporate such signals.

---

## The argument in five moves

1. Existing harnesses only let a model take human-defined context actions (append, summarize), and they fail even on simple ContextBench tasks (pages 1–2).
2. CLMs fix this by making context an editable file the model controls, so `c_{t+1} = f_CLM(c_t)` instead of append-only (pages 1–2).
3. Cost is judged by prefix-reuse FLOPs, and Suffix Cache Reuse makes edited contexts cheap to serve; CLMs can learn strategies in context (skills) or in weights (RL) (pages 3, 9, 10).
4. Tested on open discovery tasks from math optimization to 24-hour repository swarms, CLMs beat summary and Codex-style harnesses on accuracy and compute (pages 4–6, 13–16).
5. RL post-training of a small CLM matches the trained summary harness at lower compute, and diagnostics show models misjudge their own context length (pages 7, 17).
6. The paper positions CLMs against related work and concedes limitations, with appendices giving the task and setup details (pages 8, 9, 11–13).
