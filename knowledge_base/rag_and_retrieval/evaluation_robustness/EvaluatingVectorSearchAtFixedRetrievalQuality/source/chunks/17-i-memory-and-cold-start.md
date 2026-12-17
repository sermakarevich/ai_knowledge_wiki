# **I Memory and cold start**

### **I Memory and cold start**


**Method.** Every timed job records the resident set size after loading and after the timed pass (on Linux from
`/proc`, on macOS from the task’s physical footprint as well). A separate _cold_ job per frozen point starts a new

process after the page cache is dropped ( `drop_caches` on Linux, `purge` on macOS) and measures index load
time and the first query. Memory is resident memory after the timed pass: on Linux `Rss` (anonymous and
file-backed pages, so memory-mapped index files count when touched). Libraries that refine with the float32
originals hold them in the harness ( _n ×_ 768 _×_ 4 bytes), as their library would. We do not report memory on
the M3 Max: the library harness reads the float32 originals through temporary buffers, and macOS keeps
those freed pages in the process footprint, which inflates the library numbers there. The same read path
makes the cold start of the refining libraries include a buffered copy of the originals, which a production server
could avoid by mapping them; we report cold start as measured and treat it as indicative.


**Memory** **at** **1M** **vectors.** Table 29 shows memory and cold start at 1M vectors on the Linux machines
(Quora and GCSN-140k in Tables 30 and 31). Our cascade holds the graph, the codes, the int8 rows and

the float16 vectors, memory-mapped from its index files, plus the Node.js runtime: 3.8 GiB on Intel (3.8 on
AMD, 3.8 on Graviton4), more than 15 of the 16 library points on Intel (exact search not counted). Resident
memory also holds harness data (vector keys, id maps, queries and output buffers), different for each harness.


39

Table 29: **Memory** **and** **cold** **start,** **GCSN-1M,** **CodeRankEmbed.** _f_ = 0 _._ 99, pipeline comparison: held-out
latency, retained share, resident memory after the timed pass, and cold start (index load plus the first query after the
page cache is dropped).


CPU System _µ_ s Retained RSS MB Cold ms


Intel ours 432 0.9957 3930 3518
Intel SVS Vamana LVQ 1628 0.9974 1403 5971
Intel FAISS RaBitQ-HNSW 1659 0.9942 3598 21641
Intel SVS Vamana LeanVec 2143 0.9937 1168 4961
Intel FAISS HNSW float32 2282 0.9965 3479 11842
Intel FAISS binary HNSW 2366 0.9946 3559 21514
Intel hnswlib 2467 0.9957 3328 9961
Intel USearch binary HNSW 2553 0.9959 3652 21373
Intel DiskANN Vamana 3221 0.9974 3425 14362
Intel FAISS binary flat 3377 0.9942 3064 19696
Intel USearch int8 3633 0.9936 1131 4114
Intel FAISS HNSW-SQ8 3764 0.9974 4234 23801
Intel USearch float16 4692 0.9945 1867 7297
Intel FAISS IVF-PQ fast scan 4944 0.9940 3088 19813
Intel FAISS RaBitQ-IVF 18992 0.9938 3082 19835
Intel ScaNN 21827 0.9926 3221 13376
Intel FAISS RaBitQ flat 33153 0.9965 3103 19814
Intel FAISS exact 203884 1.0000 2971 10186


AMD ours 268 0.9957 3929 3120
AMD FAISS HNSW-SQ8 927 0.9974 4234 19136
AMD FAISS HNSW float32 1141 0.9965 3479 10692
AMD hnswlib 1195 0.9990 3573 10217
AMD FAISS RaBitQ-HNSW 1304 0.9942 3598 17170
AMD FAISS binary flat 1941 0.9942 3064 15438
AMD FAISS binary HNSW 1963 0.9946 3559 17040
AMD USearch int8 2246 0.9936 1131 3936
AMD USearch binary HNSW 2300 0.9959 3652 17104
AMD DiskANN Vamana 2392 0.9974 3425 13847
AMD FAISS IVF-PQ fast scan 2700 0.9940 3088 15587
AMD USearch float16 3269 0.9945 1867 7011
AMD ScaNN 6102 0.9926 3224 11808
AMD FAISS RaBitQ-IVF 6265 0.9938 3082 15607
AMD FAISS RaBitQ flat 10878 1.0001 3102 15572
AMD FAISS exact 74676 1.0000 2971 9180


