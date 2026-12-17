> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Qualitative Results and Image Editing
**In one sentence:** Figure 8 illustrates Qwen-Image-2.1's text fidelity, realism and aesthetics on a photographic Chengtian Temple night scene and a text-rich chemistry poster, while §5.3.2 reports the highest open-source single-image editing scores on GEdit in both languages and an 86.8 overall multi-image editing score on MDMR-Bench, second overall among all evaluated models.
## Key points
- Figure 8's caption claims Qwen-Image-2.1 "demonstrates superior realism, aesthetics, and text fidelity (please zoom in for a detailed view)" over the compared open-source models.
- The photographic example is specified in Chinese as a cinematic, wide horizontal, chest-height, slightly downward view of Su Shi and Zhang Huaimin walking by moonlight in a Northern Song Chengtian Temple courtyard, with bamboo and cypress shadows on blue stone slabs like algae in water — verbatim, “水中藻、荇交横，盖竹柏影也”.
- The photographic prompt specifies an 85mm medium focal length, moderate aperture, sharp figures and ground shadows with slight natural optical blur on the temple background, real skin micro-texture and pores with no plastic or over-smoothed AI look, and no oversaturation or HDR-filter feel.
- The text-rich example is a vertical "Topper's Notes" chemistry poster for "Chemical Reactions and Equations" centred on the equation "Fe + CuSO₄ → FeSO₄ + Cu", with the rule "More reactive element displaces less reactive element".
- On single-image editing (GEdit, Table 2), Qwen-Image-2.1 achieves the highest overall and semantic consistency scores among evaluated open-source models in both English and Chinese, and outperforms several closed-source systems including Seedream 4.0 and Nano Banana Pro in overall scores across both languages.
- Qwen-Image-2.1's semantic consistency (SC) scores are 9.123 in English and 9.274 in Chinese, compared with 8.806 and 8.861 for JoyAI-Image-Edit; the corresponding overall scores improve from 8.290 to 8.366 in English and from 8.208 to 8.524 in Chinese.
- On multi-image editing (MDMR-Bench, Table 3), Qwen-Image-2.1 outperforms all evaluated open-source models across all five dimensions with an overall score of 86.8, surpasses several closed-source systems to rank second overall among all evaluated models, and achieves the highest following and minimality scores across open- and closed-source models.
---
## Figure 8: Qualitative comparison of text-to-image generation

> Figure 8: **Qualitative comparison of text-to-image generation.** Text prompts are shown above each row. QwenImage-2.1 demonstrates superior realism, aesthetics, and text fidelity (please zoom in for a detailed view).

Figure 8 complements the quantitative results with qualitative comparisons covering text-rich layouts and a photographic scene. The text-rich examples highlight the ability of Qwen-Image-2.1 to render complex textual content with high fidelity while maintaining coherent visual organization, whereas the photographic example illustrates its strengths in realism and aesthetics. Together, these examples demonstrate improvements over the compared open-source models across both text-intensive compositions and realistic imagery.

### Photographic scene: Chengtian Temple night tour

The chunk quotes a long Chinese prompt for this scene, twice (first truncated at “在人物面部和衣服受光”, then in full). Its specified elements are:

