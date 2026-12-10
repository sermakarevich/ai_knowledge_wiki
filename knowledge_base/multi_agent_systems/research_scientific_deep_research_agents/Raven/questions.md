---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Raven: The Harness of Harnesses for Composable Agentic Intelligence

### Q1. What problem motivates Raven, and what is the basic unit it composes?
> [!tip]- Answer
> Raven answers two problems: hand-built harnesses do not scale as complexity grows, and a harness tied to one domain does not generalize. It treats each executable model–harness pair as a composable unit, coordinated by a Host Agent, with memory (EverOS) and Skill Forge for reuse. See [[wiki/01-raven-the-harness-of-harnesses-for|Overview]].

### Q2. Which native specialists and third-party agents does Raven join together, and how does the Host Agent represent dependencies?
> [!tip]- Answer
> Native specialists are Raven-Research, Raven-Code, Raven-Design and Raven-Oncall; third-party ones include Claude Code, Codex, Hermes Agent and OpenClaw, joined through execution adapters and a registry. The Host Agent plans a DAG whose nodes are agent calls and whose edges are artifact dependencies. The runtime checks the plan before dispatch. See [[wiki/02-1-introduction-advances-in-large-language|Introduction]].

### Q3. Theorem 1 bounds the success probability of a composed plan. What is the bound, and why is it notable?
> [!tip]- Answer
> For a valid plan, the conditional success probability is at least 1 minus the sum of per-step error bounds (nodes and handoffs). No independence assumption is needed, so correlated errors are allowed. Compatibility of the plan (enabling, preservation, terminal correctness) is what makes it hold. See [[wiki/03-at-a-source-v-uses-only|Contracts and Reliability]].

### Q4. The theory says composition can solve tasks that no single agent solves reliably. What condition defines that new-capability set, and what does the two-bit parity example show?
> [!tip]- Answer
> If the host's planning success and error envelope give (1−ηH)(1−ϵ̄) ≥ 1−δ and this exceeds every individual agent's success probability, the task is in the new-capability set. In the parity example the composition succeeds with probability 1 while each single agent achieves at most 1/2. See [[wiki/03-at-a-source-v-uses-only|Contracts and Reliability]].

### Q5. What are the five groups of admission checks, and what happens when a graph fails one?
> [!tip]- Answer
> The checks cover format, graph structure, agent capability, agent status and environment, and stop at the first failure. A rejected graph returns the first error plus a pointer to the guide, which costs a host turn but never starts a partial execution. See [[wiki/04-for-a-grammar-with-bounded-expanded|Graph planning and admission]].

### Q6. When a node fails the independent judge, what three options does the Host Agent have, and how does continuation differ between stateful and stateless agents?
> [!tip]- Answer
> The host can continue with a message, abandon the node (dependents are skipped) or replan under a new linked run. A stateful agent gets only the new message; a stateless one gets its original prompt, previous result and the message. No decision before the deadline fails the node. See [[wiki/05-b-host-side-interventions-rendered-prompt-contin|Host interventions]].

### Q7. How does shared group memory reach a dispatched worker, and how are shared experience and verdicts chosen?
> [!tip]- Answer
> At dispatch the host prefetches the top-k shared experience by query relevance and merges in the most recent verdicts by recency, fences them and appends them to the worker's input. Recency means recent feedback arrives even when it is dissimilar to the new task. Group memory is off by default and its effect is not evaluated. See [[wiki/06-here-the-positive-integer-kgroup-is|Shared group memory]].

### Q8. How does the Harness Gene Bank decide which candidate harnesses to keep?
> [!tip]- Answer
> It stores one elite harness per (edit category, failure diagnosis) cell and picks the best stored harness as parent. A candidate must pass screening (valid log, activation, paired improvement test with cutoff 1.96 on a sampled training subset) and then full-training evaluation. A cell is replaced only if empty or the incumbent is strictly weaker. See [[wiki/07-semantic-archive-to-support-reuse-across|Gated harness screening]].

### Q9. In EverOS retrieval, what is the difference between the role of RRF and the calibrated score, and how are episodes grouped into scenes?
> [!tip]- Answer
> RRF over BM25 and dense lists decides the order of episode expansion, while a separate logistic-calibrated score determines final relevance. Scenes are formed by joining an episode to the most similar recent scene if similarity reaches a threshold within a time window; otherwise a new scene starts. See [[wiki/08-assignment-combines-semantic-similarity-with-tem|Memory and retrieval]].

