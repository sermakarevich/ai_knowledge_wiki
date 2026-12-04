> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# H.1 Under-Annotated Golds: Examples from All Three Benchmarks
**In one sentence:** Because each library holds more than one adequate skill document while annotations name only one, a router that returns a different but fully adequate skill is counted wrong by raw Hit@1, illustrated by one example per benchmark with adjudication lifting every system above its raw score.
## Key points
- The three libraries are collected from public skill repositories and the open web where the same capability routinely exists as more than one document, so a router returning a different but fully adequate skill than the annotated gold is counted wrong by raw Hit@1.
- SkillRet (mildest form — same skill twice): the library holds two skills named `mcp-builder` scraped from `@xenitV1/Antigravity-Workflows` and `@jscraik/Agent-Skills` with only the former annotated; for query `q-00425` (FieldNotes PostGIS MCP server) the router returns the other copy and the judge prefers it in both orders, calling the annotated gold "generic" with "outdated transport guidance".
- SRA-Bench (adequate skill among distractors): 636 curated skills are padded with 25,626 web-crawled distractor documents and only the curated set is annotated, yet distractors are real skill documents; for query `bigcodebench_00859` (SVM classification of iris with warn if accuracy < 0.9, warning action 'always', test size 0.33) the router returns distractor `web_22564` scikit-learn skill and the judge sides with it in all four comparisons over the two annotated golds.
- Eval-Core (extreme form — verbatim copy): in the 78K pool the gold skill `rdkit` appears a second time under a different identifier with word-for-word identical descriptions and bodies differing only marginally (4-gram Jaccard .92); the router returns the copy (`development/rdkit-sanand0-scientific-research`), raw Hit@1 counts a miss, and the judge's verdict opens with "Both documents provide essentially identical RDKit guidance".
- The next subsection reports, system by system, how far raw Hit@1 sits below the adjudicated score: adjudication lifts every system, and on every benchmark it lifts a baseline more than Gavel — progressive disclosure gains 21.1 points on SkillRet and 36.0 on Eval-Core easy against Gavel's 10.0 and 25.3, and on SRA-Bench the 8B pipeline gains 9.4 against 5.1.
- In every column of Tables 6–8 the raw Hit@1 of the full Gavel pipeline is above every other row's, including the four ablated variants; the judge sees only the task and the two documents, and a top-1 matching an annotated gold is credited without a judge call.
- Human validation on 200 judged pairs (50 per benchmark, stratified by benchmark and judge verdict, SkillTraj shortfall noted) agrees with the judge on the credit decision on 171 of 200 (86%); judge-two-order verdicts cross-tabulated as Committed-better 65 (42/18/5, agreement .646), Equal 68 (16/38/14, .559), Gold-better 67 (3/7/57, .851).
- Where judge and humans disagree they rarely point in opposite directions: on 132 pairs where the judge picked a side the human label lands opposite only 8 times; annotators would withhold credit on 19 pairs the judge credited and grant it on 10 the judge withheld (a lean toward generosity of 9 in 200), and the chunk treats human labels as a check only since serving a task can turn on a detail deep in a thousands-token document.
---
## H.1 context
**Covers:** Appendix H.1, pp. 24–25 — under-annotated golds premise

The three libraries are collected from public skill repositories and the open web, where the same capability routinely exists as more than one document. The gold annotations name one of them, and a router that returns a different but fully adequate skill is counted wrong by raw Hit@1. The three examples below, one per benchmark, show what such a miss looks like. The next subsection reports, system by system, how far raw Hit@1 sits below the adjudicated score.

## SkillRet: two copies of one skill, one annotated
**Covers:** H.1 SkillRet example, query q-00425

The mildest form is a library that holds the same skill twice. The SkillRet library contains two skills named mcp-builder, scraped from the repositories `@xenitV1/Antigravity-Workflows` and `@jscraik/Agent-Skills`, and the annotation lists only the former. For the query below our router returns the other one, and the judge prefers it in both orders, calling the annotated gold "generic" with "outdated transport guidance".

Query (q-00425):

> I want to create a server that exposes our internal "FieldNotes" geospatial survey dataset (stored in PostGIS) so that Claude and other LLM-based agents can query it through the Model Context Protocol. [. . . ] Can you design the full MCP server architecture for this — including which capabilities should be tools vs. resources, how to structure the URI scheme for individual records, input validation best practices for the geo queries, proper error handling patterns, and a reference implementation in TypeScript

Annotated gold:

- name: mcp-builder
- description: MCP (Model Context Protocol) server building principles. Tool design, resource patterns, best practices.

Committed skill (counted as a raw miss):

