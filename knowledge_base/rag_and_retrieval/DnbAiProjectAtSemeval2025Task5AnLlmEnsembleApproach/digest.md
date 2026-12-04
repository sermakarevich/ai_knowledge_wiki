> [[index|Wiki]] | [[summary|Summary]]
# DNB-AI-Project at SemEval-2025 Task 5: An LLM-Ensemble Approach — Digest

## 1. [[wiki/01-dnb-ai-project-overview|DNB-AI-Project Overview: Front Matter and Task Setup]]
**In one sentence:** This chunk provides only the paper's title, authorship, and the opening of the abstract, stating that the paper presents a system for SemEval-2025 Task 5: LLMs4Subjects whose main strategy leverages off-the-shelf foundational or instruction-tuned open-weight LLMs.
## Key points
- The full paper title present in the chunk is "DNB-AI-Project at SemEval-2025 Task 5: An LLM-Ensemble Approach for Automated Subject Indexing".
- The listed authors are Lisa Kluge (l.kluge@dnb.de) and Maximilian Kähler (m.kaehler@dnb.de).
- Both authors are affiliated with Deutsche Nationalbibliothek, with Kluge in Frankfurt am Main, Germany and Kähler in Leipzig, Germany.
- The abstract fragment states: "This paper presents our system developed for the SemEval-2025 Task 5: LLMs4Subjects:".
- The stated main strategy is "to leverage the existing capabilities of off-the-shelf foundational or instruction-tuned open-weight LLMs".
- The strategy sentence begins a contrast with "In contrast", but the chunk ends there so the contrasting approach is not present in this chunk.
- No methods, results, numbers, or conclusions beyond this opening fragment are present in this chunk, which contains only 14 lines.

## 2. [[wiki/02-system-ensemble-pipeline|System Ensemble Pipeline: Few-Shot Generation plus Embed-and-Map]]
**In one sentence:** The system prompts diverse open-weight LLMs with few-shot examples to generate free keywords, maps them to the controlled vocabulary with BGE-M3 embeddings and Weaviate HNSW search, then aggregates them into an ensemble vote and ranks them by ensemble plus relevance scores.
## Key points
- The pipeline has 5 stages — complete, map, summarise, rank and combine — framed as keyword generation followed by vocabulary mapping.
- The complete stage repeats few-shot generation over diverse off-the-shelf open-weight LLMs and prompts with varying few-shot examples, each prompt holding an instruction plus 8–12 example texts with gold-standard subject terms.
- The stated dual goal of the ensemble is to improve recall via a greater overall set of generated terms and to improve precision via overlap of model×prompt combinations.
- The map stage embeds both generated keywords and target vocabulary with Chen et al. (2024)'s BGE-M3-embeddings without context sentences, then nearest-neighbour searches a Weaviate vector store with efficient HNSW search in O(log L) complexity where L is vocabulary size.
- Each keyword is mapped to the most similar subject term with its similarity stored for the summarise step; low-similarity matches can be discarded via a tunable threshold, and the store supports hybrid vector plus BM25 search.
- The summarise step aggregates per-document terms over all model×prompt combinations by summing map-stage similarities and normalising to 0–1 by dividing by the number of model×prompt combinations, yielding ensemble score s_ens.
- The final combine score is s_fin = α × s_ens + (1 − α) × s_rel with α = 0.3 learned as best-ranking, i.e. relying more on ranking than summarisation.

