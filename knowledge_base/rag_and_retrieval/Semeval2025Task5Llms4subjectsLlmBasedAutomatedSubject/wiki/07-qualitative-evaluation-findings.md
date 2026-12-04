> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Qualitative Evaluation Findings
**In one sentence:** Qualitative librarian evaluation on 122 shared records (k=5 to 20) ranks DNB-AI-Project first on precision with a purely LLM-based ensemble plus few-shot prompting without fine-tuning, keeps DUTIR831, RUC Team and Annif in the top four, and shows domain unevenness alongside a GPT-4o Assistant-API baseline that ranked below participants.
## Key points
- The qualitative remainder focuses on case 2, where only Y labels are treated as correct.
- Results cover 122 evaluated records shared across all-subjects and tib-core, so they do not distinguish between the two collections; silp_nlp was not evaluated qualitatively because it was submitted after the deadline.
- Figure 3 reports six metrics — P@5, R@5, F1@5, Avg. P@k, Avg. R@k, and Avg. F1@k — with k ranging from 5 to 20 in the qualitative setting.
- DNB-AI-Project emerged as the best-performing system in qualitative evaluations while DUTIR831, RUC Team, and Annif remained among the top four from the quantitative leaderboard.
- Precision measured the proportion of predicted subjects marked correct by subject librarians, while recall was adjusted to account for newly identified correct subjects not present in the gold standard.
- DNB-AI-Project achieved high precision among the top 20 recalled subjects using a purely LLM-based approach with an ensemble of LLMs and few-shot prompting requiring no fine-tuning.
- Among 14 evaluated domains, Computer Science (inf) had the highest average recall, Homa and last_minute had no predictions for Linguistics (lin) and Literature Studies (lit), most teams struggled with Engineering (tec) and Traffic Engineering (ver), and DNB-AI-Project and RUC Team were consistent across all domains while Architecture (arc) showed top-2 precision.
- The GPT-4o via Assistant API baseline retrieved 50 GND subjects per TIBKAT record from OpenAI vector stores with a strict-JSON exactly-50-tags prompt, suffered inconsistent schema and improperly formatted GND codes requiring repeated runs, and ranked below participant submissions.
---
## Qualitative results
**Covers:** case-2 scope through overall Figure 3 results

The chunk states that models predict "semantically distinct and relevant" subjects as top-ranked, and that:

> "Therefore, the remainder of this section focuses on case 2, where only Y labels are treated as correct."

Overall results, shown in Figure 3, report:

| Metric set | k range | Records | all-subjects vs tib-core split? |
|---|---|---|---|
| P@5, R@5, F1@5, Avg. P@k, Avg. R@k, Avg. F1@k | 5 to 20 in the qualitative setting | 122 evaluated records shared across both collections | No distinction, because records were shared |

Footnote in chunk:

> "The silp_nlp team output was not evaluated qualitatively as it was submitted after the deadline."

Leaderboard carryover:

> "The top teams from the quantitative leaderboard (DUTIR831, RUC Team, and Annif) remained among the top four, with the DNB-AI-Project emerging as the best-performing system in qualitative evaluations."

Measurement definitions given in chunk:

- "Here, precision reflected true system performance, measuring the proportion of predicted subjects marked correct by subject librarians."
- "Recall was adjusted to account for any newly identified correct subjects not present in the gold standard."

DNB-AI-Project characterization, verbatim in substance:

> "DNB-AI-Project stood out for its high precision among the top 20 recalled subjects, employing a purely LLM-based approach with an ensemble of LLMs and few-shot prompting, requiring no fine-tuning."

The chunk links this to the task premise:

> "This supports the premise of the shared task—assessing whether LLMs can generalize effectively compared to traditional machine learning approaches that rely on extensive fine-tuning."

## Domain breakdown
**Covers:** 14-domain recall and precision patterns (Figure 4a / 4b)

Among the 14 evaluated domains:

- "Computer Science (inf) consistently had the highest average recall (Figure 4a), while Linguistics (lin) and Literature Studies (lit) showed no predictions from Homa and last_minute."
- "Most teams struggled with Engineering (tec) and Traffic Engineering (ver) records, and Annif and DUTIR831 also exhibited low recall for History (his) and Economics (oek)."
- "In contrast, the DNB-AI-Project and RUC Team demonstrated consistent performance across all domains."
- "Finally, as shown in Figure 4b, precision did not always align with recall rankings; the Architecture (arc) domain, however, exhibited the top 2 highest precision among all domains."

## Baseline and discussion
**Covers:** Section 8 Discussion — GPT-4o Assistant-API baseline

To establish a reference point, the authors developed a baseline using OpenAI's GPT-4o via the Assistant API:

- "Two assistants were configured—one for all-subjects and another for tib-core—each equipped with the respective GND subject taxonomies stored in OpenAI's vector stores."
- "For each TIBKAT record, the assistants embedded the title and abstract and queried the vector store to retrieve 50 GND subjects."
- "Both assistants followed an identical prompt that defined their role as a subject matter expert in a technical library using the GND taxonomy."
- The prompt "instructed them to select exactly 50 valid, semantically relevant subject tags based on the input title and abstract, and return them in a strict JSON format."
- It "also enforced constraints such as avoiding duplicates and non-matching entries, and supported bilingual input in German and English."

Reliability and ranking:

> "Despite using a GPT LLM and a well-structured prompt, the Assistant API presented reliability issues: for some records, the output JSON was inconsistent with the schema, or contained improperly formatted GND codes, requiring repeated runs to obtain usable results."

> "The Assistant API is still in beta, and its stability at scale remains uncertain."

> "This baseline ranked below participant submissions as shown on the leaderboard."

Interpretation given in chunk:

> "These findings highlight that while a general-purpose LLM with vector retrieval and prompt engineering—accessed via the Assistant API interface—offers quick prototyping, effective subject tagging requires more specialized and robust approaches, as shown by the top-performing teams."

## Conclusion
**Covers:** Section 9 Conclusion — four takeaways and resources

> "SemEval-2025 Task 5: LLMs4Subjects presented the first evaluation of LLMs for GND-based subject indexing in bilingual (German/English) technical library records, combining quantitative metrics with expert assessments."

"The task revealed four key takeaways: multilingual models and training data outperformed monolingual ones (RQ1, RQ2); synthetic data and retrieval-augmented pipelines improved performance, underscoring the value of data diversity and system design (RQ3); and smaller, well-engineered systems often rivaled large instruction-tuned LLMs, highlighting trade-offs between scale and specialization (RQ4)."

Resources and next edition:

- "All data, code, and evaluation resources are openly available at https://github.com/jd-coderepos/llms4subjects."
- "A second edition of the task is planned, with an emphasis on energy- and compute-efficient LLM systems."

**Covers:** qualitative librarian evaluation (case 2: only Y labels correct), Figure 3 metrics P@5/R@5/F1@5 and Avg. P@k/R@k/F1@k for k=5–20 on 122 records, domain findings, GPT-4o baseline discussion, and conclusion takeaways