- name: mcp-builder
- description: Create MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-designed tools, resources, and prompts. [. . . ]

## SRA-Bench: an adequate skill among the distractor documents
**Covers:** H.1 SRA-Bench example, query bigcodebench_00859

SRA-Bench pads its 636 curated skills with 25,626 documents crawled from the web, meant as distractors, and only the curated set is annotated. The distractors are real skill documents, and some of them serve the tasks. The task below asks for an SVM classification with scikit-learn. Its golds are a scikit-learn reference and a guide to Python's warnings module from the curated set. Our router returns a scikit-learn skill from the distractor pool, and the judge sides with it in all four comparisons.

Query (bigcodebench_00859):

> Perform an SVM classification of the iris dataset and warn if the accuracy is less than 0.9. The warning action is set to 'always'. The test size for the train-test split is 0.33. [. . . the function signature and output contract follow]

Annotated golds:

- name: scikit-learn — Practical Reference for Preprocessing, Regression, Clustering, and Vectorization
- description: Guide for correct sklearn API usage: scalers, PCA, regression, clustering, text vectorization, and common pitfalls.
- name: warnings — simplefilter, warn, glob extensions, shutil.move
- description: Guide for Python warnings module: simplefilter placement, conditional flags, file transfer error patterns, and distinction from logging.warning.

Committed skill (web_22564, counted as a raw miss):

- name: scikit-learn
- description: The industry standard library for machine learning in Python. Provides simple and efficient tools for predictive data analysis, covering classification, regression, clustering, dimensionality reduction, model selection, and preprocessing.

## Eval-Core: a verbatim copy of the gold in the pool
**Covers:** H.1 Eval-Core example, query find-topk-similiar-chemicals (sic)

The extreme form is a verbatim copy. In Eval-Core's 78K pool the gold skill for the task below, rdkit, appears a second time under a different identifier. The two documents share their description word for word and their bodies differ only marginally (4-gram Jaccard .92). Our router returns the copy, raw Hit@1 counts a miss, and the judge's verdict on the pair opens with "Both documents provide essentially identical RDKit guidance".

Query (find-topk-similiar-chemicals, sic):

> Find the top k similar chemicals in molecules.pdf to any chemicals you are given. For converting chemical names into molecular representations, you need to use an external chemistry resources like PubChem or RDKit. For computing similarity, use Morgan fingerprints with Tanimoto similarity (radius = 2, include chirality). [. . . ]

Annotated gold (gt/rdkit):

- name: rdkit
- description: Cheminformatics toolkit for fine-grained molecular control. SMILES/SDF parsing, descriptors (MW, LogP, TPSA), fingerprints, substructure search, 2D/3D generation, similarity, reactions. [. . . ]

Committed skill (development/rdkit-sanand0-scientific-research, counted as a raw miss):

- name: rdkit
- description: identical, word for word.

## H.2 Adjudication: raw scores and human agreement (as present in chunk)
**Covers:** Appendix H.2 fragment + Tables 5–7, pp. 25–26 (Tables 6–8 referenced; Tables 6–7 reproduced)

Tables 6–8 pair every adjudicated score plotted in Figures 3, 4 and 5 with the same system's raw Hit@1, which credits only the annotated golds. Adjudication lifts every system, and on every benchmark it lifts a baseline more than Gavel. Progressive disclosure gains 21.1 points on SkillRet and 36.0 on Eval-Core easy against Gavel's 10.0 and 25.3, and on SRA-Bench the 8B pipeline gains 9.4 against 5.1. The comparisons the paper rests on do not depend on the judge either. In every column of the three tables the raw Hit@1 of the full Gavel pipeline is above every other row's, the four ablated variants included. The judge sees only the task and the two documents, and a top-1 matching an annotated gold is credited without a judge call.

Validation: 200 pairs, judge and human annotation agree on the credit decision on 171 of them (86%). The unit is one judged pair, a task together with the non-gold skill a system committed and one annotated gold, which the judge compared in both orders. Aggregating the two orders sorts each pair into three classes (committed wins more orders / split or tie / gold wins more). Pairs stratified by benchmark and verdict, 200 drawn, 50 per benchmark, balanced across the three classes as far as counts allow. SkillTraj has only 14 pairs where the judge prefers the committed skill, and the shortfall goes to the largest class. Authors label pairs under the judge's own instructions, seeing only task and two skills in randomized order, blind to which is gold and to the judge's verdict, picking the better first load or calling the two equal.

Table 5 — Human agreement with the adjudicating judge on 200 pairs (rows = judge's two-order verdict; columns = authors' blind verdict):

