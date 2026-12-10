---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: texttron/hyde

### Q1. What is the HyDE retrieval mechanism and what does it claim?
> [!tip]- Answer
> HyDE zero-shot instructs GPT-3 to generate a fictional document for the query and re-encodes it with the unsupervised Contriever retriever to search in its embedding space. It implements the paper HyDE: Precise Zero-Shot Dense Retrieval without Relevance Labels, significantly outperforms Contriever across tasks and languages, and requires no human-labeled relevance judgments. See [[wiki/01-overview|Overview]].

### Q2. What setup steps and entry points run the texttron/hyde repo?
> [!tip]- Answer
> The pipeline installs pyserini for dense retrieval and evaluation, downloads and unpacks the prebuilt Contriever FAISS index, and sets the GPT-3 API key. It then runs hyde-dl19.ipynb for the TREC DL19 experiment and hyde-demo.ipynb for an example-query pipeline walkthrough. See [[wiki/01-overview|Overview]].

### Q3. How do OpenAIGenerator and CohereGenerator produce hypothesis documents?
> [!tip]- Answer
> OpenAIGenerator calls chat.completions.create with the prompt as a user message and ranks choices by summed token logprobs, retrying with a sleep only when wait_till_success is true. CohereGenerator instead calls cohere.generate n times with fixed k=0 and returns the first generation text from each call. See [[wiki/02-src|src]].

### Q4. How does Promptor select a prompt template for a query?
> [!tip]- Answer
> Promptor.build_prompt dispatches on eight task strings: web search, scifact, arguana, trec-covid, fiqa, dbpedia-entity, trec-news, and mr-tydi, raising ValueError('Task not supported') otherwise. Only mr-tydi uses the language argument, while all other tasks format the query alone into their template. See [[wiki/02-src|src]].

### Q5. How does HyDE encode the query plus hypotheses and run end-to-end search?
> [!tip]- Answer
> HyDE.encode embeds [query] plus each hypothesis document, averages the vectors with np.mean over axis 0, and reshapes the result to (1, dim). HyDE.e2e_search chains promptor.build_prompt to generator.generate to encode to searcher.search in one call with k=10 by default. See [[wiki/02-src|src]].

### Q6. How does hyde-demo.ipynb wire the four HyDE components and step through a query?
> [!tip]- Answer
> The demo wires Promptor('web search'), OpenAIGenerator('text-davinci-003', KEY), AutoQueryEncoder('facebook/contriever', pooling='mean'), FaissSearcher over contriever_msmarco_index/, and a LuceneSearcher corpus from msmarco-v1-passage into HyDE(promptor, generator, encoder, searcher). It then steps one query through hyde.prompt, hyde.generate, hyde.encode yielding a (1, 768) vector, and hyde.search with hits resolved via corpus.doc raw contents. See [[wiki/03-top-level-files|top-level-files]].

### Q7. Should a team reproducing this repo start from the demo or the DL19 notebook, and why?
> [!tip]- Answer
> Start from hyde-demo.ipynb because it exercises the full Promptor to Generator to Encoder to Searcher chain on one query before scaling to benchmark evaluation. Once that wiring works, move to hyde-dl19.ipynb, which writes a top-1000 Contriever run over dl19-passage topics and scores it with trec_eval map, ndcg_cut.10, and recall.1000 before running HyDE. See [[wiki/03-top-level-files|top-level-files]].
