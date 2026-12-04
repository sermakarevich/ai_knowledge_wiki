> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Overview

**In one sentence:** HyDE is a zero-shot dense-retrieval approach that instructs GPT-3 to generate a fictional document and re-encodes it with the unsupervised Contriever retriever to search in embedding space (01-overview.md:11).

## Key points

- The repo implements the paper [HyDE: Precise Zero-Shot Dense Retrieval without Relevance Labels](https://arxiv.org/abs/2212.10496) (01-overview.md:9).
- HyDE zero-shot instructs GPT-3 to generate a fictional document and re-encodes it with unsupervised retriever Contriever to search in its embedding space (01-overview.md:11).
- HyDE significantly outperforms Contriever across tasks and languages (01-overview.md:12).
- HyDE does not require any human-labeled relevance judgement (01-overview.md:12).
- Dense retrieval and evaluation are conducted with `pyserini` (01-overview.md:20).
- The pipeline needs a prebuilt Contriever FAISS index and a GPT-3 API key, then runs via `hyde-dl19.ipynb` (TREC DL19 experiment) and `hyde-demo.ipynb` (example-query pipeline walkthrough) (01-overview.md:23-35).
- The repo's macro components are `src/` and `top-level-files/` (01-overview.md:39-40).

---

## README — HyDE approach

The repository README identifies the codebase as the code for the HyDE paper (01-overview.md:7-9):

> This is code repository for the paper: [HyDE: Precise Zero-Shot Dense Retrieval without Relevance Labels](https://arxiv.org/abs/2212.10496). (01-overview.md:9)

The core mechanism stated verbatim (01-overview.md:11):

> **HyDE** zero-shot instructs GPT3 to generate a fictional document and re-encodes it with unsupervised retriever Contriever to search in its embedding space.

Claimed result (01-overview.md:12):

> HyDE significantly outperforms Contriever across tasks and languages and it does not require any human labeled relevance judgement.

The README includes an approach diagram referenced as `approach.png` (01-overview.md:14). No further approach details are present in this chunk.

## Steps to run the code

Setup and execution steps stated verbatim in the chunk (01-overview.md:18-35):

1. Install `pyserini` by following the linked guide; pyserini is used to conduct dense retrieval and evaluation (01-overview.md:20).
2. Download the prebuilt Contriever FAISS index (01-overview.md:23-27):

```
wget  https://www.dropbox.com/s/dytqaqngaupp884/contriever_msmarco_index.tar.gz
tar -xvf contriever_msmarco_index.tar.gz
```

3. Setup GPT3 API key (01-overview.md:29-33):

```
export OPENAI = <your key>
```

4. Run `hyde-dl19.ipynb` for the experiment on the TREC DL19 dataset, and run `hyde-demo.ipynb` to go through the HyDE pipeline with an example query (01-overview.md:35).

| Step | Command / artifact | Purpose (per chunk) |
|---|---|---|
| 1 | Install `pyserini` | Conduct dense retrieval and evaluation (01-overview.md:20) |
| 2 | `contriever_msmarco_index.tar.gz` (Dropbox URL + `tar -xvf`) | Prebuilt Contriever FAISS index (01-overview.md:23-27) |
| 3 | `export OPENAI = <your key>` | GPT-3 API key setup, verbatim including spacing (01-overview.md:31-33) |
| 4 | `hyde-dl19.ipynb` | Experiment on TREC DL19 dataset (01-overview.md:35) |
| 4 | `hyde-demo.ipynb` | HyDE pipeline with an example query (01-overview.md:35) |

## Macro components

The chunk maps the repo into two macro components (01-overview.md:37-40):

- `src/` (01-overview.md:39)
- `top-level-files/` (01-overview.md:40)

No file contents for `src/` or `top-level-files/` are present in this chunk; they are covered by chunks `02-src` and `03-top-level-files` per the plan. No truncated files are noted inside this chunk.

**Covers:** repo README overview and run steps grounded in 01-overview.md:7-40 (paper link, HyDE fictional-document + Contriever re-encoding mechanism, pyserini / Contriever index / GPT-3 key / notebook entry points, macro-component map `src/`, `top-level-files/`).
