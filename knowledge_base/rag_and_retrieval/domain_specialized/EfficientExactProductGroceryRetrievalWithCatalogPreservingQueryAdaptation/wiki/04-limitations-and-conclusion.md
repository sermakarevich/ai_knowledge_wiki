> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Limitations and Conclusion
**In one sentence:** Catalog-preserving query adaptation reaches 85.64% image-only R@1 and avoids collection-wide re-embedding after query-model updates, but the catalog comparison rests on one training seed and a recovered gallery, the full external-baseline suite covers only Retailer A, and produce, shelf, longitudinal-upgrade, foreground-removal-cost, network-served VLM, and larger distributed-catalog behaviour remain untested or not isolated.
## Key points
- The catalog comparison uses one training seed and the matched control is evaluated on a recovered gallery; no full joint fine-tuning or backward-compatible training baseline is available in the chunk.
- External retrieval baselines retain their own preprocessing and do not receive the same in-domain fine-tuning, so their performance differences are not isolated training effects, and the full external baseline suite covers only Retailer A.
- Unpackaged produce remains difficult under appearance-only matching (Supplementary Sec. S5), and the shelf setting adds detector errors and query shift without shelf-specific adaptation.
- Longitudinal query-model upgrades remain untested; the reported 29.94 ms path does not include an independently measured foreground-removal cost, VLM measurements use network-served inference, and exact FAISS search at the evaluated scale does not establish behaviour for substantially larger distributed catalogs.
- Future work proposes shelf context, store assortment, metadata, or other multimodal cues for appearance-ambiguous PIDs without moving catalog vectors, plus approximate or distributed search and lightweight local rerankers for larger galleries.
- The conclusion states that adapting the shopper-query pathway while retaining pretrained catalog embeddings, with catalog-space hard negatives aiding fine-grained discrimination, gives image-only R@1 of 85.64%.
- The dimension-matched catalog-control result reveals no statistically significant primary R@1 improvement in the evaluated run, while catalog reuse avoids collection-wide re-embedding after query-model updates.

---
## Limitations

> "**Limitations.** The catalog comparison uses one training seed and the matched control is evaluated on a recovered gallery; no full joint fine-tuning or backward-compatible training baseline is available. The external retrieval baselines retain their own preprocessing and do not receive the same in-domain fine-tuning, so their performance differences are not isolated training effects. The full external baseline suite covers only Retailer A. Unpackaged produce remains difficult under appearance-only matching (Supplementary Sec. S5). The shelf setting adds detector errors and query shift without shelf-specific adaptation. Longitudinal query-model upgrades remain untested. Finally, the reported 29.94 ms path does not include an independently measured foreground-removal cost, VLM measurements use network-served inference, and exact FAISS search at the evaluated scale does not establish behavior for substantially larger distributed catalogs."

| Area | Limitation stated in the chunk |
| --- | --- |
| Training seed and gallery | The catalog comparison uses one training seed; the matched control is evaluated on a recovered gallery. |
| Baselines available | No full joint fine-tuning or backward-compatible training baseline is available. |
| External baselines | They retain their own preprocessing and do not receive the same in-domain fine-tuning, so performance differences are not isolated training effects. |
| Retailer coverage | The full external baseline suite covers only Retailer A. |
| Unpackaged produce | Unpackaged produce remains difficult under appearance-only matching (Supplementary Sec. S5). |
| Shelf setting | The shelf setting adds detector errors and query shift without shelf-specific adaptation. |
| Longitudinal upgrades | Longitudinal query-model upgrades remain untested. |
| Latency path | The reported 29.94 ms path does not include an independently measured foreground-removal cost. |
| VLM measurements | VLM measurements use network-served inference. |
| Search scale | Exact FAISS search at the evaluated scale does not establish behavior for substantially larger distributed catalogs. |

## Future work

> "**Future work.** Appearance-ambiguous PIDs may benefit from shelf context, store assortment, metadata, or other multimodal cues without moving catalog vectors. Larger galleries motivate approximate or distributed search and lightweight local rerankers. Catalog preservation outside grocery retrieval remains to be examined."

- Appearance-ambiguous PIDs may benefit from shelf context, store assortment, metadata, or other multimodal cues without moving catalog vectors.
- Larger galleries motivate approximate or distributed search and lightweight local rerankers.
- Catalog preservation outside grocery retrieval remains to be examined.

## 6. Conclusion

> "We studied exact-product retrieval by adapting the shopper query pathway while retaining pretrained catalog embeddings. Catalog-space hard negatives aid fine-grained discrimination, and image-only R@1 reaches 85.64%. The dimension-matched catalog-control result reveals no statistically significant primary R@1 improvement in the evaluated run. Catalog reuse thereby avoids collection-wide reembedding after query-model updates."

| Claim in the conclusion | Exact statement |
| --- | --- |
| Method studied | Exact-product retrieval by adapting the shopper-query pathway while retaining pretrained catalog embeddings. |
| Fine-grained discrimination | Catalog-space hard negatives aid fine-grained discrimination. |
| Image-only result | Image-only R@1 reaches 85.64%. |
| Catalog control | The dimension-matched catalog-control result reveals no statistically significant primary R@1 improvement in the evaluated run. |
| Catalog reuse benefit | Catalog reuse avoids collection-wide re-embedding after query-model updates. |

## References (start)

The chunk continues after the conclusion with the start of the References list, entries [1]-[40] and the beginning of [41] at the end of the chunk.

**Covers:** Discussion, limitations, future work, and conclusion (Section 6), followed by the start of the references.