### Q10. Describe how Skill Forge selects skills to inject into an agent, and why selection does not imply improvement.
> [!tip]- Answer
> It queries local, memory and SkillHub sources, fuses hits by name with reciprocal-rank weights, filters, then an LLM gate picks a small set. Recording an injected skill establishes only selection; resource availability, execution, skill confidence and real task improvement are separate quantities. See [[wiki/09-query-sources-and-budgets-let-xin|Skill selection and evolution]].

### Q11. How is MAOB built so the benchmark has a clear target, and what does it show about planning difficulty?
> [!tip]- Answer
> The reference DAG is fixed first (authored with Claude Opus 5) and the request is generated backward from it, with a leakage filter. It has 140 tasks and four separate metrics. Edge F1 is lower than Node F1 for every system, so predicting dependencies is the harder part; Raven wins all four metrics under both backbones. See [[wiki/10-reference-guided-construction-maob-specifies-the|MAOB]].

### Q12. How strong are Raven-Research's gains, and how statistically solid are they?
> [!tip]- Answer
> It has the top pooled accuracy on all three shared backbones, by 6.6, 3.3 and 7.6 points, at comparable cost. Exact McNemar tests give p < 0.02 in five of six comparisons; the exception is +3.3 points on Qwen3.5-397B-A17B (p = 0.21). Raven-Code gains are smaller on SWE-bench but large on repository migration. See [[wiki/11-consistent-accuracy-gains-across-backbones-raven|Research, Code, Design results]].

### Q13. What did Raven-Oncall achieve on the 17-task AI4S benchmark versus Claude Code, and what ablation shows that skill catalog quality matters?
> [!tip]- Answer
> Raven-Oncall with Claude Opus 5 solved 14 tasks (82.35%) against 11 (64.71%), at $5.10 versus $13.60 per case and 6.1M versus 16.3M tokens. For skills, an off-the-shelf retriever or a raw crawl cut gains sharply, so curation and a tuned retriever matter. See [[wiki/12-entries-provide-product-level-reference-scores-w|Oncall and skill retrieval]].

### Q14. Related work names four research lines that Raven combines. What are they, and what boundaries does Raven keep between them?
> [!tip]- Answer
> They are multi-agent orchestration, harness self-evolution, long-term memory and skill acquisition. Raven keeps memory records separate from graph edges, skill selection separate from tool permission, and harness updates separate from host routing. Future work is an All-Domain Collaboration Network linked by A2A. See [[wiki/13-multi-agent-collaboration-can-be-organized-aroun|Related work]].

### Q15. Which formal-methods ideas does the paper's bibliography and appendix notation rely on, and what makes the ledger safe to reason about?
> [!tip]- Answer
> The work cites Hoare's axiomatic basis, assume-guarantee verification and local reasoning. The ledger is a finite map whose existing records are immutable, and every transition keeps the task reference unchanged, so contracts can be checked against a stable record. See [[wiki/14-20-c-a-r-hoare-an|References and notation]].

### Q16. Why does Proposition 2 limit blind search, and why must Lemma 2 condition on earlier success?
> [!tip]- Answer
> Proposition 2 says an algorithm with fewer queries than positive targets leaves some target with success at most n_qry/N_pos, even with a host plus workers sharing the queries. Lemma 2 needs conditioning on prior correctness because without it, a fair-bit example gives each step 1/2 failure yet zero joint success. See [[wiki/15-e-u-v-put-yu|Serial execution and workflow reliability]].

### Q17. How do node, edge, cost and error counts grow for sequence and parallel composition in compiled plans?
> [!tip]- Answer
> Sequence adds the parts plus one handoff. Parallel adds two nodes (fork and join) and four handoffs. These sums give a bounded-family coverage result (Corollary 3), but only if the contract realizations hold for every invocation law in the compiled graph. See [[wiki/16-resource-and-error-recurrences-to-account|Recurrences]].

### Q18. Evaluation: a team wants to cite Raven-Research's BrowseComp score as proof it beats other systems. Based on the grading and cost appendix, what would you recommend?
> [!tip]- Answer
> Treat it as suggestive, not conclusive. The comparison is observational (different turn and time limits, context policies), each system answered once, the questions were used during development, benchmark copies were not blocked, and cost bases differ across systems. LLM-judge regrading moved accuracy about 1.3 points, so small gaps are fragile. See [[wiki/17-grading-tokens-and-cost-an-llm|Grading caveats]].

