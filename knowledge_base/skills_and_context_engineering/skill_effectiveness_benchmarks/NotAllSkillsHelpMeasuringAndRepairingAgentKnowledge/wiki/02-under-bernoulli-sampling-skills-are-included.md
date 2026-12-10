> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Under Bernoulli sampling, skills are included
**In one sentence:** Under independent Bernoulli sampling, each cell C[j,i] unbiasedly estimates the average treatment effect of skill sj on task di, and its row mean and range drive a split–retire–merge restructuring plus per-task causal masking pipeline with structural fallbacks.
## Key points
- Under Bernoulli sampling skills are included independently, so C[j,i] is an unbiased estimator of the average treatment effect (ATE) of including skill sj on task di, marginalised over co-occurring skills.
- Estimator variance is bounded by Eq. (2): Var C[j,i] ≤ 1/(4|M⁺_j|) + 1/(4|M⁻_j|), since ok(di) ∈ {0,1} implies Var(ok(di)) ≤ 1/4; per-cell variance falls with more masks and per-task masking further reduces noise by averaging over nearest development tasks (Eq. 6).
- All skills participate in attribution without exception; prefix-based protection (tpl-, shr-, api-) applies only at the downstream masking stage (§2.3).
- Row mean C̄(j) = (1/M) Σ_i C[j,i] (Eq. 3) captures average marginal contribution, while row range H(sj) = max_i C[j,i] − min_i C[j,i] (Eq. 4) measures cross-task variation; H(sj) ≥ τ defines a causally heterogeneous skill (Definition 1).
- A skill with high H(sj) but near-zero C̄(j) is the most dangerous because positive and negative effects cancel in aggregate, making it invisible to any curation method that evaluates skills by global score alone.
- Offline restructuring partitions skills into uniformly beneficial (C̄(j) positive, H small), negligible (|C̄(j)| small, H small), and heterogeneous (H ≥ τ_split), then applies split → retire → merge in that order to prevent information loss.
- Per-task masking predicts Ĉ(sj,t) = Σ_{i∈N(t)} w_i(t)·C[j,i] (Eq. 6) with temperature-scaled softmax weights w_i(t) over k nearest development tasks (Eq. 5), then keeps St = {sj ∈ S′ : Ĉ(sj,t) ≥ τ_mask or sj ∈ S_protected} (Eq. 7), reverting to full S′ when |St| < τ_min.
- Every stage has a structural fallback — failing splits keep the original skill if the restructured library does not achieve pass rate ≥ original on all M attribution tasks, and masking reverts to the full library when too aggressive — so the pipeline cannot degrade below any prefix of stages.
---
## Bernoulli sampling estimator
**Covers:** Bernoulli sampling method — how skills are included/masked for causal measurement.

> "Under Bernoulli sampling, skills are included independently, so C[j, i] is an unbiased estimator of the average treatment effect (ATE) of including skill sj on task di, marginalised over the distribution of co-occurring skills."

Variance bound (Eq. 2):

| Quantity | Formula / value |
|---|---|
| Var C[j,i] | ≤ 1/(4\|M⁺_j\|) + 1/(4\|M⁻_j\|) |
| Binary outcome bound | ok(di) ∈ {0,1} implies Var(ok(di)) ≤ 1/4 |

> "Per-cell variance decreases with more masks; per-task masking further reduces effective noise by averaging over nearest development tasks (Eq. 6)."

> "All skills participate in attribution without exception; prefix-based protection applies only at the downstream masking stage (§2.3)."

Attribution is computed once per base model, "because the causal structure of a skill library depends on the model that interprets it."

## Row statistics: global score and heterogeneity
**Covers:** Bernoulli sampling method — how skills are included/masked for causal measurement.

Global causal score, row mean (Eq. 3):

C̄(j) = (1/M) Σ_{i=1}^{M} C[j,i]

> "capturing the average marginal contribution of sj across all development tasks."

Causal heterogeneity, row range (Eq. 4):

H(sj) = max_i C[j,i] − min_i C[j,i]

> "measuring the degree to which the skill's effect varies across tasks."

Definition 1 (Causally heterogeneous skill):

| Condition | Meaning |
|---|---|
| H(sj) ≥ τ | "its causal effect reverses or substantially varies across development tasks" |

> "A skill with high H(sj) but near-zero C̄(j) is the most dangerous: it helps on some tasks and hurts on others, but its positive and negative effects cancel in aggregate, making it invisible to any curation method that evaluates skills by their global score alone."

## Offline library restructuring (§2.2)
**Covers:** Bernoulli sampling method — how skills are included/masked for causal measurement.

> "The attribution matrix C reveals which skills are problematic, but measurement alone does not fix the library. A heterogeneous skill that helps on some tasks and hurts on others cannot simply be removed without losing its beneficial effects."

Three regimes from C̄(j) and H(sj):

