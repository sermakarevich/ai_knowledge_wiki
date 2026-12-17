> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Closed-source Models GPT Image 1.5 [57] — Benchmark Results

**In one sentence:** Qwen-Image-2.1 leads the open-source models in the benchmark table by a wide margin and remains competitive with closed-source systems, while the qualitative comparisons claim superior visual consistency in image editing and the highest GenEval scores for transparent image generation.

## Key points
- In the benchmark table reproduced below (six numeric columns, in source order), Qwen-Image-2.1 scores 92.8, 86.5, 83.4, 86.5, 84.8, and 86.8 in the final column, against 51.3 for the next open-source model, FLUX.2 — a 35.5-point gap in the final column over the strongest other open-source entry listed.
- Against the closed-source models, Qwen-Image-2.1's final-column score of 86.8 trails only GPT Image 2 (88.8) and leads Nano Banana Pro (85.1), Nano Banana 2 (81.2), Seedream 5.0 (78.8), Seedream 4.0 (77.8), and GPT Image 1.5 (77.5).
- Qwen-Image-2.1 leads all listed models in the first column (92.8, ahead of Nano Banana Pro's 91.2 and GPT Image 1.5's 90.3) and in the fourth column (86.5, ahead of GPT Image 2's 84.5), but trails GPT Image 2 in columns 2, 3, 5, and 6 (87.4 vs 86.5; 90.8 vs 83.4; 93.2 vs 84.8; 88.8 vs 86.8).
- Figure 9's qualitative image-editing comparison claims Qwen-Image-2.1 shows "superior visual consistency while reducing unintended changes," and specifically that it is the only model in the first row to preserve both the low wall on the left and the upright railing.
- In Figure 9's second row, Nano Banana 2 and Seedream 5.0 Pro alter the girl's facial expression, whereas Qwen-Image-2.1 retains these details more faithfully.
- For transparent image generation on GenEval (Table 4), Qwen-Image-2.1 reaches the highest score in every dimension — 0.98, 0.94, 0.88, 0.91, 0.87, 0.76 — with an Overall↑ of 0.89, ahead of Qwen-Image-Layered 1.5 (0.79), OmniAlpha (0.77), AlphaVAE (0.60), and LayerDiffuse (0.55).
- In the Figure 10 transparent-generation comparison, LayerDiffuse and AlphaVAE struggle to correctly render the requested text in the first row and OmniAlpha fails to faithfully follow the prompt (see the third tag), while Qwen-Image-2.1 generates accurate text while complying with the prompt.

---
## Benchmark table: closed-source and open-source models

The chunk excerpt does not include this table's column headers, so the six numeric columns are reproduced in source order, with bolding as in the source (bold marks the leading entry within each model group).

**Closed-source Models**

| Model | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| GPT Image 1.5 [57] | 90.3 | 72.1 | 85.9 | 56.8 | 85.6 | 77.5 |
| Seedream 4.0 [68] | 85.3 | 73.4 | 80.7 | 69.7 | 82.8 | 77.8 |
| Seedream 5.0 [5] | 86.2 | 74.0 | 81.1 | 71.5 | 84.3 | 78.8 |
| Nano Banana 2 [26] | 88.0 | 82.0 | 81.2 | 72.1 | 84.1 | 81.2 |
| Nano Banana Pro [15] | **91.2** | 84.6 | 83.9 | 80.4 | 87.0 | 85.1 |
| GPT Image 2 [58] | 90.1 | **87.4** | **90.8** | **84.5** | **93.2** | **88.8** |

**Open-source Models**

| Model | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| OmniGen2 [77] | 30.1 | 22.2 | 34.6 | 21.1 | 42.1 | 28.6 |
| DreamOmni2 [78] | 43.9 | 31.0 | 49.8 | 33.1 | 63.0 | 41.9 |
| BAGEL [16] | 37.3 | 40.7 | 34.7 | 58.1 | 39.8 | 41.9 |
| Qwen-Image-Edit [76] | 47.7 | 46.4 | 51.5 | 49.1 | 61.3 | 49.9 |
| FLUX.2 [40] | 46.5 | 50.0 | 51.1 | 51.5 | 63.8 | 51.3 |
| Qwen-Image-2.1 | **92.8** | **86.5** | **83.4** | **86.5** | **84.8** | **86.8** |

## Figure 9: Qualitative comparison of image editing

![Figure 9, part 1: qualitative comparison of image editing](images/source-p11-1.png)

![Figure 9, part 2: qualitative comparison of image editing](images/source-p11-2.png)

> "Qualitative comparison of image editing. The input images are shown in the leftmost column, with editing prompts displayed above each row. Qwen-Image-2.1 demonstrates superior visual consistency while reducing unintended changes (see the girl’s facial expression in the second row)."

The comparison columns are listed in the chunk as: Input Images, GPT Image 2, Nano Banana 2, Seedream 5.0 Pro, Qwen-Image-2.1. The accompanying text states that in the first row Qwen-Image-2.1 is the only model that preserves both the low wall on the left and the upright railing, and that in the second row Nano Banana 2 and Seedream 5.0 Pro alter the girl's facial expression whereas Qwen-Image-2.1 retains these details more faithfully.

The three editing prompts shown above the rows are:

- **Background and scene replacement:** keep the two people's pose, clothing, and expressions unchanged; replace the sky, sea, and beach in the marked green-outlined region with a snow-covered Altay winter scene (thick snow plain to the horizon, snow-covered mountains, grey-white overcast winter sky), replace the wooden boardwalk in the marked blue-outlined region with an unshovelled country stone path of irregular blue-grey slabs and gravel with residual snow in the gaps, and replace the concrete low wall and black metal railing (red-outlined) with a low dry-stacked rubble stone wall following the original wall's direction and height; shift the overall tone cooler and do not render the hand-drawn outline annotations into the output.
- **Outfit change on a model:** replace the black three-stripe leather sneakers with the silver Mary Jane flat shoes from the second reference image, remove the black leather shoulder bag in favour of the brown polka-dot half-moon handbag from the third reference, add the white fluffy horned hat from the fourth reference, and wear the short pink diamond-quilted down jacket from the fifth reference open over the original white top. The prompt requires exact counts and details to be preserved without simplification, merging, omission, or mirroring — e.g. four same-colour snap buttons on the jacket front, two silver bows on each shoe, the bag's polka-dot and bow motifs and leather flap pocket, and the hat's two black round ears and two black horn decorations — while the model's face, smile, necklace, watch, white lace-trimmed puff-sleeve top, blue wide-leg cropped jeans, white socks, pose, and the background (including the graffiti door with "callose" and "BONES" text) are taken unchanged from the original image.
- **Bedroom scene assembly:** build a modern warm-toned master bedroom (matte off-white walls, light-oak wide-plank floor, white ceiling, window with white sheer curtain on the left wall) and place the double bed from the first reference image centred against the back wall, the black nightstand from the second reference immediately to the right of the bed, and the glass-door wardrobe from the third reference against the right wall, keeping each item's shape, proportions, materials, and colours as in its source image — including the legible white book-spine text "LIGHTING DESIGN & PROCESS" in the nightstand, which must not be redrawn or deformed — with soft daylight from the left window, consistent contact shadows, and the source images' white backgrounds excluded.

## 5.3.3 Transparent Image Generation

Table 4 reports quantitative results for transparent image generation on GenEval [23]. The text states that Qwen-Image-2.1 achieves the highest score across all evaluation dimensions, underscoring its robust instruction-following capability.

**Table 4: Quantitative evaluation of transparent image generation on GenEval [23].**

| Model | Single Object | Two Objects | Counting | Colors | Position | Attribute Binding | Overall↑ |
|---|---|---|---|---|---|---|---|
| LayerDiffuse [94] | 0.95 | 0.71 | 0.40 | 0.84 | 0.16 | 0.27 | 0.55 |
| AlphaVAE [75] | 0.95 | 0.66 | 0.70 | 0.75 | 0.18 | 0.38 | 0.60 |
| OmniAlpha [90] | 0.88 | 0.92 | 0.79 | 0.81 | 0.52 | 0.70 | 0.77 |
| Qwen-Image-Layered 1.5 [88] | **0.98** | 0.87 | 0.77 | 0.83 | 0.74 | 0.56 | 0.79 |
| **Qwen-Image-2.1** | **0.98** | **0.94** | **0.88** | **0.91** | **0.87** | **0.76** | **0.89** |

Figure 10 provides a qualitative comparison, highlighting the model's advantages in text rendering and prompt adherence: in the first row, LayerDiffuse and AlphaVAE struggle to correctly render the requested text, while OmniAlpha fails to faithfully follow the prompt (see the third tag); in contrast, Qwen-Image-2.1 successfully generates accurate text while complying with the prompt. The three transparent (RGBA) examples described with the figure are:

- Five vertically arranged e-commerce promotional tags in vibrant colours — a hexagonal neon-style top tag with a pink "new" badge and the text "新品推荐", a cloud-shaped tag reading "爆款推荐", a slanted pink-to-purple tag marked "hot" also reading "爆款推荐", a rounded tag reading "必买好物", and a bottom banner reading "新品推荐" with a "NEW" badge — with all text in Chinese apart from "new" and "hot", and no human figures, watermarks, QR codes, or barcodes.
- A festive Halloween-themed collection of six illustrated orange pumpkins with unique carved expressions, some wearing witch hats (dark blue, and one purple with a silver buckle), on a transparent background with an alpha channel.
- A watercolor-style forest cabin café with a flower garland on the roof, strings of small round light bulbs, two large glass windows, a round wooden table with two white mugs and potted plants, an A-frame blackboard sign reading "CAFE", and surrounding potted plants and pine trees, with no background, so the elements stand alone on a transparent canvas.

**Covers:** Benchmark table of closed-source models (GPT Image 1.5 [57], Seedream 4.0/5.0, Nano Banana 2/Pro, GPT Image 2) and open-source models (OmniGen2, DreamOmni2, BAGEL, Qwen-Image-Edit, FLUX.2, Qwen-Image-2.1); Figure 9 qualitative comparison of image editing; and §5.3.3 Transparent Image Generation (Table 4, GenEval) with the Figure 10 qualitative comparison.
