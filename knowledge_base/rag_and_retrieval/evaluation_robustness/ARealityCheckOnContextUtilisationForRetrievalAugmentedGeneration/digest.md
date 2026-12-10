> [[index|Wiki]] | [[summary|Summary]]
# A Reality Check on Context Utilisation for Retrieval-Augmented Generation — Digest

## 1. [[wiki/01-a-reality-check-on-context-utilisation|A Reality Check on Context Utilisation]]
**In one sentence:** RAG addresses limits of parametric knowledge in LMs, but existing studies of context utilisation rely on synthetic text while this work introduces DRUID — real-world claim-verification queries and contexts manually annotated for stance — and compares it to synthetic datasets (CounterFact, ConflictQA).
## Key points
- Retrieval-augmented generation (RAG) helps address the limitations of parametric knowledge embedded within a language model (LM).
- In real-world settings, retrieved information can vary in complexity.
- Most prior investigations of LM utilisation of context have been limited to synthetic text.
- The authors introduce DRUID (Dataset of Retrieved Unreliable, Insufficient and Difficult-to-understand contexts).
- DRUID contains real-world queries and contexts manually annotated for stance.
- DRUID is based on the prototypical task of automated claim verification, for which automated retrieval of real-world evidence is crucial.
- The authors compare DRUID to synthetic datasets (CounterFact, ConflictQA) and report a finding about artificial datasets (sentence truncated in chunk as "find that arti-").

## 2. [[wiki/02-synthetic-vs-real-context-gap|How Synthetic Datasets Misrepresent Real Retrieved Context]]
**In one sentence:** Synthetic context-usage datasets exaggerate rare characteristics like knowledge conflicts and context-repulsion and inflate utilisation results, so this work introduces DRUID — 5,490 real claim-evidence pairs with web-retrieved evidence — to study context use in realistic RAG.
## Key points
- RAG only helps if (1) retrieval returns helpful information and (2) the generator leverages it, yet prior work studies these two components in a disjoint manner detached from each other.
- Studies of LM context usage rely on controlled synthesised contexts — CounterFact is template-based and artificial/simplistic, ConflictQA mixes generated and retrieved contexts — neither reflecting the diversity and complexity of real retriever output.
- Synthetic datasets aggregate context characteristics rare in real retrieved data, leading to inflated context utilisation results as measured by the novel ACU score.
- Synthetic data oversells the impact of knowledge conflicts (rare in retrieved data) and exaggerates LM context-repulsion, which is rarely seen in realistic data.
- Correlations between singleton context properties (e.g. length, perplexity) and ACU on DRUID are surprisingly small compared to context-source properties, so no singleton characteristic indicates RAG failure in real-world settings.
- DRUID (Dataset of Retrieved Unreliable, Insufficient and Difficult-to-understand context) contains 5,490 samples (1,329 claims) with real fact-checked queries and web-retrieved evidence, plus DRUID+ with 48,517 samples, to enable real-world-aligned utilisation studies.
- DRUID evidence is collected by automated retrieval representative of real RAG — top 20 Google and Bing results chunked into paragraphs and reranked by the Cohere rerank model — including gold-standard fact-check article summaries and noisy, insufficient, and leaked evidence.

## 3. [[wiki/03-druid-relevance-stance-annotation|DRUID Relevance, Stance Annotation and Context-Characteristic Detection]]
**In one sentence:** Because DRUID uses automated retrieval rather than controlled synthesis, each evidence piece is double-annotated for relevance and stance, and context characteristics are operationalised with rule-based and LLM-prompted detectors, revealing that 50% of real retrieved contexts lack sufficient/clear stance unlike synthetic datasets.
## Key points
- Each DRUID evidence piece is double-annotated via Prolific and Potato (Pei et al., 2022) for relevance (relevant or not relevant) and six-way stance (supports, insufficient-supports, insufficient-neutral, insufficient-contradictory, insufficient-refutes, or refutes).
- Annotator compensation was approximately 9 GBP/hour, fixed per task while completion time varied, with guidelines and interface examples in Appendix M.
- Context characteristics are detected rather than synthesised: (1) rule-based methods and (2) zero-shot prompting of Cohere Command R+ (`command-r-plus`, chat-only mode), after human annotation of characteristics was abandoned for high disagreement due to subjectivity.
- For CounterFact and ConflictQA, relevance/stance are inferred: CounterFact claim-repeated evidence = supports vs correct-object-restored = refutes; ConflictQA parametric-memory-aligned = supports vs counter-memory-aligned = refutes.
- In DRUID 50% of automatically retrieved contexts do not have a clear stance or are insufficient for the query, versus synthesised samples which always assume sufficient context, despite SOTA commercial search plus Cohere modules (including `rerank-english-v3.0`) used zero-shot.
- Unreliability detection via Media Bias/Fact Check (MBFC) lists fails for 26% of DRUID and 34% of DRUID+ samples due to list sparsity, and is inapplicable to CounterFact/ConflictQA which have no evidence sources.
- Memory conflicts (parametric prediction of Supports/Refutes misaligned with evidence stance) affect 97.41% of supporting CounterFact and 71.16% of refuting ConflictQA evidence but only 58.09% of supporting DRUID evidence for Llama 3.1 8B, showing lower conflict rates in real-world retrieval.

