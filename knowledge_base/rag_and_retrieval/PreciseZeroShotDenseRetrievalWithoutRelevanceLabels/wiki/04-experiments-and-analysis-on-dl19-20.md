[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Experiments and Analysis on DL19/20: Generative Models, Fine-tuned Encoders, and Conclusions
**In one sentence:** Analysis on TREC DL19/20 shows all tested instruction LMs improve unsupervised Contriever with larger models helping more, weaker LMs slightly hurt a fine-tuned encoder while InstructGPT still helps, and the paper concludes HyDE delegates relevance modeling to generation so no relevance labels are needed.
## Key points
- Table 4 reports NDCG@10 on TREC DL19/20 for HyDE with different instruction LMs and with a fine-tuned encoder, marking best relevance-free and overall models bold.
- Section 5 studies the HyDE backbone — the generative LLM and contrastive encoder — by varying smaller language models and fine-tuned encoders on TREC DL19/20.
- HyDE was tested with a 52-billion Cohere model (command-xlarge-20221108) and an 11-billion FLAN model (FLAN-T5-xxl), and all models improve unsupervised Contriever with larger models bringing larger improvements.
- The Cohere model is described as still experimental without much detail disclosed, so the chunk only tentatively hypothesizes that training techniques may have played a role in performance differences.
- HyDE with a fine-tuned encoder is explicitly not the intended usage, since HyDE is more powerful and irreplaceable when few relevance labels are present.
- Less powerful instruction LMs can negatively impact the fine-tuned retriever ContrieverFT (in-domain supervisedly fine-tuned for TREC DL19/20), but degradations remain small, while InstructGPT can further raise performance especially on DL19.
- The InstructGPT gain suggests certain factors are not captured by the fine-tuned encoder but only by the generative model.
- For deployment, HyDE matches a fine-tuned model at system start with no other relevance-free model able to offer that, then a supervised retriever is gradually rolled out as logs grow, leaving only less common and emerging queries to HyDE.
---
## 5.1 Effect of Different Generative Models
**Covers:** Experimental results, ablations on generative models and encoders, and conclusions — §5–§5.1

Table caption in chunk:

> "Table 4: NDCG@10 on TREC DL19/20. Effect of changing different instruction LMs and using fine-tuned encoder. Best w/o relevance and overall models are marked bold."

Claims:

- "In Table 4, we show HyDE using other instruction-following language models."
- "In particular, we consider a 52-billion Cohere model (command-xlarge-20221108) and a 11-billion FLAN model (FLAN-T5-xxl; Wei et al. (2022))."
- "Generally, we observe that all models bring improvement to the unsupervised Contriever, with larger models bringing larger improvements."
- "At the time when this paper is written, the Cohere model is still experimental without much detail disclosed."
- "We can only tentatively hypothesize that training techniques may have also played some role in the performance difference."
- Footnote: "Model sizes are from https://crfm.stanford.edu/helm/v1.0/?models."

## 5.2 HyDE with Fine-tuned Encoder
**Covers:** Experimental results, ablations on generative models and encoders, and conclusions — §5.2

Verbatim framing:

> "To begin with, HyDE with fine-tuned encoder is not the intended usage: HyDE is more powerful and irreplaceable when few relevance labels are present."
> "Here we are interested to find out if and how HyDE embedding can affect fine-tuned encoders."

Findings:

- "In Table 4, we see that less powerful instruction LMs can negatively impact the overall performance of the fine-tuned retriever."
- "(To remind our readers, ContrieverFT is in-domain supervisedly fine-tuned for TREC DL19/20)."
- "The performance degradations remain small."
- "On the other hand, we also observe the InstructGPT model able to further bring up the performance, especially on DL19."
- "This suggests that there may still exist certain factors not captured by the fine-tuned encoder but only by the generative model."

## 4.4 Tail: Multilingual context in chunk
**Covers:** Experimental results, ablations on generative models and encoders, and conclusions — §4.4 tail

- Multilingual setup poses additional challenges: "The small-sized contrastive encoder gets saturated as the number of languages scales" while the generative LLM faces the opposite issue where lower-resource languages leave "the high capacity LLM" under-trained.
- "Nevertheless, in Table 3, we still find HyDE able to improve the mContriever model."
- "It can outperform non-Contriever models fine-tuned on and transferred from MS-MARCO."
- "On the other hand, we do observe some margins between HyDE and fine-tuned mContrieverFT."
- "Since HyDE and mContrieverFT use similar contrastive encoders, we hypothesize this is because the non-English languages we considered are under-trained in both pre-training and instruction learning stages."
- Fragment on instructions: "under-specification of the instruction; more elaborative instructions may help."

## 6 Conclusion
**Covers:** Experimental results, ablations on generative models and encoders, and conclusions — §6

Core contrast:

> "Compare it to some of the other recently seen retrievers or re-ranker. These other models probably differ in their architecture, training method, and/or task, but probably all of them involve modeling relevance scores between a pair of query and document."
> "Dense retrievers consider vector similarities while self-attentive re-rankers regression scores."
> "In comparison, the concept of relevance in HyDE is captured by an NLG model and the language generation process."
> "We demonstrate in many cases, HyDE can be as effective as dense retrievers that learn to model numerical relevance scores."

Open questions raised verbatim:

> "So, is numerical relevance just a statistical artifact of language understanding?"
> "Will a weak retriever theoretically suffice as the NLU & NLG models rapidly become stronger?"
> "Rushing to conclusions is not smart; more works need to be done to get answers."

Contributions and future work:

> "Concretely in this paper, we introduce a new paradigm of interactions between LLM and dense encoder/retriever."
> "We demonstrate (part of) relevance modeling and instruction understanding can be delegated to the more powerful and flexible LLM."
> "As a consequence, the need for relevance labels is removed."
> "We are excited to see how this can be generalized further to more sophisticated tasks like multi-hop retrieval/QA and conversational search."

Practical rollout:

> "We argue HyDE is also of practical use though not necessarily over the entire lifespan of a search system."
> "At the very beginning of the life of the search system, serving queries using HyDE offers performance comparable to a fine-tuned model, which no other relevance-free model can offer."
> "As the search log grows, a supervised dense retriever can be gradually rolled out."
> "As the dense retriever grows stronger, more queries will be routed to it, with only less common and emerging ones going to HyDE backend."
