[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix Results Tables: Memory Efficiency, Generalization, and Recursive Evolution
**In one sentence:** The Mem-Gallery-trained policy makes smaller memory banks that still score higher than UniversalRAG, transfers gains to seven unseen settings, gains most from source pixels on visually dependent MemEye, and improves further through recursive revision in five of seven unseen settings.
## Key points
- Learned banks are smaller than UniversalRAG in 12 of 14 histories with a median per-history token reduction of 48.4% over all 14 histories, yet reach higher judge scores at the dataset level.
- On MemEye, bank size relative to UniversalRAG varies across histories while relative judge stays about 10% higher, so the gain comes from what the bank stores rather than storing more.
- The learned policy gains on questions whose evidence appeared long before, showing early observations remain accessible; evidence-age bins are assigned after inference, leave retrieval unchanged, and compare question groups rather than measure memory decay since each bin holds a different group of questions.
- Reused on seven unseen settings, the Mem-Gallery policy improves over the matched MemRSI-Env manager in every setting, with the largest gains on MemLens (+10.4), LME-v2 Enterprise (+11.3), and PersonaMem (+11.1), suggesting the construction policy matters most when raw history is hardest to organize.
- Restoring linked source pixels while fixing memory text, captions, and retrieval adds 32.6 judge points on MemEye but changes Mem-Gallery (+0.7) and LoCoMo (+0.2) little, because MemEye depends on fine visual details that captions and compressed descriptions do not recover.
- SC-GRPO training on Mem-Gallery lifts most settings above MemRSI-Env, recursive revision adds further gains in five of seven unseen settings, and with both MemRSI is above MemRSI-Env on all eight settings.
- Revision driven only by multimodal Mem-Gallery transfers best to other multimodal settings (MemEye and LongMemEval-v2 Web gain most), while the two settings without revision gain — LoCoMo (−0.1) and LongMemEval (−2.6) — rest mainly on text.
---
## Memory efficiency and evidence age (Fig. 9)
**Covers:** Figure 9; Memory efficiency and evidence age paragraph

Figure 9 caption (verbatim): "Evidence age and memory efficiency (Mem-Gallery-trained policy). (a–c) Mean judge and standard error by age of the latest source round. (d) Median per-history token reduction (48.4% over all 14 histories) and (e) relative judge against UniversalRAG, where 100% means equal quality. Parentheses count histories with smaller banks."

- "Compared with UniversalRAG, the learned banks are smaller in 12 of 14 histories and reach higher judge scores at the dataset level (Fig. 9)."
- "On MemEye, bank size relative to UniversalRAG varies across histories, yet the relative judge stays about 10% higher, indicating that the gain comes from what the bank stores rather than from storing more."
- "Evidence-age bins are assigned after inference and leave retrieval unchanged."
- "The learned policy gains on questions whose evidence appeared long before, showing that early observations remain accessible; since each bin holds a different group of questions, the bins compare question groups rather than measure memory decay (Fig. 9)."

## Transfer gains on unseen settings (Fig. 10, B.2 RQ2)
**Covers:** Figure 10; Section B.2 Generalization and Source Evidence (RQ2), Transfer gains

Figure 10 caption (verbatim): "Gains of the Mem-Gallery policy over MemRSI-Env (points). Blue: training benchmark; green: seven unseen settings. *PersonaMem uses normalized MCQ exact match; the other settings use the judge score."

Gains over matched Env (points):

| Setting | Gain |
|---|---|
| Mem-Gallery | +4.2 |
| LME-v2 Enterprise | +11.3 |
| PersonaMem* | +11.1 |
| MemLens | +10.4 |
| MemEye | +5.1 |
| LongMemEval | +4.8 |
| LoCoMo | +3.1 |
| LME-v2 Web | +1.5 |

- "The Mem-Gallery policy is reused on seven unseen settings and compared with the matching MemRSI-Env manager in each (Fig. 10)."
- "Every setting improves, and the largest gains appear on MemLens, LongMemEval-v2 Enterprise, and PersonaMem, whose histories are long or heterogeneous."
- "This suggests that the learned construction policy matters most when the raw history is hardest to organize."

## Visual evidence and source pixels (Fig. 11, Table 5, Table 6)
**Covers:** Figure 11; Visual evidence paragraph; Table 5; Table 6

Figure 11 caption (verbatim): "Contribution of source images. (a) Judge scores with and without linked pixels; memory text, captions, and retrieval are unchanged. (b) MemEye gains in judge score, rounded accuracy (grades of at least 0.5), token F1, and exact match. Memory comes from the Mem-Gallery-trained policy."

Pixel ablation (judge points):

| Setting | Gain from restoring source pixels |
|---|---|
| MemEye | +32.6 |
| Mem-Gallery | +0.7 |
| LoCoMo | +0.2 |

MemEye gains by metric (points): Judge +32.6, Rounded acc. +33.4, Token F1 +28.1, Exact match +22.2.

Table 5 Transfer of candidate revisions (judge %, 9B answer agent; E4 selected on Mem-Gallery; A9 and A10 both start from E4; MemEye 1,030 questions, LoCoMo 1,174 questions):

| Policy | Source decision | Mem-Gallery | MemEye | LoCoMo |
|---|---|---|---|---|
| SC-GRPO (starting point) | Starting point | 85.62 | 66.53 | 71.98 |
| MemRSI (E4) | Retained | 88.03 | 69.73 | 71.87 |
| Ordered-prefix candidate (A9) | Not retained | 85.74 | 68.59 | 71.59 |
| Trunk/branch candidate (A10) | Not retained | 87.21 | 70.70 | 71.12 |

Table 6 MemRSI-Env, SC-GRPO, and MemRSI on source and unseen settings (both trained policies use Mem-Gallery only; seven unseen settings excluded from proposal and selection; PersonaMem uses normalized MCQ exact match, others judge score; Change = MemRSI minus SC-GRPO):

| Benchmark | MemRSI-Env | SC-GRPO | MemRSI | Change |
|---|---|---|---|---|
| Mem-Gallery (source) | 83.8 | 85.6 | 88.0 | +2.4 |
| MemEye | 64.6 | 66.5 | 69.7 | +3.2 |
| MemLens | 52.7 | 62.4 | 63.1 | +0.7 |
| LME-v2 Web | 52.4 | 50.1 | 53.9 | +3.8 |
| LME-v2 Enterprise | 41.4 | 51.0 | 52.7 | +1.7 |
| PersonaMem | 61.6 | 70.5 | 72.7 | +2.2 |
| LoCoMo | 68.8 | 72.0 | 71.9 | −0.1 |
| LongMemEval | 76.8 | 84.2 | 81.6 | −2.6 |

- "With memory text, captions, and retrieval rankings fixed, only access to the linked source pixels is varied (Fig. 11)."
- "Restoring the pixels adds 32.6 judge points on MemEye, while Mem-Gallery and LoCoMo change little."
- "MemEye questions depend on fine visual details that captions and compressed descriptions do not recover, so the source links let the manager consolidate memory without losing evidence that an abstraction may omit."

## Recursive evolution (B.3 RQ3, Table 7 excerpt)
**Covers:** Section B.3 Recursive Evolution (RQ3), Transfer of revisions; Table 7 9B revision attempts (rows in this chunk)

- "Table 6 follows each setting from the Memory Environment through SC-GRPO to recursive revision."
- "SC-GRPO training on Mem-Gallery lifts most settings above MemRSI-Env, recursive revision adds further gains in five of the seven unseen settings, and with both, MemRSI is above MemRSI-Env on all eight."
- "Revision is driven only by Mem-Gallery, which is multimodal, and its gains transfer best to the other multimodal settings: MemEye and LongMemEval-v2 Web, which keeps its browser screenshots, gain the most."
- "The two settings without a revision gain, LoCoMo and LongMemEval, are conversational benchmarks whose questions rest mainly on text: LongMemEval has no images, and removing the source pixels barely changes LoCoMo (Fig. 11)."
- "Two rejected candidates show that selection on one benchmark does not always pick the best revision for another (Table 5). A10 falls short of E4 on Mem-Gallery and is therefore not retained, but it scores highest on MemEye; A9 is below E4 on all three benchmarks."
