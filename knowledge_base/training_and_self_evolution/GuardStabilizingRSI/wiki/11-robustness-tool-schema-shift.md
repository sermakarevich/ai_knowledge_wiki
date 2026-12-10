[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Robustness Under Tool-Schema Shift (Drift Gauntlet)
**In one sentence:** Under single-model Gemini 4, GUARD is the only arm whose stream-mean accuracy never decreases across all 12 continual block transitions, reaching 73.22% final mean with top plasticity (+4.55pp) and 0.00pp post-block forgetting.
## Key points
- Drift Gauntlet stress-tests self-evolving harnesses across unannounced workflow, topic, domain, and compound shifts without boundary resets (Table 3 and Figure 5, per-group trajectories in Figure C.2).
- GUARD incurs 0/12 stream-mean drops: 65.00 → 70.00 → 70.00% on workflow; 67.78 → 67.78 → 68.89 → 70.00% on topic; 76.05 → 78.69 → 78.69 → 78.69% on domain; 70.84 → 71.67 → 71.67 → 74.17 → 74.17% on compound.
- Stage-normalized macro gain rises at every checkpoint (0.00 → +2.12 → +2.40 → +3.30pp), ranking first, with Final Mean 73.22% (0.82pp above GEPA, about three task-equivalents of 360 held-out rollouts), ΔK +3.30pp positive on all 4/4 streams, and Δ̄ +2.71pp.
- Every evolving baseline suffers 3–8 block drops out of 12: Hermes+ decays (+1.76 → +0.91 → +0.40pp), RRSI falls below W0 (+0.80 → −0.65 → −2.00pp), GEPA dips −1.35pp at Block 2 (+2.94 → +1.59 → +2.48pp), Meta-Harness drops −1.65pp below W0 at Block 1 (−20.00pp pre-block interference on workflow drift).
- Plasticity P and stability S are strongly negatively correlated across the 16 (baseline, stream) runs (Pearson r = −0.82, reported descriptively because P and S share checkpoint cells); GUARD lies above this trend with +4.55pp plasticity and 0.00pp post-block forgetting.
- Mechanism: GUARD keys sections to pre-execution observable tool/schema signatures (0 prior-signature characters overwritten), gates updates against same-signature Vitter reservoir replay tasks (promoting 9/12 blocks, rejecting 3/12 opposing-drift overwrites where hurt equaled lift), and Soft-HURT rejects both regressive overwrites on workflow and compound drift where opposing blocks share the bfcl signature.
- Controls: granting the same pre-execution signature routing to GEPA (71.55%, F = −2.78pp) and Meta-Harness (71.08%) still leaves GUARD ahead (73.22%), while a single-global-playbook GUARD ablation without signature routing still achieves 72.35% Final Mean, Δ̄ = +2.25pp, and F = 0.00pp.
---
## Drift Gauntlet setup
**Covers:** robustness bench: tool-schema shifts within episodes (Drift Gauntlet continual results, Table 3 / Figure 5)

> "Drift Gauntlet [5] stress-tests whether self-evolving harnesses can accumulate capabilities across unannounced workflow, topic, domain, and compound shifts without boundary resets."

Results are reported "under single-model Gemini 4" with "per-group trajectories in Figure C.2".

## Monotonic gains: GUARD never drops
**Covers:** Table 3 and Figure 5(a)–(b): stream-mean trajectories and macro continual metrics

> "GUARD is the only arm whose stream-mean accuracy never decreases: across all 12 continual block transitions, GUARD incurs 0/12 stream-mean drops"

| Stream | Stream-mean trajectory |
|---|---|
| Workflow | 65.00 → 70.00 → 70.00% |
| Topic | 67.78 → 67.78 → 68.89 → 70.00% |
| Domain | 76.05 → 78.69 → 78.69 → 78.69% |
| Compound | 70.84 → 71.67 → 71.67 → 74.17 → 74.17% |

Stage-normalized macro gain and headline metrics:

| Metric | Value |
|---|---|
| Macro gain trajectory (t = 0, Block 1, Block 2, Final) | 0.00 → +2.12 → +2.40 → +3.30pp |
| Final Mean | 73.22% (0.82pp above GEPA, about three task-equivalents of 360 held-out rollouts) |
| Terminal gain ΔK | +3.30pp, positive on all 4/4 streams |
| Mean trajectory gain Δ̄ | +2.71pp |

Figure 5 caption (verbatim in chunk):

> "Figure 5 | Drift Gauntlet [5] continual RSI under single-model Gemini 4 (four drift streams). (a) Stage-normalized macro gain trajectory across continual checkpoints (t = 0, Block 1, Block 2, Final): GUARD is the sole method improving monotonically (0.00 → +2.12 → +2.40 → +3.30pp). (b) Macro continual metrics breakdown (ΔK, Δ̄, plasticity P, post-block retention F, where 0.00pp denotes zero forgetting). (c) Plasticity P vs. post-block forgetting loss −F: GUARD lies above the baseline plasticity–stability trend, combining top plasticity (+4.55pp) with 0.00pp post-block forgetting."

## Baselines decay and the plasticity–stability trade-off
**Covers:** Figure 5(c): baseline trajectories, plasticity P vs. forgetting F

Every evolving baseline suffers 3–8 block drops out of 12:

| Baseline | Trajectory |
|---|---|
| Hermes+ | peaks at Block 1 before decaying (+1.76 → +0.91 → +0.40pp) |
| RRSI | falls below W0 (+0.80 → −0.65 → −2.00pp) |
| GEPA | dips −1.35pp at Block 2 (+2.94 → +1.59 → +2.48pp) |
| Meta-Harness | drops −1.65pp below W0 at Block 1 (−20.00pp pre-block interference on workflow drift) |

> "Consistent with [5], plasticity P and stability S are strongly negatively correlated across the 16 (baseline, stream) runs (Pearson r = −0.82, reported descriptively because P and S share checkpoint cells)."

Contrasting failure modes quoted in chunk:

- "high-plasticity RRSI (P = +4.49pp) suffers severe post-block forgetting (F = −8.11pp, −20.00pp on opposing BFCL-Miss → BFCL-Base)"
- "GEPA's monolithic 4,200-char prompt rewrite compresses prior-block character share on compound drift (BIRD-Code 100% → 28.5%; BFCL-Miss 49.4% → 22.4% once BFCL-Base arrives, dropping BFCL-Miss accuracy 73.33% → 66.67%)"

## Why GUARD keeps plasticity without forgetting
**Covers:** signature-keyed sections, same-signature gating, Soft-HURT, routing controls

- Keys sections to pre-execution observable tool/schema signatures (0 prior-signature characters overwritten).
- Gates updates against same-signature Vitter reservoir replay tasks, "promoting 9/12 blocks, including in-round [iff] repair on ScienceWorld to reach 82.73%, and rejecting 3/12 opposing-drift overwrites where hurt equaled lift".
- Result: "both top plasticity (+4.55pp) and 0.00pp post-block forgetting across all four streams, with only mild pre-block caution before opposing tool conventions are observed."
- "On workflow and compound drift, where opposing blocks share the bfcl signature, Soft-HURT directly rejects both regressive overwrites (worked example in Box C.1)."
- Symmetric routing control (Appendix B): "granting the same pre-execution signature routing to GEPA (71.55%, F = −2.78pp) and Meta-Harness (71.08%) leaves GUARD ahead across all four streams (73.22%)".
- Single-global-playbook GUARD ablation without signature routing "still achieves 72.35% Final Mean, the highest global trajectory gain (Δ̄ = +2.25pp), and zero post-block forgetting (F = 0.00pp)."
