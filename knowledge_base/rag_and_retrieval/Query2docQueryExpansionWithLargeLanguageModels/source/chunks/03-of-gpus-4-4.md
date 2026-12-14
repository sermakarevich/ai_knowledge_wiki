# of GPUs 4 4

# of GPUs 4 4
warmup steps 1000 1000
batch size 64 64
epoch 3 6
_α_ n.a. 0.2
negatives depth 1000 200
query length 144 144
passage length 144 144




# of negatives 15 23


Table 7: Hyper-parameters for training dense retrievers
on MS-MARCO passage ranking dataset.


For dense retrieval experiments in Table
1, we list the hyperparameters in Table 7.
When training dense retrievers with distillation

from cross-encoder, we use the same teacher
score released by Wang et al.. The SimLM
and E5 checkpoints for initialization are publicly available at [https://huggingface.](https://huggingface.co/intfloat/simlm-base-msmarco)
[co/intfloat/simlm-base-msmarco](https://huggingface.co/intfloat/simlm-base-msmarco) and
[https://huggingface.co/intfloat/](https://huggingface.co/intfloat/e5-base-unsupervised)
[e5-base-unsupervised.](https://huggingface.co/intfloat/e5-base-unsupervised) To compute the
text embeddings, we utilize the [CLS] vector for
SimLM and mean pooling for E5. This makes sure
that the pooling mechanisms remain consistent
between intermediate pre-training and fine-tuning.
The training and evaluation of a dense retriever
take less than 10 hours to finish.

When prompting LLMs, we include 4 in-context
examples from the MS-MARCO training set. To
increase prompt diversity, we randomly select 4
examples for each API call. A complete prompt
is shown in Table 11. On the budget side, we
make about 550k API calls to OpenAI’s service,



which costs nearly 5k dollars. Most API calls are
used to generate pseudo-documents for the training
queries.


For GPT-4 prompting, we find that it has a tendency to ask for clarification instead of directly
generating the pseudo-documents. To mitigate this
issue, we set the system message to “ _You are asked_
_to_ _write_ _a_ _passage_ _that_ _answers_ _the_ _given_ _query._
_Do not ask the user for further clarification._ ”.


Regarding out-of-domain evaluations on DBpedia (Hasibi et al., 2017), NFCorpus (Boteva et al.,
2016), Scifact (Wadden et al., 2020), Trec-Covid
(Voorhees et al., 2021), and Touche2020 (Bondarenko et al., 2022), SimLM’s results are based
on the released checkpoint by Wang et al..


For ablation experiments in Figure 2, we finetune for 40 epochs or 18k steps, whichever is
reached first.


**B** **Exploring Other Prompting Strategies**


DL 2019 DL 2020
Query2doc **69.2** 64.5
+ iterative prompt 68.6 **64.8**


Table 8: GPT-4 with iterative prompting to self-verify
the generated pseudo-documents.


Instead of generating pseudo-documents in one
round, recent work (Press et al., 2022) proposes
to iteratively prompt the LLM to improve the generation quality. We explore this intuition by asking GPT-4 to rewrite its own generated pseudodocuments with the following prompt template:


_You are asked to rewrite the passage that poten-_
_tially_ _answers_ _the_ _given_ _query._ _You_ _should_ _only_
_correct_ _the_ _factual_ _errors_ _in_ _the_ _passage,_ _do_ _not_
_ask for clarification or make unnecessary changes._


_Query:_ _{{query}}_


_# Begin of passage_
_{{passage}}_

_# End of passage_


Empirically, we find that GPT-4 makes very few
changes to the generated pseudo-documents, which
suggests that the pseudo-documents are already of
high quality or GPT-4 is not capable of correcting
its own errors. The results are shown in Table 8.

|query|who sings hey good looking|
|---|---|
|LLM generation|Hey Good Lookin’ was originally** written and recorded** by the country music singer** Hank**<br>**Williams** in **1951**. The song has since **been covered** by several other **artists** and bands,<br>including Jimmy Buffett, Conway Twitty, and Willie Nelson.|
|Groundtruth|Hey, Good Lookin’. (1951) Hey, Good Lookin’ is a** 1951** song** written and recorded** by** Hank**<br>**Williams**, and his version was inducted into the Grammy Hall of Fame in 2001. Since its<br>original 1951 recording it has** been covered** by a variety of** artists**.|
|query|trumbull marriott fax number|
|LLM generation|The fax number for the Trumbull Marriott Shelton is** 203-378**-_4444_.|
|Groundtruth|Business name: Trumbull Marriott Merritt Parkway; Address: 180 Hawley Lane Trumbull,<br>Connecticut 06611; Phone number: 203-378-4958; Fax number: **203-378**-1400; Business<br>hours: 24; Credit cards accepted: Yes; Number of employees: 10-19; Map:|
|query|what is hra and hsa|
|LLM generation|HRA stands for Health Reimbursement Arrangement. It is a type of beneft plan where an<br>**employer reimburses** employees for qualifying** medical expenses**. It also allows employers to<br>set aside money tax-free to reimburse** employees** for medical expenses that are not covered<br>under the employer’s** health insurance** plan. HSA stands for Health Savings Account. It is<br>a savings account that is used in conjunction with a qualifed** High Deductible Health Plan**<br>**(HDHP)**. An HSA enables an individual to pay for current** health** expenses and save for future<br>health expenses on a** tax**-free basis. Contributions to the account are tax|
|Groundtruth|The key difference between HRA and HSA is that HRA is an** employer** funded health beneft<br>plan that** reimburses** for** medical expenses** including personal** health insurance** policy pre-<br>miums of** employees** whereas HSA is also a** tax**-advantaged** health** beneft plan exclusively<br>available to taxpayers in the United States who are enrolled in a** High-Deductible Health Plan**<br>**(HDHP)**.|


Table 9: More examples of LLM generations. The format is the same as in Table 5.


DL 2019 DL 2020
Average 64.8 60.9
Std dev. _±_ 1.14 _±_ 1.63


Table 10: Sparse retrieval results of _query2doc_ across 3
random runs. The randomness comes from the selection
of few-shot examples and the auto-regressive sampling
of LLMs.


**C** **Results Across Multiple Runs**


In our method, there are two sources of randomness: the selection of few-shot examples and the
auto-regressive top-p sampling of LLMs. To quantify the variance of our method, we report the average and standard deviation of sparse retrieval
results across 3 random runs in Table 10. One possible improvement is to select few-shot examples
based on semantic similarity to the query. We leave
this for future work.

prompts


output



**Write a passage that answers the given query:**


**Query:** what state is this zip code 85282
**Passage:** Welcome to TEMPE, AZ 85282. 85282 is a rural zip code in Tempe, Arizona. The population
is primarily white, and mostly single. At $200,200 the average home value here is a bit higher than
average for the Phoenix-Mesa-Scottsdale metro area, so this probably isn’t the place to look for housing
bargains.5282 Zip code is located in the Mountain time zone at 33 degrees latitude (Fun Fact: this is the
same latitude as Damascus, Syria!) and -112 degrees longitude.


**Query:** why is gibbs model of reflection good
**Passage:** In this reflection, I am going to use Gibbs (1988) Reflective Cycle. This model is a recognised
framework for my reflection. Gibbs (1988) consists of six stages to complete one cycle which is able
to improve my nursing practice continuously and learning from the experience for better practice in the
future.n conclusion of my reflective assignment, I mention the model that I chose, Gibbs (1988) Reflective
Cycle as my framework of my reflective. I state the reasons why I am choosing the model as well as some
discussion on the important of doing reflection in nursing practice.


**Query:** what does a thousand pardons means
**Passage:** Oh, that’s all right, that’s all right, give us a rest; never mind about the direction, hang the
direction - I beg pardon, I beg a thousand pardons, I am not well to-day; pay no attention when I soliloquize,
it is an old habit, an old, bad habit, and hard to get rid of when one’s digestion is all disordered with eating
food that was raised forever and ever before he was born; good land! a man can’t keep his functions
regular on spring chickens thirteen hundred years old.


**Query:** what is a macro warning
**Passage:** Macro virus warning appears when no macros exist in the file in Word. When you open
a Microsoft Word 2002 document or template, you may receive the following macro virus warning,
even though the document or template does not contain macros: C:\<path>\<file name>contains macros.
Macros may contain viruses.


**Query:** when was pokemon green released
**Passage:**

Pokemon Green was released in Japan on February 27th, 1996. It was the first in the Pokemon series of
games and served as the basis for Pokemon Red and Blue, which were released in the US in 1998. The
original Pokemon Green remains a beloved classic among fans of the series.


Table 11: The full prompt used for the example in Figure 1.
