> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]
# Expert Analysis: Illusion of Progress: How a Single Bit of Feedback Can Overfit a Fixed Benchmark

Investigation logic: I read only `summary.md` and `wiki/*.md`, cross-checked each headline number across the methodology, results, appendices, and discussion, and separated mathematical identities from empirical findings.
Bottom line: the core winner's-curse mechanism is real, fast, and needs almost no information leakage.
The prescriptive leap — replace frozen validation with fresh or synthetic batches — is sound for an ideal sampler, expensive for real labels, and not yet proven equivalent in the settings where it matters most.

## Claims vs. evidence

Evidence scale used here: **strong** = identity plus controlled replication; **moderate** = paired experiment with material confounds; **weak** = gap shrinks on the reused instrument itself, real-test effect null or unresolved.

- **Claim 1: a reused benchmark becomes a validation set. Evidence: strong.**
  - Mechanism: accept only on a strict improvement, so $s_k=\max\{s_{k-1},\mathrm{Acc}(c_k,B)\}$; the survivor is the maximum over everything tried, planned or adaptive.
  - Random-label control: 48.93% → 57.13% in 8 rounds, 64.26% at 256 rounds, test ends at 49.85% against a known 50% population accuracy.
  - Structured Transformer: selecting on frozen $B$ rather than separate $V$ raised $B$ by 5.27 pp, test changed −0.23 pp [−1.08, 0.62].

- **Claim 2: one bit per round suffices. Evidence: strong in the studied loops.**
  - The bit is only "did the candidate beat the incumbent?" — no examples, labels, or numeric scores need to be exposed.
  - In BANKING77 that bit reproduced the same sequence of choices as exact-score selection.
  - Caveat: this shows the *replacement rule* is cheap to run, not that a real leaderboard, review process, or agent extracts only one bit per decision.

- **Claim 3: adaptivity is not required. Evidence: strong for the effect, weak for the increment.**
  - BANKING77 at round 32: fixed candidate list inflates the gap by 6.58 pp; adaptive proposals by 6.44 pp.
  - Difference between reuse effects: −0.14 pp, paired interval [−1.49, 1.21] — how much adaptation adds is genuinely unresolved.
  - The policies also tried different numbers of distinct configurations, so this is not a cleanly budget-matched adaptivity test.

- **Claim 4: selection recovers a large share of direct fitting. Evidence: moderate, setting-bound.**
  - Transformer, 64 rounds: select-on-$B$ reaches 81.35% on $B$ (30.3% of the direct-fit gain), fresh batches 75.52% (8.5%), direct fit 100.00% with only 72.16% test.
  - Test effect of reuse vs fresh: +0.08 pp [−0.83, 0.99] — the recovered gain does not transfer.
  - $R_k$ depends on the chosen direct-fit procedure, is unstable for small denominators, and can be exceeded outside the rule model; treat it as a yardstick, not a constant of nature.

- **Claim 5: showing public scores steers an agent, not just its final pick. Evidence: moderate.**
  - Qwen3.8-27B with validation plus public test: public–private gap widens 2.60–8.51 pp on four of five tasks; CLINC150 Travel is the exception (−0.08 pp, both scores rose ~1.8 pp).
  - Every task's public accuracy rose, which is consistent with both better final selection *and* steered proposals.
  - Disclosure vs replacement rule are not separated; the authors themselves call for a proposer that acts directly on released scores.

- **Claim 6: Ladder limits inflation on a fixed set. Evidence: moderate, at a high price.**
  - 12-example BANKING77, adaptive: gap −4.37 pp, but almost entirely by lowering $B$ (−4.43 pp); test −0.06 pp [−0.32, 0.19].
  - Accepted updates fall 0.81 → 0.18 per run; incumbent frozen in 106/128 runs vs 48/128 under exact scores.
  - Absolute gap improves only 8.68 → 7.41 pp, and a crude "two net corrections" rule made identical adaptive decisions — this is thresholding, not Ladder magic. In 40 runs the incumbent already had ≥11/12, leaving no room to pass.

- **Claim 7: successive fresh real batches remove selection bias. Evidence: strong as statistics, weak as costed practice.**
  - Under an iid sampler, the next batch is unbiased for population accuracy even after adaptive search — this part is a theorem, not a finding.
  - Structured Transformer: fresh 76.01% test vs 76.21% for separate fixed $V$ (−0.20 pp [−1.06, 0.66]) — but no pre-set equivalence margin, so "close" is not "equivalent."
  - Cost is buried: 4,096 distinct examples vs 64 for fixed $V$; BANKING77 fresh needs 384 labels vs 12. Generation/training compute was not systematically measured.

