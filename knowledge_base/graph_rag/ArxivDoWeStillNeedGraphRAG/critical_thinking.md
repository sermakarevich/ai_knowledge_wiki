> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: Do We Still Need GraphRAG? Benchmarking RAG and GraphRAG for Agentic Search Systems

## Claims vs. evidence

- Claim: agentic search lets cheap dense RAG match costly GraphRAG. Evidence: only partial. Single-shot multi-hop gap averages +27.23 for GraphRAG; structured agentic search cuts it to +26.59 absolute, or 32.3% relative to the second-best graph variant — a real narrowing, not closure.
- Claim: dense RAG suffices for general QA. Evidence: strong. Single-shot graph gain is only +0.47 on NQ/PopQA/TriviaQA; dense wins outright on NQ under RL (46.35 vs 42.12) and beats LinearRAG/RAPTOR on TriviaQA training-free.
- Claim: RL especially closes the gap. Evidence: mixed. Search-R1/Graph-R1 improve over naive training-free baselines, but training-free GraphSearch often still beats both RL variants (e.g. GraphSearch-Dense 58.27 NQ vs Search-R1-7B 46.35), so workflow design dominates training.
- Claim: graphs remain best for complex multi-hop. Evidence: strong and consistent. HippoRAG2 ranks #1 multi-hop under Search-o1 and GraphSearch (e.g. 65.56 2Wiki, 79.88 2Wiki under GraphSearch); graph backends take best/second-best across agents.
- Claim: graphs are more stable. Evidence: credible but thin. At comparable depths graphs show higher recall (83.50 vs 81.67 HotpotQA) and much lower Contain-EM variance (±0.18 vs ±0.95), yet this rests on one table with few repeats.
- Claim: fair, full-set, cost-aware benchmark. Evidence: mostly delivered — matched backbones/budgets, full test/dev sets, Table 8 offline costs — but online token/latency per agent turn is under-reported.
- Scale effect claim: larger LLMs need graphs less. Evidence: directional but small training-free (gap 7.80→7.19 from 7B to 32B) and larger under RL (14.70→9.75 from 3B to 7B), consistent with reasoning substituting for structure.
- Search-o1 caveat: generic on-demand multi-turn retrieval alone is unreliable — dense Search-o1 drops on several sets (e.g. NQ 39.3 single-shot vs 36.53 F1) — so only structured decomposition reliably helps dense.

## Genuinely new vs. repackaged

- New: the reframing itself — dense RAG = no explicit structure, GraphRAG = explicit relational bias, agentic search = implicit structure via interaction — and testing all six backends behind one ReAct-style `<think>/<search>/<information>/<answer>` interface.
- New: the controlled comparison matrix — Search-o1 vs GraphSearch vs Search-R1 vs Graph-R1 crossed with Dense, GraphRAG, RAPTOR, HippoRAG2, HyperGraphRAG, LinearRAG — with identical GRPO correctness+format rewards so differences isolate policy × infrastructure.
- Repackaged: no new retriever, agent, or RL algorithm. Search-o1 reasoning-refinement, GraphSearch decompose-verify-retrieve, Search-R1/Graph-R1 multi-turn masking, GRPO, and all five graph builders are reused off the shelf.
- Repackaged: datasets (NQ, PopQA, TriviaQA, HotpotQA, Musique, 2Wiki), 2018 Wikipedia dump, Contain-EM/F1, Qwen2.5 family — standard FlashRAG plumbing.
- Value is therefore synthesis, not invention: it quantifies redistribution of structure from offline graph construction to online interaction rather than proving replacement.

## Weaknesses and blind spots

