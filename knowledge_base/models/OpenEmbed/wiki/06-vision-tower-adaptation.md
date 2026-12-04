[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Vision Tower Adaptation — LoRA vs Frozen vs Full Fine-tuning
**In one sentence:** Lightweight vision-tower LoRA adapters with α/r = 1/32 outperform both freezing and full fine-tuning in the final 2B recipe, and adapter scaling is critical to that gain.
## Key points
- In the final 2B recipe (Tab. 3b), lightweight vision-tower LoRA adapters outperform both freezing and full fine-tuning.
- Relative to a frozen tower, LoRA (α/r = 1/32) adds 1.24 image points after stage 1 and 0.68 points after stage 2.
- The same LoRA adds 0.37 points on VisDoc after stage 1 and 0.34 points after stage 2 versus a frozen tower.
- Against full fine-tuning at the same stage-1 budget, LoRA leads by 0.58 points on images and matches on VisDoc (+0.11, SE 0.29).
- Adapter scaling is critical: in 8.2M-pair stage-1 sweeps, α/r = 1/32 gains 0.79 points over a frozen tower (Sec. D).
- Using the language model's scale (α/r = 1) yields no gain over a frozen tower in those sweeps.
- Swapping vision towers post hoc between OpenEmbed-2B and WeMM-Embedding-2B benefits neither model (Sec. G.2).
---
## 5.2. How should the vision tower be adapted?
**Covers:** Sec. 5.2 — Vision-tower adaptation study (LoRA vs frozen vs full fine-tuning), Tab. 3b / Sec. D / Sec. G.2

> "Lightweight vision-tower LoRA adapters outperform both freezing and full fine-tuning in the final 2B recipe (Tab. 3b)."

| Comparison | Image delta | VisDoc delta |
|---|---|---|
| LoRA (α/r = 1/32) vs frozen, after stage 1 | +1.24 points | +0.37 points |
| LoRA (α/r = 1/32) vs frozen, after stage 2 | +0.68 points | +0.34 points |
| LoRA vs full fine-tuning, same stage-1 budget | +0.58 points (images, LoRA leads) | +0.11, SE 0.29 (matches) |

### Adapter scaling
- In 8.2M-pair stage-1 sweeps, α/r = 1/32 gains 0.79 points over a frozen tower.
- Using the language model's scale (α/r = 1) yields no gain (Sec. D).
- Claim in chunk: "Adapter scaling is critical."

### Post hoc tower swap
- Swapping vision towers post hoc between OpenEmbed-2B and WeMM-Embedding-2B benefits neither model (Sec. G.2).
