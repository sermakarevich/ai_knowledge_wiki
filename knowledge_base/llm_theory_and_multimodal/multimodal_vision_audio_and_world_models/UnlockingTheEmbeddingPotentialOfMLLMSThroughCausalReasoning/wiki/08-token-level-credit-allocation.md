> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Token-level credit allocation
**In one sentence:** Token-level credit allocation is presented qualitatively through three screenshot-derived reasoning examples with blue highlight intensity, following CoT-pruning examples that shorten a NIGHTS interior chain-of-thought from 87 to 47 tokens by deleting steps 0 and 3 and retaining steps 1, 2, and 4.
## Key points
- The NIGHTS interior image-retrieval example (SFT-supervised CoT, `0824-RIME-2B-SFT`, CASE 02, `P_NIGHTS_18_dcc7fd1e`) prunes the original 87-token CoT to a 47-token pruned CoT.
- In that example, steps 0 and 3 are deleted (shown in red strike-through) and steps 1, 2, and 4 are retained (shown in blue).
- Deleted step 0 reads "The image depicts a grand, spacious room with high ceilings and large arched windows allowing natural light to flood in." and deleted step 3 reads "The room appears to be empty, suggesting it could be used for events or gatherings."
- Retained steps 1, 2, and 4 describe the polished floor reflecting the ornate chandelier, the soft neutral walls with dark trim around windows and doors, and an "elegant and sophisticated" overall atmosphere.
- A preceding pruning fragment (`P_MSCOCO_98_85bad120`) shows a 41-token pruned CoT retaining step 1 (protective gear: helmet, gloves, and full-body suit) and step 3 (clear blue sky with scattered clouds emphasizing the stunt's height and daring nature), with steps 0 and 2 deleted.
- Token-level credit allocation is shown for three reasoning examples reflowed from the supplied screenshots, using blue shades to remap relative highlight intensity from Lower to Higher, labeled QUALITATIVE.
- No numeric credit weights were supplied for the token-level examples: token boundaries and intensities are approximate, blue shades remap the relative highlight intensity visible in the screenshots, and visible response text is preserved while trailing partial closing markup is omitted.
- For the pruning examples, input panels show task text with shared encoding instructions and special tokens omitted, and images are AI-assisted watermark-cleaned illustrations while reported metrics refer to the original inputs.
---
## CoT pruning fragment before page 22

The chunk opens mid-example (`P_MSCOCO_98_85bad120`). The visible pruned CoT is 41 tokens and retains steps 1 and 3; steps 0 and 2 are deleted. The chunk fragment does not reproduce the deleted steps' text or the original CoT token count.

| Step | Status in pruned CoT | Text shown in chunk |
|---|---|---|
| 0 | Deleted (red strike-through) | Not reproduced in this fragment |
| 1 | Retained (blue) | "The rider is wearing protective gear, including a helmet, gloves, and a full-body suit." |
| 2 | Deleted (red strike-through) | Not reproduced in this fragment |
| 3 | Retained (blue) | "The background features a clear blue sky with some scattered clouds, emphasizing the height and daring nature of the stunt." |

> Red strike-through: deleted steps 0, 2. Blue: retained steps. Both CoTs are shown in full.

> Input panels show task text; shared encoding instructions and special tokens are omitted.

> Images are AI-assisted watermark-cleaned illustrations; reported metrics refer to the original inputs.

## CoT pruning: interior image retrieval (page 22, CASE 02)

Heading in source chunk: **CoT pruning: interior image retrieval** — NIGHTS | SFT-supervised CoT | 0824-RIME-2B-SFT **CASE 02**.

![CoT pruning CASE 02 figure panel 1 (page 22)](images/source-p22-1.png)

![CoT pruning CASE 02 figure panel 2 (page 22)](images/source-p22-2.png)

![CoT pruning CASE 02 figure panel 3 (page 22)](images/source-p22-3.png)

![CoT pruning CASE 02 figure panel 4 (page 22)](images/source-p22-4.png)

![CoT pruning CASE 02 figure panel 5 (page 22)](images/source-p22-5.png)

### (c) Original CoT — 87 tokens

| Step | Original CoT text |
|---|---|
| 0 | ~~The image depicts a grand, spacious room with high ceilings and large arched windows allowing natural light to flood in.~~ |
| 1 | The floor is highly polished, reflecting the ornate chandelier hanging from the ceiling. |
| 2 | The walls are painted in a soft, neutral tone, complemented by dark trim around the windows and doors. |
| 3 | ~~The room appears to be empty, suggesting it could be used for events or gatherings.~~ |
| 4 | The overall atmosphere is elegant and sophisticated. |

### (d) Pruned CoT — 47 tokens

| Step | Pruned CoT text |
|---|---|
| 1 | The floor is highly polished, reflecting the ornate chandelier hanging from the ceiling. |
| 2 | The walls are painted in a soft, neutral tone, complemented by dark trim around the windows and doors. |
| 4 | The overall atmosphere is elegant and sophisticated. |

> Red strike-through: deleted steps 0, 3. Blue: retained steps. Both CoTs are shown in full.

> Input panels show task text; shared encoding instructions and special tokens are omitted.

> Images are AI-assisted watermark-cleaned illustrations; reported metrics refer to the original inputs.

Identifier shown for this case: `P_NIGHTS_18_dcc7fd1e` (page 22).

## Token-level credit allocation (page 23)

Heading in source chunk: **Token-level credit allocation** — Three reasoning examples | Reflowed from the supplied screenshots.

Displayed intensity scale in the chunk: **Lower — Higher**, labeled **QUALITATIVE**.

![Token-level credit allocation example 1, qualitative blue highlight intensity (page 23)](images/source-p23-1.png)

![Token-level credit allocation example 2, qualitative blue highlight intensity (page 23)](images/source-p23-2.png)

![Token-level credit allocation example 3, qualitative blue highlight intensity (page 23)](images/source-p23-3.png)

Caveats stated verbatim in the chunk:

> Blue shades remap the relative highlight intensity visible in the screenshots.
> Token boundaries/intensities are approximate; no numeric credit weights were supplied.
> Visible response text is preserved; trailing partial closing markup is omitted.

No per-token numeric credit weights, token-by-token credit values, or additional transcribed response text for the three token-level examples are given in the chunk text; the allocation is carried only by the qualitative blue highlighting in the figures above.

**Covers:** Token-level credit allocation for causal-credit GRPO — chunk pages 21 (pruning fragment, `P_MSCOCO_98_85bad120`), 22 (CoT pruning: interior image retrieval, NIGHTS CASE 02, `P_NIGHTS_18_dcc7fd1e`), and 23 (Token-level credit allocation, three qualitative reasoning examples).
