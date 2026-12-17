# **On-policy distillation.** Finally, we consolidate the

**On-policy distillation.** Finally, we consolidate the raster-centric reinforcement learning improvements
and transparency-aware capabilities through on-policy distillation [82]. We initialize the student from
the RGBA branch and use the RGB experts as distillation teachers, replacing their VAEs with the latentaligned RGBA VAE. To preserve transparency-aware capabilities, we additionally use the RGBA model
as an anchor teacher. During distillation, the student generates samples by solving the reverse ODE. The
model is then trained to match the corresponding expert’s velocity prediction at each point along the
ODE trajectory. The final model retains the RGBA VAE for both input encoding and output decoding,
supporting opaque and transparent content within a unified generation and editing framework. This
procedure transfers the quality gains from raster-centric reinforcement learning to the final model without
requiring any RGBA-specific reward models.

**5** **Experiments**

**5.1** **Training Data**

**Raster-centric** **datasets.** To achieve robust general-purpose generation capability, we directly utilize
the dataset from Qwen-Image-2.0 [96], covering diverse domains and tasks, including conventional
text-to-image generation, single-image editing, and multi-image editing.

**Transparency-aware datasets.** We leverage transparent image generation and referring image matting
datasets collected by Qwen-Image-Layered 1.5 [88]. Notably, there are no existing training datasets for
transparent image editing.

8

**5.2** **Implementation Details**

**RGB pretraining.** We train the RGB base in two stages using the Adam optimizer [34]. We first train
at resolutions of 512 and 1024 for 45K steps, with a batch size of 4K and a learning rate of 4 _×_ 10 _[−]_ [5] . We
then continue training for another 9.7K steps at mixed resolutions of 512, 1024, and 2048, reducing the
batch size to 1.5K and the learning rate to 2 _×_ 10 _[−]_ [5] . Throughout RGB pretraining, image generation and
editing data are mixed at a ratio of 6:4.

**Raster-centric reinforcement learning.** We optimize each expert for 10 steps using the Adam optimizer
with a learning rate of 1 _×_ 10 _[−]_ [5] . At each optimization step, we sample 80 prompts and generate 48
rollouts per prompt, each with 40 denoising steps.

**Transparency-aware continual training.** We train the RGBA branch for 7.8K steps at mixed resolutions
of 512, 1024, and 2048, with a batch size of 1,200 and a learning rate of 2 _×_ 10 _[−]_ [5] . During this stage,
raster-centric and transparency-aware datasets are mixed at a ratio of 19:1.

**On-policy** **distillation.** We optimize the student model for 90 steps with a learning rate of 1 _×_ 10 _[−]_ [5] .
At each optimization step, we sample 160 prompts from the teacher-specific training sets, using a
sampling ratio of 11:3:3:2:1 for Edit-General, T2I-General, T2I-Text, T2I-Portrait, and TransparencyAnchor, respectively. The student generates a single rollout per prompt using 40 denoising steps.

**5.3** **Quantitative and Qualitative Results**

**5.3.1** **Text-to-Image Generation**

Table 1: Overall text-to-image generation performance on Qwen-Image-Bench [45].

_Real-world_ _Creative_
**Model** _Quality_ _Aesthetics_ _Alignment_ **Overall**
_Fidelity_ _Generation_

**Closed-source Models**
Kling Image 2.1 [37] 49.11 50.15 49.18 44.74 44.67 48.26
Imagen 4.0 [24] 50.16 52.68 51.64 44.84 47.94 50.29
Imagen 4.0 Ultra [24] 50.90 54.25 54.02 45.59 51.14 51.99
GPT Image 1 [56] 52.34 55.09 56.28 48.14 55.78 54.07
FLUX.2 Pro [40] 52.30 56.94 57.01 47.29 56.18 54.57
FLUX.2 Max [40] 53.64 56.85 57.35 49.35 56.50 55.33
Seedream 4.0 [68] 54.01 58.81 56.64 51.05 58.15 56.21
Seedream 4.5 [4] 54.41 58.72 57.31 51.69 60.64 56.78
Seedream 5.0 Lite [5] 52.55 58.40 58.90 51.92 65.29 57.22
Nano Banana Pro [15] 55.67 60.26 61.25 54.07 66.23 59.45
GPT Image 1.5 [57] 55.14 60.88 61.72 53.95 66.35 59.65
Nano Banana 2 [26] 54.77 61.08 62.40 54.28 67.05 59.82
GPT Image 2 [58] **58.65** **67.53** **65.85** **57.38** **75.23** **64.69**

