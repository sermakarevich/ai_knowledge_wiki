[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Eight Retrieval Formats with a Single Encoder
**In one sentence:** One OpenEmbed encoder serves all eight query–target modality combinations, illustrated by representative queries and top-1 cosine-similarity matches in Figure 5.
## Key points
- A single OpenEmbed-2B encoder serves all eight query–target formats shown in Figure 5, rather than using separate encoders per modality.
- Single-modality group covers four formats: (a) Text → Text, (b) Text → Image, (c) Image → Text, and (d) Image → Image.
- The four single-modality examples are HotpotQA text retrieval, ViDoRe V3 document retrieval, MSCOCO caption retrieval, and NIGHTS visual similarity.
- Image+text group covers four formats: (e) Text → Image + Text, (f) Image + Text → Text, (g) Image + Text → Image, and (h) Image + Text → Image + Text.
- The four image+text examples are WebQA multimodal retrieval, GQA answer retrieval, CIRR composed image retrieval, and OVEN entity retrieval.
- Document pages are encoded as images, and highlights/excerpts in the figure are for display only.
- Matches shown are top-1 cosine-similarity matches with instructions omitted; selection rules and candidate pools are in Sec. H.
---
## Single-modality queries and targets
**Covers:** Figure 5 (a)–(d)

The chunk lists this group under the heading:

> Single-modality queries and targets Query → Top-1 result

| Format | Dataset and task named in chunk |
|---|---|
| (a) Text → Text | HotpotQA · text retrieval |
| (b) Text → Image | ViDoRe V3 · document retrieval |
| (c) Image → Text | MSCOCO · caption retrieval |
| (d) Image → Image | NIGHTS · visual similarity |

Example query fragments preserved from the chunk include "Are the Laleli Mosque and Esma Sultan Mansion located in the same neighborhood?", "estimated skilled labor needs for EU green transition by 2030", "A wooden ball on top of a wooden stick.", and HotpotQA-style passage text about "The Esma Sultan Mansion [...] in Ortaköy neighborhood of Istanbul".

## Image + text queries or targets
**Covers:** Figure 5 (e)–(h)

The chunk lists this group under the heading:

> Image + text queries or targets Query → Top-1 result

| Format | Dataset and task named in chunk |
|---|---|
| (e) Text → Image + Text | WebQA · multimodal retrieval |
| (f) Image + Text → Text | GQA · answer retrieval |
| (g) Image + Text → Image | CIRR · composed image retrieval |
| (h) Image + Text → Image + Text | OVEN · entity retrieval |

Example query/target fragments preserved from the chunk include "Does a Minnetonka Rhododendron flower have petals in a cup shape?", "What is this bird called?" with target "This is a parrot.", "+ Two dogs of the same breed on the floor.", "+ Which category of food is shown in the image?", and OVEN-style target about "Piña colada [...] is a cocktail made with rum, cream of coconut".

Figure caption as given in the chunk:

> Figure 5. One encoder, eight retrieval formats. Representative OpenEmbed-2B queries and top-1 cosine-similarity matches (instructions omitted; selection rules and candidate pools: Sec. H). Document pages are encoded as images; highlights and excerpts are for display only.

## Note on surrounding fragments in this chunk
**Covers:** trailing text fragments included in the same chunk body

This chunk body also contains fragmented trailing text about teacher/student distillation distributions, JAX/Flax training on TPU v5p, Section 4 Model Capabilities, Section 4.1 setup and development protocol, and Figure 6 compact-embedding and ViDoRe/DOCCI numbers; the text is garbled and incomplete in the chunk, so no claims from those fragments are summarized here beyond noting their presence.
