[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Continual Drift Stream (K blocks)
**In one sentence:** Across four multi-block drift streams (workflow K=2, topic K=3, domain K=3, compound K=4), GUARD is the only method with zero forgetting on every stream while posting positive final gains of +2.22 to +5.00pp.
## Key points
- Workflow Drift (K=2, BFCL-Miss → BFCL-Base): GUARD reaches 70.00% final mean (+5.00pp ΔK, F=0.00pp, vector [70.00, 70.00]), matching GEPA's mean but with zero forgetting.
- Topic Drift (K=3, BIRD-F1 → BIRD-Code → BIRD-TP): GUARD reaches 70.00% (+2.22pp ΔK, F=0.00pp, vector [76.67, 80.00, 53.33]), tying Hermes+/MemToolAgent on mean with no forgetting.
- Domain Drift (K=3, ScienceWorld → BFCL-Base → BIRD-F1): GUARD reaches 78.69% (+2.64pp ΔK, F=0.00pp, vector [82.73, 76.67, 76.67]), below RRSI/GEPA/Meta-Harness means but with zero forgetting versus their negative stability terms.
- Compound Drift (K=4, BIRD-Code → BIRD-F1 → BFCL-Miss → BFCL-Base): GUARD reaches 74.17% (+3.33pp ΔK, F=0.00pp, vector [80.00, 76.67, 70.00, 70.00)), the highest final mean of all methods.
- Ungated RRSI forgets badly on workflow drift (−20.00pp forgetting, −16.67pp stability, final 60.00%) and compound drift (−3.33pp forgetting, final 65.84%).
- A rejected-overwrite case on workflow drift Block 2 shows Soft-HURT keeping W1: the candidate lifted the 24-task validation mean by 6.25pp but regressed four tasks with a 6.25pp hurt penalty, so it was logged to the rejection ledger while held-out BFCL-Miss stayed at 70.00%.
- Per-group dynamics (Figure C.2) state baselines show "sharp post-block drops once subsequent blocks arrive, whereas GUARD (bottom row) retains 100% of post-block gains (F = 0.00pp on all four streams)."
---
## Drift Gauntlet table (K blocks)
**Covers:** Continual Drift Stream (K blocks) table, arms No-Evolve through GUARD

| Stream (K) | Arm | Final Mean | ΔK | Δ̄ | Plast. P | Interf. I | Forget. F | Stab. S | Final Group Vector A[K,·] (%) |
|---|---|---|---|---|---|---|---|---|---|
| Workflow Drift (K=2): BFCL-Miss → BFCL-Base | No-Evolve (W0) | 65.00% | 0.00pp | 0.00pp | 0.00pp | 0.00pp | 0.00pp | 0.00pp | [53.33, 76.67] |
| | Hermes+ / MemToolAgent | 65.00% | 0.00pp | +2.50pp | +8.34pp | −3.34pp | −13.34pp | −8.34pp | [53.33, 76.67] |
| | RRSI [45] | 60.00% | −5.00pp | −1.67pp | +11.67pp | −13.34pp | −20.00pp | −16.67pp | [50.00, 70.00] |
| | GEPA [1] | 70.00% | +5.00pp | +5.00pp | +3.33pp | 0.00pp | +3.34pp | +1.67pp | [66.67, 73.33] |
| | Meta-Harness [20] | 63.33% | −1.67pp | −5.84pp | +8.33pp | −20.00pp | 0.00pp | −10.00pp | [53.33, 73.33] |
| | GUARD (Ours) | 70.00% | +5.00pp | +5.00pp | +8.34pp | −6.67pp | 0.00pp | −3.34pp | [70.00, 70.00] |
| Topic Drift (K=3): BIRD-F1 → BIRD-Code → BIRD-TP | No-Evolve (W0) | 67.78% | 0.00pp | 0.00pp | 0.00pp | 0.00pp | 0.00pp | 0.00pp | [76.67, 76.67, 50.00] |
| | Hermes+ / MemToolAgent | 70.00% | +2.22pp | +0.74pp | −1.11pp | +1.66pp | +1.66pp | +1.66pp | [76.67, 80.00, 53.33] |
| | RRSI [45] | 66.67% | −1.11pp | +1.85pp | −2.22pp | +4.17pp | −3.34pp | +0.42pp | [76.67, 73.33, 50.00] |
| | GEPA [1] | 67.78% | 0.00pp | +1.48pp | −2.22pp | +5.00pp | −1.66pp | +1.67pp | [76.67, 70.00, 56.67] |
| | Meta-Harness [20] | 68.89% | +1.11pp | +3.70pp | +1.11pp | +5.00pp | −4.99pp | 0.00pp | [76.67, 76.67, 53.33] |
| | GUARD (Ours) | 70.00% | +2.22pp | +1.11pp | +2.22pp | 0.00pp | 0.00pp | 0.00pp | [76.67, 80.00, 53.33] |
| Domain Drift (K=3): ScienceWorld → BFCL-Base → BIRD-F1 | No-Evolve (W0) | 76.05% | 0.00pp | 0.00pp | 0.00pp | 0.00pp | 0.00pp | 0.00pp | [74.80, 76.67, 76.67] |
| | Hermes+ / MemToolAgent | 76.26% | +0.21pp | +0.31pp | +0.96pp | +1.66pp | −1.78pp | −0.06pp | [75.43, 76.67, 76.67] |
| | RRSI [45] | 79.17% | +3.12pp | +0.42pp | +9.32pp | −4.17pp | −5.76pp | −4.96pp | [77.50, 76.67, 83.33] |
| | GEPA [1] | 79.31% | +3.26pp | +2.03pp | +8.41pp | −4.17pp | −2.72pp | −3.45pp | [77.93, 83.33, 76.67] |
| | Meta-Harness [20] | 79.29% | +3.24pp | +2.10pp | +4.53pp | −3.34pp | +1.40pp | −0.97pp | [81.20, 80.00, 76.67] |
| | GUARD (Ours) | 78.69% | +2.64pp | +2.64pp | +2.64pp | 0.00pp | 0.00pp | 0.00pp | [82.73, 76.67, 76.67] |
| Compound Drift (K=4): BIRD-Code → BIRD-F1 → BFCL-Miss → BFCL-Base | No-Evolve (W0) | 70.84% | 0.00pp | 0.00pp | 0.00pp | 0.00pp | 0.00pp | 0.00pp | [76.67, 76.67, 53.33, 76.67] |
| | Hermes+ / MemToolAgent | 70.00% | −0.84pp | +0.83pp | +2.50pp | +1.11pp | −8.89pp | −3.89pp | [80.00, 70.00, 50.00, 80.00] |
| | RRSI [45] | 65.84% | −5.00pp | −2.50pp | −0.83pp | −2.41pp | −3.33pp | −2.87pp | [76.67, 76.67, 40.00, 70.00] |
| | GEPA [1] | 72.50% | +1.66pp | +0.21pp | +1.67pp | +0.74pp | −3.33pp | −1.30pp | [73.33, 83.33, 56.67, 76.67] |
| | Meta-Harness [20] | 73.33% | +2.50pp | +0.62pp | −0.84pp | −1.48pp | +3.33pp | +0.93pp | [73.33, 76.67, 63.33, 80.00] |
| | GUARD (Ours) | 74.17% | +3.33pp | +2.08pp | +5.00pp | −0.74pp | 0.00pp | −0.37pp | [80.00, 76.67, 70.00, 70.00] |

## Rejected overwrite (workflow drift, Block 2)
**Covers:** chunk lines 29–33

> "(b) Rejected overwrite (workflow drift, Block 2, shared signature bfcl). After BFCL-Base arrived, the pool winner rewrote the shared section. On the 24-task validation buffer it lifted the mean score by 6.25pp but regressed four tasks (three BFCL-Miss reservoir replay tasks and one BFCL-Base task) with a hurt penalty of 6.25pp, so Soft-HURT kept W1 and logged the candidate to the rejection ledger. Held-out BFCL-Miss stayed at 70.00%, whereas the ungated RRSI rewrite lost 20.00pp on that group."

## Per-group dynamics (Figure C.2)
**Covers:** Figure C.2 caption and axes (BIRD-F1, BIRD-Code, BIRD-TP, BFCL-Miss, BFCL-Base, ScienceWorld; Topic/Workflow/Domain/Compound drift)

- Caption: "Figure C.2 | Per-group continual learning dynamics A[t,k] − Bk across all five evolving methods and four Drift Gauntlet scenarios under single-model Gemini 4 (shaded spans mark each group's active online adaptation block; layout following Figure 1 of [5])."
- Claim: 'Baselines exhibit sharp post-block drops once subsequent blocks arrive, whereas GUARD (bottom row) retains 100% of post-block gains (F = 0.00pp on all four streams).'
- GUARD row annotations on the figure: "ΔK=+2.2, F=0.0" (topic), "ΔK=+5.0, F=0.0" (workflow), "ΔK=+2.6, F=0.0" (domain), "ΔK=+3.3, F=0.0" (compound).
