> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Context Management: Summary, Discard-All, and VeriMax Episodes
**In one sentence:** When the context budget is reached MaxSail either compresses the whole history into a structured account and resumes (`summary`), drops it entirely and restarts from the bare question (`discard-all`), or — under VeriMax — runs verification-guided episodes where a confidence scorer and trajectory auditor decide between an audited compact state and a fresh start.
## Key points
- In `summary`, reaching the context budget hands the entire history to an auxiliary model that compresses it into confirmed findings with sources, approaches already tried and how they ended, still-open questions, and intended next steps, then resumes search in a fresh context from the original question plus this account, a bounded number of times before forced finalization.
- In `discard-all`, reaching the context limit drops the history entirely and resumes from the bare question, so any gap between `discard-all` and `summary` measures what the compressed account contributes beyond a fresh start.
- In `verimax`, each episode runs under its configured within-episode context policy; after a candidate is produced a confidence scorer decides whether it meets the acceptance threshold, and if not, trajectory auditing supplies a compact search state (preserved findings, open issues, next objective) or directs a fresh start.
- VeriMax accepts a candidate only when its score `c ∈ [0, 100]` satisfies `c ≥ τ` for a fixed threshold `τ`; if `c < τ` and budget remains, a trajectory auditor creates the compact state for productive trajectories and triggers a fresh start for unproductive ones, repeated answers (stall guard), with the highest-scored candidate returned at budget exhaustion even if below threshold.
- Multi-agent search adds breadth inside one episode: a lead delegates angles `αₖ` with work orders `wₖ` to `K` researchers over clues `C = {1, ..., m}`, compiles reports into candidate set `A` and matrix `M ∈ {v, x, o}^{|A| × m}` (verified / contradicted / open), then per-candidate checkers close open cells before the lead decides under fixed disqualification and selection rules.
- MaxSail serves search and visit observations through a large-scale caching layer — per-node local cache seeded from a shared snapshot, local-disk latency for hits, live-web fetch with relay-fleet egress only for new requests, model-independent cache keys, and post-run merge-back — sustaining hundreds of concurrent trajectories per node with repeatable, drift-insulated comparisons.
- Evaluation uses MaxSail-35B-A3B (from Qwen3.6-35B-A3B, post-training only), MaxSail-4B/9B (from Qwen3.5-4B-Base / Qwen3.5-9B-Base, mid-training + SFT + RL), five benchmarks (BrowseComp, xBench-DeepSearch-2510, DeepSearchQA, HLE 2,158-question text-only subset, WideSearch 200 tasks split evenly English/Chinese), and AVG@8 with task accuracy, answer-level F1, and item-level F1, blocking Hugging Face access during evaluation.
---
## Summary vs. discard-all vs. VeriMax context handling
**Covers:** context-policy definitions preceding Table 1 (chunk pp. 14)

When the context budget is reached, the three policies differ only in what state is carried forward:

| Policy | Trigger | What is carried | Resume point |
|---|---|---|---|
| `summary` | context budget reached | entire history handed to an auxiliary model and compressed into a structured account: findings confirmed so far with sources, approaches already tried and how they ended, open questions, intended next steps | fresh context from the original question augmented with this account; repeatable a bounded number of times before forced finalization |
| `discard-all` | context limit reached | nothing — history dropped entirely | bare question |
| `verimax` | after each episode's candidate | configured within-episode context policy during the episode; then a confidence scorer tests the acceptance threshold, and trajectory auditing supplies a compact search state (preserved findings, open issues, next objective) for the next episode or directs a fresh start | original question, optionally augmented with audited state |

Verbatim logic:

> "This setting isolates the value of the carried state in `summary`: any gap between the two measures what the compressed account contributes beyond a fresh start."

> "it is feedback grounded in the audit, rather than a summary triggered by a full context window."

Table 1 (as described, not reproduced with values in chunk): "groups context management and verification-based scaling into three families. The mechanisms describe shared principles; representative systems may combine families or use different settings across tasks."

## VeriMax verification-guided loop (Figure 8 and §3.3.4)
**Covers:** Figure 8 + §3.3.4 (chunk p. 14–15)

![VeriMax verification-guided agentic search diagram, part 1](images/source-p15-1.png)

![VeriMax verification-guided agentic search diagram, part 2](images/source-p15-2.png)

![VeriMax verification-guided agentic search diagram, part 3](images/source-p15-3.png)

Figure caption (verbatim):

> "**Figure 8 |** VeriMax: verification-guided agentic search in the MaxSail harness. Search produces a candidate answer and an evidence-bearing trajectory. A confidence scorer checks the answer against the question and gathered evidence; the acceptance gate returns it when _c ≥ τ_. Otherwise, a trajectory auditor assesses evidence gaps and search direction. A compact search state — preserved findings, open issues, and the next objective — guides the next episode, which may instead start afresh. At the overall budget limit, the highest-scored candidate is returned."

Loop mechanics:

- Each episode starts from the original question, optionally augmented with an audited search state, and returns a candidate answer with its evidence-bearing trajectory.
- An auxiliary *confidence scorer* evaluates question + candidate + collected evidence, assigning `c ∈ [0, 100]`; the harness returns the answer when `c ≥ τ` (fixed acceptance threshold).
- If `c < τ` and budget remains, an auxiliary *trajectory auditor* checks unresolved constraints and evidence gaps: productive trajectories yield a compact state (preserved findings with sources, open issues, next objective) augmenting the next episode; unproductive trajectories, and repeated answers caught by a stall guard, trigger a fresh start.
- One operation is defined as a complete search episode producing a candidate; each sample has an operation budget plus a shared wall-clock budget across episodes.
- The scorer and auditor operate outside the search policy, leaving its weights unchanged; the loop applies to any policy that can complete an episode.