**Open-source Models**
GLM Image [92] 49.26 50.64 47.90 44.69 45.23 48.19
Qwen-Image [76] 48.44 52.25 50.72 43.16 47.30 49.23
HunyuanImage 3.0 [9] 50.35 53.57 52.00 44.31 49.12 50.81
Qwen-Image-2512 [63] 51.76 54.74 52.72 47.00 50.19 52.06
Boogu-Image-0.1 [11] 50.58 55.20 55.99 47.35 56.74 53.57
MOSS-Image-SFT [55] 54.36 59.44 59.24 52.56 64.88 58.07
Qwen-Image-2.1 **57.28** **62.48** **60.72** **54.47** **66.36** **60.28**

Table 1 presents text-to-image performance on Qwen-Image-Bench [45], where Qwen-Image-2.1 leads all
evaluated open-source models in both the overall score and each of the five dimensions. It achieves an
overall score of 60.28, surpassing MOSS-Image-SFT’s 58.07 by 2.21 points. Improvements over MOSSImage-SFT extend across all five dimensions, including gains of 3.04 points in aesthetics and 1.91 points in
real-world fidelity, indicating that the advantage is not driven by a single aspect of generation. With only
7B parameters, Qwen-Image-2.1 also outperforms several evaluated closed-source systems, including
GPT Image 1.5 and Nano Banana 2, in overall score, demonstrating competitive performance against
leading proprietary models.

9