- **Claim 8: rotation and fresh synthetic batches fix the problem. Evidence: weak for rotation, weak-to-null for real transfer.**
  - Rotation: first-batch gap jumps −0.07 → 2.28 pp when round 5 revisits batch one; resampling adds 1.62 pp to the *whole-pool* gap [0.66, 2.57] at round 64. Overfitting moves to the pool.
  - Synthetic fresh: synthetic gap falls 7.11–10.26 pp (text) and 3.40–4.90 pp (tabular), mostly because batch one is used once — partly tautological.
  - Real test with random proposers improves on 3/7 tasks; with the code-writing agent all five intervals include zero, and synthetic-test accuracy sometimes falls too.
  - Generator diversity helps little: 1→8 generators, distinct trigrams 60.24% → 72.77%, similarity 0.806 → 0.730, but real test +1.04 pp [−0.18, 2.26]; rankings correlate with real ones at Kendall 0.219 (straightforward) and 0.089 (boundary).

## Genuinely new vs. repackaged

Genuinely new, in value rather than in kind:

- The random-label, known-population control makes the speed undeniable: eight one-bit rounds, +8.20 pp on $B$, zero signal to learn. Few papers isolate selection this cleanly.
- $R_k$, the share of direct-fit gain recovered by selection alone (30.3% vs 8.5% fresh), gives a common currency to compare selection, training-on-test, and mitigation.
- Paired fixed-vs-fresh comparisons *with the agent in the loop*, showing feedback can steer what gets proposed next, not merely which finished model survives.
- The whole-pool gap diagnostic: rotation looks fixed on batch one and is not fixed on the pool — a useful trap to expose explicitly.
- A rule-model setting with exact population accuracy and a benchmark-aware proposer reaching 93.2% of direct-fit gain in eight rounds, bounding what a fully informed adversary could extract.

Repackaged or textbook, however well packaged:

- The winner's curse itself: $E[\max_j \hat p_j] \ge \max_j p_j$ is Cawley–Talbot selection bias and standard order-statistics, not a new phenomenon.
- Role-based naming ($B$ intended as test, functioning as validation) restates Dwork et al. on adaptive holdout reuse and Blum–Hardt's Ladder, which is imported wholesale for Claim 6.
- Magnitudes depending on candidate correlation, class count, and set size are Roelofs, Mania, and Feldman territory; Recht et al. already showed fresh test sets can drop scores without selection overfitting.
- Budget-aware reporting is Dodge et al.; direct-fit-on-test as a ceiling is Fregonara et al.; refreshing items is Dynabench/LiveBench logic moved inside one search.
- Synthetic-for-selection is Shoshan et al. and van Breugel et al. with the set unfrozen; the freshness theorem is just independence of the next draw.

Net: a well-designed measurement paper that quantifies and operationalises known selection bias for the agent era. Its novelty is experimental hygiene and framing, not mechanism.

## Weaknesses and blind spots

- **Tiny instruments.** Benchmarks of 12–128 examples, six-intent TF–IDF/logistic models, toy Transformers. The effect shrinks with size (256-round gap added: 14.02 pp at 32 random-label vs 8.26 pp at 128; structured 10.21 vs 4.12 pp; fixed-batch gap 10.54 → 2.08 pp as batch grows 16 → 256). Extrapolation to thousand-item, highly correlated-candidate LLM benchmarks — where Kaggle evidence shows little overfitting — is asserted, not shown.
- **Label budget is the confound.** Equal examples *per round* hides a 32× difference in distinct labels consumed. Fresh-batch advice is cheap only where a simulator or cheap labelling makes independence nearly free; the paper never prices the trade-off it recommends.
- **Intervals are conditional.** Paired intervals reuse shared test samples within a task; they quantify run-to-run variation given those examples, not generalisation to new tasks, distributions, or benchmarks. Several headline agent effects rest on 32 runs per task with pointwise intervals.
- **No equivalence testing.** "Fresh ≈ fixed $V$" (76.01% vs 76.21%) and synthetic-vs-real fresh differences (−0.41 to +1.03 pp) are read as parity without a pre-registered margin or TOST-style test.
- **Agent realism is thin.** The code-writing agent works over a narrow pipeline menu and, in the Qwen-vs-random check, tries only 2.56–4.22 distinct configurations vs ~10.3 for random. Whether an agent that designs genuinely new experiments overfits more, less, or differently is explicitly open. The 27B-vs-3B comparison is flagged exploratory and confounded by family, size, and retry behaviour.
- **Adaptivity increment unresolved.** The central modern worry — agents adaptively exploiting a benchmark — is precisely the quantity whose interval includes zero (−0.14 pp [−1.49, 1.21]), with unequal distinct-candidate counts across policies.
- **Ladder evidence is one cell.** A single 12-example task where the rule collapses to "two net corrections," often mechanically impossible. Nothing here calibrates the threshold for larger sets, continuous metrics, or costly false rejections.
- **Synthetic validity is audited, then mostly set aside.** Blinded raters agree on 104/120 messages, but 9/120 match the prompted intent for *neither* rater, 27.5% are flagged ambiguous, and one intent (Transfer not received) matches the prompt in only 27/40 ratings. Same-generator synthetic tests flatter the synthetic gap; periodic real checks are inconsistent (+0.44 pp boundary, −0.01 pp straightforward; tabular hybrids never beat synthetic-only but also never help).
- **Missing real-world channels.** No pretraining contamination, no multi-team literature-wide selection (the actual leaderboard illusion), no distribution drift over time, no non-iid streams, no human-in-the-loop cherry-picking across papers. Accuracy-only metrics say nothing about calibration, cost, latency, or subgroup harm, where fresh synthetic batches (SMOTE-style) are riskiest.
- **Reproducibility pending.** Code, configs, and results are promised "upon approval"; several appendix pilots rest on 8–16 runs. The strongest claims are also the cheapest to re-derive, which limits the damage, but the agent results should be treated as provisional.

