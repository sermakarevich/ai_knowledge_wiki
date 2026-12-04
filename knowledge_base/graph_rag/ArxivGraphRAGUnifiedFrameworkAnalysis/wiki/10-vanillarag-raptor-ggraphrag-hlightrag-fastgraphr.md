> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# VanillaRAG RAPTOR GGraphRAG HLightRAG FastGraphRAG CheapRAG

**In one sentence:** This chunk is a garbled extraction artifact whose only legible claims are the compared-methods roster (VanillaRAG, RAPTOR, GGraphRAG, HLightRAG, FastGraphRAG, CheapRAG), a per-dataset time/token table, Figure 11 abstract-QA scores, Figure 12 chunk-size/backbone win matrices, and observation O2 on graph quality versus construction cost.

## Key points

- The compared roster named in the chunk header is VanillaRAG, RAPTOR, GGraphRAG, HLightRAG, FastGraphRAG, and CheapRAG.
- A time/token table reports per-dataset QA cost for all six methods, e.g. on MultihopSum GGraphRAG takes 521.0 s and 353,889 tokens versus VanillaRAG at 9.1 s and 1,680 tokens.
- On Agriculture the same table reports GGraphRAG at 712.3 s and 448,762 tokens, versus VanillaRAG at 17.4 s and 5,091 tokens.
- Figure 11 reports abstract-QA Com./Div./Emp./Overall scores with method codes VR, RA, GS, LR, FG, where FG reaches Overall 93–99 across Mix, MultihopSum, Agriculture, CS, and Legal.
- Figure 12 reports MultihopSum win-rate matrices for chunk sizes 600 and 2400 and for backbones Qwen-2.5-32B, Llama-3-70B, and GPT-4o-mini, with row/column codes VR, RA, GS, LR, FG.
- The chunk preserves verbatim observation O2: graph quality determines graph-based RAG effectiveness, but judging graph quality before handling a question is an unsolved critical challenge.
- The same O2 text states that existing graph construction consumes substantial tokens yet produces redundant entities or misses relationships, so cost-efficient yet effective construction is a meaningful research direction.

---

## Compared-systems roster

**Covers:** chunk header roster

| Short code in figures | Full name in header |
|---|---|
| VR | VanillaRAG |
| RA | RAPTOR |
| GS | GGraphRAG |
| LR | HLightRAG (listed as "HLightRAG" / "LR" in figures; chunk also shows "LGraphRAG" labels in a diagram fragment) |
| FG | FastGraphRAG |
| — | CheapRAG (header only; no short code visible in the extracted figures) |

## QA time and token-cost table

**Covers:** per-dataset time/token table (Mix, MultihopSum, Agriculture, CS, Legal)

| Dataset | VanillaRAG time / token | RAPTOR time / token | GGraphRAG time / token | HLightRAG time / token | FastGraphRAG time / token | CheapRAG time / token |
|---|---|---|---|---|---|---|
| Mix | 18.7 s, 4,114 | 35.5 s, 4,921 | 72.2 s, 10,922 | 22.6 s, 5,687 | 20.9 s, 4,779 | 27.3 s, 11,720 |
| MultihopSum | 9.1 s, 1,680 | 32.7 s, 4,921 | 521.0 s, 353,889 | 33.7 s, 5,329 | 34.4 s, 5,839 | 54.1 s, 3,784 |
| Agriculture | 17.4 s, 5,091 | 20.7 s, 3,753 | 712.3 s, 448,762 | 25.3 s, 4,364 | 28.8 s, 5,640 | 47.1 s, 10,544 |
| CS | 17.8 s, 4,884 | 32.7 s, 4,921 | 442.0 s, 322,327 | 51.4 s, 4,908 | 28.2 s, 5,692 | 48.8 s, 17,699 |
| Legal | 26.2 s, 2,943 | 59.8 s, 3,573 | 231.2 s, 129,969 | 31.1 s, 4,441 | 34.0 s, 5,411 | 34.8 s, 14,586 |

## Figure 11: abstract-QA comparison (Com. / Div. / Emp. / Overall)

**Covers:** Figure 11, panels (a) Mix, (b) MultihopSum, (c) Agriculture, (d) CS, (e) Legal

