[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix Worked Multi-hop Example
**In one sentence:** The appendix traces multi-hop QA through LLM triple filtering (e.g., Gloria / Old Guard / Aulad), a full Erik Hort PPR pipeline, Table 8 QA scores where HippoRAG 2 leads, and a cost analysis showing efficiency tradeoffs.
## Key points
- Triple filtering removes irrelevant OpenIE facts: e.g., for "Do both films Gloria (1980 Film) and A New Life (Film) have directors from the same country?" it keeps only ("gloria","written and directed by","john cassavetes") and ("a new life","directed by","alan alda").
- For "What is the date of death of the director of film The Old Guard (1960 Film)?" filtering keeps only ("the old guard","directed by","gilles grangier") plus the 1960 French comedy film type triple.
- For "When is the composer of film Aulad (1968 Film)'s birthday?" filtering keeps only ("aulad","has music composed by","chitragupta shrivastava") plus the 1968 Hindi drama type triple.
- The Erik Hort worked pipeline shows Query-to-Triple keeping only ("Erik Hort","born in","Montebello") and ("Erik Hort","born in","New York"), seeding PPR with ("Montebello",1.0), ("Erik Hort",0.995), ("New York",0.989), and returning Montebello, New York (Rockland County) as top passages.
- Table 8 (EM/F1, Llama-3.3-70B-Instruct) gives HippoRAG 2 Avg 48.0/59.8 vs NV-Embed-v2 45.9/57.0, GritLM-7B 44.9/56.1, and HippoRAG 42.8/53.1; with GPT-4o-mini HippoRAG 2 Avg is 44.3/58.1.
- Error analysis finds only 2% of samples lack supporting-passage phrases in one-hop neighbors of linked nodes, and in 50% of samples at least half of linked phrase nodes appear in supporting documents, but graph search still fails (e.g., "Philippe, Duke of Orléans" key phrase identified yet top-5 retrieval imperfect).
- Cost on MuSiQue (11k docs, Llama-3.3-70B-Instruct on 4x H100 via vLLM) shows HippoRAG 2 uses far fewer tokens than LightRAG/GraphRAG, is much faster than GraphRAG/LightRAG but slightly slower than RAPTOR/HippoRAG, with higher memory from fact embeddings deemed acceptable.
---
## Triple filtering prompts (Figure 4)
**Covers:** Figure 4. LLM prompts for triple filtering (recognition memory), p.14

Input template:

> Question: {}
> Fact Before Filter: {}
> Fact After Filter: {}

Worked filter traces (verbatim triples):

- Question: Do both films: Gloria (1980 Film) and A New Life (Film) have the directors from the same country?
  - Fact Before Filter: `[["sebasti n lelio watt", "received acclaim for directing", "gloria"], ["gloria", "is", "1980 american thriller crime drama film"], ["a brand new life", "is directed by", "ounie lecomte"], ["gloria", "written and directed by", "john cassavetes"], ["a new life", "directed by", "alan alda"]]`
  - Fact After Filter: `[["gloria","is","1980 american thriller crime drama film"],["gloria","written and directed by","john cassavetes"],["a new life","directed by","alan alda"]]`

- Question: What is the date of death of the director of film The Old Guard (1960 Film)?
  - Fact Before Filter: `[["the old guard", "is", "1960 french comedy film"], ["gilles grangier", "directed", "the old guard"], ["the old guard", "directed by", "gilles grangier"], ["the old fritz", "directed by", "gerhard lamprecht"], ["oswald albert mitchell", "directed", "old mother riley series of films"]]`
  - Fact After Filter: `[["the old guard","is","1960 french comedy film"],["gilles grangier","directed","the old guard"],["the old guard","directed by","gilles grangier"]]`

- Question: When is the composer of film Aulad (1968 Film) 's birthday?
  - Fact Before Filter: `[["aulad", "has music composed by", "chitragupta shrivastava"], ["aadmi sadak ka", "has music by", "ravi"], ["ravi shankar sharma", "composed music for", "hindi films"], ["gulzar", "was born on", "18 august 1934"], ["aulad", "is a", "1968 hindi language drama film"]]`
  - Fact After Filter: `[["aulad","has music composed by","chitragupta shrivastava"],["aulad","is a","1968 hindi language drama film"]]`

## HippoRAG 2 pipeline example (Figure 5)
**Covers:** Figure 5. An example of HippoRAG 2 pipeline, p.15 — Erik Hort county question

| Step | Content (verbatim) |
|------|-------------------|
| Question | What county is Erik Hort's birthplace a part of? |
| Triples | ("Erik Hort", "born in", "Montebello"), ("Erik Hort", "born in", "New York"), ("Erik Hort", "is a", "American"), ("Erik Hort", "born on", "February 16, 1987"), ("Erik Hort", "is a", "Soccer player") |
| Filtered Triples | ("Erik Hort", "born in", "Montebello"), ("Erik Hort", "born in", "New York") |
| Seed Phrase Nodes | ("Montebello", 1.0), ("Erik Hort", 0.995), ("New York", 0.989) |
| Seed Passage Nodes (Title) | ("Erik Hort", 0.05), ("Horton Park (Saint Paul, Minnesota)", 0.031), ("Hertfordshire", 0.028), … |

Returned Top Passages (top-ranked PPR nodes and final answer highlighted in source):

1. Erik Hort — "Erik Hort (born February 16, 1987 in Montebello, New York) is an American soccer player who is currently a Free Agent."
2. Horton Park (Saint Paul, Minnesota) — "Horton Park is a small arboretum in Saint Paul, Minnesota, United States. Known primarily for its variety of trees, Horton Park has become a symbol of the Saint Paul Midway community."
3. Montebello, New York — "Montebello (Italian: "Beautiful mountain") is an incorporated village in the town of Ramapo, Rockland County, New York, United States. It is located north of Suffern, east of Hillburn, south of Wesley Hills, and west of Airmont. The population was 4,526 at the 2010 census."
4. Hertfordshire — "Hertfordshire is the county immediately north of London and is part of the East of England region, a mainly statistical unit. A significant minority of the population across all districts are City of London commuters. To the east is Essex, to the west is Buckinghamshire and to the north are Bedfordshire and Cambridgeshire."
5. Hull County, Quebec — "Hull County, Quebec is an historic county of Quebec, Canada. It was named after the town of the same name (Hull or Kingston-upon-Hull) in East Yorkshire, England. It is located on the north shore of the Ottawa River and is part of the Outaouais, one of roughly 12 historical regions of Québec."

## QA performance (Table 8)
**Covers:** Table 8. QA performance (EM / F1 scores) on RAG benchmarks, p.16

Note from chunk: "No retrieval means evaluating the parametric knowledge of the readers. HippoRAG (and HippoRAG 2) uses the denoted LLM for OpenIE (triple filtering) and QA reading." Columns: Simple QA (NQ, PopQA), Multi-Hop QA (MuSiQue, 2Wiki, HotpotQA), Discourse Understanding (LV-Eval, NarrativeQA), Avg.

Llama-3.3-70B-Instruct:

| Retrieval | NQ | PopQA | MuSiQue | 2Wiki | HotpotQA | LV-Eval | NarrativeQA | Avg |
|---|---|---|---|---|---|---|---|---|
| None | 40.2 / 54.9 | 28.2 / 32.5 | 17.6 / 26.1 | 36.5 / 42.8 | 37.0 / 47.3 | 4.0 / 6.0 | 3.4 / 12.9 | 29.7 / 38.4 |
| Contriever | 45.0 / 58.9 | 41.6 / 53.1 | 24.0 / 31.3 | 38.1 / 41.9 | 51.3 / 62.3 | 5.7 / 8.1 | 6.5 / 19.7 | 37.4 / 46.9 |
| BM25 | 44.7 / 59.0 | 39.1 / 49.9 | 20.3 / 28.8 | 47.9 / 51.2 | 52.0 / 63.4 | 4.0 / 5.9 | 4.4 / 18.3 | 38.0 / 47.7 |
| GTR (T5-base) | 45.5 / 59.9 | 43.2 / 56.2 | 25.8 / 34.6 | 49.2 / 52.8 | 50.6 / 62.8 | 4.8 / 7.1 | 6.8 / 19.9 | 40.0 / 50.4 |
| GTE-Qwen2-7B-Instruct | 46.6 / 62.0 | 43.5 / 56.3 | 30.6 / 40.9 | 55.1 / 60.0 | 58.6 / 71.0 | 5.7 / 7.1 | 7.9 / 21.3 | 43.8 / 54.9 |
| GritLM-7B | 46.8 / 61.3 | 42.8 / 55.8 | 33.6 / 44.8 | 55.8 / 60.6 | 60.7 / 73.3 | 7.3 / 9.8 | 8.2 / 23.9 | 44.9 / 56.1 |
| NV-Embed-v2 (7B) | 47.3 / 61.9 | 42.9 / 55.7 | 34.7 / 45.7 | 57.5 / 61.5 | 62.8 / 75.3 | 7.3 / 9.8 | 8.9 / 25.7 | 45.9 / 57.0 |
| RAPTOR | 36.9 / 50.7 | 43.1 / 56.2 | 20.7 / 28.9 | 47.3 / 52.1 | 56.8 / 69.5 | 2.4 / 5.0 | 5.1 / 21.4 | 38.1 / 48.8 |
| GraphRAG | 30.8 / 46.9 | 31.4 / 48.1 | 27.3 / 38.5 | 51.4 / 58.6 | 55.2 / 68.6 | 4.8 / 11.2 | 6.8 / 23.0 | 36.7 / 49.6 |
| LightRAG | 8.6 / 16.6 | 2.1 / 2.4 | 0.5 / 1.6 | 9.4 / 11.6 | 2.0 / 2.4 | 0.8 / 1.0 | 1.0 / 3.7 | 4.2 / 6.6 |
| HippoRAG | 43.0 / 55.3 | 42.7 / 55.9 | 26.2 / 35.1 | 65.0 / 71.8 | 52.6 / 63.5 | 6.5 / 8.4 | 4.4 / 16.3 | 42.8 / 53.1 |
| HippoRAG 2 | 48.6 / 63.3 | 42.9 / 56.2 | 37.2 / 48.6 | 65.0 / 71.0 | 62.7 / 75.5 | 9.7 / 12.9 | 8.9 / 25.9 | 48.0 / 59.8 |

GPT-4o-mini:

| Retrieval | NQ | PopQA | MuSiQue | 2Wiki | HotpotQA | LV-Eval | NarrativeQA | Avg |
|---|---|---|---|---|---|---|---|---|
| None | 35.2 / 52.7 | 16.1 / 22.7 | 11.2 / 22.0 | 30.2 / 36.3 | 28.6 / 41.0 | 3.2 / 5.0 | 2.7 / 14.1 | 22.6 / 33.1 |
| NV-Embed-v2 (7B) | 43.5 / 59.9 | 41.7 / 55.8 | 32.8 / 46.0 | 54.4 / 60.8 | 57.3 / 71.0 | 7.3 / 10.0 | 5.1 / 24.2 | 42.9 / 55.7 |
| RAPTOR | 37.8 / 54.5 | 41.9 / 55.1 | 27.7 / 39.2 | 39.7 / 48.4 | 50.6 / 64.7 | 5.6 / 9.2 | 4.1 / 21.8 | 36.9 / 49.7 |
| GraphRAG | 38.0 / 55.5 | 30.7 / 51.3 | 27.0 / 42.0 | 45.7 / 61.0 | 51.4 / 67.6 | 4.9 / 11.0 | 5.4 / 20.9 | 36.0 / 52.6 |
| LightRAG | 2.8 / 15.4 | 1.9 / 14.8 | 2.0 / 9.3 | 2.5 / 12.1 | 9.9 / 20.2 | 0.9 / 5.0 | 1.0 / 9.0 | 3.6 / 13.9 |
| HippoRAG | 37.2 / 52.2 | 42.5 / 56.2 | 24.0 / 35.9 | 59.4 / 67.3 | 46.3 / 60.0 | 4.8 / 7.6 | 2.1 / 16.1 | 38.9 / 51.2 |
| HippoRAG 2 | 43.4 / 60.0 | 41.7 / 55.7 | 35.0 / 49.3 | 60.5 / 69.7 | 56.3 / 71.1 | 10.5 / 14.0 | 5.8 / 25.2 | 44.3 / 58.1 |

## Error analysis and cost / efficiency
**Covers:** pp.16–17: recognition-memory / graph-construction / PPR failure discussion + §F Cost and Efficiency (MuSiQue 11k docs)

Verbatim claims:

- "the triples has failed, where HippoRAG 2 directly uses the results from dense retrieval as a substitute. Overall, though recognition memory is an essential component, the precision of the triple filter has room for further improvement."
- "Graph construction is challenging to evaluate, but we find that only 2% of the samples do not contain any phrases from the supporting passages within the one-hop neighbors of the linked nodes. Given our dense-sparse integration, we can assume that the graphs we construct generally include most of the potentially exploitable information."
- "In 50% of the samples, at least half of the linked phrase nodes appear in the supporting documents. However, the final results remain unsatisfactory due to the graph search component. For example, in the second case from Table 11, the recognition memory identifies the key phrase ”Philippe, Duke of Orléans” from the query, but the graph search fails to return perfect results among the top-5 retrieved passages."
- Deployment: "we run Llama-3.3-70B-Instruct on a machine equipped with four NVIDIA H100 GPUs, utilizing tensor parallelism via vLLM (Kwon et al., 2023)."
- Measurement: "we track the computational resources (# of tokens, indexing time, time per query and GPU memory) usage when indexing and performing QA on the MuSiQue corpus (11k documents) using the Llama-3.3-70B-Instruct model. We compare HippoRAG 2 against NV-Embed-v2 (Lee et al., 2025), RAPTOR (Sarthi et al., 2024), LightRAG (Guo et al., 2024), HippoRAG (Gutiérrez et al., 2024) and GraphRAG (Edge et al., 2024) in Table 12. For the memory requirements, we ignore all memory for model weights since it is shared across all systems."
- "HippoRAG 2 not only outperforms these RAG methods in QA and retrieval performance but also uses much fewer tokens compared to LightRAG and GraphRAG. In terms of time, we note that HippoRAG 2 is much more efficient than GraphRAG and LightRAG while only being slightly less efficient than both RAPTOR and HippoRAG. HippoRAG 2 ’s use of fact embeddings does increase its memory requirements compared to our baselines, however, we believe that this is an acceptable tradeoff given our method’s performance benefits. Additionally, while all approaches lag behind standard RAG in terms of time and memory efficiency, HippoRAG 2 is the only one that outperforms this strong baseline substantially."