Graviton4 ours 750 0.9957 3905 3398
Graviton4 FAISS binary HNSW 1978 0.9946 3558 17818
Graviton4 FAISS HNSW float32 2224 0.9965 3478 10750
Graviton4 FAISS RaBitQ-HNSW 2359 0.9942 3597 17867
Graviton4 FAISS binary flat 2900 0.9942 3063 16160
Graviton4 FAISS HNSW-SQ8 3206 0.9974 4233 19835
Graviton4 USearch int8 3383 0.9936 1129 3976
Graviton4 USearch binary HNSW 4348 0.9959 3650 17895
Graviton4 FAISS IVF-PQ fast scan 4789 0.9940 3087 16244
Graviton4 USearch float16 4952 0.9945 1865 7072
Graviton4 hnswlib 6522 0.9957 3334 9706
Graviton4 ScaNN 6919 0.9926 3215 12396
Graviton4 FAISS RaBitQ-IVF 26548 0.9938 3081 16309
Graviton4 FAISS RaBitQ flat 47775 0.9965 3102 16308
Graviton4 FAISS exact 117849 1.0000 2970 9249


The index files account for about 2.6 GiB of our resident memory. The rest (about 1.3 GiB) is not attributed;
it includes the Node.js runtime and heap. The smallest is USearch int8 at 1.1 GiB; the libraries that refine
with float32 originals use 3.0–3.6 GiB, and FAISS HNSW-SQ8 4.1 GiB.


**Cold** **start.** Our cold start (load plus first query after the page cache is dropped) is 3.5 s on Intel against
4.1–23.8 s for the libraries. The two measure different work: our index maps its int8 rows and float16 vectors
lazily, so most of its reads fall on later queries, while the libraries read and normalise their float32 originals
before the first query. We report the numbers but draw no conclusion from them.


40

Table 30: **Memory** **and** **cold** **start,** **Quora,** **bge-base-en-v1.5.** _f_ = 0 _._ 99, pipeline comparison: held-out latency,
retained share, resident memory after the timed pass, and cold start (index load plus the first query after the page
cache is dropped).


CPU System _µ_ s Retained RSS MB Cold ms


Intel SVS Vamana LeanVec 58 0.9938 641 2593
Intel FAISS RaBitQ-HNSW 83 0.9919 1786 10743
Intel SVS Vamana LVQ 86 0.9964 762 3118
Intel FAISS binary HNSW 97 0.9944 1766 10648
Intel ours 98 0.9983 1998 1407
Intel USearch binary HNSW 107 0.9950 1733 10457
Intel FAISS HNSW float32 172 0.9948 1645 5480
Intel USearch int8 176 0.9911 742 2555
Intel hnswlib 182 0.9942 1694 5005
Intel FAISS IVF-PQ fast scan 228 0.9973 1638 10256
Intel USearch float16 237 0.9937 1125 4197
Intel FAISS HNSW-SQ8 252 0.9932 2053 11618
Intel DiskANN Vamana 291 0.9938 1694 6933
Intel FAISS RaBitQ-IVF 578 0.9972 1630 10235
Intel ScaNN 603 0.9965 1820 8513
Intel FAISS binary flat 1264 0.9976 1604 10132
Intel FAISS RaBitQ flat 8912 0.9995 1655 10254
Intel FAISS exact 102083 1.0000 1572 5309