- **Framing and light:** wide horizontal view at about chest height, level-to-slightly-downward angle; a clear, cloudless deep night sky with a bright moon high in the upper right casting clear, cold moonlight that lights the courtyard almost like daytime; overall high-contrast night lighting with the high-colour-temperature cold-white moonlight from the upper right as the main source.
- **Ground and shadows:** large flat blue-stone slabs with a cool whitish sheen and fine stone texture under strong moonlight; dense green bamboo and vigorous cypress whose shadows fall sharply and crosswise on the slabs, like swaying algae in water — “水中藻、荇交横，盖竹柏影也”.
- **Su Shi (left, mid-scene):** about fifty, slightly stout, open and cheerful face, dense short beard and fine age lines at the eyes; black soft-foot futou hat, moon-white cross-collar wide-sleeved lanshan, plain silk sash; fine silk texture and natural drape folds with soft highlights; hands naturally at his sides, head slightly raised looking at the moon, serene and detached.
- **Zhang Huaimin (right, slightly behind):** younger and thinner than Su Shi, mild scholarly face with a clear jawline; black square headscarf, dark-blue round-collar long robe, a simple mutton-fat jade pendant at the waist; hands tucked in wide sleeves, calm steps, head turned speaking quietly to Su Shi; neither looks at the camera.
- **Background and foreground:** Chengtian Temple silhouettes with a double-eaved hip-and-gable hall and extending corridor; pillars, dougong and lattice doors/windows in deep dark red and dark brown, with silver-white rims on tile ends and eaves-drips; one or two paper lanterns with faint warm-yellow glow at the corridor eaves forming a subtle warm/cool contrast with the moonlight; porous Taihu rocks with a little moss and clumps of broad-leaf banana at the courtyard edge; fallen bamboo leaves in the foreground with moonlit edges, visible ground bumps and dust grains in side light.
- **Photographic finish:** 85mm medium focal length with moderate aperture and controlled depth of field — figures and bamboo/cypress ground shadows sharp, temple buildings slightly blurred by natural optics; skin retains real micro-texture, pores and slight uneven skin tone, with "绝无塑料感或过度磨皮的AI痕迹" (no plastic feel or over-smoothed AI traces); individual beard hairs and fabric warp/weft detail are distinguishable; shadow detail is rich, with bamboo/cypress shadows deep but not dead black; colour is dominated by cool blue-white moonlight with faint warm building/lantern accents, natural transitions, and no over-saturation or HDR filter feeling.

### Text-rich layout: chemistry study poster

The second Figure 8 prompt describes a vertically oriented educational chemistry poster, like hand-drawn classroom notes on a white background with a thick dark navy outer border and thin inner navy borders, in a colourful, high-contrast marker-and-watercolour "Topper's Notes" style. Specified content includes:

- **Header:** "Topper ’ s Notes" at top left; centred heading "Science – Chapter 1:" above the much larger title "Chemical Reactions and Equations" with yellow highlighter strokes; "Page X" in a small outlined box at top right.
- **Equation panel:** a wide rounded rectangle with a pink brush-stroke banner "IMPORTANT CHEMICAL EQUATION:" and the reaction written very large as "Fe + CuSO₄ → FeSO₄ + Cu", with "Fe" in bright orange, "CuSO₄" in vivid blue, "FeSO₄" in bright green and "Cu" in metallic bronze, each underlined. A lavender leader label reads "Reactants" "(before the reaction)" on the left and a pale-green label reads "Products" "(after the reaction)" on the right, with ball-and-stick molecule models and atomic orbital drawings along the bottom of the panel.
- **Reactivity concept:** a dashed green box titled "REACTIVITY CONCEPT" with a stepped ladder from top to bottom — "K", "Na", "Ca", "Mg", "Al", "Zn", "Fe" marked "(More reactive)", then "Cu", "Ag", "Hg", "Pt", "Au" marked "(Less reactive)" — each step with a dark upward arrow showing decreasing reactivity downward. Body text reads verbatim: "Iron (Fe) is higher in the reactivity series than Copper (Cu). This makes Iron more reactive." and "More reactive element displaces less reactive element", plus a "DISPLACEMENT REACTION" badge whose definition reads: "A more reactive element displaces a less reactive element from its compound."
- **Property comparison table:**

| Property | IRON (Fe) | COPPER (Cu) |
|---|---|---|
| Reactivity series position | Higher (more reactive) | Lower (less reactive) |
| Displaces hydrogen from acids | Yes | No |
| Displaced by other metals | Displaced by Zn, Mg, Al, etc. | Displaced by Fe, Zn, Mg, etc. |
| Oxidation tendency | Gets oxidized easily | Does not get oxidized easily |
| Useful property | Used where strength & corrosion resistance needed | Used where conductivity & corrosion resistance needed |

