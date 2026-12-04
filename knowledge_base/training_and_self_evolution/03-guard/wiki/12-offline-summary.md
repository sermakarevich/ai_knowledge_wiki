> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Offline Summary (Table 4)
**In one sentence:** Table 4 summarizes offline self-reviewer calibration and Soft-HURT gate fidelity with zero oracle labels exposed during adaptation, showing GUARD beating the reference on hosted accuracy, official accuracy, rank concordance, and 19/19 non-regressive execution-gated promotions.
## Key points
- Initial vs. final hosted ACC / Solved (N=43): 75.98/48.84% (Ref./1-L) vs. 80.80/58.14% (GUARD).
- Official ACC L1-fail vs. L1-pass (4,059 test tasks): 45.97% vs. 73.90% (82.6% NPV), where NPV = negative predictive value.
- PAST playbook rank concordance (169 pairs): 50.0% vs. 82.2% (75.6% strict).
- Execution-gated promotions with Δtest ≥ 0: 19/19 for GUARD (15 >0, 4 ties), with no oracle labels exposed during adaptation.
- Same gate without Analyze (16 local stages): Ref. promotes 4 with 2/5 regressions vs. GUARD promotes 4 with 0/5 regressions.
- Bypassing Soft-HURT on Calendar v3: −6.98pp solve-rate drop vs. 0.00pp because GUARD rejects the candidate.
- Removing Analyze in a 236-task five-domain ablation drops macro ACC −7.33pp (66.46% → 59.13%); removing Soft-HURT drops −10.35pp (66.46% → 56.11%, regressing 3/5 domains vs. 0/5).
---
## Table 4 — calibration and gate fidelity
**Covers:** offline evaluation summary (Table 4)

Table title in chunk:

> "Table 4 | Summary of offline self-reviewer calibration and Soft-HURT gate fidelity (zero oracle labels exposed during adaptation; NPV = negative predictive value; full 9-row audit in Table C.6)."

| Calibration / Gate Check (Sample N) | Ref. / 1-L | GUARD |
|---|---|---|
| Initial vs. final hosted ACC / Solved (43) | 75.98/48.84% | 80.80/58.14% |
| Official ACC: L1-fail vs. L1-pass (4,059 test) | 45.97% | 73.90% (82.6% NPV) |
| PAST playbook rank concord. (169 pairs) | 50.0% | 82.2% (75.6% strict) |
| Exec.-gated promotions Δtest ≥ 0 | — | 19/19 (15 >0, 4 ties) |
| Same gate w/o Analyze (16 local stages) | 4 prom., 2/5 ↓ | 4 prom., 0/5 ↓ |
| Bypassing Soft-HURT on Calendar v3 | −6.98pp Solv. | 0.00pp (rejected) |

Footnote in chunk:

> "†Δtest: held-out score of a promoted harness minus W0 on the active cohort/group of the promoted stage/block (at Hv3 on hosted Calendar, where W3=W1; CSM v2's delta over CSM v1 is not separately tabulated)."

## Execution-gated promotions breakdown
**Covers:** offline evaluation summary (Table 4)

- Verbatim claim: "Execution-gated suites give 19/19 Δtest ≥ 0 (15/19 >0): 9/9 Drift Gauntlet blocks (6 >0 [+3.33 to +16.67pp], 3 ties; Table C.4), 5/5 EvoHarnessBench stages (hosted v1 +8.01, CSM v1/v2 +4.17/+3.84, HR v1 +1.90pp, ITSM v1 0.00pp tie), and 5/5 prof. role promotions (PRBench R1 Finance/Legal +28.57/+5.77pp; FinRate R1–R3 +6.25/+12.50/+12.50pp)."
- Verbatim claim: "Critic-scored PAST-Bench (24/24 admitted) lifts 12-family Task 0.372 → 0.854 (all 12/12 > W0)."
- Calibration detail in chunk: "near-zero mean bias (−0.012, MAE = 0.131, r =0.369) and 82.2% within-family concordance (75.6% non-tied, r =0.432)."
- Verbatim claim: "Under active-cohort Δtest vs. W0, all 19/19 execution-gated Soft-HURT promotions across Drift Gauntlet (9/9), EvoHarnessBench (5/5), and the professional suites (5/5) satisfy Δtest ≥ 0 (15/19 strictly >0 and 4/19 0.00pp ties; Table 4 note), whereas bypassing Soft-HURT on a rejected local Calendar v3 candidate lowers held-out accuracy and solve rate."

## Analyze / Gate ablations quoted in chunk
**Covers:** offline evaluation summary (Table 4)

- Setting: "five-domain teacher–student Analyze/Gate component ablation (236 tasks; Table C.7)".
- Verbatim claim: "removing Analyze (1 − obey, no pinning or contrasts) drops macro ACC by −7.33pp (66.46% → 59.13%, promoting 4 stages that regress multi-stage skill domains), and removing Soft-HURT drops macro ACC by −10.35pp (66.46% → 56.11%, regressing 3/5 domains vs. 0/5)."
- Single-model check in chunk: "Under single-model Gemini 4 on dual-axis EvoHarnessBench ITSM (N =132 test tasks, Nrep =3; Table C.8), parallel M =2 candidate pooling (81.08% ACC; BWT +0.61%) beats matched-budget sequential M =1, 2T search (78.85%, +2.23pp, p=0.0267; 64% fewer rejected gate rounds) and single-candidate M =1, T (77.20%, +3.88pp, p=0.0029)."