AMD ours 67 0.9983 2004 1286
AMD FAISS RaBitQ-HNSW 83 0.9896 1913 10337
AMD FAISS HNSW-SQ8 88 0.9921 2117 10962
AMD USearch binary HNSW 94 0.9929 1733 9434
AMD FAISS HNSW float32 95 0.9921 1709 5294
AMD FAISS binary HNSW 98 0.9944 1765 9607
AMD hnswlib 104 0.9942 1694 5022
AMD USearch int8 151 0.9911 742 2714
AMD FAISS IVF-PQ fast scan 163 0.9973 1638 9513
AMD ScaNN 215 0.9965 1820 7603
AMD USearch float16 219 0.9937 1125 4535
AMD DiskANN Vamana 235 0.9938 1693 7809
AMD FAISS RaBitQ-IVF 333 0.9969 1637 9409
AMD FAISS binary flat 878 0.9976 1604 9419
AMD FAISS RaBitQ flat 5616 1.0000 1655 9481
AMD FAISS exact 38241 1.0000 1572 4915


Graviton4 FAISS binary HNSW 116 0.9944 1764 8946
Graviton4 ours 154 0.9983 1995 1483
Graviton4 FAISS RaBitQ-HNSW 178 0.9896 1912 9408
Graviton4 USearch binary HNSW 181 0.9929 1731 8752
Graviton4 FAISS HNSW float32 200 0.9949 1643 5031
Graviton4 USearch int8 230 0.9911 740 2478
Graviton4 FAISS HNSW-SQ8 290 0.9932 2052 9838
Graviton4 ScaNN 324 0.9965 1818 7880
Graviton4 FAISS IVF-PQ fast scan 334 0.9973 1637 8583
Graviton4 USearch float16 366 0.9937 1123 4107
Graviton4 hnswlib 561 0.9942 1698 4899
Graviton4 FAISS RaBitQ-IVF 1221 0.9969 1636 8594
Graviton4 FAISS binary flat 1424 0.9976 1602 8491
Graviton4 FAISS RaBitQ flat 24875 0.9995 1654 8616
Graviton4 FAISS exact 62311 1.0000 1571 4849


EPYC Milan VM ours 91 0.9983 1724 821
EPYC Milan VM FAISS HNSW-SQ8 129 0.9921 2117 5255
EPYC Milan VM FAISS HNSW float32 132 0.9921 1709 1057
EPYC Milan VM FAISS binary HNSW 132 0.9944 1765 5043
EPYC Milan VM FAISS RaBitQ-HNSW 135 0.9896 1914 5163
EPYC Milan VM USearch binary HNSW 164 0.9929 1733 5114
EPYC Milan VM hnswlib 184 0.9942 1694 1266
EPYC Milan VM FAISS IVF-PQ fast scan 198 0.9973 1639 4990
EPYC Milan VM USearch int8 234 0.9911 741 700
EPYC Milan VM ScaNN 268 0.9965 1821 2889
EPYC Milan VM DiskANN Vamana 276 0.9938 1694 1766
EPYC Milan VM USearch float16 314 0.9937 1124 1142
EPYC Milan VM FAISS RaBitQ-IVF 470 0.9969 1637 4965
EPYC Milan VM FAISS binary flat 1157 0.9976 1604 4931
EPYC Milan VM FAISS RaBitQ flat 9364 1.0000 1656 5019
EPYC Milan VM FAISS exact 41579 1.0000 1572 899


41

Table 31: **Memory** **and** **cold** **start,** **GCSN-140k,** **CodeRankEmbed.** _f_ = 0 _._ 99, pipeline comparison: held-out
latency, retained share, resident memory after the timed pass, and cold start (index load plus the first query after the
page cache is dropped).


CPU System _µ_ s Retained RSS MB Cold ms


