---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: Evaluating Knowledge Generation and Self-Refinement Strategies for LLM-based Column Type Annotation

### Q1. What is column type annotation (CTA) and what strategies and dimensions does this paper compare?
> [!tip]- Answer
> > Column type annotation links table columns to semantic types from a pre-defined vocabulary based on contained entities, as pre-processing for indexing data lakes for rich search. The paper compares term-definition generation, error-based refinement of definitions, two-step self-correction, and fine-tuning with examples and definitions. Effectiveness is measured as F1 and efficiency as token usage and cost. See [[wiki/01-overview-and-contributions|Overview and Contributions]].

### Q2. What is the two-step CTA pipeline and what low-data, no-metadata scope and model/dataset coverage does the paper use?
> [!tip]- Answer
> > In step one an LLM annotates test-set columns and in step two a reviewer LLM reviews and corrects those annotations. The scope assumes low training data and no headers or captions, motivated by expensive labels and missing metadata, unlike prior generic multi-task fine-tuning. It tests Limaye, WikiTURL, and SOTAB V2 across Llama-3.1-8B-4-bit, Llama-3.1-70B-4-bit, gpt-4o-mini-2024-07-18, and gpt-4o-2024-03-15. See [[wiki/02-cta-pipeline-first-step|CTA two-step pipeline and experimental scope]].

### Q3. How did CTA evolve from feature engineering to LLM methods, and what prior prompting findings and datasets frame this study?
> [!tip]- Answer
> > Early CTA engineered statistical and character-level column features before Transformer/PLM systems such as SeLab, Doduo, TorchicTab, and Pythagoras/SAND took over. LLM-based CTA spans Chorus anchoring with OOV remapping, ArcheType zero-shot plus Llama-7B tuning, RACOON KG retrieval augmentation, and generalist/specialist tuning such as Table-GPT, TableLlama, and Jellyfish. Prior self-correction results are mixed, and this paper tests knowledge generation plus self-refinement in both fine-tuning and non-fine-tuning CTA settings on SOTAB V2, WikiTURL, and Limaye with down-sampled -ds variants. See [[wiki/03-feature-engineering-from-statistics|Feature engineering to LLM-based CTA, prompting techniques, and experimental setup]].

### Q4. Which models, prompt serialization, metrics, and baselines define the experimental setup?
> [!tip]- Answer
> > The four models are Llama-8B, Llama-70B, gpt-mini, and gpt-4o, with gpt-4o-2024-08-06 for fine-tuning, decoded at temperature 0 for OpenAI and 0.001 for Llama. Tables are serialized as markdown with five rows, 20-word cell caps, generic Column N names for WikiTURL/Limaye, and context columns where available; SOTAB V2 uses Micro-F1 while multi-label WikiTURL and Limaye add Hamming score with OOV counted as errors. Baselines are zero-shot, 5-shot with text-embedding-3-small similarity retrieval, and 3-run self-consistency with majority voting. See [[wiki/04-models-and-experimental-setup|Models and Experimental Setup]].

### Q5. How do manual hierarchy, few-shot similarity, long-tail errors, and baseline costs behave?
> [!tip]- Answer
> > Manually constructed hierarchy without ground truth adds 3.3–16.8% F1 in zero-shot but only 1.3–3.2% in few-shot. Five-shot reaches ~90% on Limaye for all models but helps mainly small Llama-8B on SOTAB V2/WikiTURL, attributed to higher demonstration cosine similarity on Limaye (0.755 vs 0.654/0.648). SOTAB V2 errors are long-tail, and a Photograph-to-URL retrieval confusion (+13 errors) limits the few-shot gain to 0.9% F1 while 5-shot and 3x self-consistency multiply tokens for little gain. See [[wiki/05-label-hierarchy-and-manual-mapping|Label Hierarchy, Few-Shot Behavior, Errors, and Costs]].

### Q6. What are the three definition types plus error-based refinement, and how are they generated and injected?
> [!tip]- Answer
> > Initial definitions capture only pre-training background knowledge, demonstration definitions use 3 random training examples per label to fit dataset usage, and comparative definitions use validation false positives/negatives plus 3 demonstrations to give tips distinguishing confused labels. Error-based refinement reclassifies validation with demonstration definitions, then asks the LLM to update each definition from its errors, demonstrations, and old definition. Generation uses gpt-4o-2024-03-15, OpenAI prompts include all definitions, and Llama prompts include only the 10 most similar definitions by text-embedding-3-small cosine similarity. See [[wiki/06-definition-generation-and-refinement|Definition Generation and Refinement]].

### Q7. What does the Figure 5 Review example show, and what are the average gains of demonstration and refined definitions?
> [!tip]- Answer
> > Initial and refined Review definitions share a descriptive sentence while the comparative definition is keyword-oriented, refined definitions mention other labels, and demonstration definitions fit SOTAB V2 book/product domains. Background-only definitions harm all models versus zero-shot, demonstration definitions gain ~2.4% F1 on average in 11/12 setups, and refined definitions add ~3.9% over demonstration definitions in 10/12 setups to reach the best score in 10/12 cases. See [[wiki/07-definition-examples-initial-vs-refined|Definition Examples: Initial vs Refined (Figure 5)]].

