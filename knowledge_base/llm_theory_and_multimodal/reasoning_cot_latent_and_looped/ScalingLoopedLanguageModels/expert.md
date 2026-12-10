> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: Scaling Looped Language Models: Regularization and Efficiency in Depth

MiMiMo is the first controlled test of looping at frontier scale: a ~700B-parameter
HySparse2 MoE (~24B active) fine-tuned for 87B tokens on long-horizon agentic trajectories,
comparing three loop designs against vanilla and depth upcycling at equal training tokens
and compute. Its headline — the expert-tied whole-block loop (MiMiMo) matches a 38%
parameter expansion with a 0.74% one — deserves attention, but also skepticism about
generality, measurement, and cost.

## Claims vs. evidence

**Claim 1: Whole-block repetition beats in-place layer repetition.**
Strongly supported. Layer loop and model loop execute the same layers with identical
weights and FLOPs and differ only in order, yet at 67B SFT tokens the layer loop gains
only 0.027 in validation loss over vanilla versus 0.053 for the model loop, and trails
22.7% to 38.9% on DeepSWE. The ordering holds at all six checkpoints of both 12-layer
runs. This is a clean order-of-execution effect, not a capacity effect.

**Claim 2: In pretrained models, share only the routed experts.**
Well supported within the tested regime, with one important exception. The expert-tied
loop beats the fully shared model loop at every SFT checkpoint on validation and held-out
loss (final 0.571 vs. 0.582 validation, 1.699 vs. 1.710 held-out) and by 6.8 points on
DeepSWE (44.0% vs. 37.2%), and likewise at all six continued-pretraining checkpoints.
But from scratch with independent per-pass initialization, the ranking reverses: the
fully shared loop ends 0.016 ahead on repeated-source validation. Sharing rule therefore
interacts with initialization, which the paper reports honestly but does not explain.

**Claim 3: MiMiMo matches depth upcycling at one-fiftieth the added parameters.**
Supported on the reported metrics, narrowly. From 40B tokens on, the loop holds the
lowest validation and held-out losses (final 0.571 vs. 0.573 and 1.699 vs. 1.702 against
upcycling, vs. 0.643 and 1.756 for vanilla), while benchmarks show no separation:
44.0% vs. 45.1% DeepSWE, 44.3% vs. 44.8% AutomationBench, 49.7% vs. 47.2% internal.
Upcycling fits training data 0.017 closer with zero unseen-data payoff — the classic
signature of wasted capacity. Gaps of 0.002 in loss and ~1 point on 113-task DeepSWE
are within noise, so the correct reading is parity, not superiority.

**Claim 4: Looping is a structural regularizer on repeated data.**
The best-evidenced claim. After 87B tokens the loop sits 0.014 *above* vanilla in
training loss but 0.072 (11%) below in validation and 0.057 below held-out; vanilla
validation rises 0.082 from its 27B-token minimum versus 0.042 for the loop. The gain
scales with repetition (0.036 to 0.105 on 8x-trained sources vs. 0.023 to 0.030 on
1x-trained), is +0.029 on seen but −0.089 on unseen samples from 8x sources, and the
training-loss crossover at ~46B tokens coincides with batches becoming ~92% repeats.
The no-repetition control (model loop stays *below* vanilla in training loss) rules out
a pure capacity story.

**Claim 5: What regularizes is sharing, not depth.**
Supported by converging evidence. Under heavier 12-layer continued pretraining, upcycling
falls 0.092 below the loop in training loss yet ends 0.020 *above* vanilla on
repeated-source validation while the loop ends 0.060 below; from scratch the unshared
18-layer model reaches 0.729 vs. 0.851 training loss but ends 0.106 above vanilla while
loops stay 0.020–0.053 below. Expert-copy distance tracks overfitting (5.2% apart after
SFT where upcycling nearly matches, 79% apart after continued pretraining where it
overfits). Correlational but persuasive across three regimes.

**Claim 6: Looping is token-efficient.**
Intriguing but least controlled. Pass rates rise 8.5–20.9 points with 11–36% fewer
generated tokens per rollout (44.0% vs. 23.0% on DeepSWE). The "depth substitutes for
explicit reasoning tokens" reading is plausible and consistent with prior latent-reasoning
arguments, but rollout length depends on harness, sampling defaults, FP8 serving, and
stopping behavior, none ablated here.

## Genuinely new vs. repackaged

Genuinely new at this scale and rigor:
- Expert-tied whole-block loop as a Pareto design: share the 98%-of-parameters routed
  experts, untie attention, routers, shared expert, I/O projections, norms, and residual
  mixing. Prior MoE tying work was far smaller and from scratch; this is the first
  pretrained 700B demonstration at +5.26B vs. +271B.