- **Before/after iron nail experiment:** titled "BEFORE/AFTER IRON NAIL EXPERIMENT". Before: a beaker of bright blue "CuSO₄(aq)" solution with a shiny silver "Fe(s)" nail, annotated "Initial State: Blue Solution & Silver Nail", with arrows "Copper gets deposited" and "Solution turns pale green". After: the nail coated in brown copper deposits in pale greenish-blue "FeSO₄(aq)" solution, annotated "Final State: Pale Green Solution & Brown Coated Nail". Side notes attribute colours to ions: "Blue colour due to Cu²⁺ ions" and "Pale green due to Fe²⁺ ions", with ion diagrams for "Cu²⁺(aq)" and "Fe²⁺(aq)".
- **Summary and footer:** the "SUMMARY" strip reads verbatim "In this reaction, Iron (Fe) displaces Copper (Cu) from Copper Sulphate (CuSO₄) solution to form Iron(II) Sulphate (FeSO₄) solution and Copper (Cu)." The "KEY POINTS" box lists "Iron is above copper in the reactivity series.", "Fe displaces Cu from CuSO₄ solution.", and "Result: Blue solution turns pale green; copper metal deposits on iron nail." The footer reads "CHEMISTRY • CHANGE IS EVERYWHERE • TOPPER ’ S NOTES".

## 5.3.2 Image Editing

### Single-image editing

Table 2 presents quantitative results for single-image editing on GEdit [51]. Qwen-Image-2.1 achieves the highest overall and semantic consistency scores among the evaluated open-source models in both languages, highlighting its strong instruction-following capability. It also outperforms several closed-source systems, including Seedream 4.0 and Nano Banana Pro, in overall scores across both languages. The advantage is particularly clear in semantic consistency:

| Measure | English | Chinese |
|---|---|---|
| Qwen-Image-2.1 SC | 9.123 | 9.274 |
| JoyAI-Image-Edit SC | 8.806 | 8.861 |
| Overall score change stated in chunk | 8.290 → 8.366 | 8.208 → 8.524 |

Table 2 itself is captioned verbatim: "Table 2: Overall single-image editing performance on GEdit [51]. SC: Semantic Consistency; PQ: Perceptual Quality; O: Overall." The chunk contains only the table's English/Chinese column headers (Model, SC, PQ, O) and no per-model rows, so no PQ values or other models' scores can be reported from this chunk.

Page-10 images referenced in this chunk alongside Table 2 (content not transcribed in the chunk text):

![Page 10 image referenced in chunk](images/source-p10-1.png)

![Page 10 image referenced in chunk](images/source-p10-2.png)

### Multi-image editing

Table 3 presents quantitative results for multi-image editing on MDMR-Bench [97]. Qwen-Image-2.1 outperforms all evaluated open-source models across all five dimensions, achieving an overall score of 86.8. It also surpasses several closed-source systems and ranks second overall among all evaluated models. Notably, Qwen-Image-2.1 achieves the highest following and minimality scores across open- and closed-source models, demonstrating its strong instruction adherence while minimizing unintended changes.

Table 3 is captioned verbatim: "Table 3: Overall multi-image editing performance on MDMR-Bench [97]." Its listed dimension columns are Following, Consistency, Composition, Minimality, Quality and Overall; the chunk ends before any Table 3 model rows, so only the overall score of 86.8 and the qualitative rankings above are present in this chunk.

**Covers:** Figure 8 qualitative comparison (Chinese photographic prompt for the Chengtian Temple night scene with Su Shi and Zhang Huaimin, and the English text-rich chemistry poster prompt) and §5.3.2 Image Editing — single-image editing on GEdit (Table 2) and multi-image editing on MDMR-Bench (Table 3), as present in chunk 04-part.