## 3. [[wiki/03-vocabulary-adaptation-rank|Vocabulary Adaptation and Rank-Stage Relevance Scoring]]
**In one sentence:** The system extends GND-Subjects-all with DNB-used named entities to stop false mappings and then uses a second LLM to score each mapped term 0–10 for relevance, selecting models, prompts, and ensemble subsets to maximise PR-AUC under inference-cost constraints.
## Key points
- GND-Subjects-all alone was insufficient for free keywords from the complete-stage because named entities present in the full GND (e.g. country names) were missing and got falsely mapped to unrelated terms, and a minimum similarity threshold did not prevent this.
- The extended vocabulary holds 309,417 distinct concepts: 200,035 subject terms from the all-subjects collection plus 109,382 named entities actually used in the DNB catalogue, avoiding the full GND of over 1.3 million concepts.
- Named entities are mapped cleanly to the extended vocabulary and then terms outside GND-Subjects-all are excluded, which reduced false positives and is why the work uses the broader GND-Subjects-all vocabulary rather than the tib-core subset.
- In the rank-stage, following D'Oosterlinck et al. (2024), a separate LLM rates each predicted term 0 (not relevant) to 10 (extremely relevant), normalised to 0–1 as relevance score s_rel to enrich the frequency-plus-mapping-similarity ensemble score with text context and to control the map-stage.
- The complete-stage used Llama 3 3B-Instruct and 70B-Instruct variants, Mistral 7B versions, Mixtral of Experts and Teuken-7B-Instruct (final Table 1 list of 7 entries), with Llama-3.1-8B-Instruct as the ranking model and generation length controlled to 24 minimum to 100 maximum tokens.
- Prompts sampled train examples from all-subjects and tib-core with only-German, only-English and mixed-language texts while gold-standard terms shown were always German, plus variants with restricted term counts and lemma overlap (example-text to subject-term similarity from Kluge and Kähler (2024)), leaving multilinguality handling entirely to the LLMs.
- Ensemble optimisation on the dev-opt subset tested 9 models × 15 prompts = 135 suggestion sets, first Monte-Carlo sampling down to 50 combinations by best PR-AUC balance, then chain-style iterative removal down to 20 contributing combinations to avoid the tipping-point where adding models/prompts hurts performance and inflates complete-step inference cost.

## 4. [[wiki/04-quantitative-qualitative-findings|Quantitative and Qualitative Findings]]
**In one sentence:** The ensemble ranks 4th on averaged recall but 1st in qualitative expert ranking, with short output lists favouring precision-oriented metrics and errors concentrated on generic or abstract terms not directly inferable from title and abstract.
## Key points
- Ranked 4th by averaged recall (Ravg) on all-subjects data against highest-ranking other teams (Table 2).
- Unlike supervised MLC, the system does not estimate a probability per vocabulary term but positively suggests a term set per document, so list length cannot be made arbitrary.
- Average submitted list length of 18 makes high-k recall@k less adequate; precision@5, recall@5 and F1@5 are reported as more insightful, with Figure 4 showing early recall drop-off but competitive results at low k.
- Language gap: F1@5 of 0.332 on German vs 0.307 on English documents, attributed to German instruction and German-presented vocabulary.
- Qualitative ranking (Table 3, top five teams) places the system 1st overall, with a 2.8% F1@5 margin over the second-best team in case 2 that excludes technically correct but irrelevant keywords.
- By subject category (Table 8): rated particularly high in architecture, computer science and economics; worst in history, traffic engineering and mathematics.
- Error analysis finds prediction succeeds best for specific terms present in or paraphrased from title plus abstract, while generic gold terms are often missed or falsely assigned (e.g. gold "law" vs found "international law, European law"; gold "agricultural policy" vs found "agriculture").
- Articles perform worst with many gold terms not directly inferable from text alone, where title-plus-abstract prompting struggles with complex/abstract text-to-term relations and supervised learning might have an advantage.

## 5. [[wiki/05-references-background|References Background: Automated Subject Indexing Literature]]
**In one sentence:** This chunk is a bibliography segment listing prior work on automated subject indexing, extreme multi-label classification, LLM ensembles and retrieval, plus Appendix Table 4 of prompt-sampling configurations and the verbatim complete-stage instruction.
## Key points
- The chunk opens with the citation Koraljka Golub. 2021. Automated subject indexing: An overview. Cataloging & Classification Quarterly, 59(8):702–719.
- It lists subject-indexing background works including Olena Medelyan. 2009. Human-competitive automatic topic indexing (Ph.D. thesis, University of Waikato), Osma Suominen. 2019. Annif (LIBER Quarterly 29(1):1–25), and Toepfer and Seifert. 2020. Fusion architectures under concept drift (IJDL 21(2):169–189).
- It lists extreme multi-label classification works including Khandagale et al. 2020. Bonsai (Machine Learning 109(11):2099–2119) and Zhu and Zamani. 2024. ICXML (arXiv:2311.09649).
- It lists LLM-ensemble and ranking works including Jiang et al. 2023b. LLM-Blender (ACL 2023, pp. 14165–14178), Lu et al. 2023. Routing to the expert, Wang et al. 2023. Fusing models with complementary expertise, and Tekin et al. 2024. LLM-Topla.
- It lists retrieval and infrastructure works including Robertson and Zaragoza. 2009. BM25 and beyond (FnTIR 3(4):333–389), Malkov and Yashunin. 2016. HNSW (TPAMI 42:824–836), Kwon et al. 2023. PagedAttention, and DVC (2025).
- Appendix Table 4 defines 15 prompt-sampling configurations varying Language (German/English/Mixed), Nexamples (8 or 12), Nlabels (random, 1–2, 5–10), and Simlemma (random, 0.7–1, 0–0.3).
- The verbatim complete-stage instruction is bilingual German/English, telling the assistant to reply with keywords (Schlagwörtern) to the user's text.

