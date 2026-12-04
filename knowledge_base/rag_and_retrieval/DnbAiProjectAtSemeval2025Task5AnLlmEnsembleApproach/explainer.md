> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# DNB-AI-Project at SemEval-2025 Task 5: An LLM-Ensemble Approach — In Plain Language

## What is this about?

This paper is an entry from the German National Library team to a shared contest called SemEval-2025 Task 5, nicknamed LLMs4Subjects.

The contest asks a simple library question: given only a book or paper's title plus abstract, can a computer pick the right subject headings from a large official list?

The list used here is GND-Subjects-all, the set of allowed German subject terms plus named entities actually used by the library catalogue.

Instead of training one big custom classifier, the authors use off-the-shelf open-weight chat models such as Llama 3, Mistral, Mixtral, and Teuken.

Their trick is to ask many models with many different example prompts, then let them vote as an ensemble.

The system finished 4th on automatic recall scores, but 1st in human expert ranking among the top teams.

## Why does it matter?

Libraries catalogue millions of books, theses, articles, conference papers, and reports.

Human indexing is slow, expensive, and must follow strict rules, while collections keep growing in German and English.

Automatic subject indexing could speed up cataloguing, make search better, and keep vocabularies consistent.

Most strong methods need heavy training for every term in a huge vocabulary, which is hard when terms are rare or rules change.

This work tests whether you can skip that training and just reuse what open models already know.

If it works, any library could adopt it without a large labelled training run, just prompts, embeddings, and voting.

The gap between 4th place by machine score and 1st place by human score also matters: it shows strict gold labels do not capture every helpful suggestion.

## How does it work?

Think of the pipeline in five steps: complete, map, summarise, rank, and combine.

Step 1, complete: show each model an instruction plus 8 to 12 example records with correct German subject terms, then ask for free keywords for a new title plus abstract.

The team repeats this with diverse models and 15 different prompt samplings — German-only, English-only, mixed, with few or many labels — so each model-plus-prompt pair suggests its own set.

More pairs mean more recall, because the union is larger; overlap between pairs means more precision, because repeated ideas look trustworthy.

Step 2, map: the free keywords are not yet official terms, so both keywords and the whole controlled vocabulary are turned into vectors with BGE-M3 embeddings.

Those vectors live in a Weaviate store searched with fast HNSW nearest-neighbour search, roughly logarithmic in vocabulary size, with optional hybrid BM25 support.

Each free keyword is snapped to its closest official term, keeping the similarity score and dropping very weak matches with a threshold.

Step 3, summarise: votes are counted per document by adding up mapping similarities and dividing by the number of model-plus-prompt combinations.

That gives an ensemble score from 0 to 1, high when many pairs suggested the same term with strong matches.

Step 4, rank: a separate model, Llama-3.1-8B-Instruct, reads the text plus each candidate term and rates fit from 0 for not relevant to 10 for extremely relevant.

Normalised to 0 to 1, this relevance score adds back the text context that pure voting loses, and acts as a second check on mapping errors.

Step 5, combine: final score is a weighted mix: final = alpha times ensemble + (1 minus alpha) times relevance, with best alpha at 0.3.

In plain words, trust the judge-like relevance rating about 70 percent and the crowd vote about 30 percent.

Two engineering fixes were key.

First, vocabulary adaptation: plain GND-Subjects-all missed names like countries, so plausible guesses got forced onto wrong terms.

The team extended it to 309,417 concepts — about 200,035 subject terms plus 109,382 catalogue-used named entities — mapped there, then filtered back to allowed terms.

That cut false positives without pulling in the full GND of over 1.3 million concepts or retreating to the smaller tib-core subset.

Second, ensemble pruning: starting from 9 models times 15 prompts, or 135 sets, they Monte-Carlo sampled down to 50 by best PR-AUC, then iteratively removed non-helpers down to 20.

Beyond that point adding more helpers hurts and only raises inference cost, which on 2 A100 GPUs ranged from hours for 3B models to over 17 hours times two for the 70B model on 27,987 test records.

## Where can this be used?

Any catalogue that tags titles plus abstracts with a controlled vocabulary can copy this pattern.

National and university libraries indexing theses, books, reports, and conference papers are the direct audience.

It works best for concrete topics stated or paraphrased in the text, and for German records with German instructions, where F1 at 5 reached 0.332 versus 0.307 for English.

Strong areas in testing were architecture, computer science, and economics; theses scored highest by record type.

Digital archives, museum documentation, and corporate knowledge bases with large term lists could use the same generate-then-map-then-rerank idea.

It is also a template for multilingual catalogues: leave language handling to the models, show German terms in examples, and add a translation step if English lags.

Short answer lists of around 18 terms fit search interfaces that show top 5 suggestions, where precision at 5 and recall at 5 are more useful than recall at high cutoffs.

## Conclusions & takeaways

You do not need one giant trained classifier to do useful subject indexing.

A crowd of diverse open models with varied prompts, mapped to the vocabulary and re-ranked by another model, can beat tuned competitors in human eyes.

Diversity of models matters more than diversity of prompts: Llama-70B brought recall, Mistral brought precision, and even weak Teuken helped through its different tokenizer.

Top-20 voting beat single-model or single-prompt versions on precision-recall curves and on PR-AUC at every alpha, peaking near alpha 0.2 to 0.3.

The limits are clear: generic terms like law versus international law, abstract relations, and Articles whose gold terms are not in the text still fail, with Article F1 at 5 only 0.157 versus 0.335 for Thesis.

For those hard cases, supervised learning that memorises catalogue conventions may still win, while prompt-only systems shine at helpful, specific, human-plausible tags.

## Jargon decoder

| Term | What it means in plain words |
|------|-------------------------------|
| Automated subject indexing | Picking official library topic labels for a new book or paper automatically. |
| Controlled vocabulary / GND-Subjects-all | The fixed allowed list of subject terms; GND is the German authority file behind it. |
| Few-shot prompting | Showing the model a few solved examples, then asking it to do the same for a new text. |
| Ensemble / model-times-prompt vote | Running many model-and-example combos and combining their answers instead of trusting one. |
| Embedding / BGE-M3 | Turning words into number vectors so similar meanings sit close together for search. |
| Weaviate / HNSW search | A database plus fast graph method for finding the nearest vector without scanning everything. |
| BM25 | A classic word-overlap search score, used here alongside vector search. |
| Ensemble score s_ens | How often and how strongly the crowd suggested a term, scaled 0 to 1. |
| Relevance score s_rel / rank stage | A second model's 0-to-10 rating of how well a term fits the text, scaled 0 to 1. |
| PR-AUC / Precision@5, Recall@5, F1@5 | Ways to score ranked lists; @5 means look only at the top 5 guesses. |
| tib-core vs all-subjects | A narrow technical subset versus the broad full subject collection used here. |
