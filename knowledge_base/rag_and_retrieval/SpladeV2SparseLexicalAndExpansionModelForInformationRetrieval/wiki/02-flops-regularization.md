[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# FLOPS
**In one sentence:** FLOPS regularization controls sparsity/efficiency trade-offs — reaching 0.368 MRR@10 at ≈4 FLOPS and 0.35 MRR at ≈0.3 FLOPS — while DistilSPLADE-max outperforms other methods on most BEIR datasets.
## Key points
- Figure 2 reports performance versus average document length, defined as number of non-zero dimensions in document representations, for SPLADE-doc models trained with different regularization strength λ_d on MS MARCO.
- The chunk reports high-regime values of 0.368 MRR@10 for ≈4 FLOPS.
- The same passage reports a low-efficiency regime of 0.35 MRR for ≈0.3 FLOPS, described as still very efficient.
- DistilSPLADE-max is stated to outperform all other methods in most datasets of the BEIR benchmark, with reference to Table 2.
- Table 2 reports NDCG@10 on a BEIR subset containing all readily available datasets, comparing baselines including BM25, ColBERT, TAS-B, SPLADE sum, SPLADE max, and distilled variants.
- The conclusion states that reconsidering SPLADE pooling plus distillation was used, that max pooling provides substantial improvement, that the document encoder suits faster retrieval, and that distilled SPLADE is close to state-of-the-art on MS MARCO and TREC DL 2019 while outperforming recent dense models on zero-shot evaluation.
---
## Efficiency–effectiveness trade-off via FLOPS
**Covers:** FLOPS regularization for controlling sparsity and retrieval efficiency

> Note on source quality: this chunk extraction is fragmented and garbled — Figure 2 data points and Table 2 cell alignment are incomplete in the supplied text, so only the legible captions, axes, numbers, and sentences are reproduced below without reconstruction.

The chunk preserves this sentence about operating points:

> "values of FLOPS (0 _._ 368 MRR@10 for ≈ 4 FLOPS), but are still very efficient in low regime (0 _._ 35 MRR for ≈ 0.3 FLOPS). Furthermore, DistilSPLADE-max is able to outperform all other methods in most datasets of the BEIR benchmark (cf Table 2)."

That is: ≈4 FLOPS → 0.368 MRR@10; ≈0.3 FLOPS → 0.35 MRR.

## Figure 2 — Performance vs average document length
**Covers:** Figure 2 caption and axes as extracted

Verbatim caption as extracted:

> "**Figure** **2:** **Performance** **vs** **average** **document** **length** **(number** **of** **non-zero** **dimensions** **in** **document** **representations)** **for** **SPLADE-doc** **models** **trained** **with** **different** **regularization strength** _𝜆𝑑_ **on MS MARCO.**"

Legible axis labels/ticks in the extraction:

- y-axis ticks: 29.0, 29.5, 30.0, 30.5, 31.0, 31.5, 32.0
- x-axis: 50, 100, 150, 200
- x-axis label: "avg. document length (# of non-zero entries)"

No figure image file is referenced by an explicit `../images/*.png` path in this chunk, and `wiki/images/` contains no file, so no figure is embedded.

## Table 2 — NDCG@10 on BEIR
**Covers:** Table 2 caption and legible NDCG@10 values as extracted

Verbatim caption as extracted:

> "**Table** **2:** **NDCG@10** **results** **on** **BEIR** **(subset** **containing** **all** **the readily available datasets).**"

The table body in the chunk is garbled and column alignment cannot be reliably reconstructed; the legible dataset rows and aggregate rows are reproduced here exactly as sequences appearing in the extraction, without reassigning them to columns:

- MS MARCO: 0.425, 0.228, 0.408, 0.387, 0.402, 0.433
- ArguAna: 0.233, 0.315, 0.427, 0.447, 0.439, 0.479
- Climate-FEVER: 0.184, 0.213, 0.228, 0.162, 0.199, 0.235
- DBPedia: 0.392, 0.273, 0.384, 0.343, 0.366, 0.435
- FEVER: 0.771, 0.753, 0.700, 0.728, 0.730, 0.786
- FiQA-2018: 0.317, 0.236, 0.300, 0.258, 0.287, 0.336
- HotpotQA: 0.593, 0.603, 0.584, 0.635, 0.636, 0.684
- NFCorpus: 0.305, 0.325, 0.319, 0.311, 0.313, 0.334
- NQ: 0.524, 0.329, 0.463, 0.438, 0.469, 0.521
- Quora: 0.854, 0.789, 0.835, 0.829, 0.835, 0.838
- SCIDOCS: 0.145, 0.158, 0.149, 0.141, 0.145, 0.158
- SciFact: 0.671, 0.665, 0.643, 0.626, 0.628, 0.693
- TREC-COVID: 0.677, 0.656, 0.481, 0.655, 0.673, 0.710
- Touché-2020 (v1): 0.275, 0.614, 0.173, 0.289, 0.316, 0.364
- Avg. all: 0.455, 0.440, 0.435, 0.446, 0.460, 0.500
- Avg. zero-shot: 0.457, 0.456, 0.437, 0.451, 0.464, 0.506
- Best on dataset: 2, 2, 0, 0, 0, 11

Column headers in the extraction mention baselines SPLADE, ColBERT, BM25, TAS-B, sum [8], max, and distil, but their order is not recoverable from the garbled text and is therefore not assigned here.

## Conclusion as stated in chunk
**Covers:** Section 5 CONCLUSION

Verbatim:

> "In this paper, we have built on the SPLADE model by reconsidering its pooling mechanism, and by using standard training techniques such as distillation for neural IR models. Our experiments have shown that the max pooling technique indeed provides a substantial improvement. Secondly, the document encoder is an interesting model for faster retrieval conditions. Finally, the distilled SPLADE model leads to close to state-of-the-art models on MS MARCO and TREC DL 2019, while clearly outperforming recent dense models on zero-shot evaluation."