Intel FAISS binary flat 433 0.9944 471 2784
Intel ours 473 0.9946 554 335
Intel FAISS RaBitQ-HNSW 602 0.9931 541 3045
Intel FAISS IVF-PQ fast scan 839 0.9998 472 2827
Intel FAISS binary HNSW 872 0.9918 506 2987
Intel USearch binary HNSW 940 0.9893 557 3133
Intel FAISS HNSW-SQ8 1176 0.9943 610 3179
Intel USearch int8 1227 0.9917 181 620
Intel FAISS HNSW float32 1304 0.9937 477 1421
Intel hnswlib 1482 0.9980 491 1281
Intel SVS Vamana LeanVec 2303 0.9927 200 797
Intel USearch float16 2407 0.9935 267 1047
Intel FAISS RaBitQ flat 2457 0.9988 471 2813
Intel FAISS RaBitQ-IVF 2854 1.0000 472 2828
Intel SVS Vamana LVQ 3469 0.9941 232 936
Intel DiskANN Vamana 3562 0.9955 500 2044
Intel ScaNN 6234 1.0000 508 1862
Intel FAISS exact 26035 1.0000 440 1282


AMD ours 280 0.9946 556 287
AMD FAISS binary flat 295 0.9944 471 2241
AMD FAISS IVF-PQ fast scan 401 0.9998 473 2304
AMD FAISS RaBitQ-HNSW 446 0.9931 541 2517
AMD FAISS binary HNSW 703 0.9918 506 2368
AMD USearch binary HNSW 709 0.9893 557 2604
AMD FAISS HNSW-SQ8 715 0.9943 610 2651
AMD FAISS HNSW float32 867 0.9937 477 1226
AMD hnswlib 962 0.9980 491 1144
AMD USearch int8 1269 0.9917 181 550
AMD FAISS RaBitQ flat 1534 0.9988 471 2308
AMD FAISS RaBitQ-IVF 1748 1.0000 472 2279
AMD ScaNN 1850 1.0000 508 1600
AMD USearch float16 2398 0.9935 267 977
AMD DiskANN Vamana 3060 0.9955 500 1911
AMD FAISS exact 10845 1.0000 440 1175


Graviton4 FAISS binary flat 396 0.9944 470 2283
Graviton4 ours 454 0.9952 549 347
Graviton4 FAISS binary HNSW 1396 0.9918 505 2412
Graviton4 FAISS RaBitQ-HNSW 1555 0.9931 539 2535
Graviton4 FAISS IVF-PQ fast scan 1571 0.9998 471 2316
Graviton4 FAISS HNSW float32 1839 0.9937 475 1418
Graviton4 USearch int8 1929 0.9917 180 561
Graviton4 ScaNN 2190 1.0000 506 1824
Graviton4 USearch binary HNSW 2310 0.9893 555 2595
Graviton4 FAISS HNSW-SQ8 2546 0.9943 608 2709
Graviton4 USearch float16 4446 0.9935 265 976
Graviton4 hnswlib 5145 0.9980 491 1372
Graviton4 FAISS RaBitQ flat 6700 0.9988 470 2305
Graviton4 FAISS RaBitQ-IVF 8534 1.0000 470 2318
Graviton4 FAISS exact 17456 1.0000 438 1310


EPYC Milan VM ours 360 0.9946 505 178
EPYC Milan VM FAISS binary flat 368 0.9944 471 1322
EPYC Milan VM FAISS IVF-PQ fast scan 664 0.9998 472 1312
EPYC Milan VM FAISS RaBitQ-HNSW 666 0.9931 541 1360
EPYC Milan VM FAISS binary HNSW 1044 0.9918 506 1336
EPYC Milan VM FAISS HNSW-SQ8 1052 0.9943 610 1399
EPYC Milan VM FAISS HNSW float32 1151 0.9937 477 310
EPYC Milan VM USearch binary HNSW 1249 0.9893 557 1415
EPYC Milan VM hnswlib 1651 0.9980 491 382
EPYC Milan VM USearch int8 1930 0.9917 181 172
EPYC Milan VM ScaNN 2298 1.0000 509 582
EPYC Milan VM FAISS RaBitQ flat 2522 0.9988 471 1327
EPYC Milan VM FAISS RaBitQ-IVF 2861 1.0000 472 1340
EPYC Milan VM USearch float16 3376 0.9935 267 291
EPYC Milan VM DiskANN Vamana 3542 0.9955 500 520
EPYC Milan VM FAISS exact 11349 1.0000 440 290


42
