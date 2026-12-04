---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Context Language Models

### Q1. What is the core difference between a standard LM's context update and a CLM's, and how is it implemented?

> [!tip]- Answer
> A standard LM only appends: c_{t+1} = c_t ⊕ f(c_t). A CLM makes context an artifact the model controls: c_{t+1} = f_CLM(c_t). It is implemented by mirroring the live context as an editable file that the model changes with Bash, with edits synced immediately to the next turn. See [[wiki/01-overview-and-clm-idea|Overview]].

### Q2. Why do existing harnesses fail on ContextBench, and what are its four tasks?

> [!tip]- Answer
> Harnesses allow only human-defined context actions, so summaries can lose or hallucinate information, some methods must regenerate whole state per edit, and coding tools can offload but not evict data. ContextBench's four tasks are Needle Retention, Sudoku Sketchpad, KV Store and Log Triage, run at a 32K limit with pressure up to 24×. See [[wiki/02-clm-design-and-context-file|CLM design]].

### Q3. What do prefix-reuse FLOPs count, and how does Suffix Cache Reuse (SCR) differ from standard prefix caching after a mid-context edit?

> [!tip]- Answer
> Prefix-reuse FLOPs count prefilling of tokens from the first prefix mismatch onward plus decoding of new output tokens. After an edit replacing B with B′, standard caching re-prefills B′ and the suffix C, while SCR reuses the cached states of surviving tokens and re-prefills only B′. See [[wiki/03-compute-accounting-prefix-reuse|Compute accounting]].

### Q4. What are the three kinds of open discovery testbeds, and how do their horizons grow?

> [!tip]- Answer
> They are mathematical optimization (four AlphaEvolve/OpenEvolve problems), single-repository optimization (EdgeBench-10, up to 12 hours), and multi-repository agent swarms (six repositories, over 24 hours). Math tasks are compared with OpenEvolve; search tools are exposed as in-context skills under a "less-is-more" principle. See [[wiki/04-open-discovery-long-horizon-tasks|Open discovery]].

### Q5. What are the two panels of the best-score/held-out-speedup figure, and what can reliably be said about it?

> [!tip]- Answer
> Panel (a) is EdgeBench-10 single-repository optimization and panel (b) is Software World multi-repository optimization, plotting "Best score so far" and "Held-out speedup" against a Base reference. The extracted text is garbled, so individual values cannot be tied to curves; upstream HTTP libraries are marked † and downstream consumers are held out. See [[wiki/05-results-best-score-and-speedup|Results figure]].

### Q6. How do CLMs compare with Codex-style summarization on EdgeBench-10 and Software World?

> [!tip]- Answer
> On EdgeBench-10 (Qwen3.6-27B) CLM scores 44.6 at 179 PFLOPs versus 42.3 at 437 for summarization; subagents add little (44.2). In the six-agent Software World swarm at equal spend, CLM gives 65% greater downstream speedup. See [[wiki/06-clm-vs-codex-style-summary|CLM vs summary]].

### Q7. Evaluation: After RL, Qwen3.5-9B's CLM matches the trained summary harness on BrowseComp-Plus. Would you pick a CLM over a summary harness for a small model, and why?

> [!tip]- Answer
> Probably yes, with caveats. After RL the CLM reached 42.5% vs 42.1% at lower cost (1.34 vs 2.19 PFLOPs per question), but before RL it was worse (28.8% vs 34.7%) because small models manage context poorly. So adopt a CLM for small models only if you can afford RL training; zero-shot, a larger model is safer. Also weigh the prompt-injection risk of model-editable context. See [[wiki/07-reinforcement-learning-for-clms|RL for CLMs]].

### Q8. How does the paper's related work distinguish CLMs from harness-scheduled, constrained-action and RLM approaches?

> [!tip]- Answer
> Harness-scheduled systems compact on a fixed schedule; constrained-action systems let the model choose from predefined operations. RLMs externalize the input but keep live-context access read-only. CLMs give direct read–write access to live context via general-purpose tools, and RLMs and CLMs are complementary. See [[wiki/08-related-work|Related work]].

### Q9. How does SCR work in SGLang, and why does it cap the number of relocated spans at K=6?