The image shows an open illustrated cookbook or recipe journal spread about sushi, rendered in a warm handmade watercolor style on cream, parchment-like paper with visible grain, soft beige aging, subtle stains, and faint ruled notebook lines. A narrow vertical fold divides the two pages at the center, with gentle shadows suggesting a physical open book. At the very top-left edge, a strip of torn blue washistyle tape with white wavy sea motifs overlaps the page border. Nearby, a small coral-orange fish sticker with dark outline, black dot eyes, fins, tail, and scales floats decoratively above the headline, surrounded by small blue outline bubbles and splash droplets. The left page is headed by the large handwritten title "Sushi Roll" in bold coral-red script, centered near the top and emphasized by a long wavy blue
underline. A small orange starfish illustration with darker spots and black outline sits near the upper-right end of the title area, with additional blue bubbles scattered around the margins. Below the title, the ingredients are arranged like labeled illustrations in a loose grid. In the upper-left ingredient group, a wooden bowl filled with glossy white grains of sushi rice is drawn from a slightly elevated angle, with
individual rice kernels shaded in pale cream and gray; its dark ink handwritten caption reads "Sushi Rice" and "2 cups". To its right, several overlapping rectangular dark green-black nori seaweed sheets with wrinkled matte texture are stacked diagonally; the label beneath reads "Nori Sheets" and "4 sheets". In the middle-left, a bright orange salmon fillet with white marbling lines lies horizontally on a pale
shadow wash; the caption reads "Fresh Salmon" and "200g". In the middle-right, a whole cucumber with speckled dark-to-light green skin, small bumps, and a short stem stands upright; the label underneath reads "Cucumber" and "1 whole". In the lower-left-middle, a halved avocado with green flesh, darker peel, and a brown pit is shown front-facing; its caption reads "Avocado" and "1 whole". In the lowerright-middle, a shallow beige ceramic bowl holds tan sesame seeds in a granular mound; the text below reads "Sesame Seeds" and "2 tbsp". Along the bottom-left of the ingredients section, a small glass bottle of soy sauce with dark reddish-brown liquid, transparent reflections, and a cork stopper is tilted slightly; its caption reads "Soy Sauce" and "50 ml". Along the bottom-center/right, a metallic squeeze tube
of wasabi is angled diagonally with beige-green paste emerging from the nozzle; the label reads "Wasabi" and "1 tube". Blue bubble outlines, small star doodles, and tiny blue brush marks decorate the blank spaces around these ingredients without forming any extra readable text. On the right page, the top-right corner has a torn strip of blue patterned washi tape with white wavy lines, placed partly over the page
edge. Beneath it, the step-by-step recipe is laid out as a vertical flowchart made of rounded rectangular panels connected by small curved blue arrows pointing downward. Each panel has a thin hand-drawn colored outline, either muted blue or coral-pink, rounded corners, and a small numbered circular badge in blue outline at the left of the text area. The first panel near the top contains a small wooden bowl of
rice being mixed with a pale wooden rice paddle; its blue circled number reads "1", the heading reads "Step 1" and "Cook Seasoned Rice", and the instruction text reads "Mix rice vinegar," followed by "sugar, and salt" and "into warm rice". A dotted curved arrow leads downward to the second panel, which includes a pair of human hands with light peach skin tones placing a dark nori sheet onto a bamboo
rolling mat; the hands are shown in close-up with slender fingers, neatly manicured pale nails, and a calm working posture. The second step ’ s blue circled number reads "2", the heading reads "Step 2" and "Lay Nori on Mat", and the instruction reads "Place shiny side down" and "on the bamboo mat". The third panel shows close-up hands spreading sticky white rice evenly across a dark nori surface on a bamboo
mat, with the rice forming a rounded layer and leaving space near the far edge; its number reads "3", the heading reads "Step3" and "Step 3 Spread Rice Evenly", and the instruction reads "Leave a 1-inch border" and "at the top edge". The fourth panel shows strips of filling arranged in parallel inside an open roll: orange salmon, green cucumber, and pale avocado sit on rice atop dark nori on the bamboo mat;
the hands are partially visible at the sides adjusting the fillings. Its number reads "4", the heading reads "Step 4" and "Place Fillings", and the instruction reads "Add salmon, cucumber," then "and avocado strips" and "in the center". The fifth panel depicts the rolled sushi being tightly formed with a bamboo mat wrapped around it while hands press gently from the sides; its number reads "5", the heading reads
"Step 5" and "Roll Tightly", and the instruction reads "Lift the mat and roll" and "forward, pressing gently". The sixth panel shows a chef ’ s knife slicing cooked sushi rolls on a cutting board, with one completed outside-in roll showing orange salmon, cucumber, avocado, white rice, and dark seaweed layers; the adult hand holding the knife has light skin and trimmed nails, while the blade is long, silver-gray, and
angled diagonally across the panel. Its number reads "6", the heading reads "Step 6" and "Cut with Wet Knife", and the instruction reads "Wipe blade with a" and "wet cloth between cuts". The seventh panel at the lower-right displays the finished plate of sushi rolls: several cut rolls topped with roe, sesame seeds, salmon, and garnishes sit on a pale dish, with folded pickled ginger slices and shredded green
garnish nearby. Its number reads "7", the heading reads "Step 7" and "Plate Beautifully", and the instruction reads "Arrange on a dish" and "with pickled ginger". A small coral-orange fish sticker appears near the lower-left side of the right page, echoing the fish sticker on the left page. Near the bottom-right of the right page, a large red square seal-style stamp with rough ink texture contains the Japanese
characters " 手作り ", reinforcing the handmade theme. Throughout both pages, the typography combines casual handwritten dark gray captions with coral-red calligraphic titles and headings, while the borders, arrows, bubbles, tape, starfish, and fish stickers use a coordinated palette of deep ocean blue, cream, wood brown, green, orange, and coral. The overall composition is a friendly instructional cooking
diagram designed like a scrapbook page, balancing detailed food illustrations with decorative seaside-themed stationery elements.
