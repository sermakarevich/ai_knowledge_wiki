> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Efficient Exact-Product Grocery Retrieval with Catalog-Preserving Query Adaptation — Intermediate

## The problem

During online grocery fulfilment, a shopper in a store has to find the exact product a customer asked for, often
from a photograph rather than a barcode scan. That exact product identifier could then be used to verify that
the right item was picked, to choose a replacement when the requested item is out of stock, or to link the
photographed item to nutrition, allergen, or health information, so the task is judged by getting the specific
product right rather than by naming its general category.

Getting the specific product right is hard because packages that share a brand, colour, and layout may still
differ in size, flavour, or recipe, and those near-identical variants count as different products. At the same
time, the photograph taken in the store departs sharply from the clean catalogue picture in viewpoint, lighting,
clutter, occlusion, and scale, so a model that recognises the product family may still order the individual
variants wrongly. The catalogue side is comparatively standardised and clean, while almost all of the domain
shift sits on the shopper-photograph side, which makes the problem naturally asymmetric for a working engineer
to exploit.

There is also an operational problem behind the modelling problem. Many retrieval systems adapt the query
encoder and the catalogue encoder together, but changing the catalogue encoder moves the target representation
and invalidates every catalogue embedding already stored in the search index. That turns each model release into
a catalogue-wide re-embedding and index update, which matters when inventories and visual models evolve
independently, and when the originating platform context of approximately 13 million catalogue products is
compared with the 138,188 products used in the measured catalogue here.

The serving constraint completes the picture, because an in-store tool has to answer interactively and remain
cheap to update. A design that is accurate only after a seconds-scale reasoning step, or only after rebuilding
the whole index, may work in a laboratory comparison yet fail the daily rhythm of new products arriving and
query models improving. The paper therefore treats catalogue preservation as a design constraint from the
outset, selects a strong pretrained catalogue space first, and puts the learning effort where the shift actually
is, on the shopper query.

## Main ideas

1. **Frozen-catalog asymmetric retrieval.** A pretrained SigLIP2-L encoder is selected first and then frozen as
   the catalogue tower, so its stored embeddings define a persistent target space that a later query-model
   release does not move. The query tower starts from the same encoder, but only the query side is adapted,
   with LoRA adapters in the final four encoder blocks compared with the earlier blocks, which stay at their
   pretrained weights, plus a learned three-layer Transformer head compared with having no catalogue-side
   projection head at all. Because training is a unidirectional query-to-catalogue contrastive objective with
   detached catalogue embeddings, gradients update only the query pathway, and the catalogue vectors and index
   survive a query-model upgrade unchanged.

2. **Catalog-space hard negatives for exact-product discrimination.** Exact-product errors usually come from
   near-duplicate variants that are already close in catalogue space, so the method mines the nearest
   different-product neighbours for every catalogue anchor in the same frozen space that will be used at
   deployment, and deliberately places those competitors in the same training batches as the query. This
   differs from random batching, in which such confusable products appear only by chance, and it works because
   some different-product neighbours have cosine similarity near 0.999 compared with 1.000 for an identical
   vector, so the hard decision is local ordering inside an already tight neighbourhood rather than coarse
   category recognition.

3. **Persistent-index serving with optional semantic reranking.** At serving time the catalogue embeddings are
   computed once with the frozen encoder and stored in a normalised FAISS inner-product index, a shopper image
   is encoded once through the adapted query pathway, and exact nearest-neighbour search returns the top
   candidates. A new product needs only one frozen catalogue forward pass and an index append, compared with
   rebuilding the stored vectors for the whole catalogue after a catalogue-side change. Richer vision-language
   reasoning is kept outside the default path, since a Gemini 2.5 Flash reranker may reorder only the
   retrieved top ten when the latency budget permits, compared with running that seconds-scale step for every
   query by default.

## How it works

The method begins by comparing released pretrained retrieval encoders on the shopper-to-catalogue task and
choosing SigLIP2-L as the foundation, because that choice fixes the catalogue space that every later query
update must respect. Both towers are initialised from that encoder, but their roles then diverge, with the
catalogue tower completely frozen and the query tower carrying trainable LoRA modules in the query, key, value,
and output projections of its final four blocks, where the LoRA rank of 16 is compared with the LoRA scale of 32
in the update rule. A three-layer Transformer head is added on the query side alone, compared with no catalogue
head in the final model, and both sides produce normalised 1024-dimensional embeddings compared with the earlier
256-dimensional trainable target used only in a separate, dimension-confounded control.