| Judge's verdict | n | committed | equal | gold | agreement |
|---|---|---|---|---|---|
| Committed skill better | 65 | 42 | 18 | 5 | .646 |
| Equal | 68 | 16 | 38 | 14 | .559 |
| Gold better | 67 | 3 | 7 | 57 | .851 |

Where the two disagree they rarely point in opposite directions. On the 132 pairs where the judge picked a side, the human label lands on the opposite side 8 times. Of the 68 pairs the judge tied, the annotators tie 38 and give 14 to the gold. Since the crediting rule counts a tie as credit, those 14 are credited against the human label. In all, the annotators would withhold credit on 19 pairs the judge credited and grant it on 10 the judge withheld, a lean toward generosity of 9 pairs in 200. Human labels are treated as a check on the judge and no more: a skill document runs to thousands of tokens of instructions, scripts, and reference material, and whether it serves a task can turn on a detail deep in the body that an annotator reads less closely than the model does. A disagreement therefore does not by itself say which side erred.

Table 6 — Raw Hit@1 beside the adjudicated scores of Figure 3 (indented rows are the retrieval stage committing its top-1 alone, the light bar segments):

| System | SkillRet test raw | SkillRet test adj. | SRA-Bench raw | SRA-Bench adj. | Eval-Core easy raw | Eval-Core easy adj. | Eval-Core hard raw | Eval-Core hard adj. |
|---|---|---|---|---|---|---|---|
| BM25 | .3786 | .5007 | .4820 | .5226 | .5600 | .6667 | .5200 | .6400 |
| SKILLRET-Emb-0.6B | .7699 | .8797 | .4204 | .4855 | .6267 | .8000 | .5733 | .7333 |
| Qwen3-Emb-8B + prog. discl. | .6526 | .8635 | .5633 | .6434 | .5467 | .9067 | .5467 | .8933 |
| retrieval stage alone | .6540 | .8273 | .5528 | .6074 | .5600 | .8533 | .5200 | .8000 |
| SkillRouter-Emb-0.6B + RR-0.6B | .8301 | .9077 | .4135 | .4866 | .6667 | .8267 | .6133 | .7867 |
| retrieval stage alone | .7416 | .8427 | .2462 | .3031 | .6000 | .8133 | .5333 | .7600 |
| Qwen3-Emb-8B + Qwen3-RR-8B | .6918 | .8645 | .6458 | .7398 | .6667 | .9200 | .6533 | .9200 |
| retrieval stage alone | .6540 | .8273 | .5528 | .6074 | .5600 | .8533 | .5200 | .8000 |
| Gavel (ours) | .8459 | .9460 | .8223 | .8734 | .6933 | .9467 | .6933 | .9333 |
| retrieval stage alone | .7681 | .8725 | .6272 | .6957 | .6800 | .8933 | .6400 | .8667 |

Table 7 — Raw Hit@1 beside the adjudicated scores of Figure 4 (every row is the full pipeline with one design choice replaced):

| System | SkillRet test raw | SkillRet test adj. | SRA-Bench raw | SRA-Bench adj. | Eval-Core easy raw | Eval-Core easy adj. | Eval-Core hard raw | Eval-Core hard adj. |
|---|---|---|---|---|---|---|---|
| Gavel (reference) | .8459 | .9460 | .8223 | .8734 | .6933 | .9467 | .6933 | .9333 |
| Glance → Jina-ColBERT-v2 | .5968 | .7803 | .6690 | .7096 | .6400 | .8533 | .6400 | .8400 |
| Product of experts → pointwise rerank | .4068 | .7170 | .6109 | .7201 | .5333 | .8267 | .5333 | .8400 |
| Verdict → skill body in generation | .7835 | .9081 | .7108 | .7782 | .6800 | .8400 | .6800 | .8400 |
| Verdict → progressive disclosure | .7354 | .9001 | .5958 | .6945 | .6000 | .8800 | .6000 | .8667 |

## H.3 fragment (as present in chunk)
**Covers:** Appendix H.3 opening lines (truncated in chunk)

Table 9 reports every retrieval front end of Figures 3 and 4 on its own: raw Hit@1 of its top-1, and R@20, the fraction of queries whose top-20 candidate pool contains an annotated gold. A second stage only reorders this pool, so R@20 caps the raw Hit@1 of any pipeline built on the front end. Both columns credit annotated golds only, and outside Eval-Core, where 75 queries leave more room for chance, they order the front ends largely the same way.

**Covers:** Appendix H.1 (pp. 24–25) with H.2 Tables 5–7 and H.3 opening as present in chunk 09-h-1-under-annotated-golds-examples-from-all.md
