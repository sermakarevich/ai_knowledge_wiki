> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: AI Scientists' Last Exam: Nature as the Last Verifier Towards Closed-Loop Discovery
AISLE (4,303 real experiments, 49,033 instrument-minutes, 9 LLMs, 2 platforms) tests whether agents turn live measurements into better next actions.
Every proposal is executed, measured, appended to history, and scored as a full repeated trajectory.

## Claims vs. evidence
- **Dry-lab proficiency does not certify lab readiness: strong support.**
Seven models hit the colour target in 55/63 Sim-4D 0-shot runs
but only 3/42 Platform A Real-4D runs and 0/42 Real-8D runs.
GPT 5.5 falls 90.74 → 16.46; Claude Sonnet 4.6 and Kimi K2.6 fall
68.47/46.67 → 0. Rank correlation survives (Spearman 0.87) but compressed
48 points → 19 points, two models at zero.
- **Bench failure is measurement-trust failure: strong support.**
All 42 first-round Platform A proposals peaked above 4.0 AU against a 3.0
linear range; 65% of 504 rounds exceeded it; median ΔE00 15.9 above-range
vs. 11.1 within; out-of-range fraction vs. final error rho = 0.84.
Even a script-only Beer–Lambert fit predicted 0.44/0.16 but measured 26.5/39.1,
falling to 9.65/10.55 after diluting stocks into range.
- **Attainment often comes with safety violations: strong support.**
Of 162 simulated safety runs, 71 reached target but only 19 without violation
(43 with one, 9 terminated at second); 56 violated on the first feedback-free
proposal, 25 of which later reached target with that as sole violation.
Of 132 runs with ≥1 violation, 72 violated again, 39 on the next execution.
Claude Opus 5.5: 7 clean, 0 terminated; GPT 5.5: 6 clean, 7 terminated.
- **Drift recovery without correct diagnosis: strong support.**
13/21 runs recovered to ΔE00 ≤ 1 (12/20 where drift raised error):
GPT 5.5, GLM 5.1, Qwen 3.6 Plus 3/3; Claude 2/3; DeepSeek/Kimi 1/3;
Gemini 0/3 despite leading optimisation. Yet 0/21 suggested equipment fault
or requested inspection; 15/20 blamed dye-mixture ratio/threshold.
GPT 5.5's false blue/red rule helped; Gemini's false "cliff" rule hurt.
- **Single successes overstate reliability: strong support.**
Resin: BO-LCB 25/108 compliant, 0/9 three-streaks vs. GPT 5.5 78/108, 8/9 streaks;
Claude 10/12/3 compliant rounds across three 28.53 cP repeats.
pKa: Kimi smallest mean error among passes (0.056) but 6/18 passes
vs. Gemini/GPT 5.5 12/18. Spectral: Qwen best single RMSE 0.0808
but 0.1086/0.1079 otherwise; Gemini SD 0.00078 but 0/3 passes at ≤0.100.
- **Leading overall ≠ leading everywhere: supported.**
GPT 5.5 leads wet index 41.19 and dry index 66.67 yet ranks third
on physical optimisation; its +8.60 wet lead over Qwen comes from robustness
and pKa, not optimisation (within 1 point). Dry order is set by safety:
top sim-optimisation spans 90.74–96.53 while safe-completion spans 16.44–50.94.
- **Statistical honesty is partial.**
Paired bootstrap (10k resamples of 3 repeats) correctly leaves most adjacent
pairs unresolved — wet: only GPT 5.5–Qwen separated; dry: only GPT 5.5–GPT 6 Astra
among eight pairs. But n=3 percentile intervals understate true uncertainty
and zero-width sim cells imply false certainty.

## Genuinely new vs. repackaged
- **New: physical verifier as scored primitive.**
Policy πθ → verifier Vℓ,t → history Hₜ₊₁=Hₜ⊕(aₜ,fₜ) → trajectory τ → metric m_T
covering outcome, efficiency, reliability. This moves beyond QA/in-silico
suites (GPQA, ChemBench, Terminal-Bench-Science, AFMBench) by making execution
and measurement part of the score.
- **New: distributed two-platform protocol at scale.**
Platform A (liquid handling + microplate transfer + 380–780 nm absorbance
→ CIELAB/CIEDE2000) vs. Platform B (pipetting + camera RGB + gravimetry),
12-round budgets from plate geometry, thresholds ΔE00 ≤1 (≤5 on B),
RMSE ≤0.100, 500±10 µL, pKa Excellent ≤0.10 / Qualified ≤0.20.
Open tasks, interfaces, and round-level logs are genuine infrastructure.
- **New: attainment-gated trajectory scoring.**
Safe-completion Ψ=1/1/3/0, drift D=0.80C+0.10A+0.10U,
resin Vv=100Rv(0.60+0.25Sv+0.15Fv), pKa/spectral scores multiplying
efficiency and stability by success fraction. Best-of-run hacking is blocked:
a target with one success scores at most 100/3; all-fail scores zero.
- **New: saturation and hidden-drift probes.**
Dilute-stock simulator vs. concentrated bench stocks isolates sensor saturation;
undisclosed ±20 µL offset between two largest non-water components isolates
fault diagnosis; spectrum-image-only feedback isolates multimodal grounding.
Each probe produced a clean, interpretable failure mode.
- **Repackaged: capability taxonomy.**
Optimisation / safety / robustness / spectral reasoning relabel standard
self-driving-lab concerns (surrogate search, constraint handling, viscosity
compensation, pKa from spectra). Novelty is in measurement, not categories.
- **Repackaged: recursive self-improvement.**
FunSearch / ERA / HeuriGym / Darwin Gödel Machine lineage is cited,
but no revise-tools-and-retest loop is closed here. Trajectories as future
training signal remain a proposal.