Input handling follows the same asymmetry. The query transform applies a fixed foreground standardisation before
resizing, using an off-the-shelf background-removal utility that is fixed rather than learned, compared with the
catalogue transform, which only resizes and normalises the standardised hero image. Training then uses matched
shopper-to-catalogue pairs, a unidirectional query-to-catalogue InfoNCE objective whose temperature of 0.07
sharpens the logits compared with raw cosine similarities between −1 and 1, and distributed all-gather giving
192 in-batch catalogue candidates for every query compared with the single query being trained in that step. The
selected checkpoint is trained for 8,000 AdamW steps compared with the 500-step warmup inside that schedule,
followed by cosine decay and gradient clipping, while catalogue embeddings stay detached so that no gradient
reaches the catalogue tower.

Hard negatives are constructed before or alongside that objective. For each catalogue anchor, the nearest
products with a different product identifier are mined in the frozen catalogue space, and training groups place
those neighbours in the same contrastive batch as the anchors they resemble. Because mining uses the deployment
space itself, the identity of a hard negative stays stable throughout query-side training, whereas mining in a
space that kept moving would let yesterday's competitor cease to be today's competitor. This is the mechanism
that teaches the query encoder to separate size, flavour, and formulation variants that random negatives from
distant parts of the catalogue would never force it to separate.

At inference the separation becomes a maintenance saving. The catalogue embeddings are computed once, stored in
the normalised FAISS index, and left alone when the query model changes, while each shopper image is encoded
once and searched by exact inner product against the stored vectors. The reported fast path therefore consists
of the remaining query transform, the query encoder, and one-thread exact search over the 138,188-product
catalogue, compared with the optional network-served reranking step that is excluded from that timing. Modified
catalogue images still need their own vectors updated, but unchanged products do not need re-embedding after a
query-only release, and the vision-language stage, when enabled, only reorders the shortlist that the frozen
index already returned.

## Evidence

The primary benchmark searches 6,172 product-disjoint shopper queries against 138,188 catalogue products,
compared with the training partition drawn from approximately 225,000 pairs spanning 137,211 training product
identifiers, so no evaluation product was seen in training. On that benchmark the adapted system reaches 85.64%
top-one recall compared with 82.91% for the preprocessing-matched unadapted SigLIP2-L backbone, a gain obtained
while retaining the backbone's catalogue embeddings. The same comparison gives 95.88% recall within the top five
compared with 94.04% for the unadapted backbone, 96.82% within the top ten compared with 94.85% for the
unadapted backbone, and a mean reciprocal rank of 0.9028 compared with 0.8782 for the unadapted backbone, which
shows that the improvement is concentrated in first-result ordering rather than only in shortlist recall.

Against external image-only baselines evaluated as released, without a matched in-domain training recipe, the
adapted system at 85.64% top-one recall compared with 71.86% for Marqo-Ecommerce-L exceeds the strongest
evaluated external baseline by 13.78 points, and it also stands compared with 55.44% for CLIP-L/14 and compared
with 53.84% for DINOv3-L on that same primary benchmark. The qualitative mushroom example shows the same pattern
at the level of a single query, with the exact product ranked first by the adapted system compared with fifth by
Marqo-Ecommerce-L among plausible package variants, while easier hot-honey and guava queries were resolved by
both methods. Those baseline gaps should not be read as pure training effects, because the external systems kept
their own preprocessing and did not receive the same in-domain adaptation that the query tower received here.

Serving measurements make the operating point concrete, with the image-only path at 29.94 ms per query compared
with approximately 2.68 seconds per query for optional network-served Gemini reranking of the top ten. Inside
the 29.94 ms path, the query encoder accounts for 21.70 ms compared with 7.40 ms for one-thread exact FAISS
lookup over the 138,188 products and compared with 0.84 ms for the remaining query transform, although
foreground removal itself is not independently timed inside that total. Reranking raises the adapted system from
85.64% top-one recall compared with its image-only result to 90.5% after reranking, a gain of only 4.9 points
compared with gains between 15.7 points and 24.5 points for competing retrievers, so the slower stage looks
optional for this system rather than necessary to become competitive.

