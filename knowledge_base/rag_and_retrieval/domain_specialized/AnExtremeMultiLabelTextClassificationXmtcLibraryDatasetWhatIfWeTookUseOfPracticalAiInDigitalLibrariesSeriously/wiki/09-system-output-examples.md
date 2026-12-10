[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# System Output Examples for Qualitative Analysis
**In one sentence:** Detailed System 2 and System 3 output examples show close-but-unmapped LLM suggestions failing GND linking and low-training-frequency subjects driving false negatives, with micro-average recall of 0.49 when only truly missing (FNM) aspects are counted.
## Key points
- For record-ID 3A1007389885 ("Recent advancements in airborne radar signal processing"), the gold standard lists 6 subjects: Störsender (gnd:4273774-6), AWACS (gnd:4309079-5), Raum-Zeit-Signalverarbeitung (gnd:4834654-8), Bordradar (gnd:4456131-3), Zielerkennung (gnd:4190792-9), and Täuschung (Militär) (gnd:4184333-2).
- LLM-suggested "Spoofing" closely matches Täuschung (Militär) and "Luftfahrtradar" matches AWACS/Bordradar, but neither exists directly in the GND so they are matched to wrong GND entities as unknown-in-GND concepts.
- Out of 43 truly erroneous suggestions in the sample, 11 are classified as MEU and 5 as MEA; proposed remedies are fine-tuning the ranking stage, stricter cosine-similarity filtering, and reusing filtered suggestions as GND synonym/new-concept candidates.
- System 3 (Annif) analysis on 50 test-set documents covers 250 top-5 predicted terms versus 161 ground-truth subjects, yielding 91 true positives and 70 false negatives, subdivided into 61 FNM (of which 25 are FNM5, present only in top-20) and 9 FNC.
- For record-ID 3A168734406X ("Dynamic term structure modeling beyond the paradigm of absolute continuity"), only Semimartingal (gnd:4180967-1) among the top-5 is a true positive; the other four are rated by experts as 3× relevant (Y) — Kreditrisiko, Kreditmarkt, Zinsstrukturtheorie — and 1× technically correct but irrelevant (I) — Modellierung.
- The same document's 5 gold subjects (Arbitrage freq 0 = FNM; Semimartingal freq 4 = TP; Ausfallrisiko freq 4 = FNM5; Zinsstruktur freq 1 = FNC with related Zinsstrukturtheorie predicted; HJM-Modell freq 1 = FNM5) all have train frequencies of 0–4, illustrating low-frequency prediction difficulty.
- Figure 5 shows false negatives dominate in low-frequency bins 0, 1, and 4–7 while true positives dominate from bins 8–15 upward (bin 2–3 is an outlier where TPs dominate), because only one of three ensemble algorithms (MLLM) can predict zero-shot subjects while Omikuji and XTransformer require subject-specific training data.
---
## Table 8 / Table 9: System 2 output and gold standard for 3A1007389885
**Covers:** System output examples for qualitative analysis (Table 8)

Table 8 presents System 2 output for record-ID 3A1007389885 "Recent advancements in airborne radar signal processing : emerging research and opportunities" with error-category annotation. Table 9 shows the gold-standard annotations for the same document:

| Gold-standard term | GND identifier |
|---|---|
| Störsender [jamming transmitter] | gnd:4273774-6 |
| AWACS [airborne warning and control system] | gnd:4309079-5 |
| Raum-Zeit-Signalverarbeitung [space-time signal processing] | gnd:4834654-8 |
| Bordradar [on board radar] | gnd:4456131-3 |
| Zielerkennung [target recognition] | gnd:4190792-9 |
| Täuschung (Militär) [deception (military)] | gnd:4184333-2 |

> "We see that the LLM-suggested candidate Spoofing is a close match to the concept Täuschung (Militär), and Luftfahrtradar is close to both AWACS and Bordradar. However, as Spoofing and Luftfahrtradar do not exist directly in the GND, these terms get matched to the wrong entities in the GND."

> "In these cases, the LLM suggested concepts that are unknown in the GND."

Error summary and remedy:

> "Out of the 43 truly erroneous suggestions in our sample, 11 may be classified as MEU and 5 may be classified as MEA."

> "Fine-tuning of the ranking stage and stricter filtering based on cosine similarity might help alleviate such errors in the future. Suggestions removed in such a filtering step could also be used as candidates for new subject terms in the GND that need to be added to the vocabulary (as synonyms or new concepts). The problem of resolving ambiguity remains a severe challenge."

Recall definition given in chunk:

> "If we only count FNM as truly missing aspects, we find a micro average recall of Rec = TP / (TP + FNM) = 0.49"

## System 3 detailed error analysis
**Covers:** System output examples for qualitative analysis (Table 8)

> "In a close examination of the 50 test-set documents that were also rated by the experts during qualitative evaluation and their top-5 subjects predicted by System 3 (Annif) (Suominen et al., 2025) (250 predicted subject terms in total), as well as their TIBKAT ground-truth subjects (161 in total), we found 91 true positives and 70 false negatives."

Additional category defined:

> "FNM5: aspect missed by the top-5 predictions but present in the subsequent top-20 predictions (subcategory of FNM)"

> "Using this classification, we found 61 cases of FNM, of which 25 were FNM5; that is, the subject did not appear among the top-5 predictions, but was present further down the list of the top-20 predictions. We also found 9 cases of FNC."

Note from chunk: "Opposed to System 1 and System 3, System 2 has a dynamically regulated number of suggestions per record, typically fewer than five. It is therefore irrelevant to analyze whether an aspect was matched later in the ranking, as for the other systems."

## Tables 11 / 12: System 3 top-5 output and gold standard for 3A168734406X
**Covers:** System output examples for qualitative analysis (Table 8)

Table 11 — System 3 top-5 output for record-ID 3A168734406X "Dynamic term structure modeling beyond the paradigm of absolute continuity" with expert evaluations and error-category annotation:

| Prediction | GND identifier | Eval. | Error Cat. |
|---|---|---|---|
| Kreditrisiko [credit risk] | gnd:4114309-7 | Y | FP, but relevant |
| Kreditmarkt [credit market] | gnd:4073788-3 | Y | FP, but relevant |
| Zinsstrukturtheorie [term structure theory] | gnd:4117720-4 | Y | FP, but relevant |
| Modellierung [modelling] | gnd:4170297-9 | I | FP, technically correct |
| Semimartingal [semimartingale] | gnd:4180967-1 | Y | TP |

Table 12 — Gold-standard subjects for record-ID 3A168734406X with train-set frequencies and error-category annotation:

| Gold-standard subject | GND identifier | Freq. | Error Cat. |
|---|---|---|---|
| Arbitrage [arbitrage] | gnd:4002820-3 | 0 | FNM |
| Semimartingal [semimartingale] | gnd:4180967-1 | 4 | TP |
| Ausfallrisiko [default risk] | gnd:4205942-2 | 4 | FNM5 |
| Zinsstruktur [term structure] | gnd:4067855-6 | 1 | FNC |
| HJM-Modell [HJM model] | gnd:4642940-2 | 1 | FNM5 |

Interpretation stated in chunk: only Semimartingal appears in both lists and counts as a true positive; three other predictions were considered relevant (Y) and one technically correct but irrelevant (I); from the gold perspective, Arbitrage was not predicted at all, Ausfallrisiko and HJM-Modell appeared only within the remaining top-20, and Zinsstruktur was not predicted but the closely related Zinsstrukturtheorie was among the top-5. All five gold subjects have train frequencies 0–4, "makes it challenging to predict them using System 3, which mostly relies on models that learn to distinguish each individual subject based on patterns in the training data."

## Figure 5: Train-frequency distribution
**Covers:** System output examples for qualitative analysis (Table 8)

Figure 5 shows a histogram of subjects binned by training-set frequency and split into true positives and three false-negative subtypes (FNM5 separated from remaining FNM; also FNM excluding FNM5 and FNC).

> "For the low-frequency bins 0, 1, and 4–7, false negatives dominate over true positives. In the higher frequency bins from 8–15 upwards, true positives are more common than false negatives. Bin 2–3 is an outlier in this pattern where true positives dominate despite the low training-set frequency."

> "This is expected, because out of the three algorithms that form the ensemble, only one (MLLM) is capable of predicting zero-shot subjects, while the other two algorithms (Omikuji and XTransformer) rely on subject-specific training data and therefore cannot predict low-frequency subjects very well, or indeed at all in the zero-shot case."

Proposed improvement: "including more methods focused on predicting low-frequency terms, for example by matching document text to GND subjects via embeddings as in System 1, or by using off-the-shelf LLMs to suggest possible candidate subjects as in System 2."
