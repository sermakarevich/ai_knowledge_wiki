> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tree PG KG TKG RKG Dataset
**In one sentence:** The table reports vertex and edge counts for Tree, PG, KG, TKG, and RKG graphs across eleven QA/summarization datasets, showing Tree graphs are edge-minimal while PG graphs are by far the largest.
## Key points
- Tree graphs are minimal trees where edges equal vertices minus one (e.g., HotpotQA 73,891 vertices / 73,890 edges and ALCE 99,303 vertices / 99,302 edges).
- PG graphs have far fewer vertices than KG graphs but orders of magnitude more edges (e.g., HotpotQA PG 66,559 vertices / 13,886,807 edges vs KG 511,705 vertices / 725,521 edges).
- ALCE is the largest instance in the table, reaching 22,109,289 PG edges, 918,499 KG edges, 475,018 TKG edges, and 526,486 RKG edges.
- PopQA and MusiqueQA are mid-scale: PopQA PG has 32,157 vertices / 3,085,232 edges and MusiqueQA PG has 29,898 vertices / 3,704,201 edges.
- MultihopSum, Agriculture, CS, and Legal have N/A for PG and KG, and report only Tree, TKG, and RKG counts.
- TKG and RKG are similar in scale within each dataset but RKG usually has more vertices and edges (e.g., HotpotQA TKG 291,873 / 401,693 vs RKG 324,284 / 436,362).
- The smallest row is Mix on Tree (719 vertices / 718 edges) but its PG is dense (1,778 vertices / 1,225,815 edges), while Legal has the largest Tree among summarization sets (5,380 vertices / 5,379 edges).
---
## Graph vertex/edge counts by type and dataset
**Covers:** graph taxonomy vs datasets: Tree/PG/KG/TKG/RKG comparison.

| Dataset | Tree vertices | Tree edges | PG vertices | PG edges | KG vertices | KG edges | TKG vertices | TKG edges | RKG vertices | RKG edges |
|---|---|---|---|---|---|---|---|---|---|---|
| MultihopQA | 2,053 | 2,052 | 1,658 | 564,446 | 35,953 | 37,173 | 12,737 | 10,063 | 18,227 | 12,441 |
| Quality | 1,862 | 1,861 | 1,518 | 717,468 | 28,882 | 30,580 | 10,884 | 8,992 | 13,836 | 9,044 |
| PopQA | 38,325 | 38,324 | 32,157 | 3,085,232 | 260,202 | 336,676 | 179,680 | 205,199 | 188,946 | 215,623 |
| MusiqueQA | 33,216 | 33,215 | 29,898 | 3,704,201 | 228,914 | 295,629 | 153,392 | 183,703 | 149,125 | 188,149 |
| HotpotQA | 73,891 | 73,890 | 66,559 | 13,886,807 | 511,705 | 725,521 | 291,873 | 401,693 | 324,284 | 436,362 |
| ALCE | 99,303 | 99,302 | 89,376 | 22,109,289 | 610,925 | 918,499 | 306,821 | 475,018 | 353,989 | 526,486 |
| Mix | 719 | 718 | 1,778 | 1,225,815 | 28,793 | 34,693 | 7,464 | 2,819 | 7,701 | 3,336 |
| MultihopSum | 2,053 | 2,052 | N/A | N/A | N/A | N/A | 12,737 | 10,063 | 18,227 | 12,441 |
| Agriculture | 2,156 | 2,155 | N/A | N/A | N/A | N/A | 15,772 | 7,333 | 17,793 | 12,600 |
| CS | 2,244 | 2,243 | N/A | N/A | N/A | N/A | 10,175 | 6,560 | 12,340 | 8,692 |
| Legal | 5,380 | 5,379 | N/A | N/A | N/A | N/A | 15,034 | 10,920 | 16,565 | 17,633 |

## Notes on coverage
- QA rows (MultihopQA, Quality, PopQA, MusiqueQA, HotpotQA, ALCE, Mix) report all five graph types: Tree, PG, KG, TKG, RKG.
- Summarization rows (MultihopSum, Agriculture, CS, Legal) report Tree plus TKG and RKG only; PG and KG entries are `N/A`.