The catalogue-preservation check is the dimension-matched control at fixed 1024-dimensional output, where a
trainable catalogue tower reaches 85.64% top-one recall compared with 85.50% for a retrained frozen-catalogue
replica on the same recovered gallery. That paired difference of +0.15 points comes with a confidence interval
from −0.65 points to +0.94 points compared with zero difference, and an exact McNemar result of p = 0.75
compared with conventional significance, from one seed compared with the multiple seeds that a stronger
equivalence claim would need. Separately, catalogue-mined hard negatives improve top-one recall by 1.66 points
compared with random negatives in the frozen recipe study, and by 1.61 points compared with random negatives in
the 256-dimensional trainable recipe study, while rotation and masked-autoencoder-style masking did not improve
their selected settings compared with hard negatives alone at the fixed budget.

Reuse without re-embedding is measured directly, since a query-model update changes no stored catalogue vector
compared with the approximately 35.7 minutes needed to regenerate the 138,188 catalogue embeddings after a
catalogue-side change, and a new product costs 15.55 ms to encode and append compared with that full-catalogue
rebuild. The unchanged checkpoint transfers to Retailer B at 82.17% top-one recall on 26,082 queries against
156,351 indexed products compared with 85.64% on Retailer A, and to Retailer C at 88.02% on 3,255 queries
against 35,096 indexed products compared with the same Retailer A result, in both cases without
retailer-specific adaptation. On the public Products-10K growth check, appending 500 withheld identities moves
top-one recall from 67.25% before the append compared with 66.75% after the append, with existing embeddings
unchanged compared with recomputing them.

The limits appear where appearance alone stops identifying the product. Three of the four retained top-ten
misses are unpackaged blueberries, strawberries, and pineapple compared with the one packaged sausage miss among
those four, because several exact product identifiers can look almost identical beyond produce type. In the
composed shelf test, the detector recovers 430 of the 500 targets compared with all 500 targets counted end to
end, and the unadapted-for-shelf retriever reaches 84.7% conditional top-one recall compared with 94.4% for
specialised Marqo-Ecommerce-L under the same detections, and 72.8% end-to-end compared with 81.2% end-to-end for
that specialised system. The evidence therefore supports a fast, reusable first stage, not a claim that
appearance-only matching solves loose produce or cluttered multi-object shelves.

## How to apply it

Start from the asymmetry in your own catalogue before choosing a training recipe. If catalogue images are
standardised hero shots and user photos vary in angle, light, and clutter, freeze the catalogue encoder you
trust and spend the adaptation budget on the query pathway, validating first that the frozen backbone is strong
compared with alternative pretrained foundations on product-disjoint queries. Keep the evaluation honest by
searching unseen product identifiers against the full gallery, because a benchmark that reuses training products
compared with a genuinely product-disjoint benchmark measures memorisation rather than exact-product retrieval
for new stock.

Build the training batches around the errors you actually make. Mine hard negatives as nearest different-product
neighbours in the frozen catalogue space, place those neighbours beside the query in the same batch, and compare
that recipe against random negatives under the same architecture, rather than comparing a frozen
1024-dimensional system against a trainable 256-dimensional system and attributing the whole gap to freezing.
Change one factor at a time where it matters, keep embedding dimension fixed compared with changing it as a
separate experimental factor, and repeat the catalogue control with more than a single seed compared with
relying on one run and its query-level confidence interval.

Run the index as a persistent asset and the reranker as a paid option. A query-model release should ship without
touching stored catalogue vectors compared with a catalogue-side release that forces the measured rebuild, new
products should be appended with one frozen forward pass and an index insert compared with a collection-wide
refresh, and the default path should remain the millisecond image-only search for interactive use. Gate the
vision-language reranker by latency budget and by uncertainty in the top ten compared with applying it to every
query, since its gain for a strong retriever may be a few points bought with seconds compared with the
fraction-of-a-second image-only path.

Plan explicitly for the cases appearance cannot settle. For unpackaged produce and other look-alike identifiers,
add shelf context, store assortment, or metadata compared with relying on the photograph alone, and keep the
catalogue vectors fixed while those query-side cues are added. For cluttered shelf photographs, treat detection
and crop quality as part of the system compared with assuming single-product training transfers unchanged, and
expect a specialised shelf retriever to win until the query pathway is adapted for that shift. Finally, measure
longitudinal upgrades, end-to-end latency including foreground removal compared with the encoder and search
components alone, and behaviour at larger gallery scale with approximate or distributed search compared with
exact search at the evaluated catalogue size.