## Applicability

Applies strongly where: a small frozen set is consulted repeatedly to keep/reject candidates; an agent or leaderboard loop can steer proposals from scores; a terminal holdout can genuinely be drawn after selection.
Applies weakly where: benchmarks are large with correlated candidates; fresh labelled draws are expensive, private, or regulated; the deployment distribution drifts, so "fresh" may mean fresh-but-wrong; or the final test is a fixed public artefact whose comparability across time is the point.

**Relevance to my work**

- **AI/ML engineering:** log $G_k$ round-by-round and the count of *distinct* labelled examples consumed, not just rounds; report $R_k$ against a direct-fit reference before claiming progress on a reused set. Promote models from small evals only under a paired rule (mean gain > 1 SE, or minimum net corrections) and track the freeze rate so the rule does not silently halt search. Keep one terminal holdout drawn *after* selection, and redraw it if its score feeds another change.
- **Agentic systems:** treat every score shown to an agent — even a win/lose bit — as a channel into a nominal test set. Default: agents see validation only; public/test scores, if shown, require a private terminal set. Budget loops by distinct configurations tried and distinct examples consumed, cap retries that re-propose near-duplicates, and prefer a fresh batch per iteration in sandbox evaluation where labelling is cheap. Audit whether the agent's proposals, not just its final choice, move toward the revealed set.
- **Elisity data platform:** translate "fresh batch" into fresh *slices* — next time window, next partition, next customer cohort — drawn after the model or pipeline is chosen, with provenance for every distinct example that influenced selection. If rotating through a finite pool of snapshots, monitor the whole-pool gap, not the first snapshot. Be sceptical of synthetic/SMOTE-style validation for subgroup or drift-sensitive decisions: require label-agreement audits, overlap checks against real data, and a real terminal test. Price the recommendation honestly: 12 → 384 labels per search is a data-governance and labelling-budget decision, not a free upgrade.

## What this changes

- Stop trusting a rising score on any set that has been used to keep/reject candidates, however the set was labelled internally and however little was disclosed. Role follows use.
- Change the unit of experimental budget from rounds to distinct labelled examples and distinct configurations tried; two searches with equal rounds can differ 32× in information consumed.
- Make the benchmark–test gap trajectory, a direct-fit reference, and the accepted-update count standard reporting for iterative model or agent search — a rising benchmark line alone no longer counts as evidence.
- Design agent feedback contracts deliberately: what the agent may see is a security- and validity-relevant decision, because one bit per round is enough to overfit.
- Do not over-correct: fresh synthetic batches and pool rotation are not certified debiasing. Rotation relocates overfitting to the pool; synthetic freshness mostly removes the first batch's advantage; Ladder buys honesty with paralysis (106/128 frozen). Large public benchmarks remain useful for comparability — the paper's own effect sizes shrink fast with set size.

## Verdict

Adopt the measurement discipline now — gap tracking, distinct-example budgets, terminal holdout drawn after selection, paired promotion thresholds with freeze-rate monitoring — because it is cheap and the mechanism is proven.
Trial, do not yet standardise on, fresh synthetic validation and Ladder-style gating in production: pilot them on one pipeline with a pre-set equivalence margin, a real terminal test, and a label-cost budget, and only then decide.
The paper overstates generality from toy-scale instruments, but its central warning survives every caveat: **trial**