- Corpus generality: Wikipedia 2018 QA only. No enterprise, code, tabular, temporal, noisy, or adversarial corpora where graph costs/benefits differ sharply.
- Metric tension: Contain-EM rewards the headline gap, but Table 7 F1 tells a stranger story — GraphSearch collapses to ~5–14 F1 while Search-o1 holds ~36–59 — suggesting verbosity, answer-extraction, or `\boxed{}` formatting confounds that the digest never resolves.
- Odd gap arithmetic: +27.23 → +26.59 absolute is a ~2% drop, yet the paper claims 32.3% reduction relative to second-best variant; selective baselining inflates perceived progress.
- RL scope: GRPO trained on only 5,000 HotpotQA+NQ samples, 3 epochs, max 5 turns, top-k 5. Gains may reflect in-distribution memorization; Musique stays catastrophically low for dense (12–13 Contain-EM) even after RL.
- Backbone monoculture: Qwen2.5-3B/7B/32B only, plus GPT-4o-mini for graph construction. Whether larger backbones shrinking the gap (14.70→9.75 RL, 7.80→7.19 training-free) generalizes to other families is untested.
- Cost accounting incomplete: Table 8 shows offline pain well (GraphRAG $13.19/1M tokens, 22k-token contexts; RAPTOR 8.4s retrieval) but omits online multi-turn token/latency per query, which decides production viability.
- No failure analysis: single Laleli Mosque/Esma Sultan case study is illustrative, not systematic; no breakdown by hop depth, entity popularity, decomposition error, or verification false-positive rate.
- Missing ablations: top-k fixed at 5, turns capped at 5, one GRPO reward shape; sensitivity to chunking, embedder, verification threshold, and alternative RL algorithms beyond the brief GRPO-vs-rest Figure 4 is absent.
- Statistical fragility: variance is reported for only two backends on two datasets; most leaderboard deltas lack confidence intervals, so small general-QA differences (+0.47, ±1–2 F1) may be noise.
- Production gap: no streaming updates, access control, multi-tenant isolation, or graph-refresh cost — all decisive for a data platform — and no unanswerable or contradictory-evidence tests.

## Applicability

- General QA / factoid workloads: skip graphs. Dense RAG plus a decomposition-verification agent matches or beats graphs at a fraction of build cost.
- Complex multi-hop / entity-centric reasoning: keep graphs, prefer lightweight entity graphs. HippoRAG2 dominates HotpotQA/PopQA/2Wiki under both training-free and RL control; LinearRAG is the $0-build alternative (0.68h/1M, no API cost) worth testing first.
- Agent design beats training: invest in query decomposition (`{q1..qi}`), logic drafting, and evidence verification before RL fine-tuning; prompt-structured GraphSearch beat GRPO agents in this study.
- **Relevance to my work**
  - AI/ML engineering: adopt the paper's evaluation discipline — fixed backbone, fixed top-k/turns, full test sets, plus offline $/hour and online latency/tokens, Contain-EM *and* F1 — for any retriever bake-off.
  - Agentic systems: default to GraphSearch-style decompose → search → verify → expand loop with Knowledge Refinement compression; reserve RL (GRPO on correctness+format) for narrow distributions where prompt control plateaus.
  - Elisity data platform: tier retrieval by query complexity — dense + agent for single-hop operational lookups, entity-graph (HippoRAG2-style or cheap LinearRAG-style Tri-Graph) for multi-hop asset/policy/incident joins; amortize graph builds only where multi-hop queries recur.

## What this changes

- Kills the naive "agents make graphs obsolete" narrative: implicit interaction structure compensates only partially; explicit entity relations still win where evidence must be aggregated across hops.
- Reframes the buy decision as placement of structure: pay offline (graph build, huge contexts, $3–13/1M) versus pay online (more turns, refinement, verification) — with stability favoring offline when amortized.
- Elevates workflow over weights: a well-decomposed training-free pipeline outperformed RL-tuned agents, so roadmap priority is control flow and verification, not immediate RL training.
- Narrows the graph shortlist to entity-centric and cheap hierarchical variants; heavyweight community-summarization GraphRAG looks unjustifiable for QA-style tasks given 22k-token contexts.
- Suggests a routing architecture rather than a single winner: classify query hop-depth first, then dispatch to dense-agent or graph-agent paths with separate budgets and stability SLOs.
- Opens a concrete RL agenda: GRPO already beats rival RL variants on both backends, so future work should train decomposition and verification policies explicitly instead of generic think-then-search.

## Verdict

- Useful as a decision benchmark, weak as a theory of structure; trust the ranking (graphs for multi-hop, dense+agents for general) but discount the exact gap percentages until replicated outside Wikipedia/Qwen/Contain-EM.
- Practical takeaway: do not rebuild everything as a knowledge graph, but do not delete the graph path either — route by complexity and measure stability, not just accuracy.
- Next step is a small, cheap replication: dense vs LinearRAG vs HippoRAG2 under a GraphSearch-like agent on our own multi-hop slice with full cost accounting before any platform commitment.
- Call: **trial**