### Q8. How do refined definitions change per-label errors on SOTAB V2 and false positives on WikiTURL for gpt-4o?
> [!tip]- Answer
> > On SOTAB V2 the labels with over 5 errors fall from 10 to 7, with 8/10 improving, including Mass 25→11, ItemList 10→1, and uniText 7→1, while Number and Time worsen, netting +4.5% F1 over zero-shot. Demonstration definitions beat few-shot reuse of the same data by 0.8–9.5% F1 on larger OpenAI models, with refined definitions at least +3.6% over few-shot. On multi-label WikiTURL definitions make the model predict fewer labels per column, raising precision and Hamming score by 4.9%. See [[wiki/08-sotab-v2-label-results|SOTAB V2 Per-Label Results (Table 7)]].

### Q9. How does the two-step self-correction reviewer work and when does it pay off token-wise?
> [!tip]- Answer
> > The reviewer receives the task description, label set, test table, and step-one classification and is asked to review it, tested as zero-shot, demonstration-definition, or selected comparative-definition review keyed to the first prediction. It generally does not help Llama or gpt-mini but lifts gpt-4o by at least 1.7% F1 on Limaye and SOTAB with demonstration definitions. Selective comparative definitions are cheaper per column than full demonstration definitions, while zero-shot self-correction costs more than one-step zero-shot because the reviewer explains changes. See [[wiki/09-comparative-definitions-analysis|Comparative Definitions and Self-Correction]].

### Q10. How does fine-tuning compare to definitions-as-explanations and multi-task tuning, and what does knowledge prompting add on top?
> [!tip]- Answer
> > Simple fine-tuning plus zero-shot testing gains +6.3% to +32.3% F1, largest on Llama-8B, except only +1.1% for gpt-4o on multi-label WikiTURL where label combinations shift. Multi-task CTA plus definition generation adds ~2% for Llama over simple tuning, while stuffing definitions as per-example explanations hurts versus simple tuning. Knowledge prompting on the best fine-tuned model lifts large gpt-4o by at least 3% with comparative/refined definitions but mostly leaves smaller fine-tuned models unchanged, except 8B on WikiTURL with comparative definitions. See [[wiki/10-model-comparison-sotab-wikiturl|Model Comparison across SOTAB V2 and WikiTURL (Llama-8B/70B, GPT-mini)]].

### Q11. What do Table 12 errors and Table 13 costs show about fine-tuned gpt-4o with refined definitions?
> [!tip]- Answer
> > On SOTAB V2 Duration falls 21→0 with smaller drops for Identifier, weight, and unitCode to reach 91.8% F1 (+4%), while WikiTURL gains 2.9% Hamming/F1 with fewer multi-label false positives. Fine-tuned zero-shot costs $0.002/column versus $0.007–$0.009 on SOTAB V2 and $0.020–$0.023 on WikiTURL with error-based definitions, so refined prompting is cheaper in total for these small workloads. Beyond about 94009 columns the fixed fine-tuning cost amortizes and fine-tuned zero-shot becomes cheaper per column. See [[wiki/11-detailed-label-results-table-12|Detailed Label Results (Table 12): SOTAB V2 Errors, Cost Analysis, and Conclusions]].

### Q12. Where are the paper artifacts released and what do references [1]–[46] cover?
> [!tip]- Answer
> > Code, prompts, data, generated definitions, and LLM responses are in the GitHub repository https://github.com/wbsg-uni-mannheim/TabAnnGPT under the folder KnowledgeSelfRefinementForCTA. References [1]–[46] span DBpedia, Freebase, table annotation systems such as Sherlock, TABBIE, TURL, CHORUS, SANTOS, and SOTAB, plus LLM methods including Self-Refine, instruction induction, self-repair surveys, and generated knowledge prompting. See [[wiki/12-artifacts-and-related-work|Artifacts and Related-Work Citations]].

### Q13. What do the closing references [47]–[54] cite?
> [!tip]- Answer
> > Entry [47] is Wang et al. on self-consistency for chain-of-thought at ICLR 2023 and [48] is RACOON retrieval-augmented CTA with a knowledge graph at the NeurIPS 2024 table workshop. Entries [49]–[50] cover web-table entity linking with multiple KBs and Table-LLM-Specialist generator-validator fine-tuning. Entries [51]–[54] cite SATO contextual type detection, Jellyfish for data preprocessing, a web-table survey, and TableLlama generalist table models. See [[wiki/13-references-tail|References Tail — Zhang, Suhara, and Remaining Citations [47]–[54]]].

### Q14. (Evaluation) For a new CTA workload, which strategy wins: non-fine-tuned refined-definition prompting or fine-tuned zero-shot plus refined definitions?
> [!tip]- Answer
> > Select non-fine-tuned refined-definition prompting for small workloads because it reaches near-fine-tuning F1 at lower total cost without paying fixed fine-tuning tokens. Select fine-tuned gpt-4o tested with refined definitions for large or repeated workloads beyond roughly 94k columns, since $0.002/column inference amortizes fine-tuning and peak F1 reaches 91.8% on SOTAB V2. Avoid standalone self-correction except for large models with definitions, where it adds at least 1.7% F1. See [[wiki/11-detailed-label-results-table-12|Detailed Label Results (Table 12): SOTAB V2 Errors, Cost Analysis, and Conclusions]].
