> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: Looped Transformers: From Parameter Efficiency to Inference-Time Scaling

Scope note: based only on `summary.md` and `wiki/*.md` — not the source, chunks, or web.

## Claims vs. evidence

The survey's central claim is conditional: an extra pass helps only when architecture, training, supervision, halting, cache policy, and budget match the job
that pass must do. Mean depth and net accuracy alone cannot show why it helped.

- **Composition vs. refinement.** Composition: an intermediate value is essential for the next step but reveals little about the final answer (bridge entity in
  two-hop lookup; composing camera rotations). Refinement: pass one already approximates the answer (segmentation outline, pose) and later passes improve it.
  - Evidence both ways: step-wise supervision helped reconstruction, yet on a graph task where evidence moves one edge per pass it cut unseen ten-hop accuracy
    from 84% to 51% (Chen 2026).
  - Naming the bridge entity did not remove most depth gain: in 191 matched pairs pass 3 answered 182 originals vs 181 reformulations. Much gain is
    refinement/correction, not new composition.
- **Parameter efficiency.** Looping matches deeper untied models only near trained depth: recurrent stacking reached 25.84 BLEU at six passes (untied 26.22) but
  fell to 2.56 at one pass; a one-pass model fell to 0.88 at six.
  - What is shared matters: ALBERT sharing attention alone saved 25M parameters at no cost (81.7 vs 81.6); sharing feedforward cost accuracy (80.2).
  - Selective sharing is strongest: MiMiMo shared MoE experts (98% of repeated parameters) but kept per-pass attention/routing/norm — 44.0% DeepSWE vs 37.2%
    fully shared, 45.1% independent, with 0.74% size growth vs 38%.
  - Order matters at fixed work: cycle U,V,U,V scored 38.9% DeepSWE vs 22.7% for U,U,V,V in MiMiMo, but the effect was small/sign-changing in translation.
- **Depth generalisation to longer problems.** Repeated two-layer blocks beat shallow controls by 19.6–60.7 points and matched untied controls within 0.5 points
  on addition, induction, and symbolic arithmetic (Saunshi et al.).
  - Yet state-tracking fell from 90.6% to 18.0% exact match on 11–19 swaps when absolute sinusoidal encodings were added; 20–40 swaps reached only 4.6%.
  - Giving correct operand positions raised scan accuracy 21%→95% and depth-5 trees 10%→63%, but not depth-8 trees (~12%). Finding operands, computing, and
    retaining are separable failures.
  - "One hop per pass" evidence is mixed: 19% transfer in one run vs ≤6% in others; late-query transfer made box identity modal (48.0%) but still under half.
- **Adaptive halting saves compute.** Simple hidden-state-change thresholds matched learned gates on Ouro (72.9% at mean depth 3.13 vs 72.8% at 3.94,
  HellaSwag).
  - Learned halting redistributes supervision; spreading exit mass need not encourage early exits, and immediate-loss gates miss gains appearing after later
    retrieval.
  - Under matched budgets gains shrink: a benchmark-aware randomised LoopLook schedule reached 68.3% vs 68.5% adaptive at mean 1.89 passes.
  - The two-hop confidence-gap rule led shortest-first by 2.17–3.87 points only if pass 1 was reused; with recomputation: −1.55 to +0.47 points, all intervals
    including zero.
- **Later passes correct errors (net).** Net change = corrections − new errors. Huginn stayed at 27/128 (ARC, passes 24→32) while making 11 changes — a perfect
  selector reaches 30/128, not 54.
  - Ouro base and Thinking both corrected 7.0% of tokens (pass 1→6) but introduced errors at 2.4% vs 9.1%: +4.6 vs −2.1 points hidden by one summary number.
  - Freezing a state at its correct answer destroyed later predictions (≤2% fully correct vs all-correct unfrozen): later positions still need that state to
    evolve.