## 6. [[wiki/06-appendix-instructions-ablations|Appendix: Rank Instruction and Ablation Studies]]
**In one sentence:** This appendix gives the verbatim rank-stage instruction and ablation results showing the top-20 model×prompt ensemble beats single-model/single-prompt variants on PR curves and PR-AUC, with per-model, per-language, per-record-type, per-category, error-analysis, and hardware-cost breakdowns.
## Key points
- The rank-stage instruction asks for a 1–10 fit score for a text–keyword pair with no reasons, replying with only the number.
- On the dev-test set at F1-optimal calibration, top-20-ensemble reaches Precision 0.488 / Recall 0.459 / F1 0.420, ahead of one-prompt-all-models (0.492 / 0.414 / 0.407), one-model-all-prompts (0.481 / 0.407 / 0.393), and one-prompt-one-model (0.461 / 0.385 / 0.380).
- Figure 2 precision-recall curves show top-20-ensemble well above other strategies in high-precision and high-recall domains, but close at the F1-optimal point, suggesting good model/prompt selection but improvable weighting.
- Varying the LLMs adds more ensemble value than varying the prompts; Llama-3.1-70B gives highest recall across prompts, Mistral-family gives higher precision, and Teuken performs worst alone but still helps the ensemble probably due to its unique tokenizer.
- PR-AUC peaks at α = 0.2–0.3 for top20 (0.411) and favours relevance score when α < 0.5 versus ensemble score when α > 0.5, with top20 above 1M-1P, 1M-AP, and 1P-AM at every α.
- Test-set P5/R5/F15 varies by record type and language (e.g., Thesis 0.2912/0.3932/0.3346 vs Article 0.1108/0.2685/0.1569; de 0.2545/0.4787/0.3323 vs en 0.2307/0.4566/0.3065) and by subject category (Computer Science 0.531 down to History 0.322).
- Error analysis on n = 50 dev-test items and all computation on 2× Xeon Gold 6338T with 2× NVIDIA A100 80GB are reported, with per-model GPU-hours for the 27,987-document all-subjects test set.

## 7. [[wiki/07-appendix-overview-table|Appendix Overview Table (Table 9)]]
**In one sentence:** This chunk fragment provides only the caption for Table 9 — an overview of how many gold subject terms in the ablation set fall into found, not-found-with-close-suggestions, not-found-with-only-distant-suggestions, and difficult categories — plus a sample-text pointer, without any actual counts.
## Key points
- The chunk identifies the table as Table 9: an overview of how many gold subject terms in the ablation set are found versus not found.
- It defines one not-found subcategory as having one or more close suggestions.
- It defines a second not-found subcategory as having only distant suggestions found.
- It defines a further category labelled difficult.
- It states that the bottom row of the table is Article-only.
- It references a sample text ("Sample text12") to illustrate difficulties of the system.
- No numeric counts, table cells, or findings are present in this chunk fragment, so no quantitative claim can be reported.

## The argument in five moves
1. The paper enters SemEval-2025 Task 5 LLMs4Subjects with an off-the-shelf open-weight LLM strategy for automated subject indexing.
2. It builds a five-stage pipeline that generates free keywords with diverse few-shot LLMs×prompts, then maps them to the controlled vocabulary via BGE-M3 embeddings and Weaviate HNSW search.
3. It hardens the mapping with a GND-Subjects-all extension (309,417 concepts with DNB-used named entities) and adds an LLM rank-stage (0–10 s_rel) combined as s_fin with α = 0.3, optimised from 135 to 20 model×prompt combinations for PR-AUC and inference cost.
4. Quantitatively it ranks 4th on averaged recall with short (avg 18) lists favouring P@5/R@5/F1@5, while qualitatively it ranks 1st, with German > English and strong categories (architecture/CS/economics) versus weak ones (history/traffic/math).
5. Ablations confirm the top-20 ensemble beats single-model/single-prompt variants and that varying LLMs matters more than varying prompts, with Llama-70B for recall, Mistral for precision, and Teuken contributing diversity.
6. Error analysis shows success hinges on term specificity and presence in title+abstract, failing on generic or abstract gold terms and Articles, pointing to limits of prompt-only grounding versus supervised learning.
