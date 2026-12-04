> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Unified Query-Target Format
**In one sentence:** OpenEmbed converts heterogeneous public annotations into a single query–target retrieval format with explicit negatives, where for example a document question is paired with its relevant page and the text answer is omitted.
## Key points
- Every training example is reformatted as a query–target pair plus optional explicit negatives, a task instruction, and per-record provenance.
- Document questions pair with relevant pages, while standard VQA pairs an image and question with a text answer.
- The chunk's headline example is InfographicsVQA page target with answer omitted: "What is the percentage growth in population in South Africa since 2000?"
- Captions pair with photos, classification maps an image to its class label, and image-editing instructions pair a reference image with the edited target.
- For image editing, the reference image is used as an explicit negative against the edited target.
- Figure 2 presents this unification as feeding both training stages: Stage 1 contrastive over 109 datasets (+13 web sets for 9B) and Stage 2 + distillation into OpenEmbed 0.8 / 2 / 4 / 9B.
---
## Unified retrieval pairs (Figure 2)
**Covers:** Unified retrieval-pair format with InfographicsVQA page-target example

Figure 2 is captioned in the chunk as:

> "Figure 2. Heterogeneous annotations are converted into unified retrieval pairs for both training stages (examples: Sec. H)."

The Figure 2 header row in the chunk reads:

| Unified pairs | Stage 1 | Stage 2 | OpenEmbed |
|---|---|---|---|
| 109 datasets | contrastive +13 web sets for 9B | + distillation | 0.8 / 2 / 4 / 9B |

## InfographicsVQA example: page target, answer omitted
**Covers:** Unified retrieval-pair format with InfographicsVQA page-target example

Verbatim chunk labels:

> "InfographicsVQA          page target · answer omitted"
> "What is the percentage growth in population in South Africa since 2000?"

That is: the query is the document question, the target is the relevant page, and the text answer is omitted.

## Section 2.1 — From public datasets to training pairs
**Covers:** Unified retrieval-pair format with InfographicsVQA page-target example

Verbatim mechanism statements from the chunk:

> "Each training example is formatted from its source annotations as a query–target pair. Captions pair with photos, classification maps an image to its class label, and image-editing instructions pair a reference image with the edited target (using the reference image as an explicit negative)."

> "Document questions pair with relevant pages, whereas standard VQA pairs an image and question with a text answer."

> "All records follow a unified schema consisting of a query and target (each an image, text, or both), optional explicit negatives, a task instruction, and per-record provenance."