- **Latent passes replace written reasoning cheaply.** Latency yes: LOTUS 70.0% vs 71.5% explicit GSM8K, reasoning 338.8→133.0 ms; LLoCoT first-token 3.17→0.09
  s on coding prompts.
  - Cost elsewhere: LLoCoT memory 3.3→6.3 GiB and work 1.7→2.8 TFLOPs rose; hidden compute weakened explanation-based detection of a concealed suggestion in
    some Ouro settings.
  - At matched decoding cost on AIME, looped slopes per doubling (2.12–2.27 points) beat a conventional baseline (1.79), yet the baseline stayed more accurate
    throughout the overlap.
  - For agents, deeper per-token compute was offset by fewer interactions: ~122k×47 ≈ 83k×69 ≈ 5.7M token–layer evaluations per attempt, despite success
    23.0%→44.0–45.1%.
- **Mutable memory beats frozen context.** Theory: parallel record updates cover 2^R−1 hops in R passes (`⌈log2(k+1)⌉` for k hops); frozen cache needs ≥k passes
  under stated bandwidth assumptions. Partial updating saves attention work, O(u·n²+n·⌊k/2^u⌋), without saving rounds.
  - Limits: fixed mutable slots cannot generally match a written polynomial trace (P-complete evaluation argument); smaller windows in Zhou & Lu still store
    Θ(s) bits across per-pass caches. Representability ≠ learnability.

## Genuinely new vs. repackaged

- **New synthesis:** the composition/refinement taxonomy; specifying *which* quantity grows (operations, views/facts, or passes on a fixed problem); tracing
  states through production, supervision, freezing, transfer, and readout.
- **New accounting:** distinct layers L, executed depth D, and position–layer evaluations W kept separate (plus sampler/generation variants). Equal W can still
  mean different rounds, attention pairs, cache reads, and memory.
- **New retrospective evidence:** LoopLook convex-hull/randomised-schedule reanalysis; two-hop gap-rule analysis with reuse vs recomputation;
  corrections/new-errors bounds on selector gain; whole-workload evaluation table (request, rollout, image, image–question, robot episode).
- **Repackaged (attributed):** recurrent stacking, ALBERT, Universal Transformer, Huginn/Ouro/MoR/TRM patterns, pointer-chasing and compression theorems,
  scaling law `N_eff = N_once + R^0.46·N_rec`, truncated backprop, Parcae/STARS stability, PackLoop/continuous depth batching.
- **Not new:** no new architecture, training method, or large controlled experiment. Much primary evidence is 2026 preprints of varying maturity.
- **Borderline:** selective sharing and execution order are cited results, but the survey rightly promotes them to first-class design variables, not
  curiosities.

## Weaknesses and blind spots

- **Confounded comparisons:** separately trained depth variants (e.g. LoopCoder-v2 SWE-bench 43.0/64.4/27.6/22.4% at 1–4 passes) cannot isolate inference-depth
  effects; the survey flags this yet still reports such numbers prominently.
- **Single-checkpoint sweeps** show what one checkpoint does at other depths, not whether a training method reliably yields depth generalisation across seeds.
- **Retrospective fits can overfit:** benchmark-aware mixtures were fitted on rounded published scores and scored on the same benchmarks; the LoopLook gap also
  changes when questions rather than benchmarks are weighted.
- **Excluded costs flatter methods:** controller/teacher training (TaH2, LoopRPT), probes, first-pass recomputation, prompt processing, and cache construction
  are often outside reported budgets.
- **Theory–practice gap:** log-precision, bandwidth, uniformity, and asymptotic or n³-workspace assumptions; whether gradient descent learns the construction,
  and how long that takes, is mostly open.
- **Serving fragility:** sharing a cache slot in prompt processing collapsed Ouro GSM8K 78.09%→0.23% (decode-only: −0.07 points); prefix-cache reuse changed
  108/128 Huginn outputs vs uncached runs. Precision and batch shape can flip exits.
- **Scheduling/tails:** mean depth hides latency. Uniform-depth timing predicted 2.25× adaptive speedup vs 1.62× actual; packing raised rounds/token (0.94→1.15)
  yet throughput (0.49×→1.50×). Few studies report p95/p99, deadlines, or failures in the denominator.
- **Thin safety evidence:** automated harm judges, one probe (AUC 0.781, computed over all passes), and differently filtered refusal subsets (89.9% vs 54.9%
  benign refusals by supervision). Exit-wise auditing is proposed, not established.
