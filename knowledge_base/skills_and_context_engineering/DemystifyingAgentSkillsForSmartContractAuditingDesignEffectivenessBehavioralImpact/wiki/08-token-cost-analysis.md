> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Average Token Cost and Runtime
**In one sentence:** Under the DeepSeek-V4-Pro flagship setting audit skills add only mild token-cost overhead (−6.35% to +0.91%) while consistently reducing runtime (−3.07% to −25.14%), whereas under the weaker backend model skill effectiveness drops across harnesses.
## Key points
- Detection cost is analyzed under the flagship model setting via Fig. 8 (average token cost) and Fig. 9 (average runtime / detection cost).
- Token cost with audit skills varies within a narrow range from −6.35% to +0.91% under the DeepSeek-V4-Pro setting.
- Runtime consistently decreases across harnesses, ranging from −3.07% to −25.14%.
- Reported cost values include 0.08 USD (w/o and w/) with changes of −1.01%, +0.91%, and −6.35%, plus 0.07 figures.
- Reported runtime values include 1086, 813, 684, 602, 537, and 521 seconds with changes of −25.14%, −12.06%, and −3.07%.
- Finding 7 states that under the weaker backend model, audit-skill effectiveness drops consistently across harnesses.
- The chunk attributes this drop to the backend model dominating harness design.
---
## Average token cost and runtime
**Covers:** Fig. 8–Fig. 9 detection-cost analysis; Finding 7

Fig. 8 is captioned "Detection cost under the flagship model setting" with panels "(a) Average token cost" and "(b) Average runtime."

Verbatim text from the chunk:

> "Detection Cost. As shown in Fig. 9, audit skills introduce only mild computational overhead under the DeepSeek-V4- Pro setting. Token cost varies within a narrow range from −6.35% to +0.91%, while runtime consistently decreases across harnesses, ranging from −3.07% to −25.14%."

| Metric | Values / changes as extracted |
|---|---|
| Cost (USD) | 0.12, 0.10, 0.08 (w/o and w/), 0.07; changes −1.01%, +0.91%, −6.35% |
| Runtime (s) | 1086, 1000, 813, 684, 602, 537, 521, 500; changes −25.14%, −12.06%, −3.07% |

> "Finding 7. Under the weaker backend model, audit- skill effectiveness drops consistently across harnesses, indicating that backend model dominates harness design."