> [!tip]- Answer
> SCR diffs the new prompt against the previous one, relocates up to K surviving spans (largest first), re-rotates their rotary keys, and prefills only the edited span and new tokens; linear-attention layers snapshot recurrent state. Because reused states were computed under the pre-edit context it is an approximation, so capping K bounds compounding; gains saturated by K=6 with no observed degradation. See [[wiki/09-discussion-and-limitations|SCR]].

### Q10. On BrowseComp-Plus, where do SCR's extra reused tokens come from, and how much compute does prefix caching save in the illustrative turn?

> [!tip]- Answer
> SCR reuses 7.8% of prompt tokens beyond prefix hits: 5.3 points from stripped reasoning blocks and 2.5 from other edits. In the example turn, appending avoids 87% of compute, a mid-context edit 47%, and an edit at the start or no cache none (7.7× the append-only cost). See [[wiki/10-appendix-prefix-cache-reasoning-stripping|Prefix cache]].

### Q11. How is context pressure defined in ContextBench, and how do methods get their instructions?

> [!tip]- Answer
> Context pressure is total input pushed by the environment divided by the 32,768-token limit, spanning 0.25× to 16× levels. Each method gets a skill of comparable detail explaining its harness tools, inserted at the same position; the CLM gets an editing reminder 2,048 tokens before the budget. See [[wiki/11-appendix-needle-retention|ContextBench]].

### Q12. How do the Summary and Base methods differ in the KV Store task?

> [!tip]- Answer
> Summary compacts at three quarters of the budget (~24.6K tokens), replacing everything but the system prompt and task with one pointer-style summary and copying each SET-BATCH to disk. Base keeps every operation in context forever and has no way to take anything out. See [[wiki/12-appendix-summary-baseline-mechanism|Summary baseline]].

### Q13. What are the key settings and judging for the CLM vs summary RL comparison, and how does model size affect editing?

> [!tip]- Answer
> CLM uses a 28K budget with up to 80 turns; the summary harness compacts at 28,672 tokens with up to 100 turns; reward is binary, judged by GPT-5.4-nano. Qwen3.5-9B edits less than Qwen3.6-27B (1.4 vs 2.6 edits per TB2.1 task) and has a higher median peak context (30.2K vs 17.6K). See [[wiki/13-appendix-experiment-setup|Experiment setup]].

### Q14. What does the Heilbronn/"Min. triangle area" chart extract tell us?

> [!tip]- Answer
> Very little: it is garbled axis text with the panel title "Min. triangle area", "Best score so far", and bound labels C5 and C55 (↓ lower is better). Values like 0.3815 and 0.3810 appear but cannot be tied to curves, so no result can be stated. See [[wiki/14-appendix-heilbronn-triangle-results|Heilbronn]].

### Q15. What setup does Figure 18 use, and what happens at 128K on EdgeBench-10?

> [!tip]- Answer
> Figure 18 plots best-so-far score against scored attempts on four problems (circle packing, min-max/min-dist, Erdős min-overlap, Heilbronn triangle) with Claude 4.6 Sonnet at 32K, stopping after 100 attempts or five hours. At 128K, CLM with subagents gets 50.2 versus 47.3 for CLM and 47.8 for summarization. See [[wiki/15-appendix-circle-packing-sum-of-radii|Circle packing]].

### Q16. How much do context-management harnesses and evolved skills improve Qwen3.6-27B?

> [!tip]- Answer
> On EdgeBench-10 at 128K the base harness scores 32.4 versus about 47–50 for Summary, CLM and CLM subagents. Assisted evolution lifts ContextBench dev accuracy, e.g. Log Triage 0.0% to 100.0% and KV Store 22.3% to 83.8%; held-out KV Store goes from 38.3% to 74.2%. See [[wiki/16-appendix-subagent-comparison-qwen|Subagent comparison]].

### Q17. What does the context-length-awareness diagnostic show?

> [!tip]- Answer
> Existing LMs estimate their own context length poorly at long lengths, often predicting recurring bucketed values, and Claude-4.6-Sonnet tends to underestimate while GPT-5.4 aligns best. Token-count hints help, more so when placed closer to the estimation point, so future CLM training may include such signals. See [[wiki/17-appendix-accuracy-tables|Context awareness]].