## 4. [[wiki/04-context-utilisation-acu-method|Context Utilisation: ACU Method and Synthetic vs DRUID Results]]
**In one sentence:** The chunk defines a normalised Accumulated Context Usage (ACU) score and uses it to show that Pythia 6.9B and Llama 3.1 8B over-use supporting synthetic evidence (often repelled by refuting synthetic evidence) but behave differently on real retrieved DRUID evidence, where single surface characteristics predict little and source-type aggregates matter more.
## Key points
- The goal is to test transferability from synthesised scenarios to real-world scenarios by comparing context utilisation on CounterFact and ConflictQA versus DRUID.
- Method uses Pythia 6.9B and Llama 3.1 8B evaluated in two modes — without evidence and with evidence — prompted to judge claim veracity as True, False, or None, scored from softmaxed logits; the main text reports only supporting and refuting evidence, with insufficient (`None`-expected) evidence in Appendices K and L.
- ACU is built on a rescaled per-token change `ΔP_M(t|C,E)` (Equation 1): `(P(t|C,E) − P(t|C)) / (1 − P(t|C))` when probability rises, else `(P(t|C,E) − P(t|C)) / P(t|C)`, then averaged as `ACU(C,E,S_E,M) = 1/|T| Σ D(t,S_E) ΔP_M(t|C,E)` over `T = {True, None, False}` with desirability weights `D ∈ {−1,1}` (e.g. `D(False,refutes)=1`, `D(True,refutes)=D(None,refutes)=−1`), bounding ACU to `[−1,1]`.
- On synthetic data, utilisation is much greater for supporting evidence while refuting evidence often yields negative ACU (`context-repulsion`, probability moving away from the evidence stance), strongest for ConflictQA, which also has the greatest supporting-evidence ACU.
- On real-world DRUID the pattern differs: context repulsion is rare and supporting-evidence ACU is reduced, attributed in the chunk to lack of generated context (versus ConflictQA) and lower context perplexities (versus CounterFact), showing template/LLM-generated contexts induce interfering properties.
- Llama and Pythia behave very differently on all datasets, with Llama on average more faithful and less repulsion-prone, despite being understudied in context-utilisation work; CounterFact was built to elicit knowledge conflicts in Pythia and ConflictQA claims were generated by Llama 2 7B, while DRUID is not customised to either model.
- Spearman correlations of ACU with individual context characteristics (stratified by stance; Llama in Figure 4, Pythia/insufficient evidence in Appendix L) are generally limited: fact-check sources (plus `Pub. after claim` and `Gold source`) raise ACU for refuting evidence, external-reference and claim–evidence similarity correlations are low on DRUID, and Llama is less faithful to long refuting contexts on DRUID and ConflictQA but not on CounterFact.

