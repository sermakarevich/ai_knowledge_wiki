---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: DNB-AI-Project at SemEval-2025 Task 5: An LLM-Ensemble Approach

### Q1. What paper, authors, task and main strategy open the DNB-AI-Project submission?
> [!tip]- Answer
> > The full title is DNB-AI-Project at SemEval-2025 Task 5 with the subtitle An LLM-Ensemble Approach for Automated Subject Indexing by Lisa Kluge and Maximilian Kähler of Deutsche Nationalbibliothek in Frankfurt am Main and Leipzig. It targets SemEval-2025 Task 5 LLMs4Subjects for automated subject indexing. The stated main strategy is to leverage existing capabilities of off-the-shelf foundational or instruction-tuned open-weight large language models. See [[wiki/01-dnb-ai-project-overview|DNB-AI-Project Overview]].

### Q2. How does the complete stage generate free keywords from diverse models and prompts?
> [!tip]- Answer
> > The complete stage prompts a range of diverse off-the-shelf open-weight language models with varying few-shot examples and asks them to suggest keywords for new title-plus-abstract records. Each prompt holds an instruction plus 8 to 12 example texts paired with gold-standard subject terms. The stated dual goal is to improve recall through a larger pooled term set and to improve precision through overlap across model-by-prompt combinations. See [[wiki/02-system-ensemble-pipeline|System Ensemble Pipeline]].

### Q3. How do the map, summarise and combine stages turn free keywords into a ranked controlled term list?
> [!tip]- Answer
> > The map stage embeds both generated keywords and target vocabulary with BGE-M3 embeddings without context sentences and nearest-neighbour searches a Weaviate store with HNSW search in O of log L time, keeping the most similar subject term plus its similarity and optionally filtering low-similarity matches. The summarise stage sums those mapping similarities per document over all model-by-prompt combinations and normalises to 0 to 1 by dividing by the number of combinations to yield ensemble score s_ens. The combine stage computes s_fin as alpha times s_ens plus 1 minus alpha times s_rel with alpha learned as 0.3, thus relying more on ranking than on summarisation. See [[wiki/02-system-ensemble-pipeline|System Ensemble Pipeline]].

### Q4. Why was GND-Subjects-all extended and what does the extended vocabulary contain?
> [!tip]- Answer
> > GND-Subjects-all alone could not represent complete-stage free keywords because named entities such as country names appear in the full GND but not in that collection, so plausible candidates were falsely mapped to unrelated terms and a minimum similarity threshold did not prevent the errors. The fix extends the vocabulary to 309417 distinct concepts, namely 200035 subject terms from the all-subjects collection plus 109382 named entities actually used in the DNB catalogue, avoiding the full GND of over 1.3 million concepts. Named entities map cleanly to the extended store and terms outside GND-Subjects-all are then excluded, which reduced false positives and motivated use of the broader collection rather than the tib-core subset. See [[wiki/03-vocabulary-adaptation-rank|Vocabulary Adaptation and Rank-Stage]].

### Q5. How do rank-stage relevance scoring, model and prompt choices, and ensemble optimisation work?
> [!tip]- Answer
> > Following D'Oosterlinck and coauthors, a separate Llama-3.1-8B-Instruct model rates each mapped term from 0 for not relevant to 10 for extremely relevant, normalised to 0 to 1 as s_rel to add text context to the frequency-plus-similarity ensemble score and to control the map stage. Complete-stage generation uses Llama 3 3B-Instruct and 70B-Instruct variants, Mistral 7B versions, Mixtral of Experts and Teuken-7B-Instruct with 24 to 100 output tokens, while prompts vary German-only, English-only and mixed texts with gold terms always shown in German plus variants in label count and lemma overlap. Optimisation on the dev-opt subset tested 9 models times 15 prompts as 135 suggestion sets, first Monte-Carlo sampling down to 50 combinations by best PR-AUC balance then chain-style iterative removal down to 20 contributing combinations to avoid the tipping point where more models or prompts hurt performance and inflate inference cost. See [[wiki/03-vocabulary-adaptation-rank|Vocabulary Adaptation and Rank-Stage]].

