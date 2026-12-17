> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# History Retrieval Evaluation and Ablations
**In one sentence:** Retrieving history by camera pose gives the best visual-consistency scores on all four metrics between first and second visits to the same view, and JiT-World concludes that a box interface over a persistent 3D world state lets agents build and evolve worlds on demand, just in time for wherever the user goes.

## Key points
- Visual consistency is measured between the first and second visits to the same camera view under different history settings.
- Retrieving history by camera pose gives the best scores on all four consistency metrics (Tab. 4); the chunk text does not name the four metrics or give their values.
- JiT-World builds new regions as users explore and keeps the world evolving outside the camera view.
- A box interface connects the world state that agents construct and modify to the video model that generates its visual detail.
- Agents specify object layouts and behavior in a shared 3D world, and the video model learns to follow 2D boxes from object tracks in real videos.
- In the experiments, boxes reduce the cost of constructing regions and interactions compared with coarse meshes.
- The world engine preserves the effects of user and NPC actions in its state, so the video model can show those effects when the camera returns, even if the actions occurred out of sight.
- Limited resources constrained the scale of video model training, contributing to imperfections in appearance and fine-grained motion, yet the framework still supports on-demand construction and persistent interactions within a single world.

---
## History retrieval

> "We measure visual consistency between the first and second visits to the same camera view under different history settings. Retrieving history by camera pose gives the best scores on all four consistency metrics (Tab. 4)."

| Item | As stated in the chunk |
|---|---|
| Measurement | Visual consistency between the first and second visits to the same camera view |
| Settings compared | Different history settings |
| Best setting | Retrieving history by camera pose |
| Result | Best scores on all four consistency metrics (Tab. 4) |
| Metric names / values | Not given in the chunk text extract |

The chunk references ten figure panels (`../images/source-p8-11.png` to `../images/source-p8-20.png`) between this paragraph and the Conclusion, but carries no figure caption text for them. Two panels showing the same glasshouse-and-palms viewpoint, once with a person in view and once without, are embedded below as visible examples only — no claim about the panels beyond what is seen is made here:

![Panels showing a glasshouse with palm trees, with and without a person in a yellow coat](images/source-p8-18.png)
![Panel showing the same glasshouse with palm trees and no person](images/source-p8-20.png)

Four of the referenced panels carry visible generation-time labels. Their exact labels are:

| Panel | Visible label |
|---|---|
| `source-p8-11.png` | Generation 1.21 s |
| `source-p8-12.png` | Generation 1.03 s |
| `source-p8-13.png` | Generation 4.53 s |
| `source-p8-14.png` | Generation 6.56 s |

One of those panels — two figures interacting around a box/table-like object, labelled “Generation 6.56 s” — is embedded here as a defining visual example of an agent interaction panel:

![Panel labelled Generation 6.56 s showing two figures around a box-like object and a table](images/source-p8-14.png)

## 5. Conclusion

> "We presented JiT-World, an agentic world model that builds new regions as users explore and keeps the world evolving outside the camera view."

> "A box interface connects the world state that agents construct and modify to the video model that generates its visual detail. Agents specify object layouts and behavior in a shared 3D world, and the video model learns to follow 2D boxes from object tracks in real videos."

> "In our experiments, boxes reduce the cost of constructing regions and interactions compared with coarse meshes. The world engine preserves the effects of user and NPC actions in its state, so the video model can show those effects when the camera returns, even if the actions occurred out of sight."

> "JiT-World provides a promising baseline for open-ended world models driven by coding agents. Worlds no longer need to be authored in advance: JiT-World builds them on demand, just in time for wherever the user goes."

| Mechanism | Claim in the conclusion |
|---|---|
| Growing world | Builds new regions as users explore; keeps the world evolving outside the camera view |
| Box interface | Connects agent-constructed/modified world state to the video model generating visual detail |
| Agent specification | Object layouts and behavior specified in a shared 3D world |
| Video model grounding | Learns to follow 2D boxes from object tracks in real videos |
| Cost finding | Boxes reduce the cost of constructing regions and interactions compared with coarse meshes |
| Persistence | World engine preserves user/NPC action effects in state, shown on camera return even if actions occurred out of sight |

## Limitations

> "Limited resources constrained the scale of our video model training, which contributes to imperfections in appearance and fine-grained motion. Nevertheless, we believe the results still show that the proposed framework can support on-demand construction and persistent interactions within a single world."

| Limitation | Stated cause | Stated consequence |
|---|---|---|
| Appearance imperfections | Limited resources constrained the scale of video model training | Imperfections in appearance |
| Fine-grained motion imperfections | Limited resources constrained the scale of video model training | Imperfections in fine-grained motion |
| Remaining capability | — | Framework can still support on-demand construction and persistent interactions within a single world |

## References (opening)

The chunk continues into the References section, beginning with entry [1] (Qwen3-VL technical report) and running through entry [38], which is cut off mid-entry at the end of the chunk (“Weiyun Wang, Zhangwei Gao, Lixin Gu, Hengjun Pu, Long”). The bibliography continuation is the subject of the following chunk/page.

**Covers:** “History retrieval” visual-consistency evaluation (Tab. 4) and its referenced source-p8 figure panels, Section 5 Conclusion, Limitations, and opening References [1]–[38] (partial).