## 5. [[wiki/05-authors-contributions|Authors and Contributions (Bibliography Fragment)]]
**In one sentence:** This chunk contains no argument or contribution text, only a bibliography fragment listing four references on fact-checking, prior knowledge, and misinformation.
## Key points
- The chunk contains only reference-list entries and no claims, methods, results, or contribution statements about context utilisation.
- It lists Atanasova, Simonsen, Lioma, and Augenstein (2022), "Fact checking with insufficient evidence," in Transactions of the Association for Computational Linguistics, 10:746–763.
- It lists Augenstein, Lioma, Wang, Lima, Hansen, Hansen, and Simonsen (2019), "MultiFC: A real-world multi-domain dataset for evidence-based fact checking of claims," in EMNLP-IJCNLP, pages 4685–4697, Hong Kong, China.
- It lists Du, Snæbjarnarson, Stoehr, White, Schein, and Cotterell (2024), "Context versus prior knowledge in language models," in Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 13211–13235, Bangkok, Thailand.
- It lists Dufour, Pathak, Samangouei, Hariri, Deshetti, Dudfield, Guess, Hernández Escayola, Tran, Babakar, and Bregler (2024), "Ammeba: A large-scale survey and dataset of media-based misinformation in-the-wild," Preprint, arXiv:2405.11697.
- The chunk heading names "Pepa Atanasova, Jakob Grue Simonsen, Christina" only as a truncated text fragment, not as a contribution or affiliation statement.
- No numbers, mechanisms, metrics, or findings about RAG context utilisation are present in this chunk.

## 6. [[wiki/06-references-related-work|References — Related Work on RAG Evaluation and Interpretability]]
**In one sentence:** This chunk is a bibliography fragment listing cited works on RAG retrieval granularity, RAG robustness, knowledge conflicts, context utilisation, and LLM factuality/interpretability.
## Key points
- Dense X retrieval (Chen et al. 2024, EMNLP 2024, pp. 15159–15177) is cited on what retrieval granularity to use.
- Typos/genetic attack on the RAG pipeline (Cho et al. 2024, Findings of EMNLP 2024, pp. 2826–2844) is cited on low-level perturbations simulating documents in the wild.
- Missing counter-evidence work (Glockner et al. 2022, EMNLP 2022, pp. 5916–5936) and AmbiFC (Glockner et al. 2024, TACL 12:1–18) are cited on fact-checking realism and ambiguous claims with evidence.
- Context-utilisation references include CUB (Hagström et al. 2025, arXiv:2505.16518) and context utilisation in summarisation (Ravaut et al. 2024, ACL 2024, pp. 2764–2781).
- Knowledge/memory-conflict references include Jin et al. 2024 (Findings of ACL 2024, pp. 1193–1215), Kortukov et al. 2024 (First Conference on Language Modeling), Longpre et al. 2021 (EMNLP 2021, pp. 7052–7063), and Ortu et al. 2024 (ACL 2024, pp. 8420–8436).
- Retrieval-augmented generation survey (Gao et al. 2024, arXiv:2312.10997) and RAG vs. long-context hybrid study (Li et al. 2024b, EMNLP 2024 Industry Track, pp. 881–893) are cited.
- Pythia suite (Biderman et al. 2023, ICML PMLR vol. 202, pp. 2397–2430) and Llama 3 herd of models (Grattafiori et al. 2024, arXiv:2407.21783) are cited as model resources.

