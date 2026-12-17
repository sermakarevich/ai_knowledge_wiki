# **E Generator comparison per CPU**

### **E Generator comparison per CPU**

**One** **budget,** **one** **model** **per** **set** **kind.** Figure 6 and Tables 22–26 show the generators at _C_ = 400,
_H_ = 100, each at its smaller declared effort, with CodeRankEmbed on the code sets and bge-base-en-v1.5 on
the BEIR sets. Under the same int8 screen and the same float16 rescoring, retained quality depends on the
generator only through its 400 candidates. In this slice, every graph generator and every flat scan keeps at
least 98.4% of exact quality on every set and CPU (lowest values: our walk 99.3%, our scan 99.7%, FAISS
binary HNSW 98.7%, USearch binary HNSW 98.4%). The two partition generators do not at their smaller
effort: FAISS RaBitQ-IVF keeps 57–92% and ScaNN 23–100% of exact quality. Among the generators that
keep at least 99%, one of our two generators is the fastest in all 34 of 34 (CPU, set) cells, and the next such
generator takes 1.5 to 6.4 _×_ as long (geometric mean 3.0).


**The** **scalar-rescoring** **estimate.** Part of this margin is our faster implementation of the shared steps
(Appendix B.8). From the change in time between _H_ = 50 and _H_ = 1000 at _C_ = 1000, where the candidates

are fixed, one rescored vector costs a median 0.49 _µ_ s in ours and 1.03 _µ_ s in the shared C++ path on Intel
(2.1 _×_ ), 4.1 _×_ on AMD and 2.1 _×_ on Graviton4. With the rescoring difference removed by this per-vector

estimate, on the three AWS CPUs, ours is still the fastest in 21 of 21 cells, and the next generator takes at
least 1.34 _×_ as long (geometric mean 2.33). The int8 screen difference is not removed, so the generator margin
alone is smaller still. The post-freeze stage clocks measure the shared stages directly: they took a median
79 _µ_ s in our implementation and 206 _µ_ s in the libraries’ C++ path on Intel (2.6 _×_ ), 3.1 _×_ on AMD and 1.6 _×_
on Graviton4. The estimated gap is real and of that size. The post hoc runs with common SIMD kernels
remove it (Section 6.3).


**Every** **model,** **budget** **and** **effort.** Over the full grid (706 cells of CPU, set, model and budget in which
at least one generator keeps 99%), whenever one of our generators keeps 99%, it is the fastest generator that
does (0 exceptions). In 123 cells, however, only library generators keep 99%: 96 of the 315 cells with _C_ _≤_ 200,
21 of 202 at _C_ = 400 and 6 of 189 at _C_ = 1000. Most of them pair a code set with bge-base-en-v1.5, or FiQA
with CodeRankEmbed. There the 512-bit sign codes rank the true neighbours too low for a small candidate
budget, and the float32 graphs (hnswlib, FAISS HNSW), whose candidates come from full-precision distances,
keep 99% where ours do not. Across the full grid, the lowest retained quality at _C_ = 400, _H_ = 100 is 95.2%
for our walk, 97.1% for our scan, 94.6% for FAISS binary HNSW, 97.9% for hnswlib and 11.3% for ScaNN.


**Generator** **speed.** Our exact scan is the faster of our two generators up to 22k vectors on every CPU (the
walk takes 1.2–1.6 _×_ as long). On FiQA and GCSN-140k the walk is faster on the x86 CPUs and the M3 Max
(0.6–0.9 of the scan’s time) and slower on Graviton4 (1.4–1.4 _×_ ); above 150k vectors only the walk runs. The

library binary graphs (FAISS binary HNSW, USearch binary HNSW) take 1.9–7.3 _×_ as long as our walk at
the same budget. This compares the generators as built and configured here: graph density, adaptive effort,
page policy and shared-step speed all differ (Appendix B.8). Section 6.1 compares them at equal settings. On
the smallest set, the post-freeze stage clocks show that FAISS binary flat takes 2.8 to 4.9 _×_ as long as our
scan to generate candidates, for the same exact Hamming scan of the same codes, on the three AWS CPUs;
Section 6.2 measures how much of the gap its default heap selection accounts for.