### Q6. What quantitative and qualitative results and error patterns does the system show?
> [!tip]- Answer
> > Quantitatively the system ranks fourth by averaged recall on all-subjects data with an average list length of 18, so high-k recall at k is less adequate and precision at 5, recall at 5 and F1 at 5 are more insightful, with German F1 at 5 of 0.332 above English 0.307 attributed to German instruction and German-presented vocabulary. Qualitatively it ranks first overall with a 2.8 percent F1 at 5 margin over the second-best team in the case that excludes technically correct but irrelevant keywords, scoring best in architecture, computer science and economics and worst in history, traffic engineering and mathematics. Errors favour specific terms present in or paraphrased from title plus abstract while generic gold terms are missed or over-specified and Articles perform worst where abstract text-to-term relations are complex, which is where supervised learning might have an advantage. See [[wiki/04-quantitative-qualitative-findings|Quantitative and Qualitative Findings]].

### Q7. What background literature, prompt-sampling grid and complete-stage instruction support the work?
> [!tip]- Answer
> > Cited background spans Golub on automated subject indexing, Medelyan on human-competitive indexing, Suominen on Annif, Toepfer and Seifert on fusion under concept drift, Khandagale and coauthors on Bonsai and Zhu and Zamani on ICXML for extreme multi-label classification, plus Jiang and coauthors on LLM-Blender, Lu and coauthors on routing, Wang and coauthors on fusion and Tekin and coauthors on LLM-Topla for ensembles. Appendix Table 4 defines 15 prompt-sampling configurations varying Language across German, English and Mixed, Nexamples of 8 or 12, Nlabels as random or restricted ranges, and Simlemma overlap as random or low versus high bands. The verbatim complete-stage instruction is bilingual German and English telling the assistant to reply with keywords to the user text. See [[wiki/05-references-background|References Background]].

### Q8. What do the ablations show about ensemble strategy, alpha weighting, single models and costs?
> [!tip]- Answer
> > On the dev-test set at F1-optimal calibration the top-20 ensemble reaches Precision 0.488 with Recall 0.459 and F1 0.420, ahead of one-prompt-all-models, one-model-all-prompts and one-prompt-one-model, and its precision-recall curve sits well above the others in high-precision and high-recall regions while the F1-optimal points stay close. PR-AUC peaks at alpha 0.2 to 0.3 for the top-20 at 0.411 and favours the relevance score when alpha is below 0.5 versus the ensemble score when above, with the top-20 above all ablated strategies at every alpha. Varying language models adds more ensemble value than varying prompts, with Llama-3.1-70B highest on recall, Mistral family higher on precision and Teuken worst alone yet useful for diversity, while test F1 at 5 ranges from Thesis highs to Article lows and all runs used 2 Xeon Gold 6338T CPUs with 2 A100 80GB GPUs. See [[wiki/06-appendix-instructions-ablations|Appendix Rank Instruction and Ablations]].

### Q9. What does the Table 9 overview fragment actually provide and what can it not support?
> [!tip]- Answer
> > The fragment provides only the caption for Table 9 as an overview of how many gold subject terms in the ablation set are found, not found but with one or more close suggestions, not found with only distant suggestions, and difficult, with the bottom row being Article-only. It also points to a sample text record to illustrate system difficulties without including that text, any suggestion examples or any counts. Therefore no quantitative claim about found versus missed rates or about Article-only behaviour can be reported from this fragment alone. See [[wiki/07-appendix-overview-table|Appendix Overview Table]].

### Q10. (Evaluation) Would you adopt this training-free LLM ensemble for library subject indexing over a supervised classifier?
> [!tip]- Answer
> > Adopt this ensemble when catalogue coverage, multilingual title-plus-abstract input and control against a large vocabulary matter without task-specific training, since it ranked first in expert qualitative judgement and its top-20 diverse-model vote plus rank-stage check generalises beyond gold-standard annotation quirks. Prefer a supervised multi-label classifier when gold-standard recall at high k or complex Article-level abstraction is the priority, since the 18-term lists drop early on recall, generic terms are inconsistently handled and full inference across many model-by-prompt combinations is GPU heavy. A hybrid pilot is most defensible, namely using the ensemble for specific present-in-text terms and qualitative relevance while adding supervised learning for abstract relations and strict annotation rules. See [[wiki/04-quantitative-qualitative-findings|Quantitative and Qualitative Findings]].
