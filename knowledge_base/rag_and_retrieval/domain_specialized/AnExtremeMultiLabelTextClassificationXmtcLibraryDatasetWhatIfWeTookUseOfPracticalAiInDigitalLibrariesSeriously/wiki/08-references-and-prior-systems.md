[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# System 1 and System 2 Detailed Error Analysis (References Fragment Included)
**In one sentence:** Manual review of 50 test documents shows System 1 (LA2 I2 F) misses many ground-truth labels because analogical reasoning outranks ontological reasoning in fusion while its optimistic tag-carryover creates false positives, and System 2 (KIFS Prompt) loses recall and creates false positives through LLM-to-GND mapping errors, so both need downstream filtering and re-ranking.
## Key points
- System 1 was qualitatively rated by subject-matter librarians on 50 test documents covering 161 gold-standard subjects, checking 20 predicted labels per document as Y (correct), I (technically correct but irrelevant), or N (incorrect).
- System 1 False Negative Rate (FNR) is 56.5% at k=20 predicted subjects per document and 73.2% for top-5 only, attributed in part to GND ontology size and subjective tagging when synonymous concepts exist.
- For System 1 top-5 only (250 suggestions on 50 documents), Table 6 counts 79 FNM plus 41 FNC = 120 false negatives total; 34.1% of FNs retrieved a closely matching synonym instead of the exact label while 65.8% were completely absent from top-5.
- Fusion failure mechanism OROR: document-to-document distances tend to be smaller than document-to-subject distances, so analogical-branch subjects outrank ontological-branch subjects; e.g. ground-truth label AWACS (gnd:4309079-5) was rank 22 in the ontological branch with Sim. 0.406 but excluded from fused top-5.
- False-positive mechanism FPAR: System 1 assumes all subject tags from the closest training documents in embedding space apply to the new document, but related documents need not share all subjects; Table 7 record 3A1007389885 shows Elektronische Gegenmaßnahme (Sim. 0.687, N) and Sonar (Sim. 0.652, N) as FPAR examples.
- System 2 (KIFSPrompt) produced 176 subject suggestions on the same 50 test documents, including 110 false positives: 40 rated relevant, 27 rated not relevant but technically correct, leaving 43 truly erroneous (39%).
- System 2 mapping errors are categorized as MEU (concept unknown in the GND) and MEA (concept ambiguous in the GND); e.g. LLM-suggested "Adaption" matched Anpassung (gnd:4128128-7) via alternative label instead of gold Adaptation (Literatur) (gnd:102289935X), and "Spoofing" mapped to betrügen (gnd:4554780-4) and "Luftfahrtradar" to Wetterradar (gnd:4270420-0).
- For System 2 on 50 documents with 162 gold-standard subjects, Table 10 counts 68 FNM plus 28 FNC = 96 false negatives total using the same false-negative categories.
---
## References fragment in chunk
The chunk body is predominantly appendices A–B plus a two-column reference list fragment, headed by "Osma Suominen, Juho Inkinen, Tuomo Virolainen, Moritz Fürneisen, Bruno P. Kinoshita, Sara Veldhoen, Mats Sjöberg, Philipp Zumstein, Robin Neatherway, and Mona Lehtinen. 2023. Annif." and "Liang Wang, Nan Yang, Xiaolong Huang, Linjun Yang, Rangan Majumder, and Furu Wei. 2024. Multilingual e5 text embeddings: A technical report. arXiv preprint arXiv:2402.05672."

Other entries visible verbatim:

- "Yukihiro Tagami. 2017. Annexml: Approximate nearest neighbor search for extreme multi-label classification. In Proceedings of the 23rd ACM SIGKDD international conference on knowledge discovery and data mining, pages 455–464."
- "T.T. Tanimoto. 1958. An Elementary Mathematical Theory of Classification and Prediction. International Business Machines Corporation."
- "Hadi Bayrami Asl Tekanlou, Jafar Razmara, Mahsa Sanaei, Mostafa Rahgouy, and Hamed Babaei" [truncated]
- "Ian EH Yen, Xiangru Huang, Wei Dai, Pradeep Ravikumar, Inderjit Dhillon, and Eric Xing. 2017. Ppdsparse: A parallel primal-dual sparse method for extreme classification. In Proceedings of the 23rd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, pages 545–553."
- "Ian En-Hsu Yen, Xiangru Huang, Pradeep Ravikumar, Kai Zhong, and Inderjit Dhillon. 2016. Pdsparse: A primal and dual sparse approach to extreme multiclass and multilabel classification. In International conference on machine learning, pages 3069–3077. PMLR."
- "Ronghui You, Zihan Zhang, Ziye Wang, Suyang Dai, Hiroshi Mamitsuka, and Shanfeng Zhu. 2019. Attentionxml: Label tree-based attention-aware deep model for high-performance extreme multi-label text classification. Advances in neural information processing systems, 32."
- "Hsiang-Fu Yu, Kai Zhong, Jiong Zhang, Wei-Cheng Chang, and Inderjit S Dhillon. 2022. Pecos: Prediction for enormous and correlated output spaces. Journal of Machine Learning Research, 23(98):1–32."
- "Jiong Zhang, Wei-Cheng Chang, Hsiang-Fu Yu, and Inderjit Dhillon. 2021. Fast multi-resolution transformer fine-tuning for extreme multi-label classification. Advances in Neural Information Processing Systems, 34:7267–7280."
- "Ruohong Zhang, Yau-Shian Wang, Yiming Yang, Donghan Yu, Tom Vu, and Likun Lei. 2023. Long-tailed extreme multi-label text classification by retrieval of generated pseudo label descriptions. In Findings of the Association for Computational Linguistics: EACL 2023, pages 1092–1106."

## A. System 1 Detailed Error Analysis
System described as "System 1 (LA2 I2 F) (Salfinger et al., 2025) on the test data set described in subsection 4.3."

False negatives defined as:

- "FNM: aspect completely missed by the system"
- "FNC: aspect missed, but closely matched by other predictions"

Table 6 as given:

| Error Category | Absolute Count |
|---|---:|
| FNM | 79 |
| FNC | 41 |
| False Negatives (total) | 120 |

Table 6 caption verbatim: "Distribution of false negatives for 250 subject suggestions from System 1 (5 predicted labels per test set document) on 50 test-set documents with 161 gold-standard subjects."

Interpretation stated verbatim in chunk: "34.1% of System 1's FNs did not retrieve the exact ground-truth label but instead a closely matching synonym, while 65.8% correspond to missing ground-truth concepts that are completely absent from System 1's top-5 predictions."

Systematic fusion error:

- "In System 1's implemented fusion strategy, analogical reasoning dominates."
- "document-to-document distances tend to be smaller than document-to-subject distances."
- "Subjects contributed from the ontological branch thus are typically ranked behind those from the analogical branch and therefore often do not make it into the fused list of top-k ranked subjects returned"
- Proposed fix: "need for developing a more sophisticated fusion strategy, which could include another downstream LLM-based relevancy filtering and re-ranking component, similar to System 2."

Error categories summarized as:

- "FPAR FP introduced by analogical reasoning"
- "OROR Correct result from ontological reasoning outranked after fusion with analogical results"

Table 7 example: "System 1's predictions for the test set record with ID 3A1007389885, 'Recent advancements in airborne radar signal processing: emerging research and opportunities', dissecting which reasoning branch (R) identified each predicted label – analogical (A) or ontological (O) reasoning."

| Prediction | R | Rank | Sim. | Eval. | Error Category |
|---|---|---:|---:|---|---|
| Elektronische Gegenmaßnahme [electronic countermeasure] gnd:1082384615 | A | 1 | 0.687 | N | FPAR |
| Störsender [jammer] gnd:4273774-6 | A | 2 | 0.687 | Y | – (TP, Y) |
| Radar [radar] gnd:4176765-2 | A | 3 | 0.687 | Y | – (Y) |
| Sonar [sonar] gnd:4181785-0 | A | 4 | 0.652 | N | FPAR |
| Signalverarbeitung [signal processing] gnd:4054947-1 | A | 5 | 0.652 | Y | – (Y) |
| AWACS [airborne warning and control system] gnd:4309079-5 | O | 22 | 0.406 | — | OROR |

Note from chunk: "the ground-truth label AWACS was predicted by the ontological branch at rank 22, but got outranked in the fusion process by the smaller document distances, i.e., higher cosine similarities, of the analogical branch, resulting in a correct prediction being filtered out in the merging process."

False-positive assumption quoted: "System 1 currently implements an overly optimistic assumption for analogical reasoning, considering all subject tags from the closest training documents in embedding space as appropriate tags for the new document" and "While related documents might overlap in their subject labels, not necessarily all subjects from document A might be appropriate for a similar document B."

Conclusion quoted: "this analysis confirms the hypothesized complementarity of System 1's fusion architecture, with both reasoning branches identifying complementary information, and identifies avenues for future work."

## B. System 2 Detailed Error Analysis
System described as "System 2 (KIFSPrompt) (Kähler et al., 2025)" with "176 subject terms suggested by System 2 ... in total, including 110 false positives."

Breakdown given: "Forty of the false positive suggestions were rated by the subject experts as relevant, and 27 suggestions were rated as not relevant but technically correct. This leaves 43 false positive suggestions (39%) that should be considered truly erroneous."

Mapping-stage patterns defined as:

- "MEU: mapping error, because a concept is unknown in the GND"
- "MEA: mapping error, because a concept is ambiguous in the GND"

Examples quoted:

- MEA example: document titled "The Arden research handbook of Shakespeare and adaptation" with gold "Adaptation (Literatur) (gnd:102289935X)"; "The LLM suggested simply Adaption, which is used as an alternative label for the GND subject term Anpassung (gnd:4128128-7). The mapping used this alternative label and found a perfect match."
- MEU examples for record-ID 3A1007389885: LLM-suggested "Spoofing [Spoofing]" mapped to "betrügen gnd:4554780-4 [deceive]" as MEU; LLM-suggested "Luftfahrtradar [aviation radar]" mapped to "Wetterradar gnd:4270420-0 [Weather radar]" as MEU; other rows: "Signalverarbeitung [Signal processing]" to "Signalverarbeitung gnd:4054947-1 [Signal processing]" as "FP, but relevant"; "Jamming [Jamming]" to "Störsender gnd:4273774-6 [jamming transmitter]" as TP.

Table 10 as given:

| Error Category | Absolute Count |
|---|---:|
| FNM | 68 |
| FNC | 28 |
| False Negatives (total) | 96 |

Table 10 caption verbatim: "Distribution of false negatives for 176 subject suggestions from System 2 on 50 test-set documents with 162 gold-standard subjects."

**Covers:** Appendix A (System 1 Detailed Error Analysis, Table 6–7, record 3A1007389885) through Appendix B start (System 2 Detailed Error Analysis, Table 10 and partial Table 8), plus preceding two-column references fragment.