**The** **int8** **screen.** With our walk at _C_ = 400, rescoring all 400 candidates ( _H_ = _C_ ; the int8 scores are still
computed and sorted, but no candidate is removed) takes a median 1.7 _×_ as long as screening to _H_ = 100
(10th–90th percentile 1.3–1.9 over 126 CPU–set–model–effort cells), and retained quality changes by _−_ 0 _._ 0001

to +0 _._ 0001. This measures the cost of rescoring 400 instead of 100 vectors, not the cost of the int8 stage itself,
which no arm of the main study removes; the post hoc bypass of Section 6.3 measures it.
The full grid (every budget and both efforts, every set and model) is in `RESULTS-paper.md` in the release.


33

AMD (Zen 5)


M3 Max



Graviton4


our scan
our walk
FAISS binary flat
FAISS binary HNSW
FAISS HNSW float32
USearch binary HNSW
hnswlib
ScaNN
DiskANN Vamana



10 [4]


10 [3]


10 [2]


10 [4]


10 [3]


10 [2]



Intel (Granite Rapids)


EPYC Milan VM



![](../images/source-p34-1.png)

![](../images/source-p34-2.png)

![](../images/source-p34-3.png)

![](../images/source-p34-4.png)

![](../images/source-p34-5.png)

Figure 6: **Our** **generator** **is** **fastest** **on** **every** **set** **and** **CPU.** Generator comparison, held-out, per CPU: _µ_ s per
query of each generator plus the shared int8 screen and rescoring (each in its own implementation), _C_ = 400, _H_ = 100,
smaller declared effort, one model per set kind. One column per set, ordered by size; the columns are not a scaling
curve. ScaNN and the partition generators keep far less than 99% of exact quality at this effort (Tables 22–26); FAISS
RaBitQ is in the tables only.


Table 22: **Generators** **under** **one** **rescoring** **procedure** **on** **Intel.** Held-out generator comparison: every generator
feeds the same int8 screen and full-vector rescoring at _C_ = 400, _H_ = 100, at its smaller declared effort ( _ef_ = _C_ for
graphs). Cells: _µ_ s per query and, in brackets, retained share of exact quality. One model per set kind (CodeRankEmbed
for code, bge-base-en-v1.5 for BEIR). Empty: the generator does not run on this machine or was not planned there.


Set


GCSN-7k 91 (1.000) 124 (1.000) 255 (1.000) 454 (1.000) 348 (0.996) 949 (1.000) 999 (1.000) 302 (1.000) 225 (0.918) 1046 (1.000) 1074 (1.000)
GCSN-20k 133 (0.998) 168 (0.998) 318 (0.998) 561 (0.998) 442 (0.996) 1207 (1.000) 1220 (1.000) 542 (1.000) 231 (0.798) 586 (1.000) 1477 (1.000)
AdvTest 140 (0.997) 180 (0.997) 330 (0.997) 595 (0.996) 464 (0.990) 1298 (1.000) 1350 (1.000) 577 (1.000) 234 (0.651) 638 (1.000) 1762 (0.999)
FiQA 258 (0.997) 180 (0.999) 469 (0.997) 626 (0.988) 528 (0.997) 1332 (1.000) 1376 (1.000) 1218 (1.000) 260 (0.862) 1437 (1.000) 1615 (1.000)
GCSN-140k 438 (0.998) 257 (0.993) 712 (0.998) 758 (0.988) 690 (0.984) 2386 (0.999) 2258 (0.998) 2731 (1.000) 270 (0.569) 489 (0.234) 3247 (0.998)
Quora 226 (1.000) 1719 (1.000) 923 (1.000) 935 (0.999) 2923 (1.000) 2793 (1.000) 9416 (1.000) 421 (0.902) 669 (0.842) 3139 (1.000)
GCSN-1M 412 (0.996) 3548 (0.998) 1768 (0.987) 1521 (0.990) 4563 (0.998) 4874 (0.999) 37183 (1.000) 560 (0.579) 708 (0.574) 6739 (0.999)


34