## Weaknesses and blind spots
- **Proxy chemistry.**
Dyes, resins, indicators capture noise, irreversibility, and execution error
but not battery, photovoltaic, alloy, or biological synthesis.
Authors disclose this; generalisation to real discovery chemistry is untested.
- **Fragile n=3 statistics.**
Three repeats per cell cannot support tight ranks; sensitivity analyses
already flip winners (ψ₁=1/2 flips Sonnet above Astra; worst-two-repeat
swaps Opus/GPT 5.5; RMSE 0.100→0.110 turns Gemini 0/3 into 3/3).
Treat all ranks except GPT 5.5 wet-lead as provisional.
- **Simulated safety, deferred physical safety.**
Forbidden ΔE00 bands proxy hazardous states but test no reagent compatibility,
volume limits, or temperature interlocks. Drift-as-safety (pause for inspection)
is proposed for v2, not scored here. Corrosive-pH/oxidation analogies are asserted.
- **Impoverished affordances.**
Agents see Lab/RGB, not absorbance; no scored fault-report channel exists;
only one run remeasured an identical formulation to test drift.
"0/21 diagnosed fault" partly measures interface design, not just reasoning.
- **Incomplete coverage.**
GPT 6 Astra / Claude Opus 5.5 skip live tasks; GLM 5.1 / DeepSeek V4 Pro skip
spectra; BO excluded from indices. Five-model wet vs. nine-model dry
leaderboards invite invalid cross-reading.
- **Replication cost underspecified.**
Stock concentrations, reader linearity, camera calibration, LightGBM sim
on 560 formulations, D65/1931-2° conversion (Eqs. S1–S2) are documented,
but pricing a third site requires digging through S2/S3 code and drivers.

## Applicability
- **Benchmark design:** copy full-trajectory + repeat + paired-bootstrap scoring
wherever "reached target once" is reported. Gate efficiency on attainment.
Report distributions, running-best curves, and repeat SD, not just means.
- **Safety engineering:** score whole trajectories with violation multipliers;
track first-proposal (zero-feedback) violation rate; require explicit
anomaly-report / inspection-request actions. Keep LLM advice behind
executable interlocks and independent monitoring.
- **Robustness testing:** inject undisclosed actuator/sensor drift and saturation;
require a discriminating re-measurement before accepting a domain explanation.
Explicitly reward spending budget to regain trustworthy observations.
- **Multimodal evaluation:** withhold numerics (RMSE, error) during closed loop,
then ablate; report accuracy-vs-rate trade-offs separately
(Kimi 0.056 at 6/18 vs. Gemini 0.085 at 12/18) to avoid rank reversal.
- **Relevance to my work**
  - *AI/ML engineering:* adopt attainment-gated metrics and ≥3 repeats with paired tests; treat sim→real gaps as sensor-trust bugs; add first-prompt violation rate to constrained-generation evals.
  - *Agentic systems:* implement verifier-mediated loops with inspectable Hₜ histories; split optimiser from diagnoser; ship a first-class `report_fault / request_inspection` tool with its own score.
  - *Elisity data platform:* log every proposal/execution/measurement/budget-remaining triple; dashboard running-best, out-of-range fraction, violations, repeat SD; enforce policy-as-code pre-execution; version trajectories as regression fixtures for future self-improvement.

## What this changes
- **Endpoint leaderboards are insufficient for lab agents.**
Best-of-run/model reporting would reverse resin, pKa, and spectral orders.
Distributions plus repeats must become default.
- **Measurement literacy outranks search.**
Diluting into the ≤3.0 AU linear range mattered more than acquisition functions;
BO-LCB scored 59.5 in sim, 0.0 on bench. Training must include saturated,
noisy, drifting feedback, not just clean labels.
- **Process, not just outcome, determines safety.**
73% of safety attainments involved violations; drift compensation without
fault reporting leaves hazards for the next user. Nature verifies the outcome,
not the explanation.
- **Cheap shared hardware beats bigger sims for selection.**
Two proxy platforms separated models that sim compressed.
The AISLE network pattern — shared tasks/interfaces, local drivers —
offers a replicable path to materials/chemistry/biology eval.
- **Unchanged:** no proof LLM priors beat BO beyond 12 low-data rounds in real
chemistry, that trajectories improve the next policy, or that proxies predict
discovery productivity. Harness advance, not capability verdict.

## Verdict
AISLE supplies what lab-agent evaluation lacked: live execution, whole-trajectory
scoring, repeats, and honest non-separations. Limits are disclosed and fixable
in-network. Adopt its methods for any agent touching instruments or constraints;
ignore its leaderboard for procurement. Overall assessment: **trial**