- **Skew and provenance:** synthetic tasks, small checkpoints, English QA/math/code, and 2026 preprints dominate; little on multilingual, privacy, governance,
  or production traffic. No byline/affiliations are available in the permitted wiki material.

## Applicability

**Relevance to my work**

- **AI/ML engineering:**
  - Treat pass count as a trained operating point, not a free knob: sweep depth per checkpoint/task/prompt length and expect loss outside the training range.
  - Pilot selective sharing (share experts/FFN-heavy parts; keep per-pass attention, routing, norm) and ablate cycle vs consecutive order at equal evaluations.
  - For retrofitting, compare layer selection, mean init + low-rank corrections, and damped updates `h ← h + [g(h)−h]/R` — none wins universally in cited
    results.
  - Use late depth curricula/truncated backprop only at matched total FLOPs, and report early-exit quality separately; depth-averaged scores hide poor early
    predictions.
  - Instrument every exit: accuracy, corrections, new errors, overlap, latency/memory distributions, attention pairs and cache reads — not just mean passes.
- **Agentic systems:**
  - Compare four uses of time explicitly: latent pass, written verifiable step, another sample/attempt, tool call for new evidence. Varying depth across
    attempts beat fixed depth on MBPP coverage (31.72%→36.23%, equal summed depth).
  - Keep provisional answer separate from working state (TRM pattern); test delayed freezing — a correct intermediate state may still be needed, evolving, by
    later steps.
  - Judge whole rollouts: success, calls, tokens, tool wait, retries, elapsed time, failures. Per-token depth misleads when interactions fall.
  - Controllers should predict benefit of continuing, estimated via randomised continuation on held-out traffic (logs lack counterfactuals for stopped inputs);
    audit safety at every exit.
  - Keep explicit traces for high-risk tool calls/code: latent passes weakened explanation-based monitoring in several cited settings.
- **Elisity data platform:**
  - For entity resolution/linking/multi-hop joins, separate composition failures (wrong bridge record, lost operand) from refinement failures (right record,
    weak score) by supplying correct intermediates and checking just after computation and just before use.
  - Prefer auditable intermediate artefacts over purely latent passes where lineage, replay, or evidence is required; a written trace can be inspected, re-run,
    and diffed.
  - Evaluate pipelines per completed job — including retries, prefill/cache reuse, batching tails, and failed items — not mean passes per record.
  - Count reuse vs recomputation in any adaptive-compute scheme, and test cache sharing in ingestion/prefill separately from decode; prompt-side sharing was the
    catastrophic cited failure.
  - Ship reference inputs, predictions, exit decisions, and tolerances with looped components so batching/precision changes surface at the first divergent
    output.

## What this changes

- **Mental model:** depth is budget allocation competing with tokens, samples, sampler steps, tool calls, and waiting. Ask what the next pass will do with this
  state — and what else the same time could buy.
- **Design checklist:** what is shared (selectively?), in what order, what context is re-read/cached/frozen/carried separately, where losses sit, who chooses
  depth, which cache slots are shared in prefill vs decode, how work is packed/scheduled.
- **Evaluation checklist:** matched total workload; corrections/new errors/overlap; per-exit quality and safety; latency/memory including failures; randomised
  continuation; replication across independently trained models.
- **Default shift:** from "add passes at inference" to "train for a stated depth/traffic mix, then prove it pays end-to-end." From "halting saves compute" to
  "show reuse, cache, and scheduling savings survive in service."
- **No change where evidence is absent:** conventional Transformers with explicit reasoning, tool use, and retries remain the baseline at matched cost — the
  AIME result (baseline ahead despite flatter slope) warns against adopting looping on slope alone.

## Verdict

A strong survey and evaluation discipline, but not yet a production recipe: wins are conditional, headline adaptive gains shrink under matched accounting,
serving is fragile, and much evidence is synthetic, single-checkpoint, or preprint-stage.

Run one bounded pilot — selective sharing or a fixed-depth looped variant on a single measurable task, against a conventional baseline at equal total budget,
judged on whole-workload cost, per-exit corrections/new errors, tail latency, and safety, with explicit traces retained where auditability matters. Do not adopt
adaptive latent depth broadly until it survives recomputation, cache, batching, and tail costs.

**trial**
