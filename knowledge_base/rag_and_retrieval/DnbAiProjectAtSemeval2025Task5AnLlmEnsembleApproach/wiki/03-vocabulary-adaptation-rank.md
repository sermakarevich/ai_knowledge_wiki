> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Vocabulary Adaptation and Rank-Stage Relevance Scoring
**In one sentence:** The system extends GND-Subjects-all with DNB-used named entities to stop false mappings and then uses a second LLM to score each mapped term 0–10 for relevance, selecting models, prompts, and ensemble subsets to maximise PR-AUC under inference-cost constraints.
## Key points
- GND-Subjects-all alone was insufficient for free keywords from the complete-stage because named entities present in the full GND (e.g. country names) were missing and got falsely mapped to unrelated terms, and a minimum similarity threshold did not prevent this.
- The extended vocabulary holds 309,417 distinct concepts: 200,035 subject terms from the all-subjects collection plus 109,382 named entities actually used in the DNB catalogue, avoiding the full GND of over 1.3 million concepts.
- Named entities are mapped cleanly to the extended vocabulary and then terms outside GND-Subjects-all are excluded, which reduced false positives and is why the work uses the broader GND-Subjects-all vocabulary rather than the tib-core subset.
- In the rank-stage, following D'Oosterlinck et al. (2024), a separate LLM rates each predicted term 0 (not relevant) to 10 (extremely relevant), normalised to 0–1 as relevance score s_rel to enrich the frequency-plus-mapping-similarity ensemble score with text context and to control the map-stage.
- The complete-stage used Llama 3 3B-Instruct and 70B-Instruct variants, Mistral 7B versions, Mixtral of Experts and Teuken-7B-Instruct (final Table 1 list of 7 entries), with Llama-3.1-8B-Instruct as the ranking model and generation length controlled to 24 minimum to 100 maximum tokens.
- Prompts sampled train examples from all-subjects and tib-core with only-German, only-English and mixed-language texts while gold-standard terms shown were always German, plus variants with restricted term counts and lemma overlap (example-text to subject-term similarity from Kluge and Kähler (2024)), leaving multilinguality handling entirely to the LLMs.
- Ensemble optimisation on the dev-opt subset tested 9 models × 15 prompts = 135 suggestion sets, first Monte-Carlo sampling down to 50 combinations by best PR-AUC balance, then chain-style iterative removal down to 20 contributing combinations to avoid the tipping-point where adding models/prompts hurts performance and inflates complete-step inference cost.
---
## 4.2 Vocabulary Adaptation
**Covers:** Section 4.2

When inspecting early results, the provided vocabulary, GND-Subjects-all, was insufficient to represent the free keywords from the complete-stage:

> "One particular issue was the absence of named entities, that do appear in the full GND but not in this collection. Plausible keyword candidates, such as country names, are missing and therefore falsely mapped to unrelated subject terms. Choosing a threshold for minimum similarity between keyword and subject terms was not enough to prevent this kind of error."

Fix:

- Extended the vocabulary to also include named entities.
- Full GND would comprise over 1.3 million concepts; included only named entities actually used in the catalogue of the DNB.
- Total: 309,417 distinct concepts = 200,035 subject terms from the all subjects collection + 109,382 named entities from the DNB-catalogue.
- Procedure: map the named entities cleanly to the extended GND vocabulary and exclude subject terms not belonging to the targeted GND-Subjects-all collection afterwards; this produced fewer false positives.
- Consequence: work only with the broader GND-Subjects-all vocabulary and not with the tib-core subset.

## 3.4 Rank
**Covers:** Section 3.4

In the rank-stage, also incorporated in the D'Oosterlinck et al. (2024) approach on MLC, another LLM ranks subject terms by relevance:

- For each predicted subject term, ask the model to assess its relevance to the test record on a scale from 0 (not relevant) to 10 (extremely relevant).
- Normalised to 0–1, this yields relevance score s_rel for each suggested term.
- Two reasons given:
  1. The relevance score may improve the ensemble score that is, by now, purely based on frequency and mapping similarity; asking an LLM to rate the suggestions takes into account the context of the text.
  2. This step can be an additional control step for the map-stage.

## 3.5 Combine
**Covers:** Section 3.5 (partial in chunk)

- In the combine-stage, a final ranking score for each suggested subject term is obtained as a weighted [truncated in chunk].

## 4.3 Language Models
**Covers:** Section 4.3 + Table 1

Experimented with a range of models for the complete-step: Llama 3 in 3B-Instruct and 70B-Instruct variants (Grattafiori et al., 2024), Mistral 7B versions (Jiang et al., 2023a), Mixtral of Experts (Jiang et al., 2024) and Teuken-7B-Instruct (Ali et al., 2024). Ranking model: Llama-3.1-8B-Instruct (Grattafiori et al., 2024).

Generation control for complete-stage: minimum 24 tokens, maximum 100 tokens; remaining hyperparameters on Github (params.yaml).

Table 1: LLMs used for the completion on the test set:

| HF user | Model Name |
|---|---|
| meta-llama | Llama-3.2-3B-Instruct |
|  | Llama-3.1-70B-Instruct |
| mistralai | Mistral-7B-v0.1 |
|  | Mistral-7B-Instruct-v0.3 |
|  | Mixtral-8x7B-Instruct-v0.1 |
| teknium | OpenHermes-2.5-Mistral-7B |
| openGPT-X | Teuken-7B-instruct-research-v0.4 |

## 4.4 Prompts
**Covers:** Section 4.4

- Sampled different sets of prompt examples from the train splits of the all-subjects and tib-core datasets.
- To account for multilinguality: prompts with only German, only English and mixed-language texts; gold-standard subject terms shown to LLMs are always in German.
- Also created prompts with restricted number of subject terms and lemma overlap; lemma overlap is a measure for similarity between the example text and its subject terms, also used in Kluge and Kähler (2024).
- Handling of multilinguality left completely to the LLMs; on dev-test the models did not tend to generate English terms but followed the few-shot demonstrations and output German keywords.
- Prompt example sampling overview in Appendix A.1; complete- and rank-stage instructions there; example lists and final-prompt templates on the system Github.

## 4.5 Ensemble Optimisation
**Covers:** Section 4.5

- On the dev-opt subset ran 9 models × 15 prompts = 135 sets of subject term suggestions.
- Rationale: ever increasing models/prompts does not unlimitedly improve performance; there is a tipping-point where ensemble performance deteriorates, plus a trade-off with computing effort at inference time in the complete-step.
- Twofold strategy:
  1. Monte-Carlo-like repeated sampling of model×prompt combinations tested as joint ensemble, yielding 50 out of 135 combinations with best precision-recall balance in terms of area under the precision-recall curve (PR-AUC) on dev-opt.
  2. Chain strategy iteratively removing non-contributing model×prompt combinations, narrowing to 20 combinations.
- Further results vs other strategies as in Trad and Chehab (2024) in Appendix A.2; impact of α on dev-test in Appendix A.4.

## 4.6 Implementation Details
**Covers:** Section 4.6 (partial in chunk)

- Used vLLM (Kwon et al., 2023) to serve the LLMs in the complete- and rank-stages.
- Embeddings for keywords and vocabulary generated using HuggingFace's Text Embeddings Inference.
- Used Weaviate as vector storage.
- Used DVC (Kuprieiev et al., 2025) to create the pipeline and manage experiments.

**Covers:** Sections 3.4–3.5 and 4.2–4.6 (vocabulary adaptation with GND extension to 309,417 concepts; LLM rank scoring 0–10 normalised to s_rel; combine, models, prompts, ensemble optimisation, and implementation details as present in chunk 3/7).