- Separation of *order* (layer vs. block) from *sharing* (all vs. experts-only vs.
  none) at equal FLOPs and tokens, plus a depth-without-sharing control (upcycling /
  18-layer) and a no-repetition control in the same study.
- Operationalizing the regularizer hypothesis: seen/unseen splits by source repetition,
  training-vs-validation crossover analysis, and inter-pass expert distance as a
  diagnostic for when upcycled copies have drifted into overfitting.

Repackaged or confirmatory:
- Looping itself (Universal Transformer, ALBERT, MoEUT, SMELT, UpLoop, PonderLM) and
  the Cycle-beats-Sequence ordering, which echoes Du et al. on whole-model vs. in-place
  stacking and contradicts Takase and Kiyono's null result without resolving why.
- Depth upcycling / up-scaling as a baseline (Komatsuzaki, Du, Kim/SOLAR).
- The regularization framing, which restates soft weight sharing, tied embeddings, and
  Saunshi et al.'s loop-derived penalty in large-scale empirical dress.

## Weaknesses and blind spots

- Single family, single recipe. Everything large-scale runs through HySparse2/YOCO with
  KV bridging and reuse, one 22-layer block (layers 2–23), two passes, one SFT mixture
  (158 sources, 1–8 epochs). No test of which layers, how many passes, or which
  components must stay tied.
- The from-scratch reversal is underexplained. Why expert-tying helps from a shared
  pretrained start but hurts from independent random starts is central to the
  regularizer story and left as an observation.
- Truncated baseline. The layer loop stops at 67B tokens, so its final comparison is
  against 87B checkpoints of everything else.
- Benchmark fragility. DeepSWE has 113 tasks with three rollouts; a 1.1-point gap to
  upcycling is noise. The third benchmark is internal; AutomationBench appears from 54B on.
- Loss deltas are small. Final gaps of 0.002–0.011 nats are meaningful only through
  consistency across checkpoints; no significance or seed-variance analysis is reported.
- Cost accounting is incomplete. A model-loop step costs ~1.7x a vanilla step, and
  inference pays 69 vs. 47 executions per token forever, with no latency analysis.
- No mechanism for shorter rollouts. Token efficiency is reported, not explained or
  ablated across harnesses, temperatures, or task types.
- Data-boundary caveats. Held-out sources overlap in domain with training; dedup by
  query and long tool outputs cannot guarantee no near-duplicate leakage in 84K-token trajectories.

## Applicability

Use when fine-tuning large MoEs on scarce, necessarily repeated agentic trajectories
where serving parameter count matters more than per-token depth cost. Do not assume
transfer to single-epoch pretraining, dense models, or latency-bound serving: the
from-scratch result flips the sharing prescription.

**Relevance to my work**
- AI/ML engineering: prefer expert-tied second passes over full depth upscaling when
  extending a pretrained MoE; adopt inter-pass weight distance and seen-vs-unseen
  loss splits by repetition count as standard diagnostics for repeat-heavy fine-tunes;
  treat 2-pass whole-block with untied attention/routers as the default loop to trial
  before touching router or attention sharing.
- Agentic systems: the 11–36% fewer tokens per successful rollout plus ~2x DeepSWE
  pass-rate lift directly targets coding and workflow agents — shorter, more decisive
  trajectories lower tool-call and context-window cost; validate with own harness since
  rollout length is harness-sensitive, and measure requests-per-task alongside tokens.
- Elisity data platform: repeated high-quality enterprise trajectories (pipelines,
  automations, governance workflows) are exactly the 8x-regime where the loop's gain
  grows (0.036 to 0.105); a sub-1% parameter adder that resists memorization is cheaper
  to version, store, and serve per tenant than a 38% upcycled copy, but per-token
  69-vs-47 execution cost must be priced into inference budgets.

## What this changes
- Default growth operator for pretrained MoEs shifts: try a tied-expert second pass
  before buying a full second copy of the block. The burden of proof now sits with
  depth upcycling under repetition.
- Loop design gets a concrete rule with a known boundary: repeat the block as a whole,
  tie experts, untie routing and attention — when starting from a shared pretrained
  checkpoint. From-scratch builders should still default to full sharing.
- Repetition-aware evaluation (loss by source-epoch bucket, seen-vs-unseen gaps,
  expert-copy drift) becomes a reusable template for any team training past one epoch.
- Latent depth as partial substitute for chain-of-thought tokens gains its strongest
  agentic evidence to date, motivating joint optimization of loop depth and token budgets.

## Verdict

Careful, honestly controlled scale-up whose ablations strengthen rather than decorate
the main claim, but limited to one architecture family, small benchmark samples, and
an unexplained initialization interaction. For repeat-heavy agentic MoE fine-tuning,
a small replication trial has high expected value and bounded downside.
**trial**
