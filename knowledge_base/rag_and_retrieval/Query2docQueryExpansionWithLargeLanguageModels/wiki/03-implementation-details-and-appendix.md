[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Implementation Details and Appendix
**In one sentence:** This chunk documents the exact training hyperparameters, LLM prompting setup and API budget, GPT-4 clarification fix, iterative self-rewrite test, multi-run variance, and full prompt plus generation examples needed to reproduce query2doc.
## Key points
- Dense-retriever training uses the hyperparameters in Table 7, including 4 GPUs, batch size 64, query/passage length 144/144, and two settings differing in epochs (3 vs 6), α (n.a. vs 0.2), negatives depth (1000 vs 200), and number of negatives (15 vs 23).
- Distillation from a cross-encoder uses the same teacher score released by Wang et al., with SimLM initialized from `intfloat/simlm-base-msmarco` using the [CLS] vector and E5 from `intfloat/e5-base-unsupervised` using mean pooling to keep pooling consistent between intermediate pre-training and fine-tuning; training plus evaluation takes less than 10 hours.
- LLM prompting uses 4 in-context examples from the MS-MARCO training set, randomly reselected for each API call to increase prompt diversity, with the complete prompt shown in Table 11.
- The project made about 550k API calls to OpenAI at a cost of nearly 5k dollars, most of them to generate pseudo-documents for the training queries.
- GPT-4 tends to ask for clarification instead of generating pseudo-documents, mitigated with the system message “You are asked to write a passage that answers the given query. Do not ask the user for further clarification.”
- Iterative GPT-4 self-rewriting of pseudo-documents barely changes them (69.2→68.6 on DL 2019, 64.5→64.8 on DL 2020), suggesting the first-round pseudo-documents are already high quality or GPT-4 cannot correct its own errors.
- Sparse-retrieval query2doc varies across 3 random runs (means 64.8 on DL 2019 and 60.9 on DL 2020, with std dev ±1.14 and ±1.63) due to few-shot selection and auto-regressive top-p sampling.
---
## Dense-retriever hyperparameters
**Covers:** Hyper-parameters for training dense retrievers on MS-MARCO passage ranking (Table 7)

For dense retrieval experiments in Table 1, the chunk lists hyperparameters in Table 7:

| Hyper-parameter | Setting A | Setting B |
|---|---|---|
| # of GPUs | 4 | 4 |
| warmup steps | 1000 | 1000 |
| batch size | 64 | 64 |
| epoch | 3 | 6 |
| α | n.a. | 0.2 |
| negatives depth | 1000 | 200 |
| query length | 144 | 144 |
| passage length | 144 | 144 |
| # of negatives | 15 | 23 |

> Table 7: Hyper-parameters for training dense retrievers on MS-MARCO passage ranking dataset.

Additional training details:

- When training dense retrievers with distillation from cross-encoder, use the same teacher score released by Wang et al.
- Initialization checkpoints:
  - SimLM: `https://huggingface.co/intfloat/simlm-base-msmarco`
  - E5: `https://huggingface.co/intfloat/e5-base-unsupervised`
- Text embeddings: utilize the [CLS] vector for SimLM and mean pooling for E5.
- Quoted rationale: “This makes sure that the pooling mechanisms remain consistent between intermediate pre-training and fine-tuning.”
- “The training and evaluation of a dense retriever take less than 10 hours to finish.”

Out-of-domain and ablation setup notes from the same section:

- “Regarding out-of-domain evaluations on DBpedia (Hasibi et al., 2017), NFCorpus (Boteva et al., 2016), Scifact (Wadden et al., 2020), Trec-Covid (Voorhees et al., 2021), and Touche2020 (Bondarenko et al., 2022), SimLM’s results are based on the released checkpoint by Wang et al..”
- “For ablation experiments in Figure 2, we finetune for 40 epochs or 18k steps, whichever is reached first.”

## LLM prompting setup and budget
**Covers:** Few-shot prompt construction, sampling, API-call count and cost

- “When prompting LLMs, we include 4 in-context examples from the MS-MARCO training set.”
- “To increase prompt diversity, we randomly select 4 examples for each API call.”
- “A complete prompt is shown in Table 11.”
- “On the budget side, we make about 550k API calls to OpenAI’s service, which costs nearly 5k dollars.”
- “Most API calls are used to generate pseudo-documents for the training queries.”

## GPT-4 clarification behavior and fix
**Covers:** Observed GPT-4 prompting issue and system-message mitigation

- “For GPT-4 prompting, we find that it has a tendency to ask for clarification instead of directly generating the pseudo-documents.”
- Mitigation: “we set the system message to ‘You are asked to write a passage that answers the given query. Do not ask the user for further clarification.’”

## Exploring other prompting strategies
**Covers:** Appendix B, iterative self-verification prompt and Table 8 (GPT-4, DL 2019 / DL 2020)

Method:

- “Instead of generating pseudo-documents in one round, recent work (Press et al., 2022) proposes to iteratively prompt the LLM to improve the generation quality.”
- “We explore this intuition by asking GPT-4 to rewrite its own generated pseudo-documents with the following prompt template:”

> “You are asked to rewrite the passage that potentially answers the given query. You should only correct the factual errors in the passage, do not ask for clarification or make unnecessary changes.”
>
> “Query: {{query}}”
>
> “# Begin of passage”
> “{{passage}}”
>
> “# End of passage”

Results:

| Method | DL 2019 | DL 2020 |
|---|---|---|
| Query2doc | **69.2** | 64.5 |
| + iterative prompt | 68.6 | **64.8** |

> Table 8: GPT-4 with iterative prompting to self-verify the generated pseudo-documents.

Finding:

- “Empirically, we find that GPT-4 makes very few changes to the generated pseudo-documents, which suggests that the pseudo-documents are already of high quality or GPT-4 is not capable of correcting its own errors.”

## LLM generation examples
**Covers:** Table 9, additional LLM generations vs ground truth (same format as Table 5)

| query | LLM generation | Groundtruth |
|---|---|---|
| who sings hey good looking | Hey Good Lookin’ was originally **written and recorded** by the country music singer **Hank Williams** in **1951**. The song has since **been covered** by several other **artists** and bands, including Jimmy Buffett, Conway Twitty, and Willie Nelson. | Hey, Good Lookin’. (1951) Hey, Good Lookin’ is a **1951** song **written and recorded** by **Hank Williams**, and his version was inducted into the Grammy Hall of Fame in 2001. Since its original 1951 recording it has **been covered** by a variety of **artists**. |
| trumbull marriott fax number | The fax number for the Trumbull Marriott Shelton is **203-378**-4444. | Business name: Trumbull Marriott Merritt Parkway; Address: 180 Hawley Lane Trumbull, Connecticut 06611; Phone number: 203-378-4958; Fax number: **203-378**-1400; Business hours: 24; Credit cards accepted: Yes; Number of employees: 10-19; Map: |
| what is hra and hsa | HRA stands for Health Reimbursement Arrangement. It is a type of beneft plan where an **employer reimburses** employees for qualifying **medical expenses**. It also allows employers to set aside money tax-free to reimburse **employees** for medical expenses that are not covered under the employer’s **health insurance** plan. HSA stands for Health Savings Account. It is a savings account that is used in conjunction with a qualifed **High Deductible Health Plan (HDHP)**. An HSA enables an individual to pay for current **health** expenses and save for future health expenses on a **tax**-free basis. Contributions to the account are tax [...] | The key difference between HRA and HSA is that HRA is an **employer** funded health beneft plan that **reimburses** for **medical expenses** including personal **health insurance** policy premiums of **employees** whereas HSA is also a **tax**-advantaged **health** beneft plan exclusively available to taxpayers in the United States who are enrolled in a **High-Deductible Health Plan (HDHP)**. |

> Table 9: More examples of LLM generations. The format is the same as in Table 5.

## Results across multiple runs
**Covers:** Appendix C, variance from few-shot selection and sampling (Table 10)

|  | DL 2019 | DL 2020 |
|---|---|---|
| Average | 64.8 | 60.9 |
| Std dev. | ± 1.14 | ± 1.63 |

> Table 10: Sparse retrieval results of query2doc across 3 random runs. The randomness comes from the selection of few-shot examples and the auto-regressive sampling of LLMs.

Text claims:

- “In our method, there are two sources of randomness: the selection of few-shot examples and the auto-regressive top-p sampling of LLMs.”
- “To quantify the variance of our method, we report the average and standard deviation of sparse retrieval results across 3 random runs in Table 10.”
- “One possible improvement is to select few-shot examples based on semantic similarity to the query. We leave this for future work.”

## Full prompt example
**Covers:** Table 11, complete prompt used for the example in Figure 1

Prompt header:

> “Write a passage that answers the given query:”

Few-shot pairs included in the chunk:

- **Query:** what state is this zip code 85282
- **Passage:** Welcome to TEMPE, AZ 85282. 85282 is a rural zip code in Tempe, Arizona. The population is primarily white, and mostly single. At $200,200 the average home value here is a bit higher than average for the Phoenix-Mesa-Scottsdale metro area, so this probably isn’t the place to look for housing bargains.5282 Zip code is located in the Mountain time zone at 33 degrees latitude (Fun Fact: this is the same latitude as Damascus, Syria!) and -112 degrees longitude.
- **Query:** why is gibbs model of reflection good
- **Passage:** In this reflection, I am going to use Gibbs (1988) Reflective Cycle. This model is a recognised framework for my reflection. Gibbs (1988) consists of six stages to complete one cycle which is able to improve my nursing practice continuously and learning from the experience for better practice in the future.n conclusion of my reflective assignment, I mention the model that I chose, Gibbs (1988) Reflective Cycle as my framework of my reflective. I state the reasons why I am choosing the model as well as some discussion on the important of doing reflection in nursing practice.
- **Query:** what does a thousand pardons means
- **Passage:** Oh, that’s all right, that’s all right, give us a rest; never mind about the direction, hang the direction - I beg pardon, I beg a thousand pardons, I am not well to-day; pay no attention when I soliloquize, it is an old habit, an old, bad habit, and hard to get rid of when one’s digestion is all disordered with eating food that was raised forever and ever before he was born; good land! a man can’t keep his functions regular on spring chickens thirteen hundred years old.
- **Query:** what is a macro warning
- **Passage:** Macro virus warning appears when no macros exist in the file in Word. When you open a Microsoft Word 2002 document or template, you may receive the following macro virus warning, even though the document or template does not contain macros: C:\<path>\<file name>contains macros. Macros may contain viruses.

Target query and completion:

- **Query:** when was pokemon green released
- **Passage:** Pokemon Green was released in Japan on February 27th, 1996. It was the first in the Pokemon series of games and served as the basis for Pokemon Red and Blue, which were released in the US in 1998. The original Pokemon Green remains a beloved classic among fans of the series.

> Table 11: The full prompt used for the example in Figure 1.
