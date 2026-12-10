> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# CLMs vs Codex-Style Summarization (Figure 6)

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

## Figure 6 caption
CLMs outperform the Codex-style summary harness on long-horizon repository optimization.
- (a) EdgeBench-10 with a 32K context budget. Curves show best-of-three scores over 12 hours for Qwen3.6-27B and Claude 4.6 Sonnet. End labels show final scores and, for Qwen3.6-27B, mean compute per trial (PF = prefix-reuse PFLOPs).
- (b) Software World with GPT-5.6-Sol and a 272K context budget. Six agents jointly optimize interdependent repositories and are evaluated on four unseen downstream packages. The right panel shows geometric-mean speedup over 17 evaluation tasks.

## Comparison with a specialized evolutionary workflow
The baseline replaces its proposer with a Mini-SWE-Agent that can interact with the environment before each submission. For CLM, the same base harness is used with a minimal Bash interface, and the evolutionary algorithm is given as in-context guidance, "leaving planning and context management to the agent." Using Claude 4.6 Sonnet and the same evaluator, CLM achieves the highest best-of-run score on all four problems. The paper's conclusion: "a general agent with direct context control can outperform a specialized evolutionary workflow with less fixed orchestration."

## Single-repository optimization (EdgeBench-10)
Agents optimize a repository for up to 12 hours with verifier feedback; the best score over three seeds per task is reported. Figure 6 compares the base harness, Codex-style summarization, CLM, and CLMs with up to five concurrent subagents under a 32K context budget.

| Model | Method | Score | Compute (prefix-reuse PFLOPs/trial) |
|---|---|---|---|
| Qwen3.6-27B | Summarization | 42.3 | 437 |
| Qwen3.6-27B | CLM | 44.6 | 179 |
| Qwen3.6-27B | CLM + subagents | 44.2 | 181 |
| Claude 4.6 Sonnet | Summarization | 42.3 | not given |
| Claude 4.6 Sonnet | CLM | 51.0 | not given |
| Claude 4.6 Sonnet | CLM + subagents | 50.4 | not given |

"We find that subagents provide little additional benefit on this single-repository benchmark."

## Multi-repository optimization with agent swarms (Software World)
Six agents jointly optimize interdependent Python repositories and are evaluated on four unseen downstream packages (Figure 6b, left). This is an extrinsic test of whether improvements transfer beyond the repositories the agents directly observe. Compared with a summary-based agent swarm at the same spend, CLM achieves 65% greater downstream speedup over the initial releases (Figure 6b, right). Setup and scoring details are in Appendix E.

## 5.2 Learning better context-management strategies, in context or in weights
CLMs make context management an intrinsic model behavior that can be learned like other skills. This section covers in-context learning and reinforcement learning results.

### Steering context management by talking to CLMs
Users steer CLMs through natural-language instructions. Three behaviors are shown, each induced by a single sentence appended to the task prompt:
1. Triggering compaction at a specified context length ("Compact to 4k tokens once you reach Y tokens.").
2. Compacting around semantic sub-question boundaries ("Compact at sub-question boundaries.").
3. Backing up the context before compaction ("Back up on disk before you compact.").

The agent adapts its policy with no change to harness or model parameters (Figure 7; exact prompts in Appendix E). Figure 7 values legible in the chunk (extraction is garbled, so the mapping to panels is partial): 30.9k, 23.6k and 16.0k first-compaction sizes; 0.77, 0.88 and 0.40/0.34 within 2 turns; backup rates 0.68 vs 0.00 and +0.09.

### Evolving context management via textual evolution
The in-context evolution loop from Section 4.2 is applied to ContextBench with a 32K context budget.
- **Assisted evolution:** Qwen3.6-27B starts with no context-management instruction; Claude Fable 5.1 is the skill proposer.
- **Self-evolution:** Opus 5 serves as both agent and proposer.

Figure 8 (KV Store from ContextBench): both settings improve over their initialization and expand the performance–cost Pareto frontier, with evolved skills that can strictly dominate the starting point. Additional results are in Appendix F.

**Covers:** Figure 6 caption; Section 5.1 (evolutionary-workflow comparison, EdgeBench-10, Software World); Section 5.2 start (Figures 7 and 8)