| Panel | VR (Com. Div. Emp. Overall) | RA (Com. Div. Emp. Overall) | GS (Com. Div. Emp. Overall) | LR (Com. Div. Emp. Overall) | FG (Com. Div. Emp. Overall) |
|---|---|---|---|---|---|
| (a) Mix | 68, 56, 55, 62 | 77, 56, 64, 70 | 73, 65, 66, 69 | 68, 22, 34, 44 | 97, 81, 92, 93 |
| (b) MultihopSum | 74, 47, 64, 68 | 68, 48, 64, 67 | 72, 43, 65, 68 | 66, 45, 56, 64 | 100, 86, 98, 99 |
| (c) Agriculture | 84, 54, 66, 75 | 68, 42, 43, 54 | 81, 38, 62, 71 | 84, 54, 62, 74 | 99, 79, 94, 94 |
| (d) CS | 86, 47, 71, 78 | 66, 19, 39, 49 | 66, 21, 48, 51 | 80, 34, 54, 66 | 98, 79, 95, 96 |
| (e) Legal | 82, 45, 62, 68 | 63, 27, 40, 46 | 64, 26, 38, 46 | 76, 42, 44, 59 | 97, 90, 94, 97 |

Caption as extracted:

> "Figure 11: Comparison of our newly designed method on abstract QA datasets."

## Figure 12: chunk size and LLM backbone on MultihopSum

**Covers:** Figure 12, panels (a) chunk size=600, (b) chunk size=2400, (c) Qwen-2.5-32B, (d) Llama-3-70B, (e) GPT-4o-mini

Column/row order in each matrix: VR, RA, GS, LR, FG. Diagonal is 50. Values as extracted:

(a) chunk size=600:

|  | VR | RA | GS | LR | FG |
|---|---|---|---|---|---|
| VR | 50 | 27 | 30 | 78 | 67 |
| RA | 73 | 50 | 54 | 90 | 92 |
| GS | 70 | 46 | 50 | 86 | 71 |
| LR | 22 | 10 | 14 | 50 | 29 |
| FG | 33 | 8 | 19 | 71 | 50 |

(b) chunk size=2400:

|  | VR | RA | GS | LR | FG |
|---|---|---|---|---|---|
| VR | 50 | 23 | 37 | 62 | 68 |
| RA | 77 | 50 | 66 | 83 | 90 |
| GS | 63 | 34 | 50 | 70 | 72 |
| LR | 38 | 17 | 30 | 50 | 54 |
| FG | 32 | 10 | 28 | 46 | 50 |

(c) Qwen-2.5-32B:

|  | VR | RA | GS | LR | FG |
|---|---|---|---|---|---|
| VR | 50 | 19 | 10 | 18 | 68 |
| RA | 81 | 50 | 24 | 61 | 88 |
| GS | 90 | 76 | 50 | 80 | 93 |
| LR | 82 | 39 | 20 | 50 | 91 |
| FG | 32 | 12 | 7 | 9 | 50 |

(d) Llama-3-70B (as extracted; "(d)" row for VR parsed as "50 12 6 18 78"):

|  | VR | RA | GS | LR | FG |
|---|---|---|---|---|---|
| VR | 50 | 12 | 6 | 18 | 78 |
| RA | 88 | 50 | 30 | 76 | 97 |
| GS | 94 | 70 | 50 | 83 | 99 |
| LR | 82 | 24 | 17 | 50 | 95 |
| FG | 22 | 3 | 1 | 5 | 50 |

(e) GPT-4o-mini (as extracted; VR row parsed as "50 72 4 13 60"):

|  | VR | RA | GS | LR | FG |
|---|---|---|---|---|---|
| VR | 50 | 72 | 4 | 13 | 60 |
| RA | 28 | 50 | 4 | 10 | 37 |
| GS | 96 | 96 | 50 | 90 | 95 |
| LR | 87 | 90 | 10 | 50 | 87 |
| FG | 40 | 63 | 5 | 13 | 50 |

Caption as extracted:

> "Figure 12: Performance with different chunk sizes and LLM backbones on the MultihopSum dataset."

## Observation O2 and design-dimension fragment

**Covers:** O2 text block and Simple/Complex diagram labels

Verbatim O2 text as extracted:

> "O2. The quality of a graph plays a key role in determining the effectiveness of graph-based RAG methods. However, evaluating graph quality before actually handling a question remains a critical challenge that needs to be addressed. Existing graph construction methods consume a substantial number of tokens and often produce graphs with redundant entities or miss potential relationships, so designing a cost-efficient yet effective construction method is a meaningful research direction."

Legible diagram labels only (no invented relations): "Specific", "Abstract", "Simple", "Complex", "Chunk Split", "Token Cost", "Token size", "Reasoning Step", "Token Cost", "Low", "Medium", "High", "Human", "High", "Low", "Less", "More", "Vanilla RAG", "RAPTOR", "LGraphRAG", "HLightRAG", "GGraphRAG".
