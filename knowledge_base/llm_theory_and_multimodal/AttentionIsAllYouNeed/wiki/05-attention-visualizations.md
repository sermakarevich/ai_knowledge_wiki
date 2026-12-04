> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Attention Visualizations (Figures 3–5, Layer 5 of 6)
**In one sentence:** This chunk preserves only the captions and fragmented figure text for Figures 3–5, showing encoder self-attention in layer 5 of 6 handling a long-distance dependency, apparent anaphora resolution, and sentence-structure-related behaviour, while the surrounding body text is garbled OCR tokens and cannot be used.
## Key points
- Figure 3 is an example of the attention mechanism following long-distance dependencies in the encoder self-attention in layer 5 of 6.
- In Figure 3, many of the attention heads attend to a distant dependency of the verb 'making', completing the phrase 'making...more difficult', with attentions shown only for the word 'making' and different colors representing different heads.
- Figure 4 shows two attention heads, also in layer 5 of 6, apparently involved in anaphora resolution.
- In Figure 4, the top panel gives full attentions for head 5 and the bottom panel gives isolated attentions from just the word 'its' for attention heads 5 and 6, with the note that the attentions are very sharp for this word.
- Figure 5 states that many of the attention heads exhibit behaviour that seems related to the structure of the sentence, giving two such examples from two different heads from the encoder self-attention.
- The repeated figure-internal token sequence ("The Law will never be perfect, but its application should be just — this is what we are missing, in my opinion. <EOS> <pad>") is figure/grid text, not a claim of the paper.
- Outside the three figure captions, the chunk body is garbled single-token OCR layout (e.g. "It . that <EOS> this of", "making process <pad>", "laws", "American registration", "spirit", "voting", "passed", "2009", "majority", "governments", "difficult") plus printed page numbers 13, 14, 15, and carries no usable argument.
---
## Figure 3 — long-distance dependency
Figure caption (verbatim):

> "Figure 3: An example of the attention mechanism following long-distance dependencies in the encoder self-attention in layer 5 of 6. Many of the attention heads attend to a distant dependency of the verb 'making', completing the phrase 'making...more difficult'. Attentions here shown only for the word 'making'. Different colors represent different heads. Best viewed in color."

| Detail | Value from chunk |
|---|---|
| Location | Encoder self-attention, layer 5 of 6 |
| Target word shown | 'making' |
| Dependency completed | 'making...more difficult' |
| Encoding of heads | Different colors represent different heads |

## Figure 4 — apparent anaphora resolution
Figure caption fragments (verbatim):

> "Figure 4: Two attention heads, also in layer 5 of 6, apparently involved in anaphora resolution. Top:"
> "Full attentions for head 5. Bottom: Isolated attentions from just the word 'its' for attention heads 5"
> "and 6. Note that the attentions are very sharp for this word."

| Detail | Value from chunk |
|---|---|
| Location | Layer 5 of 6 (same as Figure 3) |
| Heads | 5 and 6 |
| Top panel | Full attentions for head 5 |
| Bottom panel | Isolated attentions from just the word 'its' |
| Sharpness note | Attentions are very sharp for this word ('its') |

Figure grid text (repeated tokens, not prose): "The Law will never be perfect , but its application should be just - this is what we are missing , in my opinion . <EOS> <pad>" with an "Input-Input Layer5" label.

## Figure 5 — sentence-structure-related behaviour
Figure caption fragments (verbatim):

> "Figure 5: Many of the attention heads exhibit behaviour that seems related to the structure of the sentence. We give two such examples above, from two different heads from the encoder self-attention"
> "sentence. We give two such examples above, from two different heads from the encoder self-attention"

The chunk breaks off mid-sentence after "encoder self-attention", so no further claim from Figure 5 is present in this chunk.

## Garbled remainder (no usable claims)
The rest of the chunk is layout-fragment tokens without sentence structure (e.g. "It . that <EOS> this of", "or making process <pad>", "in laws <pad> <pad>", "new <pad>", "have", "American registration", "is since", "spirit a voting more", "passed", "2009 the <pad> <pad>", "majority difficult", "governments") and printed page markers 13, 14, and 15. No argument is reconstructed from these tokens.

**Covers:** Attention visualization figures (figure-text fragments, long-distance dependency example) — Figures 3–5, encoder self-attention layer 5 of 6; chunk file chunks/05-it-that-eos-this-of.md.