| Regime | Condition |
|---|---|
| Uniformly beneficial | C̄(j) positive, H(sj) small |
| Negligible | \|C̄(j)\| small, H(sj) small |
| Causally heterogeneous | H(sj) ≥ τ_split |

Operations in fixed order — "split resolves heterogeneous skills into conditional variants, retire removes negligible ones, and merge deduplicates near-identical skills introduced by splitting" — because "The order is chosen to prevent information loss."

### Step 1: Split
- For each sj with H(sj) ≥ τ_split, the base LLM rewrites sj into two conditional variants with explicit trigger conditions, guided by the causal score vector (C[j,1], …, C[j,M]): one targets tasks where the skill helps, one where it hurts.
- Development gate: "the restructured library must achieve pass rate ≥ that of the original on all M attribution tasks. If it does not, the original skill is kept."
- "Splitting runs first because a causally heterogeneous skill has C̄(j) ≈ 0 (positive and negative effects cancel) and would be incorrectly retired if retirement ran first."
- "At most τ_max_split candidates are processed; this is the one point where LLM judgment re-enters curation, bounded in scope and empirically validated."

### Step 2: Retire
- "Once heterogeneous skills have been resolved, retirement targets the remaining low-signal skills. Any skill with |C̄(j)| < τ_retire is removed."

### Step 3: Merge
- "Remaining skills are embedded; pairs exceeding cosine similarity τ_merge are clustered, and the highest-scoring member of each cluster (by C̄) is retained."
- "Merging runs last precisely because it must operate on the library that splitting and retirement have already shaped."

## Per-task causal masking (§2.3)
**Covers:** Bernoulli sampling method — how skills are included/masked for causal measurement.

> "Offline restructuring produces a single repaired library S′, but a static library cannot account for the full diversity of test conditions."

> "The core limitation of existing skill-application methods, whether they inject all skills or retrieve by semantic similarity, is that they cannot distinguish a helpful skill from a harmful one: the two look identical in embedding space."

Predicted causal effect via k nearest development tasks N(t) ⊂ D by cosine similarity on instruction embedding et ∈ R^d, with temperature-scaled softmax (Eq. 5):

w_i(t) = exp(τ·cos(et, edi)) / Σ_{i′∈N(t)} exp(τ·cos(et, edi′)), i ∈ N(t)

Prediction (Eq. 6):

Ĉ(sj,t) = Σ_{i∈N(t)} w_i(t)·C[j,i] = C[j,:] w(t)

where w(t) ∈ R^M is zero outside N(t). Quoted reading: "a soft retrieval over the attribution matrix: each test task induces a different linear combination of the development-task columns of C, producing a task-specific causal profile for every skill."

Risk-minimizing masking rule (Eq. 7):

St = {sj ∈ S′ : Ĉ(sj,t) ≥ τ_mask or sj ∈ S_protected}

| Symbol | Value from chunk |
|---|---|
| S_protected | skills with protected prefixes (tpl-, shr-, api-) |
| Fallback | "If the filtered set is too small, the full library S′ is used instead, ensuring graceful degradation." |
| Asymmetry rationale | "missing a critical skill (e.g., a pagination template) causes catastrophic failure, while retaining a mildly harmful skill among many has a diluted effect" |
| Independence approximation | "Under the approximation that skills contribute independently to task success, the expected harm of including skill sj for task t is proportional to max(0, −Ĉ(sj,t))." |

## Algorithm 1: Per-task causal masking (inference time)
**Covers:** Bernoulli sampling method — how skills are included/masked for causal measurement.

Require: test task t, restructured library S′, attribution matrix C ∈ R^{N×M}, development embeddings {edi}_{i=1}^{M}, parameters k, τ, τ_mask, τ_min. Ensure: task-specific library St ⊆ S′.

| Step | Operation |
|---|---|
| Stage A: Predict | Compute et; N(t) ← k nearest development tasks by cos(et, edi); w(t) ← softmax τ·[cos(et, edi)] (Eq. 5); for each sj ∈ S′, Ĉ(sj,t) ← C[j,:] w(t) (Eq. 6) |
| Stage B: Filter | St ← {sj ∈ S′ : Ĉ(sj,t) ≥ τ_mask or sj ∈ S_protected} (Eq. 7) |
| Stage C: Fallback | if \|St\| < τ_min then St ← S′ (revert to full library) |
| Return | St |

Pipeline summary quote: "judgment generates candidate skills, and measurement curates them."

> "Because the framework operates entirely at inference time and requires only a skill library and a small development set, it can be applied on top of any existing skill-generation method."

Experiments framing in chunk (§3–§3.1): "We evaluate on two benchmarks, seven base models spanning four providers, and two agent architectures, applying the same pipeline and hyperparameters throughout," addressing (1) generalisation across models and benchmarks, (2) where gains concentrate and where uncurated injection harms, and (3) which pipeline stages matter most.
