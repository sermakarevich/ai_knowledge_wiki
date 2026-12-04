[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Dataset License Manifest
**In one sentence:** The chunk is a per-dataset manifest listing signal direction (Sig.), record count (Records), pair count (Pairs), and license code (Lic.) for the curated corpus plus web/enriched pools, followed by a fragment of train–test overlap analysis (§K–K.1 with Fig. S5 and Tab. S24 captions).
## Key points
- Each row gives Dataset, Sig. (e.g. `i→t`, `t→i`, `it→i`, `it→t`, `it→it`, `t→it`, `t→t`, `i→i`), Records, Pairs, and Lic. (codes appearing: NC, NS, P, TP, GR).
- The largest record counts are the `enrich/` pools: `qa attribute` 236.72M, `qa spatial` 170.82M, `qa object` 133.54M, `qa ocr` 113.20M, `qa count` 86.54M, `qa state` 58.17M, `qa misc` 31.68M records, all with Pairs shown as `–`.
- The `gen/` pools list Records with Pairs `–`: `vqa` 13.49M, `cls attr` 9.38M, `ocr count spatial` 7.26M records.
- The `edit/` group spans many small-pair entries, e.g. `scaleedit` 4.46M records / 80.3K pairs, `ultraedit v2` 4.00M / 76.0K, `unicedit` 1.68M / 49.3K, `seededit` 1.49M / 46.4K, plus small sets like `humanedit` 6.1K / 3.0K and `magicbrush` 9.2K / 3.7K.
- The trailing §K–K.1 fragment states the strict scan flags 47,190 records sharing an image or text with a test item (Tab. S24), of which 5,624 exact test items are excluded and 41,566 same-source records with distinct annotations are retained.
- The same fragment states ScienceQA has 305 test items verbatim in the public training split (excluded, leaving 695 clean items), with WeMM-Embedding-2B at 98.0% vs 52.8% on duplicated items and 72.4% vs 72.1% on the clean subset.
- Why this is paper content, not site boilerplate: this manifest documents upstream terms for the 109 curated sets behind the paper's fully-open post-training claim (weights CC BY-NC 4.0, code Apache-2.0); per the expert analysis 21 sets carry non-commercial or redistribution restrictions and 26 state no license, so open here means auditable for research, not frictionless commercial reuse.
---
## Dataset manifest: signal, records, pairs, license
**Covers:** Manifest table rows as listed in the chunk (left and right column groups combined)

| Dataset | Sig. | Records | Pairs | Lic. |
|---|---|---|---|---|
| cls/imagenet21k | i→t | 12.75M | 1.91M | NC |
| cls/places365 | i→t | 1.80M | 693.8K | NC |
| doc/colpali train | t→i | 7.6K | 45.7K | NS |
| doc/docbank pages | t→i | 248.7K | 583.5K | P |
| doc/docbank spans | t→i | 612.9K | 1.02M | P |
| doc/docvqa q2page | t→i | 110.6K | 663.5K | NS |
| edit/anyedit | it→i | 2.12M | 55.3K | P |
| edit/aurora | it→i | 161.3K | 15.7K | P |
| edit/crispedit | it→i | 2.18M | 56.1K | P |
| edit/dressed | it→i | 264.4K | 19.6K | NC |
| edit/gptimageedit hqedit | it→i | 90.1K | 11.4K | P |
| edit/gptimageedit omniedit | it→i | 967.4K | 37.4K | P |
| edit/gptimageedit ultraedit | it→i | 100.4K | 12.0K | P |
| edit/hqedit | it→i | 197.3K | 16.9K | NC |
| edit/humanedit | it→i | 6.1K | 3.0K | P |
| edit/imgedit | it→i | 640.2K | 30.4K | P |
| edit/ip2p | it→i | 314.4K | 21.3K | NS |
| edit/magicbrush | it→i | 9.2K | 3.7K | P |
| edit/nein | it→i | 686.1K | 31.5K | P |
| edit/nhredit | it→i | 266.2K | 19.6K | P |
| edit/nhredit2 | it→i | 321.0K | 21.5K | P |
| edit/omniedit | it→i | 1.20M | 41.6K | P |
| edit/pica | it→i | 312.4K | 21.3K | P |
| edit/picobanana | it→i | 490.8K | 26.6K | NC |
| edit/pipe | it→i | 886.9K | 35.8K | P |
| edit/refedit | it→i | 18.4K | 5.2K | NS |
| edit/scaleedit | it→i | 4.46M | 80.3K | NC |
| edit/seededit | it→i | 1.49M | 46.4K | NC |
| edit/ultraedit v2 | it→i | 4.00M | 76.0K | P |
| edit/unicedit | it→i | 1.68M | 49.3K | P |
| edit/weave | it→i | 199.7K | 17.0K | P |
| enrich/cap dense | i→t | 202.60M | – | GR |
| enrich/cap web | t→i | 202.46M | – | TP |
| enrich/qa attribute | it→t | 236.72M | – | TP |
| enrich/qa count | it→t | 86.54M | – | TP |
| enrich/qa misc | it→t | 31.68M | – | TP |
| enrich/qa object | it→t | 133.54M | – | TP |
| enrich/qa ocr | it→t | 113.20M | – | TP |
| enrich/qa spatial | it→t | 170.82M | – | TP |
| enrich/qa state | it→t | 58.17M | – | TP |
| enrich/ret | t→i | 200.34M | – | TP |
| ext/cauldron dvqa | it→t | 255.0K | 315.8K | NC |
| ext/cauldron st vqa | it→t | 23.1K | 138.5K | NS |
| ext/cauldron vqav2 | it→t | 253.5K | 947.4K | TP |
| ext/country211 valid‡ | i→t | 10.6K | 63.3K | TP |
| ext/docmatix | it→t | 47.2K | 283.4K | P |
| ext/geode country‡ | i→t | 61.9K | 346.9K | P |
| ext/geode obj‡ | i→t | 61.9K | 346.9K | P |
| ext/llavanext vqa | it→t | 450.9K | 631.6K | NC |
| ext/lov ai2d | it→t | 7.4K | 44.6K | P |
| ext/lov tqa | it→t | 29.8K | 179.0K | NC |
| ext/mapqa‡ | it→t | 78.1K | 468.3K | P |
| ext/osv5m country‡ | i→t | 48.5K | 290.9K | P |
| ext/uco3d full‡ | i→t | 141.9K | 346.9K | P |
| ext/visualnews i2t‡ | i→t | 1.24M | 1.03M | NS |
| ext/visualnews t2i‡ | t→i | 1.24M | 1.03M | NS |
| gen/cls attr | it→t | 9.38M | – | TP |
| gen/ocr count spatial | it→t | 7.26M | – | TP |
| gen/vqa | it→t | 13.49M | – | TP |
| grd/oi crop | it→i | 1.00M | 759.6K | P |
| grd/refexp crop | it→i | 261.0K | 759.6K | TP |
| grd/refexp matching | it→it | 72.4K | 379.8K | TP |
| kb/infoseek | it→it | 124.5K | 167.2K | P |
| kb/infoseek text | it→t | 141.3K | 167.2K | P |
| kb/oven text | it→t | 150.7K | 167.2K | P |
| mmeb/A-OKVQA | it→t | 17.1K | 102.3K | TP |
| mmeb/CIRR | it→i | 25.9K | 155.4K | NC |
| mmeb/ChartQA | it→t | 28.1K | 168.8K | TP |
| mmeb/Country211 | i→t | 31.6K | 189.9K | TP |
| mmeb/DocVQA | it→t | 39.5K | 236.8K | NS |
| mmeb/EDIS | t→it | 57.3K | 334.3K | NC |
| mmeb/FashionIQ | it→i | 15.8K | 94.7K | TP |
| mmeb/GQA | it→t | 48.0K | 287.9K | NS |
| mmeb/HatefulMemes | i→t | 8.5K | 51.0K | NC |
| mmeb/ImageNet-1K | i→t | 100.0K | 600.0K | NC |
| mmeb/InfographicsVQA | it→t | 23.9K | 143.7K | NC |
| mmeb/MSCOCO grd | it→i | 27.8K | 166.7K | TP |
| mmeb/MSCOCO i2t | i→t | 100.0K | 514.1K | TP |
| mmeb/MSCOCO t2i | t→i | 50.0K | 300.0K | TP |
| mmeb/N24News | it→t | 48.5K | 291.3K | NS |
| mmeb/NIGHTS | i→i | 15.9K | 95.6K | P |
| mmeb/OK-VQA | it→t | 9.0K | 54.0K | NS |
| mmeb/OVEN | it→it | 132.6K | 334.3K | P |
| mmeb/SUN397 | i→t | 19.7K | 118.0K | NC |
| mmeb/ScienceQA | it→t | 4.6K | 27.7K | NC |
| mmeb/TextVQA | it→t | 31.3K | 187.8K | P |
| mmeb/VOC2007 | i→t | 7.8K | 47.1K | TP |
| mmeb/VisDial | t→i | 99.2K | 595.2K | TP |
| mmeb/Visual7W | it→t | 69.8K | 418.5K | NS |
| mmeb/Visual7W-Pointing | it→i | 93.8K | 379.8K | NS |
| mmeb/VisualNews i2t | i→t | 99.9K | 514.1K | NS |
| mmeb/VisualNews t2i | t→i | 49.9K | 299.6K | NS |
| mmeb/VizWiz | it→t | 20.5K | 123.1K | P |
| mmeb/WebQA | t→it | 17.2K | 103.0K | TP |
| mmeb/Wiki-SS-NQ | t→i | 40.4K | 242.2K | P |
| text/allnli | t→t | 55.3K | 305.7K | P |
| text/fever | t→t | 186.6K | 91.7K | P |
| text/gooaq | t→t | 1.21M | 183.4K | NC |
| text/hotpotqa | t→t | 169.0K | 275.1K | P |
| text/msmarco passage | t→t | 300.0K | 458.5K | NC |
| text/msmarco v21 | t→t | 499.9K | 458.5K | NC |
| text/nq | t→t | 99.2K | 275.1K | P |
| text/paq | t→t | 1.20M | 305.7K | P |
| text/quora dup | t→t | 100.0K | 152.8K | NC |
| text/trivia qa | t→t | 77.1K | 214.0K | P |
| visdoc/colpali arxivqa hn† | t→i | 7.9K | 26.0K | NS |
| visdoc/colpali docvqa† | t→i | 39.3K | 85.9K | NS |
| visdoc/colpali infovqa† | t→i | 10.0K | 32.9K | NS |
| visdoc/colpali pdf hn† | t→i | 45.7K | 149.9K | NS |
| visdoc/colpali tatdqa† | t→i | 12.4K | 40.7K | NS |
| visdoc/docmatix ir hn† | t→i | 1.00M | 656.2K | P |
| visdoc/vdr de hn† | t→i | 58.2K | 63.7K | P |
| visdoc/vdr en hn† | t→i | 53.5K | 58.5K | P |
| visdoc/vdr es hn† | t→i | 58.7K | 64.2K | P |
| visdoc/vdr fr hn† | t→i | 55.3K | 60.4K | P |
| visdoc/vdr it hn† | t→i | 54.9K | 60.1K | P |
| visdoc/visrag arxivqa† | t→i | 22.5K | 73.7K | NS |
| visdoc/visrag chartqa† | t→i | 4.2K | 13.8K | NS |
| visdoc/visrag infovqa† | t→i | 17.7K | 57.9K | NS |
| visdoc/visrag mpdocvqa† | t→i | 10.6K | 34.6K | NS |
| visdoc/visrag plotqa† | t→i | 55.4K | 181.9K | NS |
| visdoc/visrag slidevqa† | t→i | 8.2K | 26.8K | NS |

Note: `‡` and `†` marks appear on the dataset names exactly as in the chunk (e.g. `ext/country211 valid‡`, `visdoc/colpali arxivqa hn†`); the chunk does not define them. The `enrich/` and `gen/` rows show Pairs as `–`.
## Trailing fragment in this chunk: train–test overlap analysis (§K–K.1)
**Covers:** §K–K.1 text plus Figure S5 and Table S24 captions as present at the end of this chunk file

Verbatim claims from the chunk:

- "We scan all training records against the 36 MMEB-V2 image test splits using source identifiers, exact hashes, perceptual near-duplicate matching, and normalized text."
- "On synthetic transformations, perceptual matcher recall exceeds 0.995 on re-encoded or 0.5–2× resized copies, 0.98 on 2% crops, and 0.65 on 5% crops, with 100% precision on 167 matches manually audited across 33,089 sampled images."
- "Across the curated corpus, the strict scan flags 47,190 records sharing an image or text with a test item (Tab. S24): we exclude all 5,624 exact test items (identical or reversed query–target pairs, standalone test images, or long captions) and retain the 41,566 same-source records carrying distinct annotations, whereas web pools, ImageNet-21k, Places365, and editing sets enforce strict exclusion."
- "In ScienceQA [69], 305 test items appear verbatim in the public training split and are excluded from our runs (Fig. S5), leaving 695 clean test items."
- "WeMM-Embedding-2B scores 98.0% versus our 52.8% on the duplicated items, compared with 72.4% versus 72.1% on the clean subset—accounting for 13.8 of the 14.0-point task gap (specifically, 143 duplicated items ask for a US state capital, where WeMM-Embedding-2B leads 100.0% to 42.0%, contributing 8.3 points; adding public MapQA data in Tab. S21 adds +1.0 point)."
- "Note that public-split overlap does not establish what external models trained on, nor does subset rescoring equate to retraining."
- "Restricting ScienceQA evaluation to the 695 clean items (Tab. S1, SQA-dedup) narrows the 36-task mean gap to WeMM-Embedding from 0.63 to 0.25 points at 2B and from 0.75 to 0.56 at 9B; other tasks with excluded exact copies show much smaller gaps at 2B (EDIS +1.1, MSCOCO i2t +0.5, Wiki-SS-NQ −2.4, VisualNews i2t −3.5, SUN397 +0.9). All primary tables report full-split scores."
- "Figure S5. ScienceQA [69] overlap examples flagged by perceptual matching: (a) test item 650 duplicated verbatim in training ("What is the capital of South Carolina?"); (b) test item 104 sharing an image with a distinct training question. Of 2,598 flagged rows, 1,596 are exact duplicates like (a) (Tab. S24)."
- "Table S24. Training records matching MMEB-V2 image test items. Flagged: shares an image or text with a test item. Exact: reproduces a complete test item and is excluded from training. a ChartQA 18, N24News 14, CIRR 6, VizWiz 5, DocVQA 3, Visual7W 3, MSCOCO 2, WebQA 1, Country211 1. b Largest: RefCOCO 7,708, RefCOCO-Matching 4,834, GQA 3,150, OVEN 2,151, OK-VQA 1,758."