## Multi-agent search (§3.3.5)
**Covers:** §3.3.5 (chunk pp. 15–16)

VeriMax scales depth (each operation revisits the question with prior-audit feedback); multi-agent search adds breadth — independent investigations entering through different clues, compared before choosing — inside one episode with a *lead*, delegated *researchers*, and per-candidate *checkers*, all running the same search policy with the same Search and Visit tools. A question carries clues `C = {1, ..., m}`.

- **Planning and delegation.** After an initial look, the lead lists clues and writes research plan `P = {(αₖ, wₖ)}ₖ₌₁^[K]` delegating `[K]` angles to `[K]` researchers, one angle `αₖ` per researcher; researcher `k` starts in a fresh context with work order `wₖ`: full question, angle `αₖ`, clues `Cₖ ⊆ C` to attack, sources and strategies to use, and what to report (candidate answers with supporting/ruling-out evidence and sources).
- **Independent research.** Researchers investigate independently, each returning report `rₖ`; the lead may continue its own investigation, but the harness holds the phase open until all `K` reports arrive, ending with the lead's summary `s` and the full set `{rₖ}`.
- **Candidate-by-clue matrix.** An auxiliary model compiles `s` and `{rₖ}` into candidate set `A` and matrix `M ∈ {v, x, o}^{|A| × m}`, where `Mₐ,ⱼ` records whether clue `j` is verified, contradicted, or still open for candidate `a`; the open set is `O(a) = {j : Mₐ,ⱼ = o}`.
- **Candidate verification.** For every candidate with `O(a) ≠ ∅`, a fresh checker closes `O(a)` — for each open clue find a verifying or contradicting source given question, candidate, and existing reports; all checkers are awaited and findings update `M` to `M′`.
- **Decision.** Fixed rules: a candidate with an established contradiction `M′ₐ,ⱼ = x` for some `j` is disqualified unless another source shows the contradiction itself wrong; for single-answer questions a candidate with an open cell cannot be chosen while a rival has the same cell open, and between equally fitting candidates the plain, well-documented one is preferred; for set-answer questions the answer is every candidate whose clues are all verified.
- Each phase runs under its own wall-clock budget; when the decision phase exhausts it, forced finalization applies as in a single episode.

## Large-scale tool-result caching (§3.3.6)
**Covers:** §3.3.6 (chunk p. 16)

> "Agentic search rollout at scale is bounded less by model throughput than by the web: thousands of concurrent trajectories issue overlapping search queries and page fetches, and live endpoints answer slowly, rate-limit aggressively, and change under repeated measurement."

Caching design, verbatim mechanisms:

- Each compute node hosts a local cache service seeded from a shared snapshot of all previously fetched results; the bulk of tool calls are answered at local-disk latency.
- Only genuinely new requests reach the live web, with outbound traffic spread across a fleet of relay endpoints so no single egress point becomes a concurrency bottleneck.
- Results fetched during a run are merged back into the shared snapshot afterward, so coverage compounds across runs.
- Cache keys derive from the request alone, never the issuing model, so every model under comparison reads identical observations for identical requests.
- Net effect: hundreds of concurrent trajectories per node with repeatable evaluations insulated from live-web drift.

## Experiments: setup and main-results framing (§4–4.2.1, Table 2)
**Covers:** §4–4.2.1 and Table 2 header (chunk pp. 16–17)

- Scope: "We evaluate MaxSail across three model sizes to assess search performance and tool-use efficiency. Data ablations further examine the effectiveness of post-training data."
- **Models.** MaxSail-35B-A3B is initialized from Qwen3.6-35B-A3B with post-training and no additional mid-training; MaxSail-4B and MaxSail-9B start from Qwen3.5-4B-Base and Qwen3.5-9B-Base with mid-training followed by supervised fine-tuning and reinforcement learning.
- **Benchmarks.** BrowseComp (obscure facts/entities from interdependent clues); xBench-DeepSearch-2510 fixed 2510 release (deep information seeking); DeepSearchQA (complete accurate answer sets via multi-step search); Humanity's Last Exam 2,158-question text-only subset with tool access (expert knowledge/reasoning); WideSearch 200 tasks evenly divided English/Chinese (structured entity-attribute tables).
- **Protocol.** MaxSail scores reported as AVG@8: task accuracy for BrowseComp, xBench-DeepSearch-2510, HLE; answer-level F1 for DeepSearchQA; item-level F1 for WideSearch; post-training ablation also reports Pass@8 (Table 5); Hugging Face access blocked during evaluation to reduce benchmark-answer leakage risk.
- **Comparison framing (Table 2).** Evaluations presented alongside published search-agent results from cited technical reports/model cards; per reference model and benchmark the highest reported score among documented inference strategies is selected; the comparison "is not a controlled leaderboard: retrieval backends, web snapshots, context policies, inference budgets, and judges differ across systems"; scores from different checkpoints, benchmark versions, or oracle pass@*k* evaluations are not merged; QUEST-4B/9B report BrowseComp and HLE subsets, Kimi-K3 reports full HLE, HLE splits and WideSearch protocols vary; models grouped by total rather than activated parameters; MaxSail rows show without VeriMax / with VeriMax with bold/underline for highest/second-highest per benchmark within Small and Tiny groups using VeriMax scores; dash denotes unreported result; Apodex-mini XBench score is from the BigBang team's evaluation.
- Table 2 content in this chunk is truncated: only the header and one partial row are present — `AREX-Base 122B-10B 82.5 71.0 89.9 52.4 82.0` — so no MaxSail benchmark scores can be stated from this chunk.