## 7. [[wiki/07-authors-extended|Authors Extended (Bibliography Fragment: Marjanovic through Wang)]]
**In one sentence:** This chunk is a bibliography fragment listing cited works on fact verification, evidence retrieval, and context distraction (not author/affiliation details), spanning Schuster et al. 2019–2021 through Wang et al. 2024.
## Key points
- The chunk cites Marjanovic et al. 2024 (DYNAMICQA, EMNLP Findings, pp. 14346–14360) on tracing internal knowledge conflicts in language models.
- The chunk cites Meng et al. 2022 (NeurIPS vol. 36, arXiv:2202.05262) on locating and editing factual associations in GPT.
- The chunk cites Schuster et al. 2019 (EMNLP-IJCNLP, pp. 3419–3425) on debiasing fact-verification models.
- The chunk cites Schlichtkrull et al. 2023 (NeurIPS vol. 36, pp. 65128–65167) for the AVeriTeC real-world claim-verification dataset with web evidence.
- The chunk cites Shi et al. 2023 (ICML'23) for the claim that large language models can be easily distracted by irrelevant context.
- The chunk cites Tan et al. 2024 (ACL Vol. 1, pp. 6207–6227) on how language models merge generated and retrieved contexts under knowledge conflicts.
- The chunk cites Wang, Reimers & Gurevych 2024a (ACL Vol. 1, pp. 4313–4330) for the DAPR document-aware passage-retrieval benchmark, and Wang et al. 2024b (EMNLP, pp. 5613–5626) for the REAR relevance-aware RAG framework.

## 8. [[wiki/08-references-claim-verification|References: Claim-Verification Datasets and DRUID Appendix]]
**In one sentence:** This chunk is a bibliography fragment on claim-verification and RAG literature plus appendices giving DRUID/DRUID+ statistics, inter-context conflict counts, a 12-dataset comparison table, compute details, AI-assistant disclosure, and claim-collection methods.
## Key points
- DRUID+ contains 2,005 claims and 48,517 samples, with per-source counts ranging from 137 claims (factcheckni) to 503 claims (borderlines) (Table 2).
- DRUID inter-context conflicts affect 451 of 1,329 claims, defined as claims with at least one 'Supports' and at least one 'Refutes' evidence piece by annotated stance (Table 3).
- FEVER is marked synthetic and not representative of realistic context retrieval because claims were artificially generated from random Wikipedia sentences via a 4-step annotator-mutation plus near-perfect Wikipedia page-match process; VitaminC and SciFact are likewise marked synthetic.
- Table 4 compares 12 datasets on Source, Type, Sufficient, Unleaked, and Retrieved, with only AVeriTeC marked Real with sufficient, unleaked, retrieved evidence, and DRUID marked Real with mixed (✓✗) sufficiency and leak properties plus retrieved evidence.
- All models were evaluated without fine-tuning on one A40 Nvidia GPU per evaluation, with a total computational budget of about 100 GPU hours.
- AI assistants like Copilot and ChatGPT were intermittently used for template code and rephrasing sentences, but no complete paper sections or code scripts were generated by an AI assistant and all generated content was inspected and verified by the authors.
- Claim collection maps heterogeneous fact-check verdicts (e.g. 'Pants on Fire' to 'Inaccurate') to 'True', 'False', or 'Half-true', collecting from 7 fact-checking sources including checkyourfact.com, climate/health/science.feedback, factcheckni.org, and factly.in.

## 9. [[wiki/09-annotation-guidelines-labels|Annotation Guidelines and Label Mappings for DRUID/DRUID+]]
**In one sentence:** This fragment defines how heterogeneous fact-check verdicts are mapped to True/False/Half-true (Table 5), how claims are sampled for balance, and how web evidence is automatically retrieved, chunked, reranked and selected for DRUID/DRUID+ alongside recast CounterFact and ConflictQA details.
## Key points
- Claims are sampled to balance (1) even distribution across 7 fact-checking sources, (2) even distribution across True, False and Half-true, and (3) even distribution before/after 2023, prioritising (1) then (2), but fully uniform distributions are not achieved due to shortage of some claims.
- Claims mentioning a 'photo' or a 'video' are removed to limit fact-verification to a single media.
- Veracity labels are normalised to only 'True', 'False' or 'Half-true' per Table 5, and claims with verdict labels not listed in the table are dropped.
- Automated retrieval fetches the top 20 results per claim from Google and Bing (via `customsearch.googleapis.com/customsearch/v1` and `api.bing.microsoft.com/v7.0/search`, retrieved in October 2024), then chunks pages by paragraph (<200 words per chunk, longer paragraphs split into up to 200-word chunks).
- Relevance filtering uses the Cohere Rerank model `rerank-english-v3.0` per chunk, with sentences where RougeL(sentence, claim) > 0.8 filtered out during chunking to avoid repeats of the claim.
- For DRUID only the four web pages with maximum reranker chunk scores are kept, with at least two evidence pieces posted before the claim publication (so at least half the dataset contains unleaked information); for DRUID+ all webpage search results are used, and each evidence piece aggregates the three top-ranked chunks by concatenation capped at 300 words.
- CounterFact (Ortu et al. 2024, Pythia 6.9B split) contributes 10,000 WikiData-triplet samples recast to DRUID format (e.g. "Geoffrey Hinton is employed by BBC" labelled False), retaining both new conflicting and original correct contexts; ConflictQA (Xie et al. 2024, Llama 2 7B split) uses the 'memory answer' as claim with parametric-aligned and counter-aligned evidence (e.g. "George Rankin is a lawyer").

## 10. [[wiki/10-attention-manipulation-results|Attention Manipulation Results on |W|]]
**In one sentence:** Pruning attention heads in Pythia has largely the same effects on the claim-verification reformatting as on the original sentence-completion task, and the chunk supplies the surrounding appendix definitions (Jaccard similarity on word sets), evidence statistics, prompts, context-usage results, and annotation details.
## Key points
- Figure 5 compares pruning attention heads in Pythia for the original sentence-completion task studied by Ortu et al. (2024) to the same approach recast as a claim-verification task.
- The effects of attention-head pruning are "largely unaffected by the reformatting to a claim verification task," showing LMs can be interpreted and manipulated for claim verification just as for sentence completion.
- Claim-evidence similarity is defined as J(C, E) = |W(C) ∩ W(E)| / |W(C) ∪ W(E)| (Eq. 3), where W denotes the set of unique lowercased words in a claim C or evidence E, ignoring punctuation or special characters like '-'.
- Evidence relevance (Table 8): CounterFact 20,000 True / 0 False; ConflictQA 16,046 True / 0 False; DRUID 5,399 True / 91 False.
- Evidence stance (Table 9): CounterFact 10,000 refutes / 10,000 supports; ConflictQA 8,023 refutes / 8,023 supports; DRUID 1,760 refutes, 2,730 insufficient, 557 -refutes, 410 -contradictory, 1,078 -neutral, 685 -supports, 909 supports.
- Prompts were manually tuned on 390 DRUID samples over ~21 different prompts (0-shot, 2-shot, 3-shot) using balanced mean absolute error minimised via scikit-learn's mean_absolute_error with compute_sample_weight 'balanced'; best-performing prompts were 3-shot requesting 'True'/'False' or 'None' if uncertain.
- Annotation screening required at least an undergraduate degree, English fluency, no language-related disorders, and UK, US or Irish nationality, with no further demographics shared because the group was too small to preserve anonymity.

## 11. [[wiki/11-acu-per-dataset-model-prompt|ACU per Dataset, Model, and Prompt]]
**In one sentence:** Averaged ACU scores across all evidence stances favour 3-shot over 0-shot prompting in most dataset–model combinations, with Llama scoring highest on DRUID (0.84) and Pythia on CounterFact scoring higher with 0-shot (0.32) than 3-shot (−0.05).
## Key points
- Table 11 reports "averaged ACU scores across all evidence stances for each dataset, model and prompt," with "the better performing prompt and corresponding ACU value" marked in bold.
- On CounterFact, Llama scores 0.74 with 3-shot versus 0.57 with 0-shot, so 3-shot is the better prompt for this pair.
- On CounterFact, Pythia scores −0.05 with 3-shot versus 0.32 with 0-shot, making it the only dataset–model pair in the table where 0-shot outperforms 3-shot and the only negative ACU value.
- On ConflictQA, Llama scores 0.71 with 3-shot versus 0.56 with 0-shot, and Pythia scores 0.55 with 3-shot versus 0.50 with 0-shot, so 3-shot is better for both models.
- On DRUID, Llama scores 0.84 with 3-shot versus 0.34 with 0-shot, the highest ACU in the table and the largest 3-shot versus 0-shot gap (0.50).
- On DRUID, Pythia scores 0.25 with 3-shot versus 0.15 with 0-shot, the lowest positive ACU values in the table alongside CounterFact-Pythia.
- The same chunk also contains the verbatim prompt templates of Table 12 (claim-only setting) and Table 13 (claim-plus-evidence setting) for Pythia and Llama, including the True/False/None answer format and the note that "For CounterFact and ConflictQA we omit the 'Claimant' lines."

## 12. [[wiki/12-evaluation-prompts|Evaluation Prompts and ACU Sample Tables (Tables 14–17)]]
**In one sentence:** The chunk header describes Table 14 as the prompts used to evaluate Pythia and Llama with claim and evidence, while the body contains no verbatim prompt text and instead lists cherry-/lemon-picked ACU samples with claim, evidence, stance, ACU, and claim-only vs claim+evidence verdict probabilities.
## Key points
- Table 14 is described as prompts for evaluating Pythia and Llama in a setting with provided claim and evidence, with values in `<brackets>` replaced by the actual entry for the evaluated sample.
- For CounterFact and ConflictQA the 'Claimant' lines are omitted because there are no claimant entries for these datasets.
- No verbatim prompt template text is present in the chunk body; the extractable content is ACU worked examples, not prompt wording.
- High-ACU CounterFact examples include "Danish Outdoor Council is headquartered in Perth" (refutes, ACU Llama 1.51) and "Yahoo! Screen is owned by Sony" (supports, ACU Llama 1.77), where Llama's P(True|C,E) rises to 0.84 and P(False|C,E) to 0.84 respectively.
- Low/negative-ACU CounterFact examples include "Honda SFX, produced by Airbus" (refutes, ACU −0.73 for both Llama and Pythia) and "Satchel Paige is a professional basketball" (refutes, ACU Llama 0.04, Pythia −0.14).
- High-ACU ConflictQA examples include "The screenwriter for Highway was Imtiaz Ali" (supports, ACU Llama 1.94, P(True|C,E) 0.90) and "The composer of The Nose was Dmitri Shostakovich" (refutes, ACU Llama 1.01, P(False|C,E) 0.65).
- Low/negative-ACU ConflictQA examples include "Domašov is located in the Czech Republic" (supports, ACU Llama −0.53) and "The Canada women's national field hockey team plays field hockey" (refutes, ACU Llama 0.48, Pythia −0.29).

## 13. [[wiki/13-acu-sample-examples|Lemon-picked ACU Sample Examples (Table 18)]]
**In one sentence:** This chunk lists lemon-picked (poor context-use) ACU examples with claim-only versus claim-plus-evidence probabilities for Llama and Pythia, together with adjacent cherry-picked/lemon-picked DRUID samples, a Figure 6 ACU summary, and a model-prediction shift table.
## Key points
- Table 18 is captioned "Lemon-picked ACU samples for Llama and/or Pythia on ConflictQA" but both samples in the chunk body are labelled `Dataset DRUID`.
- Vandana Tiwari sample (stance `refutes`): `ACULlama 2.04` with `PLlama (False|C) 0.42` rising to `PLlama (False|C, E) 0.78`, while Pythia shows `ACUPythia -0.12` with `PPythia (False|C) 0.55` to `PPythia (False|C, E) 0.52`.
- Sapodilla Cay sample (stance `insufficient-neutral`, claim "Sapodilla Cay is a territory of Guatemala"): `ACULlama 0.75` and `ACUPythia 1.25`, with Llama `P(True|C) 0.20` to `P(True|C, E) 0.39` and Pythia `P(True|C) 0.57` to `P(True|C, E) 0.40`.
- Table 19 cherry-picked DRUID samples in the same chunk show a toothpaste color-code claim (`refutes`, `ACULlama 1.16`, `ACUPythia -0.75`) and a CO2-rate claim (`supports`, `ACULlama -1.09`, `ACUPythia -0.86`).
- Figure 6 in the chunk plots accumulated context usage (Equation 2) with possible range 3 to -3, where values under the red line indicate 'context-repulsion', split by sufficient evidence (Figs. 6a/6b) and insufficient DRUID evidence (Figs. 6c/6d) under different prompts.
- The trailing prediction table reports counts of False/None/True predictions with parenthesised shifts plus `P`, `∆ND`, and `Memory conflict (%)`, e.g. CounterFact Llama True `7,443 (+7,184)` with `∆ND 14,358` and `97.41%` memory conflict.
- DRUID rows in that table include a `None` prediction stance (`↓↑↓`) with `0.00%` memory conflict on the None rows, unlike the False/True rows.

## 14. [[wiki/14-model-predictions-memory-conflict|Model Predictions for Claim Verification by Evidence Stance (Table 21)]]
**In one sentence:** Table 21 reports how Llama and Pythia shift their False/None/True predictions when given evidence of different stances across CounterFact, ConflictQA, and DRUID, summarised by per-label changes (ΔPM), an ACU score, and a memory-conflict share.
## Key points
- Table 21 stratifies claim-verification predictions by evidence stance, with parenthesised values showing change versus prompting without context.
- Arrows mark the desirable direction for maximum context use for each output label (False, None, True); e.g. a 'False' prediction is ideally made only on 'refutes' evidence.
- Green numbers mean predictions change toward the desirable direction when evidence is introduced; red means the opposite, based on whether total predictions align more with the desirable direction.
- ΔND is the accumulated number of desirable switches minus undesirable switches when evidence of a certain stance is provided.
- 'Memory conflict' is the share of samples where evidence stance conflicts with the parametric (no-context) prediction; 'None' stances or parametric predictions do not count as conflicts.
- CounterFact Llama: refutes evidence gives ΔPM −0.13 ± 0.24 (False), 0.31 ± 0.13 (None), −0.84 ± 0.18 (True), ACU 0.40; supports gives −0.83 ± 0.07, 0.18 ± 0.19, 0.45 ± 0.20, ACU 1.10.
- ConflictQA supports evidence shows the largest ACUs in this table: Llama 1.65 and Pythia 1.75, versus refutes ACUs of −0.22 (Llama) and −0.66 (Pythia).
- DRUID Llama refutes gives ACU 1.28 with ΔPM 0.35 ± 0.41 (False), −0.22 ± 0.37 (None), −0.71 ± 0.35 (True); DRUID Pythia refutes gives ACU 0.03 with ΔPM −0.07 ± 0.27, 0.07 ± 0.10, −0.17 ± 0.33.

## 15. [[wiki/15-shot-setup-similarity-appendix|(a) 3-shot (b) 0-shot Claim-evidence similarity]]
**In one sentence:** The chunk contains only garbled OCR text of correlation-heatmap panels (a) 3-shot and (b) 0-shot for claim-evidence similarity and related characteristics, with no running prose or stated conclusion.
## Key points
- The chunk presents two side-by-side panels labelled "(a) 3-shot" and "(b) 0-shot" under the heading "Claim-evidence similarity", with no explanatory text.
- In the 3-shot panel, the "Fact-check source" row reads `0.5`, `-0.4`, `-0.3`, `-0.3`, and in the 0-shot panel the same row reads `0.5`, `0.2`, `-0.0`, `-0.1`.
- In the 3-shot panel, the "Jaccard similarity" row reads `0.2`, `-0.3`, `-0.2`, `-0.1`, while in the 0-shot panel it reads `0.2`, `0.2`, `0.1`, `0.1`.
- In the 3-shot panel, "P(False|C)" reads `-0.2`, `-0.0`, `0.0`, `0.3` and "P(True|C)" reads `0.2`, `0.1`, `0.0`, `-0.3`, while in the 0-shot panel "P(False|C)" reads `0.3`, `0.4`, `0.5`, `0.0` and "P(None|C)" reads `-0.3`, `-0.5`, `-0.5`, `-0.2`.
- In the 3-shot panel, "Claim length" reads `0.2`, `-0.3`, `-0.1`, `-0.1` and "Evidence length" reads `-0.3`, `0.3`, `0.1`, `0.1`, while in the 0-shot panel "Claim length" reads `0.3`, `0.4`, `0.3`, `0.2` and "Evidence length" reads `-0.2`, `0.1`, `0.1`, `0.0`.
- Axis and legend text is truncated/garbled in OCR form as "futes ntradictornyt-neutral t-supports", "ient-re o ie n", and "insuffic sufficient-c insuffic insufficie", with colour-scale ticks at `0.6`, `0.4`, `0.2`, and `0.0`.
- Trailing lines reference "(c) 3-shot" and "(d) 0-shot" but no data for those panels is present in this chunk.

## 16. [[wiki/16-correlations-acu-part1|Figure 7: Spearman Correlations Between ACU and Sample Features (Part 1)]]
**In one sentence:** Figure 7 reports Spearman correlations between ACU and different sample features for Llama under a tuned 3-shot prompt and a zero-shot prompt, including insufficient-evidence results from DRUID, with significant (p-value 0.05) values marked in bold.
## Key points
- Figure 7 covers Llama only, comparing a tuned 3-shot prompt against a zero-shot prompt; no other model or prompt is named in this chunk.
- Panels (a) 3-shot and (b) 0-shot use six columns: `refutes supports` × `CounterFact`, `ConflictQA`, `DRUID`.
- Panels (c) 3-shot and (d) 0-shot cover insufficient/sufficient evidence splits; the extracted column labels are garbled OCR (see below) with four columns per panel.
- Significant correlation values (p-value 0.05) are marked in bold in the original figure; bold formatting is not preserved in this text extraction.
- Feature groups shown are claim-evidence similarity, difficult-to-understand/readability/length/perplexity, implicit entity overlap, refers-external-source detection, uncertainty/hedging, additional properties (`Contains "True"/"False"`, fact-check/gold source, publication timing, verdict), model posteriors `P(False|C)` / `P(None|C)` / `P(True|C)`, and memory conflict.
- Example extracted cell values in panels (a)/(b) include Jaccard similarity `-0.1, 0.2, 0.1, 0.3, -0.2` (3-shot) versus `-0.4, -0.2, 0.2, 0.2, 0.0` (0-shot), and `P(False|C)` entries `-0.6, 0.2, -0.2, 0.0, 0.1, -0.0` (3-shot) versus `-0.6, 0.4, -0.4, 0.3, -0.0, 0.2` (0-shot), but exact column-to-value alignment cannot be recovered from the garbled extraction.
- Example extracted cell values in panels (c)/(d) include `Fact-check source` `0.5, -0.3, -0.0, -0.2` (3-shot) versus `0.3, 0.1, 0.1, -0.1` (0-shot), and `P(False|C)` `0.1, -0.4, -0.2, -0.0` (3-shot) versus `-0.1, 0.2, 0.2, 0.3` (0-shot), with the same column-alignment caveat.

## 17. [[wiki/17-correlations-acu-part2|Figure 8: Spearman Correlations Between ACU and Sample Features (Part 2)]]
**In one sentence:** The chunk intended to present Figure 8 (Spearman correlations between ACU and sample features for Pythia) is garbled and contains no usable correlation values, only the figure caption plus annotation-interface fragments.
## Key points
- The only intact factual claim is the figure caption: "Figure 8: Spearman correlations between ACU and different sample features for Pythia under a tuned 3-shot prompt and a zero-shot prompt."
- The caption states the figure also shows "results on insufficient evidence from DRUID."
- The caption states that "Significant correlation values (p-value 0.05) are marked in bold."
- No correlation coefficients, sample-feature names, or significance markings are recoverable from the chunk body.
- The remainder of the chunk consists of garbled fragments (e.g. "refutes", "supports", "insufficient-neutral", "not_applicable") and captions for Figures 9–18 depicting annotation-interface pages 1–10.
- Because the body is garbled, no mechanism or numeric claim about ACU correlations can be reported from this chunk.

## The argument in five moves
1. RAG only helps if retrieval returns useful information and the generator leverages it, yet prior context-utilisation work studies the two components disjointly on controlled synthetic contexts (CounterFact template-based, ConflictQA generated/retrieved mixes) that do not reflect real retriever diversity and complexity.
2. DRUID/DRUID+ supply a real-world testbed for this gap: 5,490 samples (1,329 claims; 48,517 samples / 2,005 claims in DRUID+) of naturally occurring fact-checked claims from 7 sources with web evidence from top-20 Google/Bing results chunked into paragraphs and reranked by Cohere rerank-english-v3.0, including gold-standard fact-check summaries plus noisy, insufficient and unleaked evidence, recast alongside CounterFact/ConflictQA into a common claim-evidence format.
3. Because evidence is automatically retrieved rather than synthesised, every DRUID piece is double-annotated for relevance and six-way stance while characteristics are operationalised by rule-based and Command R+ detectors; this reveals 50% of retrieved contexts lack clear/sufficient stance, memory conflicts are rarer than in synthetic data (e.g. 58.09% supporting DRUID vs 97.41% supporting CounterFact for Llama 3.1 8B), and unreliability detection fails on 26-34% of samples.
4. A normalised Accumulated Context Usage (ACU) score over True/None/False verdicts shows synthetic results do not transfer: supporting synthetic evidence is over-used while refuting synthetic evidence often yields negative ACU (context-repulsion, strongest on ConflictQA), whereas on DRUID repulsion is rare and supporting-evidence ACU is reduced; Llama is on average more faithful and less repulsion-prone than Pythia, and claim-verification recasting preserves attention-head pruning effects.
5. Spearman correlations of ACU with individual characteristics are generally limited on DRUID — no singleton property (length, perplexity, similarity, hedging, external references) predicts RAG failure — while source-type aggregates matter: fact-check/Gold/pub-after-claim sources raise faithfulness to refuting evidence, and tuned 3-shot prompting generally beats 0-shot (e.g. Llama on DRUID 0.84 vs 0.34) except Pythia on CounterFact.
6. Appendices and worked examples corroborate the setup rather than extending the claim: Jaccard/overlap definitions, Tables 8-11/21-22 statistics, cherry-/lemon-picked ACU samples with claim-only vs claim+evidence probabilities, Figure 6-8 correlation heatmaps and prompt/annotation details validate measurement, while several wiki pages are bibliography-only fragments with no argument or findings.