Table 23: **Generators** **under** **one** **rescoring** **procedure** **on** **AMD.** Held-out generator comparison: every generator
feeds the same int8 screen and full-vector rescoring at _C_ = 400, _H_ = 100, at its smaller declared effort ( _ef_ = _C_ for
graphs). Cells: _µ_ s per query and, in brackets, retained share of exact quality. One model per set kind (CodeRankEmbed
for code, bge-base-en-v1.5 for BEIR). Empty: the generator does not run on this machine or was not planned there.


Set


GCSN-7k 59 (1.000) 77 (1.000) 214 (1.000) 387 (1.000) 291 (0.996) 645 (1.000) 657 (1.000) 257 (1.000) 185 (0.918) 441 (1.000) 723 (1.000)
GCSN-20k 86 (0.998) 105 (0.998) 259 (0.998) 464 (0.998) 364 (0.996) 1144 (1.000) 1093 (1.000) 418 (1.000) 189 (0.798) 528 (1.000) 1539 (1.000)
AdvTest 91 (0.997) 114 (0.997) 272 (0.997) 492 (0.996) 381 (0.990) 1276 (1.000) 1235 (1.000) 451 (1.000) 193 (0.651) 569 (1.000) 1885 (0.999)
FiQA 160 (0.997) 122 (0.999) 377 (0.997) 529 (0.988) 424 (0.997) 1215 (1.000) 1200 (1.000) 892 (1.000) 231 (0.862) 1037 (1.000) 1594 (1.000)
GCSN-140k 279 (0.998) 167 (0.993) 548 (0.998) 641 (0.988) 610 (0.984) 1631 (0.999) 1540 (0.998) 1814 (1.000) 234 (0.569) 379 (0.234) 2780 (0.998)
Quora 165 (1.000) 1324 (1.000) 1010 (1.000) 885 (0.999) 1798 (1.000) 1712 (1.000) 6048 (1.000) 295 (0.902) 466 (0.842) 2710 (1.000)
GCSN-1M 248 (0.996) 2297 (0.998) 1471 (0.987) 1300 (0.990) 2471 (0.998) 2638 (0.999) 11423 (1.000) 347 (0.579) 516 (0.574) 4966 (0.999)


Table 24: **Generators** **under** **one** **rescoring** **procedure** **on** **Graviton4.** Held-out generator comparison: every
generator feeds the same int8 screen and full-vector rescoring at _C_ = 400, _H_ = 100, at its smaller declared effort
( _ef_ = _C_ for graphs). Cells: _µ_ s per query and, in brackets, retained share of exact quality. One model per set kind
(CodeRankEmbed for code, bge-base-en-v1.5 for BEIR). Empty: the generator does not run on this machine or was

not planned there.


Set


GCSN-7k 129 (1.000) 171 (1.000) 251 (1.000) 572 (1.000) 438 (0.996) 3956 (1.000) 1725 (1.000) 572 (1.000) 341 (0.918) 730 (1.000)
GCSN-20k 158 (0.998) 241 (0.998) 298 (0.998) 676 (0.998) 605 (0.996) 5346 (1.000) 2138 (1.000) 1227 (1.000) 324 (0.798) 598 (1.000)
AdvTest 167 (0.997) 266 (0.997) 308 (0.997) 717 (0.996) 659 (0.990) 5816 (1.000) 2400 (1.000) 1324 (1.000) 320 (0.651) 646 (1.000)
FiQA 248 (0.997) 336 (0.999) 425 (0.997) 892 (0.988) 998 (0.997) 5211 (1.000) 2291 (1.000) 3117 (1.000) 331 (0.862) 1146 (1.000)
GCSN-140k 413 (0.998) 578 (0.993) 617 (0.998) 1079 (0.988) 1468 (0.984) 7674 (0.999) 2948 (0.998) 7149 (1.000) 319 (0.569) 371 (0.234)
Quora 369 (1.000) 1735 (1.000) 1180 (1.000) 1613 (0.999) 7631 (1.000) 3078 (1.000) 25876 (1.000) 377 (0.902) 445 (0.842)
GCSN-1M 674 (0.996) 3151 (0.998) 1418 (0.987) 2089 (0.990) 11496 (0.998) 4741 (0.999) 49422 (1.000) 454 (0.579) 492 (0.574)


