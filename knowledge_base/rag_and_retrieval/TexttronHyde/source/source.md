> PDF location: https://github.com/texttron/hyde (no source.pdf fetched; see Source field below)
# texttron/hyde
Source: https://github.com/texttron/hyde
Kind: repo
Fetched: 2026-10-17T08:16:43.993629+00:00
Tool: git-clone
Research-Target: /Users/sergii/.ai/knowledge/research_topics/rag_and_retrieval/research/2026-10-17
Topic: rag_and_retrieval

# texttron/hyde

Commit: a2fd8734307612cb0225d71ffbf26e0d225986b8

## README

# HyDE: Precise Zero-Shot Dense Retrieval without Relevance Labels

This is code repository for the paper: [HyDE: Precise Zero-Shot Dense Retrieval without Relevance Labels](https://arxiv.org/abs/2212.10496).

**HyDE** zero-shot instructs GPT3 to generate a fictional document and re-encodes it with unsupervised retriever Contriever to search in its embedding space.
HyDE significantly outperforms Contriever across tasks and languages and it does not require any human labeled relevance judgement.

![approach](approach.png)



## Steps to run the code

1. Install `pyserini` by following the [guide](https://github.com/castorini/pyserini#-installation). We use pyserini to conduct dense retrieval and evaluation.


2. Download the prebuilt Contrever faiss index
```
wget  https://www.dropbox.com/s/dytqaqngaupp884/contriever_msmarco_index.tar.gz
tar -xvf contriever_msmarco_index.tar.gz
```

3. Setup GPT3 API key

```
export OPENAI = <your key>
```

4. Run `hyde-dl19.ipynb`, it will run the experiment on the TREC DL19 dataset. Run `hyde-demo.ipynb`, it will go through HyDE pipeline with an example query.

## setup.py

```
from setuptools import setup, find_packages


setup(
    name='hyde',
    version='0.0.1',
    packages=find_packages('src'),
    package_dir={'': 'src'},
    install_requires=[
        'cohere',
        'openai',
        'pyserini',
        'faiss-cpu',
        'transformers'
    ],
)
```

## Top-level layout

- .gitignore (~2 lines)
- approach.png (~0 lines)
- hyde-demo.ipynb (~346 lines)
- hyde-dl19.ipynb (~1094 lines)
- README.md (~39 lines)
- setup.py (~16 lines)
- src/ (dir, 4 files, ~220 lines)