Table 25: **Generators** **under** **one** **rescoring** **procedure** **on** **the** **EPYC** **Milan** **VM.** Held-out generator comparison:
every generator feeds the same int8 screen and full-vector rescoring at _C_ = 400, _H_ = 100, at its smaller declared effort
( _ef_ = _C_ for graphs). Cells: _µ_ s per query and, in brackets, retained share of exact quality. One model per set kind
(CodeRankEmbed for code, bge-base-en-v1.5 for BEIR). Empty: the generator does not run on this machine or was

not planned there.


Set


GCSN-7k 81 (1.000) 113 (1.000) 242 (1.000) 493 (1.000) 368 (0.996) 888 (1.000) 861 (1.000) 338 (1.000) 223 (0.918) 485 (1.000) 1010 (1.000)
GCSN-20k 118 (0.998) 152 (0.998) 308 (0.998) 629 (0.998) 515 (0.996) 1795 (1.000) 1401 (1.000) 618 (1.000) 237 (0.798) 547 (1.000) 1917 (1.000)
AdvTest 124 (0.997) 165 (0.997) 325 (0.997) 658 (0.996) 545 (0.990) 1996 (1.000) 1578 (1.000) 665 (1.000) 249 (0.651) 583 (1.000) 2307 (0.999)
FiQA 198 (0.997) 165 (0.999) 453 (0.997) 691 (0.988) 599 (0.997) 1826 (1.000) 1509 (1.000) 1360 (1.000) 277 (0.862) 1123 (1.000) 1884 (1.000)
GCSN-140k 354 (0.998) 246 (0.993) 640 (0.998) 873 (0.988) 898 (0.984) 2659 (0.999) 2006 (0.998) 2862 (1.000) 281 (0.569) 324 (0.234) 3256 (0.998)
Quora 200 (1.000) 1557 (1.000) 1275 (1.000) 1458 (0.999) 2835 (1.000) 2281 (1.000) 9781 (1.000) 327 (0.902) 381 (0.842) 3148 (1.000)


35

Table 26: **Generators** **under** **one** **rescoring** **procedure** **on** **the** **M3** **Max.** Held-out generator comparison: every
generator feeds the same int8 screen and full-vector rescoring at _C_ = 400, _H_ = 100, at its smaller declared effort
( _ef_ = _C_ for graphs). Cells: _µ_ s per query and, in brackets, retained share of exact quality. One model per set kind
(CodeRankEmbed for code, bge-base-en-v1.5 for BEIR). Empty: the generator does not run on this machine or was

not planned there.


Set


GCSN-7k 57 (1.000) 78 (1.000) 190 (1.000) 452 (1.000) 316 (0.996) 832 (1.000) 791 (1.000) 432 (1.000) 241 (0.918)
GCSN-20k 77 (0.998) 104 (0.998) 235 (0.998) 531 (0.998) 397 (0.996) 1705 (1.000) 1258 (1.000) 875 (1.000) 243 (0.798)
AdvTest 80 (0.997) 110 (0.997) 244 (0.997) 544 (0.996) 409 (0.990) 2093 (1.000) 1422 (1.000) 941 (1.000) 241 (0.651)
FiQA 119 (0.997) 105 (0.999) 315 (0.997) 564 (0.988) 422 (0.997) 2152 (1.000) 1449 (1.000) 2071 (1.000) 260 (0.862)
GCSN-140k 203 (0.998) 163 (0.993) 448 (0.998) 657 (0.988) 576 (0.984) 3431 (0.999) 1957 (0.998) 4570 (1.000) 261 (0.569)
Quora 146 (1.000) 972 (1.000) 823 (1.000) 722 (0.999) 3638 (1.000) 2075 (1.000) 16146 (1.000) 314 (0.902)
GCSN-1M 266 (0.996) 1636 (0.998) 1022 (0.987) 1060 (0.990) 5622 (0.998) 3272 (0.999) 30676 (1.000) 382 (0.579)


36
